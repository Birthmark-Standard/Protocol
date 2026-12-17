"""The tables of E2 to E5, from the raw files of sna/eexp.py.

Every K > 1 number is given a grouping of K records that the attacker is told come from one device. Each table holding
a K > 1 number has columns for K, whether the grouping is given, its purity and its stride, and its caption states the
grouping. K = 1 has no grouping and has its own tables.

Per cell and observer, the calibrated posterior's temperature is fitted on the K = 1 decisions of the runs of one
parity and applied to the other. Intervals resample whole runs (cluster bootstrap, 2,000 resamples). A
row needs 50 right and 50 wrong decisions to be stable.
"""
from __future__ import annotations

import json
import math
import zlib
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

from . import analyze as AN
from . import attacks as AT
from . import eexp as EE
from . import krecord as KR
from . import runner as RN

T_GRID = AT.T_GRID
REFERENCE_R1 = {1: (4.67, 4.21, 5.18), 5: (13.05, 11.92, 14.21), 10: (51.44, 49.54, 53.42)}   # the regression guard
HANDICAP = ("Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the "
            "share of the group's records that are that device's; stride s means the group is every s-th record of the "
            "device.")
USER_LEVEL = ("The user-level rate assumes a uniform guess among the users on the named address: the address-level rate "
              "divided by addr_share.")


# --------------------------------------------------------------------------- one cell
def _lse(x, axis=-1):
    m = np.max(x, axis=axis, keepdims=True)
    m = np.where(np.isfinite(m), m, 0.0)
    return np.squeeze(m, axis) + np.log(np.exp(x - m).sum(axis))


_V = {}


def vectors(r, key):
    """One run's per-record address-level (labels, scores) for an observer. The capture observers store captures; an
    address's score is its captures' summed likelihood."""
    k = (id(r), key)
    if k not in _V:
        o = r["obs"][key]
        if key in EE.CAPTURE_OBSERVERS:
            ids, L = EE.unpack(o)
            ids = [x.astype(np.int64) for x in ids]
            av = [EE.capture_to_address(i, l, o["cap_addr"]) for i, l in zip(ids, L)]
            _V[k] = ([a for a, _ in av], [b for _, b in av], ids, L, o["cap_addr"])
        else:
            labs, scs = EE.unpack(o)
            _V[k] = (labs, scs, None, None, None)
    return _V[k]


DISTINCT_TOP = 50                               # addresses, by the summed posterior, given the distinct-capture decision


def decide_distinct(recs, caps, cap_addr, T, pool, mode):
    """One decision of a capture observer on K records told to share a device: each record's calibrated posterior over
    captures (its capture log likelihoods at temperature T), and for each of the DISTINCT_TOP addresses with the
    highest summed address posterior, the best assignment of the K records to K distinct captures of that address
    (a record with no capture of the address, or a missing capture, counts 10^-6). It names the address with the
    highest assignment sum. Right, strict and chance as decide."""
    res = decide(recs, T, pool, mode)
    recs_ = [(i, lab) for i, (lab, _) in enumerate(recs) if lab.size]
    if not recs_:
        return res
    post = []
    for ids, L in caps:
        x = L / T
        post.append(x - _lse(x) if x.size else x)
    U = np.unique(np.concatenate([lab for _, lab in recs_]))
    tot = np.zeros(U.size)
    for lab, sc in recs:
        v = np.full(U.size, KR.FLOOR)
        if lab.size:
            v[np.searchsorted(U, lab)] = np.maximum(KR._posterior(lab, sc, T), KR.FLOOR)
        tot += v
    top = U[np.argsort(-tot, kind="stable")[:DISTINCT_TOP]]
    K = len(caps)
    best, pick = -np.inf, None
    for a in top:
        sel = [cap_addr[ids] == a for ids, _ in caps]
        cs = np.unique(np.concatenate([ids[m] for (ids, _), m in zip(caps, sel)]))
        M = np.full((K, max(cs.size, K)), KR.FLOOR)
        for r_, ((ids, _), p_, m) in enumerate(zip(caps, post, sel)):
            if m.any():
                M[r_, np.searchsorted(cs, ids[m])] = np.maximum(p_[m], KR.FLOOR)
        ri, ci = linear_sum_assignment(-M)
        sc = M[ri, ci].sum()
        if sc > best:
            best, pick = sc, a
    res.update(ok=int(np.isin(pick, pool)), strict=int(pick == mode))
    return res


