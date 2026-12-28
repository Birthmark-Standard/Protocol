"""Checks behind RESULTS_H.md, written after the full run. No predictions, and scratch seeds unless a line says otherwise.

    python check_h.py item4 [--workers 4]       the cell that failed item 4: the observer of every link, 10 devices and 103 decoys.
                                                Its 200 evaluation runs one by one, then 1,000 runs on scratch seeds
    python check_h.py capacity                  how many captures wait, by the number of 24-hour places in a bundle. From the capture law
                                                alone: 12,000 devices, 9 days, always online
    python check_h.py places [--workers 4]      H2_delay_off20_7d with 30 devices and 2, 3 and 5 places: linked records, waiting, the peak

Each writes results/H_checks/<name>.txt. The models are built in that folder when missing (gitignored)."""
from __future__ import annotations

import argparse
import os
from functools import partial

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
from concurrent.futures import ProcessPoolExecutor                     # noqa: E402
from pathlib import Path                                               # noqa: E402

import numpy as np                                                     # noqa: E402

from sna import g as G, gscore as GS, h as H, hscore as HS, sim as S    # noqa: E402

OUT = Path(__file__).resolve().parent / "results" / "H_checks"
DAY = 86400.0


def share(num, den):
    """The sum of num over that of den, with a 95% interval from resampling runs, in percent."""
    num, den = np.asarray(num, float), np.asarray(den, float)
    b = np.random.default_rng(0).integers(0, num.size, (4000, num.size))
    lo, hi = np.percentile(num[b].sum(1) / den[b].sum(1), [2.5, 97.5])
    return f"{100 * num.sum() / den.sum():.2f}% [{100 * lo:.2f}, {100 * hi:.2f}]"


# --------------------------------------------------------------------------- item 4
def item4_run(k, evaluation):
    cid, N = "H1_decoys", 10
    c = H.Cell("H1", "decoys", (N,), 1, opts=dict(vantages=("observer", "every_link")), decoys=True)
    run = S.simulate(H.config(cid, N), H.eval_seed(N, k) if evaluation else 2_550_000_000 + k)
    rec = H.score_run(run, c, *H.models(OUT, cid, N), [H.PICK_SEED, list(H.REG).index(cid), N, k])
    t = GS.tally(rec, "every_link")
    return t[0][:N], t[1][:N], run.bundles["captures"][:N] / run.cfg.horizon_s * 3600, t[2][:N], t[3][:N], t[2].sum(), np.bincount(rec["pub_dev"], minlength=N)[:N]     # the last: all that it published, scored or not


def item4(workers):
    H.models(OUT, "H1_decoys", 10)
    L = ["The observer of every link, 10 devices and 103 system decoys. A plain guess is 0.88%"]
    for evaluation, n in ((True, 200), (False, 1000)):
        with ProcessPoolExecutor(workers) as ex:
            R = list(ex.map(partial(item4_run, evaluation=evaluation), range(n), chunksize=4))
        rec, hit = np.array([r[0].sum() for r in R]), np.array([r[1].sum() for r in R])
        o = np.argsort(-hit)
        L += ["", f"{'Evaluation' if evaluation else 'Scratch'} seeds, {n} runs, {int(rec.sum()):,} records", f"  named: {share(hit, rec)}",
              f"  the device it names is the source of {int(hit.sum())} records. {int((hit == 0).sum())} runs have none of them, and one run has {int(hit[o[0]])}, of its {int(rec[o[0]])} records. That run's busiest device takes {R[o[0]][2].max():.0f} captures an hour",
              "  there it names that device on {:.0f}% of its own records and {:.0f}% of all others. When it names the device, it is the source {:.1f}% of the time. The device has {:.1f}% of the run's records".format(
                  *(lambda r, j: (100 * r[1][j] / r[0][j], 100 * (r[3] - r[4])[j] / (r[5] - r[6][j]), 100 * r[4][j] / r[3][j], 100 * r[6][j] / r[5]))(R[o[0]], int(R[o[0]][2].argmax())))]
        L += [f"  without the {k} run{'s' if k > 1 else ''} with the most: {share(np.delete(hit, o[:k]), np.delete(rec, o[:k]))}" for k in (1, 2, 3)]
        a, b, c = (np.concatenate([r[i] for r in R]) for i in range(3))
        for name, m in (("up to 10.3 captures an hour", c <= G.TOP5), ("10.3 to 20.1", (c > G.TOP5) & (c <= G.TOP1)), ("more than 20.1", c > G.TOP1)):
            q = np.split(m, len(R))
            own = share([r[1][i].sum() for r, i in zip(R, q)], [r[0][i].sum() for r, i in zip(R, q)])
            other = share([(r[3] - r[4])[i].sum() for r, i in zip(R, q)], [(r[5] - r[6])[i].sum() for r, i in zip(R, q)])     # all records of the run but its own
            right, named = sum(r[4][i].sum() for r, i in zip(R, q)), sum(r[3][i].sum() for r, i in zip(R, q))
            L.append(f"  devices with {name}: {int(m.sum())} devices, {int(a[m].sum())} records. Named on {own} of their own records, and on {other} of all others. "
                     f"When it names one of them, that device is the source {100 * right / named:.1f}% of the time")
    return L


