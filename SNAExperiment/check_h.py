"""Checks behind RESULTS_H.md, written after the full run. No predictions, and scratch seeds unless a line says otherwise.

    python check_h.py item4 [--workers 4]       the cell that failed item 4: the observer of every link, 10 devices and 103 decoys.
                                                Its 200 evaluation runs one by one, then 1,000 runs on scratch seeds
    python check_h.py capacity                  how many captures wait, by the number of 24-hour places in a bundle. From the capture law
                                                alone: 12,000 devices, 9 days, always online
    python check_h.py places [--workers 4]      H2_delay_off20_7d with 30 devices and 2, 3 and 5 places: linked records, waiting, the peak
    python check_h.py linkconf [--workers 4]    the three H2 cells again, on their evaluation seeds: how confident the attackers with linked
                                                records are, and which devices they name. Several hours. It goes on from the finished runs
                                                when it is started again. It stops if a rate differs from results/H/tables/h.json
    python check_h.py gapweights [--workers 4]  H2_off5_7d again, on its evaluation seeds: the attackers that know the gaps, with the weights
                                                of H2 and with weights from simulated runs as long as the scored ones. It goes on from
                                                the finished runs when it is started again

Each writes results/H_checks/<name>.txt. The models are built in that folder when missing (gitignored)."""
from __future__ import annotations

import argparse
import json
import math
import multiprocessing as mp
import os
import pickle
import time
from functools import partial

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
from concurrent.futures import ProcessPoolExecutor                     # noqa: E402
from multiprocessing.connection import wait                            # noqa: E402
from pathlib import Path                                               # noqa: E402

import numpy as np                                                     # noqa: E402

from sna import g as G, gscore as GS, h as H, hscore as HS, params as P, runner as RN, sim as S    # noqa: E402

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


# --------------------------------------------------------------------------- the confidence of the attackers with linked records
LINK_CELLS = ("H2_off5_7d", "H2_delay_off5_7d", "H2_delay_off20_7d")
STORED = Path(__file__).resolve().parent / "results" / "H" / "tables" / "h.json"
RAW = OUT / "raw" / "linkconf"                                           # one file a run, gitignored
TOPS = (0.01, 0.05, 0.10, 0.25)
LINK_NAME = dict(observer="Passive observer", observer_informed="Passive observer that knows the gaps", every_link="Observer of every link", validator="Validator",
                 validator_informed="Validator that knows the gaps", content_server="Content channel server", second_relay="Second relay")
OVER10 = dict(G.MISSED)["missed over 10%"]
BOOT, BOOT_SEED = 2000, 24_000_000


def link_file(cid, N, k):
    return RAW / f"{cid}__N{N}__{k:03d}.pkl"


def link_run(cid, N, k):
    """One evaluation run: the linked part of sna.h.score_run, with the device named and the confidence. The other decisions of the
    run have random numbers of their own and are left out."""
    c, seed = H.REG[cid], [H.PICK_SEED, list(H.REG).index(cid), int(N), int(k)]
    rng = lambda j: np.random.default_rng(seed + [j])                    # noqa: E731
    m, wt, _ = H.models(OUT, cid, N)
    run = S.simulate(H.config(cid, N), H.eval_seed(N, k))
    tr = G.traffic_stats(run)
    sc = HS.scores(run, m, c.opts["vantages"], c.opts.get("filler_known", 0.0), rng(1), wt, [int(x) for x in rng(5).permutation(P.N_NODES)[:3]])
    linked = HS.linked(run, sc, c.opts["Ks"], rng(3), detail=True)
    rec = dict(run=k, hash=H.job_hash(cid, N), linked=linked, missed=tr["missed"], rate=tr["captures"] / tr["hours"], peak_gb=H.F.peak_rss_gb())
    p = link_file(cid, N, k)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_bytes(pickle.dumps(rec))
    tmp.replace(p)


def link_job(*job):
    RN.lower_priority()
    link_run(*job)