def temperatures(recs, key):
    """Per run parity, the temperature fitted on the other parity's K = 1 decisions: the grid temperature that
    minimizes the mean negative log of the calibrated posterior mass on the record's right addresses."""
    return temperatures_from([temperature_terms(r, key) for r in recs])


def temperature_terms(r, key):
    """One run's terms of the temperature fit, in record order: its parity and, per record with a right address among
    its labels, the vector over T_GRID of the negative log calibrated mass on the right addresses."""
    labs, scs = vectors(r, key)[:2]
    meta, f = r["meta"], r["run"] % 2
    terms = []
    for lab, sc, i in zip(labs, scs, meta["ident"]):
        t = np.isin(lab, meta["pools"][int(i)])
        if not t.any():
            continue
        x = sc[None, :] / T_GRID[:, None]
        terms.append(_lse(x) - _lse(x[:, t]))
    return f, terms


def temperatures_from(run_terms):
    """The fitted temperatures from every run's terms, summed in the order given (the runs' order)."""
    nll, cnt = np.zeros((2, T_GRID.size)), np.zeros(2)
    for f, terms in run_terms:
        for v in terms:
            nll[f] += v
            cnt[f] += 1
    out = {}
    for fold in (0, 1):
        o = 1 - fold
        out[fold] = float(T_GRID[int(np.argmin(nll[o] / cnt[o])) if cnt[o] >= 10 else int(np.argmin(np.abs(T_GRID - 1.0)))])
    return out


def decide(recs, T, pool, mode, pair=False):
    """One decision of the K-record attacker (krecord.decide) on records [(labels, scores)] told to share a device:
    the address with the highest sum of calibrated log posteriors, floored at 10^-6 per record. Right when it is in
    the device's pool; strict when it is the group's most used address. Chance: among the addresses feasible in every
    record. With pair, also the pair-aware attacker: among the PAIR_TOP addresses by that sum, the pair whose better
    address per record gives the highest sum."""
    recs = [(lab, sc) for lab, sc in recs if lab.size]
    res = dict(ok=0, strict=0, ch=0.0, chs=0.0, nall=0)
    if not recs:
        return res
    U = np.unique(np.concatenate([lab for lab, _ in recs]))
    M = np.full((len(recs), U.size), KR.FLOOR)
    present = np.zeros((len(recs), U.size), bool)
    for i, (lab, sc) in enumerate(recs):
        pos = np.searchsorted(U, lab)
        M[i, pos] = np.maximum(KR._posterior(lab, sc, T), KR.FLOOR)
        present[i, pos] = True
    tot = M.sum(0)
    pick = U[int(np.argmax(tot))]
    allp = U[present.all(0)]
    n, k = allp.size, int(np.isin(allp, pool).sum())
    res.update(ok=int(np.isin(pick, pool)), strict=int(pick == mode), nall=n,
               ch=(k / n) if n else 0.0, chs=(float(mode in allp) / n) if n else 0.0)
    if pair:
        top = np.argsort(-tot, kind="stable")[:EE.PAIR_TOP]
        res.update(pair_both=0, pair_one=0, pair_ch_both=0.0, pair_ch_one=0.0)
        if top.size >= 2:
            Ms = M[:, top]
            Sx = np.maximum(Ms[:, :, None], Ms[:, None, :]).sum(0)
            iu = np.triu_indices(top.size, 1)
            b = int(np.argmax(Sx[iu]))
            a1, a2 = U[top[iu[0][b]]], U[top[iu[1][b]]]
            inn = np.isin([a1, a2], pool)
            res.update(pair_both=int(inn.all()), pair_one=int(inn.any()))
            if n >= 2:
                c2 = n * (n - 1) / 2
                res.update(pair_ch_both=k * (k - 1) / 2 / c2, pair_ch_one=1 - (n - k) * (n - k - 1) / 2 / c2)
    return res


VOLUME_K = (1, 5, 10)


