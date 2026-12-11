"""Fast checks of the E6 options (the device decoy mechanism) and its observers."""
import hashlib
from pathlib import Path

import numpy as np
import pytest

from sna import attacks as AT
from sna import decoys as DC
from sna import e6 as E6
from sna import eexp as EE
from sna import experiment as EX
from sna import params as P
from sna import sim as S
from sna import stronger as ST

from test_e import BEFORE, _fingerprint

D = 1168.2274123090758
NEW = ("rule1", "rule1_skip", "partial_ratio", "post_phase_zero", "rule1_rate")


def _cfg(scale=1.0, hours=6.0, **kw):
    return P.Config(real_rate=scale / D, decoy_rate=100 * scale / D, measure_s=hours * 3600, warmup_len=2616.75,
                    cooldown_len=2616.75, **kw)


# --------------------------------------------------------------------------- defaults, hash, seeds
def test_new_fields_leave_the_hash():
    for f in NEW:
        assert f in P.NEW_FIELDS
    d = P.Config().hash_dict()
    assert d == P.Config(rule1=False, rule1_skip=True, partial_ratio=0.0, post_phase_zero=False, rule1_rate=1).hash_dict()
    assert all(f not in d for f in NEW)


@pytest.mark.parametrize("key", [(1, "W0"), (100, "W0"), (1, "W2mis")])
def test_written_out_defaults_give_the_run_bit_for_bit(key):
    R, w = key
    cfg = P.Config(real_rate=R / D, decoy_rate=100 / D, measure_s=2 * 3600, warmup_len=2616.75, cooldown_len=2616.75,
                   workload=w, rule1=False, rule1_skip=True, partial_ratio=0.0, post_phase_zero=False)
    assert _fingerprint(S.simulate(cfg, 3)) == BEFORE[key]


def test_rule1_skip_alone_changes_nothing():
    a, b = S.simulate(_cfg(), 5), S.simulate(_cfg(rule1_skip=False), 5)
    assert _fingerprint(a) == _fingerprint(b)
    assert "self_decoy" not in a.subs


def test_e6_seeds_are_new():
    e6 = {E6.eval_seed(1, k) for k in range(E6.RUNS)}
    assert len(e6) == E6.RUNS
    assert not e6 & {EE.eval_seed(R, k) for R in (1, 100) for k in range(400)}
    assert not e6 & {ST.eval_seed(R, k) for R in (1, 100, 300) for k in range(400)}
    assert not e6 & {EX.traffic_seed(R, k, s) for s in ("c2", "e1") for R in (1, 100, 300) for k in range(100)}
    h = hashlib.sha256(b"sna-e6-eval|R=1|run=0").digest()
    assert E6.eval_seed(1, 0) == int.from_bytes(h[:8], "little") >> 1
    # integer ranges: E6's models and dry runs against every earlier range
    e6_ranges = [(E6.MODEL_SEED0, E6.MODEL_SEED0 + max(E6.SLOT.values()) + 100_000),
                 (E6.dry_seed(1, 0), E6.dry_seed(1, E6.RUNS - 1) + 1)]
    old = [(EX.MODEL_SEED0, EX.MODEL_SEED0 + 1_000_000),                       # C models, rates, dry runs, C5, OTC
           (EE.MODEL_SEED0, EE.MODEL_SEED0 + max(EE.SLOT.values()) + 100_000),  # E2 to E5 models
           (EE.DRY_SEED0, EE.dry_seed(100, 400)),                              # E2 to E5 dry runs
           (EX.E1_DRY_SEED0, EX.E1_DRY_SEED0 + 1000 * 300 + 100),              # E1 dry runs
           (EX.E1_DRY_R1_SEED0, EX.E1_DRY_R1_SEED0 + 1000 * 300 + 100),
           (EX.CAL_SEED0, EX.CAL_SEED0 + EX.CAL_RUNS)]
    for a, b in e6_ranges:
        for c, d in old:
            assert b <= c or d <= a, ((a, b), (c, d))
    assert E6.TIE_SEED not in (EE.TIE_SEED, EE.OTHERS_SEED, EE.SIGN_SEED, EE.PURITY_SEED, EE.BOOT_SEED, EE.GAMMA_SEED)