def link_load(cid, N):
    """The finished runs of a cell, or None if one is missing."""
    ps = [link_file(cid, N, k) for k in range(H.REG[cid].runs_at(N))]
    if not all(p.exists() for p in ps):
        return None
    recs = [pickle.loads(p.read_bytes()) for p in ps]
    if any(r["hash"] != H.job_hash(cid, N) for r in recs):
        raise SystemExit(f"{RAW} holds runs of {cid}, {N} devices, made under other settings. Move them away.")
    return recs


def link_reproduces(cid, N, recs):
    """Every linked row of the cell in the stored tables against these runs: the decisions and the share of right ones, in all groups
    of devices. Returns (rows compared, the differences)."""
    rows = [r for r in json.loads(STORED.read_text()) if r["kind"] == "linked" and r["cell"] == cid and r["N"] == N]
    groups = {**{g: (sel, "rate") for g, sel in G.GROUPS}, **{g: (sel, "missed") for g, sel in H.MISSED}}
    bad = []
    for r in rows:
        sel, by = groups[r["group"]]
        q = [sel(x[by])[x["linked"][r["vantage"]][r["K"]][2]] for x in recs]
        n, hit = sum(int(z.sum()) for z in q), sum(int(x["linked"][r["vantage"]][r["K"]][3][z].sum()) for x, z in zip(recs, q))
        stored = 0 if r["caught"] is None or r["decisions"] == 0 else round(r["caught"] * r["decisions"])
        if n != r["decisions"] or hit != stored:
            bad.append(f"{cid}, {N} devices, {r['vantage']}, K = {r['K']}, {r['group']}: stored {stored} of {r['decisions']}, here {hit} of {n}")
    if len(rows) != len(recs[0]["linked"]) * len(H.KS) * len(groups):
        bad.append(f"{cid}, {N} devices: {len(rows)} stored rows")
    return len(rows), bad


def link_execute(workers, say):
    """Run what is missing. A job is a process of its own, so its memory is free when it ends. Jobs run side by side as long as the
    memory allows (sna.h.need_gb), the large ones first. Each cell is compared with the stored tables as soon as its runs are there."""
    sel = [(c, N) for c in LINK_CELLS for N in H.REG[c].Ns]
    for c, N in sel:                                                     # the models first: several cells share one
        if any(not link_file(c, N, k).exists() for k in range(H.REG[c].runs_at(N))):
            H.models(OUT, c, N)
    memory = H.memory_gb(None) or 12.0
    checked, total = set(), 0

    def check():
        nonlocal total
        for x in sel:
            if x in checked or any(not link_file(*x, k).exists() for k in range(H.REG[x[0]].runs_at(x[1]))):
                continue
            n, bad = link_reproduces(*x, link_load(*x))
            if bad:
                return "These rates differ from results/H/tables/h.json. Nothing is written.\n" + "\n".join(bad[:40]) + f"\n{len(bad)} differences"
            checked.add(x)
            total += n
            say(f"linkconf: {x[0]}, {x[1]} devices: all {n} stored rows reproduce")
        return None

    first = sel[0]                                                       # one small cell alone, so that a difference shows early
    for part in ([first], sorted(sel[1:], key=lambda x: -H.need_gb(*x))):
        todo = [(*x, k) for x in part for k in range(H.REG[x[0]].runs_at(x[1])) if not link_file(*x, k).exists()]
        flying, again, n0, tick, t0 = {}, [], len(todo), time.time(), time.time()
        try:
            while todo or flying or again:
                alone = not todo and not flying and bool(again)          # a job whose process was killed runs once more, by itself
                while len(flying) < workers:
                    free = memory - sum(H.need_gb(*j[:2]) for j in flying.values())
                    i = 0 if alone else next((i for i, j in enumerate(todo) if H.need_gb(*j[:2]) <= free or not flying), None)
                    if i is None or (alone and flying):
                        break
                    job = again.pop(0) if alone else todo.pop(i)
                    pr = mp.Process(target=link_job, args=job)
                    pr.start()
                    flying[pr] = job if not alone else (*job, "alone")
                    if alone:
                        break
                    if not todo:
                        break
                wait([p.sentinel for p in flying], timeout=60)
                for pr in [p for p in flying if not p.is_alive()]:
                    pr.join()
                    job = flying.pop(pr)
                    if pr.exitcode != 0:
                        if len(job) == 4:
                            return f"{job[0]}, {job[1]} devices, run {job[2]} failed twice, the second time by itself."
                        say(f"linkconf: {job[0]}, {job[1]} devices, run {job[2]} ended with code {pr.exitcode}. It is tried again by itself")
                        again.append(job)
                why = check()
                if why:
                    return why
                if time.time() - tick > 300:
                    tick = time.time()
                    say(f"linkconf: {n0 - len(todo) - len(flying) - len(again)}/{n0} runs of this part after {(tick - t0) / 60:.0f} min")
        finally:
            for pr in flying:
                pr.terminate()
        why = check()
        if why:
            return why
    say(f"linkconf: every cell reproduces, {total:,} stored rows")
    return None


