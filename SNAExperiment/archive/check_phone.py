"""How often may phones miss a bundle before the design stops holding? The check behind PHONE_TEST.md, on scratch seeds.

    python check_phone.py --R 30|100 [--runs 12] [--workers 2] [--cases 0 1 ...]      writes results/phone_checks/limits_R<R>.txt

The final design with the 24-hour delay setting on, 7 days, 50 linked photos, the passive observer that knows which bundles
each phone missed. Phones are offline 5% to 60% of the time on average, in outages of 2 or 8 hours on average. G7 has 5% and 20%."""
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
from sna import g as G, sim as S                          # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results" / "phone_checks"
SEED0 = 2_504_000_000
CASES = ((0.05, 2), (0.05, 8), (0.20, 2), (0.40, 2), (0.60, 2), (0.20, 8), (0.40, 8), (0.60, 8))
CID = {}
for _s, _h in CASES:
    _c = G.Cell("G7", f"phone_off{round(100 * _s)}_{_h}h", (30, 100),
                kw=dict(G.FINAL, **G.DELAY24, offline_share=_s, offline_mean_s=3600.0 * _h),
                opts=dict(vantages=("observer",), Ks=(1, 50), window=7 * G.DAY))
    G.REG[_c.id] = _c
    CID[_s, _h] = _c.id


def empty_days(run):
    """The share of 24-hour windows, one per mark, in which a phone sent no bundle at all; and the share of bundles missed."""
    b, c = run.bundles, run.cfg
    t0, t1 = c.warmup_s, c.warmup_s + c.measure_s
    m = np.arange(np.ceil((t0 - c.release_phase_s) / G.DAY) + 1, np.floor((t1 - c.release_phase_s) / G.DAY) + 1) * G.DAY + c.release_phase_s - c.release_lead_s
    empty = [~((b["T"] > e - G.DAY) & (b["T"] <= e) & b["sent"]).any(1) for e in m]
    inside = (b["T"] >= t0) & (b["T"] < t1)
    return float(np.mean(empty)), float(1 - (b["sent"] & inside).sum() / inside.sum())


def job(a):
    cid, R, k = a
    c = G.REG[cid]
    run = S.simulate(G.config(cid, R), SEED0 + 1000 * R + k)
    rec = dict(run=k, cell=cid, R=R, sim_seconds=0.0, score_seconds=0.0, peak_rss_gb=G.F.peak_rss_gb(), traffic=G.traffic_stats(run))
    rec["days"] = empty_days(run)
    rec.update(G.score_run(run, c, *G.models(OUT, cid, R), [k, int(R)], G.filler_model(OUT, cid, R)))
    return cid, R, rec


def pct(r):
    return f"{100 * r['caught']:5.1f}% [{100 * r['caught_lo']:.1f}, {100 * r['caught_hi']:.1f}]"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=12)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--R", type=int, required=True, choices=(30, 100))
    ap.add_argument("--cases", type=int, nargs="*", default=None, help="positions in CASES; the other lines of the file stay")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    L = [__doc__.strip().splitlines()[0], ""]
    for R in (a.R,):
        for case in CASES if a.cases is None else [CASES[i] for i in a.cases]:
            cid = CID[case]
            G.models(OUT, cid, R)
            G.filler_model(OUT, cid, R)
            with Pool(a.workers) as p:
                recs = p.map(job, [(cid, R, k) for k in range(a.runs)], chunksize=1)
            X = G.cell_rows([r for _, _, r in recs], cid, R)
            t = {(r["K"], r["group"]): r for r in X if r["kind"] == "linked" and r["vantage"] == "observer_informed"}
            cost = next(r for r in X if r["kind"] == "cost" and r["group"] == "all")
            days, miss = np.mean([r["days"] for _, _, r in recs], 0)
            L.append(f"R={R:<4d}offline {100 * case[0]:.0f}%, outages {case[1]} h | missed {100 * miss:.1f}% | days without a bundle {100 * days:.1f}% | K=1 {pct(t[1, 'all'])} | K=50 {pct(t[50, 'all'])} | K=50, missed over 10% "
                     f"{pct(t[50, 'missed over 10%'])} | {cost['publish_min'] / 60:.1f} h | {max(r['peak_rss_gb'] for _, _, r in recs):.1f} GB")
            print(L[-1], flush=True)
    f = OUT / f"limits_R{a.R}.txt"
    new = {x.split(" |")[0]: x for x in L[2:]}
    old = {x.split(" |")[0]: x for x in f.read_text(encoding="utf-8").splitlines()[2:]} if a.cases is not None and f.exists() else {}
    L = L[:2] + [v for _, v in sorted({**old, **new}.items(), key=lambda q: (q[0].split("outages")[1], float(q[0].split("offline")[1].split("%")[0])))]
    f.write_text("\n".join(L) + "\n", encoding="utf-8")