def decide_volume(recs, pool, mode):
    """One decision of the volume-only attacker on records [(labels, scores)] told to share a device: each address's
    first-hop packet count in the naive observer's windows (the exp of its volume score), summed over the records; the
    address with the highest sum. Equal sums go to the lowest label; labels carry the run's tie order. Right, strict and
    chance as decide."""
    recs = [(lab, sc) for lab, sc in recs if lab.size]
    res = dict(ok=0, strict=0, ch=0.0, chs=0.0, nall=0)
    if not recs:
        return res
    U = np.unique(np.concatenate([lab for lab, _ in recs]))
    tot = np.zeros(U.size)
    present = np.zeros((len(recs), U.size), bool)
    for i, (lab, sc) in enumerate(recs):
        pos = np.searchsorted(U, lab)
        tot[pos] += np.rint(np.exp(np.asarray(sc, float)))
        present[i, pos] = True
    pick = U[int(np.argmax(tot))]
    allp = U[present.all(0)]
    n, k = allp.size, int(np.isin(allp, pool).sum())
    res.update(ok=int(np.isin(pick, pool)), strict=int(pick == mode), nall=n,
               ch=(k / n) if n else 0.0, chs=(float(mode in allp) / n) if n else 0.0)
    return res


def groups(meta, K, stride, devices=None):
    """Disjoint groups of K records of one device: the device's records in time order, split into stride interleaved
    sequences (every stride-th record), each cut into consecutive groups of K. [(rows, identity)]. devices: only these
    identities (tied labels); default every one."""
    ident, u = meta["ident"], meta["u"]
    out = []
    for d in np.unique(ident):
        if devices is not None and int(d) not in devices:
            continue
        rows = np.nonzero(ident == d)[0]
        rows = rows[np.argsort(u[rows], kind="stable")]
        for off in range(stride):
            seq = rows[off::stride]
            for j in range(seq.size // K):
                out.append((seq[j * K:(j + 1) * K], int(d)))
    return out


def evaluate(recs, key, K, stride=1, purity=1.0, pair=False, temps=None, devices=None, purity_seed=None):
    """Per run, the sums over the cell's K-record decisions. devices: a function of a run's record giving the identities
    (tied labels) whose groups are decided; default every one."""
    temps = temps or ({0: 1.0, 1: 1.0} if key == "volume" else temperatures(recs, key))
    per = []
    for r in recs:
        T = temps[r["run"] % 2]
        labs, scs, cids, cL, cap_addr = vectors(r, key)
        meta = r["meta"]
        oth = r.get("others")
        if purity < 1.0:
            ol, os_ = EE.unpack(oth["vec"])
        rng = np.random.default_rng([EE.PURITY_SEED if purity_seed is None else purity_seed, int(r["run"]), K, stride,
                                     int(round(purity * 100))])
        acc = dict(ok=0, strict=0, ch=0.0, chs=0.0, n=0, pair_both=0, pair_one=0, pair_ch_both=0.0, pair_ch_one=0.0,
                   spacing=0.0, own=0)
        for rows, d in groups(meta, K, stride, None if devices is None else devices(r)):
            items = [(labs[i], scs[i]) for i in rows]
            nrep = int(round((1.0 - purity) * K)) if K > 1 else 0
            if nrep:
                cand = np.nonzero(oth["ident"] != d)[0]
                take = rng.choice(cand, size=nrep, replace=False)
                where = rng.choice(K, size=nrep, replace=False)
                for w_, j in zip(where, take):
                    items[w_] = (ol[j], os_[j])
            vals, cnt = np.unique(meta["addr"][rows], return_counts=True)
            mode = int(vals[np.argmax(cnt)])
            if key == "volume":
                res = decide_volume(items, meta["pools"][d], mode)
            elif key in EE.CAPTURE_OBSERVERS and K > 1 and not nrep:
                res = decide_distinct(items, [(cids[i], cL[i]) for i in rows], cap_addr, T, meta["pools"][d], mode)
            else:
                res = decide(items, T, meta["pools"][d], mode, pair)
            for k_ in ("ok", "strict", "ch", "chs", "pair_both", "pair_one", "pair_ch_both", "pair_ch_one"):
                acc[k_] += res.get(k_, 0)
            acc["n"] += 1
            acc["own"] += K - nrep
            acc["spacing"] += float(np.diff(np.sort(meta["u"][rows])).mean()) / 60 if K > 1 else 0.0
        per.append(acc)
    return per


def _seed(*a):
    """A seed from the cell's keys, the same in every process."""
    return zlib.crc32(repr(a).encode())


def boot(num, den, seed):
    rng = np.random.default_rng(seed)
    return AN.cluster_boot(num, den, rng)


def boot_diff(a, b, den, seed):
    """The paired difference (sum a - sum b) / sum den, resampling whole runs."""
    a, b, den = (np.asarray(x, float) for x in (a, b, den))
    est = (a.sum() - b.sum()) / max(den.sum(), 1e-12)
    if a.size < 2:
        return est, math.nan, math.nan
    idx = np.random.default_rng(seed).integers(0, a.size, (AN.BOOT, a.size))
    d = (a[idx].sum(1) - b[idx].sum(1)) / np.maximum(den[idx].sum(1), 1e-12)
    return float(est), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))