def boot_ratio(M, num, den):
    """The sum of num over that of den, over the runs, with the 2.5% and 97.5% points under the resamples M."""
    num, den = np.asarray(num, float), np.asarray(den, float)
    if den.sum() <= 0:
        return [math.nan] * 3
    d = M @ den
    q = np.where(d > 0, (M @ num) / np.maximum(d, 1e-12), np.nan)
    return [float(num.sum() / den.sum()), *(float(x) for x in np.nanpercentile(q, [2.5, 97.5]))]


def link_stats(recs, v, K, M):
    """The numbers of one attacker and one K. Every decision counts the same: three for each device with K scored records or more.
    M: how often each run is in each resample."""
    X = [r["linked"][v][K] for r in recs]
    nr = len(recs)
    run = np.repeat(np.arange(nr), [x[0] for x in X])
    d, hit, named, conf = (np.concatenate([x[i] for x in X]) for i in (2, 3, 4, 5))
    hit = hit.astype(np.int64)
    val, rank = np.unique(np.round(conf, 12), return_inverse=True)       # confidences that agree to 12 places are the same
    per = lambda q: np.bincount(run, weights=q, minlength=nr)            # noqa: E731
    out = dict(guesses=int(d.size), right_guesses=int(hit.sum()), right=boot_ratio(M, per(hit), per(np.ones(d.size))))
    # a. the ROC area, from the pairs of a right guess of one run and a wrong guess of another; equal confidence counts half
    R, W = per(hit), per(1 - hit)
    if hit.sum() and (1 - hit).sum():
        U, g = np.zeros((nr, nr)), hit == 1
        for j in range(nr):
            c = np.bincount(rank[(run == j) & ~g], minlength=val.size)
            U[:, j] = np.bincount(run[g], weights=(np.cumsum(c) - 0.5 * c)[rank[g]], minlength=nr)
        den = (M @ R) * (M @ W)
        b = np.where(den > 0, ((M @ U) * M).sum(1) / np.maximum(den, 1e-12), np.nan)
        out["auc"] = [float(U.sum() / (R.sum() * W.sum())), *(float(x) for x in np.nanpercentile(b, [2.5, 97.5]))]
    else:
        out["auc"] = [math.nan] * 3
    # b. the medians, and d. the most confident guesses: from the guesses in order, the most confident first
    o = np.argsort(-rank, kind="stable")
    so, sh, sr = rank[o], hit[o], run[o]
    end = np.r_[np.nonzero(np.diff(so))[0], so.size - 1]
    c_all, h_all = np.cumsum(np.ones(so.size)), np.cumsum(sh)

    def top(cn, ch, m):
        """Right ones among the m most confident. Guesses of one confidence at the cut count in proportion."""
        i = (cn >= m[:, None] - 1e-6).argmax(1)
        a = np.arange(m.size)
        n0, h0 = np.where(i > 0, cn[a, i - 1], 0.0), np.where(i > 0, ch[a, i - 1], 0.0)
        return h0 + (ch[a, i] - h0) * (m - n0) / np.maximum(cn[a, i] - n0, 1e-12)
    ms = [max(1, round(f * d.size)) for f in TOPS]
    tops = [[float(top(c_all[None, end], h_all[None, end].astype(float), np.array([float(m)]))[0] / m)] for m in ms]
    bt, med = [[] for _ in TOPS], [[], []]
    for a in range(0, len(M), 200):
        w = M[a:a + 200][:, sr].astype(np.float32)
        cn, ch = np.cumsum(w, 1), np.cumsum(w * sh, 1)
        for i, f in enumerate(TOPS):
            m = f * cn[:, -1].astype(float)
            bt[i].append(top(cn[:, end].astype(float), ch[:, end].astype(float), m) / m)
        for i, c in enumerate((ch, cn - ch)):
            t = c[:, -1]
            med[i].append(np.where(t > 0, val[so[(c >= 0.5 * t[:, None]).argmax(1)]], np.nan))
    ci = lambda x: [float(q) for q in np.nanpercentile(np.concatenate(x), [2.5, 97.5])] if np.isfinite(np.concatenate(x)).any() else [math.nan] * 2   # noqa: E731
    out["top"] = [dict(share=f, guesses=m, right=t + ci(b)) for f, m, t, b in zip(TOPS, ms, tops, bt)]
    for i, (name, q) in enumerate((("median_right", hit == 1), ("median_wrong", hit == 0))):
        out[name] = [float(np.median(conf[q])), *ci(med[i])] if q.any() else [math.nan] * 3
    # c. the highest confidence
    q = rank == rank.max()
    out["highest"] = dict(confidence=float(conf.max()), guesses=int(q.sum()), right=int(hit[q].sum()))
    # e. the devices that missed more than 10% of their bundles
    grp = [OVER10(r["missed"]) for r in recs]
    size = np.array([g.sum() for g in grp], float)
    own, nam = (np.concatenate([g[x[i]] for g, x in zip(grp, X)]).astype(float) for i in (2, 4))
    out["over10"] = dict(devices=int(size.sum()), share_of_decisions=boot_ratio(M, per(own), per(np.ones(d.size))),
                         names_one=boot_ratio(M, per(nam), per(np.ones(d.size))), names_one_guesses=int(nam.sum()), right_when_named=boot_ratio(M, per(nam * hit), per(nam)),
                         own_guesses=int(own.sum()), own_named=boot_ratio(M, per(own * hit), per(own)),
                         random_pick=boot_ratio(M, per(own) / np.maximum(size, 1.0), per(own)))
    return out


