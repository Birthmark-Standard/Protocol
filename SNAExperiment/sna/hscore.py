"""The attackers of the H series (PREDICTIONS_H.md): who does each vantage name for each batch of records?

The decisions, the ties and the tally are those of gscore.py. The evidence is written anew, because the design changed: all
three second relays hold to the mark, so what an attacker learns about a record is which mark it followed.

Marks as the unit. A record's delay is measured from its mark, not from the bundle that carried it. Everybody knows the clock and
the rule by which a device chooses its marks, so everybody can work out the marks of every bundle seen. For the ordinary marks
this says the same as the time of the bundle, because marks and registry batches share one clock. For the marks of the delay
setting it says more. The bundles of all devices are then a small table, marks by identities, and a vantage's evidence is a
density over the marks times that table.

Kinds. Each bundle has a fixed number of places with an ordinary mark and of places with a mark of the delay setting. All
devices of a cell have the same setting, and the attackers know it, so only the places of one kind (ours) can hold a capture.

Vantages. The eight of the G series, and:
  second_relay     one compromised second relay, with the passive observer's view. For each packet it held it knows the first
                   relay it came from and when, its mark, and when it sent the packet on. The mark tells it the packet's kind. From
                   the release it knows better which batch the packet can end in, and from the first relay's hold and the bundles
                   seen before it, which devices can have sent it.
  first_hop, combined   read the marks of the packets they relayed, and with them the kind. combined is also a second relay.
  every_link       traces every bundle through both relays to the registry frames (Trace). It knows the gaps where devices miss
                   bundles. gscore.EveryLink, for this design and with the delay setting.
  *_informed       know which bundles each device missed. The weight of a bundle follows from the captures that must be waiting."""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy import sparse

from . import attacks as AT
from . import gscore as GS
from . import lottery as LT
from . import params as P
from . import sim as S

ALL_V = GS.F1_VANTAGES + ("every_link", "second_relay")
FLOOR = GS.FLOOR
SECOND = (("ev_cred", "B"), ("ev_ca", "E"), ("ev_cb", "H"))
BW_Y = 60.0                                      # record times lie on a grid of 900 s
SHARE_BINS = 30                                  # arrival classes after the mark, for the trace


def marked(cfg):
    """The cell has marks for the captures' own kind."""
    return cfg.mark_all and (cfg.delay_every_s if ours(cfg) else cfg.release_every_s) > 0


def ours(cfg):
    """The kind of the captures: True under the delay setting."""
    if 0.0 < cfg.delay_share < 1.0:
        raise ValueError("the H attackers are built for cells in which all devices have the same setting")
    return cfg.delay_share >= 1.0


def places(cfg):
    return cfg.delay_slots if ours(cfg) else cfg.bundle_slots - cfg.delay_slots


def drained(cfg):
    """A second relay releases the captures' own kind in batches over delay_drain_s."""
    return cfg.delay_drain_s > 0 and (ours(cfg) or cfg.release_drain_s > 0)


def marks_of(run, t):
    """The mark that a capture leaving in a bundle at t follows. t is read on the wire, a few milliseconds after the bundle."""
    return S.mark_time(run.cfg, run.clock0, np.asarray(t, float) - 0.01, np.full(np.shape(t), ours(run.cfg)))


# =========================================================================== the model side
@dataclass
class Models:
    pdf: dict = field(default_factory=dict)
    lag: tuple = None                            # Trace: per arrival class after the mark, the sorted waits until ready
    reply: float = 0.0                           # the longest time from the mark to the validator's reply
    runs: int = 0


def _samples(run, acc):
    """Every true record of a model run, its times counted from its mark (relay_e: from the second relay's own release)."""
    s, ev = run.subs, run.events
    k = np.nonzero(np.isfinite(s["posted"]))[0]
    m, u = s["release"][k], s["posted"][k]
    add = lambda name, x: acc.setdefault(name, []).append(np.asarray(x, np.float64).ravel())      # noqa: E731
    y = u - m
    add("y", y)
    add("cs_x", np.r_[s["arr_f"][k] - m, s["arr_i"][k] - m])
    add("cs_y", np.r_[y, y])
    add("gk_x", (s["posts"][k] - m[:, None]).ravel())
    add("gk_y", np.repeat(y, 3))
    add("c_x", np.sort(s["gk_send"][k], 1)[:, 1] - m)
    add("c_y", y)
    r = ev["t_send"][s["ev_cv2"][k]]
    add("gV", u - r)
    add("reply", r - m)
    for name, _ in SECOND:
        add("sr_x", ev["t_send"][s[name][k, 2]] - m)
        add("sr_y", y)
    for a, b in (("arr_f", "ready_f"), ("arr_i", "ready_i")):
        add("lag_x", s[a][k] - m)
        add("lag_y", s[b][k] - s[a][k])


