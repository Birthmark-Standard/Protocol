"""Vectorised generator of one run's complete wire trace, real and decoy traffic together.

Output: an event table (one row per message on a link, as a passive observer of every link sees
it: send and arrival times, endpoints, wire size, record type) plus hidden truth columns (leg,
transaction) and a per-transaction truth table used only for scoring.

Random streams. One run seed is split into independent streams: the world (latencies, clock phases,
gatekeeper set, gossip mesh), the real transactions, the decoy transactions, and one stream for
each mechanism that can be removed (departure-bundle grids, board pushes, the registry schedule,
the post-match lottery, the inclusion lottery, the validator's clock, the registry's posting
schedule). Real traffic is therefore
identical, event for event, whatever the decoy volume, and removing a mechanism changes only what
that mechanism does.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import lottery as LT
from . import params as P

EXT = 99                  # every external host (device or decoy source)
VAL = P.N_NODES           # the validator's node id

# leg codes (truth only)
CRED1, CRED2, CRED3, CA1, CA2, CA3, CB1, CB2, CB3 = range(1, 10)
CV1, CV2, GK1, GK2, GK3, REG_F, REG_I, REG_RELAY = range(10, 18)
LEG_NAMES = {CRED1: "Cred-1", CRED2: "Cred-2", CRED3: "Cred-3", CA1: "ContA-1", CA2: "ContA-2", CA3: "ContA-3",
             CB1: "ContB-1", CB2: "ContB-2", CB3: "ContB-3", CV1: "CV-1", CV2: "CV-2", GK1: "GK-1", GK2: "GK-2",
             GK3: "GK-3", REG_F: "Reg-F", REG_I: "Reg-I", REG_RELAY: "Reg relay"}
K_BIRTHMARK = 0
K_PARTIAL = 1            # rule 2 (E6): a partial decoy packet, first hop only; no transaction, no record


class _Events:
    """Column buffers, finalized into one table sorted by send time."""
    COLS = ("t_send", "t_arr", "src", "dst", "size", "rtype", "kind", "leg", "sub", "ext_src", "ext_dst")
    DT = dict(t_send=np.float64, t_arr=np.float64, src=np.int16, dst=np.int16, size=np.int32,
              rtype=np.int16, kind=np.int8, leg=np.int8, sub=np.int32, ext_src=np.int32, ext_dst=np.int32)

    def __init__(self):
        self.parts = {c: [] for c in self.COLS}
        self.n = 0

    def add(self, t_send, t_arr, src, dst, size, rtype, kind, leg=0, sub=-1, ext_src=-1, ext_dst=-1):
        t_send = np.asarray(t_send, dtype=float)
        n = t_send.shape[0]
        if n == 0:
            return np.zeros(0, dtype=np.int64)
        vals = dict(t_send=t_send, t_arr=t_arr, src=src, dst=dst, size=size, rtype=rtype, kind=kind,
                    leg=leg, sub=sub, ext_src=ext_src, ext_dst=ext_dst)
        for c in self.COLS:
            self.parts[c].append(np.broadcast_to(np.asarray(vals[c]), (n,)).astype(self.DT[c]))
        ids = np.arange(self.n, self.n + n)
        self.n += n
        return ids

    def finalize(self):
        """The table and each row's place in it. The buffers are freed on the way, one column at a time: the largest runs would
        not fit in 16 GB otherwise."""
        cols = {c: np.concatenate(self.parts.pop(c)) for c in self.COLS}
        order = np.argsort(cols["t_send"], kind="stable")
        rank = np.empty_like(order)
        rank[order] = np.arange(order.shape[0])
        for c in self.COLS:
            cols[c] = cols[c][order]
        return cols, rank


@dataclass
class Run:
    cfg: P.Config
    events: dict
    subs: dict              # per-transaction truth; ev_* are row indices into events
    phase: np.ndarray       # node clock phases
    gk_phase: np.ndarray    # gatekeeper hold-clock phases (per node; used for the active three)
    gk_set: np.ndarray
    horizon: float
    bundle_phase: np.ndarray = None
    push_phase: np.ndarray = None
    reg_phase: float = 0.0
    post_phase: float = 0.0
    addresses: dict = None  # under the address layer: each identity's pool of addresses (truth only)
    population: dict = None  # under the joint W1 and W2 draw: each identity's multiplier and session status (truth only)
    partial_fwd: np.ndarray = None  # partial_drop "later": (first-hop event, forwarded event) rows of the partial packets
    bundles: dict = None    # under the fixed bundle: every identity's bundles (see _bundle; truth only)
    queues: dict = None     # delay_drain_s: per second relay and daily mark, the queue and its release (see _drain)
    clock0: float = 0.0     # the clock time of time zero (s after 00:00)


class World:
    def __init__(self, cfg: P.Config, seed: int):
        self.cfg = cfg
        self.seed = seed
        ss = np.random.SeedSequence(seed)
        streams = ss.spawn(15)
        # streams 4, 5, 8 and 11 are reserved and unused here; stream 13 draws the relays when
        # overlap is on, so every other draw is the same with overlap on or off; stream 14 draws the
        # registry's posting-schedule phase
        (self.rng_world, self.rng_real, self.rng_decoy, _, _, rng_bundle, rng_push,
         _, rng_reg, self.rng_post, _, self.rng_incl, rng_v, self.rng_relays,
         rng_regpost) = (np.random.default_rng(s) for s in streams)
        # the validator's hold-clock phase
        self.v_phase = float(rng_v.uniform(0, P.TICK_S))
        # each gatekeeper's departure-bundle grid phase
        self.bundle_phase = rng_bundle.uniform(0, P.BUNDLE_S, P.N_NODES)
        # each match board's push schedule phase
        self.push_phase = rng_push.uniform(0, P.BOARD_PUSH_S, P.N_NODES)
        # the registry-level bundle schedule: one phase shared by every content server
        self.reg_phase = float(rng_reg.uniform(0, max(cfg.reg_bundle_s, 1.0)))
        # the registry's own posting schedule, on an independent phase
        self.post_phase = float(rng_regpost.uniform(0, max(cfg.reg_post_s, 1.0)))
        # streams for the C3 to C5 options, spawned after the fifteen above so those are unchanged: the
        # workloads, the edit chains, and the active attacks with their resubmissions
        self.rng_work, self.rng_edit, self.rng_mark, self.rng_val = (np.random.default_rng(s) for s in ss.spawn(4))
        # streams for the device decoy mechanism (E6), spawned after the others so those are unchanged: rule 1's hourly
        # decoys and rule 2's partial packets
        self.rng_rule1, self.rng_partial = (np.random.default_rng(s) for s in ss.spawn(2))
        # the F series (FPLAN.md), spawned after every other stream so those are unchanged: the forwarding of partial
        # packets under partial_drop "later"
        self.rng_pfwd = np.random.default_rng(ss.spawn(1)[0])
        self.partial_fwd = None
        self.bundles, self.delayed, self.long, self.queues = {}, {}, {}, []
        # the clock time of time zero (s after 00:00): a whole hour drawn per run under clock_random_start, else 0
        self.clock0 = 3600.0 * int(np.random.default_rng([int(seed), 0xC10C]).integers(0, 24)) if cfg.clock_random_start else 0.0
        if cfg.post_phase_zero:                  # batches on the clock's hours (time zero is 00:00); the draw is still taken
            self.post_phase = 0.0
        self.addresses = _assign_addresses(cfg, seed) if cfg.address_layer else None
        self.lat_tab = {}
        self.served = {}
        self.vkey = {}
        if cfg.n_validators > 1:
            # further validators: their latencies to the nodes and their hold-clock phases (the first is C2's)
            rv = self.rng_val
            self.vlat = rv.uniform(*P.LAT_INT_MS, size=(cfg.n_validators, P.N_NODES)) / 1000
            self.vphase = np.r_[0.0, rv.uniform(0, P.TICK_S, cfg.n_validators - 1)]
        r = self.rng_world
        n_int = P.N_NODES + P.N_VALIDATORS
        base = r.uniform(*P.LAT_INT_MS, size=(n_int, n_int)) / 1000
        self.lat_int = (base + base.T) / 2
        self.phase = r.uniform(0, P.TICK_S, P.N_NODES)
        self.gk_phase = r.uniform(0, P.TICK_S, P.N_NODES)
        self.gk_set = np.sort(r.permutation(P.N_NODES)[:P.N_GATEKEEPERS])
        self.mesh = _mesh(r)
        self.gossip_seed = int(r.integers(0, 2 ** 62))
        self.ev = _Events()

    def size(self, rng, cls, n):
        """Wire size of a transit leg: a target drawn uniformly from its padding class, plus the
        TLS 1.3 record overhead."""
        lo, hi = P.PAD_GK if cls == "GK" else (P.PAD_MIN, P.PAD_MAX)
        return rng.integers(lo, hi + 1, n) + P.TLS13_OVERHEAD


def _mesh(rng):
    """6-regular gossip mesh: circulant i +- 1, 2, 3 over a random node ordering."""
    order = rng.permutation(P.N_NODES)
    pos = np.empty_like(order)
    pos[order] = np.arange(P.N_NODES)
    half = P.GOSSIP_MESH_D // 2
    return {v: [int(order[(pos[v] + k) % P.N_NODES]) for k in list(range(1, half + 1)) + list(range(-half, 0))]
            for v in range(P.N_NODES)}


# --------------------------------------------------------------------------- transactions
def _roles(r, S, gk_set, n_nodes=P.N_NODES, rng_relays=None):
    """The nodes of each transaction's three paths: credential A -> B -> C, content D -> E -> F and
    G -> H -> I. C, F and I are three distinct nodes, never in the active gatekeeper set.

    By default every role is a distinct node: the relays are six distinct nodes drawn from the
    nodes other than C, F and I, so the three paths share no node, a first hop is never C, F or I,
    and a gatekeeper may relay.

    With rng_relays (permitted overlap) the relays are drawn under the routing design's guarantees
    only, in order, each uniform over the nodes its constraints allow: A, D and G pairwise distinct
    and each different from its own path's destination; then B, E and H, each different from its
    own path's first relay and destination. Every other coincidence is allowed. C, F and I are the
    same as by default, and the default draws are still taken, so every later draw is unchanged."""
    N = n_nodes
    pool = np.setdiff1d(np.arange(N), gk_set)
    cfi = pool[np.argsort(r.random((S, pool.size)), axis=1)[:, :3]]
    x = r.random((S, N))
    idx = np.arange(S)[:, None]
    x[idx, cfi] = 2.0
    rest = np.argsort(x, axis=1)[:, :6]
    C, F, I = cfi.T
    if rng_relays is None:
        A, B, D, E, G, H = rest.T
        return C, F, I, A, B, D, E, G, H
    rows = np.arange(S)

    def pick(*excluded):
        u = rng_relays.random((S, N))
        for e in excluded:
            u[rows, e] = 2.0
        return np.argmin(u, axis=1)
    A = pick(C)
    D = pick(F, A)
    G = pick(I, A, D)
    B = pick(A, C)
    E = pick(D, F)
    H = pick(G, I)
    return C, F, I, A, B, D, E, G, H


PATHS = (("A", "B", "C"), ("D", "E", "F"), ("G", "H", "I"))
CROSS_PAIRS = tuple((a, b) for i, p in enumerate(PATHS) for q in PATHS[i + 1:] for a in p for b in q)


def cross_path_overlap(roles):
    """True where some node holds roles on two different paths of the same transaction."""
    out = np.zeros(np.asarray(roles["A"]).shape, bool)
    for a, b in CROSS_PAIRS:
        out |= roles[a] == roles[b]
    return out


def _chain(w, r, t0, src_id, lat_src, first, second, dest, legs, sub, device_mean, d_access=None, d_first=None, release=None):
    """Device (or decoy source) -> addressed hop -> random hop -> destination. The device holds on a
    fresh clock phase for this channel with its own mean; each relay hop holds on its node clock, with
    the mean of its hop position (first or second). Nothing here depends on the path: a relay cannot
    tell a credential packet from a content packet. release, if given, is the time before which the second relay does
    not start its hold (the mark in the layer that relay reads). With relay_release there is no mark: the second relay holds
    each packet to the first release time at or after its arrival (release_time), on every path alike."""
    n = t0.shape[0]
    dep = LT.hold(r, t0, None, device_mean) + _proc(r, n)
    arr = dep + lat_src[np.arange(n), first] + _jit(r, n)
    if d_access is not None:                     # an access-network mark: the packet reaches the first relay late
        arr = arr + d_access
    ids = [w.ev.add(dep, arr, EXT, first, w.size(r, "relay", n), P.RT_APPDATA, K_BIRTHMARK, legs[0], sub,
                    ext_src=src_id)]
    arrs = [arr]
    cur = first
    for hop, (nxt, leg, mean) in enumerate(((second, legs[1], w.cfg.relay1_mean), (dest, legs[2], w.cfg.relay2_mean))):
        ready = np.maximum(arr, release) if (hop == 1 and release is not None) else arr
        if hop == 1 and w.cfg.relay_release:
            ready = release_time(w.cfg, arr)
        rel = LT.hold(r, ready, w.phase[cur], mean) + _proc(r, n)
        if hop == 0 and d_first is not None:     # a first-relay mark: the relay holds the packet longer
            rel = rel + d_first
        arr = rel + w.lat_int[cur, nxt] + _jit(r, n)
        ids.append(w.ev.add(rel, arr, cur, nxt, w.size(r, "relay", n), P.RT_APPDATA, K_BIRTHMARK, leg, sub))
        arrs.append(arr)
        cur = nxt
    return arrs, np.stack(ids, 1)


def _chains_marked(w, r, out0, wire, lat, roles, sub, means, mark, kind, decoy):
    """mark_all: the three paths of every submission together. The first relays hold as in _chain. Every second relay, on every
    path alike, holds a packet to its mark and then applies its own hold. A packet that comes after its mark goes on at once.
    delay_drain_s: the packets of the delay setting (kind) that wait at a relay when their mark comes leave in batches (_drain).
    release_drain_s: all packets do. Returns ((arrivals at C, F and I), (their events))."""
    cfg, n = w.cfg, out0.shape[0]
    legs = ((CRED1, CRED2, CRED3), (CA1, CA2, CA3), (CB1, CB2, CB3))
    ids, at2 = np.empty((3, n, 3), np.int64), np.empty((3, n))
    for i, (first, second, _) in enumerate(roles):
        dep = LT.hold(r, out0, None, means[i]) + _proc(r, n)
        arr = dep + lat[np.arange(n), first] + _jit(r, n)
        ids[i, :, 0] = w.ev.add(dep, arr, EXT, first, w.size(r, "relay", n), P.RT_APPDATA, K_BIRTHMARK, legs[i][0], sub, ext_src=wire)
        rel = LT.hold(r, arr, w.phase[first], cfg.relay1_mean) + _proc(r, n)
        at2[i] = rel + w.lat_int[first, second] + _jit(r, n)
        ids[i, :, 1] = w.ev.add(rel, at2[i], first, second, w.size(r, "relay", n), P.RT_APPDATA, K_BIRTHMARK, legs[i][1], sub)
    ready = at2 if mark is None else np.maximum(at2, mark[None, :])
    if mark is not None and kind is not None and cfg.delay_drain_s > 0 and (kind.any() or cfg.release_drain_s > 0):
        relay = np.stack([x[1] for x in roles])
        q = np.broadcast_to(kind | (cfg.release_drain_s > 0), at2.shape) & (at2 <= mark[None, :])
        rg = np.random.default_rng([int(w.seed), 0xD7A1, int(decoy)])
        t, tab = _drain(rg, relay[q], np.broadcast_to(mark, at2.shape)[q], cfg.delay_drain_s, cfg.delay_batch_s)
        ready = ready.copy()
        ready[q] = t
        w.queues.append(tab)
    arrs = []
    for i, (_, second, dest) in enumerate(roles):
        rel = LT.hold(r, ready[i], w.phase[second], cfg.relay2_mean)
        if kind is not None and cfg.delay_hold_mean >= 0:
            rel = np.where(kind, LT.hold(r, ready[i], w.phase[second], cfg.delay_hold_mean), rel)
        rel = rel + _proc(r, n)
        arr = rel + w.lat_int[second, dest] + _jit(r, n)
        ids[i, :, 2] = w.ev.add(rel, arr, second, dest, w.size(r, "relay", n), P.RT_APPDATA, K_BIRTHMARK, legs[i][2], sub)
        arrs.append(arr)
    return arrs, ids


def _drain(rng, relay, mark, drain_s, batch_s):
    """The daily release of the delay setting. Every second relay sends the packets that wait for one mark in batches, the first
    at the mark and one every batch_s, in random order. The batch size is the smallest that empties the queue within drain_s.
    Returns when each packet leaves its queue (before its own hold), and a table: per relay and mark the queue, the batch
    size and the time of the last batch."""
    _, g, n = np.unique(np.round(mark).astype(np.int64) * P.N_NODES + relay, return_inverse=True, return_counts=True)
    size = np.ceil(n / int(round(drain_s / batch_s))).astype(np.int64)
    o = np.lexsort((rng.random(g.size), g))
    rank = np.empty(g.size, np.int64)
    rank[o] = np.arange(g.size) - np.r_[0, np.cumsum(n)[:-1]][g[o]]
    t = mark + batch_s * (rank // size[g])
    one = np.empty(n.size, np.int64)
    one[g] = np.arange(g.size)
    return t, dict(relay=relay[one].astype(np.int64), mark=mark[one], queue=n, batch=size, last=mark[one] + batch_s * ((n - 1) // size))


def mark_time(cfg, clock0, t, delayed):
    """The mark a device writes for a submission that leaves at t: the first at least release_lead_s ahead, on the ordinary
    marks, or on those of the delay setting where delayed. -inf where that kind has no marks."""
    t, delayed = np.asarray(t, float), np.asarray(delayed, bool)
    every = np.where(delayed, float(cfg.delay_every_s), float(cfg.release_every_s))
    ordinary = cfg.release_phase_s - (clock0 if cfg.release_drain_s > 0 else 0.0)
    phase = np.where(delayed & (cfg.delay_phase_s >= 0), cfg.delay_phase_s - clock0, ordinary)
    e = np.where(every > 0, every, 1.0)
    return np.where(every > 0, phase + e * np.ceil((t + cfg.release_lead_s - phase) / e), -np.inf)


def mark_read(run, role):
    """The marks that the node in one role of a submission reads, per submission; None where it reads none. The device writes
    the mark into the layers of the first and the second relay, and the second relay removes it: C, F, I, the validator and
    the gatekeepers never get one (mark_all)."""
    if not run.cfg.mark_all or role not in ("A", "B", "D", "E", "G", "H"):
        return None
    return run.subs.get("release")


def release_time(cfg, t):
    """relay_release: the first time at or after t on the second relays' release clock."""
    return cfg.release_phase_s + cfg.release_every_s * np.ceil((t - cfg.release_phase_s) / cfg.release_every_s)


