"""Checks of the H series: the current design (PREDICTIONS_H.md), its attackers and the one command. The G series does not change."""
import copy
import hashlib
import json
import math
import subprocess

import numpy as np
import pytest

from sna import attacks as AT
from sna import f as F
from sna import g as G
from sna import gscore as GS
from sna import h as H
from sna import hclass as HC
from sna import hscore as HS
from sna import params as P
from sna import runner as RN
from sna import sim as S

NEW = dict(mark_all=False, delay_slots=0, delay_phase_s=-1.0, delay_drain_s=0.0, delay_batch_s=60.0, delay_hold_mean=-1.0, devices=0)
SEED = 2_530_000_000                             # scratch seeds of these tests
_R = {}


def _run(cell="H1_single", N=30, k=0, **kw):
    key = (cell, N, k, tuple(sorted(kw.items())))
    if key not in _R:
        _R[key] = S.simulate(H.config(cell, N).with_(**kw), SEED + k)
    return _R[key]


def _days(N=20, **kw):
    """Devices over a few days, some with the delay setting on: one daily mark at least, with its full queue."""
    return _run("H1_single", N, 1, measure_s=1.5 * 86400, warmup_len=30 * 3600.0, cooldown_len=28 * 3600.0, delay_share=0.5, **kw)


# --------------------------------------------------------------------------- the G series reproduces exactly
def _dig(x, m=None):
    top = m is None
    m = m or hashlib.sha256()
    if isinstance(x, dict):
        for k in sorted(x, key=str):
            m.update(str(k).encode())
            _dig(x[k], m)
    elif isinstance(x, (list, tuple)):
        for y in x:
            _dig(y, m)
    elif isinstance(x, np.ndarray):
        m.update(str((x.dtype.str, x.shape)).encode())
        m.update(np.ascontiguousarray(x).tobytes())
    else:
        m.update(repr(x).encode())
    return m.hexdigest()[:16] if top else None


# made with the code of main before the H series (2d1c1fd): the run of seed 77, and the settings hash of the cell
BEFORE = {"G1_bundle_mixed|10": ("7ba0788725b556ef", "e06320112fb5d635"),
          "G1_none_mixed|30": ("f9cdad13985c59b9", "7dedc49637f8d5e2"),
          "G1_fmech_mixed_decoys|30": ("76c8d38f9a955116", "b9e8d8ff2fb03822"),
          "G1_no_mark|30": ("3504d533b38b5832", "a19d45bd10d4f5e0"),
          "G2_off5_delay_1d|30": ("c7e3bab6af1709f7", "0e378eec5585c1fc"),
          "G5_unlinked_decoys|10": ("e955ab2bc2d756a0", "53807311e9ffaebe"),
          "G7_small|30": ("6daffedf7ecf2746", "69c2cb48f3f13d18"),
          "G8_B_one|30": ("66eb4967d762ab97", "4fdf429c3719857d"),
          "G8L_L_one|30": ("77ccda270ebb56c4", "ad7636537e6fe625")}


@pytest.mark.parametrize("key", list(BEFORE))
def test_g_runs_reproduce_bit_for_bit(key):
    cid, R = key.split("|")
    run = S.simulate(G.config(cid, int(R)), 77)
    assert G.job_hash(cid, int(R)) == BEFORE[key][1]
    if np.__version__ != "2.4.6":
        pytest.skip("the fingerprints were made with numpy 2.4.6")
    assert _dig([run.events, run.subs, run.bundles or 0]) == BEFORE[key][0]


def test_the_new_options_are_off_by_default():
    assert P.Config(**NEW).hash_dict() == P.Config().hash_dict() and all(f in P.NEW_FIELDS for f in NEW)
    for c in G.CELLS:
        cfg = G.config(c.id, c.Rs[0])
        assert all(getattr(cfg, k) == v for k, v in NEW.items()), c.id


# --------------------------------------------------------------------------- the design
def test_devices_are_set_directly():
    for N in H.CROWDS:
        cfg = H.config("H1_single", N)
        assert cfg.real_devices == N and math.isclose(cfg.real_rate, N * 3 / 3600)
    assert H.config("H1_decoys", 10).decoy_sources == 103
    run = _run()
    assert run.bundles["ids"].size == 30 and run.subs["src"].max() == 29
    rate = np.mean([_run(k=k).bundles["captures"].sum() / (30 * _run(k=k).cfg.horizon_s / 3600) for k in range(4)])
    assert 1.5 < rate < 5.0


def _kinds(run):
    """Per identity and bundle: the submissions with an ordinary and with a 24-hour mark."""
    s, b = run.subs, run.bundles
    d = np.searchsorted(b["ids"], s["src"])
    k = np.round((s["dep"] - b["T"][d, 0]) / run.cfg.bundle_s).astype(int)
    out = np.zeros((2,) + b["T"].shape, int)
    np.add.at(out, (s["kind"].astype(int), d, k), 1)
    return out