def build_models(cfg, seed0, runs):
    """The densities of every vantage from this many model runs of the cell's design (h.model_config)."""
    acc = {}
    for i in range(runs):
        _samples(S.simulate(cfg, seed0 + i), acc)
    cat = {n: np.concatenate(v) for n, v in acc.items()}
    bw = 60.0 if ours(cfg) or drained(cfg) else 15.0
    g = LT.EmpiricalLogPDF(cat["y"], BW_Y)
    m = Models(runs=runs, reply=float(cat["reply"].max()) + 30.0)
    m.pdf["g"], m.pdf["gV"] = g, LT.EmpiricalLogPDF(cat["gV"], 5.0)
    for n in ("cs", "gk", "c", "sr"):
        m.pdf[n] = AT.CondPDF(cat[f"{n}_x"], cat[f"{n}_y"], g, bw)
        m.pdf[n + "_q"] = LT.EmpiricalLogPDF(cat[f"{n}_x"], bw)
    x, w = cat["lag_x"], cat["lag_y"]
    edges = np.linspace(0.0, float(x.max()) + 1.0, SHARE_BINS + 1)
    c = np.clip(np.digitize(x, edges) - 1, 0, SHARE_BINS - 1)
    rows = []
    for i in range(SHARE_BINS):
        z = np.sort(w[c == i])
        rows.append(np.quantile(z if z.size >= 50 else w, np.linspace(0, 1, 401)))
    m.lag = (edges, np.stack(rows))
    return m


# ---------------------------------------------------------------- captures expected in a bundle, from the gaps
def gap_edges(cfg):
    """The classes of waiting captures, in intervals between bundles. Outages longer than 2 hours on average get finer ones at the
    top, so that the attacker can tell a gap of 5 hours from one of 20."""
    return np.r_[GS.GAP_EDGES, 32.5, 64.5, 128.5] if cfg.offline_mean_s > 7200.0 else GS.GAP_EDGES


def bundle_features(run):
    """Per identity and bundle a class, from the captures that must be waiting if the device takes them at the mean rate (in
    intervals between bundles) and the share of its bundles sent; -1 where none was sent. With fewer places in a bundle than
    captures waiting, an outage shows in several bundles after it, which the time since the last bundle alone does not say."""
    b, cfg = run.bundles, run.cfg
    sent = b["sent"]
    per = cfg.bundle_s * cfg.real_rate / cfg.real_devices                      # captures an interval, the mean over devices
    cap = float(places(cfg))
    q, wait = np.zeros(sent.shape[0]), np.empty(sent.shape)
    for k in range(sent.shape[1]):
        q += per
        wait[:, k] = q
        q = np.where(sent[:, k], np.maximum(q - cap, 0.0), q)
    edges = gap_edges(cfg)
    c = np.digitize(wait / per, edges)
    share = np.digitize(sent.sum(1) / np.maximum((b["T"] < cfg.horizon_s).sum(1), 1), GS.SHARE_EDGES)
    return np.where(sent, share[:, None] * (edges.size + 1) + c, -1)


def bundle_weights(cfg, seeds):
    """Mean captures in a sent bundle, per class of bundle_features."""
    n = (GS.SHARE_EDGES.size + 1) * (gap_edges(cfg).size + 1)
    tot, cnt = np.zeros(n), np.zeros(n)
    for sd in seeds:
        run = S.simulate(cfg, sd)
        f, r = bundle_features(run), run.bundles["real"]
        m = f >= 0
        tot += np.bincount(f[m], weights=r[m], minlength=n)
        cnt += np.bincount(f[m], minlength=n)
    base = tot.sum() / max(cnt.sum(), 1)
    return (tot + 20 * base) / (cnt + 20)


# =========================================================================== the evidence of one run
def evidence(run, filler_known=0.0, rng=None):
    """gscore.Evidence with one group for each bundle. Its groups are slots of 0.1 s, and a bundle on the edge of a slot falls into
    two, at every bundle of the same device."""
    ev, b = GS.Evidence(run, filler_known, rng), run.bundles
    k = np.round((ev.t - b["T"][ev.dev, 0]) / run.cfg.bundle_s).astype(np.int64)
    _, first, inv = np.unique(ev.dev * 10 ** 6 + k, return_index=True, return_inverse=True)       # the groups are in time order
    t = ev.t[first]
    o = np.argsort(t, kind="stable")
    place = np.empty_like(o)
    place[o] = np.arange(o.size)
    inv = place[inv]
    ev.n = np.bincount(inv, weights=ev.n, minlength=o.size).astype(np.int64)
    ev.t, ev.dev, ev.grp = t[o], ev.dev[first][o], inv[ev.grp]
    return ev


class Bundles:
    """The bundles that an observer of the devices sees, as a table of marks by identities."""

    def __init__(self, run, ev, wt=None):
        self.run, self.ev = run, ev
        self.m, self.slot = np.unique(marks_of(run, ev.t), return_inverse=True)
        self.shape = (self.m.size, ev.n_id)
        self.wt = None
        if wt is not None:
            f, b = bundle_features(run), run.bundles
            k = np.clip(np.round((ev.t - b["T"][ev.dev, 0]) / run.cfg.bundle_s).astype(np.int64), 0, f.shape[1] - 1)
            c = f[ev.dev, k]
            self.wt = np.where(c >= 0, wt[np.maximum(c, 0)], 0.0)

    def table(self, x):
        return np.bincount(self.slot * self.shape[1] + self.ev.dev, weights=x, minlength=self.shape[0] * self.shape[1]).reshape(self.shape)