def _jit(r, n):
    return r.exponential(P.JITTER_MS / 1000, n)


def _proc(r, n):
    return r.uniform(*P.PROC_MS, n) / 1000


def _pushed(w, posts, node):
    """When a content server learns of quorum. Each board pushes every match posted since its
    last push to every content server on its own schedule; the server learns of quorum when the
    second of the three boards' pushes carrying the match reaches it. The server never queries a
    board itself. Pushes go to every server on a fixed schedule whatever they carry, and are
    internal to the board layer, so they are not on the observed wire."""
    known = np.empty_like(posts)
    for j in range(posts.shape[1]):
        g = int(w.gk_set[j])
        ph = w.push_phase[g]
        push = posts[:, j] if w.cfg.grid_off else ph + P.BOARD_PUSH_S * np.ceil((posts[:, j] - ph) / P.BOARD_PUSH_S)
        known[:, j] = push + w.lat_int[g, node]
    return np.sort(known, axis=1)[:, 1]


_SESSION_LEN = np.mean(P.SESSION_MIN) * 60
SESSION_BOOST = 1.0 + (P.SESSION_MULT - 1) * _SESSION_LEN * P.SESSION_PER_S   # mean rate multiple of a session identity


def _joint_draw(w, sessions):
    """The multipliers and session status of every identity under W1 and W2, on their own random stream: real devices
    and decoys alike draw a lognormal multiplier (spread W_SIGMA, mean 1) and, under W2, sessions with probability
    SESSION_SHARE. One scaling constant serves every identity: the mean of multiplier x session boost over all."""
    if getattr(w, "joint", None) is None:
        cfg = w.cfg
        n_r = max(cfg.real_devices, 1) if cfg.real_rate > 0 else 0
        n_d = cfg.decoy_sources
        rg = np.random.default_rng([int(w.seed), 0x5151])
        m = np.exp(rg.normal(-P.W_SIGMA ** 2 / 2, P.W_SIGMA, n_r + n_d))
        sess = (rg.random(n_r + n_d) < P.SESSION_SHARE) if sessions else np.zeros(n_r + n_d, bool)
        C = float(np.mean(m * np.where(sess, SESSION_BOOST, 1.0)))
        w.joint = dict(real=(m[:n_r], sess[:n_r]), decoy=(m[n_r:], sess[n_r:]), C=C)
    return w.joint


