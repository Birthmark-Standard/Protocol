"""The filler test (G3, GPLAN.md): can any party tell a filler packet from a real one?

A classifier is trained for each party on labeled traffic of the same configuration, and scored on other runs. It gets
everything the party can see or measure. Label 1: the packet belongs to a real submission.

Parties and units
  network        every packet leaving a phone, seen from outside: size, place and timing within its bundle, relays used
  every_link     the same, with what the observer of every link traces back to the bundle (gscore.EveryLink)
  first_relay    the packets a node received from phones: also its own hold, the outgoing size, its load
  second_relay   the packets a node received as second relay: sizes, hold, wait for the mark, load. It does not see the phone
  validator      the credentials: size, timing within the phone's bundle, its own turn-round. It sees the phone
  content_server the content packets on arrival. After its 30-minute timeout it knows which were filler, and it does not
                 see the phone
  combined       a node's packets as first relay, with what it learns in its other roles: as C it knows which credentials
                 are real, as F or I which content was confirmed. It uses the real share among its own arrivals that could
                 come from the same bundle
C knows filler by design and does not see the phone. The gatekeepers never see filler. Neither needs a classifier.

Two steps, each with its own classifier, trained on separate runs.
  packet   is this packet real?
  bundle   how many real submissions does this phone's bundle hold? It uses the packet scores, the averages of what the party
           measured, and what the party knows about the bundle as a whole (every_link: the trace; combined: the shares)
The bundle step is the one that matters: it is what names a busy phone. It needs a party that sees the phone.

The area under the ROC curve is taken within a clock hour of a run, so the time of day gives no credit: everybody knows that
fewer photos are taken at night. 0.5: no better than a coin. 1.0: always right. For the bundle step it compares bundles with a
real submission to bundles with none.

Planted mistakes (plant) show that the classifier finds a difference when there is one:
  split   filler takes the lower half of the size range and real packets the upper half: fully recognizable to everyone
  size    filler packets are drawn from the lower 90% of the size range
  order   the real packets leave first in every bundle
  hold    the first relay releases filler one 10-second tick later

From skill to names. named() weights every bundle by the captures the classifier expects in it, and lets the attacker name
phones as in gscore. The result is read against the pass bar like any other vantage."""
from __future__ import annotations

from dataclasses import replace

import numpy as np

from . import gscore as GS
from . import params as P
from . import sim as S

PARTIES = ("network", "every_link", "first_relay", "second_relay", "validator", "content_server", "combined")
SEES_PHONE = ("network", "every_link", "first_relay", "validator", "combined")
PLANTS = ("split", "size", "order", "hold")
MAX_TRAIN = 300_000
LOAD_S = 30.0


# =========================================================================== boosted trees (numpy only)
class Trees:
    """Gradient-boosted regression trees: histogram splits, all leaves of a level at once. The label is yes or no, or with
    count a number (Poisson, on the log scale)."""

    def __init__(self, n_trees=60, depth=3, bins=24, rate=0.15, l2=20.0, count=False):
        self.n_trees, self.depth, self.bins, self.rate, self.l2, self.count = n_trees, depth, bins, rate, l2, count

    def _bin(self, X):
        return np.stack([np.searchsorted(e, X[:, j], "right") for j, e in enumerate(self.edges)], 1).astype(np.int64)

    def fit(self, X, y):
        y = np.asarray(y, float)
        q = np.linspace(0, 1, self.bins + 1)[1:-1]
        self.edges = [np.unique(np.quantile(X[:, j], q)) for j in range(X.shape[1])]
        B, nf, nb = self._bin(X), X.shape[1], self.bins + 1
        p0 = max(y.mean(), 1e-6)
        self.base = float(np.log(p0)) if self.count else float(np.log(min(p0, 1 - 1e-6) / max(1 - p0, 1e-6)))
        z = np.full(y.size, self.base)
        self.trees = []
        for _ in range(self.n_trees):
            p = np.exp(z) if self.count else 1 / (1 + np.exp(-z))
            g, h = y - p, p if self.count else p * (1 - p)
            leaf = np.zeros(y.size, np.int64)
            splits = []
            for d in range(self.depth):
                L = 1 << d
                best = np.full(L, -np.inf)
                bf, bt = np.zeros(L, np.int64), np.full(L, nb, np.int64)
                for j in range(nf):
                    k = leaf * nb + B[:, j]
                    G = np.bincount(k, weights=g, minlength=L * nb).reshape(L, nb).cumsum(1)
                    H = np.bincount(k, weights=h, minlength=L * nb).reshape(L, nb).cumsum(1)
                    Gt, Ht = G[:, -1:], H[:, -1:]
                    gain = G ** 2 / (H + self.l2) + (Gt - G) ** 2 / (Ht - H + self.l2) - Gt ** 2 / (Ht + self.l2)
                    t = gain.argmax(1)
                    v = gain[np.arange(L), t]
                    m = v > best
                    best[m], bf[m], bt[m] = v[m], j, t[m]
                splits.append((bf, bt))
                leaf = leaf * 2 + (B[np.arange(y.size), bf[leaf]] > bt[leaf])
            n = 1 << self.depth
            val = self.rate * np.bincount(leaf, weights=g, minlength=n) / (np.bincount(leaf, weights=h, minlength=n) + self.l2)
            z += val[leaf]
            self.trees.append((splits, val))
        return self

    def score(self, X):
        """The logit of yes, or with count the log of the expected number."""
        B = self._bin(X)
        z = np.full(X.shape[0], self.base)
        r = np.arange(X.shape[0])
        for splits, val in self.trees:
            leaf = np.zeros(X.shape[0], np.int64)
            for bf, bt in splits:
                leaf = leaf * 2 + (B[r, bf[leaf]] > bt[leaf])
            z += val[leaf]
        return z