@pytest.mark.parametrize("run", [lambda: _run(), lambda: _days(), lambda: _run("H1_decoys", 10), lambda: _run("H2_off5_7d", 30, measure_s=86400.0)])
def test_every_bundle_of_every_device_has_8_ordinary_and_2_daily_marks(run):
    run = run()
    n, sent = _kinds(run), run.bundles["sent"]
    assert sent.sum() > 500 and (n[0][sent] == 8).all() and (n[1][sent] == 2).all() and n[:, ~sent].sum() == 0


def test_the_marks_are_where_the_design_puts_them():
    run = _days()
    s, clock = run.subs, run.clock0
    for kind, every, phase in ((False, 900.0, 300.0), (True, 86400.0, 43500.0)):
        z = s["kind"] == kind
        ahead = s["release"][z] - s["dep"][z]
        assert np.allclose(np.mod(s["release"][z] + clock - phase, every), 0.0) and (ahead >= 900.0 - 1e-6).all() and (ahead < 900.0 + every).all()
    assert {int((m + clock) % 3600 / 60) for m in s["release"][~s["kind"]]} == {5, 20, 35, 50}


def test_a_capture_takes_a_place_of_its_devices_own_kind_up_to_the_capacity():
    run = _days(real_rate=20 * 12 / 3600)                                      # 12 captures an hour: queues form
    s, b, on = run.subs, run.bundles, run.bundles["delayed"]
    own = S.real_capture(s)
    assert 0 < on.sum() < 20 and (s["kind"][own] == on[s["src"][own]]).all()
    assert b["real"][on].max() == 2 and b["real"][~on].max() == 8              # 192 a day, and 32 an hour
    assert H.places_h(H.config("H1_single", 10)) == 32.0 and 24 * H.places_h(H.config("H1_delay", 10)) == 192.0
    for d in range(20):                                                        # first in, first out, and it waits only behind full bundles
        q = np.nonzero(own & (s["src"] == d))[0]
        q = q[np.argsort(s["t0"][q])]
        assert (np.diff(s["dep"][q]) >= 0).all()
        k = np.round((s["dep"][q] - b["T"][d, 0]) / 900).astype(int)
        first = np.floor((s["t0"][q] - b["T"][d, 0]) / 900).astype(int) + 1
        cap = 2 if on[d] else 8
        assert all((b["real"][d, i:j] == cap).all() for i, j in zip(first, k))


def _holds(run):
    """Per path: when each packet reached its second relay, and when that relay sent it on."""
    s, ev = run.subs, run.events
    return [(name, ev["t_arr"][s[e][:, 1]], ev["t_send"][s[e][:, 2]]) for name, e in (("B", "ev_cred"), ("E", "ev_ca"), ("H", "ev_cb"))]


def test_all_three_second_relays_hold_to_the_mark_and_then_by_themselves():
    for run in (_run(), _days()):
        s, waits = run.subs, []
        for name, arr, out in _holds(run):
            assert (out >= s["release"]).all(), name                          # nothing leaves before its mark
            z = ~s["kind"] & (arr <= s["release"])
            assert z.sum() > 0.99 * (~s["kind"]).sum()                         # 15 minutes are enough to reach the relay
            w = (out - s["release"])[z]
            assert abs(w.mean() - 300.0) < 25.0 and w.max() < 911.0, name
            waits.append(w)
        from scipy.stats import ks_2samp
        assert ks_2samp(waits[0], waits[1]).pvalue > 1e-4 and ks_2samp(waits[1], waits[2]).pvalue > 1e-4     # the same on every path


def test_c_f_and_i_never_get_a_mark():
    run = _days()
    s, ev = run.subs, run.events
    for role in "ABDEGH":
        assert np.array_equal(S.mark_read(run, role), s["release"])
    for role in ("C", "F", "I", "V", "GK"):
        assert S.mark_read(run, role) is None
    # and they do nothing that depends on one: from the arrival of the verdict C's fan-out is its own three draws and no more
    wait = np.sort(s["gk_send"], 1)[:, 0] - s["cv2_a"]
    assert (wait > 0).all() and wait.max() < 61.0
    changed = S.simulate(run.cfg.with_(mark_all=True), SEED + 1)
    assert np.array_equal(changed.subs["gk_send"], s["gk_send"])
    assert (np.sort(s["gk_send"], 1)[:, 2] - s["cv2_a"]).max() < 3 * 61.0 and (s["cv1_s"] - s["arr_c"]).max() < 101.0
    assert (ev["t_send"][s["ev_cred"][:, 2]] >= s["release"]).all()            # the credential comes after its mark, not before


def test_the_delayed_queue_empties_in_batches_within_the_hour():
    run = _days()
    q, s, ev = run.queues, run.subs, run.events
    assert np.unique(q["relay"]).size == P.N_NODES and (q["last"] - q["mark"] <= 3600.0 - 60.0 + 1e-6).all()
    full = q["queue"] >= 60
    assert full.any() and (q["batch"] == np.ceil(q["queue"] / 60)).all()
    late = s["kind"]
    seen = 0
    for (name, arr, out), role in zip(_holds(run), "BEH"):
        assert (out[late] - s["release"][late]).max() < 3600.0 + 911.0
        seen += (arr[late] <= s["release"][late]).sum()
    assert seen == q["queue"].sum() and q["queue"].sum() > 0.99 * 3 * late.sum()          # every delayed packet passed through a queue
    assert np.isfinite(ev["t_arr"][s["ev_ca"][late, 2]]).all()