def _log(L):
    return np.log(np.maximum(L, FLOOR))


def scores(run, m, vantages=ALL_V, filler_known=0.0, rng=None, wt=None, nodes=None):
    """As gscore.scores: {vantage: (log scores, node)}. nodes: the second relays compromised in turn (default: all)."""
    cfg, s, pdf = run.cfg, run.subs, m.pdf
    ev = evidence(run, filler_known, rng)
    us, B, n_id = ev.us, ev.us.size, ev.n_id
    b = Bundles(run, ev, wt)
    W = b.table(ev.n)                                                          # packets, by mark and identity
    q = places(cfg) / cfg.bundle_slots if filler_known < 1.0 else 1.0          # the share of the packets seen that are of our kind
    K = GS._exp(pdf["g"], us[:, None] - b.m[None, :])
    none = np.full(B, -1, np.int64)
    out = {"_ev": ev}
    if "observer" in vantages:
        out["observer"] = (_log(K @ W), none)
    if wt is not None and "observer" in vantages:
        out["observer_informed"] = (_log(K @ b.table(ev.n * b.wt)), none)
    if "every_link" in vantages:
        tr = Trace(run, ev, b, m, q)
        tr.fit()
        out["every_link"], out["_el"] = (_log(K @ b.table(tr.lam)), none), tr
    if "validator" in vantages:
        _validator(run, ev, b, m, wt, out, none)
    cs = {}
    if "content_server" in vantages or "combined" in vantages:
        r_ = np.r_[np.arange(ev.sub.size), np.arange(ev.sub.size)]
        nd = np.r_[s["F"][ev.sub], s["I"][ev.sub]]
        a = np.r_[s["arr_f"][ev.sub], s["arr_i"][ev.sub]]
        Ls = np.full((r_.size, n_id), np.log(FLOOR), np.float32)
        rb = ev.batch[r_]
        by = np.argsort(rb, kind="stable")
        st = np.searchsorted(rb[by], np.arange(B + 1))
        for i in range(B):
            z, live = by[st[i]:st[i + 1]], np.nonzero(K[i] > 0)[0]
            if z.size and live.size:
                x = a[z][:, None] - b.m[live][None, :]
                w = GS._exp(lambda v, x=x: pdf["cs"](x, v) + pdf["cs_q"](x), np.broadcast_to(us[i] - b.m[live], x.shape))
                Ls[z] = _log(w @ W[live])
                cs[i] = (z, live, w)
        out["content_server"], out["_cs"] = (Ls, nd), r_
    node_v = [v for v in GS.NODE_VANTAGES if v in vantages]
    relay = None
    if "second_relay" in vantages or "combined" in vantages:
        relay = SecondRelay(run, ev, us, m, b, q, filler_known >= 1.0)
        D = {X: relay.extra(X) for X in (range(P.N_NODES) if nodes is None else nodes)}
    if "second_relay" in vantages:
        base = q * (K @ W)
        X = list(D)
        out["second_relay"] = (np.concatenate([_log(np.maximum(base + D[x], 1e-3 * base)) for x in X]), np.repeat(X, B))
    if node_v:
        _nodes(run, ev, b, m, K, W, q, node_v, out, cs, D if relay is not None else None)
    return out


