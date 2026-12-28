"""Does a 24-hour mark protect the phones that miss many bundles? The check behind RESULTS_G2.md, on scratch seeds.

    python check_g2.py [--runs 12] [--workers 3]      writes results/G2_checks/marks.txt

7 days, phones offline 5% or 20% of the time, 30 and 100 phones, 50 photos known to share a phone. The delay setting is on for
every phone, with marks 12 hours apart (the design) and 24 hours apart. Both on the same runs' captures. About 5 GB a run."""
from __future__ import annotations

import sys
import argparse
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
from multiprocessing import Pool                          # noqa: E402
from pathlib import Path                                  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import g as G, sim as S                          # noqa: E402

ROOT = Path(__file__).resolve().parent.parent                    # raw files, models and new output: SNAExperiment/results, not the archive
OUT = ROOT / "results" / "G2_checks"
SEED0 = 2_493_000_000
CELLS = {}
for _o, _kw in (("off5", G.OFF5), ("off20", G.OFF20)):
    for _h in (12, 24):
        c = G.Cell("G2", f"check_{_o}_{_h}h", (30, 100), kw=dict(_kw, delay_share=1.0, delay_every_s=_h * 3600.0),
                   opts=dict(vantages=("observer", "validator"), Ks=(20, 50), window=7 * G.DAY))
        CELLS[c.id] = G.REG[c.id] = c


def job(a):
    cid, R, k = a
    c, cfg = G.REG[cid], G.config(cid, R)
    run = S.simulate(cfg, SEED0 + 1000 * R + k)
    rec = dict(run=k, cell=cid, R=R, sim_seconds=0.0, score_seconds=0.0, peak_rss_gb=G.F.peak_rss_gb(), traffic=G.traffic_stats(run))
    rec.update(G.score_run(run, c, *G.models(OUT, cid, R), [k, R]))
    return cid, R, rec


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=int, default=12)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    jobs = [(cid, R, k) for cid in CELLS for R in (100, 30) for k in range(a.runs)]
    with Pool(a.workers, maxtasksperchild=8) as p:
        p.map(_build, [(cid, R) for cid in CELLS for R in (100, 30)], chunksize=1)
        recs = p.map(job, jobs, chunksize=1)
    L = [f"{a.runs} runs of 7 days each. 50 photos known to share a phone, a passive observer that knows which bundles each phone missed"]
    for R in (30, 100):
        for cid in CELLS:
            rows = G.cell_rows([r for c, q, r in recs if (c, q) == (cid, R)], cid, R)
            t = {r["group"]: r for r in rows if r["kind"] == "linked" and r["vantage"] == "observer_informed" and r["K"] == 50}
            w = next(r for r in rows if r["kind"] == "cost" and r["group"] == "all")["publish_min"] / 60
            L.append(f"R={R:<4d}{cid[9:]:10s} publication after {w:4.1f} h | " + " | ".join(
                f"{g}: {100 * t[g]['caught']:5.2f}% [{100 * t[g]['caught_lo']:.2f}, {100 * t[g]['bar_hi']:.2f}]" for g in ("all", "missed under 2%", "missed 2% to 10%", "missed over 10%")))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "marks.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def _build(a):
    G.models(OUT, *a)


if __name__ == "__main__":
    main()
