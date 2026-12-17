"""The Decoy-Classifier of F4 (FPLAN.md B9): can a vantage tell a rule 1 decoy submission from a real one?

Units. A unit is one submission (one transaction) as a vantage sees it. The grouping of packets into submissions is
given to the classifier (an upper bound on what it can do with these features):
  observer      every first-hop packet of the submission, partial packets included (it sees every device packet)
  first_relay   per node, the submission's first-hop packets that node received; one unit per (submission, node)
  validator     the submission's CV-1 at the validator, which sees the token and so the identity
Labels. 1 for a rule 1 decoy (a real device's or a filler's), 0 for a capture (a real device's or a filler's own).

Features per unit, from the unit's address (identity at the validator) as seen at that vantage only:
  log(1 + time since the address's previous unit at the vantage), capped at one day
  whether that time is below the 40-minute skip window
  log(1 + the address's packets at the vantage within 30 minutes either side of the unit)
  hour of day (sine and cosine) and position within the clock hour (sine and cosine)
The classifier is an L2-regularised logistic regression (numpy and scipy only), trained on runs of the cell on the F
model seeds and scored on the evaluation runs. The area under the ROC curve carries a bootstrap interval that resamples
whole runs.

The discount. For the Forensic Attacker, each first-hop packet's observer likelihood is multiplied by the classifier's
probability that its submission is not a decoy (f.weighted_pass).
"""
from __future__ import annotations

import math

import numpy as np
from scipy import optimize as OPT

from . import params as P
from . import sim as S

VANTAGES = ("observer", "first_relay", "validator")
GAP_S = 2400.0
NEAR_S = 1800.0
DT_CAP_S = 86400.0
L2 = 1e-3
BOOT = 1000
FEATURES = ("log1p_dt_prev", "dt_below_40min", "log1p_near_packets", "hour_sin", "hour_cos", "inhour_sin", "inhour_cos")


def _features(t, addr, near):
    """Feature rows for units at times t from addresses addr; near: each unit's packet count around it."""
    o = np.lexsort((t, addr))
    dt = np.full(t.size, DT_CAP_S)
    same = np.r_[False, addr[o][1:] == addr[o][:-1]]
    d = np.r_[DT_CAP_S, np.diff(t[o])]
    dt[o] = np.where(same, np.minimum(d, DT_CAP_S), DT_CAP_S)
    tod = 2 * np.pi * np.mod(t, P.DAY_S) / P.DAY_S
    inh = 2 * np.pi * np.mod(t, 3600.0) / 3600.0
    return np.stack([np.log1p(dt), (dt < GAP_S).astype(float), np.log1p(near), np.sin(tod), np.cos(tod),
                     np.sin(inh), np.cos(inh)], 1)


def _near(t_unit, addr_unit, t_pk, addr_pk):
    """Each unit's count of its address's packets within NEAR_S either side."""
    out = np.zeros(t_unit.size)
    o = np.lexsort((t_pk, addr_pk))
    ap, tp = addr_pk[o], t_pk[o]
    for a in np.unique(addr_unit):
        m = addr_unit == a
        lo, hi = np.searchsorted(ap, a, "left"), np.searchsorted(ap, a, "right")
        ts = tp[lo:hi]
        out[m] = np.searchsorted(ts, t_unit[m] + NEAR_S, "right") - np.searchsorted(ts, t_unit[m] - NEAR_S, "left")
    return out


