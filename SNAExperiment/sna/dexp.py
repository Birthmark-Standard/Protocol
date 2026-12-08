"""Experiments D1 to D4: the K-record attacker of C4 (sna/krecord.py) under conditions C4 did not cover.

D1  address sharing and churn: the wire shows an address, which several identities may share and an identity may
    change (params addr_share, addr_pool, addr_mode); the attacker names an address.
D2  observer strength and decoy realism: the naive observer, the rate-aware observer (C3's discounting attacker,
    sna/decoys.py, at the address level), the capture-aware observer, and the capture-distinct oracle (an upper
    bound), under W0 to W3 and W3mis, and one cell with address sharing whose decoys do not share.
D3  grouping: the K records are every s-th record of the device (stride), and a share of them may belong to other
    identities (purity); also the two candidates of C6.
D4  attacker specification: the observer's models fitted on fewer model runs, and on configurations whose holds are
    mis-set, or as one gamma density with no per-hop structure.

Only the passive observer is scored. Every K > 1 attacker is told a grouping of K records that come from one device.

Truth. A record's device is its identity. Under the address layer the attacker names an address, and the address is
right when it belongs to the identity's pool. The strict version counts it right only when it is the address the
group's records used most. Chance is a uniform guess among the addresses feasible in every record of the group.

Seeds. Evaluation: the first 8 bytes of SHA-256 of 'sna-d-fresh|R=<R>|run=<run id>'. Models: MODEL_SEED0 onward.
Dry runs: DRY_SEED0 + 1000 R + run id. None is used by any earlier experiment, run or model.
"""
from __future__ import annotations

import hashlib
import json
import math
import pickle
import time
from pathlib import Path

import numpy as np
from scipy import stats as SS

from . import analyze as AN
from . import attacks as AT
from . import coalition as CO
from . import decoys as DC
from . import devscore as DS
from . import experiment as EX
from . import krecord as KR
from . import lottery as LT
from . import params as P
from . import sim as S
from . import stronger as ST

ROOT = ST.ROOT
EVAL_TAG = "sna-d-fresh"
MODEL_SEED0 = 1_800_000_000
DRY_SEED0 = 1_850_000_000
SLOT = dict(main=0, rate=100_000, mis1=200_000, mis2=300_000, otc=400_000, capture=500_000)
TIE_SEED, OTHERS_SEED, SIGN_SEED, PURITY_SEED, BOOT_SEED, GAMMA_SEED = (19_000_000, 19_100_000, 19_200_000, 19_300_000,
                                                                       19_400_000, 19_500_000)
SEED_SETS = ST.SEED_SETS
R100_WINDOW = ST.C4_WINDOW_R100                # D1, D2 at R = 100: C4's 2-hour window
D3_R100_WINDOW = 10 * 3600.0                   # D3 at R = 100: a device needs 25 records for K = 5 at stride 5
N_OTHERS = 400                                 # D3: records of other identities scored per run, for impure groups
PAIR_TOP = 20                                  # the pair-aware attacker's candidate addresses

KS = {1: (1, 2, 3, 5, 10, 20), 100: (1, 5)}
D2_KS = {1: (1, 5, 10), 100: (1,)}
D3_KS = (3, 5, 10, 20)
D3_STRIDES = (1, 2, 5, 10)
D3_PURITY = ((1.0, (1, 2, 5, 10)), (0.8, (1, 5)), (0.5, (1, 5)))
D3_R100 = dict(K=(5,), strides=(1, 5), purity=(1.0, 0.8))
D3_C6 = dict(K=(5, 10), strides=(1, 5), purity=(1.0,))
D4_KS = (1, 5, 10)
LC_RUNS = (1, 3, 10, 30)
HOLDS = ("relay1_mean", "relay2_mean", "dev_cred_mean", "dev_content_mean", "c_hold_mean", "v_hold_mean", "fanout_mean",
         "gk_mean", "cs_mean", "pm_mean")
