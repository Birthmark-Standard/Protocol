"""Scoring for the G series (GPLAN.md): who does each vantage name for each batch of records?

Records publish in batches, so every record of a batch has the same publication time. A vantage's evidence about a record
is therefore the same for the whole batch, except at a content server, which knows the record itself. The scores are one
matrix per vantage: batches by identities. This gives the decisions attacks.compute gives, and stays fast when every
identity sends 60 packets a bundle.

Vantages. Those of F1: observer, first_hop, cred_processor, gatekeeper, combined, content_server, validator. Two more:
  every_link        sees every packet on every link and the registry frames each content server sends, and reads none. It
                    is also told which hop each packet is on. See EveryLink.
  *_informed        observer and validator that know which bundles each identity left out, and weight each bundle by the
                    captures such a bundle carries on average (learned on model runs). Only where bundles are left out.

filler_known q: the attacker recognizes a share q of the filler and drops it from its candidates. q = 1 is the positive
control.
"""
from __future__ import annotations

import numpy as np

from . import attacks as AT
from . import lottery as LT
from . import params as P
from . import sim as S

F1_VANTAGES = ("observer", "first_hop", "cred_processor", "gatekeeper", "combined", "content_server", "validator")
NODE_VANTAGES = ("first_hop", "cred_processor", "gatekeeper", "combined")
FLOOR = 1e-300


# =========================================================================== the model side
def reg_lag(cfg, seeds):
    """Samples of (registry submission - content arrival) at a content server, for EveryLink. Under relay_release: of (ready -
    content arrival), the wait before the shared registry schedule. There the arrivals sit at fixed clock times, so the wait
    for that schedule is no random part of the lag: it follows from the clock, which everybody sees."""
    out = []
    for sd in seeds:
        s = S.simulate(cfg, sd).subs
        end = "ready" if cfg.relay_release else "reg"
        out += [(s[f"{end}_f"] - s["arr_f"])[s["ok_f"]], (s[f"{end}_i"] - s["arr_i"])[s["ok_i"]]]
    return np.concatenate(out)


GAP_EDGES = np.array([1.5, 2.5, 4.5, 8.5, 16.5])       # intervals since the identity's previous bundle
SHARE_EDGES = np.linspace(0, 1, 11)[1:-1]              # share of its bundles the identity sent


def bundle_features(run):
    """Per identity and bundle, what an observer of the bundles sees: a class from the time since the previous bundle and
    the share of bundles sent; -1 where none was sent."""
    b = run.bundles
    sent, K = b["sent"], b["sent"].shape[1]
    k = np.arange(K)[None, :]
    kk = np.where(sent, k, -1)
    prev = np.maximum.accumulate(np.concatenate([np.full((sent.shape[0], 1), -1), kk[:, :-1]], 1), axis=1)
    gap = np.digitize(k - prev, GAP_EDGES)
    share = np.digitize(sent.sum(1) / np.maximum((b["T"] < run.cfg.horizon_s).sum(1), 1), SHARE_EDGES)
    return np.where(sent, share[:, None] * (GAP_EDGES.size + 1) + gap, -1)


def bundle_weights(cfg, seeds):
    """Mean captures in a sent bundle, per class of bundle_features."""
    n = (SHARE_EDGES.size + 1) * (GAP_EDGES.size + 1)
    tot, cnt = np.zeros(n), np.zeros(n)
    for sd in seeds:
        run = S.simulate(cfg, sd)
        f, r = bundle_features(run), run.bundles["real"]
        m = f >= 0
        tot += np.bincount(f[m], weights=r[m], minlength=n)
        cnt += np.bincount(f[m], minlength=n)
    base = tot.sum() / max(cnt.sum(), 1)
    return (tot + 20 * base) / (cnt + 20)               # few samples: pulled to the overall mean


# =========================================================================== evidence of one run
class Evidence:
    """The candidate packets of one run, grouped by identity and departure time, and the records to attribute."""

    def __init__(self, run, filler_known=0.0, rng=None, slot_s=0.1):
        self.run, s = run, run.subs
        c = AT.candidates(run)
        keep = np.ones(c["t"].size, bool)
        self.drop_reply = np.zeros(s["t0"].size, bool)
        if filler_known > 0 and "filler" in s:
            is_f = s["filler"][np.maximum(c["sub"], 0)] & (c["sub"] >= 0)
            known = rng.random(c["t"].size) < filler_known
            keep = ~(is_f & known)
            self.drop_reply = s["filler"] & (rng.random(s["t0"].size) < filler_known)
        c = {k: v[keep] for k, v in c.items()}
        self.c = c
        self.ids = (run.bundles["ids"] if run.bundles is not None else
                    np.r_[np.arange(run.cfg.real_devices), 100_000 + np.arange(run.cfg.decoy_sources)]).astype(np.int64)
        self.n_id = self.ids.size
        d = np.searchsorted(self.ids, c["dev"])
        self.pk_dev = d
        key = np.stack([d, np.floor(c["t"] / slot_s).astype(np.int64)], 1)
        key = key[:, 0] * 10 ** 8 + key[:, 1]
        u, first, self.grp, self.n = np.unique(key, return_index=True, return_inverse=True, return_counts=True)
        self.t = c["t"][first]
        self.dev = d[first]
        o = np.argsort(self.t, kind="stable")                      # groups in time order (the mixtures need it)
        inv = np.empty_like(o)
        inv[o] = np.arange(o.size)
        self.t, self.dev, self.n, self.grp = self.t[o], self.dev[o], self.n[o], inv[self.grp]
        rec = np.nonzero(np.isfinite(s["posted"]))[0]
        self.sub = rec[AT.scored_mask(run, rec)]
        self.us, self.batch = np.unique(s["posted"][self.sub], return_inverse=True)
        self.true = np.searchsorted(self.ids, s["src"][self.sub])
        m = np.isin(s["posted"][rec], self.us)                     # every record of the scored batches, decoys' included
        self.pub_batch = np.searchsorted(self.us, s["posted"][rec[m]])
        self.pub_dev = np.searchsorted(self.ids, s["src"][rec[m]])

    def by_dev(self, W, lo=0, hi=None):
        """Sum the columns of W (rows by groups lo to hi) per identity; the log."""
        dev = self.dev[lo:hi]
        o = np.argsort(dev, kind="stable")
        out = np.zeros((W.shape[0], self.n_id))
        if o.size:
            d = dev[o]
            st = np.r_[0, np.nonzero(np.diff(d))[0] + 1]
            out[:, d[st]] = np.add.reduceat(W[:, o], st, axis=1)
        return np.log(np.maximum(out, FLOOR))