def _nodes(run, ev, b, m, K, W, q, node_v, out, cs, D):
    """Every node compromised in turn, as gscore._nodes. Given the mark, a first relay's own hold says nothing about the
    record's time. What it adds is the mark, which tells it which of the packets it relayed can hold a capture."""
    s, c, us, pdf, B = run.subs, ev.c, ev.us, m.pdf, ev.us.size
    pi = 1.0 / (P.N_NODES - P.N_GATEKEEPERS)
    mid = np.sort(s["gk_send"], 1)[:, 1]
    sub = np.maximum(c["sub"], 0)
    fits = s["kind"][sub] == ours(run.cfg)                                     # read from the marks (S.mark_read, first relays)
    acc, nod, rows = {v: [] for v in node_v}, {v: [] for v in node_v}, []
    order = np.arange(b.m.size)
    for X in range(P.N_NODES):
        isgk = bool(np.isin(X, run.gk_set))
        role = "gatekeeper" if isgk else "cred_processor"
        mine = np.nonzero(c["node"][:, 0] == X)[0]
        g = ev.grp[mine]
        V = q * W + b.table(np.bincount(g, weights=np.where(fits[mine], 1.0 - q, -q), minlength=ev.t.size))
        if "first_hop" in node_v:
            acc["first_hop"].append(_log(K @ V))
            nod["first_hop"].append(np.full(B, X))
        if role not in node_v and "combined" not in node_v:
            continue
        if isgk:
            e = s["posts"][:, int(np.nonzero(run.gk_set == X)[0][0])]
            e = np.sort(e[np.isfinite(e)])
            mix = AT._MixtureV(b.m, e, np.ones(e.size), pdf["gk"], pdf["gk_q"], pdf["g"])
        else:
            e = np.sort(mid[(s["C"] == X) & np.isfinite(mid)])
            mix = AT._MixtureV(b.m, e, np.ones(e.size), pdf["c"], pdf["c_q"], pdf["g"], pi=pi)
        lm = mix.block(us, 0, order.size) if B and order.size else np.zeros((B, 0))
        M = np.where(np.isfinite(lm), np.exp(np.where(np.isfinite(lm), lm, 0.0)), 0.0)
        if role in node_v:
            acc[role].append(_log(M @ W))
            nod[role].append(np.full(B, X))
        if "combined" in node_v:
            base = M @ V
            acc["combined"].append(_log(np.maximum(base + D[X], 1e-3 * base)))
            nod["combined"].append(np.full(B, X))
            for i, (z, live, w) in cs.items():                                 # the records that name it: its content arrival too
                k = np.nonzero(out["content_server"][1][z] == X)[0]
                if k.size:
                    f = np.where(K[i, live] > 0, M[i, live] / np.maximum(K[i, live], FLOOR), 0.0)
                    rows.append((z[k], _log((w[k] * f) @ V[live]).astype(np.float32)))
    for v in node_v:
        if acc[v]:
            out[v] = (np.concatenate(acc[v]), np.concatenate(nod[v]))
    if rows:
        out["_combined_cs"] = (np.concatenate([x[1] for x in rows]), np.concatenate([x[0] for x in rows]))


def _validator(run, ev, b, m, wt, out, none):
    """Its own replies name the device. The credentials now reach it after the mark, so a reply says which mark it follows:
    the last one before it. Under the delay setting only replies soon after the daily mark can belong to a capture."""
    s, cfg, us = run.subs, run.cfg, ev.us
    t = run.events["t_send"][s["ev_cv2"]]
    d = np.searchsorted(ev.ids, s["src"])
    keep = np.nonzero(~ev.drop_reply)[0]
    t, d = t[keep], d[keep]
    j = np.searchsorted(b.m, t, "right") - 1
    if ours(cfg):
        ok = (j >= 0) & (t - b.m[np.maximum(j, 0)] <= m.reply)
        t, d, j = t[ok], d[ok], j[ok]
    o = np.argsort(t, kind="stable")
    t, d, j = t[o], d[o], j[o]
    g = m.pdf["gV"]
    w = None
    if wt is not None:                                                         # captures expected per credential of that mark
        per = b.table(ev.n)
        if cfg.release_drain_s > 0:                                            # a mark can bring the filler of the 24-hour places too: what
            z = j >= 0                                                         # it expects of a mark is spread over all that came after it
            per = 3.0 * np.bincount(j[z] * ev.n_id + d[z], minlength=per.size).reshape(per.shape)
        w = (b.table(ev.n * b.wt) / np.maximum(per, 1.0))[np.maximum(j, 0), d] * (j >= 0)
    L, Lw = np.zeros((us.size, ev.n_id)), np.zeros((us.size, ev.n_id))
    lo, hi = np.searchsorted(t, us - g.support[1]), np.searchsorted(t, us - g.support[0], "right")
    for i in range(us.size):
        z = slice(lo[i], hi[i])
        p = GS._exp(g, us[i] - t[z])
        L[i] = np.bincount(d[z], weights=p, minlength=ev.n_id)
        if w is not None:
            Lw[i] = np.bincount(d[z], weights=p * w[z], minlength=ev.n_id)
    out["validator"] = (_log(L), none)
    if w is not None:
        out["validator_informed"] = (_log(Lw), none)