# =========================================================================== planted mistakes
def plant(run, kind, rng):
    """The run with one planted difference between filler and real packets; the original is left alone."""
    if not kind:
        return run
    s = run.subs
    ev = dict(run.events)
    f = s["filler"]
    legs = [s[k] for k in ("ev_cred", "ev_ca", "ev_cb")]
    if kind in ("size", "split"):
        lo, half = P.PAD_MIN + P.TLS13_OVERHEAD, (P.PAD_MAX - P.PAD_MIN) // 2
        z = ev["size"].copy()
        e, r = (np.concatenate([x[m].ravel() for x in legs] + [s["ev_cv1"][m]]) for m in (f, ~f))
        if kind == "size":
            z[e] = lo + np.floor((z[e] - lo) * 0.9).astype(z.dtype)
        else:
            z[e] = lo + (z[e] - lo) // 2
            z[r] = lo + half + 1 + (z[r] - lo) // 2
        ev["size"] = z
    elif kind == "order":
        ts, ta = ev["t_send"].copy(), ev["t_arr"].copy()
        e = np.concatenate([x[:, 0] for x in legs])
        real = np.tile(~f, 3)
        key = np.tile(np.unique(np.stack([s["src"], np.round(s["dep"] * 1000).astype(np.int64)], 1), axis=0, return_inverse=True)[1].ravel(), 3)
        by_t = np.lexsort((ts[e], key))
        want = np.lexsort((rng.random(e.size), ~real, key))
        new = np.empty(e.size)
        new[want] = ts[e][by_t]
        lag = ta[e] - ts[e]
        ts[e], ta[e] = new, new + lag
        ev["t_send"], ev["t_arr"] = ts, ta
    elif kind == "hold":
        ts, ta = ev["t_send"].copy(), ev["t_arr"].copy()
        e = np.concatenate([x[f, 1] for x in legs])
        ts[e] += P.TICK_S
        ta[e] += P.TICK_S
        ev["t_send"], ev["t_arr"] = ts, ta
    else:
        raise ValueError(kind)
    return replace(run, events=ev)


# =========================================================================== what each party sees
def _group(*keys):
    """Dense group numbers of the rows that agree in every key."""
    return np.unique(np.stack([np.asarray(k, np.int64) for k in keys], 1), axis=0, return_inverse=True)[1].ravel()


def _within(g, t):
    """Per row, within its group in time order: its rank, the group's size, the time since the group's first row and since
    the row before (0 for the first)."""
    o = np.lexsort((t, g))
    go, to = g[o], t[o]
    st = np.r_[True, go[1:] != go[:-1]]
    i0 = np.maximum.accumulate(np.where(st, np.arange(g.size), 0))
    n = np.bincount(g)
    rank, first, gap = np.empty(g.size), np.empty(g.size), np.empty(g.size)
    rank[o] = np.arange(g.size) - i0
    first[o] = to - to[i0]
    gap[o] = np.where(st, 0.0, np.r_[0.0, np.diff(to)])
    return rank, n[g].astype(float), first, gap


