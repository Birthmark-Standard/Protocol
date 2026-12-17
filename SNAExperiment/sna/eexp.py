"""Experiments E2 to E5: the K-record attacker (sna/krecord.py) under conditions less favourable to it.

E2  address sharing and churn: the wire shows an address, which several identities may share and an identity may
    change (params addr_share, addr_pool, addr_mode); the attacker names an address. On three cells a volume-only
    attacker names the address with the most first-hop packets in the naive observer's windows.
E3  observer strength and decoy realism: the naive observer; the rate-aware observer with Poisson counts
    (sna/decoys.py, at the address level) and with counts fitted per workload; the capture-aware observer; and the
    capture-distinct oracle (an upper bound), under W0 to W3, W3mis, W1mis and W2mis, and one cell with address
    sharing whose decoys do not share.
E4  grouping: the K records are every s-th record of the device (stride), and a share of them may belong to other
    identities (purity).
E5  attacker specification: the observer's models fitted on fewer model runs, and on configurations whose holds are
    mis-set, or as one gamma density with no per-hop structure.

Only the passive observer is scored. Every K > 1 attacker is given a grouping of K records that it is told come from
one device.

Truth. A record's device is its identity. Under the address layer the attacker names an address, and the address is
right when it belongs to the identity's pool. The strict version counts it right only when it is the address the
group's records used most. Chance is a uniform guess among the addresses feasible in every record of the group.

Seeds. Evaluation: the first 8 bytes of SHA-256 of 'sna-e-eval|R=<R>|run=<run id>', shifted right one bit. Models:
MODEL_SEED0 onward. Dry runs: DRY_SEED0 + 1000 R + run id. None is used by any earlier experiment, run or model.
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
from . import decoys as DC
from . import devscore as DS
from . import experiment as EX
from . import krecord as KR
from . import lottery as LT
from . import params as P
from . import sim as S
from . import stronger as ST

ROOT = ST.ROOT
EVAL_TAG = "sna-e-eval"
MODEL_SEED0 = 1_900_000_000
DRY_SEED0 = 1_950_000_000
SLOT = dict(main=0, rate=100_000, mis1=200_000, mis2=300_000, capture=500_000, rate_fit=600_000)
RATE_FIT_RUNS = {1: 200, 100: 20}              # model runs per cell for the fitted count model
TIE_SEED, OTHERS_SEED, SIGN_SEED, PURITY_SEED, BOOT_SEED, GAMMA_SEED = (19_000_000, 19_100_000, 19_200_000, 19_300_000,
                                                                       19_400_000, 19_500_000)
SEED_SETS = ST.SEED_SETS
E_PARAMS = json.loads((Path(__file__).resolve().parent / "e_params.json").read_text())
R100_WINDOW = E_PARAMS["window_R100"]          # E2, E3 at R = 100: a 2-hour window
E4_R100_WINDOW = E_PARAMS["window_E4_R100"]    # E4 at R = 100: a device needs 25 records for K = 5 at stride 5
N_OTHERS = 400                                 # E4: records of other identities scored per run, for impure groups
PAIR_TOP = 20                                  # the pair-aware attacker's candidate addresses

KS = {1: (1, 2, 3, 5, 10, 20), 100: (1, 5)}
E3_KS = {1: (1, 5, 10), 100: (1,)}
E4_KS = (3, 5, 10, 20)
E4_STRIDES = (1, 2, 5, 10)
E4_PURITY = ((1.0, (1, 2, 5, 10)), (0.8, (1, 5)), (0.5, (1, 5)))
E4_R100 = dict(K=(5,), strides=(1, 5), purity=(1.0, 0.8))
E5_KS = (1, 5, 10)
LC_RUNS = (1, 3, 10, 30)
HOLDS = ("relay1_mean", "relay2_mean", "dev_cred_mean", "dev_content_mean", "c_hold_mean", "v_hold_mean", "fanout_mean",
         "gk_mean", "cs_mean", "pm_mean")
RUNG_FACTOR = {1: (0.75, 1.25), 2: (0.5, 2.0)}   # (down, up) for each rung

E2 = {"control": {}, "share2": dict(addr_share=2), "share5": dict(addr_share=5), "share20": dict(addr_share=20),
      "share5u": dict(addr_share=5, addr_share_decoy=1),
      "pool2": dict(addr_pool=2), "pool3": dict(addr_pool=3),
      "pool2u": dict(addr_pool=2, addr_pool_decoy=1), "pool3u": dict(addr_pool=3, addr_pool_decoy=1),
      "sticky3": dict(addr_pool=3, addr_mode="sticky", addr_stay=10.0),
      "share5pool2": dict(addr_share=5, addr_pool=2)}
E2_CELLS = {v: ((1, 100) if v in ("control", "share5", "pool2") else (1,)) for v in E2}
E2_PAIR = ("pool2", "pool3", "pool2u", "pool3u", "sticky3", "share5pool2")
E2_VOLUME = ("control", "share5", "share5u")    # the volume-only attacker, at R = 1
E3 = {"W0": {}, "W1": dict(workload="W1"), "W2": dict(workload="W2"), "W3": dict(workload="W3"),
      "W3mis": dict(workload="W3mis"), "W1mis": dict(workload="W1mis"), "W2mis": dict(workload="W2mis"),
      "share5u": dict(addr_share=5, addr_share_decoy=1)}
E3_R1_ONLY = ("W1mis", "W2mis", "share5u")
E3_CELLS = {v: ((1,) if v in E3_R1_ONLY else (1, 100)) for v in E3}
E4 = {"W0": {}}
E4_CELLS = {"W0": (1, 100)}
E5 = {"W0": {}, "W1": dict(workload="W1")}
E5_CELLS = {"W0": (1,), "W1": (1,)}
E5_MODELS = tuple(f"lc{n}" for n in LC_RUNS) + ("main", "mis1", "mis2", "gamma")
OBSERVERS = ("naive", "rate", "rate_fit", "capture", "oracle")
CAPTURE_OBSERVERS = ("capture", "oracle")
LABEL = {"naive": "naive observer", "rate": "rate-aware observer, Poisson counts (misspecified)",
         "rate_fit": "rate-aware observer, counts fitted per workload", "capture": "capture-aware observer",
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


def cell_config(R, window=None, **kw):
    """The main configuration of one cell, with the D and windows of e_params.json, 100 decoys in flight, and the
    given options. Without a window, the scored window of R = 1 is extended to 200 real records per run."""
    D = E_PARAMS["D"]
    measure = EX.window_s(R, D, E_PARAMS["window"]) if window is None else window
    return P.Config(real_rate=R / D, decoy_rate=EX.DECOYS / D, measure_s=measure, warmup_len=E_PARAMS["warmup"],
                    cooldown_len=E_PARAMS["cooldown"], **kw)


def config(job, variant, R):
    kw = dict(e2=E2, e3=E3, e4=E4, e5=E5)[job][variant]
    window = None if R == 1 else (E4_R100_WINDOW if job == "e4" else R100_WINDOW)
    return cell_config(R, window=window, **kw)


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
    if name == "main":
        return AT.build_models(main_config(), seed0=MODEL_SEED0 + SLOT["main"])
    if name.startswith("lc"):
        return AT.build_models(main_config(), seed0=MODEL_SEED0 + SLOT["main"], runs=int(name[2:]))
    if name in ("mis1", "mis2"):
        return AT.build_models(misspecified(int(name[3])), seed0=MODEL_SEED0 + SLOT[name])
    if name == "gamma":
        return gamma_model(model(None, "main"))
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
                print(f"models (E, {name}): {time.time() - t:.0f} s", flush=True)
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


GammaModels.__module__ = "sna.eexp"           # pickled models load the same when this module runs as __main__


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


def capture_model(seed0, min_samples=600_000, cfg=None):
    """The capture-level density from the model seeds: log p(u - last | last - first), u the record time and first and
    last the departures of a capture's first and last first-hop packet, and the longest spread seen. Bins of CAP_BW_Y
    and CAP_BW_X seconds. cfg: the configuration attacked (default: the main configuration)."""
    mc = (main_config() if cfg is None else cfg).with_(decoy_rate=0.0, real_rate=0.2)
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
    """The Poisson rate model of sna/decoys.py at the address level: the mean captures over the run's span of an address that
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


