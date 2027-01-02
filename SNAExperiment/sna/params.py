"""Every numeric input to the simulator and the attacks. Sizes and procedures follow the Birthmark
Protocol per-leg message specification; hold timing follows its Hold timing table."""
from dataclasses import dataclass, replace

# --------------------------------------------------------------------------- hold timing
TICK_S = 10.0              # every hold releases on a node clock of 10-second ticks
CAP_FACTOR = 3.0           # every hold is capped at three times its own mean
BUNDLE_S = 30.0            # gatekeeper departure bundling: one boundary every 30 seconds
INCLUSION_P = 0.25         # chance a ready posting boards at each boundary
INCLUSION_MAX = 12         # it boards unconditionally at the 12th boundary
REG_BUNDLE_S = 120.0       # registry-level bundling: one schedule shared by every content server
REG_POST_S = 120.0         # the registry posts merged records on its own schedule with this period
BOARD_PUSH_S = 10.0        # each match board pushes new matches to every content server on this period
QUORUM_TIMEOUT_S = 30 * 60 # a content server drops a packet whose quorum has not formed in 30 minutes

# --------------------------------------------------------------------------- padding classes
PAD_MIN, PAD_MAX = 420, 460          # every transit leg except the gatekeeper fan-out
PAD_GK = (820, 860)                  # gatekeeper fan-out leg (GK-1..3)
TLS13_OVERHEAD = 22                  # bytes per TLS 1.3 record (AES-256-GCM), measured on real sessions

# raw payload sizes (bytes) from the specification's leg table, with one registered validator
RING_V_BYTES = 64                    # AOS ring signature over Ring V: 32 (n + 1) B, n = 1
RAW = {"Cred-1": 251, "Cred-2": 251, "Cred-3": 235, "Cont-1": 163, "Cont-2": 163, "Cont-3": 147,
       "CV-1": 218, "CV-2": 133, "CV-2 reject": 69, "GK": 689 + RING_V_BYTES, "Reg": 98}

# --------------------------------------------------------------------------- topology
N_NODES = 20               # submission-server pool
N_VALIDATORS = 1           # one registered validator
N_GATEKEEPERS = 3          # one active gatekeeper set per run
GOSSIP_MESH_D = 6          # gossipsub mesh degree; origin flood-publishes to every peer
GOSSIP_ENVELOPE = 168      # gossipsub RPC envelope around a registry submission
NOISE_FRAME = 18           # libp2p Noise transport framing
GOSSIP_WIRE = RAW["Reg"] + GOSSIP_ENVELOPE + NOISE_FRAME

# --------------------------------------------------------------------------- devices and volume
INTERVAL_MIN = 20.0        # mean interval between one device's captures (minutes); each decoy
                           #   identity captures at the same rate

# --------------------------------------------------------------------------- network timing
LAT_EXT_MS = (10.0, 120.0)   # one-way latency external host <-> node, fixed per pair per run
LAT_INT_MS = (5.0, 80.0)     # node <-> node and node <-> validator
JITTER_MS = 2.0              # per-packet exponential jitter, mean
PROC_MS = (0.5, 3.0)         # per-packet processing before a send (uniform, every node)
VALIDATOR_PROC_MS = (5.0, 50.0)
GATEKEEPER_PROC_MS = (1.0, 10.0)
GOSSIP_VALIDATE_MS = (5.0, 50.0)

# --------------------------------------------------------------------------- run window
MEASURE_S = 3 * 60 * 60    # scored window (extended at small real volume)
MIN_REAL_PER_RUN = 200     # the scored window is extended until it holds this many real
                           #   transactions on average

# --------------------------------------------------------------------------- C3 to C5 options
W_SIGMA = 0.90             # W1: lognormal spread of identity rate factors (10th to 90th percentile: a factor of 10)
SESSION_SHARE = 0.20       # W2: share of identities with sessions
SESSION_PER_S = 1 / (12 * 3600)   # W2: sessions start at 1 per 12 hours
SESSION_MIN = (10.0, 60.0) # W2: session length, uniform (minutes)
SESSION_MULT = 10.0        # W2: rate multiple during a session
EDIT_EXTRA_MEAN = 0.5      # edit chains: edits per edited capture are 1 + Poisson(0.5)
EDIT_MAX = 4               #   at most 4
EDIT_DELAY_MIN_S = 300.0   # an edit's capture follows its parent's posting by 5 minutes
EDIT_DELAY_MEAN_S = 1800.0 #   plus an exponential with mean 30 minutes
MACHINE_OFFSET = 200_000   # source address of a user's machine: the device's address plus this
CANDIDATES = ("credential path", "blind-issued one-time certificates")
RESUB_WAIT_S = 2400.0      # a device that sees no record by this long after capture resubmits
WITHHOLD_GAP_S = 7200.0    # validator withholding: time between one window's end and the next one's start