RUNG_FACTOR = {1: (0.75, 1.25), 2: (0.5, 2.0)}   # (down, up) for each rung

D1 = {"control": {}, "share2": dict(addr_share=2), "share5": dict(addr_share=5), "share20": dict(addr_share=20),
      "share5u": dict(addr_share=5, addr_share_decoy=1),
      "pool2": dict(addr_pool=2), "pool3": dict(addr_pool=3),
      "pool2u": dict(addr_pool=2, addr_pool_decoy=1), "pool3u": dict(addr_pool=3, addr_pool_decoy=1),
      "sticky3": dict(addr_pool=3, addr_mode="sticky", addr_stay=10.0),
      "share5pool2": dict(addr_share=5, addr_pool=2)}
D1_CELLS = {v: ((1, 100) if v in ("control", "share5", "pool2") else (1,)) for v in D1}
D1_PAIR = ("pool2", "pool3", "pool2u", "pool3u", "sticky3", "share5pool2")
D2 = {"W0": {}, "W1": dict(workload="W1"), "W2": dict(workload="W2"), "W3": dict(workload="W3"),
      "W3mis": dict(workload="W3mis"), "share5u": dict(addr_share=5, addr_share_decoy=1)}
D2_CELLS = {v: ((1,) if v == "share5u" else (1, 100)) for v in D2}
D3 = {"W0": {}, "c6_cp": "cp_W0", "c6_otc": "otc_W0"}
D3_CELLS = {"W0": (1, 100), "c6_cp": (1,), "c6_otc": (1,)}
D4 = {"W0": {}, "W1": dict(workload="W1")}
D4_CELLS = {"W0": (1,), "W1": (1,)}
D4_MODELS = tuple(f"lc{n}" for n in LC_RUNS) + ("main", "mis1", "mis2", "gamma")
OBSERVERS = ("naive", "rate", "capture", "oracle")
LABEL = {"naive": "naive observer", "rate": "rate-aware observer", "capture": "capture-aware observer",
         "oracle": "capture-distinct oracle (upper bound: told capture membership)"}


# =========================================================================== seeds and configurations
def eval_seed(R, run_id):
    h = hashlib.sha256(f"{EVAL_TAG}|R={R:g}|run={run_id}".encode()).digest()
    return int.from_bytes(h[:8], "little") >> 1


def dry_seed(R, run_id):
    return DRY_SEED0 + 1000 * int(R) + int(run_id)


_C = {}


def traffic(out, R, run_id):
    key = ("seed_set", str(out))
    if key not in _C:
        p = Path(out) / "run_info.json"
        _C[key] = json.loads(p.read_text()).get("seed_set", SEED_SETS[0]) if p.exists() else SEED_SETS[0]
    return eval_seed(R, run_id) if _C[key] == SEED_SETS[0] else dry_seed(R, run_id)


def config(job, variant, R):
    if job == "d3" and variant.startswith("c6_"):
        return ST.c6_config(R, D3[variant])
    kw = dict(d1=D1, d2=D2, d3=D3, d4=D4)[job][variant]
    window = None if R == 1 else (D3_R100_WINDOW if job == "d3" else R100_WINDOW)
    return ST.cell_config(R, window=window, **kw)


def main_config():
    return P.Config(**EX.CONFIGS[EX.MAIN])


def misspecified(rung):
    """The main configuration with every hold's mean mis-set by one of RUNG_FACTOR[rung], down or up, the direction of
    each hold fixed by SIGN_SEED (the same for both rungs)."""
    up = np.random.default_rng(SIGN_SEED).random(len(HOLDS)) < 0.5
    down_f, up_f = RUNG_FACTOR[rung]
    base = main_config()
    return base.with_(**{h: getattr(base, h) * (up_f if u else down_f) for h, u in zip(HOLDS, up)})


# =========================================================================== models
def _model_path(out, name):
    return Path(out) / "models" / f"d_{name}.pkl"