def rate_fit_model(cfg, seeds):
    """The fitted count model: each address's captures over the run's span (its first-hop packets / 3), for addresses
    that hold a real device and for decoy-only addresses, pooled over model runs of the same cell and workload, and
    the share of addresses that hold a real device."""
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
    return dict(real=np.concatenate(real).tolist(), decoy=np.concatenate(dec).tolist(), pi_real=n_r / n_all,
                runs=len(seeds))


def _rate_fit_job(out, job, variant, R):
    p = Path(out) / "models" / f"d_{rate_key(job, variant, R)}_fit.json"
    if not p.exists():
        m = rate_fit_model(config(job, variant, R), [MODEL_SEED0 + SLOT["rate_fit"] + k for k in range(RATE_FIT_RUNS[int(R)])])
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m))
    return []


def rates_fit(out, job, variant, R):
    key = ("rate_fit", job, variant, R)
    if key not in _C:
        _rate_fit_job(out, job, variant, R)
        _C[key] = json.loads((Path(out) / "models" / f"d_{rate_key(job, variant, R)}_fit.json").read_text())
    return _C[key]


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


class Flat:
    """The volume-only attacker's density: 1 wherever the naive observer's density g is nonzero, 0 elsewhere. Under it an
    address's score is the log of its count of the first-hop packets the naive observer sums over for the record."""

    def __init__(self, g):
        self.g, self.support = g, g.support

    def __call__(self, y):
        return np.where(np.isfinite(self.g(y)), 0.0, -np.inf)