def link_cell(x):
    cid, N = x
    recs = link_load(cid, N)
    b = np.random.default_rng([BOOT_SEED, LINK_CELLS.index(cid), N]).integers(0, len(recs), (BOOT, len(recs)))
    M = np.stack([np.bincount(q, minlength=len(recs)) for q in b]).astype(float)
    return [dict(cell=cid, N=N, runs=len(recs), vantage=v, K=K, guess=1.0 / N, **link_stats(recs, v, K, M)) for v in recs[0]["linked"] for K in recs[0]["linked"][v]]


LINK_HEAD = """The confidence of the attackers with K linked records. Made by check_h.py linkconf.

The runs are those of the H series, on their evaluation seeds. Before anything was computed, the number of decisions and of right
ones was compared with every linked row of results/H/tables/h.json, for all groups of devices. All are equal.

A guess is one decision: the attacker gets K records of one device and names a device.
Weights: every guess counts the same. Each device with at least K scored records gives three guesses, each on K of its records drawn
at random. So every such device counts the same, however many records it has. A device with fewer than K has none. A content channel
server is a random node in each draw. The second relay is another node in each of the three draws.
Confidence: the softmax over all devices of the attacker's summed score, at the device it names. The score of a device is taken
against its mean over the registry batches, as the attacker does when it names a device.
Intervals are 95%, from resampling whole runs 2,000 times. Rates are in percent. Confidence is a number from 0 to 1.
No pass mark is set here, and nothing is judged.

Table 1. ROC area: confidence of right guesses against wrong ones, over the guesses of all runs together. 0.5 is no separation.
         Equal confidence counts half.
         Highest: the highest confidence stated, the number of guesses that state it, and how many of these are right. It is rounded
         to 4 places here. linkconf.json has it in full.
Table 2. How often the most confident guesses are right, with the number of guesses. Where guesses of one confidence lie on both
         sides of the cut, they count in proportion.
Table 3. Devices that missed more than 10% of their bundles.
         Share: the share of all guesses whose records belong to such a device.
         Names one: how often the attacker names such a device, over all guesses.
         Right then: how often it is right when it names one.
         Own named: how often the records of these devices are named correctly (the figure stored in h.json).
         Random pick: what an attacker gets on the records of these devices if it always names one device of this group at random.
"""