def test_a_queue_is_drained_in_random_order_and_equal_batches():
    rng = np.random.default_rng(5)
    relay, mark = np.repeat([3, 7, 9], [6000, 45, 121]), np.repeat([900.0, 900.0, 87300.0], [6000, 45, 121])
    t, tab = S._drain(rng, relay, mark, 3600.0, 60.0)
    assert dict(zip(tab["relay"], tab["batch"])) == {3: 100, 7: 1, 9: 3} and dict(zip(tab["relay"], tab["queue"])) == {3: 6000, 7: 45, 9: 121}
    for r in (3, 7, 9):
        z = relay == r
        n = np.bincount(((t[z] - mark[z]) / 60).round().astype(int))
        assert (n[:-1] == tab["batch"][tab["relay"] == r][0]).all() and 0 < n[-1] <= n[0] and n.size <= 60
    big = t[relay == 3]
    assert abs(np.corrcoef(np.arange(6000), big)[0, 1]) < 0.05                 # the place in the queue says nothing
    again, _ = S._drain(np.random.default_rng(6), relay, mark, 3600.0, 60.0)
    assert not np.array_equal(again, t)


def test_the_order_of_release_does_not_follow_the_order_of_arrival():
    run = _days()
    s = run.subs
    arr, out, node, mk = (np.concatenate(x) for x in zip(*((a[s["kind"]], o[s["kind"]], s[r][s["kind"]], s["release"][s["kind"]]) for (_, a, o), r in zip(_holds(run), "BEH"))))
    c = [np.corrcoef(arr[z], out[z])[0, 1] for x in range(P.N_NODES) for m in np.unique(mk) if (z := (node == x) & (mk == m)).sum() > 100]
    assert len(c) >= 15 and abs(np.mean(c)) < 0.03 and np.max(np.abs(c)) < 0.35


def test_the_match_window_is_two_hours_and_nothing_real_misses_it():
    run = _days()
    s, own = run.subs, S.real_capture(run.subs)
    assert run.cfg.quorum_timeout_s == 7200.0
    gap = np.r_[s["known_f"] - s["arr_f"], s["known_i"] - s["arr_i"]][np.r_[own, own]]
    assert gap.max() > 1800.0                                                  # with 30 minutes, records would be lost
    assert gap.max() < 7200.0 and np.isfinite(s["posted"][own]).all()
    short = S.simulate(run.cfg.with_(quorum_timeout_s=1800.0), SEED + 1)
    assert (~np.isfinite(short.subs["posted"][own])).sum() > 0
    assert not np.isfinite(s["posted"][s["filler"]]).any()                     # filler still makes no record


def test_no_mark_keeps_everything_but_the_mark():
    a, b = _run("H1_single", 30), _run("H3_no_mark", 30)
    assert np.array_equal(a.subs["t0"], b.subs["t0"]) and np.array_equal(a.subs["kind"], b.subs["kind"]) and b.queues is None
    assert "release" not in b.subs and "release" in a.subs
    for (_, arr, out), (_, arr_a, _) in zip(_holds(b), _holds(a)):
        assert (out - arr).max() < 911.0 and np.array_equal(arr, arr_a) or (out - arr).max() < 911.0


# --------------------------------------------------------------------------- the attackers
_M = {}


def _models(cell):
    if cell not in _M:
        _M[cell] = HS.build_models(H.model_config(H.config(cell, 30)), SEED + 100_000, 6)
    return _M[cell]


@pytest.mark.parametrize("cell", ["H1_single", "H1_delay"])
def test_the_timing_models_match_runs_of_the_design_with_filler(cell):
    m, acc = _models(cell), {}
    for k in range(3 if cell == "H1_single" else 1):
        run = _run(cell, 30, 20 + k) if cell == "H1_single" else _run(cell, 30, 20)
        HS._samples(run, acc)
    x = {k: np.concatenate(v) for k, v in acc.items()}

    def dist(pdf, z):
        z = np.sort(z)
        e = pdf.lo + pdf.bw * np.arange(pdf.logd.size + 1)
        c = np.r_[0.0, np.cumsum(np.exp(pdf.logd) * pdf.bw)]
        return np.abs(np.searchsorted(z, e) / z.size - c / c[-1]).max()
    for p, k in dict(g="y", gV="gV", cs_q="cs_x", gk_q="gk_x", c_q="c_x", sr_q="sr_x").items():
        assert dist(m.pdf[p], x[k]) < 0.1, p


def _loose(ev_run, m, cfg):
    ev = HS.evidence(ev_run)
    return ev, HS.Trace(ev_run, ev, HS.Bundles(ev_run, ev), m, HS.places(cfg) / cfg.bundle_slots)


