"""The checks behind RESULTS_G1.md, all on scratch seeds that no G run uses. Reads no raw file of the full run.

    python check_g1.py scorer|queue|late [--workers 4]      writes results/G1_checks/<name>.txt

scorer  G1_none_w0_decoys at R = 300, the passive observer and the validator: the dry run's 40 runs with F1's scorer and with
        the new one, then 300 fresh runs with G1's warm-up and 300 with F1's.
queue   how long photos wait for a bundle over a whole day, at the locked size and at others. 200 runs at R = 100, 24 hours
        scored, 24 hours before and after. Captures come from the arm without a mechanism, which has the same capture law.
late    G1_bundle_mixed at R = 300 with 12 more hours after the scored window: is a photo that the normal run leaves
        unpublished named more often? 480 runs."""
from __future__ import annotations

import sys
import argparse
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
from functools import partial                                          # noqa: E402
from multiprocessing import Pool                                       # noqa: E402
from pathlib import Path                                               # noqa: E402

import numpy as np                                                     # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import attacks as AT, f as F, g as G, gscore as GS, sim as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent                    # raw files, models and new output: SNAExperiment/results, not the archive
OUT = ROOT / "results" / "G1_checks"
MODELS = ROOT / "results" / "G1_dry_run"                               # its models; built there when missing (gitignored)
DAY = 86400.0


# --------------------------------------------------------------------------- scorer
W0 = "G1_none_w0_decoys"
FRESH = {("observer", "G1 warm-up"): 2_490_000_000, ("observer", "F1 warm-up"): 2_495_000_000,
         ("validator", "G1 warm-up"): 2_491_000_000, ("validator", "F1 warm-up"): 2_496_000_000}


def scorer_job(a):
    v, kind, k = a
    m = G.models(MODELS, W0, 300)[0]
    cfg = F.config("F1_off_w0", 300) if kind == "F1 warm-up" else G.config(W0, 300)
    run = S.simulate(cfg, G.dry_seed(300, k) if kind == "dry run" else FRESH[v, kind] + k)
    r, c, _, _ = GS.tally(GS.decide(run, GS.scores(run, m, (v,)), np.random.default_rng([1, k])), v)
    old = (0.0, 1.0)
    if kind == "dry run":
        t = AT.compute(run, m, np.random.default_rng([2, k]), vantages=(v,))[v]
        old = float(t["dev_v_correct"].sum()), float(t["sub"].size)
    return v, kind, float(c.sum()), float(r.sum()), *old


def scorer(pool):
    jobs = [(v, kind, k) for v in ("observer", "validator") for kind, n in (("dry run", 40), ("G1 warm-up", 300), ("F1 warm-up", 300))
            for k in range(n)]
    G.models(MODELS, W0, 300)
    rows, rng, out = pool(scorer_job, jobs), np.random.default_rng(0), []
    for v in ("observer", "validator"):
        for kind in ("dry run", "G1 warm-up", "F1 warm-up"):
            x = np.array([r[2:] for r in rows if r[:2] == (v, kind)])
            for name, i in (("new scorer", 0), ("F1's scorer", 2))[:2 if kind == "dry run" else 1]:
                b = rng.integers(0, len(x), (4000, len(x)))
                lo, hi = np.percentile(x[b, i].sum(1) / x[b, i + 1].sum(1), [2.5, 97.5])
                out.append(f"{v:10s}{kind:11s}{name:12s}{len(x):4d} runs  {100 * x[:, i].sum() / x[:, i + 1].sum():.3f}% [{100 * lo:.3f}, {100 * hi:.3f}]")
    return out


# --------------------------------------------------------------------------- queue
SIZES = {"60 packets / 30 min (locked)": (20, 1800), "90 / 30": (30, 1800), "120 / 30": (40, 1800), "60 / 15": (20, 900),
         "30 / 15": (10, 900), "120 / 60": (40, 3600)}


def departures(t, cap, step, phase):
    """First in, first out: the bundle of each capture (sorted times t)."""
    out, cur, used = np.empty(t.size, np.int64), -10 ** 9, 0
    for j, f in enumerate(np.floor((t - phase) / step).astype(np.int64) + 1):
        if f > cur:
            cur, used = f, 0
        elif used >= cap:
            cur, used = cur + 1, 0
        used += 1
        out[j] = cur
    return phase + step * out


def published(dep):
    """The hourly mark (35 past, at least 15 min ahead), then the batch on the hour."""
    return np.ceil((dep + 900.0 - 2100.0) / 3600.0) * 3600.0 + 2100.0 + 1500.0