# --------------------------------------------------------------------------- address layer and W3 (E2 to E5)
ADDR_OFFSET = 300_000      # source addresses under the address layer: ADDR_OFFSET + k (identities stay below it)
DIURNAL_AMP = 0.6          # W3: rate factor 1 + DIURNAL_AMP cos(2 pi (t - DIURNAL_PEAK_S) / 1 day), mean 1
DIURNAL_PEAK_S = 14 * 3600.0   # simulation time zero is 00:00
DAY_S = 24 * 3600.0

# --------------------------------------------------------------------------- record types
RT_APPDATA = 0x17
RT_NOISE = 1


@dataclass(frozen=True)
class Config:
    """One simulated configuration. Rates are transactions per second; holds are mean seconds."""
    real_rate: float = 0.05            # real captures per second, all devices together
    decoy_rate: float = 0.0            # decoy transactions per second
    measure_s: float = MEASURE_S
    relay1_mean: float = 60.0          # every first relay hop (A, D, G); a relay knows only its hop position
    relay2_mean: float = 300.0         # every second relay hop (B, E, H)
    dev_cred_mean: float = 120.0       # the device's credential-channel hold
    dev_content_mean: float = 240.0    # the device's two content-channel holds
    dev_content_i_mean: float = -1.0   # the device's I-channel hold when set (>= 0); default: the same as dev_content_mean
    c_hold_mean: float = 30.0          # C's hold before sending CV-1 (0 = none)
    v_hold_mean: float = 30.0          # V's hold before sending CV-2 (0 = none)
    fanout_mean: float = 20.0          # C's serialized fan-out: mean of each draw; one leg leaves per success
    gk_mean: float = 30.0              # the gatekeeper's own hold
    gk_inclusion: bool = True          # departure bundling by inclusion lottery (False: next boundary)
    cs_mean: float = 120.0             # F's and I's pre-match hold
    post_match: bool = True            # F's and I's post-match lottery after quorum is confirmed
    pm_mean: float = 30.0              # post-match lottery mean
    reg_bundle_s: float = REG_BUNDLE_S # registry-level bundling period; 0 = off
    reg_post_s: float = REG_POST_S     # the registry's posting schedule period; 0 = posted at intake
    overlap: bool = True               # relays drawn under the routing design's guarantees only (see sim._roles)
    warmup_len: float = -1.0           # warm-up before the scored window (s); below 0: the longest possible delay
    cooldown_len: float = -1.0         # cool-down after the window (s), with arrivals going on; below 0: as above
    # options added for C3 to C5; every default is C2's behavior
    decoy_factor: float = 1.0          # decoy concentration: fewer decoy identities, each at this multiple of a device's rate
    workload: str = "W0"               # W0 one rate; W1 lognormal rates; W2 W1 with sessions; Wmis real devices W2, decoys W0;
                                       #   W3 one rate times the diurnal factor; W3mis real devices W3, decoys W0.
                                       #   W1 and W2 draw every identity alike; W1mis and W2mis keep the earlier rule
                                       #   (a single real device at the plain rate, or always with sessions)
    edit_share: float = 0.0            # share of captures that are edited (edit chains); 0 = no edits
    edit_same_source: float = 1.0      # share of edits sent from the capture's own source address
    quorum_timeout_s: float = QUORUM_TIMEOUT_S
    board_window_s: float = 0.0        # a match board keeps postings this long; 0 = as C2, no limit
    grid_off: bool = False             # no departure grid and no push schedule: postings leave when ready, quorum known at once
    mark_actor: str = ""               # first_relay, access, access_one or validator; "" = no active attack
    mark_mode: str = "delay"           # delay: hold the target's packets Δ longer; drop: drop one and the device resubmits
    mark_delta: float = 0.0            # Δ (s)
    mark_target: int = -1              # the target's real device index; -1 = none; -2 = every real device (the attacker's models)
    resub_mean_s: float = 1800.0       # mean of the exponential resubmission delay after RESUB_WAIT_S
    withhold_share: float = 0.0        # validator withholding: share of identities the withholding validator serves
    withhold_len: float = 0.0          # window length (s); one window every withhold_len + WITHHOLD_GAP_S from the warm-up's end
    withhold_mode: str = "withhold"    # withhold: no reply; delay: the reply leaves at the window's end
    n_validators: int = 1              # validators, each with its own Token Key
    real_val_split: tuple = ()         # share of real devices registered with each validator (empty: all with the first)
    decoy_val_split: tuple = ()        # share of decoy identities registered with each validator
    # the second candidate (sna/onetime.py); every default leaves the credential path as C2's
    candidate: str = "credential path" # "credential path" or "blind-issued one-time certificates"
    otc_hold_mean: float = 0.0         # blind-issued one-time certificates: the device's hold before sending (0 = natural)
    otc_batch: int = 20                # certificates per refill
    otc_refill_at: int = 5             # threshold rule: a refill when the stock falls to this many
    cert_expiry_s: float = 14 * 86400.0  # an unused certificate expires this long after issuance
    resub_wait_s: float = RESUB_WAIT_S # a device that sees no record this long after capture resubmits (then resub_mean_s)
    mark_node: int = -1                # mark_actor "destination": the node that drops or delays every packet it is the destination of
    otc_refill_rule: str = "threshold" # "threshold" (at otc_refill_at) or "random" (a Poisson schedule independent of captures)
    otc_random_factor: float = 1.25    # random schedule: refills at this factor x the identity's long-run rate / otc_batch
    # the address layer of E2 to E5: the wire shows an address, the truth stays with the identity; defaults are C2's
    addr_share: int = 1                # identities per address (address sharing)
    addr_share_decoy: int = -1         # decoy-only addresses' group size: -1 the same as addr_share (matched), 1 one each
    addr_pool: int = 1                 # addresses per identity (address churn)
    addr_pool_decoy: int = -1          # decoys' addresses per identity: -1 the same as addr_pool (matched), 1 no churn
    addr_mode: str = "per_record"      # per_record: each capture's address drawn from the pool; sticky: stays of addr_stay mean
    addr_stay: float = 10.0            # sticky: mean stay on one address, in captures (geometric)
    # the device decoy mechanism of E6; every default leaves the run as before
    rule1: bool = False                # rule 1: every identity sends a full decoy transaction once per clock hour
    rule1_skip: bool = True            # rule 1: skip the hour's decoy if the identity captured earlier in that hour
    rule1_rate: int = 1                # rule 1: decoy triggers per clock hour; each capture cancels the next pending one
    partial_ratio: float = 0.0         # rule 2: round(3 x ratio) partial first-hop packets per transaction sent
    post_phase_zero: bool = False      # the registry's posting schedule starts at time zero (batches on the clock's hours)
    # options of the F series (FPLAN.md); every default leaves the run as before
    rule1_skip_window: float = 0.0     # rule 1 skip window (s): > 0 skips a trigger when the identity's last real submission
                                       #   left (first first-hop departure) less than this long before it; replaces rule1_skip
    partial_count: int = -1            # partial packets per transaction sent; -1 = round(3 x partial_ratio)
    partial_random: bool = False       # the count per transaction is Poisson with mean partial_count
    partial_drop: str = ""             # "" as E6 (first hop only, no hold seen); "later": the first relay forwards it
                                       #   after its hold and a later hop drops it; "first_relay": the first relay drops it
                                       #   and knows it is a partial
    diurnal_amp: float = 0.0           # W1 and W2 (joint): every identity's rate times 1 + amp cos(2 pi (t - peak) / day)
    filler_workload: str = ""          # the decoy (filler) identities' law when it differs from the real devices': W0, W1,
                                       #   W2 or W3; "" = the cell's workload rule
    batch_min_wait_s: float = 0.0      # a record posts at the first posting boundary at least this long after intake
    clock_random_start: bool = False   # the daily factor's clock: time zero is a whole hour of the day drawn per run
                                       #   (default: time zero is 00:00); clock hours stay on the hour
    # options of the G series (GPLAN.md); every default leaves the run as before
    bundle_slots: int = 0              # the fixed bundle: every identity sends this many submissions (3 packets each) every
                                       #   bundle_s, filler where it has no capture waiting; 0 = no bundle
    bundle_s: float = 1800.0           # the bundle's interval; each identity has its own random start offset within it
    bundle_fill: bool = True           # False: the empty places stay empty (the timing models, and the no-filler arm)
    bundle_skip: float = 0.0           # share of all-filler bundles that are not sent
    filler_linked: bool = True         # False: the three packets of a filler submission carry hashes that do not match. Nobody
                                       #   marks or knows filler: C sends it on to the gatekeepers, they post it, and the
                                       #   content servers never see a quorum for its content, so it makes no record
    offline_share: float = 0.0         # mean share of time an identity is offline (its own share: exponential, at most 0.9)
    offline_mean_s: float = 7200.0     # mean length of an outage; captures wait for the first bundle after it
    release_every_s: float = 0.0       # > 0: the second relays hold content packets, and C holds after the verdict, to a mark
                                       #   that the device writes in both layers: the first one at least release_lead_s after
                                       #   the bundle left, on marks this far apart
    release_phase_s: float = 0.0       # the marks' offset from the clock's hours
    release_lead_s: float = 1800.0     # see release_every_s
    delay_share: float = 0.0           # share of identities with the delay setting on: their marks are delay_every_s apart
    delay_every_s: float = 12 * 3600.0 # see delay_share
    delay_long_miss: float = -1.0      # >= 0: with the setting on, identities that miss more than this share of their bundles
                                       #   have marks twice delay_every_s apart
    relay_release: bool = False        # G8: no mark. The device writes none and C waits for none. Every second relay holds each packet
                                       #   to the first time at or after its arrival on the clock of release_every_s and release_phase_s,
                                       #   then applies its own hold (relay2_mean; 0: it leaves at that time). release_lead_s is not used
    gk_depart: bool = True             # G8: False removes the gatekeeper's departure bundle: a posting leaves when its own hold ends
    # options of the H series (PREDICTIONS_H.md); every default leaves the run as before
    mark_all: bool = False             # the mark is on all three packets. B, E and H each hold from it, then apply their own hold, and
                                       #   remove it before they forward. C, F and I never see it: C fans out when the verdict is in
    delay_slots: int = 0               # of the bundle_slots submissions of every bundle, this many carry a mark of the delay setting and
                                       #   the others an ordinary one, on every device. A capture takes a place of its device's own kind
    delay_phase_s: float = -1.0        # the clock time of the delay setting's marks (s after 00:00); below 0: release_phase_s after time zero
    delay_drain_s: float = 0.0         # > 0: a second relay releases its delayed packets in batches, in random order, sized so that the
                                       #   queue present at the mark is empty after this long; 0: all at the mark
    delay_batch_s: float = 60.0        # the time between two of those batches
    delay_hold_mean: float = -1.0      # the second relay's own hold on a packet of the delay setting, after its batch; below 0: relay2_mean
    release_drain_s: float = 0.0       # H5. > 0: the ordinary marks count from 00:00 on the clock, and a second relay releases what waits for
                                       #   one in batches, as with delay_drain_s, which must be the same. Where an ordinary mark and one of the
                                       #   delay setting fall together, the relay sees one mark and has one queue
    devices: int = 0                   # > 0: the number of real devices, set directly; 0: from real_rate at one capture per INTERVAL_MIN

    @property
    def bundle_wait_s(self) -> float:
        """The wait for a bundle added to the default warm-up and cool-down: up to one interval, and three more for a
        queue. A longer queue or an outage can exceed it."""
        return 4.0 * self.bundle_s if self.bundle_slots > 0 else 0.0

    @property
    def quorum_tells(self) -> bool:
        """Whether the time of the quorum tells a content server more than the content's own arrival does (attacks.py). Under
        relay_release it does. With marks it does once the lead time is short: the credential's holds come before the mark, so
        with 5 minutes about 1 credential in 5 reaches C after it, and the quorum is late by as much. With 15 minutes it is 1 in 100."""
        return self.relay_release or (self.release_every_s > 0 and self.release_lead_s < 900.0)

    @property
    def release_wait_s(self) -> float:
        """The longest wait for a release mark, or for a relay release."""
        if self.relay_release:
            return self.release_every_s
        every = max(self.release_every_s, self.delay_every_s * (2 if self.delay_long_miss >= 0 else 1) if self.delay_share > 0 else 0.0)
        return every + self.release_lead_s + (self.delay_drain_s if self.delay_share > 0 else self.release_drain_s) if every > 0 else 0.0

    @property
    def max_delay_s(self) -> float:
        """An upper bound on capture to posting: every hold at its cap, every schedule at its longest wait."""
        cap = lambda m: CAP_FACTOR * m  # noqa: E731
        dev_i = self.dev_content_mean if self.dev_content_i_mean < 0 else self.dev_content_i_mean
        relays = cap(self.relay1_mean) + cap(self.relay2_mean)
        cred = (cap(self.dev_cred_mean) + relays + cap(self.c_hold_mean) + cap(self.v_hold_mean) + 3 * cap(self.fanout_mean)
                + cap(self.gk_mean) + BUNDLE_S * (0 if not self.gk_depart else INCLUSION_MAX if self.gk_inclusion else 1) + BOARD_PUSH_S)
        content = cap(max(self.dev_content_mean, dev_i)) + relays + cap(self.cs_mean)
        return max(cred, content) + (cap(self.pm_mean) if self.post_match else 0.0) + self.reg_bundle_s + self.reg_post_s + 60.0 \
            + self.release_wait_s

    @property
    def address_layer(self) -> bool:
        """True when the wire shows addresses that differ from the identities."""
        return self.addr_share > 1 or self.addr_pool > 1

    @property
    def warmup_s(self) -> float:
        """Scoring starts once traffic in flight is steady."""
        return self.warmup_len if self.warmup_len >= 0 else self.max_delay_s + self.bundle_wait_s

    @property
    def horizon_s(self) -> float:
        """Transactions keep arriving through the cool-down: their packets are candidates for the window's late records."""
        return self.warmup_s + self.measure_s + (self.cooldown_len if self.cooldown_len >= 0
                                                else self.max_delay_s + self.bundle_wait_s)

    @property
    def real_devices(self) -> int:
        return self.devices if self.devices > 0 else max(1, int(round(self.real_rate * INTERVAL_MIN * 60)))

    @property
    def decoy_sources(self) -> int:
        """Decoy identities, each capturing at the real devices' rate per device, so no identity's rate stands out."""
        if self.decoy_rate <= 0:
            return 0
        per_device = self.real_rate / self.real_devices if self.real_rate > 0 else 1.0 / (INTERVAL_MIN * 60)
        return max(1, int(round(self.decoy_rate / per_device / self.decoy_factor)))

    @property
    def edits_per_capture(self) -> float:
        """Mean transactions an edited or unedited capture adds as edits."""
        if self.edit_share <= 0:
            return 0.0
        import math
        lam, m = EDIT_EXTRA_MEAN, EDIT_MAX - 1
        mean_extra = sum(min(k, m) * math.exp(-lam) * lam ** k / math.factorial(k) for k in range(40))
        return self.edit_share * (1.0 + mean_extra)

    def hash_dict(self) -> dict:
        """The fields for a configuration hash: the C3 to C5 options only when they differ from their defaults,
        so a C2 configuration hashes as it did."""
        d = dict(self.__dict__)
        for f in NEW_FIELDS:
            if d[f] == getattr(Config, f):
                del d[f]
        return d

    def with_(self, **kw) -> "Config":
        return replace(self, **kw)