def row(per, share=1, pair=False, seed=0):
    g = lambda k: np.array([p[k] for p in per], float)  # noqa: E731
    n = g("n")
    out = dict(decisions=int(n.sum()), right=int(g("ok").sum()), runs=len(per))
    out["wrong"] = out["decisions"] - out["right"]
    out["stable"] = out["right"] >= AN.MIN_EACH and out["wrong"] >= AN.MIN_EACH
    out["rate"], out["lo"], out["hi"] = boot(g("ok"), n, seed)
    out["strict"], out["strict_lo"], out["strict_hi"] = boot(g("strict"), n, seed + 1)
    out["chance"] = float(g("ch").sum() / max(n.sum(), 1))
    out["chance_strict"] = float(g("chs").sum() / max(n.sum(), 1))
    out["user_rate"] = out["rate"] / share if share > 1 else None
    out["spacing_min"] = float(g("spacing").sum() / max(n.sum(), 1))
    out["purity_realized"] = float(g("own").sum() / max(1, sum(p["n"] for p in per) * per[0].get("K", 1))) if per else math.nan
    if pair:
        out["pair_both"], out["pair_both_lo"], out["pair_both_hi"] = boot(g("pair_both"), n, seed + 2)
        out["pair_one"], out["pair_one_lo"], out["pair_one_hi"] = boot(g("pair_one"), n, seed + 3)
        out["pair_chance_both"] = float(g("pair_ch_both").sum() / max(n.sum(), 1))
        out["pair_chance_one"] = float(g("pair_ch_one").sum() / max(n.sum(), 1))
        for k_ in ("both", "one"):
            right = int(g(f"pair_{k_}").sum())
            out[f"pair_{k_}_stable"] = right >= AN.MIN_EACH and int(n.sum()) - right >= AN.MIN_EACH
    return out


# --------------------------------------------------------------------------- per experiment
def _load(out, name):
    """A cell's runs in run order, so the bootstrap does not depend on the order the runs finished in."""
    _V.clear()
    return sorted(RN.load(out, name), key=lambda r: r["run"])


def _cells(out, job):
    names = sorted(p.name[:-len(".pkl.gz")] for p in (out / "raw").glob(f"{job}__*.pkl.gz"))
    return [(n.split("__")[1], float(n.split("__")[2][1:]), n) for n in names]


def _share(job, variant):
    if job == "e4" and variant.startswith("c6_"):
        return 1
    return dict(e2=EE.E2, e3=EE.E3, e4=EE.E4, e5=EE.E5)[job][variant].get("addr_share", 1)