def link_text(rows):
    pc = lambda x, n=1: "-" if not np.isfinite(x[0]) else f"{100 * x[0]:.{n}f} [{100 * x[1]:.{n}f}, {100 * x[2]:.{n}f}]"                # noqa: E731
    nu = lambda x, n: "-" if not np.isfinite(x[0]) else f"{x[0]:.{n}f} [{x[1]:.{n}f}, {x[2]:.{n}f}]"                                      # noqa: E731

    def table(head, body):
        w = [max(len(str(r[i])) for r in [head, *body]) for i in range(len(head))]
        return ["  ".join(str(c).ljust(k) if i == 0 else str(c).rjust(k) for i, (c, k) in enumerate(zip(r, w))) for r in [head, *body]]
    L = [LINK_HEAD]
    for cid in LINK_CELLS:
        for N in H.REG[cid].Ns:
            z = [r for r in rows if r["cell"] == cid and r["N"] == N]
            name = lambda r: LINK_NAME[r["vantage"]]                     # noqa: E731
            L += ["", "=" * 100, f"{cid}, {N} devices. {H.REG[cid].note}. {z[0]['runs']} runs. A plain guess is {100 / N:.2f}%", "=" * 100, "", "Table 1. Right and wrong guesses"]
            L += table(["Attacker", "K", "Guesses", "Right, %", "ROC area", "Median, right", "Median, wrong", "Highest", "stated by", "right"],
                       [[name(r), r["K"], f"{r['guesses']:,}", pc(r["right"]), nu(r["auc"], 3), nu(r["median_right"], 3), nu(r["median_wrong"], 3),
                         f"{r['highest']['confidence']:.4f}", r["highest"]["guesses"], r["highest"]["right"]] for r in z])
            L += ["", "Table 2. How often the most confident guesses are right, %"]
            L += table(["Attacker", "K", "All guesses", *(x for f in TOPS for x in (f"Top {100 * f:.0f}%", "of"))],
                       [[name(r), r["K"], pc(r["right"]), *(x for t in r["top"] for x in (pc(t["right"]), f"{t['guesses']:,}"))] for r in z])
            L += ["", f"Table 3. Devices that missed more than 10% of their bundles, %. {z[0]['over10']['devices']} of {z[0]['runs'] * N:,} devices"]
            L += table(["Attacker", "K", "Share", "Names one", "of", "Right then", "of", "Own named", "of", "Random pick"],
                       [[name(r), r["K"], pc(o["share_of_decisions"]), pc(o["names_one"]), f"{r['guesses']:,}", pc(o["right_when_named"]), f"{o['names_one_guesses']:,}",
                         pc(o["own_named"]), f"{o['own_guesses']:,}", pc(o["random_pick"])] for r in z for o in [r["over10"]]])
    return "\n".join(L) + "\n"