def _workload(w, rate, n_src, decoy, kind, joint=False):
    """Capture times and sources under W1 or W2 (rng_work for arrivals): each identity a Poisson process at its own
    rate, a lognormal factor of the device rate; under W2 a share of identities also has sessions at SESSION_MULT
    times its rate.

    joint (W1, W2): every identity, real or decoy, draws its multiplier and sessions alike (_joint_draw), with one
    scaling constant over all identities. Otherwise (W1mis, W2mis, and the real devices of Wmis): each population is
    scaled to its own total rate, and a single real device (R = 1) keeps the cell's rate under W1 and always has
    sessions under W2."""
    rg, H, n = w.rng_work, w.cfg.horizon_s, max(n_src, 1)
    if rate <= 0:
        return np.zeros(0), np.zeros(0, np.int64)
    boost = SESSION_BOOST
    own_law = not (decoy and w.cfg.filler_workload)          # fillers on a law of their own take no daily factor
    amp = w.cfg.diurnal_amp if (joint and own_law) else 0.0
    if joint:
        need = kind == "W2" or (bool(w.cfg.filler_workload) and "W2" in (w.cfg.workload, w.cfg.filler_workload))
        m, sess = _joint_draw(w, need)["decoy" if decoy else "real"]
        if kind != "W2":                         # a W1 identity has no sessions, whatever the joint draw holds
            sess = np.zeros_like(sess)
        base = rate / n * m / w.joint["C"]                                  # each identity's rate between sessions
        if amp > 0:                                    # the daily factor (FPLAN.md B5): draw at the peak, thin below
            base = base * (1.0 + amp)
    else:
        m = np.exp(rg.normal(-P.W_SIGMA ** 2 / 2, P.W_SIGMA, n))
        m = np.ones(n) if n == 1 else m / m.mean()
        sess = np.zeros(n, bool)
        if kind == "W2":
            sess = np.ones(n, bool) if (n == 1 and not decoy) else rg.random(n) < P.SESSION_SHARE
        base = rate * m / np.sum(m * np.where(sess, boost, 1.0))          # each identity's rate between sessions
    ts, ss = [], []
    for i in range(n):
        k = rg.poisson(base[i] * H)
        ts.append(rg.uniform(0, H, k))
        ss.append(np.full(k, i))
        if sess[i]:
            lead = 2 * P.SESSION_MIN[1] * 60
            for st in rg.uniform(-lead, H, rg.poisson(P.SESSION_PER_S * (H + lead))):
                ln = rg.uniform(*P.SESSION_MIN) * 60
                a, b = max(st, 0.0), min(st + ln, H)
                if b > a:
                    k = rg.poisson(base[i] * (P.SESSION_MULT - 1) * (b - a))
                    ts.append(rg.uniform(a, b, k))
                    ss.append(np.full(k, i))
    t0, src = np.concatenate(ts), np.concatenate(ss).astype(np.int64)
    if amp > 0:
        t0, src = _thin_diurnal(w, t0, src, amp, decoy)
    o = np.argsort(t0, kind="stable")
    return t0[o], src[o]


def _thin_diurnal(w, t0, src, amp, decoy):
    """The W3 daily factor on top of the joint law (FPLAN.md B5): every identity's process was drawn at its rate times
    1 + amp; each time is kept with probability (1 + amp cos(2 pi (t - peak) / day)) / (1 + amp), on a stream of its
    own, so the daily mean of every identity's rate is its joint-law rate. Times are thinned in their drawn order."""
    rg = np.random.default_rng([int(w.seed), 0xD1A3, int(decoy)])
    keep = rg.random(t0.size) < (1.0 + amp * np.cos(2 * np.pi * (t0 + w.clock0 - P.DIURNAL_PEAK_S) / P.DAY_S)) / (1.0 + amp)
    return t0[keep], src[keep]


def _assign_addresses(cfg, seed):
    """The address layer (E2 to E5), on its own random stream: each identity's pool of addresses. For each of the
    addr_pool slots, every identity with a pool that large is placed at random in a group of addr_share identities, and
    each group is one address, so real devices share addresses with decoys. A group without a real device is split
    again into groups of the decoys' own size (addr_share_decoy; -1: addr_share). Decoys have addr_pool_decoy slots
    (-1: addr_pool). Returns {"pool": {identity: array of addresses}, "rng": the stream for later draws}."""
    rng = np.random.default_rng([int(seed), 0xADD])
    nr, nd = cfg.real_devices, cfg.decoy_sources
    share_d = cfg.addr_share if cfg.addr_share_decoy < 0 else cfg.addr_share_decoy
    pool_r = cfg.addr_pool
    pool_d = cfg.addr_pool if cfg.addr_pool_decoy < 0 else cfg.addr_pool_decoy
    ids = np.r_[np.arange(nr), 100_000 + np.arange(nd)].astype(np.int64)
    size = np.where(ids < 100_000, pool_r, pool_d)
    pools = {int(i): [] for i in ids}
    nxt = P.ADDR_OFFSET
    for slot in range(max(pool_r, pool_d)):
        part = rng.permutation(ids[size > slot])
        groups = [part[k:k + cfg.addr_share] for k in range(0, part.size, cfg.addr_share)]
        real_g = [g for g in groups if (g < 100_000).any()]
        rest = rng.permutation(np.concatenate([g for g in groups if not (g < 100_000).any()] or [np.zeros(0, np.int64)]))
        groups = real_g + [rest[k:k + share_d] for k in range(0, rest.size, share_d)]
        for g in groups:
            for i in g:
                pools[int(i)].append(nxt)
            nxt += 1
    return dict(pool={i: np.array(v, np.int64) for i, v in pools.items()}, rng=rng)


def _capture_addresses(w, t0, src):
    """The address each capture's three packets leave from: per_record, drawn uniformly from the identity's pool for
    every capture; sticky, the identity stays on one address for a geometric number of captures (mean addr_stay), then
    moves to another address of its pool."""
    cfg, A = w.cfg, w.addresses
    rng, out = A["rng"], np.empty(src.size, np.int64)
    for i in np.unique(src):
        rows = np.nonzero(src == i)[0]
        rows = rows[np.argsort(t0[rows], kind="stable")]
        pool = A["pool"][int(i)]
        if pool.size == 1:
            out[rows] = pool[0]
        elif cfg.addr_mode == "per_record":
            out[rows] = pool[rng.integers(0, pool.size, rows.size)]
        elif cfg.addr_mode == "sticky":
            cur, k = int(rng.integers(0, pool.size)), 0
            while k < rows.size:
                stay = int(rng.geometric(1.0 / cfg.addr_stay))
                out[rows[k:k + stay]] = pool[cur]
                k += stay
                cur = (cur + 1 + int(rng.integers(0, pool.size - 1))) % pool.size
        else:
            raise ValueError(cfg.addr_mode)
    return out


def _diurnal(w, rate, n_src):
    """W3 (rng_work): each identity a Poisson process at the device rate times 1 + DIURNAL_AMP cos(2 pi (t - peak) / day),
    drawn by thinning a process at the peak rate. The population's mean rate is kept."""
    rg, H, n = w.rng_work, w.cfg.horizon_s, max(n_src, 1)
    if rate <= 0:
        return np.zeros(0), np.zeros(0, np.int64)
    top = 1.0 + P.DIURNAL_AMP
    t = np.sort(rg.uniform(0, H, rg.poisson(rate * top * H)))
    tc = t + w.clock0 if w.cfg.clock_random_start else t
    keep = rg.random(t.size) < (1.0 + P.DIURNAL_AMP * np.cos(2 * np.pi * (tc - P.DIURNAL_PEAK_S) / P.DAY_S)) / top
    t = t[keep]
    return t, rg.integers(0, n, t.size).astype(np.int64)


