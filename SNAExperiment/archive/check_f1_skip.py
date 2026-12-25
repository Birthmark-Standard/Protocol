"""Does rule 1's 40-minute skip window cause the R = 1 result of F1 (RESULTS_F1.md, "Reported first")?

    python archive/check_f1_skip.py [--runs 400] [--workers 4]

The passive observer on F1_main at R = 1, in two arms on the same runs:
  skip40   the F1 configuration (rule 1 with the 40-minute skip window);
  noskip   the same with no skip (rule1_skip_window 0, rule1_skip off), so every identity sends one decoy each hour.

Seeds: scratch seeds 2,190,000,000 + run id, the same run id in both arms, so a run has the same population in both.
They are neither the F evaluation seeds nor the F dry seeds. Models: each arm's own timing model on the F model seeds
(the skip40 model is F1_main's). Then, for the runs with any right pick in the skip40 arm, each batch: the device's
records in it, the right picks, and the device's rank by submissions sent in the hour before the batch.

Writes results/F1_skip_check/output.txt and runs.json; the models go to results/F1_skip_check/models/ (gitignored).
About 8 minutes on 4 cores for 400 runs.
"""
import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import attacks as AT  # noqa: E402
from sna import f as F  # noqa: E402
from sna import sim as S  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results" / "F1_skip_check"
SEED0 = 2_190_000_000
ARMS = {"skip40": {}, "noskip": dict(rule1_skip_window=0.0, rule1_skip=False)}


def cfg_of(arm):
    return F.config("F1_main", 1).with_(**ARMS[arm])


def simulate(arm, run_id):
    cfg = cfg_of(arm)
    run = S.simulate(cfg, SEED0 + run_id)
    t = AT.compute(run, F.timing_model(OUT, cfg), np.random.default_rng([7, run_id]), vantages=("observer",))["observer"]
    return cfg, run, t


def one(args):
    arm, run_id = args
    cfg, run, t = simulate(arm, run_id)
    s = run.subs
    in_w = (s["t0"] >= cfg.warmup_s) & (s["t0"] < cfg.warmup_s + cfg.measure_s)
    hrs = cfg.measure_s / 3600
    real = S.real_capture(s) & (s["src"] == 0) & in_w
    own_dec = s["self_decoy"] & (s["src"] == 0) & in_w
    return dict(arm=arm, run=run_id, rate=float(real.sum() / hrs), decoys_h=float(own_dec.sum() / hrs),
                right=int(t["dev_v_correct"].sum()), n=int(t["sub"].size), chance=float(t["dev_v_rand"].sum()),
                sess=int(run.population["real_sess"][0]))


