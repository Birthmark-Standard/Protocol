"""Why two of the 32 pairs in item 1 of PREDICTIONS_G5.md differ by more than 0.1 points.

    python check_g5.py same     linked and unlinked filler on the same runs: is any name different?      (scratch seeds)
    python check_g5.py ties     how much do exact ties move the passive observer's rate?                  (scratch seeds)
    python check_g5.py raw      compares the raw files of results/G1 and results/G5 name by name          (only where they are)

Each writes results/G5_checks/<name>.txt. R = 10. When two phones have exactly the same score, a random order of the phones
decides, and each cell of the full runs has its own order. Phones keep their start offset for a whole run, so two phones that
tie do so in every batch of it."""
from __future__ import annotations

import sys
import argparse
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
from multiprocessing import Pool                          # noqa: E402
from pathlib import Path                                  # noqa: E402

import numpy as np                                        # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import g as G, gscore as GS, runner as RN, sim as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent                    # raw files, models and new output: SNAExperiment/results, not the archive
OUT, MODELS = ROOT / "results" / "G5_checks", ROOT / "results" / "G1_dry_run"      # its models; built there when missing
V, SEED0, DRAWS = ("observer", "first_hop", "validator", "content_server"), 2_492_000_000, 8
PAIRS = (("G1_bundle_mixed", "G5_unlinked"), ("G1_bundle_mixed_decoys", "G5_unlinked_decoys"))


def same_job(a):
    pair, k = a
    d = []
    for c in pair:
        run = S.simulate(G.config(c, 10), SEED0 + k)
        d.append(GS.decide(run, GS.scores(run, G.models(MODELS, c, 10)[0], V), np.random.default_rng([k, 0])))
    return pair, {v: (int((d[0]["v"][v]["pick"] != d[1]["v"][v]["pick"]).sum()), d[0]["v"][v]["pick"].size) for v in V}


def same(pool):
    R, L = pool(same_job, [(p, k) for p in PAIRS for k in range(400)]), []
    for p in PAIRS:
        r = [o for q, o in R if q == p]
        L += [f"{p[1]:20s}{v:15s} 400 runs, ties broken alike: {sum(o[v][0] for o in r)} of {sum(o[v][1] for o in r):,} names differ" for v in V]
    return L


def ties_job(a):
    c, k = a
    run = S.simulate(G.config(c, 10), SEED0 + 10_000 + k)
    sc = GS.scores(run, G.models(MODELS, c, 10)[0], ("observer",))
    top = np.sort(sc["observer"][0], 1)[:, -2:]
    t = [GS.tally(GS.decide(run, sc, np.random.default_rng([k, 1 + i])), "observer") for i in range(DRAWS)]
    return c, int((top[:, 0] == top[:, 1]).sum()), top.shape[0], [float(x[1].sum()) for x in t], float(t[0][0].sum())


def ties(pool):
    n, L, rng = 3000, [], np.random.default_rng(0)
    R = pool(ties_job, [(p[0], k) for p in PAIRS for k in range(n)])
    for p in PAIRS:
        r = [x for x in R if x[0] == p[0]]
        tied, runs = sum(x[1] for x in r), sum(x[1] > 0 for x in r)
        hit, rec = np.array([x[3] for x in r]), np.array([x[4] for x in r])
        swing = hit.max(1) - hit.min(1)
        L.append(f"{p[0]}: {n} runs. {tied:,} of {sum(x[2] for x in r):,} batches tie for the first place, all in {runs} runs. One run moves by up to {swing.max():.0f} records")
        d = np.empty(20_000)                             # 400 runs as in the full run, each cell with its own order
        for i in range(d.size):
            s = rng.integers(0, n, 400)
            a, b = rng.integers(0, DRAWS, (2, 400))
            d[i] = 100 * (hit[s, a].sum() - hit[s, b].sum()) / rec[s].sum()
        L.append(f"  two cells of 400 runs differ by {np.abs(d).mean():.3f} points on average, by more than 0.10 in {100 * (np.abs(d) > 0.10).mean():.1f}% of the cases, "
                 f"by 0.12 or more in {100 * (np.abs(d) >= 0.12).mean():.1f}%, at most {np.abs(d).max():.2f}")
    return L


def raw(pool):
    L = []
    for p in PAIRS:
        a, b = ({r["run"]: r for r in RN.load(ROOT / "results" / e, G.rec_name(c, 10))} for e, c in zip(("G1", "G5"), p))
        if not a or not b:
            return ["The raw files of results/G1 and results/G5 are not here."]
        for v in V[:3]:
            n = diff = tie = 0
            runs, moved = set(), 0.0
            for k in sorted(set(a) & set(b)):
                x, y = a[k]["v"][v], b[k]["v"][v]
                m = x["pick"] != y["pick"]
                n, diff = n + m.size, diff + int(m.sum())
                tie += int((m & (x["conf"] == y["conf"]) & (x["conf"] <= 0.5)).sum())
                if m.any():
                    runs.add(k)
                moved += GS.tally(b[k], v)[1].sum() - GS.tally(a[k], v)[1].sum()
            L.append(f"{p[1]:20s}{v:12s} {diff} of {n:,} names differ, in {len(runs)} runs. {tie} of them are exact ties (the same share of the posterior in both cells). "
                     f"The difference is {moved:+.0f} records")
    return L


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("check", choices=("same", "ties", "raw"))
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    if a.check != "raw":
        for p in PAIRS:
            G.models(MODELS, p[0], 10)
    with Pool(a.workers) as p:
        L = globals()[a.check](lambda f, x: p.map(f, x, chunksize=8))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{a.check}.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