def _near(g, t, w=LOAD_S):
    """Rows of the same group within w either side, itself left out."""
    big = float(t.max() - t.min()) + 10 * w if t.size else 1.0
    k = g * big + (t - t.min() if t.size else t)
    ks = np.sort(k)
    return (np.searchsorted(ks, k + w, "right") - np.searchsorted(ks, k - w, "left") - 1).astype(float)


class Views:
    """The packets of one run and what each party can measure about them."""

    def __init__(self, run, lag=None, el=None):
        if run.cfg.relay_release:
            raise ValueError("the filler test is not built for relay_release")
        self.run, s, ev = run, run.subs, run.events
        self.S = s["t0"].size
        self.sub = np.tile(np.arange(self.S), 3)
        E = np.concatenate([s["ev_cred"], s["ev_ca"], s["ev_cb"]])
        self.e1, self.e2, self.e3 = E.T
        self.path = np.repeat([0, 1, 1], self.S)                       # 0 credential, 1 content
        self.real = ~s["filler"][self.sub]
        self.ids = run.bundles["ids"]
        self.dev = np.searchsorted(self.ids, s["src"])
        self.k = np.round((s["dep"] - run.bundles["T"][self.dev, 0]) / run.cfg.bundle_s).astype(np.int64)
        self.bundle = _group(self.dev, self.k)                         # per submission
        self.dep = s["dep"]
        self.lag, self.el = lag, el
        ts, ta = ev["t_send"], ev["t_arr"]
        self.t1, self.a1, self.s2, self.a2, self.s3, self.a3 = (x.astype(float) for x in (
            ts[self.e1], ta[self.e1], ts[self.e2], ta[self.e2], ts[self.e3], ta[self.e3]))
        self.z1, self.z2, self.z3 = (ev["size"][e].astype(float) for e in (self.e1, self.e2, self.e3))
        self.n1, self.n2, self.n3 = (ev["dst"][e].astype(np.int64) for e in (self.e1, self.e2, self.e3))

    def _trace(self):
        if self.el is None:
            self.el = GS.EveryLink(self.run, GS.Evidence(self.run), self.lag)
            self.el.fit()
        el = self.el
        k = np.round((el.t - self.run.bundles["T"][el.dev, 0]) / self.run.cfg.bundle_s).astype(np.int64)
        lam = np.zeros(self.run.bundles["T"].shape)
        ok = k < lam.shape[1]
        lam[el.dev[ok], k[ok]] = el.lam[ok]
        own = lam.sum(1) / np.maximum((lam > 0).sum(1), 1)
        j = np.minimum(self.k, lam.shape[1] - 1)
        return lam[self.dev, j][self.sub], own[self.dev][self.sub]

    def _net(self):
        b = self.bundle[self.sub]
        rank, _, first, gap = _within(b, self.t1)
        same = np.bincount(_group(b, self.n1))[_group(b, self.n1)].astype(float)
        return [self.z1, rank, first, gap, same]

    def _first(self):
        b = _group(self.bundle[self.sub], self.n1)                     # this phone's bundle, as this node got it
        rank, n, first, gap = _within(b, self.a1)
        tick = np.floor((self.s2 - self.run.phase[self.n1]) / P.TICK_S)
        g = _group(self.n1, tick, self.n2)
        return [self.z1, self.z2, self.s2 - self.a1, rank, n, first, gap, _near(self.n1, self.a1), np.bincount(g)[g].astype(float)]

    def _own_share(self, own_node, t_own, real):
        """Per packet at its first relay: the real share among that node's own arrivals (in another role) that could belong
        to a submission of the same bundle, by the known law of the delay, and how many there are."""
        d = t_own - self.dep
        h, e = np.histogram(d, bins=np.arange(0, d.max() + 20, 20.0), density=True)
        T = self.dep[self.sub]
        num, den = np.zeros(T.size), np.zeros(T.size)
        for X in range(P.N_NODES):
            m, r = np.nonzero(self.n1 == X)[0], np.nonzero(own_node == X)[0]
            if not m.size or not r.size:
                continue
            r = r[np.argsort(t_own[r])]
            tt, back = np.unique(T[m], return_inverse=True)
            a, b = np.searchsorted(t_own[r], tt), np.searchsorted(t_own[r], tt + e[-1])
            for i in range(tt.size):
                q = r[a[i]:b[i]]
                w = h[np.minimum(((t_own[q] - tt[i]) / 20.0).astype(np.int64), h.size - 1)]
                den[m[back == i]], num[m[back == i]] = w.sum(), (w * real[q]).sum()
        return num / np.maximum(den, 1e-12), den

    def units(self, party):
        """One party's units: X features, label, sub, t (the bundle's time), grp (the phone's bundle, None where the party does
        not see the phone), node, and extra: what it knows about the bundle as a whole."""
        extra = ()
        s, ev, run = self.run.subs, self.run.events, self.run
        b, n = self.bundle[self.sub], np.full(self.sub.size, -1, np.int64)
        sub, real, phone = self.sub, self.real, b
        if party == "network":
            F = self._net()
        elif party == "every_link":
            F = self._net()
            extra = self._trace()
        elif party == "first_relay":
            F, n = self._first(), self.n1
        elif party == "combined":
            F, n = self._first(), self.n1
            # as C it knows which credentials are real only where C can read the filler mark
            extra = (self._own_share(s["C"], s["arr_c"], ~s["filler"]) if run.cfg.filler_linked else ()) + self._own_two()
        elif party == "second_relay":
            g = _group(self.n2, self.n1)                               # what came from the same first relay
            tick = np.floor((self.s3 - run.phase[self.n2]) / P.TICK_S)
            h = _group(self.n2, tick, self.n3)
            every = run.cfg.release_every_s or 3600.0
            wait = np.mod(run.cfg.release_phase_s - self.a2, every)
            F, n, phone = [self.z2, self.z3, self.s3 - self.a2, self.path.astype(float), wait, _near(self.n2, self.a2), _near(g, self.a2),
                           np.bincount(h)[h].astype(float)], self.n2, None
        elif party == "content_server":
            m = self.path == 1
            sub, real, n, phone = sub[m], real[m], self.n3[m], None
            a = self.a3[m]
            every = run.cfg.release_every_s or 3600.0
            F = [self.z3[m], np.mod(a - run.cfg.release_phase_s, every), _near(n, a), _near(_group(n, self.n2[m]), a)]
        elif party == "validator":
            sub, real, phone = np.arange(self.S), ~s["filler"], self.bundle
            n = np.zeros(self.S, np.int64)
            a, r = ev["t_arr"][s["ev_cv1"]].astype(float), ev["t_send"][s["ev_cv2"]].astype(float)
            rank, cnt, first, gap = _within(phone, a)
            g = _group(phone, s["C"])
            F = [ev["size"][s["ev_cv1"]].astype(float), rank, first, gap, a - self.dep, r - a, np.bincount(g)[g].astype(float),
                 _near(n, a), _near(s["C"].astype(np.int64), a)]
        else:
            raise ValueError(party)
        X = np.stack([np.asarray(x, np.float64) for x in F], 1)
        return dict(X=X, label=real.astype(np.int8), sub=sub, t=self.dep[sub], grp=phone, node=n, extra=extra)

    def bundles(self, u, z):
        """The bundles a party saw, one row per phone, bundle and node: features from its units u and their packet scores z;
        real, the captures in the whole bundle."""
        g = _group(u["grp"], u["node"])
        n = np.bincount(g).astype(float)
        first = np.empty(n.size, np.int64)
        first[g] = np.arange(g.size)
        mean = lambda x: np.bincount(g, weights=x) / n                                       # noqa: E731
        X = [mean(z), n] + [mean(u["X"][:, j]) for j in range(u["X"].shape[1])] + [mean(x) for x in u["extra"]]
        total = np.bincount(self.bundle, weights=(~self.run.subs["filler"]).astype(float))
        b = u["grp"][first]
        return dict(X=np.stack(X, 1), real=total[b], t=u["t"][first], bundle=b, node=u["node"][first])

    def _own_two(self):
        """_own_share for the content a node confirmed or dropped as F and as I together."""
        s = self.run.subs
        f, nf = self._own_share(s["F"], s["arr_f"], s["ok_f"])
        i, ni = self._own_share(s["I"], s["arr_i"], s["ok_i"])
        den = nf + ni
        return (f * nf + i * ni) / np.maximum(den, 1e-12), den