def base_pass(run, m, R, run_id):
    """The naive observer through attacks.compute, with the tie order drawn from TIE_SEED, the cell and the run id.
    Returns (tables, collector)."""
    rng = np.random.default_rng([TIE_SEED, int(R), int(run_id)])
    hk = ST._Hooks()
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


def rate_scores(run, tab, vec, rm, fitted=False):
    """The rate-aware observer: the naive scores plus the log probability that each address holds a real device,
    given its captures over the run's span. Poisson counts (decoys.discounted at the address level), or with fitted,
    the count distributions of the fitted model, each a Gaussian kernel density (Scott's bandwidth) of the pooled
    counts."""
    src, cnt = DC.captures_per_source(run)
    if fitted:
        def dens(x):
            x = np.asarray(x, float)
            if x.std() == 0:
                x = x + np.random.default_rng(0).normal(0, 0.5, x.size)
            return SS.gaussian_kde(x)(cnt)
        lr = rm["pi_real"] * np.maximum(dens(rm["real"]), 1e-300)
        ld = (1 - rm["pi_real"]) * np.maximum(dens(rm["decoy"]), 1e-300)
    else:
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
        _, cid = np.unique(true_groups(cand["sub"]), return_inverse=True)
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


def true_groups(sub):
    """Each packet's true capture: its sub, or for a packet of no capture (sub -1: a rule 2 partial packet, E6) a group of
    its own. Every E2 to E5 packet belongs to a capture, so there it is sub itself."""
    sub = np.asarray(sub, np.int64)
    return np.where(sub >= 0, sub, -1 - np.arange(sub.size, dtype=np.int64))


def exact_captures(cand, cid):
    """Inferred captures that are exactly one true capture: all its packets and only them (a packet of no capture is a
    group of its own)."""
    sub = true_groups(cand["sub"])
    pairs = np.unique(np.stack([cid, sub], 1), axis=0)
    one_sub = np.bincount(pairs[:, 0]) == 1
    ok_c = np.nonzero(one_sub)[0]
    sub_of = np.full(one_sub.size, -1, np.int64)
    sub_of[pairs[np.isin(pairs[:, 0], ok_c), 0]] = pairs[np.isin(pairs[:, 0], ok_c), 1]
    n_sub = dict(zip(*np.unique(sub, return_counts=True)))
    n_cid = np.bincount(cid)
    return int(sum(1 for c in ok_c if n_cid[c] == n_sub[sub_of[c]]))