def build_model(name):
    from . import onetime as OT
    if name == "main":
        return AT.build_models(main_config(), seed0=MODEL_SEED0 + SLOT["main"])
    if name.startswith("lc"):
        return AT.build_models(main_config(), seed0=MODEL_SEED0 + SLOT["main"], runs=int(name[2:]))
    if name in ("mis1", "mis2"):
        return AT.build_models(misspecified(int(name[3])), seed0=MODEL_SEED0 + SLOT[name])
    if name == "gamma":
        return gamma_model(model(None, "main"))
    if name == "otc":
        cfg = P.Config(candidate=P.CANDIDATES[1], **ST.VALIDATORS)
        return OT.build_models(cfg, seed0=MODEL_SEED0 + SLOT["otc"])
    if name == "capture":
        return capture_model(MODEL_SEED0 + SLOT["capture"])
    raise KeyError(name)


def model(out, name):
    """A model, from out/models/ when there (the parent process builds them before the runs)."""
    if ("model", name) not in _C:
        p = _model_path(out, name) if out is not None else None
        if p is not None and p.exists():
            _C[("model", name)] = pickle.loads(p.read_bytes())
        else:
            t = time.time()
            m = build_model(name)
            if p is not None:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(pickle.dumps(m))
                print(f"models (D, {name}): {time.time() - t:.0f} s", flush=True)
            _C[("model", name)] = m
    return _C[("model", name)]


class GammaModels:
    """Rung 3: the observer's density as one gamma fitted by its moments to the pooled record-after-send times of the
    main models, with no per-hop structure. pdf holds g only."""

    def __init__(self, g, mean, var, mc_runs, samples):
        self.pdf = {"g": g}
        self.mean, self.var = mean, var
        self.mc_runs = mc_runs                 # the main models' runs and samples, whose moments it takes
        self.samples = samples


def gamma_model(m):
    g = m.pdf["g"]
    x = g.lo + g.bw * (np.arange(g.logd.size) + 0.5)
    w = np.exp(g.logd) * g.bw
    w = w / w.sum()
    mean = float((w * x).sum())
    var = float((w * (x - mean) ** 2).sum())
    k, theta = mean ** 2 / var, var / mean
    draws = SS.gamma(k, scale=theta).rvs(size=2_000_000, random_state=np.random.default_rng(GAMMA_SEED))
    return GammaModels(LT.EmpiricalLogPDF(draws, g.bw), mean, var, m.mc_runs, dict(m.samples))


CAP_BW_Y, CAP_BW_X = 10.0, 30.0               # the capture-level density's bins: it has two dimensions, so wider than g's


def capture_model(seed0, min_samples=600_000):
    """The capture-level density from the model seeds: log p(u - last | last - first), u the record time and first and
    last the departures of a capture's first and last first-hop packet, and the longest spread seen. Bins of CAP_BW_Y
    and CAP_BW_X seconds."""
    mc = main_config().with_(decoy_rate=0.0, real_rate=0.2)
    xs, ys, k = [], [], 0
    while sum(y.size for y in ys) < min_samples or k < 3:
        run = S.simulate(mc, seed0 + k)
        s, ev = run.subs, run.events
        ok = np.nonzero(np.isfinite(s["posted"]))[0]
        t = np.stack([ev["t_send"][s[key][ok, 0]] for key in ("ev_cred", "ev_ca", "ev_cb")], 1)
        xs.append(t.max(1) - t.min(1))
        ys.append(s["posted"][ok] - t.max(1))
        k += 1
    x, y = np.concatenate(xs), np.concatenate(ys)
    marg = LT.EmpiricalLogPDF(y, CAP_BW_Y)
    return dict(joint=AT.CondPDF(x, y, marg, CAP_BW_X), span=float(x.max()), mc_runs=k, samples=int(y.size))