# =========================================================================== training and scoring
def interior(run, t):
    """Units of bundles in the part of the run where traffic is steady."""
    return (t >= 3600.0) & (t < run.cfg.warmup_s + run.cfg.measure_s)


def train(cfg, seeds, lag, kind="", parties=PARTIES, views=None):
    """Per party (packet classifier, bundle classifier or None), on labeled runs of this configuration. The first half of the
    seeds trains the packet step, the second half the bundle step, so the second sees packet scores as they are on new
    runs."""
    if len(seeds) < 2:
        raise ValueError("the two steps need separate runs")
    half = (len(seeds) + 1) // 2

    def runs(sds):
        for sd in sds:
            run = plant(S.simulate(cfg, sd), kind, np.random.default_rng([sd, 1]))
            yield sd, run, (views or Views)(run, lag)
    acc = {p: ([], []) for p in parties}
    for sd, run, v in runs(seeds[:half]):
        for p in parties:
            u = v.units(p)
            m = np.nonzero(interior(run, u["t"]))[0]
            if m.size > MAX_TRAIN // half:
                m = np.random.default_rng([sd, 2]).choice(m, MAX_TRAIN // half, replace=False)
            acc[p][0].append(u["X"][m])
            acc[p][1].append(u["label"][m])
    packet = {p: Trees().fit(np.concatenate(x), np.concatenate(y)) for p, (x, y) in acc.items()}
    acc = {p: ([], []) for p in parties if p in SEES_PHONE}
    for sd, run, v in runs(seeds[half:]):
        for p in acc:
            u = v.units(p)
            b = v.bundles(u, packet[p].score(u["X"]))
            m = interior(run, b["t"])
            acc[p][0].append(b["X"][m])
            acc[p][1].append(b["real"][m])
    bundle = {p: Trees(depth=2, l2=50.0, rate=0.1, count=True).fit(np.concatenate(x), np.concatenate(y)) for p, (x, y) in acc.items()}
    return {p: (packet[p], bundle.get(p)) for p in parties}


def concordance(score, label, stratum):
    """Pairs of one real and one filler unit in the same stratum: how many the score orders right (ties one half), and how
    many there are. Their ratio is the area under the ROC curve within strata."""
    right = pairs = 0.0
    for g in np.unique(stratum):
        m = stratum == g
        a, b = score[m & (label == 1)], np.sort(score[m & (label == 0)])
        if a.size and b.size:
            right += 0.5 * (np.searchsorted(b, a, "left") + np.searchsorted(b, a, "right")).sum()
            pairs += a.size * b.size
    return float(right), float(pairs)


def judge(run, views, models):
    """Per party the concordance of the packet and the bundle step, and for named() the bundles with the captures expected in
    each."""
    out, guess = {}, {}
    hour = lambda t: np.floor(t / 3600.0).astype(np.int64)                                   # noqa: E731
    for p, (packet, bundle) in models.items():
        u = views.units(p)
        z = packet.score(u["X"])
        ok = interior(run, u["t"])
        out[p] = dict(packet=concordance(z[ok], u["label"][ok], hour(u["t"][ok])))
        if bundle is not None:
            b = views.bundles(u, z)
            y = bundle.score(b["X"])
            ok = interior(run, b["t"])
            out[p]["bundle"] = concordance(y[ok], (b["real"][ok] > 0).astype(np.int8), hour(b["t"][ok]))
            guess[p] = dict(b, expected=np.exp(y))
    return out, guess


def named(run, views, guess, m):
    """The attacker that uses the classifier: every bundle weighs the captures expected in it. A first relay has that for the
    bundles it got packets of, and the average for the others. Returns scores as gscore.scores does."""
    ev = GS.Evidence(run)
    us, nb = ev.us, int(views.bundle.max()) + 1
    n_id = ev.n_id
    t, dev = np.empty(nb), np.empty(nb, np.int64)
    t[views.bundle], dev[views.bundle] = views.dep, views.dev
    G = GS._exp(m.pdf["g"], us[:, None] - t[None, :])
    out = {"_ev": ev}
    none = np.full(us.size, -1, np.int64)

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
        tr = run.events["t_send"][run.subs["ev_cv2"]]
        w = weights(guess["validator"])[views.bundle]
        L = [np.bincount(views.dev, weights=GS._exp(m.pdf["gV"], u - tr) * w, minlength=n_id) for u in us]
        out["filler_validator"] = (np.log(np.maximum(np.stack(L) if L else np.zeros((0, n_id)), GS.FLOOR)), none)
    return out