def queue_job(k):
    cfg = G.config("G1_none_mixed", 100).with_(warmup_len=DAY, measure_s=DAY, cooldown_len=DAY)
    s = S.simulate(cfg, 2_481_000_000 + k).subs
    own = S.real_capture(s)
    t, d, rng, out = s["t0"][own], s["src"][own], np.random.default_rng(k), []
    for i in range(cfg.real_devices):
        x = np.sort(t[d == i])
        w = (x >= DAY) & (x < 2 * DAY)
        row = dict(n=int(w.sum()), hour=0)
        if w.any():
            row["hour"] = int((np.searchsorted(x, x[w] + 3600.0) - np.nonzero(w)[0]).max())
            u = rng.random()
            for name, (cap, step) in SIZES.items():
                dep = departures(x, cap, step, u * step)
                row[name] = (dep - x)[w] / 60, (published(dep) - x)[w] / 60
        out.append(row)
    return out


def queue(pool):
    R = [y for z in pool(queue_job, range(200)) for y in z]
    n = np.array([r["n"] for r in R])
    q = np.percentile(n, [50, 90, 99, 99.9, 100])
    out = [f"{n.size:,} phone-days. Photos a day: median {q[0]:.0f}, 90% {q[1]:.0f}, 99% {q[2]:.0f}, 99.9% {q[3]:.0f}, most {q[4]:.0f}",
           f"Phones with more than 40 photos in their busiest hour: {100 * np.mean([r['hour'] > 40 for r in R]):.2f}%",
           f"Phones with more than 960 photos a day (40 an hour, all day): {100 * (n > 960).mean():.3f}%",
           "Minutes from photo to publication. top: the 1% of phones with the most photos that day"]
    top, none = n >= np.percentile(n, 99), (np.zeros(0),) * 2
    for name, (_, step) in SIZES.items():
        W, Q = zip(*(r.get(name, none) for r in R))
        a, t = np.concatenate(Q), np.concatenate([x for x, z in zip(Q, top) if z])
        worst = np.array([x.max(initial=0) for x in Q])
        waited = np.mean([x.max(initial=0) > step / 60 for x in W])
        out.append(f"{name:29s} mean {a.mean():5.1f}  95% {np.percentile(a, 95):5.1f}  99% {np.percentile(a, 99):5.1f} | top mean {t.mean():5.1f}  95% "
                   f"{np.percentile(t, 95):5.1f} | photos over 3 h {100 * (a > 180).mean():.2f}%  over 12 h {100 * (a > 720).mean():.2f}% | phones that ever "
                   f"queue {100 * waited:.2f}%  with a photo over 3 h {100 * (worst > 180).mean():.2f}%")
    return out


# --------------------------------------------------------------------------- late
CID, LATE_V = "G1_bundle_mixed", ("observer", "validator", "gatekeeper", "content_server")


def late_job(k):
    base = G.config(CID, 300)
    cfg, end, seed = base.with_(cooldown_len=base.cooldown_len + 12 * 3600), base.horizon_s, 2_482_000_000 + k
    s = S.simulate(cfg.with_(bundle_fill=False), seed).subs            # filler moves no real packet
    scored = S.real_capture(s) & (s["t0"] >= cfg.warmup_s) & (s["t0"] < cfg.warmup_s + cfg.measure_s)
    if not (scored & (s["dep"] >= end)).any():
        return None
    run = S.simulate(cfg, seed)
    d = GS.decide(run, GS.scores(run, G.models(MODELS, CID, 300)[0], LATE_V), np.random.default_rng([3, k]))
    late = d["dep"] >= end
    out = dict(photos=int(late.sum()), phones=np.unique(d["dev"][late]).size, pairs=len(set(zip(d["dev"][late], d["batch"][late]))))
    for v in LATE_V:
        p = d["v"][v]
        if v == "content_server":
            q = late[p["row"]]
            out[v] = int((p["pick"][q] == d["dev"][p["row"]][q]).sum()), int(q.sum())
        else:
            c = p["pick"][:, d["batch"][late].astype(np.int64)] == d["dev"][late]
            out[v] = int(c.sum()), c.size
    return out


def late(pool):
    G.models(MODELS, CID, 300)
    R = [r for r in pool(late_job, range(480)) if r]
    s = lambda k: sum(r[k] for r in R)                                                   # noqa: E731
    return [f"480 runs, {len(R)} with a photo that the normal run would leave unpublished: {s('photos')} photos of {s('phones')} phones, "
            f"in {s('pairs')} pairs of phone and batch"] + [f"{v:15s} named {sum(r[v][0] for r in R)} of {sum(r[v][1] for r in R)}" for v in LATE_V]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("check", choices=("scorer", "queue", "late"))
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    with Pool(a.workers) as p:
        lines = globals()[a.check](partial(p.map, chunksize=1))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{a.check}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