def test_no_e6_code_reads_the_main_results_folder():
    root = Path(__file__).resolve().parent.parent / "sna"
    assert ("results/" + "C2") not in (root / "e6.py").read_text()


# --------------------------------------------------------------------------- rule 1
def _hour_table(run):
    s = run.subs
    return s["t0"], s["src"], s["self_decoy"]


def test_rule1_without_skip_sends_one_decoy_per_identity_per_hour():
    cfg = _cfg(rule1=True, rule1_skip=False)
    run = S.simulate(cfg, 7)
    t0, src, sd = _hour_table(run)
    hours = int(np.ceil(cfg.horizon_s / 3600))
    ids = np.r_[np.arange(cfg.real_devices), 100_000 + np.arange(cfg.decoy_sources)]
    h = np.floor(t0[sd] / 3600).astype(int)
    for i in ids:
        got = np.sort(h[src[sd] == i])
        full = np.arange(hours)
        last = (hours - 1) * 3600
        # every whole hour once; the last, partial hour only if its draw fell inside the horizon
        assert np.array_equal(got[got < hours - 1], full[:-1]) and (got == hours - 1).sum() <= 1, (i, last)


def test_rule1_skip_drops_exactly_the_hours_with_an_earlier_capture():
    a = S.simulate(_cfg(1 / 6, hours=24, rule1=True, rule1_skip=False), 9)
    b = S.simulate(_cfg(1 / 6, hours=24, rule1=True, rule1_skip=True), 9)
    ta, sa, da = _hour_table(a)
    tb, sb, db = _hour_table(b)
    caps = ~da
    for i in np.unique(sa[da]):
        c = np.sort(ta[caps & (sa == i)])
        for u in ta[da & (sa == i)]:
            h0 = 3600 * np.floor(u / 3600)
            earlier = ((c >= h0) & (c < u)).any()
            kept = np.isclose(tb[db & (sb == i)], u).any()
            assert kept != earlier
    # the skip leaves the captures alone
    assert np.array_equal(ta[~da], tb[~db]) and np.array_equal(sa[~da], sb[~db])


def test_rule1_leaves_the_captures_and_their_records_alone():
    a = S.simulate(_cfg(), 11)
    b = S.simulate(_cfg(rule1=True), 11)
    na = a.subs["t0"].size
    real = ~b.subs["self_decoy"]
    assert real.sum() == na
    for k in ("t0", "src", "decoy", "posted"):
        x, y = a.subs[k], b.subs[k][real]
        assert np.array_equal(x, y, equal_nan=True) if x.dtype.kind == "f" else np.array_equal(x, y), k


def test_a_devices_rule1_decoys_are_never_scored_and_count_as_decoys():
    run = S.simulate(_cfg(rule1=True), 13)
    s = run.subs
    mine = s["self_decoy"] & ~s["decoy"]
    assert mine.any() and (s["src"][mine] < 100_000).all()
    rec = AT.records(run)
    keep = AT.scored_mask(run, rec["sub"])
    assert not mine[rec["sub"][keep]].any()
    assert S.real_capture(s)[rec["sub"][keep]].all()
    # in flight: the real count is the control's (captures and their posting unchanged at exact times)
    ctl = S.simulate(_cfg(), 13)
    assert EX.in_flight(run)[0] == EX.in_flight(ctl)[0]
    f = E6.in_flight3(run)
    assert np.isclose(f["real"] + f["device_decoys"] + f["decoy_population"], sum(EX.in_flight(run)))


# --------------------------------------------------------------------------- rule 2
def test_partials_are_first_hop_packets_with_no_transaction():
    cfg = _cfg(rule1=True, partial_ratio=1.0)
    run = S.simulate(cfg, 15)
    ev, s = run.events, run.subs
    pm = ev["kind"] == S.K_PARTIAL
    assert pm.sum() == 3 * s["t0"].size
    assert np.isin(ev["leg"][pm], (S.CRED1, S.CA1, S.CB1)).all() and (ev["src"][pm] == S.EXT).all()
    j = ev["sub"][pm]
    assert (ev["t_send"][pm] >= s["t0"][j]).all()
    assert np.array_equal(ev["ext_src"][pm], s["src"][j])
    lo, hi = P.PAD_MIN + P.TLS13_OVERHEAD, P.PAD_MAX + P.TLS13_OVERHEAD
    assert ((ev["size"][pm] >= lo) & (ev["size"][pm] <= hi)).all()
    # the wire cannot tell them apart: every partial is a candidate, with no capture
    cand = AT.candidates(run)
    assert (cand["sub"] < 0).sum() == pm.sum()
    # captures_per_source counts first-hop packets / 3, partials included
    src, cnt = DC.captures_per_source(run)
    assert np.isclose(cnt.sum(), 2 * s["t0"].size)