def _exp(g, y):
    v = g(y)
    ok = np.isfinite(v)
    return np.where(ok, np.exp(np.where(ok, v, 0.0)), 0.0)


def _group_weight(ev, wt):
    """The informed weight of each group: its bundle's class weight."""
    b = ev.run.bundles
    f = bundle_features(ev.run)
    k = np.round((ev.t - b["T"][ev.dev, 0]) / ev.run.cfg.bundle_s).astype(np.int64)
    ok = k < f.shape[1]
    c = np.where(ok, f[ev.dev, np.minimum(k, f.shape[1] - 1)], -1)
    return np.where(c >= 0, wt[np.maximum(c, 0)], 1.0)


def scores(run, m, vantages=F1_VANTAGES, filler_known=0.0, rng=None, wt=None, lag=None, em=None):
    """{vantage: (L, node)}: L log scores, rows by identities; node the compromised node per row (-1: none). Rows are
    batches for every vantage except content_server, whose rows are its records (see "_cs" for their index). "_ev" holds
    the Evidence."""
    far = run.cfg.delay_long_miss >= 0
    if far and set(vantages) - {"observer", "validator"}:
        raise ValueError("the long marks are built for the observer and the validator only")
    pdf, s = m.pdf, run.subs
    ev = Evidence(run, filler_known, rng)
    us, B = ev.us, ev.us.size
    out = {"_ev": ev}
    y = us[:, None] - ev.t[None, :]
    G = _exp(pdf["g"], y)                                            # batches by groups, per packet
    if far:                                                          # some phones have marks twice as far apart, and it knows which
        is_far, at = run.bundles["long"], _far_batch(run, us)
        G = np.where(is_far[ev.dev][None, :], at[:, None] * _exp(m.far.pdf["g"], y), G)
    none = np.full(B, -1, np.int64)
    if "observer" in vantages:
        out["observer"] = (ev.by_dev(G * ev.n), none)
    if wt is not None:
        out["observer_informed"] = (ev.by_dev(G * ev.n * _group_weight(ev, wt)), none)
    if "every_link" in vantages:
        el = EveryLink(run, ev, lag, **(em or {}))
        el.fit()
        out["every_link"] = (el.score(pdf["g"], us), none)
        out["_el"] = el
    node_v = [v for v in NODE_VANTAGES if v in vantages]
    want_cs = "content_server" in vantages
    cs_rows = {}
    if want_cs or "combined" in vantages:
        fr, ir = s["F"][ev.sub], s["I"][ev.sub]
        r_ = np.r_[np.arange(ev.sub.size), np.arange(ev.sub.size)]
        nd = np.r_[fr, ir]
        a = np.r_[s["arr_f"][ev.sub], s["arr_i"][ev.sub]]
        cs, csq = pdf["cs"], pdf["cs_q"]
        zc = None
        if run.cfg.quorum_tells:                                     # it also uses when it learned of the quorum
            zc = AT.quorum_class(np.r_[s["known_f"][ev.sub], s["known_i"][ev.sub]] - a)
        Ls = np.empty((r_.size, ev.n_id), np.float32)
        ratio = {}
        sup = pdf["g"].support
        qs = csq.support
        for z in range(r_.size):                                     # only the groups that can explain this record
            u = us[ev.batch[r_[z]]]
            if zc is not None:
                cs, csq = pdf["cs_z"][zc[z]]
                qs = csq.support
            lo = np.searchsorted(ev.t, max(u - sup[1], a[z] - qs[1] - 1e-6))
            hi = max(np.searchsorted(ev.t, min(u - sup[0], a[z] - qs[0] + 1e-6), "right"), lo)
            tg = ev.t[lo:hi]
            x = a[z] - tg
            w_ = _exp(lambda v, x=x, cs=cs, csq=csq: cs(x, v) + csq(x), u - tg)
            Ls[z] = np.log(np.maximum(np.bincount(ev.dev[lo:hi], weights=w_ * ev.n[lo:hi], minlength=ev.n_id), FLOOR))
            if "combined" in vantages:
                ratio[z] = (lo, hi, w_.astype(np.float32))
        out["content_server"] = (Ls, nd)
        out["_cs"] = r_
        for X in range(P.N_NODES):
            cs_rows[X] = np.nonzero(nd == X)[0]
    if node_v:
        _nodes(run, ev, pdf, us, G, node_v, out, cs_rows, ratio if "combined" in vantages else None)
    if "validator" in vantages:
        t = run.events["t_send"][s["ev_cv2"]]
        d = np.searchsorted(ev.ids, s["src"])
        keep = ~ev.drop_reply
        w = None
        if wt is not None:
            b, f = run.bundles, bundle_features(run)
            k = np.round((s["dep"] - b["T"][d, 0]) / run.cfg.bundle_s).astype(np.int64)
            c = np.where(k < f.shape[1], f[d, np.minimum(k, f.shape[1] - 1)], -1)
            w = np.where(c >= 0, wt[np.maximum(c, 0)], 1.0)[keep]
        L, Lw = np.zeros((B, ev.n_id)), np.zeros((B, ev.n_id))
        for i in range(B):
            q = _exp(pdf["gV"], us[i] - t[keep])
            if far:
                q = np.where(is_far[d[keep]], at[i] * _exp(m.far.pdf["gV"], us[i] - t[keep]), q)
            L[i] = np.bincount(d[keep], weights=q, minlength=ev.n_id)
            if w is not None:
                Lw[i] = np.bincount(d[keep], weights=q * w, minlength=ev.n_id)
        out["validator"] = (np.log(np.maximum(L, FLOOR)), none)
        if w is not None:
            out["validator_informed"] = (np.log(np.maximum(Lw, FLOOR)), none)
    return out