def _outages(w, n, decoy):
    """The offset of each identity's bundles, and its outages under offline_share: for each identity a list of (start, end), in order.
    An identity's share of time offline is exponential around offline_share, at most 0.9, and an outage lasts offline_mean_s on
    average. The draws come from a stream of their own, so an identity has the same outages in every arm with the same seed, horizon
    and number of identities. Returns (stream, offsets, outages); the bundle goes on drawing from the stream."""
    cfg, H = w.cfg, w.cfg.horizon_s
    rg = np.random.default_rng([int(w.seed), 0xB0D, int(decoy)])
    ph, out = rg.uniform(0, cfg.bundle_s, n), [[] for _ in range(n)]
    if cfg.offline_share > 0:
        share = np.minimum(cfg.offline_share * rg.exponential(1.0, n), 0.9)
        for i in range(n):
            mean_on = cfg.offline_mean_s * (1 - share[i]) / max(share[i], 1e-9)
            x, down = 0.0, rg.random() < share[i]
            while x < H:
                e = x + rg.exponential(cfg.offline_mean_s if down else mean_on)
                if down:
                    out[i].append((x, e))
                x, down = e, not down
    return rg, ph, out


def _after_outage(w, t0, src, n_src, decoy):
    """Outages without the bundle: when each capture starts on its way. One taken during an outage starts when the outage ends, any
    other at once. Then the device's own holds follow, as they do without outages. As with the bundle, a capture that is still
    waiting at the horizon has no row. Returns (t0, start, src)."""
    dep = t0.copy()
    for i, x in enumerate(_outages(w, max(n_src, 1), decoy)[2] if n_src > 0 else []):
        if x:
            a, q = np.array(x), np.nonzero(src == i)[0]
            j = np.searchsorted(a[:, 0], t0[q], "right") - 1
            off = (j >= 0) & (t0[q] < a[np.maximum(j, 0), 1])
            dep[q[off]] = a[j[off], 1]
    m = dep < w.cfg.horizon_s
    return t0[m], dep[m], src[m]


def _bundle(w, t0, src, n_src, decoy):
    """The fixed bundle (GPLAN.md). Every identity sends one bundle of bundle_slots submissions every bundle_s, from a
    random offset of its own. A capture waits for the identity's next bundle, first in, first out, at most bundle_slots in
    each; the empty places are filler submissions. offline_share: an identity sends nothing during an outage, and what
    waits goes in the first bundles after it. bundle_skip: each bundle without a capture is left out with this chance.

    Drawn on a stream of its own, so the captures are the same with and without the bundle. Returns (t0, dep, src, filler,
    table): the captures in their order, then the filler; dep, when each submission leaves; table, every identity's bundle
    times, which were sent, and the captures in each. Nothing leaves after the horizon: captures still waiting then are not
    sent and have no row, because a bundle without its filler would give its phone away. The table counts them (waiting),
    and every capture (captures)."""
    cfg, H, n = w.cfg, w.cfg.horizon_s, max(n_src, 1)
    if n_src <= 0:
        z = np.zeros((0, 0))
        return t0, t0.copy(), src, np.zeros(t0.size, bool), dict(T=z, sent=z.astype(bool), real=z.astype(np.int64),
                                                                                     captures=np.zeros(0, np.int64), waiting=np.zeros(0, np.int64),
                                                                                     late=np.zeros(0, np.int64), kind=np.zeros(t0.size, bool))
    rg, ph, down = _outages(w, n, decoy)
    step, cap = cfg.bundle_s, int(cfg.bundle_slots)
    split = int(cfg.delay_slots)                 # the places for captures of devices with the delay setting on
    if split:
        on = _setting(w, n, decoy)
        caps = np.where(on, split, cap - split)
    K = int(np.ceil(H / step))
    T = ph[:, None] + step * np.arange(K)[None, :]
    inside = T < H
    up = np.ones((n, K), bool)
    for i in range(n):
        for x, e in down[i]:
            up[i, (T[i] >= x) & (T[i] < e)] = False
    k_of = np.empty(t0.size, np.int64)
    by = np.lexsort((t0, src))
    st = np.searchsorted(src[by], np.arange(n + 1))
    first = np.floor((t0 - ph[src]) / step).astype(np.int64) + 1             # the first bundle after the capture
    for i in range(n):
        q = by[st[i]:st[i + 1]]
        if q.size == 0:
            continue
        if split:
            cap = int(caps[i])
        nxt = np.append(np.where(up[i], np.arange(K), K), K)                 # the next bundle that is sent, at or after k
        nxt = np.minimum.accumulate(nxt[::-1])[::-1]
        cur, used = -1, 0
        for j in q:
            f = max(int(first[j]), 0)
            f = int(nxt[f]) if f < K else f
            if f > cur:
                cur, used = f, 0
            elif used >= cap:
                cur, used = cur + 1, 0
                cur = int(nxt[cur]) if cur < K else cur
            used += 1
            k_of[j] = cur
    dep = ph[src] + step * k_of
    real = np.zeros((n, K), np.int64)
    m = dep < H
    captures, waiting = np.bincount(src, minlength=n), np.bincount(src[~m], minlength=n)
    scored = (t0 >= cfg.warmup_s) & (t0 < cfg.warmup_s + cfg.measure_s)
    late = np.bincount(src[~m & scored], minlength=n)
    t0, dep, src, k_of = t0[m], dep[m], src[m], k_of[m]
    np.add.at(real, (src, k_of), 1)
    sent = up & inside
    if cfg.bundle_skip > 0:
        sent &= (real > 0) | (rg.random((n, K)) >= cfg.bundle_skip)
    tab = dict(T=T, sent=sent, real=real, captures=captures, waiting=waiting, late=late)
    if split:
        tab["kind"], cap = on[src], int(cfg.bundle_slots)
    if not cfg.bundle_fill:
        return t0, dep, src, np.zeros(t0.size, bool), tab
    i, k = np.nonzero(sent & (real < cap))
    r = cap - real[i, k]
    tf = np.repeat(T[i, k], r)
    if split:                                    # the filler makes every bundle up to the same number of each kind
        late = np.repeat(split - np.where(on[i], real[i, k], 0), r)
        tab["kind"] = np.r_[tab["kind"], np.arange(tf.size) - np.repeat(np.cumsum(r) - r, r) < late]
    return (np.r_[t0, tf], np.r_[dep, tf], np.r_[src, np.repeat(i, r)].astype(np.int64),
            np.r_[np.zeros(t0.size, bool), np.ones(tf.size, bool)], tab)


def _setting(w, n_src, decoy):
    """The identities with the delay setting on. The same draw wherever it is asked for."""
    return np.random.default_rng([int(w.seed), 0xDE1A, int(decoy)]).random(max(n_src, 1)) < w.cfg.delay_share


def _release_marks(w, dep, src, n_src, decoy):
    """The release mark of each submission (release_every_s, and delay_every_s for the identities with the delay setting):
    the first mark at least release_lead_s after the submission left; -inf where there is none. None without marks."""
    cfg = w.cfg
    if cfg.relay_release or (cfg.release_every_s <= 0 and cfg.delay_share <= 0):
        return None
    if cfg.delay_slots > 0:
        w.delayed[bool(decoy)] = _setting(w, n_src, decoy)
        return mark_time(cfg, w.clock0, dep, w.bundles[bool(decoy)]["kind"])
    every = np.full(dep.size, float(cfg.release_every_s))
    if cfg.delay_share > 0:
        rg = np.random.default_rng([int(w.seed), 0xDE1A, int(decoy)])
        on = rg.random(max(n_src, 1)) < cfg.delay_share
        w.delayed[bool(decoy)] = on
        every = np.where(on[src], float(cfg.delay_every_s), every)
        if cfg.delay_long_miss >= 0 and bool(decoy) in w.bundles:
            b = w.bundles[bool(decoy)]
            missed = 1.0 - b["sent"].sum(1) / np.maximum((b["T"] < cfg.horizon_s).sum(1), 1)
            w.long[bool(decoy)] = far = on[:missed.size] & (missed > cfg.delay_long_miss)
            every = np.where(far[src], 2.0 * cfg.delay_every_s, every)
    e = np.where(every > 0, every, 1.0)
    mark = cfg.release_phase_s + e * np.ceil((dep + cfg.release_lead_s - cfg.release_phase_s) / e)
    return np.where(every > 0, mark, -np.inf)


