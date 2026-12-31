"""H4: photos that an attacker already knows share a device, without the traffic schedule (H4a), and with the validator's stored log
only (H4b). The design and the predictions are in PREDICTIONS_H4.md. The cells are the last two of sna/h.py.

    python run_h4.py                 runs both cells into results/H4 and writes the tables. It goes on from the finished runs when it is
                                     started again. It refuses to start if PREDICTIONS_H4.md is missing or not committed
    python run_h4.py --dry           5 runs of every crowd on dry-run seeds, in results/H4_dry_run, and what the full run needs
    python run_h4.py --tables        only the tables, from the finished runs (with --dry: of the dry run)

The runs use the evaluation seeds of H2_off5_7d, so each run has a partner there: the same captures and the same outages. The table
sets the rates side by side and resamples the runs in pairs. The H2 rates of each run are read from the raw files of the H series or of
check_h.py linkconf, which are not in the repository. Where they are missing, H2_off5_7d is run again. Either way its rates must equal
those in results/H/tables/h.json, or nothing is written."""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np                                                     # noqa: E402

import check_h as CH                                                   # noqa: E402
from sna import h as H, runner as RN                                   # noqa: E402

ROOT = Path(__file__).resolve().parent
OUT, PREDICTIONS = ROOT / "results" / "H4", ROOT / "PREDICTIONS_H4.md"
NONE, LOG, H2 = "H4_none_off5_7d", "H4_log_off5_7d", "H2_off5_7d"
DRY_RUNS = 5
TOPS = (0.01, 0.05, 0.10)
BOOT, BOOT_SEED = 2000, 24_100_000
NAME = dict(observer="Passive observer", validator="Validator", stored_log="Stored log")
BESIDE = dict(observer=("observer", "observer_informed"), validator=("validator", "validator_informed"), stored_log=("validator", "validator_informed"))


# --------------------------------------------------------------------------- the runs
def runs_of(out, cid, N, n):
    """The first n runs of a cell from a folder's raw file, in order, or None if one is missing."""
    if not RN.raw_path(out, H.rec_name(cid, N)).exists():
        return None
    r = {x["run"]: x for x in RN.load(out, H.rec_name(cid, N))}
    if any(k not in r for k in range(n)):
        return None
    slim = lambda x: dict(run=x["run"], linked=x["linked"], rate=x["traffic"]["captures"] / x["traffic"]["hours"], missed=x["traffic"].get("missed"))   # noqa: E731
    return [slim(r[k]) for k in range(n)]


def partners(out, N, n, dry):
    """The same runs of H2_off5_7d, or None if they must be run."""
    if dry:
        return runs_of(out, H2, N, n)
    old = ROOT / "results" / "H"
    return runs_of(old, H2, N, n) or CH.link_load(H2, N) or runs_of(out, H2, N, n)


def execute(out, dry, workers, memory, say):
    n = DRY_RUNS if dry else None
    kw = dict(runs=n, workers=workers, dry=dry, tables=False, memory=memory, say=say, label=None if dry else "H4, full run")
    failed = H.run(out, exps=["H4"], **kw)
    todo = [N for N in H.REG[H2].Ns if partners(out, N, n or H.REG[H2].runs_at(N), dry) is None]
    if todo:
        say(f"h4: {H2} is run for the comparison, with {', '.join(map(str, todo))} devices")
        failed.update(H.run(out, cells=[H2], Ns=todo, **kw))
    return failed


# --------------------------------------------------------------------------- the tables
def difference(M, a, b):
    """The rate of a minus that of b, with a 95% interval that resamples both on the same runs. a, b: (right, guesses) per run."""
    r = lambda x: (M @ x[0]) / np.maximum(M @ x[1], 1e-12)               # noqa: E731
    d = r(a) - r(b)
    return [float(a[0].sum() / a[1].sum() - b[0].sum() / b[1].sum()), *(float(x) for x in np.percentile(d, [2.5, 97.5]))]


def counts(recs, v, K):
    return np.array([r["linked"][v][K][1] for r in recs], float), np.array([r["linked"][v][K][0] for r in recs], float)