@pytest.mark.parametrize("cell", ["H1_single", "H1_delay"])
def test_the_trace_expects_each_true_frame_where_it_is(cell):
    run, m = _run(cell, 30, 20), _models(cell)
    s, cfg = run.subs, run.cfg
    ev, tr = _loose(run, m, cfg)
    size = tr.back(np.ones(tr.y.size))
    mid = (ev.t > 5000) & (ev.t < cfg.horizon_s - (9000 if cell == "H1_single" else 100_000))
    assert abs(np.median(size[mid]) - 2.0) < 0.05                              # one frame from F and one from I
    assert np.isclose(tr.y.sum(), 2 * np.isfinite(s["posted"]).sum())
    own = np.nonzero(S.real_capture(s) & np.isfinite(s["posted"]))[0]
    own = own[AT.scored_mask(run, own)][:200]
    d, seen = np.searchsorted(ev.ids, s["src"][own]), []
    for i, dv in zip(own, d):
        j = np.nonzero((ev.dev == dv) & (np.abs(ev.t - s["dep"][i]) < 1.0))[0][0]
        slot = tr.b.slot[j]
        for node, reg in ((s["F"][i], s["reg_f"][i]), (s["I"][i], s["reg_i"][i])):
            k = int(round((reg - run.reg_phase) / cfg.reg_bundle_s)) - tr.s0[slot]
            seen.append(0 <= k < tr.step.shape[3] and (tr.at[j] * tr.step[slot, :, node, k]).sum() > 1e-7)
    assert np.mean(seen) > 0.99


def test_the_trace_agrees_with_the_every_link_observer_of_the_g_series():
    """Without the delay setting both follow the same packets. The old attacker is told to ignore the kinds and the credentials."""
    m, lag = _models("H1_single"), GS.reg_lag(H.model_config(H.config("H1_single", 30)), [SEED + 200_000])
    c = []
    for k in range(6):
        run = _run("H1_single", 10, 40 + k)
        ev, tr = _loose(run, m, run.cfg)
        old = copy.copy(run)
        old.cfg = run.cfg.with_(mark_all=False, delay_slots=0, delay_every_s=43200.0)
        el = GS.EveryLink(old, ev, lag)
        lam, ref = tr.fit(), el.fit()
        b = run.bundles
        table = lambda t, dev, x: np.bincount(dev * b["T"].shape[1] + np.round((t - b["T"][dev, 0]) / 900).astype(int), weights=x, minlength=b["T"].size).reshape(b["T"].shape)  # noqa: E731
        ok = (b["T"] > 5000) & (b["T"] < run.cfg.warmup_s + run.cfg.measure_s)
        assert ev.t.size == b["sent"].sum() and (ev.n == 30).all()              # one group for every bundle
        c.append(np.corrcoef(table(ev.t, ev.dev, lam)[ok], table(el.t, el.dev, ref)[ok])[0, 1])
    assert np.mean(c) > 0.7, c


def test_the_second_relay_learns_the_kind_and_whom_a_packet_can_come_from():
    run, m = _run("H1_single", 30, 20), _models("H1_single")
    ev = HS.evidence(run)
    r = HS.SecondRelay(run, ev, ev.us, m, HS.Bundles(run, ev), 0.8)
    s = run.subs
    X = 4
    a, tick, e, left, mark, kind, filler = r.held(X)
    assert a.size == sum((s[x] == X).sum() for x in "BEH") and (a != X).all()
    assert np.array_equal(np.sort(mark), np.sort(np.concatenate([s["release"][s[x] == X] for x in "BEH"])))
    # the true device is among those it takes for possible, and gets more than an even share
    dev = np.concatenate([s["src"][s[x] == X] for x in "BEH"])
    share = np.array([r.who[a[i]][min(tick[i], r.A - 1), dev[i]] for i in range(0, a.size, 7)])
    assert (share > 0).mean() > 0.99 and share.mean() > 1.5 / 30
    x = r.extra(X)
    assert x.shape == (ev.us.size, 30) and np.isfinite(x).all() and np.abs(x).sum() > 0


def test_every_attacker_catches_recognizable_filler_and_none_does_without_it():
    from sna.h import REG, score_run
    m = _models("H1_single")
    hit = {}
    for cell, seeds in (("H3_control", range(4)), ("H1_single", range(4))):
        for k in seeds:
            rec = score_run(_run("H1_single", 100, 60 + k), REG[cell], m, None, None, [1, k])
            for v in HS.ALL_V:
                t = GS.tally(rec, v)
                h = hit.setdefault((cell, v), [0.0, 0.0])
                h[0] += t[1].sum()
                h[1] += t[0].sum()
    rate = {k: a / b for k, (a, b) in hit.items()}
    for v in HS.ALL_V:
        assert rate["H3_control", v] > 0.03, (v, rate["H3_control", v])         # a guess is 1%
        assert rate["H1_single", v] < 0.03, (v, rate["H1_single", v])