# --------------------------------------------------------------------------- the 24-hour places
def capacity(workers):
    cfg = H.config("H1_single", 300).with_(measure_s=9 * DAY, warmup_len=0.0, cooldown_len=0.0)
    C = []
    for i in range(40):
        w = S.World(cfg, 2_515_000_000 + i)
        t, src = S._workload(w, cfg.real_rate, 300, False, "W2", True)
        C.append(np.bincount((t // 900).astype(int) * 300 + src, minlength=864 * 300).reshape(864, 300))
    C = np.concatenate(C, 1)
    day, A = C.sum(0) / 9, np.cumsum(C, 0)
    L = [f"{C.shape[1]:,} devices, {day.mean():.0f} captures a day on average. Captures of the first 7 days, seen 2 days after them"]
    for places in (2, 3, 4, 5, 6, 8):
        q, B = np.zeros(C.shape[1]), np.zeros(C.shape)
        for k in range(864):
            q += C[k]
            s = np.minimum(q, places)
            q -= s
            B[k] = s
        B = np.cumsum(B, 0)
        over = day > places * 96
        L.append(f"  {places} places, {places * 96} a day: {100 * over.mean():.1f}% of devices take more, with {100 * day[over].sum() / day.sum():.0f}% of all captures. "
                 f"Still waiting {100 * np.maximum(A[671] - B[-1], 0).sum() / A[671].sum():.1f}%")
    return L


CID, N = "H2_delay_off20_7d", 30


def places_models(p):
    c = H.config(CID, N).with_(delay_slots=p)
    return (HS.build_models(H.model_config(c), 2_540_000_000, 24),
            HS.bundle_weights(c.with_(devices=100, real_rate=100 * H.CAPTURES_H / 3600, measure_s=DAY, bundle_fill=False), [2_541_000_000 + k for k in range(20)]))


def places_run(a):
    p, k, (m, wt) = a
    run = S.simulate(H.config(CID, N).with_(delay_slots=p), 2_542_000_000 + k)
    rec = H.score_run(run, H.REG[CID], m, wt, None, [9, k])
    x = H.server_load(run)["content"]["profile"]
    return p, {v: rec["linked"][v][50][:2] for v in rec["linked"]}, int(run.bundles["late"].sum()), rec["dev"].size, (rec["us"][rec["batch"]] - rec["t0"]).sum() / 3600, x[:120].max() / x[120:].mean()


def places(workers):
    P_, n = (2, 3, 5), 24
    with ProcessPoolExecutor(workers) as ex:
        M = dict(zip(P_, ex.map(places_models, P_)))
        R = list(ex.map(places_run, [(p, k, M[p]) for p in P_ for k in range(n)]))
    L = [f"{CID}, {N} devices, {n} runs each, 24 model runs. A plain guess is 3.33%"]
    for p in P_:
        X = [r for r in R if r[0] == p]
        L += [f"  {p} places: {100 * sum(r[2] for r in X) / sum(r[2] + r[3] for r in X):.1f}% of the week's captures had not left by the end, {sum(r[4] for r in X) / sum(r[3] for r in X):.1f} hours to publication "
              f"for the others, and {np.mean([r[5] for r in X]):.1f} times the normal rate in the peak minute at the content servers",
              *(f"    50 linked records, {G.V_LABEL.get(v, v)}: {share([r[1][v][1] for r in X], [r[1][v][0] for r in X])}" for v in ("observer_informed", "validator_informed", "every_link"))]
    return L


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=("item4", "capacity", "places"))
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    text = "\n".join({"item4": item4, "capacity": capacity, "places": places}[a.what](a.workers)) + "\n"
    (OUT / f"{a.what}.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