def test_partials_leave_every_transaction_alone():
    a = S.simulate(_cfg(rule1=True), 17)
    b = S.simulate(_cfg(rule1=True, partial_ratio=1.0), 17)
    for k in a.subs:
        x, y = a.subs[k], b.subs[k]
        if k.startswith("ev_"):
            continue                                    # event row numbers shift with the added packets
        assert np.array_equal(x, y, equal_nan=x.dtype.kind == "f"), k


def test_the_oracle_puts_each_partial_in_a_group_of_its_own():
    sub = np.array([4, 4, -1, 4, -1, 7], np.int64)
    g = EE.true_groups(sub)
    assert g[0] == g[1] == g[3] == 4 and g[5] == 7 and g[2] != g[4] and (g[[2, 4]] < 0).all()
    cand = dict(t=np.arange(6.0), dev=np.zeros(6, np.int64), sub=sub)
    cl = EE.clusters(cand, 1e9, inferred=False)
    assert sorted(cl["n"].tolist()) == [1, 1, 1, 3]
    assert np.array_equal(EE.true_groups(np.array([3, 1, 2])), [3, 1, 2])


# --------------------------------------------------------------------------- hourly batch, cells, baseline
def test_phase_zero_posts_on_the_hour():
    run = S.simulate(_cfg(reg_post_s=3600.0, post_phase_zero=True), 19)
    p = run.subs["posted"]
    p = p[np.isfinite(p)]
    assert np.allclose(np.mod(p, 3600.0), 0.0)
    other = S.simulate(_cfg(reg_post_s=3600.0), 19)
    assert not np.allclose(np.mod(other.subs["posted"][np.isfinite(other.subs["posted"])], 3600.0), 0.0)


def test_cells_keep_the_identity_counts_and_set_the_windows():
    assert len(E6.VARIANTS) == 17 and set(E6.ADDENDUM) <= set(E6.VARIANTS)
    for v in E6.VARIANTS:
        cfg = E6.config(v)
        assert cfg.real_devices == 1 and cfg.decoy_sources == 100 and not cfg.address_layer
        law, arm = E6.split(v)
        if E6.hourly(v):
            assert cfg.reg_post_s == 3600.0 and cfg.post_phase_zero
            assert np.isclose(cfg.warmup_s, EE.E_PARAMS["warmup"] + 3480.0)
        else:
            assert cfg.reg_post_s == P.REG_POST_S and cfg.warmup_s == EE.E_PARAMS["warmup"]
        real_per_run = cfg.real_rate * cfg.measure_s
        assert real_per_run >= (100 - 1e-9 if law == "low" else 200 - 1e-9)
    assert E6.config("sess_r1").workload == "W2mis" and E6.config("W0_r12").partial_ratio == 1.0
    for law in ("W0", "low", "sess"):
        c = E6.config(f"{law}_batch")
        assert not c.rule1 and c.partial_ratio == 0 and c.reg_post_s == 3600.0 and c.post_phase_zero
    c = E6.config("low_r1x3")
    assert c.rule1 and c.rule1_rate == 3 and c.rule1_skip and c.reg_post_s == 3600.0 and c.partial_ratio == 0
    assert E6.config("sessm_control").workload == "W2" and not E6.config("sessm_control").rule1
    assert E6.config("sessm_control").reg_post_s == P.REG_POST_S
    c = E6.config("sessm_r1")
    assert c.workload == "W2" and c.rule1 and c.rule1_rate == 1 and c.reg_post_s == 3600.0 and c.post_phase_zero