def rate_model(cfg, seeds):
    """C3's rate model (sna/decoys.py) at the address level: the mean captures over the run's span of an address that
    holds a real device and of one that holds decoys only, and the share of addresses that hold a real device."""
    real, dec, n_r, n_all = [], [], 0, 0
    for sd in seeds:
        run = S.simulate(cfg, sd)
        src, c = DC.captures_per_source(run)
        if run.addresses is None:
            holds = src < 100_000
            n_r += cfg.real_devices
            n_all += cfg.real_devices + cfg.decoy_sources
        else:
            ra = {int(a) for i, v in run.addresses.items() if i < 100_000 for a in v}
            holds = np.isin(src, list(ra))
            n_r += len(ra)
            n_all += len({int(a) for v in run.addresses.values() for a in v})
        real.append(c[holds])
        dec.append(c[~holds])
    return dict(lam_real=float(np.concatenate(real).mean()), lam_decoy=float(np.concatenate(dec).mean()),
                pi_real=n_r / n_all)


def rate_key(job, variant, R):
    return f"rate_{job}_{variant}_R{R:g}"


def rates(out, job, variant, R):
    key = ("rate", job, variant, R)
    if key not in _C:
        p = Path(out) / "models" / f"d_{rate_key(job, variant, R)}.json"
        if p.exists():
            _C[key] = json.loads(p.read_text())
        else:
            _C[key] = rate_model(config(job, variant, R), [MODEL_SEED0 + SLOT["rate"] + k for k in range(3)])
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(_C[key]))
    return _C[key]


# =========================================================================== scoring
def pack(labs, scs):
    """Per-record (labels, scores) as three flat arrays."""
    off = np.r_[0, np.cumsum([x.size for x in labs])].astype(np.int64)
    return dict(lab=np.concatenate(labs).astype(np.int64) if labs else np.zeros(0, np.int64),
                sc=np.concatenate(scs).astype(np.float32) if scs else np.zeros(0, np.float32), off=off)


def unpack(v):
    o = v["off"]
    return [v["lab"][o[i]:o[i + 1]] for i in range(o.size - 1)], [v["sc"][o[i]:o[i + 1]].astype(float) for i in range(o.size - 1)]


def observer_pass(cand, g, u, truth_sub=None, truth_dev=None):
    """The repo's observer (attacks.score_blocks, devscore.Collector) on the records with times u, under density g:
    per record, each address's log summed likelihood over its packets."""
    n = u.size
    lo, hi = AT._band(u, g)
    col = DS.Collector(n, cand["dev"])

    def fn(rows, k0, k1):
        return dict(obs=g(u[rows][:, None] - cand["t"][None, k0:k1]))
    tr = dict(sub=np.full(n, -1, np.int64) if truth_sub is None else truth_sub,
              dev=np.full(n, -1, np.int64) if truth_dev is None else truth_dev)
    AT.score_blocks(lo, hi, cand, fn, tr, ("obs",), extra=lambda nm, rows, a, b, W, is_t: col(rows, a, b, W))
    return KR.vectors(col, n)


def base_pass(run, m, R, run_id, otc_m=None):
    """The naive observer through attacks.compute (or onetime.compute), with the tie order drawn from TIE_SEED, the
    cell and the run id. Returns (tables, collector)."""
    rng = np.random.default_rng([TIE_SEED, int(R), int(run_id)])
    hk = ST._Hooks()
    if otc_m is not None:
        from . import onetime as OT
        pick = int(CO._pick(R, run_id, 4, 1, np.arange(P.N_NODES))[0])
        tab = OT.compute(run, otc_m, rng, hooks=hk.dict(), pick=pick)
    else:
        tab = AT.compute(run, m, rng, vantages=("observer",), hooks=hk.dict())
    return tab, hk.col