def gen_transactions(w: World, r, rate, n_src, src0, sub0, decoy: bool, t0=None, src=None, lat=None, gen=0):
    """One stream of transactions (real devices, or the decoy infrastructure's identities) up to
    the horizon. Both streams run the same code; the decoy flag is truth only. t0, src and lat (one row
    of first-hop latencies per transaction) are given for edits and resubmissions."""
    cfg, H = w.cfg, w.cfg.horizon_s
    dep0 = filler = None                         # under the fixed bundle: when each submission leaves, and which are filler
    if t0 is None:
        kind = "W0" if (cfg.workload == "Wmis" and decoy) else ("W2" if cfg.workload == "Wmis" else cfg.workload)
        if cfg.workload == "W3mis":
            kind = "W0" if decoy else "W3"
        joint = cfg.workload in ("W1", "W2")
        if cfg.workload in ("W1mis", "W2mis"):
            kind = cfg.workload[:2]
        if decoy and cfg.filler_workload:        # the fillers on their own law (FPLAN.md B6)
            kind = cfg.filler_workload
            joint = kind in ("W1", "W2") and cfg.workload in ("W1", "W2")
        if kind == "W3":
            t0, src = _diurnal(w, rate, n_src)
            src = src0 + src
            S = t0.shape[0]
        elif kind == "W0":
            S = int(r.poisson(rate * H)) if rate > 0 else 0
            t0 = np.sort(r.uniform(0, H, S))
            src = src0 + r.integers(0, max(n_src, 1), S)
        else:
            t0, src = _workload(w, rate, n_src, decoy, kind, joint)
            src = src0 + src
            S = t0.shape[0]
        if cfg.bundle_slots > 0:
            t0, dep0, k_src, filler, w.bundles[bool(decoy)] = _bundle(w, t0, src - src0, n_src, decoy)
            src, S = src0 + k_src, t0.shape[0]
        elif cfg.offline_share > 0:
            t0, dep0, k_src = _after_outage(w, t0, src - src0, n_src, decoy)
            src, S = src0 + k_src, t0.shape[0]
        lat_src = r.uniform(*P.LAT_EXT_MS, size=(max(n_src, 1), P.N_NODES)) / 1000
        w.lat_tab[src0] = lat_src
        lat = lat_src[src - src0]
    else:
        S = t0.shape[0]
    sub = sub0 + np.arange(S)
    C, F, I, A, B, D, E, G, Hh = _roles(r, S, w.gk_set, rng_relays=w.rng_relays if cfg.overlap else None)

    mk = _marks(w, S, src, decoy, gen)
    wire = src if w.addresses is None else _capture_addresses(w, t0, src)    # the source address on the wire
    out0 = t0 if dep0 is None else dep0
    mark = _release_marks(w, out0, src - src0, n_src, decoy) if gen == 0 else None
    dev_i = cfg.dev_content_mean if cfg.dev_content_i_mean < 0 else cfg.dev_content_i_mean
    if cfg.mark_all:
        kind = w.bundles[bool(decoy)].get("kind") if cfg.bundle_slots > 0 else None
        (arr_c, arr_f, arr_i), (ev_cred, ev_ca, ev_cb) = _chains_marked(
            w, r, out0, wire, lat, ((A, B, C), (D, E, F), (G, Hh, I)), sub, (cfg.dev_cred_mean, cfg.dev_content_mean, dev_i), mark, kind, decoy)
    else:
        (_, _, arr_c), ev_cred = _chain(w, r, out0, wire, lat, A, B, C, (CRED1, CRED2, CRED3), sub, cfg.dev_cred_mean, *mk["d"][0])
        (_, _, arr_f), ev_ca = _chain(w, r, out0, wire, lat, D, E, F, (CA1, CA2, CA3), sub, cfg.dev_content_mean, *mk["d"][1],
                                        release=mark)
        (_, _, arr_i), ev_cb = _chain(w, r, out0, wire, lat, G, Hh, I, (CB1, CB2, CB3), sub, dev_i, *mk["d"][2], release=mark)

    # C -> V -> C: C holds on its node clock, then sends CV-1; V processes, holds on its own clock,
    # and replies (APPROVED with sigma_V; the reply is padded in the relay class either way)
    cv1_s = LT.hold(r, arr_c, w.phase[C], cfg.c_hold_mean) + _proc(r, S)
    vi = _validator_of(w, src, src0, n_src, decoy)
    if cfg.n_validators > 1:
        # several validators: each transaction goes to the validator its key_ref names
        lat_cv = np.where(vi == 0, w.lat_int[C, VAL], w.vlat[vi, C])
        vnode, vph = VAL + vi, np.where(vi == 0, w.v_phase, w.vphase[vi])
    else:
        lat_cv, vnode, vph = w.lat_int[C, VAL], VAL, w.v_phase
    cv1_a = cv1_s + lat_cv + _jit(r, S)
    ev_cv1 = w.ev.add(cv1_s, cv1_a, C, vnode, w.size(r, "relay", S), P.RT_APPDATA, K_BIRTHMARK, CV1, sub)
    cv2_s = cv1_a + r.uniform(*P.VALIDATOR_PROC_MS, S) / 1000
    cv2_s = LT.hold(r, cv2_s, vph, cfg.v_hold_mean)
    if mk["d_v"] is not None:                    # a validator mark: the reply leaves late
        cv2_s = cv2_s + mk["d_v"]
    if cfg.mark_actor == "validator_withhold":
        cv2_s = _withhold(w, mk, cv2_s, src, src0, n_src, decoy, vi)
    cv2_a = cv2_s + lat_cv + _jit(r, S)
    ev_cv2 = w.ev.add(cv2_s, cv2_a, vnode, C, w.size(r, "relay", S), P.RT_APPDATA, K_BIRTHMARK, CV2, sub)

    # fan-out, serialized: from C's receipt of CV-2, the transaction's three legs share one draw per
    # tick of C's node clock; each successful draw sends the next leg in a random order, and the
    # next draw starts at the following tick, so no two legs leave on the same tick
    gk_send, gk_arr, posts, gk_rel = np.empty((S, 3)), np.empty((S, 3)), np.empty((S, 3)), np.empty((S, 3))
    ev_gk = np.empty((S, 3), np.int64)
    order = r.permuted(np.tile(np.arange(3), (S, 1)), axis=1)      # order[:, i]: the i-th leg to leave
    tick = np.empty((S, 3))
    # C holds the submission to its mark after the verdict; with mark_all it has none, and fans out at once
    t_draw = cv2_a if mark is None or cfg.mark_all else np.maximum(cv2_a, mark)
    linked = filler is not None and cfg.filler_linked
    go = ~filler if linked else None                                 # C drops filler after the verdict: no fan-out (not where
                                                                     # filler is unlinked: C cannot tell it, and sends it on)
    for i in range(3):
        # a draw that succeeded sits exactly on a tick; the offset keeps the next draw off that tick
        t_draw = LT.hold(r, t_draw + (1e-6 if i else 0.0), w.phase[C], cfg.fanout_mean)
        tick[np.arange(S), order[:, i]] = t_draw
    for j in range(3):
        g = int(w.gk_set[j])
        rel = tick[:, j] + _proc(r, S)
        arr = rel + w.lat_int[C, g] + _jit(r, S)
        gsize = w.size(r, "GK", S)
        if go is None:
            ev_gk[:, j] = w.ev.add(rel, arr, C, g, gsize, P.RT_APPDATA, K_BIRTHMARK, GK1 + j, sub)
        else:
            ev_gk[:, j] = -1
            ev_gk[go, j] = w.ev.add(rel[go], arr[go], C[go], g, gsize[go], P.RT_APPDATA, K_BIRTHMARK, GK1 + j, sub[go])
        gk_send[:, j], gk_arr[:, j] = rel, arr
        # verify sigma_V and sigma_C, hold on the gatekeeper's own hold clock
        chk = arr + r.uniform(*P.GATEKEEPER_PROC_MS, S) / 1000
        rel_gk = LT.hold(r, chk, w.gk_phase[g], cfg.gk_mean)
        gk_rel[:, j] = rel_gk
        ph = w.bundle_phase[g]
        if cfg.grid_off or not cfg.gk_depart:
            pass                                 # no departure grid: the posting leaves when ready
        elif cfg.gk_inclusion:
            # inclusion lottery: at each boundary of this gatekeeper's grid the ready posting draws
            # for a place in that boundary's bundle; boarding is forced at the 12th boundary
            rel_gk = LT.inclusion_departure(w.rng_incl, rel_gk, ph, P.BUNDLE_S, P.INCLUSION_P, P.INCLUSION_MAX)
        else:
            # every ready posting departs at the next boundary
            rel_gk = ph + P.BUNDLE_S * np.ceil((rel_gk - ph) / P.BUNDLE_S)
        posts[:, j] = rel_gk + _proc(r, S)
    if linked:                                     # no posting, so the content servers see no quorum and drop it at the timeout
        for x in (gk_send, gk_arr, gk_rel, posts):
            x[filler] = np.inf
    quorum = np.sort(posts, axis=1)[:, 1]          # second of three boards

    # content servers: hold on the node clock; confirm once the hold has released and the board
    # pushes have shown quorum, whichever is later; drop after 30 minutes without quorum
    out = {}
    dest_drop = np.zeros(S, bool)
    for name, arr, node in (("f", arr_f, F), ("i", arr_i, I)):
        hold = LT.hold(r, arr, w.phase[node], cfg.cs_mean)
        known = _pushed(w, posts, node)
        det = np.maximum(hold, known)
        ok = np.isfinite(quorum) & (det - arr <= cfg.quorum_timeout_s)
        if cfg.board_window_s > 0:               # the boards no longer hold the postings when F or I checks
            ok &= det - quorum <= cfg.board_window_s
        if filler is not None and not linked:    # unlinked filler: the content matches no posted hash, so it times out
            ok &= ~filler
        if mk["drop"] is not None:               # a dropped packet never confirms
            ok &= ~mk["drop"]
        hit = (node == cfg.mark_node) if cfg.mark_actor == "destination" else np.zeros(S, bool)
        if cfg.mark_mode == "drop" and hit.any():        # a dropping destination never submits
            ok &= ~hit
            dest_drop |= hit
        det = np.where(ok, det, np.nan)
        ready = det
        if cfg.post_match:
            # post-match lottery: a hold on a fresh random phase, timed from the moment this server
            # confirms quorum
            ready = LT.hold(w.rng_post, np.where(ok, det, 0.0), None, cfg.pm_mean)
            ready = np.where(ok, ready, np.nan)
        if cfg.mark_mode == "delay" and hit.any():       # a delaying destination holds its submission by mark_delta
            ready = np.where(hit, ready + cfg.mark_delta, ready)
        dep = ready
        if cfg.reg_bundle_s > 0:
            # registry-level bundling: a confirmed submission waits for the next boundary of one
            # schedule shared by every content server, and departs with every other submission
            # confirmed since the previous boundary, from every server
            ph = w.reg_phase
            dep = ph + cfg.reg_bundle_s * np.ceil((ready - ph) / cfg.reg_bundle_s)
        post = dep + _proc(r, S)
        out[name] = (hold, det, post, ok, ready, known)

    extra = {}
    if dep0 is not None:
        extra["dep"] = dep0
    if filler is not None:
        extra["filler"] = filler
    if mark is not None:
        extra["release"] = mark
    if cfg.delay_slots > 0:
        extra["kind"] = w.bundles[bool(decoy)]["kind"]                          # True: its mark is one of the delay setting
    if w.addresses is not None:
        extra["addr"] = wire
    if cfg.overlap:
        extra["overlap"] = cross_path_overlap(dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=Hh, I=I))
    return dict(t0=t0, src=src, decoy=np.full(S, decoy), C=C, F=F, I=I, A=A, B=B, D=D, E=E, G=G, H=Hh, **extra,
                arr_c=arr_c, arr_f=arr_f, arr_i=arr_i, cv1_s=cv1_s, cv2_s=cv2_s, cv2_a=cv2_a,
                gk_send=gk_send, gk_arr=gk_arr, posts=posts, gk_release=gk_rel, quorum=quorum,
                hold_f=out["f"][0], det_f=out["f"][1], reg_f=out["f"][2], ok_f=out["f"][3],
                hold_i=out["i"][0], det_i=out["i"][1], reg_i=out["i"][2], ok_i=out["i"][3],
                ready_f=out["f"][4], ready_i=out["i"][4], known_f=out["f"][5], known_i=out["i"][5],
                ev_cred=ev_cred, ev_ca=ev_ca, ev_cb=ev_cb, ev_cv1=ev_cv1, ev_cv2=ev_cv2, ev_gk=ev_gk,
                marked=mk["marked"], mark_path=mk["path"], dropped=(mk["drop"] if mk["drop"] is not None else np.zeros(S, bool)) | dest_drop,
                withheld=mk.get("withheld", np.zeros(S, bool)), val=vi)