def _far_batch(run, us):
    """Per batch: 2 where it follows a mark of the phones whose marks are twice as far apart, else 0. Their timing model spreads
    the marks evenly over the day; everybody knows the clock, and with it that they publish at every second mark only."""
    cfg = run.cfg
    e = 2.0 * cfg.delay_every_s
    return 2.0 * (np.mod(us - cfg.release_phase_s, e) < 0.5 * cfg.delay_every_s)


def _nodes(run, ev, pdf, us, G, node_v, out, cs_rows, ratio):
    """Every node compromised in turn: its first-hop evidence, its credential-processor or gatekeeper mixture, and both
    with its content arrivals (combined)."""
    s, c, B = run.subs, ev.c, us.size
    g, fh = pdf["g"], pdf["fh"]
    pi = 1.0 / (P.N_NODES - P.N_GATEKEEPERS)
    m_all = np.sort(s["gk_send"], 1)[:, 1]
    acc = {v: [] for v in node_v}
    nod = {v: [] for v in node_v}
    known_partial = c.get("partial")
    comb_rows = []
    k0 = int(np.searchsorted(ev.t, us.min() - g.support[1])) if B else 0       # the groups that can explain any batch
    k1 = int(np.searchsorted(ev.t, us.max() - g.support[0], "right")) if B else 0
    for X in range(P.N_NODES):
        isgk = bool(np.isin(X, run.gk_set))
        role = "gatekeeper" if isgk else "cred_processor"
        mine = np.nonzero(c["node"][:, 0] == X)[0]
        if known_partial is not None:
            drop = mine[known_partial[mine]]
            mine = mine[~known_partial[mine]]
        # packets it relayed: their own hold replaces the plain density
        gm = ev.grp[mine]
        yo = us[:, None] - ev.t[gm][None, :]
        Fo = np.where(np.isfinite(g(yo)), _exp(lambda v: fh(np.broadcast_to(c["hold"][mine, 0], v.shape), v), yo), 0.0)
        other = ev.n - np.bincount(gm, minlength=ev.t.size)
        if known_partial is not None:
            other = other - np.bincount(ev.grp[drop], minlength=ev.t.size)
        FH = G * other
        for b in range(B):
            FH[b] += np.bincount(gm, weights=Fo[b], minlength=ev.t.size)
        if "first_hop" in node_v:
            acc["first_hop"].append(ev.by_dev(FH))
            nod["first_hop"].append(np.full(B, X))
        if role not in node_v and "combined" not in node_v:
            continue
        if isgk:
            post = s["posts"][:, int(np.nonzero(run.gk_set == X)[0][0])]
            post = np.sort(post[np.isfinite(post)])
            mix = AT._MixtureV(ev.t, post, np.ones(post.size), pdf["gk"], pdf["gk_q"], g)
        else:
            e = np.sort(m_all[(s["C"] == X) & np.isfinite(m_all)])
            mix = AT._MixtureV(ev.t, e, np.ones(e.size), pdf["c"], pdf["c_q"], g, pi=pi)
        M = np.zeros((B, ev.t.size))
        if k1 > k0:
            lm = mix.block(us, k0, k1)
            M[:, k0:k1] = np.where(np.isfinite(lm), np.exp(np.where(np.isfinite(lm), lm, 0.0)), 0.0)
        if role in node_v:
            acc[role].append(ev.by_dev(M * ev.n))
            nod[role].append(np.full(B, X))
        if "combined" in node_v:
            with np.errstate(divide="ignore", invalid="ignore"):
                R = np.where(G > 0, FH * M / G, 0.0)
            acc["combined"].append(ev.by_dev(R))
            nod["combined"].append(np.full(B, X))
            rows = cs_rows.get(X, np.zeros(0, np.int64))
            if rows.size:                                # the records that name it: its content arrival counts too
                Lc = np.empty((rows.size, ev.n_id), np.float32)
                for y, z in enumerate(rows):
                    b = ev.batch[out["_cs"][z]]
                    lo, hi, w_ = ratio[int(z)]
                    g_ = G[b, lo:hi]
                    with np.errstate(divide="ignore", invalid="ignore"):
                        w_ = w_ * np.where(g_ > 0, R[b, lo:hi] / g_, 0.0)
                    Lc[y] = np.log(np.maximum(np.bincount(ev.dev[lo:hi], weights=w_, minlength=ev.n_id), FLOOR))
                comb_rows.append((rows, Lc))
    for v in node_v:
        if acc[v]:
            out[v] = (np.concatenate(acc[v]), np.concatenate(nod[v]))
    if comb_rows:
        r = np.concatenate([x[0] for x in comb_rows])
        out["_combined_cs"] = (np.concatenate([x[1] for x in comb_rows]), r)


# =========================================================================== decisions
def _pick(L, tie):
    """The best identity per row, ties in a random order of the identities, and the share of the posterior it holds."""
    if L.shape[0] == 0:
        return np.zeros(0, np.int32), np.zeros(0, np.float32)
    o = np.argmax(L[:, tie], 1)
    top = L[:, tie][np.arange(L.shape[0]), o]
    none = top <= np.log(FLOOR) + 1e-9
    with np.errstate(over="ignore"):
        conf = 1.0 / np.exp(L - top[:, None]).sum(1)
    return np.where(none, -1, tie[o]).astype(np.int32), np.where(none, 0.0, conf).astype(np.float32)