def test_all_attackers_run_with_the_delay_setting_and_missed_bundles():
    cfg = H.config("H2_delay_off5_7d", 30).with_(measure_s=2 * 86400.0)
    run, m = S.simulate(cfg, SEED + 80), _models("H1_delay")
    wt = HS.bundle_weights(cfg.with_(measure_s=86400.0, bundle_fill=False), [SEED + 300_000])
    rec = H.score_run(run, H.REG["H2_delay_off5_7d"], m, wt, None, [2, 1])
    assert set(rec["linked"]) == set(H.LINKERS) | {"observer_informed", "validator_informed"} and set(rec["linked"]["every_link"]) == set(H.KS)
    n, hits, d, h = rec["linked"]["second_relay"][20]
    assert n == d.size == h.size > 30 and hits == h.sum()
    assert all(rec["linked"][v][5][0] == rec["linked"]["observer"][5][0] for v in rec["linked"])
    f = HS.bundle_features(run)
    sent = run.bundles["sent"]
    assert (f[sent] >= 0).all() and (f[~sent] == -1).all()
    after = np.array([wt[c] for c in range(0, 6)])                             # more captures wait after an outage
    assert np.isfinite(after).all() and np.isfinite(wt).all()


def test_detail_adds_the_named_device_and_the_confidence_and_changes_nothing():
    """linked(detail=True) of both modules: the same decisions and hits, no other random draw, and the softmax of the summed score."""
    from sna import params as P
    cfg = H.config("H2_delay_off5_7d", 30).with_(measure_s=2 * 86400.0)
    run, m = S.simulate(cfg, SEED + 81), _models("H1_delay")
    wt = HS.bundle_weights(cfg.with_(measure_s=86400.0, bundle_fill=False), [SEED + 300_000])
    sc = HS.scores(run, m, H.LINKERS, 0.0, np.random.default_rng(5), wt, [0, 7, 12])
    Ks = (1, 5, 50)
    ra, rb = np.random.default_rng(9), np.random.default_rng(9)
    plain, more = HS.linked(run, sc, Ks, ra), HS.linked(run, sc, Ks, rb, detail=True)
    assert ra.bit_generator.state == rb.bit_generator.state
    assert set(plain) == set(more) == set(H.LINKERS) | {"observer_informed", "validator_informed"}
    for v in plain:
        for K in Ks:
            a, b = plain[v][K], more[v][K]
            assert len(a) == 4 and len(b) == 6 and a[:2] == b[:2]
            assert np.array_equal(a[2], b[2]) and np.array_equal(a[3], b[3]) and a[3].dtype == b[3].dtype
            _, _, d, h, named, conf = b
            assert named.size == conf.size == d.size > 30 and np.array_equal(named == d, h == 1)
            assert (conf >= 1 / 30 - 1e-12).all() and (conf <= 1 + 1e-12).all()             # the named device has the highest share
        assert np.median(more[v][50][5]) >= np.median(more[v][1][5])                         # more records, more confidence
    # gscore alone, with its own defaults
    v = ["observer", "content_server"]
    a, b = (GS.linked(run, sc, v, (1, 5), np.random.default_rng(3), **k) for k in ({}, dict(detail=True)))
    assert all(np.array_equal(a[x][K][3], b[x][K][3]) and len(a[x][K]) == 4 for x in v for K in (1, 5))
    # the confidence is the softmax over all devices, and tied devices share it
    t = np.array([1.0, 3.0, 2.0, 3.0])
    x, c = GS.stated(t, np.array([0, 3, 1, 2]))
    assert x == 3 and abs(c - np.exp(3.0) / np.exp(t).sum()) < 1e-15
    assert GS.stated(np.zeros(8), np.arange(8)[::-1]) == (7, 0.125) and P.N_NODES > 12


def _fake_link_runs(rng, runs=12, N=6):
    out = []
    for k in range(runs):
        n = int(rng.integers(4, 9)) * 3
        d, named = rng.integers(0, N, n), rng.integers(0, N, n)
        named = np.where(rng.random(n) < 0.4, d, named)
        conf = np.round(rng.random(n), 1) + 0.05                                              # many equal ones
        out.append(dict(run=k, missed=np.r_[0.2, 0.3, np.zeros(N - 2)] if k % 3 else np.r_[0.2, np.zeros(N - 1)],
                        linked=dict(observer={5: (n, int((named == d).sum()), d, (named == d).astype(np.int8), named, conf)})))
    return out