def meta_of(run, tab):
    """Per scored record: its identity, time and capture address (tied labels), and each identity's pool of addresses
    in the tied labels (the addresses that are labels at all, i.e. sent a packet)."""
    rec, tie = tab["_rec"], tab["_tie"]
    s = run.subs
    ident = s["src"][rec["sub"]].astype(np.int64)
    addr = s["addr"][rec["sub"]].astype(np.int64) if "addr" in s else ident
    labels = np.unique(np.r_[AT.candidates(run)["dev"], s["src"]])
    pools = {}
    for i in np.unique(ident):
        p = run.addresses[int(i)] if run.addresses is not None else np.array([i], np.int64)
        p = p[np.isin(p, labels)]
        pools[int(tie(np.array([i]))[0])] = np.sort(tie(p)) if p.size else np.zeros(0, np.int64)
    return dict(sub=rec["sub"].astype(np.int32), ident=tie(ident), u=rec["u"], addr=tie(addr), pools=pools,
                labels=labels)


def rate_scores(run, tab, vec, rm):
    """The rate-aware observer: the naive scores plus the log probability that each address holds a real device,
    given its captures over the run's span, from the rate model (decoys.discounted at the address level)."""
    src, cnt = DC.captures_per_source(run)
    k = np.round(cnt).astype(int)
    lr = rm["pi_real"] * SS.poisson.pmf(k, rm["lam_real"])
    ld = (1 - rm["pi_real"]) * SS.poisson.pmf(k, rm["lam_decoy"])
    with np.errstate(divide="ignore", invalid="ignore"):
        logp = np.log(lr) - np.log(lr + ld)
    lab_t = tab["_tie"](src)
    o = np.argsort(lab_t)
    lab_t, logp = lab_t[o], logp[o]
    labs, scs = vec
    out_l, out_s = [], []
    for lab, sc in zip(labs, scs):
        pos = np.clip(np.searchsorted(lab_t, lab), 0, lab_t.size - 1)
        add = np.where(lab_t[pos] == lab, logp[pos], -np.inf)
        x = sc + add
        keep = np.isfinite(x)
        out_l.append(lab[keep])
        out_s.append(x[keep])
    return out_l, out_s


def clusters(cand, span, inferred=True):
    """Captures on the wire. Inferred (the capture-aware observer): an address's packets in time order, a new capture
    begun whenever the current one holds three packets or the next packet leaves more than span after its first.
    Otherwise (the oracle): the true captures. Returns per capture its address, first and last departure, packet count
    and up to three departures."""
    t, dev = cand["t"], cand["dev"]
    if inferred:
        o = np.lexsort((t, dev))
        cid = np.empty(t.size, np.int64)
        c, prev, start, n = -1, None, 0.0, 0
        for j in o:
            if dev[j] != prev or n == 3 or t[j] - start > span:
                c += 1
                prev, start, n = dev[j], t[j], 0
            cid[j] = c
            n += 1
    else:
        _, cid = np.unique(cand["sub"], return_inverse=True)
    cid = cid.astype(np.int64)
    nc = int(cid.max()) + 1 if cid.size else 0
    o = np.lexsort((t, cid))
    first = np.r_[0, np.nonzero(np.diff(cid[o]))[0] + 1]
    cnt = np.diff(np.r_[first, o.size])
    times = np.full((nc, 3), np.nan)
    pos = np.arange(o.size) - np.repeat(first, cnt)
    keep = pos < 3
    times[cid[o][keep], pos[keep]] = t[o][keep]
    cd = dev[o][first]
    return dict(dev=cd, first=np.nanmin(times, 1), last=np.nanmax(times, 1), n=np.minimum(cnt, 3), times=times, cid=cid)


def exact_captures(cand, cid):
    """Inferred captures that are exactly one true capture: all its packets and only them."""
    sub = cand["sub"]
    pairs = np.unique(np.stack([cid, sub], 1), axis=0)
    one_sub = np.bincount(pairs[:, 0]) == 1
    ok_c = np.nonzero(one_sub)[0]
    sub_of = np.full(one_sub.size, -1, np.int64)
    sub_of[pairs[np.isin(pairs[:, 0], ok_c), 0]] = pairs[np.isin(pairs[:, 0], ok_c), 1]
    n_sub = dict(zip(*np.unique(sub, return_counts=True)))
    n_cid = np.bincount(cid)
    return int(sum(1 for c in ok_c if n_cid[c] == n_sub[sub_of[c]]))


