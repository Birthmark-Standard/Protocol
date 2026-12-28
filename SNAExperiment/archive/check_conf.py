"""Can an attacker tell which of its guesses are right? The paper's claim test (Appendix B.4), for the G series.

    python check_conf.py raw                        reads the raw files of results/G1, G4 and G7, read only, on the machine that
                                                    holds them, and writes results/analysis_g_conf.txt
    python check_conf.py scratch [--runs 60] [--workers 3]          the same on scratch seeds, 103 phones, to
                                                    results/conf_checks/scratch.txt

A guess is one record at one compromised node, as in the paper. Its confidence is the share of the posterior that the named
phone holds. Guesses are ranked from the most confident down. The test asks for the largest group, counted from the top, that is
right more than half the time. Records of one batch have one confidence at most vantages, so they enter the group together."""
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
from sna import g as G, runner as RN, sim as S            # noqa: E402

RES = Path(__file__).resolve().parent.parent / "results"
OUT = RES / "conf_checks"
SEED0 = 2_505_000_000
RAW = tuple(("G1", c, R) for c in ("G1_none_mixed", "G1_none_mixed_decoys", "G1_fmech_mixed", "G1_fmech_mixed_decoys") for R in (100, 300)) + (("G4", "G4_all15_p30", 100), ("G4", "G4_all15_p30", 300)) \
    + tuple(("G7", "G7_small", R) for R in (10, 30)) + tuple(("G7", "G7_control", R) for R in (100, 300))
SCRATCH = (("G1", "G1_none_mixed", 100), ("G1", "G1_fmech_mixed", 100), ("G4", "G4_all15_p30", 100), ("G7", "G7_control", 100))


def guesses(d, v):
    """One vantage of one run: (confidence, guesses, right ones), one row per group of guesses that share a confidence."""
    x, dev, batch = d["v"][v], d["dev"], d["batch"].astype(np.int64)
    if v == "content_server":
        return np.c_[x["conf"], np.ones(x["pick"].size), x["pick"] == dev[x["row"]]]
    B, rows, cs = d["us"].size, [], x.get("cs")
    for z in range(x["pick"].shape[0]):
        own = np.zeros(dev.size, bool)
        if cs is not None:                                 # the records that name this node: it uses its content arrival too
            m = cs["node"] == x["node"][z]
            own[cs["row"][m]] = True
            rows.append(np.c_[cs["conf"][m], np.ones(m.sum()), cs["pick"][m] == dev[cs["row"][m]]])
        b = batch[~own]
        rows.append(np.c_[x["conf"][z], np.bincount(b, minlength=B), np.bincount(b, weights=x["pick"][z][b] == dev[~own], minlength=B)])
    a = np.concatenate(rows)
    return a[a[:, 1] > 0]


def summary(a):
    o = np.argsort(-a[:, 0], kind="stable")
    c, n, h = a[o].T
    end = np.r_[np.nonzero(np.diff(c))[0], c.size - 1]     # equal confidences count as one step
    N, H = np.cumsum(n)[end], np.cumsum(h)[end]
    over = np.nonzero(H > 0.5 * N)[0]
    k = int(N[over[-1]]) if over.size else 0
    r, w = np.diff(np.r_[0, H]), np.diff(np.r_[0, N - H])
    auc = float((w * (np.cumsum(r) - 0.5 * r)).sum() / max(r.sum() * w.sum(), 1))
    return dict(n=int(N[-1]), rate=H[-1] / N[-1], auc=auc, top=float(c[0]), group=k, q20=int(n[c >= 0.2].sum()), h20=int(h[c >= 0.2].sum()))


def lines(name, R, parts, runs):
    L = [f"{name}, R={R}, {runs} runs"]
    for v in parts:
        s = summary(np.concatenate(parts[v]))
        L.append(f"  {v:15s} {s['n']:9d} guesses, right {100 * s['rate']:6.2f}% | ROC area {s['auc']:.3f} | highest confidence {s['top']:.3f} | stated at 0.2 or more: "
                 f"{s['q20']} ({s['h20']} right) | largest group right more than half the time: {s['group']} ({100 * s['group'] / s['n']:.3f}%)")
    return L + [""]


def of_raw(a):
    e, cid, R = a
    p = RES / e / "raw" / f"{G.rec_name(cid, R)}.pkl.gz"
    if not p.exists():
        return [f"{cid}, R={R}: no raw file at {p}", ""]
    parts, k = {}, 0
    for rec in RN.load(RES / e, G.rec_name(cid, R)):     # as the tables read them
        k += 1
        for v in rec["v"]:
            parts.setdefault(v, []).append(guesses(rec, v).astype(np.float32))
    return lines(cid, R, parts, k)


def of_scratch(a):
    cid, R, k = a
    c = G.REG[cid]
    run = S.simulate(G.config(cid, R), SEED0 + 1000 * R + k)
    rec = G.score_run(run, c, *G.models(OUT, cid, R), [k, int(R)], G.filler_model(OUT, cid, R))
    return cid, R, {v: guesses(rec, v) for v in rec["v"]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=("raw", "scratch"))
    ap.add_argument("--runs", type=int, default=60)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    L = []
    if a.mode == "raw":
        with Pool(a.workers) as p:
            for x in p.imap(of_raw, RAW):
                print("\n".join(x), flush=True)
                L += x
        out = RES / "analysis_g_conf.txt"
    else:
        OUT.mkdir(parents=True, exist_ok=True)
        for _, cid, R in SCRATCH:
            G.models(OUT, cid, R)
            G.filler_model(OUT, cid, R)
        with Pool(a.workers) as p:
            res = p.map(of_scratch, [(cid, R, k) for _, cid, R in SCRATCH for k in range(a.runs)], chunksize=1)
        for _, cid, R in SCRATCH:
            r = [x for c, q, x in res if (c, q) == (cid, R)]
            L += lines(cid, R, {v: [x[v] for x in r] for v in r[0]}, len(r))
        out = OUT / "scratch.txt"
        print("\n".join(L))
    out.write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