# =========================================================================== the second relay
class SecondRelay:
    """What one second relay adds to the passive observer, per batch and identity: extra(X).

    A packet of the passive observer counts q (the chance that it is of our kind) times the density of the record's time given
    its mark. For a packet that X held, X replaces that: nothing if the mark is of the other kind, and otherwise the density
    given when X sent it on. X does not see the device. It knows the first relay and the time at which the packet left it, and
    the chances of that relay's hold over the packets that devices had sent there give the chance of each device.

    Without marks (the control) the density is that of the time from X's own release to the record."""

    def __init__(self, run, ev, us, m, b, q, knows_filler=False):
        self.run, self.ev, self.us, self.m, self.b, self.q, self.knows = run, ev, us, m, b, q, knows_filler
        cfg, c, T = run.cfg, ev.c, P.TICK_S
        self.f1 = GS._pmf(cfg.relay1_mean)
        ta = run.events["t_arr"][c["ev"]]
        self.A = int(max(float(run.events["t_send"][run.subs[k][:, 1]].max()) for k, _ in SECOND) / T) + 3
        self.who = []
        band = sparse.diags([np.full(self.A - j, x) for j, x in enumerate(self.f1) if x > 0], [-j for j, x in enumerate(self.f1) if x > 0],
                            shape=(self.A, self.A), format="csr")
        for a in range(P.N_NODES):                                             # per first relay: the devices behind each release tick
            z = np.nonzero(c["node"][:, 0] == a)[0]
            at = np.floor((ta[z] - run.phase[a]) / T + 1e-9).astype(np.int64)
            ok = (at >= 0) & (at < self.A)
            N = sparse.csr_matrix((np.ones(ok.sum(), np.float32), (at[ok], ev.pk_dev[z[ok]])), shape=(self.A, ev.n_id))
            H = band @ N
            tot = np.asarray(H.sum(1)).ravel()
            self.who.append(sparse.diags(1.0 / np.where(tot > 0, tot, 1.0)) @ H)

    def held(self, X):
        """The packets X held as a second relay: first relay, that relay's release tick, X's own release, mark, whether the mark
        is of our kind, and whether X takes the packet for filler (only where filler is recognizable)."""
        run, s, T = self.run, self.run.subs, self.run.events["t_send"]
        out = []
        for (k, role), first in zip(SECOND, ("A", "D", "G")):
            z = np.nonzero(s[role] == X)[0]
            mk = S.mark_read(run, role)
            a = s[first][z]
            left = T[s[k][z, 1]]
            kind = s["kind"][z] if "kind" in s else np.zeros(z.size, bool)
            out.append((a, np.floor((left - run.phase[a]) / P.TICK_S + 1e-9).astype(np.int64), T[s[k][z, 2]], left,
                        mk[z] if mk is not None else np.full(z.size, np.nan), kind, s["filler"][z] if "filler" in s else np.zeros(z.size, bool)))
        return [np.concatenate(x) for x in zip(*out)]

    def extra(self, X):
        us, B, cfg, pdf = self.us, self.us.size, self.run.cfg, self.m.pdf
        a, tick, e, left, mark, kind, filler = self.held(X)
        out = np.zeros((B, self.ev.n_id))
        if not B or not a.size:
            return out
        if self.b is not None:                                                 # marks
            fit = kind == ours(cfg)
            ref = np.where(fit, mark, marks_of(self.run, left - 60.0))         # the other kind: its bundle's own mark, by its time
            sup, own = pdf["g"].support, lambda j, u: GS._exp(lambda v: pdf["sr"](e[j] - mark[j], v), u - mark[j])
            plain = lambda j, u: GS._exp(pdf["g"], u - ref[j])                 # noqa: E731
        else:
            fit, ref = np.ones(a.size, bool), left - 60.0
            sup, own = pdf["g"].support, lambda j, u: GS._exp(pdf["sr0"], u - e[j])
            plain = lambda j, u: GS._exp(pdf["g"], u - ref[j])                 # noqa: E731
        if self.knows:                                                         # recognizable filler never entered the table
            z = np.nonzero(~filler)[0]
            a, tick, e, left, mark, kind, fit, ref = (x[z] for x in (a, tick, e, left, mark, kind, fit, ref))
        lo, hi = np.searchsorted(us, ref + sup[0]), np.searchsorted(us, ref + sup[1], "right")
        n = hi - lo
        j = np.repeat(np.arange(a.size), n)
        i = np.arange(j.size) - np.repeat(np.cumsum(n) - n, n) + lo[j]
        w = np.where(fit[j], own(j, us[i]), 0.0) - self.q * plain(j, us[i])
        for x in np.unique(a):
            z = np.nonzero(a[j] == x)[0]
            M = sparse.csr_matrix((w[z], (i[z], np.clip(tick[j[z]], 0, self.A - 1))), shape=(B, self.A))
            out += (M @ self.who[x]).toarray()
        return out


def second_relay_unmarked(run, sc, m, nodes=None):
    """The second relay where there are no marks, on top of gscore.scores."""
    ev = sc["_ev"]
    base = np.exp(sc["observer"][0])
    r = SecondRelay(run, ev, ev.us, m, None, 1.0)
    X = list(range(P.N_NODES) if nodes is None else nodes)
    return np.concatenate([_log(np.maximum(base + r.extra(x), 1e-3 * base)) for x in X]), np.repeat(X, ev.us.size)


def release_to_record(cfg, seeds):
    """Samples of the time from a second relay's release to the record, for second_relay_unmarked."""
    out = []
    for sd in seeds:
        run = S.simulate(cfg, sd)
        s = run.subs
        k = np.isfinite(s["posted"])
        out += [s["posted"][k] - run.events["t_send"][s[n][k, 2]] for n, _ in SECOND]
    return np.concatenate(out)