NEW_FIELDS = ("decoy_factor", "workload", "edit_share", "edit_same_source", "quorum_timeout_s", "board_window_s", "grid_off",
              "mark_actor", "mark_mode", "mark_delta", "mark_target", "resub_mean_s", "withhold_share", "withhold_len",
              "withhold_mode", "n_validators", "real_val_split", "decoy_val_split", "candidate", "otc_hold_mean",
              "otc_batch", "otc_refill_at", "cert_expiry_s", "otc_refill_rule", "otc_random_factor",
              "resub_wait_s", "mark_node", "addr_share", "addr_share_decoy", "addr_pool", "addr_pool_decoy", "addr_mode",
              "addr_stay", "rule1", "rule1_skip", "partial_ratio", "post_phase_zero", "rule1_rate",
              "rule1_skip_window", "partial_count", "partial_random", "partial_drop", "diurnal_amp", "filler_workload",
              "batch_min_wait_s", "clock_random_start",
              "bundle_slots", "bundle_s", "bundle_fill", "bundle_skip", "filler_linked", "offline_share", "offline_mean_s", "release_every_s",
              "release_phase_s", "release_lead_s", "delay_share", "delay_every_s", "delay_long_miss",
              "relay_release", "gk_depart", "mark_all", "delay_slots", "delay_phase_s", "delay_drain_s", "delay_batch_s",
              "delay_hold_mean", "release_drain_s", "devices")