def _validator_of(w, src, src0, n_src, decoy):
    """The validator (Token Key) of each transaction's credential: drawn once per identity from the split; with one
    validator, always the first. A user's machine (edits) uses the first."""
    cfg = w.cfg
    if cfg.n_validators <= 1:
        return np.zeros(src.shape[0], np.int64)
    if src0 not in w.vkey:
        split = np.asarray(cfg.decoy_val_split if decoy else cfg.real_val_split, float)
        if split.size != cfg.n_validators:
            raise ValueError("a validator split needs one share per validator")
        w.vkey[src0] = w.rng_val.choice(cfg.n_validators, size=max(n_src, 1), p=split / split.sum())
    k = src - src0
    own = (k >= 0) & (k < w.vkey[src0].size)
    return np.where(own, w.vkey[src0][np.clip(k, 0, w.vkey[src0].size - 1)], 0)


def _withhold(w, mk, cv2_s, src, src0, n_src, decoy, vi):
    """Validator withholding: inside each window the validator replies to its target and withholds, or delays to the
    window's end, its reply to every other credential it serves. A withheld transaction fails. The target's replies
    inside a window are the marked transactions. With one validator it serves a share of identities, drawn once per
    run (withhold_share); with several, the withholding validator is the target's own and serves exactly the
    identities registered with it."""
    cfg = w.cfg
    if cfg.n_validators > 1:
        served = vi == w.vkey[0][cfg.mark_target]
    else:
        if src0 not in w.served:
            w.served[src0] = w.rng_mark.random(max(n_src, 1)) < cfg.withhold_share
        served = w.served[src0][np.clip(src - src0, 0, max(n_src, 1) - 1)]
    period = cfg.withhold_len + P.WITHHOLD_GAP_S
    x = cv2_s - cfg.warmup_s
    inwin = (x >= 0) & (np.mod(x, period) < cfg.withhold_len)
    tgt = (src == cfg.mark_target) & (not decoy)
    hold = served & inwin & ~tgt
    mk["withheld"] = hold
    mk["marked"] = tgt & inwin
    mk["path"] = np.where(mk["marked"], 4, -1).astype(np.int8)
    if cfg.withhold_mode == "delay":
        end = cfg.warmup_s + period * np.floor(np.maximum(x, 0) / period) + cfg.withhold_len
        return np.where(hold, end, cv2_s)
    mk["drop"] = hold                            # no reply: the transaction never reaches quorum
    return cv2_s


def _marks(w, S, src, decoy, gen):
    """The active attack on one generation of transactions: which are the target's and marked, on which path
    (0 credential, 1 F content, 2 I content, 3 all three, 4 the validator's reply), and the delays or the drop.
    Only the target's own first transactions are marked; resubmissions and edits are not."""
    cfg = w.cfg
    none = dict(marked=np.zeros(S, bool), path=np.full(S, -1, np.int8), d=[(None, None)] * 3, d_v=None, drop=None)
    if cfg.mark_actor == "validator_withhold":
        return dict(none, withheld=np.zeros(S, bool))
    if cfg.mark_actor == "destination":                # acted on at F and I, every transaction (see gen_transactions)
        return none
    if not cfg.mark_actor or decoy or gen > 0 or cfg.mark_target == -1:
        return none
    marked = (src == cfg.mark_target) if cfg.mark_target >= 0 else np.ones(S, bool)   # -2: every real device (models)
    one = w.rng_mark.integers(0, 3, S)           # the first relay that holds it, or the one packet marked
    path = np.full(S, -1, np.int8)
    if cfg.mark_actor in ("first_relay", "access_one"):
        path = np.where(marked, one, -1).astype(np.int8)
    elif cfg.mark_actor == "access":
        path = np.where(marked, 3, -1).astype(np.int8)
    elif cfg.mark_actor == "validator":
        path = np.where(marked, 4, -1).astype(np.int8)
    else:
        raise ValueError(cfg.mark_actor)
    out = dict(marked=marked, path=path, d=[(None, None)] * 3, d_v=None, drop=None)
    if cfg.mark_mode == "drop":
        if cfg.mark_actor == "validator":
            raise ValueError("the validator does not drop")
        out["drop"] = path >= 0
        return out
    dl = []
    for k in range(3):
        hit = (path == k) | (path == 3)
        d = np.where(hit, cfg.mark_delta, 0.0)
        dl.append((d, None) if cfg.mark_actor.startswith("access") else (None, d))
    out["d"] = dl
    if cfg.mark_actor == "validator":
        out["d_v"] = np.where(path == 4, cfg.mark_delta, 0.0)
    return out


def _gossip(w: World, origin, t_origin, sub, origin_leg, stream=0):
    """Registry submissions: gossipsub flood-publishes to every peer; each peer then forwards on
    first receipt to its mesh peers (not back to the origin). stream 0 carries the real
    transactions' submissions and stream 1 the decoys', so decoys leave the real frames unchanged."""
    r, N = np.random.default_rng([w.gossip_seed, stream]), P.N_NODES
    size = P.GOSSIP_WIRE
    origin_ids = np.full(origin.shape[0], -1, dtype=np.int64)
    reach = np.full(origin.shape[0], np.nan)
    for o in range(N):
        sel = np.nonzero(origin == o)[0]
        if sel.size == 0:
            continue
        others = np.array([v for v in range(N) if v != o])
        ts = t_origin[sel][:, None] + r.uniform(0, 1e-3, (sel.size, others.size))
        ta = ts + w.lat_int[o, others][None, :] + _jit(r, ts.size).reshape(ts.shape)
        ids = w.ev.add(ts.ravel(), ta.ravel(), o, np.tile(others, sel.size), size, P.RT_NOISE, K_BIRTHMARK,
                       np.repeat(origin_leg[sel], others.size), np.repeat(sub[sel], others.size))
        origin_ids[sel] = ids.reshape(sel.size, others.size)[:, 0]
        reach[sel] = ta.max(1)                       # the flood-publish has reached every peer
        for j, v in enumerate(others):
            fwd = np.array([u for u in w.mesh[v] if u != o])
            if fwd.size == 0:
                continue
            tf = ta[:, j][:, None] + r.uniform(*P.GOSSIP_VALIDATE_MS, (sel.size, 1)) / 1000 \
                + r.uniform(0, 1e-3, (sel.size, fwd.size))
            tfa = tf + w.lat_int[v, fwd][None, :] + _jit(r, tf.size).reshape(tf.shape)
            w.ev.add(tf.ravel(), tfa.ravel(), v, np.tile(fwd, sel.size), size, P.RT_NOISE, K_BIRTHMARK,
                     REG_RELAY, np.repeat(sub[sel], fwd.size))
    return origin_ids, reach