def decide(run, sc, rng):
    """The decisions of every vantage, compact and complete: the scored records (true identity, publication time, capture
    time), every published record of the scored batches, and per vantage the identity named per compromised node and batch
    (content_server: per record it holds)."""
    ev, s = sc["_ev"], run.subs
    tie = rng.permutation(ev.n_id)
    out = dict(ids=ev.ids, us=ev.us, dev=ev.true.astype(np.int32), batch=ev.batch.astype(np.int16), t0=s["t0"][ev.sub],
               pub_dev=ev.pub_dev.astype(np.int32), pub_batch=ev.pub_batch.astype(np.int16), v={})
    if "dep" in s:
        out["dep"] = s["dep"][ev.sub]
    B = ev.us.size
    for v, x in sc.items():
        if v.startswith("_"):
            continue
        pick, conf = _pick(x[0], tie)
        if v == "content_server":
            out["v"][v] = dict(pick=pick, conf=conf, row=sc["_cs"].astype(np.int32), node=x[1].astype(np.int8))
        else:
            out["v"][v] = dict(pick=pick.reshape(-1, B), conf=conf.reshape(-1, B), node=x[1].reshape(-1, B)[:, 0].astype(np.int8))
    if "_combined_cs" in sc:
        L, r = sc["_combined_cs"]
        pick, conf = _pick(L, tie)
        out["v"]["combined"]["cs"] = dict(pick=pick, conf=conf, row=sc["_cs"][r].astype(np.int32),
                                          node=sc["content_server"][1][r].astype(np.int8))
    return out


def tally(d, v):
    """Per identity, for one vantage: records (each counted once per compromised node), records caught, records
    attributed to it, and how many of those are its own. A content server is scored on the real devices' records it holds,
    so its last two counts leave out system decoys' records."""
    n = d["ids"].size
    x = d["v"][v]
    dev, batch = d["dev"], d["batch"].astype(np.int64)
    recs, caught, named, hit = (np.zeros(n) for _ in range(4))
    if v == "content_server":
        t, p = dev[x["row"]], x["pick"]
        recs += np.bincount(t, minlength=n)
        caught += np.bincount(t[p == t], minlength=n)
        q = p >= 0
        named += np.bincount(p[q], minlength=n)
        hit += np.bincount(p[q & (p == t)], minlength=n)
        return recs, caught, named, hit
    B = d["us"].size
    size = np.bincount(d["pub_batch"], minlength=B).astype(float)
    own = np.zeros((B, n))
    np.add.at(own, (d["pub_batch"].astype(np.int64), d["pub_dev"]), 1)
    cs = x.get("cs")
    for z in range(x["pick"].shape[0]):
        p = x["pick"][z]
        pr = p[batch].copy()                                # the pick on each scored record
        if cs is not None:                                  # a node's combined view of the records it holds
            m = cs["node"] == x["node"][z]
            pr[cs["row"][m]] = cs["pick"][m]
        recs += np.bincount(dev, minlength=n)
        caught += np.bincount(dev[pr == dev], minlength=n)
        q = np.nonzero(p >= 0)[0]
        named += np.bincount(p[q], weights=size[q], minlength=n)
        hit += np.bincount(p[q], weights=own[q, p[q]], minlength=n)
    return recs, caught, named, hit


def stated(t, tie):
    """The identity with the highest summed score t, and the attacker's confidence in it: the softmax of t over all identities, at
    that identity. The identities of one highest score share it equally, and tie decides which of them is named."""
    x = int(tie[np.argmax(t[tie])])
    return x, float(1.0 / np.exp(np.asarray(t, np.float64) - float(t[x])).sum())


def named_conf(more):
    """The pairs of stated, one per decision, as two arrays."""
    return np.array([x for x, _ in more], np.int32), np.array([c for _, c in more], np.float64)


def linked(run, sc, vantages, Ks, rng, per_dev=1, norm=True, detail=False):
    """The attacker that knows K records share a device: names the identity that best explains all of them. One decision
    per real device with at least K scored records, and per_dev draws. content_server: one compromised content server a
    draw, with its own evidence on the records it holds and the observer's on the rest.
    norm: each identity's score is taken against its mean over the batches, weighted by their records, so an identity that
    is likely to publish at any time gains nothing from it. Returns {vantage: {K: (decisions, hits, true devices, hit per decision)}}.
    detail: two more arrays at the end of each, for each decision the identity named and the confidence in it (stated). No random
    draw depends on it."""
    ev = sc["_ev"]
    w = np.bincount(ev.pub_batch, minlength=ev.us.size).astype(float)
    w /= w.sum()
    out = {}
    tie = rng.permutation(ev.n_id)

    def ready(L):
        L = np.maximum(L, L.max(1, keepdims=True) - 30.0)
        return L
    base = {v: ready(sc[v][0]) for v in vantages if v != "content_server" and v in sc}
    nm = {v: (np.log(np.maximum((w[:, None] * np.exp(L)).sum(0), FLOOR)) if norm else 0.0) for v, L in base.items()}
    rows_cs = {}
    if "content_server" in vantages:
        Ls, nd = sc["content_server"]
        for z, (r, x) in enumerate(zip(sc["_cs"], nd)):
            rows_cs[(int(r), int(x))] = z
        # its own evidence as a likelihood ratio to the observer's on the same record, on top of the observer's
        cs_ready = np.maximum(Ls, Ls.max(1, keepdims=True) - 30.0)
    order = np.argsort(ev.true, kind="stable")
    st = np.searchsorted(ev.true[order], np.arange(ev.n_id + 1))
    for v in vantages:
        if v != "content_server" and v not in base:
            continue
        out[v] = {}
        for K in Ks:
            hits, devs, more = [], [], []
            for d in np.nonzero(np.diff(st) >= K)[0]:
                for _ in range(per_dev):
                    q = rng.choice(order[st[d]:st[d + 1]], K, replace=False)
                    if v == "content_server":
                        X = int(rng.integers(0, P.N_NODES))
                        t = np.zeros(ev.n_id)
                        for r in q:
                            z = rows_cs.get((int(r), X))
                            t += (cs_ready[z] if z is not None else base["observer"][ev.batch[r]]) - nm["observer"]
                    else:
                        t = base[v][ev.batch[q]].sum(0) - K * nm[v]
                    hits.append(int(tie[np.argmax(t[tie])] == d))
                    devs.append(int(d))
                    if detail:
                        more.append(stated(t, tie))
            out[v][K] = (len(hits), int(np.sum(hits)), np.array(devs, np.int32), np.array(hits, np.int8), *(named_conf(more) if detail else ()))
    return out