def linkconf(workers):
    t, say = time.time(), lambda x: print(x, flush=True)                 # noqa: E731
    why = link_execute(workers, say)
    if why:
        raise SystemExit("linkconf: stopped. " + why)
    say(f"linkconf: the runs are there after {(time.time() - t) / 60:.0f} min")
    with ProcessPoolExecutor(min(workers, 4)) as ex:
        rows = [r for z in ex.map(link_cell, [(c, N) for c in LINK_CELLS for N in H.REG[c].Ns]) for r in z]

    def plain(x):
        return {k: plain(y) for k, y in x.items()} if isinstance(x, dict) else [plain(y) for y in x] if isinstance(x, list) else None if isinstance(x, float) and not math.isfinite(x) else x
    (OUT / "linkconf.json").write_text(json.dumps(plain(rows), indent=1), encoding="utf-8")
    say(f"linkconf: done after {(time.time() - t) / 60:.0f} min")
    return link_text(rows).rstrip("\n").split("\n")


# --------------------------------------------------------------------------- the weights of the attackers that know the gaps
GAP_CELL, GAP_RAW = "H2_off5_7d", OUT / "raw" / "gapweights"              # one file a run, gitignored
GAP_KNOW = ("observer_informed", "every_link", "validator_informed")      # the three that use the weights
GAP_HEAD = """The attackers of H2_off5_7d that know which bundles each device missed, with better weights. Made by check_h.py gapweights.

These attackers learn from simulated runs how many captures a bundle holds after a gap. In H2 the runs had one day between their
start and end phases, 1.6 days in all. Here they have 7 days, as the scored runs do. Their number is the same, 80, and so are their
seeds. Nothing else changes.

Every run of the cell was simulated again on its evaluation seed and scored with both sets of weights, on the same linked records.
With the weights of H2 every linked row equals results/H/tables/h.json, with its interval. With the new weights the four attackers
that do not know the gaps do not change.

Rates are in percent, with 95% intervals from resampling whole runs. A difference resamples both on the same runs. It is in
percentage points.
"""


def gap_weights(measure_s):
    """Bundle weights as in sna.h.models, from as many runs on the same seeds, each with measure_s between its start and end phases."""
    cfg, n = H.config(GAP_CELL, 100), H.MODEL_RUNS
    wc = cfg.with_(devices=100, real_rate=100 * H.CAPTURES_H / H.HOUR, decoy_rate=0.0, measure_s=measure_s, bundle_fill=False)
    return H._load(OUT, f"weights_{H.F._hash(wc.hash_dict())}_n{n}", lambda: HS.bundle_weights(wc, [H.MODEL_SEED0 + H.SLOT["weights"] + k for k in range(n)]))


def gap_file(N, k):
    return GAP_RAW / f"N{N}__{k:03d}.pkl"


def gap_run(a):
    """One evaluation run as in link_run, scored with the weights of H2 and with those of the longer runs."""
    N, k = a
    RN.lower_priority()
    c, seed = H.REG[GAP_CELL], [H.PICK_SEED, list(H.REG).index(GAP_CELL), N, k]
    rng = lambda j: np.random.default_rng(seed + [j])                    # noqa: E731
    m, old, _ = H.models(OUT, GAP_CELL, N)
    run = S.simulate(H.config(GAP_CELL, N), H.eval_seed(N, k))
    tr, out = G.traffic_stats(run), {}
    for name, wt in (("old", old), ("new", gap_weights(H.config(GAP_CELL, N).measure_s))):
        sc = HS.scores(run, m, c.opts["vantages"], c.opts.get("filler_known", 0.0), rng(1), wt, [int(x) for x in rng(5).permutation(P.N_NODES)[:3]])
        out[name] = HS.linked(run, sc, c.opts["Ks"], rng(3), detail=True)
    p = gap_file(N, k)
    tmp = p.with_suffix(".tmp")
    tmp.write_bytes(pickle.dumps(dict(run=k, hash=H.job_hash(GAP_CELL, N), missed=tr["missed"], rate=tr["captures"] / tr["hours"], **out)))
    tmp.replace(p)