# =========================================================================== the observer of every link
class Trace:
    """gscore.EveryLink for this design: how many captures does each bundle hold, by the registry frames that follow it?

    It sees the times and both ends of every packet and which hop each is on, and reads nothing. It cannot tell the kinds apart.
    A bundle's packets are followed to the second relays by the first relays' hold over the packets that in fact left. There
    they wait for their mark, all alike, so a bundle is described by its packets at each second relay (at, 20 numbers) and its
    mark. From the mark on, everything that waited at one relay has the same chances (step): released at the mark or in the
    daily batches, held, sent on by the packets that in fact left, and then ready at the content server after a wait learned
    from the model runs. The registry's shared schedule turns that into frames per content server and time slot. The captures
    of every bundle (lam) are fitted to the frames seen, as in EveryLink.fit: the same prior, the same temper."""

    def __init__(self, run, ev, b, m, q):
        cfg, e, T, N = run.cfg, run.events, P.TICK_S, P.N_NODES
        self.run, self.ev, self.b = run, ev, b
        self.cap = ev.n / 3.0 * q
        ph, leg, c = run.phase, e["leg"], ev.c
        bm = e["rtype"] == P.RT_APPDATA
        last = float(e["t_send"][bm & np.isin(leg, (S.CRED3, S.CA3, S.CB3))].max(initial=0.0))
        A = int(last / T) + 4
        tick = lambda t, x: np.clip(np.floor((t - ph[x]) / T + 1e-9), 0, A - 1).astype(np.int64)          # noqa: E731

        def count(legs, x):
            z = np.nonzero(bm & (e["src"] == x) & np.isin(leg, legs))[0]
            return np.bincount(tick(e["t_send"][z], x) * N + e["dst"][z], minlength=A * N).reshape(A, N).astype(np.float32)
        hold2 = cfg.delay_hold_mean if ours(cfg) and cfg.delay_hold_mean >= 0 else cfg.relay2_mean
        f1, f2 = GS._pmf(cfg.relay1_mean), GS._pmf(hold2)
        # to the second relays
        at = np.zeros((ev.t.size, N), np.float32)
        ta = e["t_arr"][c["ev"]]
        for x in range(N):
            n2 = count((S.CRED2, S.CA2, S.CB2), x)
            go = np.zeros_like(n2)
            for j in range(1, f1.size):
                go[:A - j] += f1[j] * n2[j:]
            go /= np.maximum(go.sum(1, keepdims=True), 1e-12)
            z = np.nonzero(c["node"][:, 0] == x)[0]
            by = np.argsort(ev.grp[z], kind="stable")
            z = z[by]
            g = ev.grp[z]
            if g.size:
                first = np.r_[0, np.nonzero(np.diff(g))[0] + 1]
                at[g[first]] += np.add.reduceat(go[tick(ta[z], x)], first, axis=0)
        self.at = at / ev.n[:, None]
        # from the marks on
        batches = int(round(cfg.delay_drain_s / cfg.delay_batch_s)) if drained(cfg) else 1
        wait = np.zeros(int(batches * cfg.delay_batch_s / T) + 1 if batches > 1 else 1)
        wait[(np.arange(batches) * cfg.delay_batch_s / T).astype(int)] = 1.0 / batches
        f = np.convolve(wait, f2 if f2 is not None else np.array([0.0, 1.0]))
        slot, sp = cfg.reg_bundle_s, run.reg_phase
        edges, lag = m.lag
        n_s = int(np.ceil((f.size * T + float(lag.max())) / slot)) + 2
        mk, n_m = b.m, b.m.size
        self.s0 = np.ceil((mk - sp) / slot).astype(np.int64)                                                # the first slot after each mark
        self.step = np.zeros((n_m, N, N, n_s), np.float32)
        off = np.arange(f.size)
        for x in range(N):
            n3 = count((S.CRED3, S.CA3, S.CB3), x)
            k0 = np.floor((mk - ph[x]) / T).astype(np.int64)
            ab = np.clip(k0[:, None] + off[None, :], 0, A - 1)                                              # marks by ticks
            p = f[None, :, None] * n3[ab]                                                                   # and by next node
            p = p / np.maximum(p.sum((1, 2), keepdims=True), 1e-12)
            arr = ph[x] + T * (k0[:, None] + off[None, :]) + 0.05 - mk[:, None]                             # arrival, from the mark
            row = np.clip(np.digitize(arr, edges) - 1, 0, lag.shape[0] - 1)
            sl = sp + slot * (self.s0[:, None] + np.arange(-1, n_s)[None, :]) - mk[:, None]                 # the slots, from the mark
            Q = np.empty((n_m, f.size, n_s + 1), np.float32)
            for r in np.unique(row):
                z = np.nonzero(row == r)
                Q[z] = np.searchsorted(lag[r], sl[z[0]] - arr[z][:, None], "right") / lag.shape[1]
            Q[..., 0] = 0.0
            self.step[:, x] = np.einsum("mty,mts->mys", p, np.diff(Q, axis=2), optimize=True)
        # the frames seen: the first one that a content server sends of each submission
        fr = np.nonzero(np.isin(leg, (S.REG_F, S.REG_I)))[0]
        _, one = np.unique(e["sub"][fr].astype(np.int64) * 2 + (leg[fr] == S.REG_I), return_index=True)
        fr = fr[one]
        k = np.round((e["t_send"][fr] - sp) / slot).astype(np.int64)
        self.nb = int(max(k.max(initial=0), self.s0.max(initial=0) + n_s)) + 2
        self.y = np.bincount(e["src"][fr].astype(np.int64) * self.nb + np.maximum(k, 0), minlength=N * self.nb).astype(float)
        cell = (np.arange(N)[None, :, None] * self.nb + self.s0[:, None, None] + np.arange(n_s)[None, None, :])
        self.cell = np.where((self.s0[:, None, None] + np.arange(n_s)[None, None, :]) >= 0, cell, 0)

    def expected(self, lam):
        """The frames expected per content server and slot. Two of a submission's three packets carry content, and each of them
        makes one frame."""
        n_m, N = self.b.m.size, P.N_NODES
        load = np.stack([np.bincount(self.b.slot, weights=lam * self.at[:, x], minlength=n_m) for x in range(N)], 1)
        mu = 2.0 * np.einsum("mx,mxys->mys", load.astype(np.float32), self.step, optimize=True)
        return np.bincount(self.cell.ravel(), weights=mu.ravel(), minlength=self.y.size)

    def back(self, r):
        """Per bundle, the sum over its expected frames of r."""
        v = 2.0 * np.einsum("mxys,mys->mx", self.step, r[self.cell].astype(np.float32), optimize=True)
        return (self.at * v[self.b.slot]).sum(1).astype(float)

    def fit(self, iters=30, shape=3.0, temper=0.4):
        ev, dev = self.ev, self.ev.dev
        size = self.back(np.ones(self.y.size))
        n = self.cap if self.b.wt is None else self.cap * self.b.wt / max(float(self.b.wt.mean()), 1e-9)     # it knows the gaps
        tot = self.y.sum() / max(float((size * self.cap).sum()), 1e-9)
        lam = np.minimum(self.cap * tot, self.cap)
        nd = np.bincount(dev, weights=n, minlength=ev.n_id)
        for _ in range(iters):
            mu = self.expected(lam)
            up = temper * lam * self.back(np.where(mu > 1e-9, self.y / np.maximum(mu, 1e-9), 0.0))
            own = np.bincount(dev, weights=lam, minlength=ev.n_id)
            mean = own.sum() / max(nd.sum(), 1e-9)
            k0 = 2.0 * float(self.cap.mean())                                                               # two bundles' worth of the overall mean
            a = np.maximum((own + k0 * mean) / (nd + k0), 1e-9)[dev] * np.maximum(n, 1e-9)
            lam = np.minimum((shape + up) / (shape / a + temper * size), self.cap)
        self.lam, self.size = lam, size
        return lam

    def quality(self):
        """The correlation of lam with the true captures in each bundle of the scored window (trace_quality in g.py)."""
        b, cfg, ev = self.run.bundles, self.run.cfg, self.ev
        k = np.clip(np.round((ev.t - b["T"][ev.dev, 0]) / cfg.bundle_s).astype(np.int64), 0, b["T"].shape[1] - 1)
        ok = (ev.t > cfg.warmup_s / 2) & (ev.t < cfg.warmup_s + cfg.measure_s)
        x, y = self.lam[ok], b["real"][ev.dev[ok], k[ok]]
        return float(np.corrcoef(x, y)[0, 1]) if x.size > 2 and x.std() > 0 and y.std() > 0 else None