def rows_e2(out):
    rows = []
    for v, R, name in _cells(out, "e2"):
        recs = _load(out, name)
        temps = temperatures(recs, "naive")
        for K in EE.KS[int(R)]:
            pair = v in EE.E2_PAIR and K > 1
            per = evaluate(recs, "naive", K, pair=pair, temps=temps)
            for p in per:
                p["K"] = K
            rows.append(dict(experiment="E2", variant=v, cell=f"R = {R:g}", observer="naive", K=K,
                             grouping="given" if K > 1 else "none", purity=1.0, stride=1,
                             **row(per, _share("e2", v), pair, seed=_seed(v, R, K))))
            if v in EE.E2_VOLUME and R == 1 and K in VOLUME_K and "volume" in recs[0]["obs"]:
                pv = evaluate(recs, "volume", K)
                for p in pv:
                    p["K"] = K
                r_ = dict(experiment="E2", variant=v, cell=f"R = {R:g}", observer="volume", K=K,
                          grouping="given" if K > 1 else "none", purity=1.0, stride=1,
                          **row(pv, _share("e2", v), seed=_seed(v, R, K, "volume")))
                r_["naive"] = rows[-1]["rate"]
                r_["lead"], r_["lead_lo"], r_["lead_hi"] = boot_diff(
                    [p["ok"] for p in pv], [p["ok"] for p in per], [p["n"] for p in pv], _seed(v, R, K, "volume", "lead"))
                rows.append(r_)
    return rows


def rows_e3(out):
    rows = []
    for v, R, name in _cells(out, "e3"):
        recs = _load(out, name)
        temps = {o: temperatures(recs, o) for o in EE.OBSERVERS}
        for K in EE.E3_KS[int(R)]:
            pers = {o: evaluate(recs, o, K, temps=temps[o]) for o in EE.OBSERVERS}
            for o in EE.OBSERVERS:
                for p in pers[o]:
                    p["K"] = K
                r_ = dict(experiment="E3", variant=v, cell=f"R = {R:g}", observer=o, K=K,
                          grouping="given" if K > 1 else "none", purity=1.0, stride=1,
                          **row(pers[o], _share("e3", v), seed=_seed(v, R, K, o)))
                a = [p["ok"] for p in pers[o]]
                b = [p["ok"] for p in pers["naive"]]
                den = [p["n"] for p in pers[o]]
                r_["lead"], r_["lead_lo"], r_["lead_hi"] = boot_diff(a, b, den, _seed(v, R, K, o, "lead"))
                rows.append(r_)
        ci = [r.get("capture_inference") for r in recs if r.get("capture_inference")]
        if ci:
            rows.append(dict(experiment="E3", variant=v, cell=f"R = {R:g}", observer="capture inference", K=0,
                             captures_inferred=int(sum(c["captures_inferred"] for c in ci)),
                             captures_true=int(sum(c["captures_true"] for c in ci)),
                             full=int(sum(c["full"] for c in ci)), exact=int(sum(c["exact"] for c in ci))))
    return rows


def rows_e4(out):
    rows = []
    for v, R, name in _cells(out, "e4"):
        recs = _load(out, name)
        temps = temperatures(recs, "naive")
        if R == 100:
            plan = [(K, s, p) for K in EE.E4_R100["K"] for s in EE.E4_R100["strides"] for p in EE.E4_R100["purity"]]
        else:
            plan = [(K, s, p) for p, ss in EE.E4_PURITY for s in ss for K in EE.E4_KS]
        for K, s, p in plan:
            per = evaluate(recs, "naive", K, stride=s, purity=p, temps=temps)
            for x in per:
                x["K"] = K
            rows.append(dict(experiment="E4", variant=v, cell=f"R = {R:g}", observer="naive", K=K, grouping="given",
                             purity=p, stride=s, **row(per, 1, seed=_seed(v, R, K, s, p))))
        per = evaluate(recs, "naive", 1, temps=temps)
        for x in per:
            x["K"] = 1
        rows.append(dict(experiment="E4", variant=v, cell=f"R = {R:g}", observer="naive", K=1, grouping="none",
                         purity=1.0, stride=1, **row(per, 1, seed=_seed(v, R, 1))))
    return rows