def gap_rows(N):
    """The linked rows of one crowd with the new weights, in all groups of devices, beside those of H2. Returns (rows, what does not agree)."""
    recs = [pickle.loads(gap_file(N, k).read_bytes()) for k in range(H.REG[GAP_CELL].runs_at(N))]
    if any(r["hash"] != H.job_hash(GAP_CELL, N) for r in recs):
        raise SystemExit(f"{GAP_RAW} holds runs made under other settings. Move them away.")
    base, seed = dict(cell=GAP_CELL, exp="H2", N=N, runs=len(recs)), [H.BOOT_SEED, list(H.REG).index(GAP_CELL), N]
    of = {w: list(H.linked_rows([dict(linked=r[w], traffic=dict(missed=r["missed"])) for r in recs], base, seed, 1.0 / N, [r["rate"] for r in recs], False)) for w in ("old", "new")}
    key = lambda r: (r["vantage"], r["K"], r["group"])                   # noqa: E731
    stored = {key(r): r for r in json.loads(STORED.read_text()) if r["kind"] == "linked" and r["cell"] == GAP_CELL and r["N"] == N}
    plain = lambda r: {k: None if isinstance(x, float) and not math.isfinite(x) else x for k, x in r.items()}                             # noqa: E731
    bad = [] if len(stored) == len(of["old"]) else [f"{N} devices: {len(stored)} stored rows, {len(of['old'])} here"]
    bad += [f"{N} devices, {key(r)}: differs from h.json" for r in of["old"] if plain(r) != stored.get(key(r))]
    bad += [f"{N} devices, {key(b)}: changed with the weights" for a, b in zip(of["old"], of["new"]) if b["vantage"] not in GAP_KNOW and plain(a) != plain(b)]
    M = np.stack([np.bincount(q, minlength=len(recs)) for q in np.random.default_rng([BOOT_SEED, 9, N]).integers(0, len(recs), (BOOT, len(recs)))]).astype(float)
    for r in of["new"]:
        z = stored[key(r)]
        r.update(h2=[z["caught"], z["caught_lo"], z["caught_hi"]])
        if r["group"] == "all":
            n, a, b = (np.array([x[w][r["vantage"]][r["K"]][i] for x in recs], float) for w, i in (("new", 0), ("new", 1), ("old", 1)))
            r["difference"] = boot_ratio(M, a - b, n)                    # both have the same guesses
            if r["vantage"] in GAP_KNOW:
                s = link_stats([dict(x, linked=x["new"]) for x in recs], r["vantage"], r["K"], M)
                r.update(auc=s["auc"], top=s["top"])
    return [plain(r) for r in of["new"]], bad