# =========================================================================== a week without the schedule
def scores_none(run, m, vantages=("observer", "validator")):
    """The passive observer and the validator of gscore.scores, for arm none over many days. The evidence is the same, but each batch
    reads only the packets or replies that can explain it. There are thousands of batches, and gscore.scores takes every packet for
    every batch, which needs more memory than there is."""
    if set(vantages) - {"observer", "validator"} or run.bundles is not None:
        raise ValueError("scores_none is for the observer and the validator, without bundles")
    ev, s = GS.Evidence(run), run.subs
    out, none = {"_ev": ev}, np.full(ev.us.size, -1, np.int64)

    def table(pdf, t, d, n):
        lo, hi = np.searchsorted(t, ev.us - pdf.support[1] - 1.0), np.searchsorted(t, ev.us - pdf.support[0] + 1.0, "right")
        L = np.zeros((ev.us.size, ev.n_id))
        for i, u in enumerate(ev.us):
            z = slice(lo[i], hi[i])
            L[i] = np.bincount(d[z], weights=GS._exp(pdf, u - t[z]) * n[z], minlength=ev.n_id)
        return _log(L), none
    if "observer" in vantages:
        out["observer"] = table(m.pdf["g"], ev.t, ev.dev, ev.n)
    if "validator" in vantages:
        t = run.events["t_send"][s["ev_cv2"]]
        o = np.argsort(t, kind="stable")
        out["validator"] = table(m.pdf["gV"], t[o], np.searchsorted(ev.ids, s["src"])[o], np.ones(o.size))
    return out