def test_the_statistics_of_linkconf_against_a_plain_count():
    import check_h as C
    recs = _fake_link_runs(np.random.default_rng(4))
    nr = len(recs)
    M = np.stack([np.bincount(q, minlength=nr) for q in np.random.default_rng(1).integers(0, nr, (300, nr))]).astype(float)
    got = C.link_stats(recs, "observer", 5, M)

    def plain(rs):                                                                            # straight from the definitions
        x = [np.concatenate([r["linked"]["observer"][5][i] for r in rs]) for i in range(2, 6)]
        d, h, named, conf = x
        g = [r["missed"] > 0.10 for r in rs]
        own, nam = (np.concatenate([q[r["linked"]["observer"][5][i]] for q, r in zip(g, rs)]) for i in (2, 4))
        pick = np.concatenate([np.full(r["linked"]["observer"][5][2].size, 1 / q.sum()) for q, r in zip(g, rs)])
        a, b = conf[h == 1], conf[h == 0]
        auc = np.mean([(p > q) + 0.5 * (p == q) for p in a for q in b])
        m, left, right = max(1, round(0.25 * h.size)), max(1, round(0.25 * h.size)), 0.0
        for c in sorted(set(conf), reverse=True):
            z = conf == c
            take = min(left, z.sum())
            right, left = right + take * h[z].mean(), left - take
        return dict(auc=auc, right=h.mean(), top=right / m, own=own.mean(), nam=nam.mean(), then=h[nam].mean(), caught=h[own].mean(), pick=pick[own].mean(),
                    mr=np.median(a), mw=np.median(b))
    p, o = plain(recs), got["over10"]
    for x, y in ((got["auc"][0], p["auc"]), (got["right"][0], p["right"]), (got["top"][3]["right"][0], p["top"]), (o["share_of_decisions"][0], p["own"]), (o["names_one"][0], p["nam"]),
                 (o["right_when_named"][0], p["then"]), (o["own_named"][0], p["caught"]), (o["random_pick"][0], p["pick"]), (got["median_right"][0], p["mr"]), (got["median_wrong"][0], p["mw"])):
        assert abs(x - y) < 1e-9
    # the intervals: the same resamples of whole runs, counted plainly
    B = [plain([recs[i] for i in np.repeat(np.arange(nr), m.astype(int))]) for m in M]
    for x, k in ((got["auc"], "auc"), (got["right"], "right"), (o["names_one"], "nam"), (o["right_when_named"], "then"), (o["own_named"], "caught"), (o["random_pick"], "pick")):
        assert np.allclose(x[1:], np.percentile([b[k] for b in B], [2.5, 97.5]), atol=1e-9)
    assert np.allclose(got["top"][3]["right"][1:], np.percentile([b["top"] for b in B], [2.5, 97.5]), atol=0.02)      # a share of the guesses, not rounded to whole ones
    # one run and only wrong guesses: no ROC area, and no failure
    r = recs[0]["linked"]["observer"][5]
    z = C.link_stats([dict(recs[0], linked=dict(observer={5: (r[0], 0, r[2], r[3] * 0, (r[2] + 1) % 6, r[5])}))], "observer", 5, np.ones((10, 1)))
    assert np.isnan(z["auc"][0]) and np.isnan(z["median_right"][0]) and z["right"][0] == 0


def test_the_filler_test_sees_the_marks_only_where_a_party_reads_them():
    run, m = _run("H3_filler", 100, 0), _models("H1_single")
    v, base = HC.Views(run, m), HC.GC.Views(run, m)
    for p, more in dict(first_relay=1, second_relay=2, content_server=0, network=0).items():
        assert v.units(p)["X"].shape[1] == base.units(p)["X"].shape[1] + more, p
    u = v.units("second_relay")
    assert set(np.unique(u["X"][:, -2])) == {0.0, 1.0} and np.array_equal(u["X"][:, -2] > 0, u["kind"])
    val = v.units("validator")
    assert not val["kind"].any() and val["X"].shape[0] == (~run.subs["kind"]).sum()


# --------------------------------------------------------------------------- the servers' load
def test_the_daily_release_shows_in_the_servers_load():
    run = _run("H2_off5_7d", 30, 3, measure_s=2.5 * 86400.0)
    a = H.server_load(run)
    assert a["days"] >= 1
    for role, legs in H.ROLES.items():
        p = a[role]["profile"]
        z = np.isin(run.events["leg"], legs)
        assert p.sum() <= z.sum() and p[:75].mean() > 4 * p[120:].mean() and a[role]["servers"] <= 17
    rows = list(H.load_rows([dict(load=a)], {}))
    assert {r["role"] for r in rows} == {"credential", "content"} and all(5 < r["times"] < 14 and 3 < r["release_times"] < r["times"] for r in rows)


# --------------------------------------------------------------------------- the one command
def _repo(tmp_path):
    def git(*a):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false", *a], cwd=tmp_path, check=True, capture_output=True)
    git("init", "-q")
    return git


def test_it_refuses_to_start_without_committed_predictions(tmp_path, monkeypatch):
    git, p = _repo(tmp_path), tmp_path / "PREDICTIONS_H.md"
    monkeypatch.setattr(H, "PREDICTIONS", p)
    monkeypatch.setattr(H, "run", lambda *a, **k: pytest.fail("it started"))
    out = tmp_path / "results" / "H"
    for text, word in ((None, "missing"), ("a", "not committed"), ("b", "changes that are not committed")):
        if text:
            p.write_text(text)
        assert word in H.committed(p)
        with pytest.raises(SystemExit, match=word):
            H.all_(out)
        assert not out.exists()
        if text == "a":
            git("add", "PREDICTIONS_H.md")
            git("commit", "-qm", "x")
    git("add", "PREDICTIONS_H.md")
    assert "not committed" in H.committed(p)                                   # staged is not committed
    git("commit", "-qm", "y")
    assert H.committed(p) is None