def crowd(a):
    """Every row of one crowd, and the counts of every run."""
    out, N, dry = a
    n = DRY_RUNS if dry else H.REG[H2].runs_at(N)
    recs, old = {c: runs_of(out, c, N, n) for c in (NONE, LOG)}, partners(out, N, n, dry)
    if old is None or any(r is None for r in recs.values()):
        return N, None, [], {}
    bad = [] if dry else CH.link_reproduces(H2, N, old)[1]
    if any(not (np.array_equal(x["rate"], y["rate"]) and np.array_equal(x["missed"], y["missed"])) for x, y in zip(recs[LOG], old)):
        bad.append(f"{LOG}, {N} devices: a run has other captures or outages than its partner in {H2}")
    b = np.random.default_rng([BOOT_SEED, N]).integers(0, n, (BOOT, n))
    M = np.stack([np.bincount(q, minlength=n) for q in b]).astype(float)
    rows, per = [], {}
    for cid, R in recs.items():
        R = [dict(r, missed=np.zeros(N)) for r in R]                     # link_stats also has a part on missed bundles, not used here
        for v in R[0]["linked"]:
            for K in R[0]["linked"][v]:
                s, own = CH.link_stats(R, v, K, M), counts(R, v, K)
                s.pop("over10")
                s["top"] = [t for t in s["top"] if t["share"] in TOPS]
                per[f"{cid}|{N}|{v}|{K}"] = [[int(x) for x in q] for q in own]
                beside = {}
                for w in BESIDE[v]:
                    c = counts(old, w, K)
                    per[f"{H2}|{N}|{w}|{K}"] = [[int(x) for x in q] for q in c]
                    beside[w] = dict(right=CH.boot_ratio(M, *c), guesses=int(c[1].sum()), difference=difference(M, own, c))
                rows.append(dict(cell=cid, N=N, runs=n, vantage=v, K=K, guess=1.0 / N, **s, h2=beside))
    return N, bad, rows, per


HEAD = """# H4 tables

{note}

A guess is one decision: the attacker gets K records of one device and names a device. Each device with at least K scored records gives three guesses, each on K of its records drawn at random. Every guess counts the same. Rates are in percent. Intervals are 95%, from resampling whole runs 2,000 times.

- **ROC area:** the confidence of right guesses against that of wrong ones. 0.5 is no separation.
- **Top 1%, 5%, 10%:** how often the most confident guesses are right, with the number of guesses. Guesses of equal confidence at the cut count in proportion.
- **H2:** the rate of the H2 attacker on the same runs, with the schedule on and live access. **Difference:** H4 minus H2, in percentage points. It resamples both on the same runs."""


def pc(x, n=1):
    return "-" if x[0] is None or not math.isfinite(x[0]) else f"{100 * x[0]:.{n}f} [{100 * x[1]:.{n}f}, {100 * x[2]:.{n}f}]"


def render(rows, note):
    L = [HEAD.format(note=note), ""]
    for cid in (NONE, LOG):
        for N in dict.fromkeys(r["N"] for r in rows):
            for v in dict.fromkeys(r["vantage"] for r in rows if r["cell"] == cid):
                z = [r for r in rows if (r["cell"], r["N"], r["vantage"]) == (cid, N, v)]
                w = BESIDE[v]
                L += [f"## {cid}, {N} devices: {NAME[v]}", "", f"{z[0]['runs']} runs. A plain guess is {100 / N:.2f}%.", "",
                      "| K | Guesses | Right | ROC area | Top 1% | Top 5% | Top 10% | " + " | ".join(f"H2 {CH.LINK_NAME[x].lower()}" + (" | Difference" if cid == NONE else "") for x in w) + " |",
                      "|---" * (7 + len(w) * (2 if cid == NONE else 1)) + "|"]
                for r in z:
                    auc = "-" if r["auc"][0] is None or not math.isfinite(r["auc"][0]) else "{:.3f} [{:.3f}, {:.3f}]".format(*r["auc"])
                    L.append(f"| {r['K']} | {r['guesses']:,} | {pc(r['right'])} | {auc} | " + " | ".join(f"{pc(t['right'])} of {t['guesses']:,}" for t in r["top"]) + " | "
                             + " | ".join(pc(r["h2"][x]["right"]) + (f" | {pc(r['h2'][x]['difference'])}" if cid == NONE else "") for x in w) + " |")
                L.append("")
    return "\n".join(L)