def capture_scores(cand, u, g, capm, inferred=True):
    """The capture-aware observer (inferred) or the capture-distinct oracle: per record, each address's log summed
    likelihood over its captures. A capture of three packets scores log p(u - last | last - first) from the capture
    model; a capture of one or two packets scores the mean of the per-packet density g over its packets."""
    cl = clusters(cand, capm["span"], inferred)
    o = np.argsort(cl["last"], kind="stable")
    cl = {k: v[o] for k, v in cl.items()}
    J = capm["joint"]
    ymin = min(g.support[0], J.support[0])
    ymax = max(g.support[1], J.support[1])
    labs, scs = [], []
    for ur in u:
        a = np.searchsorted(cl["last"], ur - ymax - capm["span"])
        b = np.searchsorted(cl["last"], ur - min(ymin, 0.0), side="right")
        idx = np.arange(a, b)
        idx = idx[cl["first"][idx] <= ur - ymin]
        if idx.size == 0:
            labs.append(np.zeros(0, np.int64))
            scs.append(np.zeros(0))
            continue
        L = np.full(idx.size, -np.inf)
        full = cl["n"][idx] == 3
        if full.any():
            i3 = idx[full]
            L[full] = J(cl["last"][i3] - cl["first"][i3], ur - cl["last"][i3])
        if (~full).any():
            ip = idx[~full]
            tt = cl["times"][ip]
            gl = g(ur - np.where(np.isnan(tt), ur + 1e9, tt))
            with np.errstate(divide="ignore"):
                L[~full] = np.log(np.nanmean(np.where(np.isnan(tt), np.nan, np.exp(gl)), 1))
        ok = np.isfinite(L)
        d, L = cl["dev"][idx][ok], L[ok]
        if d.size == 0:
            labs.append(np.zeros(0, np.int64))
            scs.append(np.zeros(0))
            continue
        ud, inv = np.unique(d, return_inverse=True)
        mx = np.full(ud.size, -np.inf)
        np.maximum.at(mx, inv, L)
        tot = np.zeros(ud.size)
        np.add.at(tot, inv, np.exp(L - mx[inv]))
        labs.append(ud)
        scs.append(np.log(tot) + mx)
    return labs, scs


def others(run, tab, R, run_id, cand, g):
    """D3: N_OTHERS records introduced in the window, of any identity, drawn at random and scored by the observer, for
    the records that make a group impure."""
    s = run.subs
    cfg = run.cfg
    sub = np.nonzero(np.isfinite(s["posted"]) & (s["t0"] >= cfg.warmup_s) & (s["t0"] < cfg.warmup_s + cfg.measure_s))[0]
    rng = np.random.default_rng([OTHERS_SEED, int(R), int(run_id)])
    pick = np.sort(rng.choice(sub, size=min(N_OTHERS, sub.size), replace=False))
    u = s["posted"][pick]
    ident = tab["_tie"](s["src"][pick].astype(np.int64))
    v = observer_pass(cand, g, u, pick.astype(np.int64), ident)
    return dict(ident=ident, u=u, vec=pack(*v))


# =========================================================================== workers
def _record(run_id, run, meta, obs, t_sim, t_score, **kw):
    real, dec = EX.in_flight(run)
    return dict(run=run_id, sim_seconds=t_sim, score_seconds=t_score, meta=meta, obs=obs,
                stats=dict(real_in_flight=real, decoys_in_flight=dec, transactions=int(run.subs["t0"].size),
                           addresses=(None if run.addresses is None else len({int(a) for v in run.addresses.values() for a in v}))),
                **kw)


