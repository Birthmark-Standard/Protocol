"""Does the 15-minute schedule hold where G4 did not look? The checks behind RESULTS_G4.md, on scratch seeds that no G run uses.

    python check_g4.py day|small|delay|linked|filler [--workers 3]      writes results/G4_checks/<name>.txt

The schedule is all15_p30: 30 packets every 15 minutes, marks and registry batches every 15 minutes, unlinked filler.
day     waits over whole days, 200 runs at R = 100, for this schedule, the same with 60 packets, and the locked one
small   10 and 30 phones: every attacker, 200 runs each, without system decoys
delay   the 24-hour delay setting on top of it: 7 days, phones offline 5% of the time, 30 and 100 phones, 20 runs each
linked  the same without the delay setting, at R = 100, 20 linked photos: the pair of G2_off5_7d and G2_off5_all15_7d
filler  the filler test at R = 100, 80 runs"""
from __future__ import annotations

import sys
import argparse
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
from multiprocessing import Pool                          # noqa: E402
from pathlib import Path                                  # noqa: E402

import numpy as np                                        # noqa: E402

import check_g1 as Q                                      # noqa: E402  (the queue)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import g as G, sim as S                          # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results" / "G4_checks"
SEED0 = 2_501_000_000
KW = dict(G.UNLINKED, **G.schedule(15, 10))
for _c in (G.Cell("G4", "check_small", (10, 30), kw=KW, opts=dict(vantages=G.ALL_V)),
           G.Cell("G6", "check_delay", (30, 100), kw=dict(G.OFF5, delay_share=1.0, delay_every_s=G.DAY, **G.schedule(15, 10)),
                  opts=dict(vantages=("observer", "validator"), Ks=(20, 50), window=7 * G.DAY)),
           G.Cell("G2", "check_linked", (100,), kw=dict(G.OFF5, **G.schedule(15, 10)),
                  opts=dict(vantages=("observer", "validator"), Ks=(20, 50), window=7 * G.DAY)),
           G.Cell("G3", "check_filler", (100,), kw=KW, opts=dict(vantages=("observer", "validator"), classify=""))):
    G.REG[_c.id] = _c


def job(a):
    cid, R, k = a
    c = G.REG[cid]
    run = S.simulate(G.config(cid, R), SEED0 + 1000 * R + k)
    rec = dict(run=k, cell=cid, R=R, sim_seconds=0.0, score_seconds=0.0, peak_rss_gb=G.F.peak_rss_gb(), traffic=G.traffic_stats(run))
    rec.update(G.score_run(run, c, *G.models(OUT, cid, R), [k, int(R)], G.filler_model(OUT, cid, R)))
    return cid, R, rec


def rows(pool, cid, Rs, n):
    for R in Rs:                                          # the parent builds every model, then the workers load them
        G.models(OUT, cid, R)
        G.filler_model(OUT, cid, R)
    recs = pool(job, [(cid, R, k) for R in Rs for k in range(n)])
    return {R: G.cell_rows([r for _, q, r in recs if q == R], cid, R) for R in Rs}


def pct(r, hi="caught_hi"):
    return f"{100 * r['caught']:.2f}% [{100 * r['caught_lo']:.2f}, {100 * r[hi]:.2f}]"


def small(pool):
    L = []
    for R, X in rows(pool, "G4_check_small", (10, 30), 200).items():
        L += [f"R={R:<3d}{r['vantage']:15s} {pct(r)}, {r['caught'] / r['guess']:.2f} times a guess" for r in X if r["kind"] == "rate" and r["group"] == "all"]
    return L


def delay(pool):
    L = []
    for R, X in rows(pool, "G6_check_delay", (30, 100), 20).items():
        t = {(r["vantage"], r["group"]): r for r in X if r["kind"] == "linked" and r["K"] == 50}
        L += [f"R={R:<4d}{v:19s} K=50 | " + " | ".join(f"{g}: {pct(t[v, g], 'bar_hi')} {t[v, g]['verdict']}" for g in ("all", "missed 2% to 10%", "missed over 10%"))
              for v in ("observer_informed", "validator_informed")]
    return L


def linked(pool):
    X = rows(pool, "G2_check_linked", (100,), 20)[100]
    return [f"R=100 {r['vantage']:19s} K={r['K']}: {pct(r)}" for r in X if r["kind"] == "linked" and r["group"] == "all" and "informed" in r["vantage"]]


def filler(pool):
    X = rows(pool, "G3_check_filler", (100,), 80)[100]
    return [f"{r['party']:15s}{r['level']:7s}{r['auc']:.4f} [{r['auc_lo']:.4f}, {r['auc_hi']:.4f}]" for r in X if r["kind"] == "filler"] + [
        f"{r['vantage']:19s}all records: {pct(r)}, {r['caught'] / r['guess']:.2f} times a guess" for r in X if r["kind"] == "rate" and r["group"] == "all"]


SCHEDULES = {"60 packets / 30 min, hourly (locked)": (20, 1800, 3600), "30 / 15, every 15 min": (10, 900, 900), "60 / 15, every 15 min": (20, 900, 900)}


def day_job(k):
    cfg = G.config("G1_none_mixed", 100).with_(warmup_len=G.DAY, measure_s=G.DAY, cooldown_len=G.DAY)
    s = S.simulate(cfg, SEED0 + 900_000 + k).subs
    own = S.real_capture(s)
    t, d, rng, out = s["t0"][own], s["src"][own], np.random.default_rng(k), []
    for i in range(cfg.real_devices):
        x = np.sort(t[d == i])
        w = (x >= G.DAY) & (x < 2 * G.DAY)
        u, row = rng.random(), dict(n=int(w.sum()))
        for name, (cap, step, every) in SCHEDULES.items():
            if w.any():
                dep = Q.departures(x, cap, step, u * step)
                ph = 2100.0 % every                        # the first mark at least 15 minutes ahead, the batch 25 minutes after it
                row[name] = (np.ceil((dep + 900.0 - ph) / every) * every + ph + 1500.0 - x)[w] / 60
        out.append(row)
    return out


def day(pool):
    R = [y for z in pool(day_job, range(200)) for y in z]
    n = np.array([r["n"] for r in R])
    top, L = n >= np.percentile(n, 99), [f"{n.size:,} phone-days. Minutes from photo to publication, by the schedule alone (the holds on the way can add a batch). "
                                         "top: the 1% of phones with the most photos"]
    for name in SCHEDULES:
        q = [r.get(name, np.zeros(0)) for r in R]
        a, t = np.concatenate(q), np.concatenate([x for x, z in zip(q, top) if z])
        L.append(f"{name:37s} mean {a.mean():5.1f}  95% {np.percentile(a, 95):5.1f} | top mean {t.mean():5.1f}  95% {np.percentile(t, 95):5.1f} | photos over 3 h {100 * (a > 180).mean():.2f}% | "
                 f"phones with a photo over 3 h {100 * np.mean([x.max(initial=0) > 180 for x in q]):.2f}%")
    return L


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("check", choices=("day", "small", "delay", "linked", "filler"))
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    with Pool(a.workers) as p:
        L = globals()[a.check](lambda f, x: p.map(f, x, chunksize=1))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{a.check}.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