def gap_text(rows):
    pc = lambda x: "-" if x[0] is None else f"{100 * x[0]:.1f} [{100 * x[1]:.1f}, {100 * x[2]:.1f}]"                                      # noqa: E731
    ix = {(r["N"], r["vantage"], r["K"], r["group"]): r for r in rows}
    own = lambda r: [r["caught"], r["caught_lo"], r["caught_hi"]]        # noqa: E731
    Ns, L = H.REG[GAP_CELL].Ns, GAP_HEAD.rstrip("\n").split("\n")

    def table(title, head, body):
        w = [max(len(str(r[i])) for r in [head, *body]) for i in range(len(head))]
        return ["", title, "", *("  ".join(str(c).ljust(k) if i == 0 else str(c).rjust(k) for i, (c, k) in enumerate(zip(r, w))).rstrip() for r in [head, *body])]
    for N in Ns:
        body = [[LINK_NAME[v], K, f"{r['decisions']:,}", pc(own(r)), pc(r["h2"]), pc(r["difference"])] for v in GAP_KNOW for K in H.KS for r in [ix[N, v, K, "all"]]]
        L += table(f"Table 1. {N} devices, {ix[N, 'observer', 1, 'all']['runs']} runs. A plain guess is {100 / N:.2f}", ["Attacker", "K", "Guesses", "Better weights", "H2", "Difference"], body)
    for N in Ns:
        body = [[LINK_NAME[v], g, r["devices"], pc(own(r)), pc(r["h2"])] for v in GAP_KNOW for g, _ in H.MISSED for r in [ix[N, v, 50, g]]]
        L += table(f"Table 2. {N} devices, K = 50, by the share of bundles that a device missed", ["Attacker", "Devices that", "Devices", "Better weights", "H2"], body)
    for N in Ns:
        body = [[LINK_NAME[v], K, "{:.3f} [{:.3f}, {:.3f}]".format(*r["auc"]), *(f"{pc(t['right'])} of {t['guesses']:,}" for t in r["top"][:3])] for v in GAP_KNOW for K in H.KS
                for r in [ix[N, v, K, "all"]]]
        L += table(f"Table 3. {N} devices. The confidence with the better weights: ROC area, and how often the most confident guesses are right", ["Attacker", "K", "ROC area", "Top 1%", "Top 5%", "Top 10%"], body)
    lo = min((r["caught_lo"], N, v) for N in Ns for v in GAP_KNOW for r in [ix[N, v, 50, "all"]])
    hi = max((G.link_verdict(r["caught_lo"], r["caught_hi"], r["devices"])[1], N, v) for N in (100, 300) for v in LINK_NAME for r in [ix[N, v, 50, "never missed"]])
    L += ["", "The two predictions of PREDICTIONS_H.md that rest on this cell, judged again with the better weights", "",
          f"Item 10 (without the setting, missed bundles expose linked records): {'holds' if lo[0] > G.LINK_LIMIT else 'FAILS'}. Every interval is above 10. The lowest lower end is {100 * lo[0]:.1f}, {LINK_NAME[lo[2]]}, {lo[1]} devices"
          if lo[0] > G.LINK_LIMIT else f"Item 10: FAILS. {LINK_NAME[lo[2]]}, {lo[1]} devices reaches down to {100 * lo[0]:.1f}",
          f"Item 11 (devices that never miss a bundle are not exposed, 100 and 300 devices): {'holds' if hi[0] < G.LINK_LIMIT else 'FAILS'}. The highest upper end is {100 * hi[0]:.1f}, {LINK_NAME[hi[2]]}, {hi[1]} devices. The limit is 10"]
    return L


def gapweights(workers):
    t, say, Ns = time.time(), lambda x: print(x, flush=True), H.REG[GAP_CELL].Ns                                                          # noqa: E731
    GAP_RAW.mkdir(parents=True, exist_ok=True)
    gap_weights(H.config(GAP_CELL, 100).measure_s)                       # the models first: the runs share them
    for N in Ns:
        H.models(OUT, GAP_CELL, N)
    say(f"gapweights: models ready after {(time.time() - t) / 60:.0f} min")
    for N in Ns:
        todo, slots = [(N, k) for k in range(H.REG[GAP_CELL].runs_at(N)) if not gap_file(N, k).exists()], H.slots_of([(GAP_CELL, N)], workers, H.memory_gb(None) or 12.0)[GAP_CELL, N]
        with ProcessPoolExecutor(slots, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as ex:
            for i, _ in enumerate(ex.map(gap_run, todo), 1):
                if i % 10 == 0 or i == len(todo):
                    say(f"gapweights: {N} devices, {i}/{len(todo)} runs, {(time.time() - t) / 60:.0f} min")
        bad = gap_rows(N)[1]                                             # each crowd is checked before the next one starts
        if bad:
            raise SystemExit("gapweights: stopped, nothing is written.\n" + "\n".join(bad[:40]) + f"\n{len(bad)} differences")
        say(f"gapweights: {N} devices: every stored row reproduces, and the other four attackers do not change")
    rows = [r for N in Ns for r in gap_rows(N)[0]]
    (OUT / "gapweights.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    say(f"gapweights: done after {(time.time() - t) / 60:.0f} min")
    return gap_text(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=("item4", "capacity", "places", "linkconf", "gapweights"))
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    text = "\n".join({"item4": item4, "capacity": capacity, "places": places, "linkconf": linkconf, "gapweights": gapweights}[a.what](a.workers)) + "\n"
    (OUT / f"{a.what}.txt").write_text(text, encoding="utf-8")
    print(text if a.what != "linkconf" else f"Written: {OUT / 'linkconf.txt'} and linkconf.json\n", end="")


if __name__ == "__main__":
    main()