def rows_e5(out):
    import pickle
    rows = []
    fits = {}
    for name in EE.E5_MODELS:
        p = out / "models" / f"d_{name}.pkl"
        if p.exists():
            m = pickle.loads(p.read_bytes())
            fits[name] = dict(mc_runs=m.mc_runs, samples=m.samples.get("y", 0), records=m.samples.get("gV", 0))
    for v, R, name in _cells(out, "e5"):
        recs = _load(out, name)
        for mname in EE.E5_MODELS:
            key = "naive" if mname == "main" else mname
            temps = temperatures(recs, key)
            for K in EE.E5_KS:
                per = evaluate(recs, key, K, temps=temps)
                for x in per:
                    x["K"] = K
                rows.append(dict(experiment="E5", variant=v, cell=f"R = {R:g}", observer="naive", model=mname, K=K,
                                 grouping="given" if K > 1 else "none", purity=1.0, stride=1, fit=fits.get(mname),
                                 **row(per, 1, seed=_seed(v, R, K, mname))))
    return rows


# --------------------------------------------------------------------------- writing
def pct(x, lo=None, hi=None):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    s = f"{100 * x:.2f}%"
    if lo is not None and not math.isnan(lo):
        s += f" [{100 * lo:.2f}%, {100 * hi:.2f}%]"
    return s


def stab(r):
    return "stable" if r["stable"] else "unstable"


VARIANT_TEXT = {
    "control": "addr_share 1, addr_pool 1", "share2": "addr_share 2, decoys matched", "share5": "addr_share 5, decoys matched",
    "share20": "addr_share 20, decoys matched", "share5u": "addr_share 5, decoys unmatched",
    "pool2": "addr_pool 2, per_record, decoys matched", "pool3": "addr_pool 3, per_record, decoys matched",
    "pool2u": "addr_pool 2, per_record, decoys unmatched", "pool3u": "addr_pool 3, per_record, decoys unmatched",
    "sticky3": "addr_pool 3, sticky, mean stay 10 captures, decoys matched",
    "share5pool2": "addr_share 5 and addr_pool 2, decoys matched",
    "W0": "W0", "W1": "W1", "W2": "W2", "W3": "W3", "W3mis": "W3mis", "W1mis": "W1mis", "W2mis": "W2mis"}
MODEL_TEXT = {"lc1": "fitted on 1 model run", "lc3": "fitted on 3 model runs", "lc10": "fitted on 10 model runs",
              "lc30": "fitted on 30 model runs", "main": "rung 0: the repo's exact model (full set)",
              "mis1": "rung 1: every hold's mean x 0.75 or 1.25", "mis2": "rung 2: every hold's mean x 0.5 or 2",
              "gamma": "rung 3: one gamma density, no per-hop structure"}


def _k1_table(rows, cols):
    head = "| " + " | ".join(c for c, _ in cols) + " |\n|" + "---|" * len(cols) + "\n"
    return head + "".join("| " + " | ".join(f(r) for _, f in cols) + " |\n" for r in rows)


def write_all(out, dry=False):
    out = Path(out)
    for job, fn in (("e2", rows_e2), ("e3", rows_e3), ("e4", rows_e4), ("e5", rows_e5)):
        if not list((out / "raw").glob(f"{job}__*.pkl.gz")):
            continue
        rows = fn(out)
        name = f"TABLES_{job.upper()}" + ("_dry_run" if dry else "")
        (out / f"{name}.json").write_text(json.dumps(rows, indent=1, default=str))
        (out / f"{name}.md").write_text(render(job, rows, dry))