def gen_birthmark(w: World):
    cfg = w.cfg
    if cfg.bundle_slots > 0 and (cfg.rule1 or cfg.partial_ratio > 0 or cfg.partial_count > 0 or cfg.edit_share > 0 or cfg.mark_actor):
        raise ValueError("the fixed bundle replaces rule 1 and the partial packets, and is not built with edits or active marks")
    if cfg.relay_release and (cfg.release_every_s <= 0 or cfg.delay_share > 0):
        raise ValueError("relay_release needs release_every_s, and is not built with the delay setting")
    if (cfg.mark_all or cfg.delay_slots > 0) and (not cfg.mark_all or cfg.bundle_slots <= cfg.delay_slots or cfg.relay_release or cfg.delay_long_miss >= 0):
        raise ValueError("mark_all and delay_slots go together with the fixed bundle, and not with relay_release or delay_long_miss")
    if cfg.release_drain_s > 0 and (cfg.delay_slots <= 0 or cfg.release_drain_s != cfg.delay_drain_s):
        raise ValueError("release_drain_s goes with delay_slots, and must equal delay_drain_s")
    grow = 1.0 + cfg.edits_per_capture           # edits are transactions too: captures slow so the volume holds
    real = gen_transactions(w, w.rng_real, cfg.real_rate / grow, cfg.real_devices, 0, 0, decoy=False)
    S_r = real["t0"].shape[0]
    dec = gen_transactions(w, w.rng_decoy, cfg.decoy_rate / grow, cfg.decoy_sources, 100_000, S_r, decoy=True)
    parts = [real, dec]
    if cfg.rule1:
        parts += _rule1(w, real, dec, S_r + dec["t0"].shape[0])
        for i, x in enumerate(parts):
            x["self_decoy"] = np.full(x["t0"].shape[0], i >= 2)
    subs = {k: np.concatenate([x[k] for x in parts]) for k in real}
    S = subs["t0"].shape[0]
    subs["parent"] = np.full(S, -1, np.int64)
    subs["root"] = np.arange(S)
    subs["gen"] = np.zeros(S, np.int8)
    _register(w, subs, 0, S, S_r, 0)
    if cfg.partial_ratio > 0 or cfg.partial_count > 0:
        _partials(w, subs, S)
    if cfg.edit_share > 0:
        e = w.rng_edit
        edited = e.random(S) < cfg.edit_share
        subs["edits_left"] = np.where(edited, 1 + np.minimum(e.poisson(P.EDIT_EXTRA_MEAN, S), P.EDIT_MAX - 1), 0)
    gen, lo = 0, 0
    while True:
        kids = _children(w, subs, lo, S)
        if kids is None or gen >= 6:
            break
        gen += 1
        parts, sub0 = [], S
        for decoy, (par, t0, src, src0, lat, r) in kids:
            if par.size == 0:
                continue
            x = gen_transactions(w, r, 0.0, 0, src0, sub0, decoy=decoy, t0=t0, src=src, lat=lat, gen=gen)
            x["parent"], x["root"], x["gen"] = par, subs["root"][par], np.full(par.size, gen, np.int8)
            if "edits_left" in subs:
                x["edits_left"] = subs["edits_left"][par] - 1
            parts.append(x)
            sub0 += par.size
        if not parts:
            break
        n_real = parts[0]["t0"].size if not parts[0]["decoy"][0] else 0
        for k in parts[0]:
            subs[k] = np.concatenate([subs[k]] + [x[k] for x in parts])
        lo, S = S, subs["t0"].shape[0]
        _register(w, subs, lo, S, lo + n_real, gen)
    return subs


def real_capture(s):
    """True for the transactions that are a real device's own captures: not from the decoy population, not a bundle's
    filler, and not a rule 1 decoy (a device's rule 1 decoys carry the device's source id, so the source id alone does not tell them apart)."""
    m = ~s["decoy"]
    if "self_decoy" in s:
        m = m & ~s["self_decoy"]
    if "filler" in s:
        m = m & ~s["filler"]
    return m


def _rule1(w, real, dec, sub0):
    """Rule 1 (E6): for every identity, real and decoy alike, and every clock hour h of the horizon (time zero is 00:00;
    hour h is [3600 h, 3600 (h + 1)) s), rule1_rate times drawn uniformly in the hour and sorted: the hour's triggers.
    At each trigger the identity sends a full decoy transaction under its own source id. With rule1_skip, each capture
    in the hour cancels the next pending trigger after it, one trigger per capture, if one is pending; with one trigger
    an hour, the hour's decoy is skipped when the identity made a capture in [3600 h, u). A decoy identity's own
    captures stand for other users' real captures, so the skip treats them as captures. The times
    of every identity are drawn on rng_rule1 before the skip and before any transaction, so the arms with and
    without it draw the same times. Returns the real
    identities' and the decoy identities' decoy transactions (each a transaction table, self_decoy set by the caller)."""
    cfg, H, rg = w.cfg, w.cfg.horizon_s, w.rng_rule1
    nh = int(np.ceil(H / 3600.0))
    start = 3600.0 * np.arange(nh)
    groups = [(decoy, src0, n, caps) for decoy, src0, n, caps in
              ((False, 0, cfg.real_devices if cfg.real_rate > 0 else 0, real), (True, 100_000, cfg.decoy_sources, dec))
              if n > 0]
    k = max(int(cfg.rule1_rate), 1)
    # every hour's triggers, before any skip: (identities, hours, triggers), sorted within the hour; with one trigger
    # an hour the draw is the same numbers in the same order as a draw of shape (identities, hours)
    draws = [np.sort(start[None, :, None] + rg.uniform(0.0, 3600.0, (n, nh, k)), axis=2) for _, _, n, _ in groups]
    out = []
    win = float(cfg.rule1_skip_window)
    t_send = np.concatenate(w.ev.parts["t_send"]) if win > 0 else None
    for (decoy, src0, n, caps), u in zip(groups, draws):
        keep = u < H
        if win > 0:
            # the skip window (FPLAN.md B1): a trigger is skipped when the identity's last real submission left less than
            # win before it; a submission leaves at its first first-hop departure (not its capture time)
            first = np.minimum(np.minimum(t_send[caps["ev_cred"][:, 0]], t_send[caps["ev_ca"][:, 0]]), t_send[caps["ev_cb"][:, 0]])
            for i in range(n):
                sends = np.sort(first[caps["src"] == src0 + i])
                uu = u[i]
                j = np.searchsorted(sends, uu, side="right")          # sends at or before each trigger
                last = np.where(j > 0, sends[np.maximum(j - 1, 0)], -np.inf) if sends.size else np.full(uu.shape, -np.inf)
                keep[i] &= ~(uu - last < win)
        elif cfg.rule1_skip:
            for i in range(n):
                c = np.sort(caps["t0"][caps["src"] == src0 + i])
                hc = np.floor(c / 3600.0).astype(np.int64)
                for h in np.unique(hc[hc < nh]):
                    j = 0                                   # the first trigger not yet fired or cancelled
                    for x in c[hc == h]:
                        while j < k and u[i, h, j] <= x:     # triggers before this capture have fired
                            j += 1
                        if j < k:                            # the next pending trigger after the capture
                            keep[i, h, j] = False
                            j += 1
        ii, hh, jj = np.nonzero(keep)
        t0, src = u[ii, hh, jj], src0 + ii.astype(np.int64)
        o = np.argsort(t0, kind="stable")
        t0, src = t0[o], src[o]
        x = gen_transactions(w, rg, 0.0, 0, src0, sub0, decoy=decoy, t0=t0, src=src, lat=w.lat_tab[src0][src - src0])
        out.append(x)
        sub0 += t0.shape[0]
    return out


def _partials(w, subs, S):
    """Rule 2 (E6): round(3 x partial_ratio) partial packets for every transaction an identity sends (captures and rule 1
    decoys). Each is a first-hop packet on a leg drawn uniformly from Cred-1, ContA-1 and ContB-1, to a node drawn
    uniformly from the pool, departing at the transaction's capture time plus the hold a real packet on that leg draws
    (the device's credential or content hold, on a fresh phase). It has the real packets' size class and wire address,
    no later hop, no transaction and no record. Event kind K_PARTIAL; its sub column names the transaction it
    accompanies (truth only). Drawn on rng_partial, so every other draw is unchanged."""
    cfg, r = w.cfg, w.rng_partial
    k = int(round(3 * cfg.partial_ratio)) if cfg.partial_count < 0 else int(cfg.partial_count)
    if k <= 0 or S == 0:
        return
    if cfg.partial_random:                       # FPLAN.md B2: a Poisson count per transaction, drawn first
        j = np.repeat(np.arange(S), r.poisson(k, S))
    else:
        j = np.repeat(np.arange(S), k)
    n = j.size
    t0, src = subs["t0"][j], subs["src"][j]
    wire = (subs["addr"] if "addr" in subs else subs["src"])[j]
    which = r.integers(0, 3, n)
    legs = np.array([CRED1, CA1, CB1], np.int64)[which]
    node = r.integers(0, P.N_NODES, n)
    dev_i = cfg.dev_content_mean if cfg.dev_content_i_mean < 0 else cfg.dev_content_i_mean
    dep = np.empty(n)
    for q, mean in enumerate((cfg.dev_cred_mean, cfg.dev_content_mean, dev_i)):
        m = which == q
        dep[m] = LT.hold(r, t0[m], None, mean)
    dep = dep + _proc(r, n)
    lat = np.empty(n)
    for s0 in (0, 100_000):
        m = (src >= 100_000) == (s0 == 100_000)
        if m.any():
            lat[m] = w.lat_tab[s0][src[m] - s0, node[m]]
    arr = dep + lat + _jit(r, n)
    ids = w.ev.add(dep, arr, EXT, node, w.size(r, "relay", n), P.RT_APPDATA, K_PARTIAL, legs, j, ext_src=wire)
    if cfg.partial_drop == "later":
        # FPLAN.md B4: the first relay cannot tell a partial packet: it holds it on its node clock as any first-hop packet
        # and forwards it to a second node, where it is dropped. Drawn on rng_pfwd, so every other draw is unchanged.
        f = w.rng_pfwd
        nxt = (node + 1 + f.integers(0, P.N_NODES - 1, n)) % P.N_NODES
        rel = LT.hold(f, arr, w.phase[node], cfg.relay1_mean) + _proc(f, n)
        arr2 = rel + w.lat_int[node, nxt] + _jit(f, n)
        fid = w.ev.add(rel, arr2, node, nxt, w.size(f, "relay", n), P.RT_APPDATA, K_PARTIAL, legs + 1, j)
        w.partial_fwd = np.stack([ids, fid], 1)


