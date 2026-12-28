"""The filler test of the H series: gclass.py on the current design. The parties, the classifiers and the scores are those of G3.

What changed with the design:
  the marks    The first and the second relay read them, so the kind of a packet's mark is one more thing they measure. The second
               relay also knows how long a packet waited for its mark.
  the kinds    In a cell where every device has the delay setting off, the places with a 24-hour mark can hold no capture. Whoever
               reads the marks can tell those as filler, on every device alike: 2 places in 10. That is the design, not a leak of the
               filler, so the score ("packet") compares real and filler packets of the same kind. "packet_all" compares all packets,
               for the parties that read marks.
  after the mark   The credentials now reach the validator after the mark. It is told which of them carry a 24-hour mark, which it
               could not see, so the packets it scores are those of the ordinary kind. The same holds for what one node learns as C, F and I."""
from __future__ import annotations

import numpy as np

from . import gclass as GC
from . import gscore as GS
from . import hscore as HS
from . import params as P
from . import sim as S

READS_MARKS = ("first_relay", "second_relay", "combined")


class Views(GC.Views):
    """gclass.Views for mark_all. lag: the models of the cell (hscore.Models), for the trace."""

    def __init__(self, run, lag=None, el=None):
        super().__init__(run, lag, el)
        s = run.subs
        self.kind = s["kind"][self.sub]
        self.own = s["kind"] == HS.ours(run.cfg)                               # submissions of the kind that can hold a capture

    def _trace(self):
        if self.el is None:
            ev = HS.evidence(self.run)
            q = HS.places(self.run.cfg) / self.run.cfg.bundle_slots
            self.el = HS.Trace(self.run, ev, HS.Bundles(self.run, ev), self.lag, q)
            self.el.fit()
            self.el.t, self.el.dev = ev.t, ev.dev
        return super()._trace()

    def _own_share(self, own_node, t_own, real):
        """As in gclass, over the node's own arrivals of the ordinary kind."""
        node = np.where(self.own, own_node, -1)
        d = (t_own - self.dep)[self.own]
        h, e = np.histogram(d, bins=np.arange(0, d.max() + 20, 20.0), density=True)
        T = self.dep[self.sub]
        num, den = np.zeros(T.size), np.zeros(T.size)
        for X in range(P.N_NODES):
            m, r = np.nonzero(self.n1 == X)[0], np.nonzero(node == X)[0]
            if not m.size or not r.size:
                continue
            r = r[np.argsort(t_own[r])]
            tt, back = np.unique(T[m], return_inverse=True)
            a, b = np.searchsorted(t_own[r], tt), np.searchsorted(t_own[r], tt + e[-1])
            for i in range(tt.size):
                z = r[a[i]:b[i]]
                w = h[np.minimum(((t_own[z] - tt[i]) / 20.0).astype(np.int64), h.size - 1)]
                den[m[back == i]], num[m[back == i]] = w.sum(), (w * real[z]).sum()
        return num / np.maximum(den, 1e-12), den

    def units(self, party):
        u = super().units(party)
        if party in READS_MARKS:
            add = [self.kind.astype(float)]
            if party == "second_relay":
                add.append(self.run.subs["release"][self.sub] - self.a2)
            u["X"] = np.column_stack([u["X"]] + add)
        u["kind"] = self.run.subs["kind"][u["sub"]]
        if party == "validator":
            m = self.own[u["sub"]]
            u = dict(u, X=u["X"][m], label=u["label"][m], sub=u["sub"][m], t=u["t"][m], grp=u["grp"][m], node=u["node"][m], kind=u["kind"][m])
        return u


def train(cfg, seeds, m, kind=""):
    return GC.train(cfg, seeds, m, kind, views=Views)


def judge(run, views, models):
    """gclass.judge, with the packet scores within an hour and a kind."""
    out, guess = {}, {}
    hour = lambda t: np.floor(t / 3600.0).astype(np.int64)                                   # noqa: E731
    for p, (packet, bundle) in models.items():
        u = views.units(p)
        z = packet.score(u["X"])
        ok = GC.interior(run, u["t"])
        h = hour(u["t"][ok])
        out[p] = dict(packet=GC.concordance(z[ok], u["label"][ok], 2 * h + u["kind"][ok]))
        if p in READS_MARKS:
            out[p]["packet_all"] = GC.concordance(z[ok], u["label"][ok], h)
        if bundle is not None:
            b = views.bundles(u, z)
            y = bundle.score(b["X"])
            ok = GC.interior(run, b["t"])
            out[p]["bundle"] = GC.concordance(y[ok], (b["real"][ok] > 0).astype(np.int8), hour(b["t"][ok]))
            guess[p] = dict(b, expected=np.exp(y))
    return out, guess


def named(run, views, guess, m):
    """gclass.named, with the times counted from the marks."""
    ev = GS.Evidence(run)
    us, nb, n_id = ev.us, int(views.bundle.max()) + 1, ev.n_id
    t, dev = np.empty(nb), np.empty(nb, np.int64)
    t[views.bundle], dev[views.bundle] = views.dep, views.dev
    G = GS._exp(m.pdf["g"], us[:, None] - S.mark_time(run.cfg, run.clock0, t, np.full(nb, HS.ours(run.cfg)))[None, :])
    out, none = {"_ev": ev}, np.full(us.size, -1, np.int64)

    def total(W):
        return np.log(np.maximum(np.stack([np.bincount(dev, weights=w, minlength=n_id) for w in W]) if us.size else np.zeros((0, n_id)), GS.FLOOR))

    def weights(b, m_=slice(None)):
        w = np.full(nb, b["expected"].mean())
        w[b["bundle"][m_]] = b["expected"][m_]
        return w
    for p in ("network", "every_link"):
        if p in guess:
            out[f"filler_{p}"] = (total(G * weights(guess[p])), none)
    for p in ("first_relay", "combined"):
        if p in guess:
            b = guess[p]
            out[f"filler_{p}"] = (np.concatenate([total(G * weights(b, np.nonzero(b["node"] == X)[0])) for X in range(P.N_NODES)]),
                                  np.repeat(np.arange(P.N_NODES), us.size))
    if "validator" in guess:
        k = np.nonzero(views.own)[0]
        tr = run.events["t_send"][run.subs["ev_cv2"]][k]
        w = weights(guess["validator"])[views.bundle[k]]
        L = [np.bincount(views.dev[k], weights=GS._exp(m.pdf["gV"], u - tr) * w, minlength=n_id) for u in us]
        out["filler_validator"] = (np.log(np.maximum(np.stack(L) if L else np.zeros((0, n_id)), GS.FLOOR)), none)
    return out