# =========================================================================== the observer that sees every link
def _pmf(mean):
    """The release lag of a hold in ticks: pmf[j] for j = 0, 1, ..., with pmf[0] = 0; None where the hold is off."""
    if mean <= 0:
        return None
    p, K = LT.stage_lottery(mean)
    j = np.arange(1, K + 1)
    f = p * (1 - p) ** (j - 1)
    f[-1] = (1 - p) ** (K - 1)
    return np.r_[0.0, f]


class EveryLink:
    """An observer of every packet on every link. It reads no packet and knows no filler from a real packet.

    What it sees and uses: the times and both ends of every packet, which hop each packet is on (told to it; on the wire
    the first and second relays' packets look alike), C's exchange with the validator, C's sends to the gatekeepers, and
    the registry frames that each content server sends first. Only real submissions reach the last two. With unlinked filler
    (Config.filler_linked False) every submission reaches the gatekeepers, and only the registry frames count.

    What it does: for every bundle j it computes where a real submission in it would show up, node by node: at each relay a
    packet leaves with the hold lottery's chances over the packets that were in fact sent there. That gives the expected
    gatekeeper packets of each C at each tick and the expected registry frames of each content server at each registry
    slot, per real submission in j. The observed counts are then a sum over all bundles, and the number of real submissions
    in each bundle, lam[j], is fitted by maximum likelihood (Poisson counts, the EM iteration, stopped after iters steps),
    between 0 and the bundle's size. The score of an identity for a batch is its expected records in it: the sum over its
    bundles of lam[j] times the density of the publication delay.

    Without the bundle, an identity's first-hop packets are pooled in slots of 120 s and lam starts from their number."""

    def __init__(self, run, ev, lag, iters=30, shape=3.0, temper=0.4, slot_s=None):
        cfg = run.cfg
        if cfg.delay_share > 0:
            raise ValueError("every_link is not built for the delay setting")
        if cfg.relay_release and cfg.filler_linked:
            raise ValueError("every_link under relay_release is built for unlinked filler only")
        self.run, self.ev, self.iters, self.shape, self.temper = run, ev, iters, shape, temper
        c = ev.c
        slot = slot_s or (1.0 if cfg.bundle_slots > 0 else 120.0)
        key = ev.pk_dev * 10 ** 8 + np.floor(c["t"] / slot).astype(np.int64)
        _, first, row, n = np.unique(key, return_index=True, return_inverse=True, return_counts=True)
        self.dev, self.n = ev.pk_dev[first], n.astype(float)
        self.t = np.full(n.size, np.inf)
        np.minimum.at(self.t, row, c["t"])
        self.row = row
        self._build(lag)

    # ---------------------------------------------------------------- response of each bundle
    def _build(self, lag):
        from scipy import sparse
        run, cfg, ev = self.run, self.run.cfg, self.run.events
        N, J, T = P.N_NODES, self.t.size, P.TICK_S
        ph = run.phase
        end = max(float(ev["t_send"].max()), float(self.t.max()) if J else 0.0)
        A = int(end / T) + 3                                                     # absolute ticks
        tick = lambda t, x: np.floor((t - ph[x]) / T + 1e-9).astype(np.int64)    # noqa: E731  a release's own tick
        leg = ev["leg"]
        bm = ev["rtype"] == P.RT_APPDATA

        def count(legs):
            m = np.nonzero(bm & np.isin(leg, legs))[0]
            n = np.zeros((N, A, N), np.float32)
            np.add.at(n, (ev["src"][m], np.clip(tick(ev["t_send"][m], ev["src"][m]), 0, A - 1), ev["dst"][m]), 1)
            return n
        n2, n3 = count((S.CRED2, S.CA2, S.CB2)), count((S.CRED3, S.CA3, S.CB3))
        f1, f2, fc, fv, ff = (_pmf(x) for x in (cfg.relay1_mean, cfg.relay2_mean, cfg.c_hold_mean, cfg.v_hold_mean, cfg.fanout_mean))
        L = lambda f: 1 if f is None else f.size                                 # noqa: E731
        w1 = 15 + L(f1)                                                          # ticks after the bundle: at the second relay
        rel = cfg.release_every_s > 0
        w2 = w1 + L(f2) + 2
        wc = w2 + L(fc) + L(fv) + 4
        self.W = wg = wc + 3 * L(ff) + 3
        rr = cfg.relay_release
        if rr:
            # no mark: a second relay releases at the first time on its clock at or after a packet's arrival. All packets of a
            # bundle reach their second relays within one period, so they leave at its first release time or at the next one
            every = int(round(cfg.release_every_s / T))
            if abs(every * T - cfg.release_every_s) > 1e-6 or w1 >= every:
                raise ValueError("every_link: the release period must be whole ticks, and longer than the first relay's hold")
            hold2 = np.array([1.0]) if f2 is None else f2                        # no hold: it leaves in the tick of the release
            wr = every + hold2.size + 1
            self.W = wg = wr + 3
        c = self.ev.c
        X = c["node"][:, 0]
        ta = tick(run.events["t_arr"][c["ev"]], X)                               # where and when each packet arrives
        by_row = np.argsort(self.row, kind="stable")
        row_at = np.searchsorted(self.row[by_row], np.arange(J + 1))

        def leave(m, f, n, W, k0):
            """Mass waiting at a node from tick l on -> mass leaving at each tick, over the packets that left (n: per node
            and absolute tick). m is indexed by the tick interval of the arrival; a release comes at a later tick."""
            f = np.array([0.0, 1.0]) if f is None else f
            out = np.zeros((m.shape[0], m.shape[1], W), np.float32)
            for x in range(m.shape[1]):
                nx = n[x]
                z = np.convolve(nx[::-1], f)[:nx.size][::-1]                     # sum_j f(j) n(a + j)
                ab = k0[:, x][:, None] + np.arange(m.shape[2])[None, :]
                zi = z[np.clip(ab, 0, A - 1)]
                q = np.where(zi > 0, m[:, x] / np.where(zi > 0, zi, 1), 0.0)
                y = _conv(q, f, W)
                ab = k0[:, x][:, None] + np.arange(W)[None, :]
                out[:, x] = y * nx[np.clip(ab, 0, A - 1)] * (ab < A)
            return out

        def spread(m, n, W, k0):
            """Mass leaving node x at tick l -> mass arriving at node y, by the share of that tick's packets sent to y."""
            tot = n.sum(2)
            out = np.zeros((m.shape[0], N, W), np.float32)
            lat = run_lat(run)
            for x in range(N):
                part = (n[x] / np.maximum(tot[x], 1)[:, None]).T                  # y, absolute tick
                # the tick interval of y in which a packet that left x at tick l arrives, for every y at once
                shs = np.floor((ph[x] + T * k0[:, x][:, None] + lat[x][None, :] - ph[None, :]) / T).astype(np.int64) - k0
                live = np.nonzero(m[:, x].any(0))[0]
                if not live.size:
                    continue
                a, b = int(live[0]), int(live[-1]) + 1                            # the ticks that hold any mass
                for j0 in range(0, m.shape[0], 128):                             # small blocks: they fit in the cache
                    q = slice(j0, j0 + 128)
                    ab = np.clip(k0[q, x][:, None] + np.arange(a, b)[None, :], 0, A - 1)
                    mx = m[q, x, a:b]
                    for y in range(N):
                        if y == x:
                            continue
                        sh = shs[q, y]
                        v = mx * part[y][ab]
                        first = int(sh[0])
                        same = (sh == first).all()
                        for s_ in ((first,) if same else np.unique(sh)):
                            lo, hi = max(0, a + s_), min(W, b + s_)
                            if same:
                                out[q, y, lo:hi] += v[:, lo - s_ - a:hi - s_ - a]
                            else:
                                r = np.nonzero(sh == s_)[0]
                                out[j0 + r, y, lo:hi] += v[r, lo - s_ - a:hi - s_ - a]
            return out

        def to_release(m, n, k0, r0):
            """Mass leaving a first relay x at tick l -> mass at the second relays y, by release time: the first at or after the
            bundle's departure (r0, counted on the release clock), or the one after it. The times are exact, not whole ticks:
            a packet that arrives just after a release waits for the next."""
            tot = n.sum(2)
            out = np.zeros((m.shape[0], N, 2), np.float32)
            lat = run_lat(run) + 0.002                                           # and the relay's processing, about 2 ms
            for x in range(N):
                ab = k0[:, x][:, None] + np.arange(m.shape[2])[None, :]
                at = np.clip(ab, 0, A - 1)
                left = ph[x] + T * ab                                            # when the packets of this tick left x
                for y in range(N):
                    if y == x:
                        continue
                    v = m[:, x] * (n[x, :, y] / np.maximum(tot[x], 1))[at]
                    late = np.ceil((left + lat[x, y] - cfg.release_phase_s) / cfg.release_every_s) > r0[:, None]
                    out[:, y, 1] += (v * late).sum(1)
                    out[:, y, 0] += (v * ~late).sum(1)
            return out

        def from_release(m, n, W, km, mk):
            """spread for a second relay without a hold: its packets left at the release times themselves (mk and one period
            later), and not on its tick."""
            tot = n.sum(2)
            out = np.zeros((m.shape[0], N, W), np.float32)
            lat = run_lat(run) + 0.002
            for x in range(N):
                for k in range(2):
                    at = np.clip(km[:, x] + k * every, 0, A - 1)
                    for y in range(N):
                        if y == x:
                            continue
                        l = np.floor((mk + k * cfg.release_every_s + lat[x, y] - ph[y]) / T).astype(np.int64) - km[:, y]
                        ok = (l >= 0) & (l < W)
                        np.add.at(out, (np.nonzero(ok)[0], y, l[ok]), (m[:, x, k * every] * n[x, at, y] / np.maximum(tot[x, at], 1))[ok])
            return out

        def wait(m, k0, km):
            """A hold to the bundle's release mark: arrivals before it start their lottery at the mark. From here on, ticks are
            counted from the mark (km), so the windows stay short."""
            out = np.zeros_like(m)
            for x in range(N):
                l = km[:, x] - k0[:, x]                                          # the mark, in ticks after the bundle
                for v in np.unique(l):
                    r = np.nonzero(l == v)[0]
                    v = int(v)
                    if v <= 0:
                        out[r, x, -v:] = m[r, x, :m.shape[2] + v]
                    else:
                        out[r, x, 0] = m[r, x, :min(v + 1, m.shape[2])].sum(1)
                        if v + 1 < m.shape[2]:
                            out[r, x, 1:m.shape[2] - v] = m[r, x, v + 1:]
            return out
        # credentials: C -> validator -> C
        cv1 = np.nonzero(leg == S.CV1)[0]
        cv2 = np.nonzero(leg == S.CV2)[0]
        nc = np.zeros((N, A), np.float32)
        np.add.at(nc, (ev["src"][cv1], np.clip(tick(ev["t_send"][cv1], ev["src"][cv1]), 0, A - 1)), 1)
        # the validator's clock runs at a fixed offset from C's: a release at its j-th tick after CV-1 falls in C's tick
        # interval j - 1 after the one CV-1 left in (but for the latency, well under a tick)
        nv = np.zeros((N, A), np.float32)
        np.add.at(nv, (ev["dst"][cv2], np.clip(tick(ev["t_arr"][cv2], ev["dst"][cv2]), 0, A - 1)), 1)
        fv_ = np.array([1.0]) if fv is None else fv[1:]
        h = ff if ff is not None else np.array([0.0, 1.0])
        three = np.zeros(3 * h.size)
        acc = np.array([1.0])
        for _ in range(3):                                                       # C's three sends, one after the other
            acc = np.convolve(acc, h)
            three[:acc.size] += acc
        gk = np.nonzero(np.isin(leg, (S.GK1, S.GK2, S.GK3)))[0]
        Ng = np.bincount(ev["src"][gk].astype(np.int64) * A + np.clip(tick(ev["t_send"][gk], ev["src"][gk]), 0, A - 1), minlength=N * A).astype(float)
        # content: arrival at a content server -> its registry frame, on the shared registry schedule
        fr = np.nonzero(np.isin(leg, (S.REG_F, S.REG_I)))[0]
        _, one = np.unique(ev["sub"][fr].astype(np.int64) * 2 + (leg[fr] == S.REG_I), return_index=True)
        fr = fr[one]                                                             # one frame per submission: the flood starts there
        if cfg.reg_bundle_s > 0:
            slot, sp = cfg.reg_bundle_s, run.reg_phase
        else:
            slot, sp = 60.0, 0.0
        Bn = int(end / slot) + 3
        bidx = lambda t: np.clip(np.round((t - sp) / slot) if cfg.reg_bundle_s > 0 else np.floor(t / slot), 0, Bn - 1).astype(np.int64)  # noqa: E731
        Nr = np.bincount(ev["src"][fr].astype(np.int64) * Bn + bidx(ev["t_send"][fr]), minlength=N * Bn).astype(float)
        hd, ed = np.histogram(lag, bins=np.arange(0, lag.max() + T, T))
        hd = hd / hd.sum()
        Qs = []
        for x in range(N if rr else 0):
            # the chance of each slot: that the submission is ready after the slot before it and by this one. A second relay
            # without a hold sends at the release time itself, so an arrival in the tick of a release came then
            at = ph[x] + T * (np.arange(A) + 0.5)
            if f2 is None:
                r_ = S.release_time(cfg, ph[x] + T * np.arange(A))
                at = np.where(r_ < ph[x] + T * (np.arange(A) + 1), r_, at)
            ls = np.sort(lag)
            ed_ = np.searchsorted(ls, (sp + slot * np.arange(-1, Bn))[None, :] - at[:, None], "right") / ls.size
            Q = np.diff(ed_, axis=1)
            Qs.append((Q / np.maximum(Q.sum(1, keepdims=True), 1e-12)).astype(np.float32))
        for x in range(0 if rr else N):
            yb = sp + slot * np.arange(Bn)[None, :] - (ph[x] + T * (np.arange(A) + 0.5))[:, None]     # lag from the arrival to each slot
            Q = hd[np.clip(np.floor(yb / T), 0, hd.size - 1).astype(np.int64)] * ((yb >= 0) & (yb < hd.size * T))
            Q = Q / np.maximum(Q.sum(1, keepdims=True), 1e-12)
            Qs.append(Q.astype(np.float32))
        n2t, n3t = n2.sum(2), n3.sum(2)

        def rows(j0, j1):
            """The response of bundles j0 to j1."""
            t, J = self.t[j0:j1], j1 - j0
            k0 = np.stack([tick(t, np.full(J, x)) for x in range(N)], 1)
            pk = by_row[row_at[j0]:row_at[j1]]
            r = self.row[pk] - j0
            m0 = np.zeros((J, N, w1), np.float32)
            np.add.at(m0, (r, X[pk], np.clip(ta[pk] - k0[r, X[pk]], 0, w1 - 1)), 1.0 / self.n[self.row[pk]])
            km = k0
            if rr:
                r0 = np.ceil((t - cfg.release_phase_s) / cfg.release_every_s)
                mk = cfg.release_phase_s + cfg.release_every_s * r0
                km = np.stack([np.floor((mk - ph[x]) / T + 1e-9).astype(np.int64) for x in range(N)], 1).reshape(J, N)
                two = to_release(leave(m0, f1, n2t, w1, k0), n2, k0, r0)
                m1 = np.zeros((J, N, every + 1), np.float32)
                m1[:, :, 0], m1[:, :, every] = two[:, :, 0], two[:, :, 1]
                out2 = leave(m1, hold2, n3t, wr, km)
                cont = from_release(out2, n3, wg, km, mk) if f2 is None else spread(out2, n3, wg, km)
                return registry(cont, km, sparse.csr_matrix((J, N * A), dtype=np.float32))
            if rel:
                mk = cfg.release_phase_s + cfg.release_every_s * np.ceil((t - 0.01 + cfg.release_lead_s - cfg.release_phase_s) / cfg.release_every_s)
                km = np.stack([np.floor((mk - ph[x]) / T).astype(np.int64) for x in range(N)], 1).reshape(J, N)
            m1 = spread(leave(m0, f1, n2t, w1, k0), n2, w2, k0)                  # at the second relay
            cred = spread(leave(m1, f2, n3t, w2, k0), n3, wg, k0)                # at the destination
            cont = cred if not rel else spread(leave(wait(m1, k0, km), f2, n3t, w2, km), n3, wg, km)
            x2 = leave(leave(cred, fc, nc, wg, k0), fv_, nv, wg, k0)
            if rel:
                x2 = wait(x2, k0, km)
            rg = np.stack([_conv(x2[:, x], three, wg) for x in range(N)], 1)
            if blind:
                rg[:] = 0.0
            ab = km[:, :, None] + np.arange(wg)[None, None, :]
            jj, xx, ll = np.nonzero((rg > 1e-6) & (ab >= 0) & (ab < A))
            Rg = sparse.csr_matrix((rg[jj, xx, ll], (jj, xx * A + ab[jj, xx, ll])), shape=(J, N * A))
            return registry(cont, km, Rg)

        def registry(cont, km, Rg):
            """The content that reached each content server -> its registry frames, beside the gatekeeper packets Rg."""
            J = cont.shape[0]
            parts = []
            for x in range(N):
                Q = Qs[x]
                Rx = np.zeros((J, Bn), np.float32)
                order = np.argsort(km[:, x], kind="stable")                      # rows close in time: only their ticks count
                for i0 in range(0, J, 128):
                    r_ = order[i0:i0 + 128]
                    k_ = km[r_, x]
                    lo, hi = int(k_[0]), min(int(k_[-1]) + wg, A)
                    at = max(lo, 0)                                              # a bundle can leave before the first full tick
                    if hi <= at:
                        continue
                    M = np.zeros((r_.size, int(k_[-1]) + wg - lo), np.float32)
                    M[np.arange(r_.size)[:, None], (k_ - lo)[:, None] + np.arange(wg)[None, :]] = cont[r_, x]
                    c0, c1 = np.nonzero(Q[at:hi].any(0))[0][[0, -1]] if Q[at:hi].any() else (0, 0)
                    Rx[r_, c0:c1 + 1] = M[:, at - lo:hi - lo] @ Q[at:hi, c0:c1 + 1]
                parts.append(2.0 * Rx)
            Rr = np.concatenate(parts, 1)
            Rr[Rr < 1e-6] = 0
            return sparse.hstack([Rg, sparse.csr_matrix(Rr)]).tocsr()
        # unlinked filler: C sends every submission on, real or filler, so its sends carry no news. The registry frames do
        blind = not cfg.filler_linked
        if blind:
            Ng = np.zeros_like(Ng)
        # a slice of the bundles at a time, so that memory does not grow with the run
        out = [rows(j0, min(j0 + 1024, J)) for j0 in range(0, J, 1024)]
        self.R = sparse.vstack(out).tocsr() if out else sparse.csr_matrix((0, N * A + N * Bn))
        self.Nobs = np.r_[Ng, Nr]

    # ---------------------------------------------------------------- the fit
    def fit(self, iters=None, shape=None, temper=None):
        """Fit lam. shape > 0 adds what an attacker expects before looking: a bundle holds about as many captures as the
        same identity's other bundles (a Gamma prior of this shape around the identity's own mean, itself pulled to the
        mean of all). temper: the five signs of one submission are not independent, so each counts this much."""
        iters = self.iters if iters is None else iters
        a = self.shape if shape is None else shape
        w = self.temper if temper is None else temper
        R, y = self.R, self.Nobs
        size = np.asarray(R.sum(1)).ravel()
        cap = self.n / 3.0
        tot = y.sum() / max((size * self.n).sum(), 1e-9)
        lam = np.minimum(self.n * tot, cap)                                      # start: the same share of every packet
        Rt = R.T.tocsr()
        nd = np.bincount(self.dev, weights=self.n, minlength=self.ev.n_id)
        for _ in range(iters):
            mu = Rt @ lam
            q = np.where(mu > 1e-12, y / np.maximum(mu, 1e-12), 0.0)
            up = w * lam * (R @ q)
            if a > 0:
                own = np.bincount(self.dev, weights=lam, minlength=self.ev.n_id)
                mean = own.sum() / max(nd.sum(), 1e-9)                           # per packet
                k0 = 60.0 * 2                                                    # two bundles' worth of the overall mean
                m = np.maximum((own + k0 * mean) / (nd + k0), 1e-9)[self.dev] * self.n
                lam = (a + up) / (a / m + w * size)
            else:
                lam = np.where(size > 1e-6, up / np.maximum(w * size, 1e-6), lam)
            lam = np.minimum(lam, cap)
        self.lam = lam
        return lam

    def score(self, g, us):
        W = _exp(g, us[:, None] - self.t[None, :]) * self.lam
        out = np.zeros((us.size, self.ev.n_id))
        for b in range(us.size):
            out[b] = np.bincount(self.dev, weights=W[b], minlength=self.ev.n_id)
        return np.log(np.maximum(out, FLOOR))