def tables(out, dry, say):
    with ProcessPoolExecutor(3) as ex:
        got = list(ex.map(crowd, [(out, N, dry) for N in H.REG[H2].Ns]))
    for N, bad, *_ in got:
        if bad is None:
            say(f"h4: {N} devices: runs are missing, so this crowd has no table yet")
        elif bad:
            raise SystemExit("h4: stopped, nothing is written. These differ from the H series:\n" + "\n".join(bad[:40]))
    rows = [r for x in got for r in x[2]]
    d = Path(out) / "tables"
    d.mkdir(exist_ok=True)
    (d / "h4.json").write_text(json.dumps(clean(rows), indent=1), encoding="utf-8")
    (d / "h4_runs.json").write_text(json.dumps({k: v for x in got for k, v in x[3].items()}), encoding="utf-8")
    note = f"A trial on dry-run seeds, {DRY_RUNS} runs a crowd. No rate here is a result." if dry else "The full run, on the evaluation seeds of `H2_off5_7d`."
    (d / "h4.md").write_text(render(rows, note), encoding="utf-8")
    say(f"h4: tables written to {d}")


def clean(x):
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, list):
        return [clean(v) for v in x]
    return None if isinstance(x, float) and not math.isfinite(x) else x


def estimate(out, workers, memory, say):
    """What the full run needs, from the runs of the dry run. The H2 runs count only where their raw files are missing."""
    nw, gb = RN.resolve_workers(workers), H.memory_gb(memory)
    L, tot = [], 0.0
    for cid in (NONE, LOG, H2):
        for N in H.REG[cid].Ns:
            recs = RN.load(out, H.rec_name(cid, N))
            n, slots = H.REG[cid].runs_at(N), H.slots_of([(cid, N)], nw, gb)[(cid, N)]
            s, g = float(np.mean([r["sim_seconds"] + r["score_seconds"] for r in recs])), max(r["peak_rss_gb"] for r in recs)
            need = cid != H2 or partners(OUT, N, n, False) is None
            m = n * s / slots / 60 if need else 0.0
            tot += m
            L.append(f"| `{cid}` | {N} | {n if need else 'on file'} | {s:.1f} | {g:.1f} | {slots} | {m:.0f} |")
    md = json.loads((Path(out) / "run_info.json").read_text())["elapsed_min"]["models"]
    head = ["# What the full H4 run needs, from a dry run", "", f"This machine: {os.cpu_count()} processors, {nw} workers" + (f", {gb:.0f} GB for the runs" if gb else "")
            + ". The seeds are dry-run seeds. No rate here is a result.", "", f"- **Time:** about {tot + md:.0f} minutes, of which the models are {md:.0f}.", "",
            "| Cell | Devices | Runs | Seconds a run | Peak GB | At a time | Minutes |", "|---|---|---|---|---|---|---|"]
    (Path(out) / "estimate.md").write_text("\n".join(head + L) + "\n", encoding="utf-8")
    say(head[4])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--tables", action="store_true")
    ap.add_argument("--workers", default="auto", help="default: half of the processors")
    ap.add_argument("--memory", type=float, default=None, help="GB the workers may use together (default: 80%% of the machine's)")
    a = ap.parse_args(argv)
    out = OUT.with_name("H4_dry_run") if a.dry else OUT
    if not a.dry and not a.tables:
        why = H.committed(PREDICTIONS)
        if why:
            raise SystemExit(f"Not started: {why}. The predictions are committed before the run.")
    out.mkdir(parents=True, exist_ok=True)

    def say(x):
        print(x, flush=True)
        with open(out / "run_log.txt", "a", encoding="utf-8") as f:
            f.write(x + "\n")
    t, failed = time.time(), {}
    if not a.tables:
        say(f"h4: {time.strftime('%Y-%m-%d %H:%M')}. {'Dry run' if a.dry else 'Full run'} in {out}")
        failed = execute(out, a.dry, a.workers, a.memory, say)
    tables(out, a.dry, say)
    if a.dry and not a.tables:
        estimate(out, a.workers, a.memory, say)
    for (c, N), why in failed.items():
        say(f"h4: FAILED {c}, {N} devices: {why}. The same command tries it again")
    say(f"h4: finished after {(time.time() - t) / 60:.0f} min")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