def rec_name(job, variant, R):
    return f"{job}__{variant}__R{R:g}"


def work(out, job, R, variant, run_id):
    from . import onetime as OT
    cfg = config(job, variant, R)
    otc = OT.is_onetime(cfg)
    t = time.time()
    run = (OT.simulate if otc else S.simulate)(cfg, traffic(out, R, run_id))
    t_sim = time.time() - t
    t = time.time()
    m = model(out, "main")
    tab, col = base_pass(run, m, R, run_id, otc_m=model(out, "otc") if otc else None)
    meta = meta_of(run, tab)
    n = tab["_rec"]["sub"].size
    vec = KR.vectors(col, n)
    obs = {"naive": pack(*vec)}
    kw = {}
    cand, u = tab["_cand"], tab["_rec"]["u"]
    if job == "d2":
        rm = rates(out, job, variant, R)
        obs["rate"] = pack(*rate_scores(run, tab, vec, rm))
        capm = model(out, "capture")
        g = m.pdf["g"]
        obs["capture"] = pack(*capture_scores(cand, u, g, capm, inferred=True))
        obs["oracle"] = pack(*capture_scores(cand, u, g, capm, inferred=False))
        cl = clusters(cand, capm["span"], True)
        kw["capture_inference"] = dict(captures_inferred=int(cl["n"].size), captures_true=int(np.unique(cand["sub"]).size),
                                       full=int((cl["n"] == 3).sum()), exact=exact_captures(cand, cl["cid"]))
        kw["rate_model"] = rm
    if job == "d3" and not variant.startswith("c6_"):
        kw["others"] = others(run, tab, R, run_id, cand, (model(out, "otc") if otc else m).pdf["g"])
    if job == "d4":
        for name in D4_MODELS:
            if name == "main":
                continue
            mm = model(out, name)
            obs[name] = pack(*observer_pass(cand, mm.pdf["g"], u, tab["_rec"]["sub"].astype(np.int64), tab["_rec"]["dev"]))
    meta.pop("labels")
    return [(rec_name(job, variant, R), _record(run_id, run, meta, obs, t_sim, time.time() - t, **kw))]


JOBS = {
    "d1": dict(variants=D1, cells=D1_CELLS),
    "d2": dict(variants=D2, cells=D2_CELLS),
    "d3": dict(variants=D3, cells=D3_CELLS),
    "d4": dict(variants=D4, cells=D4_CELLS),
}


def models_needed(job):
    return dict(d1=("main",), d2=("main", "capture"), d3=("main", "otc"), d4=("main",) + D4_MODELS[:-1] + ("gamma",))[job]


def tasks(out, job, runs, done, runs_of=None):
    j = JOBS[job]
    out_ = []
    for k in range(max(runs_of.values()) if runs_of else runs):
        for v in j["variants"]:
            for R in j["cells"][v]:
                n = runs_of.get((v, R), runs) if runs_of else runs
                if k < n and k not in done(rec_name(job, v, R)):
                    out_.append((str(out), job, R, v, k))
    return out_


def job_hash(job):
    j = JOBS[job]
    blob = json.dumps(dict(job=job, cells=j["cells"], variants=j["variants"], base=P.Config().hash_dict(),
                           c2=ST.c2_info()["config_hash"], models=models_needed(job)), sort_keys=True, default=str)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


# runs per cell of the full runs, from the dry run (PREDICTIONS_D1.md to PREDICTIONS_D4.md)
RUNS = {"d1": 400, "d2": 400, "d3": 400, "d4": 400}