def _fake(monkeypatch, tmp_path, bad=()):
    """The runner with stand-ins for the models and the runs, so that its own rules can be tested in seconds."""
    monkeypatch.setattr(H, "_models_job", _no_models)
    monkeypatch.setattr(H, "work", _fake_work)
    monkeypatch.setenv("H_TEST_BAD", json.dumps(list(bad)))
    monkeypatch.setenv("H_TEST_LOG", str(tmp_path / "calls.txt"))


def _no_models(out, cid, N):
    return 0.0


def _fake_work(out, cid, N, k):
    import os
    with open(os.environ["H_TEST_LOG"], "a") as f:
        f.write(f"{cid} {N} {k}\n")
    for c, how in json.loads(os.environ["H_TEST_BAD"]):
        if c == cid and k == 1:
            if how == "die":
                os._exit(9)
            raise RuntimeError("planted")
    return H.rec_name(cid, N), dict(run=k, sim_seconds=0.01, score_seconds=0.01)


@pytest.fixture
def forked():
    import multiprocessing
    if multiprocessing.get_start_method() == "spawn":
        pytest.skip("the stand-ins need forked workers")


def test_a_failed_cell_does_not_stop_the_others_and_a_restart_repeats_nothing(tmp_path, monkeypatch, forked):
    _fake(monkeypatch, tmp_path, [("H1_decoys", "raise"), ("H3_control", "die")])
    said = []
    kw = dict(runs=3, workers=2, memory=64, tables=False, say=said.append)
    failed = {}
    for e in H.EXPERIMENTS:
        failed.update(H.run(tmp_path / "o", [e], **kw))
    assert {c for c, _ in failed} == {"H1_decoys", "H3_control"} and "planted" in failed["H1_decoys", 10] and "killed" in failed["H3_control", 100]
    for cid, N in H.select():
        got = RN.done_runs(tmp_path / "o", H.rec_name(cid, N))
        assert got == {0, 1, 2} if cid not in ("H1_decoys", "H3_control") else 1 not in got, (cid, N, got)
    assert any("left" in x for x in said) and any("FAILED" in x for x in said)
    calls = (tmp_path / "calls.txt").read_text().splitlines()
    _fake(monkeypatch, tmp_path)                                               # repaired, and started again
    assert not any(H.run(tmp_path / "o", [e], **kw) for e in H.EXPERIMENTS)
    new = (tmp_path / "calls.txt").read_text().splitlines()[len(calls):]
    assert {x.split()[0] for x in new} == {"H1_decoys", "H3_control"}
    assert all(RN.done_runs(tmp_path / "o", H.rec_name(*x)) == {0, 1, 2} for x in H.select())


def test_all_goes_on_after_an_experiment_breaks_and_lists_it(tmp_path, monkeypatch, capsys):
    ran = []

    def broken(out, exps, **k):
        ran.append(exps[0])
        if exps == ["H1"]:
            raise RuntimeError("planted")
        return {("H2_off5_7d", 30): "run 4: planted"} if exps == ["H2"] else {}
    monkeypatch.setattr(H, "run", broken)
    monkeypatch.setattr(H, "committed", lambda: None)
    monkeypatch.setattr(H, "write_tables", lambda out: ran.append("tables"))
    monkeypatch.setattr(H, "judge", lambda out, say, dry: ran.append("judge"))
    assert H.all_(tmp_path / "H") == 2 and ran == ["H1", "H2", "H3", "tables", "judge"]
    text = capsys.readouterr().out
    assert "H2_off5_7d, 30: run 4: planted" in text and "H1, all: RuntimeError: planted" in text
    assert (tmp_path / "H" / "run_log.txt").read_text() == text


def test_workers_follow_the_memory():
    big, small = ("H2_delay_off5_7d", 300), ("H1_single", 10)
    s = H.slots_of([big, small], 12, 26.0)
    assert s[big] == 2 and s[small] == 12 and H.slots_of([big], 12, 4.0)[big] == 1
    assert 9.6 < H.need_gb(*big) < 13.0


def test_the_cells_and_their_runs_follow_the_g_cells_they_replace():
    assert [c.id for c in H.CELLS if c.exp == "H1"] == ["H1_single", "H1_decoys", "H1_delay"] and set(H.HS.ALL_V) >= set(G.ALL_V)
    at = {10: 10, 30: 30, 100: 100, 300: 300}
    for c in H.CELLS:
        for N in c.Ns:
            n = {G.REG[r].runs_at(at[N]) for r in c.replaces.split(", ") if r and at[N] in G.REG[r].Rs}
            assert not n or c.runs_at(N) in n, (c.id, N, n)
            assert c.runs_at(N) == max(n, default=c.runs_at(N)), (c.id, N)
    seeds = [H.eval_seed(N, k) for N in H.CROWDS for k in range(1000)]
    assert len(set(seeds)) == 4000 and not set(seeds) & {G.eval_seed(R, k) for R in G.G1_R for k in range(1000)}
    assert H.MODEL_RUNS == 80 and all(c.opts.get("window") == 7 * 86400.0 for c in H.CELLS if c.exp == "H2")


