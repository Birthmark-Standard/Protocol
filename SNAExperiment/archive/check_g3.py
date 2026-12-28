"""How much recognizable filler can the bundle bear? The check behind RESULTS_G3.md, on scratch seeds that no G run uses.

    python check_g3.py [--runs 1000] [--workers 4]      writes results/G3_checks/share.txt

The locked bundle at R = 100. The validator and the passive observer recognize a share of the filler, from 0 to 10%, and drop
it. Every share is scored on the same runs. The verdict is the pass bar's, on the records of the top 1% of devices."""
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
from sna import g as G, gscore as GS, sim as S            # noqa: E402

ROOT = Path(__file__).resolve().parent.parent                    # raw files, models and new output: SNAExperiment/results, not the archive
OUT, MODELS = ROOT / "results" / "G3_checks", ROOT / "results" / "G3_dry_run"      # its models; built there when missing
CID, SEED0, SHARES, V = "G1_bundle_mixed", 2_484_000_000, (0.0, 0.01, 0.02, 0.03, 0.05, 0.07, 0.10), ("validator", "observer")


def job(k):
    m, run = G.models(MODELS, CID, 100)[0], S.simulate(G.config(CID, 100), SEED0 + k)
    t = G.traffic_stats(run)
    top = t["captures"] / t["hours"] > G.TOP1
    out = {}
    for i, q in enumerate(SHARES):
        d = GS.decide(run, GS.scores(run, m, V, q, np.random.default_rng([k, i])), np.random.default_rng([k, 99]))
        for v in V:
            r, c, _, _ = GS.tally(d, v)
            out[v, q] = c[top].sum(), r[top].sum(), c.sum(), r.sum()
    pairs = np.unique(np.stack([d["dev"], d["batch"]], 1), axis=0)[:, 0]
    return out, int(top[pairs].sum())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=int, default=1000)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    G.models(MODELS, CID, 100)
    with Pool(a.workers) as p:
        R = p.map(job, range(a.runs), chunksize=2)
    guess = 1 / 103
    L = [f"{a.runs} runs at R = 100. A plain guess is {100 * guess:.2f}%. The limit is {100 * G.PASS_FACTOR * guess:.2f}%."]
    for v in V:
        for i, q in enumerate(SHARES):
            x = np.array([r[0][v, q] for r in R], float)
            top, every = G._ratio(x[:, 0], x[:, 1], [7, i]), G._ratio(x[:, 2], x[:, 3], [8, i])
            word, hi = G.verdict(top[1], top[2], sum(r[1] for r in R), guess)
            L.append(f"{v:10s} {100 * q:4.0f}% recognized   top 1%: {100 * top[0]:5.2f}% [{100 * top[1]:.2f}, {100 * hi:.2f}] {word:10s} "
                     f"all: {100 * every[0]:.2f}% [{100 * every[1]:.2f}, {100 * every[2]:.2f}]")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "share.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