def capture_scores(cand, u, g, capm, inferred=True):
    """The capture-aware observer (inferred) or the capture-distinct oracle: per record, each capture's log likelihood.
    A capture of three packets scores log p(u - last | last - first) from the capture model; a capture of one or two
    packets scores the mean of the per-packet density g over its packets. Returns per record (capture ids, log
    likelihoods) and each capture's address. An address's score for one record is its captures' summed likelihood
    (capture_to_address); a group of K records is decided over distinct captures (reporte.decide_distinct)."""
    cl = clusters(cand, capm["span"], inferred)
    o = np.argsort(cl["last"], kind="stable")
    cl = {k: v[o] for k, v in cl.items()}
    J = capm["joint"]
    ymin = min(g.support[0], J.support[0])
    ymax = max(g.support[1], J.support[1])
    ids, scs = [], []
    for ur in u:
        a = np.searchsorted(cl["last"], ur - ymax - capm["span"])
        b = np.searchsorted(cl["last"], ur - min(ymin, 0.0), side="right")
        idx = np.arange(a, b)
        idx = idx[cl["first"][idx] <= ur - ymin]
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
        ids.append(idx[ok].astype(np.int64))
        scs.append(L[ok])
    return ids, scs, cl["dev"]


def capture_to_address(ids, L, cap_addr):
    """One record's address-level scores from its captures: each address's log summed likelihood."""
    if ids.size == 0:
        return np.zeros(0, np.int64), np.zeros(0)
    ud, inv = np.unique(cap_addr[ids], return_inverse=True)
    mx = np.full(ud.size, -np.inf)
    np.maximum.at(mx, inv, L)
    tot = np.zeros(ud.size)
    np.add.at(tot, inv, np.exp(L - mx[inv]))
    return ud, np.log(tot) + mx