def run(out, jobs, runs=None, workers="auto", label=None, dry=False):
    from . import runner as RN
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    p = out / "run_info.json"
    info = json.loads(p.read_text()) if p.exists() else {}
    seed_set = SEED_SETS[1] if dry else SEED_SETS[0]
    if info.get("seed_set", seed_set) != seed_set:
        raise SystemExit(f"{out} holds runs on the {info['seed_set']} seeds. Use a new folder.")
    info["seed_set"] = seed_set
    for job in jobs:
        h = job_hash(job)
        old = info.setdefault("jobs", {}).get(job)
        if old and old["hash"] != h:
            raise SystemExit(f"{out} holds {job} runs made under other settings. Use a new folder.")
        n = runs if runs is not None else RUNS[job]
        info["jobs"][job] = dict(hash=h, cells={v: list(c) for v, c in JOBS[job]["cells"].items()},
                                 runs=max(n, (old or {}).get("runs", 0)))
    if dry:
        label = label if (label or "").startswith("dry") else "dry run" + (f": {label}" if label else "")
    info.setdefault("code_commit", ST.git_commit())
    info.setdefault("predictions_commit", {e: ST.git_commit(ROOT / f"PREDICTIONS_{e}.md") for e in ("D1", "D2", "D3", "D4")})
    info.setdefault("c2_config_hash", ST.c2_info()["config_hash"])
    info.setdefault("seeds", dict(traffic=(f"sha256 of '{EVAL_TAG}', the volume and the run id" if not dry else
                                           f"{DRY_SEED0} + 1000 R + run id (model seeds)"),
                                  models={k: MODEL_SEED0 + v for k, v in SLOT.items()}, tie=TIE_SEED, others=OTHERS_SEED,
                                  signs=SIGN_SEED, purity=PURITY_SEED, gamma=GAMMA_SEED))
    v = EX.versions()
    if "versions" not in info:
        info["versions"] = v
    elif info["versions"] != v:
        info.setdefault("versions_on_resume", []).append(v)
    if label:
        info["label"] = label
    p.write_text(json.dumps(info, indent=1))
    for job in jobs:
        for name in models_needed(job):
            model(out, name)
        if job == "d2":
            for var, cells in D2_CELLS.items():
                for R in cells:
                    rates(out, job, var, R)
    done = lambda name: RN.done_runs(out, name)  # noqa: E731
    todo = []
    for job in jobs:
        todo += tasks(out, job, runs if runs is not None else RUNS[job], done)
    t0 = time.time()
    RN.execute(todo, work, out, workers, label=",".join(jobs))
    info = json.loads(p.read_text())
    info.setdefault("elapsed_min", {})[",".join(jobs)] = (time.time() - t0) / 60
    p.write_text(json.dumps(info, indent=1))
    dry_ = info.get("label", "").startswith("dry")
    (out / ("costs_dry_run.json" if dry_ else "costs.json")).write_text(json.dumps(costs(out), indent=1))
    from . import reportd as RD
    RD.write_all(out, dry_)


def costs(out):
    """Mean worker seconds of one run of each job, variant and cell (simulation and scoring), from the raw files."""
    from . import runner as RN
    res = {}
    for p in sorted((Path(out) / "raw").glob("d*__*.pkl.gz")):
        name = p.name[:-len(".pkl.gz")]
        recs = RN.load(out, name)
        res[name.replace("__", "|")] = float(np.mean([r["sim_seconds"] + r["score_seconds"] for r in recs])) if recs else None
    return res


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(prog="python -m sna.dexp")
    ap.add_argument("jobs", nargs="+", choices=sorted(JOBS))
    ap.add_argument("--runs", type=int, default=None, help="runs per cell (default: each job's count in RUNS)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", default="auto")
    ap.add_argument("--label", default=None)
    ap.add_argument("--dry", action="store_true", help="a dry run on model seeds, labelled as one")
    ap.add_argument("--tables", action="store_true", help="only rewrite the tables from the raw files")
    a = ap.parse_args(argv)
    if a.tables:
        from . import reportd as RD
        info = json.loads((Path(a.out) / "run_info.json").read_text())
        RD.write_all(Path(a.out), info.get("label", "").startswith("dry"))
        return
    run(a.out, a.jobs, a.runs, a.workers, a.label, a.dry)


if __name__ == "__main__":
    main()