# =========================================================================== the validator's stored log
DAY = 86400.0


def validator_log(run, rng):
    """What the validator keeps of each accepted transaction, filler included: a random tx_id, the calendar date on which it received
    the transaction, and the device. The rows are in the order of the tx_id, so their order says nothing. Day 0 is the date on which
    the run starts. The simulated validator accepts every transaction."""
    s = run.subs
    n = s["src"].size
    tx = rng.integers(0, 2 ** 63, n)
    o = np.argsort(tx, kind="stable")
    t = run.events["t_arr"][s["ev_cv1"]] + run.clock0
    return dict(tx_id=tx[o], date=np.floor(t / DAY).astype(np.int64)[o], device=s["src"].astype(np.int64)[o])


def log_lag(cfg, seeds):
    """The time from the validator's receipt of a transaction to the publication of its record, over the records of model runs, sorted.
    Records publish every 15 minutes and marks come as often, so the time of day changes nothing in it."""
    out = []
    for sd in seeds:
        run = S.simulate(cfg, sd)
        k = np.nonzero(np.isfinite(run.subs["posted"]))[0]
        out.append(run.subs["posted"][k] - run.events["t_arr"][run.subs["ev_cv1"][k]])
    return np.sort(np.concatenate(out))


def date_shares(clock, lag):
    """For records published at these clock times (seconds after 00:00 of day 0): the last date on which the validator can have received
    them, and the probability of each date, that date first and then the days before it."""
    last = np.floor((clock - lag[0]) / DAY).astype(np.int64)
    back = int(np.max(last - np.floor((clock - lag[-1]) / DAY), initial=0)) + 1
    # received on a date or later: the lag is at most the time since that date began
    late = np.stack([np.searchsorted(lag, clock - (last - j) * DAY, "right") / lag.size for j in range(back)], 1)
    return last, np.diff(late, axis=1, prepend=0.0)


def scores_log(log, clock, ids, lag):
    """The attacker that holds the stored log and the public registry, and nothing else. For each publication time a score for each
    device: the log of its entries on each date times the probability that the record was received on that date. clock: the
    publication times, in seconds after 00:00 of day 0. ids: the registered devices."""
    d = np.searchsorted(ids, log["device"])
    last, p = date_shares(clock, lag)
    first = int(min(log["date"].min(initial=0), last.min(initial=0) - p.shape[1] + 1))
    days = int(max(log["date"].max(initial=0), last.max(initial=0))) - first + 1
    n = np.bincount((log["date"] - first) * ids.size + d, minlength=days * ids.size).reshape(days, ids.size).astype(float)
    return _log(sum(p[:, j, None] * n[last - j - first] for j in range(p.shape[1])))


def stored_log(run, lag, rng):
    """scores for the linked records: the stored log's attacker, on the scored records of the run."""
    ev = GS.Evidence(run)                                                      # for the records and the true devices only
    L = scores_log(validator_log(run, rng), ev.us + run.clock0, ev.ids, lag)
    return {"_ev": ev, "stored_log": (L, np.full(ev.us.size, -1, np.int64))}


# =========================================================================== K linked records
def linked(run, sc, Ks, rng, per_dev=3, detail=False):
    """gscore.linked for the vantages it knows, and the same for the second relay: each draw has one compromised node, the
    first draw the first of its nodes, and so on. Returns {vantage: {K: (decisions, hits, true devices, hit per decision)}}, and with
    detail also the device named in each decision and the confidence in it (gscore.stated)."""
    v = [x for x in sc if not x.startswith("_") and x != "second_relay"]
    out = GS.linked(run, sc, v, Ks, rng, per_dev, detail=detail)
    if "second_relay" not in sc:
        return out
    ev = sc["_ev"]
    B = ev.us.size
    L = sc["second_relay"][0].reshape(-1, B, ev.n_id)
    w = np.bincount(ev.pub_batch, minlength=B).astype(float)
    w /= max(w.sum(), 1.0)
    tie = rng.permutation(ev.n_id)
    L = np.maximum(L, L.max(2, keepdims=True) - 30.0)
    nm = _log((w[None, :, None] * np.exp(L)).sum(1))
    order = np.argsort(ev.true, kind="stable")
    st = np.searchsorted(ev.true[order], np.arange(ev.n_id + 1))
    out["second_relay"] = {}
    for K in Ks:
        hits, devs, more = [], [], []
        for d in np.nonzero(np.diff(st) >= K)[0]:
            for i in range(per_dev):
                z = i % L.shape[0]
                r = rng.choice(order[st[d]:st[d + 1]], K, replace=False)
                t = L[z][ev.batch[r]].sum(0) - K * nm[z]
                hits.append(int(tie[np.argmax(t[tie])] == d))
                devs.append(int(d))
                if detail:
                    more.append(GS.stated(t, tie))
        out["second_relay"][K] = (len(hits), int(np.sum(hits)), np.array(devs, np.int32), np.array(hits, np.int8), *(GS.named_conf(more) if detail else ()))
    return out