def others(run, tab, R, run_id, cand, g):
    """E4: N_OTHERS records introduced in the window, of any identity, drawn at random and scored by the observer, for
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
    cfg = config(job, variant, R)
    t = time.time()
    run = S.simulate(cfg, traffic(out, R, run_id))
    t_sim = time.time() - t
    t = time.time()
    m = model(out, "main")
    tab, col = base_pass(run, m, R, run_id)
    meta = meta_of(run, tab)
    n = tab["_rec"]["sub"].size
    vec = KR.vectors(col, n)
    obs = {"naive": pack(*vec)}
    kw = {}
    cand, u = tab["_cand"], tab["_rec"]["u"]
    if job == "e3":
        rm = rates(out, job, variant, R)
        obs["rate"] = pack(*rate_scores(run, tab, vec, rm))
        rf = rates_fit(out, job, variant, R)
        obs["rate_fit"] = pack(*rate_scores(run, tab, vec, rf, fitted=True))
        capm = model(out, "capture")
        g = m.pdf["g"]
        for name, inf in (("capture", True), ("oracle", False)):
            ids, L, cap_addr = capture_scores(cand, u, g, capm, inferred=inf)
            obs[name] = dict(pack(ids, L), cap_addr=cap_addr.astype(np.int64))
        cl = clusters(cand, capm["span"], True)
        kw["capture_inference"] = dict(captures_inferred=int(cl["n"].size), captures_true=int(np.unique(cand["sub"]).size),
                                       full=int((cl["n"] == 3).sum()), exact=exact_captures(cand, cl["cid"]))
        kw["rate_model"] = rm
        kw["rate_fit_model"] = dict(runs=rf["runs"], pi_real=rf["pi_real"], real_mean=float(np.mean(rf["real"])),
                                    real_sd=float(np.std(rf["real"])), decoy_mean=float(np.mean(rf["decoy"])),
                                    decoy_sd=float(np.std(rf["decoy"])), n_real=len(rf["real"]), n_decoy=len(rf["decoy"]))
    if job == "e2" and variant in E2_VOLUME and R == 1:
        obs["volume"] = pack(*observer_pass(cand, Flat(m.pdf["g"]), u, tab["_rec"]["sub"].astype(np.int64),
                                            tab["_rec"]["dev"]))
    if job == "e4":
        kw["others"] = others(run, tab, R, run_id, cand, m.pdf["g"])
    if job == "e5":
        for name in E5_MODELS:
            if name == "main":
                continue
            mm = model(out, name)
            obs[name] = pack(*observer_pass(cand, mm.pdf["g"], u, tab["_rec"]["sub"].astype(np.int64), tab["_rec"]["dev"]))
    meta.pop("labels")
    return [(rec_name(job, variant, R), _record(run_id, run, meta, obs, t_sim, time.time() - t, **kw))]


JOBS = {
    "e2": dict(variants=E2, cells=E2_CELLS),
    "e3": dict(variants=E3, cells=E3_CELLS),
    "e4": dict(variants=E4, cells=E4_CELLS),
    "e5": dict(variants=E5, cells=E5_CELLS),
}


def models_needed(job):
    return dict(e2=("main",), e3=("main", "capture"), e4=("main",), e5=("main",) + E5_MODELS[:-1] + ("gamma",))[job]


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
                           main_config_hash=E_PARAMS["main_config_hash"], models=models_needed(job),
                           observers=OBSERVERS if job == "e3" else None,
                           volume=E2_VOLUME if job == "e2" else None), sort_keys=True, default=str)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


# runs per cell of the full runs (PREDICTIONS_E2.md to PREDICTIONS_E5.md)
RUNS = {"e2": 400, "e3": 400, "e4": 400, "e5": 400}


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
    info.setdefault("predictions_commit", {e: ST.git_commit(ROOT / "archive" / f"PREDICTIONS_{e}.md") for e in ("E2", "E3", "E4", "E5")})
    info.setdefault("main_config_hash", E_PARAMS["main_config_hash"])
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
        if job == "e3":
            from . import runner as RN_
            for var, cells in E3_CELLS.items():
                for R in cells:
                    rates(out, job, var, R)
            RN_.execute([(str(out), job, var, R) for var, cells in E3_CELLS.items() for R in cells
                         if not (Path(out) / "models" / f"d_{rate_key(job, var, R)}_fit.json").exists()],
                        _rate_fit_job, out, workers, label="fitted count models")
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
    from . import reporte as RE
    RE.write_all(out, dry_)


def costs(out):
    """Mean worker seconds of one run of each job, variant and cell (simulation and scoring), from the raw files."""
    from . import runner as RN
    res = {}
    for p in sorted((Path(out) / "raw").glob("e*__*.pkl.gz")):
        name = p.name[:-len(".pkl.gz")]
        recs = RN.load(out, name)
        res[name.replace("__", "|")] = float(np.mean([r["sim_seconds"] + r["score_seconds"] for r in recs])) if recs else None
    return res


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(prog="python -m sna.eexp")
    ap.add_argument("jobs", nargs="+", choices=sorted(JOBS))
    ap.add_argument("--runs", type=int, default=None, help="runs per cell (default: each job's count in RUNS)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", default="auto")
    ap.add_argument("--label", default=None)
    ap.add_argument("--dry", action="store_true", help="a dry run on model seeds, labelled as one")
    ap.add_argument("--tables", action="store_true", help="only rewrite the tables from the raw files")
    a = ap.parse_args(argv)
    if a.tables:
        from . import reporte as RE
        info = json.loads((Path(a.out) / "run_info.json").read_text())
        RE.write_all(Path(a.out), info.get("label", "").startswith("dry"))
        return
    run(a.out, a.jobs, a.runs, a.workers, a.label, a.dry)


if __name__ == "__main__":
    from sna import eexp as _module            # run as sna.eexp, so the models' classes pickle under one name
    _module.main()