def test_ties_are_broken_anew_for_every_batch():
    ev, L = np.arange(400) % 7, np.zeros((400, 5))
    L[:, 0] = -1.0
    sc = {"_ev": ev, "observer": (L, np.full(400, -1))}
    H.break_ties(sc, np.random.default_rng(1))
    p, conf = GS._pick(sc["observer"][0], np.arange(5))
    n = np.bincount(p, minlength=5)
    assert n[0] == 0 and (n[1:] > 60).all() and sc["_ev"] is ev and np.abs(conf - 1 / (4 + np.exp(-1))).max() < 1e-5


# --------------------------------------------------------------------------- the judge
def _table(**change):
    """Rows in which every prediction holds, for every cell. change: {(kind, cell, N, ...): fields}, to break one."""
    import judge_h as J
    rows = []
    for c in H.CELLS:
        for N in c.Ns:
            g, base = 1.0 / (N + (103 if c.decoys else 0)), dict(cell=c.id, N=N)
            bad = c.id in ("H3_control", "H3_none")
            for v in J.NINE + tuple(f"filler_{p}" for p in J.NAMERS):
                hit = bad or v.startswith("filler_") and c.id[9:] in J.BREAKS and v[7:] in J.BREAKS[c.id[9:]]
                x = 12 * g if hit else 1.5 * g if (v, N, c.id) == ("every_link", 10, "H1_single") else 2 * g if (c.id, v) == ("H3_no_mark", "content_server") else g
                for group in ("all", "top 1%"):
                    rows.append(dict(base, kind="rate", vantage=v, group=group, caught=x, caught_lo=0.9 * x, caught_hi=1.1 * x, guess=g, limit=5 * g, bar_hi=1.1 * x, verdict="fail" if hit else "pass"))
                rows.append(dict(base, kind="conf", vantage=v, half=0, guesses=1000, auc=0.5))
            for v in J.LINKERS if c.exp == "H2" else ():
                for K in H.KS:
                    for group in ("all", J.RISK, J.NEVER):
                        x = 0.4 if c.id == J.OFF and group != J.NEVER else 0.03
                        rows.append(dict(base, kind="linked", vantage=v, K=K, group=group, caught=x, caught_lo=x - 0.01, caught_hi=x + 0.01, bar_hi=x + 0.01, guess=g))
            for p in J.PACKET if "classify" in c.opts else ():
                least = J.FOUND.get(c.id[9:], {}).get(p)
                for lv in ("packet", "bundle"):
                    a = 0.5 if least is None or lv == "bundle" else least + 0.02
                    a = 0.505 if (p, lv) == ("combined", "bundle") else a
                    rows.append(dict(base, kind="filler", party=p, level=lv, auc=a, auc_lo=a - 0.003, auc_hi=a + 0.003))
            m = 18 * 60.0 if "delay" in c.id else 54.0
            rows.append(dict(base, kind="cost", group="all", publish_min=m, publish_p95=1.3 * m, publish_max=5 * m))
            rows.append(dict(base, kind="run", lost=0, records=1000, waiting=90, over_capacity=0.06, capacity_day=192.0))
            rows += [dict(base, kind="load", role=r, times=8.5, release_times=6.5, ordinary_times=2.6) for r in H.ROLES]
    return rows


def _judged(tmp_path, rows):
    import judge_h as J
    (tmp_path / "tables").mkdir(exist_ok=True)
    (tmp_path / "tables" / "h.json").write_text(json.dumps(rows))
    return {n: (title, word, lines) for n, title, word, lines in J.items(J.Tables(tmp_path))}


def test_the_judge_holds_fails_and_leaves_open(tmp_path):
    rows = _table()
    good = _judged(tmp_path, rows)
    assert all(w == "HOLDS" for _, w, _ in good.values()), {n: (t, w, [x for x in y if "ok" not in x[:7]][:2]) for n, (t, w, y) in good.items() if w != "HOLDS"}
    x = next(r for r in rows if r["kind"] == "linked" and r["cell"] == "H2_delay_off20_7d" and r["N"] == 100 and r["vantage"] == "every_link" and r["K"] == 50 and r["group"] == "all")
    n = next(k for k, (t, _, _) in good.items() if t.startswith("The delay setting keeps"))
    x.update(caught_hi=0.12, bar_hi=0.12)
    assert _judged(tmp_path, rows)[n][1] == "UNDECIDED"                         # it crosses the limit
    x.update(caught=0.15, caught_lo=0.11)
    after = _judged(tmp_path, rows)
    assert after[n][1] == "FAILS" and [k for k in after if after[k][1] != "HOLDS"] == [n]
    x.update(caught=0.03, caught_lo=0.02, bar_hi=0.04)
    part = _judged(tmp_path, [r for r in rows if r["cell"] != "H3_control"])    # a cell that failed leaves its item open
    assert [t for t, w, _ in part.values() if w != "HOLDS"] == ["When everyone recognizes filler, every attacker fails the pass bar"]
    assert all(w == "UNDECIDED" for t, w, _ in part.values() if w != "HOLDS")