def units(run, vantage):
    """One vantage's units of a run: dict(t, addr, sub, label, real (the unit's identity is a real device), X)."""
    s, ev = run.subs, run.events
    decoy_tx = s["self_decoy"] if "self_decoy" in s else np.zeros(s["t0"].size, bool)
    if vantage == "validator":
        t = ev["t_arr"][s["ev_cv1"]]
        sub = np.arange(s["t0"].size)
        addr = s["src"].astype(np.int64)
        near = _near(t, addr, t, addr)
        node = np.zeros(sub.size, np.int64)
    else:
        pk = np.nonzero((ev["src"] == S.EXT) & (ev["dst"] < P.N_NODES))[0]
        sub_pk = ev["sub"][pk].astype(np.int64)
        addr_pk = ev["ext_src"][pk].astype(np.int64)
        t_pk = ev["t_send"][pk] if vantage == "observer" else ev["t_arr"][pk]
        node_pk = ev["dst"][pk].astype(np.int64) if vantage == "first_relay" else np.zeros(pk.size, np.int64)
        key = sub_pk * (P.N_NODES + 1) + node_pk
        uk, first = np.unique(key, return_index=True)
        tmin = np.full(uk.size, np.inf)
        np.minimum.at(tmin, np.searchsorted(uk, key), t_pk)
        sub, node, addr, t = uk // (P.N_NODES + 1), uk % (P.N_NODES + 1), addr_pk[first], tmin
        near = np.zeros(t.size)
        for X in np.unique(node):                        # each node counts only the packets it received
            m, mp = node == X, node_pk == X
            near[m] = _near(t[m], addr[m], t_pk[mp], addr_pk[mp])
        addr = addr * (P.N_NODES + 1) + node             # a relay's history of an address is its own
    clock0 = (run.population or {}).get("clock0", 0.0)
    X = _features(t + clock0, addr, near)                # the attacker reads the wall clock
    return dict(t=t, addr=addr, sub=sub, label=decoy_tx[sub].astype(np.int8), real=~s["decoy"][sub], X=X, node=node)


def fit(units_list):
    """An L2 logistic regression on the pooled units: (mean, sd, weights with the intercept last)."""
    X = np.concatenate([u["X"] for u in units_list])
    y = np.concatenate([u["label"] for u in units_list]).astype(float)
    mu, sd = X.mean(0), X.std(0)
    sd = np.where(sd > 0, sd, 1.0)
    Z = np.c_[(X - mu) / sd, np.ones(X.shape[0])]

    def f(w):
        z = Z @ w
        nll = np.sum(np.logaddexp(0.0, z) - y * z) / y.size + L2 * np.sum(w[:-1] ** 2)
        p = 1.0 / (1.0 + np.exp(-z))
        grad = Z.T @ (p - y) / y.size
        grad[:-1] += 2 * L2 * w[:-1]
        return nll, grad
    w = OPT.minimize(f, np.zeros(Z.shape[1]), jac=True, method="L-BFGS-B").x
    return dict(mu=mu.tolist(), sd=sd.tolist(), w=w.tolist(), n=int(y.size), decoy_share=float(y.mean()))


def predict(model, X):
    """The probability that each unit is a decoy."""
    mu, sd, w = (np.asarray(model[k], float) for k in ("mu", "sd", "w"))
    z = np.c_[(X - mu) / sd, np.ones(X.shape[0])] @ w
    return 1.0 / (1.0 + np.exp(-z))


def auc(score, label):
    """The area under the ROC curve (ties count one half)."""
    score, label = np.asarray(score, float), np.asarray(label)
    pos, neg = score[label == 1], score[label == 0]
    if pos.size == 0 or neg.size == 0:
        return math.nan
    sn = np.sort(neg)
    return float(((np.searchsorted(sn, pos, "left") + np.searchsorted(sn, pos, "right")) / 2.0).sum() / (pos.size * neg.size))


def auc_boot(per_run, seed, reps=BOOT):
    """AUC over pooled runs, with a 95% interval that resamples whole runs. per_run: [(score, label)]."""
    sc = [np.asarray(a, float) for a, _ in per_run]
    lb = [np.asarray(b) for _, b in per_run]
    est = auc(np.concatenate(sc), np.concatenate(lb)) if sc else math.nan
    if len(sc) < 2:
        return est, math.nan, math.nan
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(reps):
        idx = rng.integers(0, len(sc), len(sc))
        v = auc(np.concatenate([sc[i] for i in idx]), np.concatenate([lb[i] for i in idx]))
        if np.isfinite(v):
            vals.append(v)
    if not vals:
        return est, math.nan, math.nan
    return est, float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))