def test_baseline_scores_the_excess_over_an_address_own_rate():
    class G:
        support = (0.0, 100.0)
    # address 1: steady, one packet every 50 s; address 2: the same, plus a burst of 3 packets in the record's window
    t1 = np.arange(0.0, 10_000.0, 50.0)
    t2 = np.r_[np.arange(25.0, 10_000.0, 50.0), [5_010.0, 5_020.0, 5_030.0]]
    t = np.r_[t1, t2]
    dev = np.r_[np.ones(t1.size, np.int64), np.full(t2.size, 2, np.int64)]
    o = np.argsort(t, kind="stable")
    cand = dict(t=t[o], dev=dev[o])
    labs, scs = E6.baseline_scores(cand, np.array([5_080.0]), G(), 3)
    lab, sc = labs[0], scs[0]
    assert list(lab) == [1, 2] and sc[1] > sc[0]
    # the formula, for address 2: n packets in [u - 100, u), N over the span, the rate from the packets outside
    lo, hi = 5_080.0 - 100.0, 5_080.0
    n = ((t2 >= lo) & (t2 < hi)).sum()
    T0, T1 = t.min(), t.max()
    mu = (t2.size - n) / (T1 - T0 - 100.0) * 100.0
    assert np.isclose(sc[1], n * np.log1p(3 / mu) - 3)


# --------------------------------------------------------------------------- rule1_rate (the addendum)
# fingerprints of seed 23 made with the rule 1 code before rule1_rate existed (one trigger an hour)
BEFORE_RATE = {"w0_r1_batch": "336a8c398faeeea2", "low_r1_skip": "f6cab62dc6b3b399", "low_r1_noskip": "c469a76524230c5d",
               "w0_r12": "b994583a1ab2c439", "w2mis_r1": "4b011ffa84821e01"}
BEFORE_RATE_CFG = {"w0_r1_batch": (1.0, dict(rule1=True, reg_post_s=3600.0, post_phase_zero=True)),
                   "low_r1_skip": (1 / 6, dict(rule1=True)), "low_r1_noskip": (1 / 6, dict(rule1=True, rule1_skip=False)),
                   "w0_r12": (1.0, dict(rule1=True, partial_ratio=1.0)), "w2mis_r1": (1.0, dict(rule1=True, workload="W2mis"))}


@pytest.mark.parametrize("key", list(BEFORE_RATE))
def test_rule1_rate_1_is_the_earlier_rule_bit_for_bit(key):
    sc, kw = BEFORE_RATE_CFG[key]
    assert _fingerprint(S.simulate(_cfg(sc, **kw), 23)) == BEFORE_RATE[key]
    assert _fingerprint(S.simulate(_cfg(sc, rule1_rate=1, **kw), 23)) == BEFORE_RATE[key]


def test_rule1_rate_3_without_skip_sends_three_an_hour():
    cfg = _cfg(1 / 6, rule1=True, rule1_skip=False, rule1_rate=3)
    run = S.simulate(cfg, 29)
    t0, src, sd = _hour_table(run)
    whole = int(cfg.horizon_s // 3600)
    h = np.floor(t0[sd] / 3600).astype(int)
    for i in np.unique(src[sd]):
        cnt = np.bincount(h[src[sd] == i], minlength=whole + 1)
        assert (cnt[:whole] == 3).all()


def test_rule1_rate_3_skip_cancels_the_next_pending_trigger_per_capture():
    """The arms with and without the skip draw the same triggers; with the skip, each capture in an hour cancels the
    next pending trigger after it, one per capture, if one is pending."""
    a = S.simulate(_cfg(1 / 6, hours=24, rule1=True, rule1_skip=False, rule1_rate=3), 31)
    b = S.simulate(_cfg(1 / 6, hours=24, rule1=True, rule1_skip=True, rule1_rate=3), 31)
    ta, sa, da = _hour_table(a)
    tb, sb, db = _hour_table(b)
    for i in np.unique(sa[da]):
        trig = np.sort(ta[da & (sa == i)])
        caps = np.sort(ta[~da & (sa == i)])
        want = []
        for h in np.unique(np.floor(trig / 3600)):
            u = trig[np.floor(trig / 3600) == h]
            alive = np.ones(u.size, bool)
            for c in caps[np.floor(caps / 3600) == h]:
                nxt = np.nonzero(alive & (u > c))[0]
                if nxt.size:
                    alive[nxt[0]] = False
            want += list(u[alive])
        got = np.sort(tb[db & (sb == i)])
        assert np.allclose(got, np.sort(want))
    assert np.array_equal(ta[~da], tb[~db])