def _children(w, subs, lo, hi):
    """The next generation: edits of the transactions in [lo, hi) that posted and have edits left, or the
    resubmissions of dropped transactions. Returns [(decoy, (parents, t0, src, src0, latency rows, rng))]
    for the real and the decoy children, or None."""
    cfg, H = w.cfg, w.cfg.horizon_s
    idx = np.arange(lo, hi)
    out = []
    if cfg.edit_share > 0:
        e = w.rng_edit
        par = idx[(subs["edits_left"][idx] > 0) & np.isfinite(subs["posted"][idx])]
        t0 = subs["posted"][par] + P.EDIT_DELAY_MIN_S + e.exponential(P.EDIT_DELAY_MEAN_S, par.size)
        same = e.random(par.size) < cfg.edit_same_source
        keep = t0 < H
        par, t0, same = par[keep], t0[keep], same[keep]
        for decoy, src0 in ((False, 0), (True, 100_000)):
            m = subs["decoy"][par] == decoy
            p_, t_, sm = par[m], t0[m], same[m]
            dev = subs["src"][p_] % P.MACHINE_OFFSET            # the capture device's own address
            src = np.where(sm, dev, dev + P.MACHINE_OFFSET)
            lat = _latency(w, src, src0)
            o = np.argsort(t_, kind="stable")
            out.append((decoy, (p_[o], t_[o], src[o], src0, lat[o], e)))
        return out if any(x[1][0].size for x in out) else None
    if cfg.mark_actor and cfg.mark_mode == "drop":
        # a dropped transaction is resubmitted; a dropping destination drops resubmissions too, so any generation
        par = idx[subs["dropped"][idx] & ((subs["gen"][idx] == 0) | (cfg.mark_actor == "destination"))]
        if par.size == 0:
            return None
        t0 = subs["t0"][par] + cfg.resub_wait_s + w.rng_mark.exponential(cfg.resub_mean_s, par.size)
        keep = t0 < H
        par, t0 = par[keep], t0[keep]
        out = []
        for decoy, src0 in ((False, 0), (True, 100_000)):       # C5 drops only its real target: one stream, as before
            sel = subs["decoy"][par] == decoy
            if not sel.any():
                continue
            p_, t_ = par[sel], t0[sel]
            src = subs["src"][p_]
            o = np.argsort(t_, kind="stable")
            out.append((decoy, (p_[o], t_[o], src[o], src0, _latency(w, src, src0)[o], w.rng_mark)))
        return out or None
    return None


def _latency(w, src, src0):
    """First-hop latency rows for these sources: a device's own row, or for a user's machine a row of its
    own, drawn once per run from the edit stream."""
    out = np.empty((src.size, P.N_NODES))
    own = src < src0 + P.MACHINE_OFFSET
    out[own] = w.lat_tab[src0][src[own] - src0]
    if (~own).any():
        key = src0 + P.MACHINE_OFFSET
        if key not in w.lat_tab:
            w.lat_tab[key] = w.rng_edit.uniform(*P.LAT_EXT_MS, size=(w.lat_tab[src0].shape[0], P.N_NODES)) / 1000
        out[~own] = w.lat_tab[key][src[~own] - key]
    return out


def _register(w, subs, lo, hi, split, gen):
    """Registry submissions and records of the transactions in [lo, hi): real ones below split, decoys from
    it. Gossip streams 2 gen and 2 gen + 1, so generation 0 draws exactly as before."""
    cfg = w.cfg
    S = hi - lo
    sub = np.arange(lo, hi)
    # registry submissions: every transaction. A decoy is a genuine transaction from a registered
    # credential held by the decoy infrastructure; it is approved, fanned out, posted and
    # finalized exactly as a real one. The decoy flag is truth only, for scoring real records.
    okf, oki = subs["ok_f"][lo:hi], subs["ok_i"][lo:hi]
    ev_rf, ev_ri = np.full(S, -1, np.int64), np.full(S, -1, np.int64)
    reach = np.full((2, S), np.nan)
    F, I, rf, ri = subs["F"][lo:hi], subs["I"][lo:hi], subs["reg_f"][lo:hi], subs["reg_i"][lo:hi]
    for stream, part in enumerate((sub < split, sub >= split)):
        f_, i_ = okf & part, oki & part
        origin = np.concatenate([F[f_], I[i_]])
        t_org = np.concatenate([rf[f_], ri[i_]])
        osub = np.concatenate([sub[f_], sub[i_]])
        legs = np.concatenate([np.full(f_.sum(), REG_F), np.full(i_.sum(), REG_I)])
        oids, rch = _gossip(w, origin, t_org, osub, legs, 2 * gen + stream)
        ev_rf[f_] = oids[:f_.sum()]
        ev_ri[i_] = oids[f_.sum():]
        reach[0, f_] = rch[:f_.sum()]
        reach[1, i_] = rch[f_.sum():]
    # the registry merges F's and I's submissions into one record at intake, once both have
    # reached every node, and posts it at the next boundary of its own posting schedule; the
    # posted time is the public record time
    intake = np.where(okf & oki, np.fmax(reach[0], reach[1]), np.nan)
    if cfg.reg_post_s > 0:
        ph = w.post_phase
        cut = intake + cfg.batch_min_wait_s if cfg.batch_min_wait_s > 0 else intake    # the batch cut-off (FPLAN.md)
        posted = ph + cfg.reg_post_s * np.ceil((cut - ph) / cfg.reg_post_s)
    else:
        posted = intake
    # the midpoint of F's and I's registry submissions (used only by a scoring diagnostic)
    mid = np.where(okf & oki, 0.5 * (rf + ri), np.nan)
    # when each submission's flood has reached every node: on the wire, the latest arrival of its flood frames
    for k, v in (("ev_reg_f", ev_rf), ("ev_reg_i", ev_ri), ("intake", intake), ("posted", posted), ("final", posted),
                 ("mid", mid), ("reach_f", reach[0]), ("reach_i", reach[1])):
        if k not in subs:
            subs[k] = np.full(subs["t0"].shape[0], -1 if k.startswith("ev_") else np.nan, v.dtype)
        elif subs[k].shape[0] < hi:
            subs[k] = np.r_[subs[k], np.full(hi - subs[k].shape[0], -1 if k.startswith("ev_") else np.nan, v.dtype)]
        subs[k][lo:hi] = v


# --------------------------------------------------------------------------- run
def _bundle_table(w):
    """Every identity's bundles, real devices then decoy identities: ids, and per identity and bundle the time T, whether
    it was sent, and the captures in it (real); captures, waiting and late: per identity, all captures, those not sent by the
    horizon, and those of the scored window among them; delayed: the identities with the delay setting on;
    long: those of them whose marks are twice as far apart (delay_long_miss). None without the bundle."""
    if not w.bundles:
        return None
    r, d = w.bundles[False], w.bundles[True]
    k = max(r["T"].shape[1], d["T"].shape[1])
    ids = np.r_[np.arange(r["T"].shape[0]), 100_000 + np.arange(d["T"].shape[0])].astype(np.int64)
    out = dict(ids=ids, **{q: np.concatenate([r[q].reshape(-1, k), d[q].reshape(-1, k)]) for q in ("T", "sent", "real")},
               **{q: np.r_[r[q], d[q]] for q in ("captures", "waiting", "late")})
    if w.delayed:
        out["delayed"] = np.r_[w.delayed.get(False, np.zeros(0, bool))[:r["T"].shape[0]],
                               w.delayed.get(True, np.zeros(0, bool))[:d["T"].shape[0]]]
    if w.long:
        out["long"] = np.r_[w.long.get(False, np.zeros(0, bool))[:r["T"].shape[0]], w.long.get(True, np.zeros(0, bool))[:d["T"].shape[0]]]
    return out


def simulate(cfg: P.Config, seed: int) -> Run:
    w = World(cfg, seed)
    subs = gen_birthmark(w)
    events, rank = w.ev.finalize()
    for k, v in subs.items():
        if k.startswith("ev_"):
            subs[k] = np.where(v >= 0, rank[np.maximum(v, 0)], -1)
    pop = None
    if getattr(w, "joint", None) is not None:
        pop = dict(real_mult=w.joint["real"][0], real_sess=w.joint["real"][1], decoy_mult=w.joint["decoy"][0],
                   decoy_sess=w.joint["decoy"][1], C=w.joint["C"])
    pfwd = None if w.partial_fwd is None else rank[w.partial_fwd]
    if pop is not None or cfg.clock_random_start:
        pop = dict(pop or {}, clock0=w.clock0)
    return Run(cfg=cfg, events=events, subs=subs, phase=w.phase, gk_phase=w.gk_phase, gk_set=w.gk_set,
               bundle_phase=w.bundle_phase, push_phase=w.push_phase, reg_phase=w.reg_phase,
               post_phase=w.post_phase, horizon=cfg.horizon_s,
               addresses=None if w.addresses is None else w.addresses["pool"], population=pop, partial_fwd=pfwd,
               bundles=_bundle_table(w), clock0=w.clock0,
               queues={k: np.concatenate([q[k] for q in w.queues]) for k in w.queues[0]} if w.queues else None)


def batch_offsets(run, sub=None):
    """FPLAN.md B3: per record (posted transaction), its publish time, its batch index on the registry's posting
    schedule, and how many batches after its capture it published (0: the first posting boundary at or after the
    capture). sub: the transactions (default: every posted one)."""
    s, cfg = run.subs, run.cfg
    if sub is None:
        sub = np.nonzero(np.isfinite(s["posted"]))[0]
    u = s["posted"][sub]
    if cfg.reg_post_s <= 0:
        return dict(sub=sub, u=u, batch=np.full(sub.size, -1, np.int64), after=np.full(sub.size, -1, np.int64))
    P_, ph = cfg.reg_post_s, run.post_phase
    batch = np.rint((u - ph) / P_).astype(np.int64)
    first = np.ceil((s["t0"][sub] - ph) / P_).astype(np.int64)
    return dict(sub=sub, u=u, batch=batch, after=batch - first)
