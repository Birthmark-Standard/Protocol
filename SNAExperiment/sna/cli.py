"""Command line of rounds C1, C2 and E1 (archive/). The G series runs with python -m sna.g.

python -m sna run --out DIR [--runs N] [--workers N] [--seeds SET]

  run   calibrates D under every configuration's own holds, builds the attacker's models, simulates
        and scores every run of the main configuration and the controls, and writes every file in
        the results directory. --out has no default, so the archived results are never written over. Resumable: rerunning the same command skips the
        runs already on disk. --seeds picks the traffic seed set: e1 (default), e1_dry (a dry run on
        model seeds), e1_dry_r1 (the R = 1 dry run on its own model seeds) or c2 (C2's). --r limits the
        cells to the given real volumes.

Results depend on the cell and run id only, never on the worker count or the order runs finish in.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from . import experiment as EX
from . import report
from . import runner as RN


def run(out, runs, workers, seeds="e1", Rs=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    p = out / "run_info.json"
    info = json.loads(p.read_text()) if p.exists() else {}
    if info and info.get("config_hash") != EX.config_hash():
        raise SystemExit(f"{out} holds runs made under other settings. Use a new --out directory, or empty that one.")
    if info and info.get("seed_set", "c2") != seeds:
        raise SystemExit(f"{out} holds runs on the {info.get('seed_set', 'c2')} seeds. Use --seeds "
                         f"{info.get('seed_set', 'c2')} to resume it, or a new --out directory.")
    info["seed_set"] = seeds
    t0 = time.time()
    if "D" not in info:
        info["calibration"] = {}
        longest = {name: EX.calibrate_longest(name) for name in EX.CONFIGS}
        info["windows"] = {name: EX.windows(longest, name) for name in EX.CONFIGS}
        for name, w in info["windows"].items():
            print(f"windows ({name}): longest capture to finalization {w['longest']:.1f} s; warm-up {w['warmup']:.1f} s, "
                  f"window {w['window']:.1f} s, cool-down {w['cooldown']:.1f} s", flush=True)
        for name in EX.CONFIGS:
            cal = EX.calibrate(name, info["windows"][name])
            info["calibration"][name] = cal
            last = cal["history"][-1]
            print(f"calibration ({name}): D = {cal['D']:.1f} s; in flight at R = {EX.CAL_R}: real {last['real_in_flight']:.2f}, "
                  f"decoys {last['decoys_in_flight']:.2f}{'' if cal['converged'] else ' (NOT within 3%)'}", flush=True)
            if not cal["converged"]:
                raise SystemExit(f"calibration of {name} did not bring the in-flight counts within 3% of their targets")
        info["D"] = {k: v["D"] for k, v in info["calibration"].items()}
        info.update(config_hash=EX.config_hash(), seeds=dict(calibration=EX.CAL_SEED0, models=EX.MODEL_SEED0,
                    shuffle=EX.SHUFFLE_SEED, traffic=EX.SEED_SETS[seeds]), decoys=EX.DECOYS, R=list(EX.REAL_R))
    info["runs_per_cell"] = {EX.MAIN: runs, **{c: min(EX.CONTROL_RUNS[c], runs) for c in EX.CONTROLS}}
    Rs = tuple(EX.REAL_R) if Rs is None else tuple(Rs)
    if Rs != tuple(EX.REAL_R):
        info["cells_run"] = list(Rs)
    v = EX.versions()                              # recorded, never part of config_hash
    if "versions" not in info:
        info["versions"] = v
    elif info["versions"] != v:
        info.setdefault("versions_on_resume", []).append(v)
        print(f"warning: resumed under other versions than the run started with: {v}", flush=True)
    p.write_text(json.dumps(info, indent=1))
    for name in EX.CONFIGS:
        EX.ensure_models(out, name)
    done = lambda name, R: RN.done_runs(out, EX.rec_name(name, R))  # noqa: E731
    todo = []
    for name, n in info["runs_per_cell"].items():
        todo += EX.tasks(out, name, n, info["D"][name], info["windows"][name], done, Rs)
    RN.execute(todo, EX.worker, out, workers, label="run")
    report.write_all(out, info)
    print(f"done in {(time.time() - t0) / 60:.1f} min; results in {out}", flush=True)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m sna", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["run"])
    ap.add_argument("--out", required=True, help="results directory; use a new one, not one under archive/")
    ap.add_argument("--seeds", default="e1", choices=sorted(EX.SEED_SETS), help="traffic seed set (default: e1)")
    ap.add_argument("--workers", default="auto", help="worker processes (default: half the cores)")
    ap.add_argument("--runs", type=int, default=EX.RUNS, help="runs per cell of the main configuration (default: %(default)s); "
                    "each control runs its own count or this, whichever is smaller")
    ap.add_argument("--r", type=float, nargs="+", help="real volumes to run (default: every cell)")
    a = ap.parse_args(argv)
    run(Path(a.out), a.runs, a.workers, a.seeds, a.r)