def render(job, rows, dry):
    E = job.upper()
    L = []
    if dry:
        L.append(f"DRY RUN on model seeds. These are not results of {E}.\n")
    L.append(f"# Experiment {E}\n")
    var = lambda r: VARIANT_TEXT.get(r["variant"], r["variant"])  # noqa: E731
    n_ = lambda r: f"{r['decisions']:,} ({r['right']:,} right, {r['wrong']:,} wrong; {r['runs']} runs)"  # noqa: E731
    rate = ("Rate", lambda r: pct(r["rate"], r["lo"], r["hi"]))
    chance = ("Chance", lambda r: pct(r["chance"]))
    strict = ("Strict", lambda r: pct(r["strict"], r["strict_lo"], r["strict_hi"]))
    user = ("User level", lambda r: pct(r["user_rate"]) if r["user_rate"] is not None else "-")
    group = [("K", lambda r: str(r["K"])), ("Grouping", lambda r: r["grouping"]),
             ("Purity", lambda r: f"{r['purity']:g}" if job != "e4" else f"{r['purity']:g} (actual {r['purity_realized']:.2f})"),
             ("Stride", lambda r: str(r["stride"]))]
    tail = [("Decisions", n_), ("Stability", stab)]
    vol = [r for r in rows if r.get("observer") == "volume"]
    rows = [r for r in rows if r.get("observer") != "volume"]
    k1 = [r for r in rows if r.get("K") == 1]
    kk = [r for r in rows if r.get("K", 0) > 1]
    if job == "e2":
        L.append("## K = 1: the naive observer, no grouping given\n")
        L.append("Rate: the named address belongs to the device's addresses (address level). Strict: it is the address "
                 "of the record's own capture. " + USER_LEVEL + "\n")
        L.append(_k1_table(k1, [("Setting", var), ("Cell", lambda r: r["cell"]), rate, chance, strict, user] + tail))
        L.append("\n## K > 1: the naive K-record attacker\n")
        L.append(HANDICAP + " Rate: address level. Strict: the named address is the one the group's records used most. "
                 + USER_LEVEL + "\n")
        L.append(_k1_table(kk, group + [("Setting", var), ("Cell", lambda r: r["cell"]), rate, chance, strict, user] + tail))
        pr = [r for r in kk if "pair_both" in r]
        if pr:
            L.append("\n## K > 1: the pair-aware attacker on the churn settings\n")
            L.append(HANDICAP + " The pair-aware attacker names a pair of addresses. Both: both belong to the device. "
                     "Either: at least one does. Each has its own chance. Naive: the naive K-record attacker on the same "
                     "groups.\n")
            L.append(_k1_table(pr, group + [("Setting", var), ("Cell", lambda r: r["cell"]),
                                            ("Both", lambda r: pct(r["pair_both"], r["pair_both_lo"], r["pair_both_hi"])),
                                            ("Chance, both", lambda r: pct(r["pair_chance_both"])),
                                            ("Either", lambda r: pct(r["pair_one"], r["pair_one_lo"], r["pair_one_hi"])),
                                            ("Chance, either", lambda r: pct(r["pair_chance_one"])),
                                            ("Naive", lambda r: pct(r["rate"], r["lo"], r["hi"])), ("Decisions", n_),
                                            ("Stability (both, either)", lambda r: ", ".join(
                                                "stable" if r[f"pair_{k}_stable"] else "unstable" for k in ("both", "one")))]))
        if vol:
            vcols = [("Setting", var), ("Cell", lambda r: r["cell"]), rate, chance, strict,
                     ("Naive", lambda r: pct(r["naive"])),
                     ("Lead over naive", lambda r: f"{100 * r['lead']:+.2f} [{100 * r['lead_lo']:+.2f}, "
                                                   f"{100 * r['lead_hi']:+.2f}]")] + tail
            vcap = ("The volume-only attacker scores each candidate address of a record (the naive observer's) by its "
                    "first-hop packet count in the naive observer's windows, with no timing likelihood; for K > 1 it sums "
                    "the counts over the group's records. Rate: address level. Lead over naive: the volume-only rate minus "
                    "the naive rate on the same records and groups, in points.")
            L.append("\n## K = 1: the volume-only attacker, no grouping given\n")
            L.append(vcap + "\n")
            L.append(_k1_table([r for r in vol if r["K"] == 1], vcols))
            L.append("\n## K > 1: the volume-only attacker\n")
            L.append(HANDICAP + " " + vcap + "\n")
            L.append(_k1_table([r for r in vol if r["K"] > 1], group + vcols))
        ctl = {r["K"]: r for r in rows if r["variant"] == "control" and r["cell"] == "R = 1"}
        if ctl:
            L.append("\n## Regression guard\n")
            L.append("The control cell (every option at its default) against the reference values of the K-record attacker "
                     "at R = 1: K = 1 4.67% [4.21%, 5.18%], K = 5 13.05% [11.92%, 14.21%], K = 10 51.44% [49.54%, "
                     "53.42%]. The guard holds when the two intervals overlap.\n")
            L.append("| K | Reference | Control | Intervals overlap |\n|---|---|---|---|\n")
            for K, (c, lo, hi) in REFERENCE_R1.items():
                if K in ctl:
                    r = ctl[K]
                    ov = r["lo"] * 100 <= hi and lo <= r["hi"] * 100
                    L.append(f"| {K} | {c:.2f}% [{lo:.2f}%, {hi:.2f}%] | {pct(r['rate'], r['lo'], r['hi'])} | "
                             f"{'yes' if ov else 'no'} |\n")
    elif job == "e3":
        obs = lambda r: EE.LABEL[r["observer"]]  # noqa: E731
        lead = ("Lead", lambda r: "-" if r["observer"] == "naive" else
                f"{100 * r['lead']:+.2f} [{100 * r['lead_lo']:+.2f}, {100 * r['lead_hi']:+.2f}]")
        cap = ("Lead: the observer's rate minus the naive observer's on the same records and groups, in points. "
               "Under address sharing the rate is at the address level. " + USER_LEVEL)
        L.append("## K = 1: each observer, no grouping given\n")
        L.append(cap + "\n")
        L.append(_k1_table(k1, [("Setting", var), ("Cell", lambda r: r["cell"]), ("Observer", obs), rate, chance, lead,
                                user] + tail))
        L.append("\n## K > 1: each observer's K-record attacker\n")
        L.append(HANDICAP + " The capture-aware observer and the oracle require the K records to come from K distinct "
                 "captures of the named address. " + cap + "\n")
        L.append(_k1_table(kk, group + [("Setting", var), ("Cell", lambda r: r["cell"]), ("Observer", obs), rate, chance,
                                        lead, user] + tail))
        ci = [r for r in rows if r["observer"] == "capture inference"]
        if ci:
            L.append("\n## Capture inference\n")
            L.append("Captures the capture-aware observer inferred from the wire, against the true captures: the inferred "
                     "captures of three packets, and those that are exactly one true capture, over every run.\n")
            L.append("| Setting | Cell | Inferred | True | Inferred with three packets | Exactly one true capture |\n"
                     "|---|---|---|---|---|---|\n")
            for r in ci:
                L.append(f"| {var(r)} | {r['cell']} | {r['captures_inferred']:,} | {r['captures_true']:,} | {r['full']:,} | "
                         f"{r['exact']:,} |\n")
    elif job == "e4":
        L.append("## K = 1: the naive observer, no grouping given\n")
        L.append(_k1_table(k1, [("Setting", var), ("Cell", lambda r: r["cell"]), rate, chance] + tail))
        L.append("\n## K > 1: the naive K-record attacker by stride and purity\n")
        L.append(HANDICAP + " Spacing: the mean time between successive records of a group. A share 1 - purity of each "
                 "group's records, rounded to whole records, is replaced by records of other identities from the same "
                 "window; the actual purity is shown.\n")
        L.append(_k1_table(kk, group + [("Spacing (min)", lambda r: f"{r['spacing_min']:.0f}"), ("Setting", var),
                                        ("Cell", lambda r: r["cell"]), rate, chance] + tail))
    else:
        mod = lambda r: MODEL_TEXT[r["model"]]  # noqa: E731
        L.append("## The models\n")
        L.append("| Model | Monte Carlo runs | Records | Record-after-send samples |\n|---|---|---|---|\n")
        seen = set()
        for r in rows:
            if r["model"] in seen or not r.get("fit"):
                continue
            seen.add(r["model"])
            L.append(f"| {mod(r)} | {r['fit']['mc_runs']} | {r['fit']['records']:,} | {r['fit']['samples']:,} |\n")
        L.append("\n## K = 1: the naive observer under each model, no grouping given\n")
        L.append(_k1_table(k1, [("Model", mod), ("Setting", var), ("Cell", lambda r: r["cell"]), rate, chance] + tail))
        L.append("\n## K > 1: the naive K-record attacker under each model\n")
        L.append(HANDICAP + "\n")
        L.append(_k1_table(kk, group + [("Model", mod), ("Setting", var), ("Cell", lambda r: r["cell"]), rate, chance]
                           + tail))
    text = "\n".join(L)
    while "|\n\n|" in text:                    # rows appended one by one: no blank line inside a table
        text = text.replace("|\n\n|", "|\n|")
    return text