def run_lat(run):
    """The node to node latencies, read from the wire: the smallest delay seen on each link."""
    ev = run.events
    m = (ev["src"] < P.N_NODES) & (ev["dst"] < P.N_NODES)
    lat = np.full((P.N_NODES, P.N_NODES), np.inf)
    np.minimum.at(lat, (ev["src"][m], ev["dst"][m]), ev["t_arr"][m] - ev["t_send"][m])
    return np.where(np.isfinite(lat), lat, np.mean(P.LAT_INT_MS) / 1000)


def _conv(m, f, W):
    """Row-wise convolution of m (rows by ticks) with f, cut or padded to W ticks. A hold's lags fall by a constant factor
    from one tick to the next, so the sum is done by recursion where that saves work."""
    from scipy.signal import lfilter
    n = m.shape[1]
    r = 0.0
    if f.size > 12:
        i = np.argmax(f > 0)
        r = f[i + 1] / f[i]
        f = np.convolve(f, [1.0, -r])
        f[np.abs(f) < 1e-12] = 0.0
    out = np.zeros((m.shape[0], max(W, n + f.size)), np.float32 if r == 0 else np.float64)
    for j, v in enumerate(f):
        if v:
            out[:, j:j + n] += out.dtype.type(v) * m
    if r > 0:
        out = np.maximum(lfilter([1.0], [1.0, -r], out[:, :W], axis=1), 0.0)
        out[out < 1e-12] = 0.0
    return out[:, :W].astype(np.float32)