def batches(run_id):
    _, run, t = simulate("skip40", run_id)
    s = run.subs
    b = s["posted"][t["sub"]]
    gen0 = s["gen"] == 0
    rows = []
    for bt in np.unique(b):
        sel = b == bt
        sent = gen0 & (s["t0"] >= bt - 3600) & (s["t0"] < bt)
        u, c = np.unique(s["src"][sent].astype(np.int64), return_counts=True)
        dev = int(c[u == 0][0]) if (u == 0).any() else 0
        rows.append(dict(run=run_id, recs=int(sel.sum()), right=int(t["dev_v_correct"][sel].sum()),
                         rank=1 + int((c[u != 0] > dev).sum())))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=400)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    for arm in ARMS:                                   # build each model once, before the workers start
        F.timing_model(OUT, cfg_of(arm))
    with ProcessPoolExecutor(a.workers) as ex:
        res = list(ex.map(one, [(arm, r) for r in range(a.runs) for arm in ARMS]))
        by = {(r["arm"], r["run"]): r for r in res}
        hit = sorted(r for r in range(a.runs) if by[("skip40", r)]["right"] > 0)
        rows = [x for part in ex.map(batches, hit) for x in part]
    (OUT / "runs.json").write_text(json.dumps(dict(runs=res, batches=rows)))

    lines = []
    say = lines.append
    rng = np.random.default_rng(0)
    c1, c2 = 1.02506117807985, 2.6358716007767575      # F1_main's tertile cut points at R = 1 (TABLES_F.json)
    runs = range(a.runs)

    def col(sel, arm, k):
        return np.array([by[(arm, i)][k] for i in sel], float)

    def ci(num, den):
        b = rng.integers(0, len(num), (4000, len(num)))
        return np.percentile(num[b].sum(1) / den[b].sum(1), [2.5, 97.5])

    say(f"F1_main, R = 1, passive observer. {a.runs} runs per arm, scratch seeds {SEED0:,} + run, paired by run.")
    say("Intervals resample whole runs (4,000 draws). The paired difference resamples the same runs in both arms.\n")
    say("| Group | Runs | Own decoys an hour (40-minute skip / no skip) | 40-minute skip | No skip | No skip minus 40-minute skip |")
    say("|---|---|---|---|---|---|")
    groups = [("all", lambda r: True), ("tertile 1 (low)", lambda r: r["rate"] < c1),
              ("tertile 2", lambda r: c1 <= r["rate"] < c2), ("tertile 3 (high)", lambda r: r["rate"] >= c2),
              ("sessions", lambda r: r["sess"] == 1), ("no sessions", lambda r: r["sess"] == 0)]
    for name, g in groups:
        sel = [i for i in runs if g(by[("skip40", i)])]
        n = col(sel, "skip40", "n")
        ra, rb = col(sel, "skip40", "right"), col(sel, "noskip", "right")
        la, ha = ci(ra, n)
        lb, hb = ci(rb, n)
        ld, hd = ci(rb - ra, n)
        say(f"| {name} | {len(sel)} | {col(sel, 'skip40', 'decoys_h').mean():.2f} / {col(sel, 'noskip', 'decoys_h').mean():.2f} | "
            f"{100 * ra.sum() / n.sum():.2f}% [{100 * la:.2f}%, {100 * ha:.2f}%] ({ra.sum():.0f} of {n.sum():.0f}) | "
            f"{100 * rb.sum() / n.sum():.2f}% [{100 * lb:.2f}%, {100 * hb:.2f}%] ({rb.sum():.0f}) | "
            f"{100 * (rb.sum() - ra.sum()) / n.sum():+.2f} [{100 * ld:+.2f}, {100 * hd:+.2f}] points |")
    say(f"\nChance: {100 * sum(by[('skip40', i)]['chance'] for i in runs) / sum(by[('skip40', i)]['n'] for i in runs):.2f}%.")
    say(f"Runs with the same right count in both arms: {sum(by[('skip40', i)]['right'] == by[('noskip', i)]['right'] for i in runs)} of {a.runs}.")
    say(f"Runs with any right pick (40-minute skip): {len(hit)}.\n")

    tot = sum(r["right"] for r in rows)
    for label, key, edges in (("Device records in the batch", "recs", ((1, 3), (3, 6), (6, 10), (10, 15), (15, 25), (25, None))),
                              ("Device rank by submissions sent in the hour before the batch", "rank",
                               ((1, 2), (2, 3), (3, 4), (4, 6), (6, 11), (11, None)))):
        say(f"{label} (the {len(hit)} runs with a right pick, 40-minute skip):\n")
        say("| Bin | Batches | Device records | Right | Share of all right picks |")
        say("|---|---|---|---|---|")
        for lo, hi in edges:
            g = [r for r in rows if r[key] >= lo and (hi is None or r[key] < hi)]
            n, k = sum(r["recs"] for r in g), sum(r["right"] for r in g)
            name = f"{lo}+" if hi is None else (f"{lo}" if hi == lo + 1 else f"{lo} to {hi - 1}")
            say(f"| {name} | {len(g)} | {n} | {100 * k / max(n, 1):.1f}% | {100 * k / max(tot, 1):.1f}% |")
        say("")
    text = "\n".join(lines)
    (OUT / "output.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    sys.exit(main())
