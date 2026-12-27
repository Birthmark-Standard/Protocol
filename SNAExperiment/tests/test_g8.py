"""Checks of G8 (GPLAN.md): the relay release and the removed holds, and that every attacker knows the rules of its arm."""
import copy
import hashlib

import numpy as np
import pytest

from sna import attacks as AT
from sna import g as G
from sna import gscore as GS
from sna import params as P
from sna import sim as S

RELAY = [a for a in G.G8_ARMS if a != "A"]
NO_HOLD = [a for a in RELAY if a != "B"]


def _digest(x, h=None):
    h = h or hashlib.sha256()
    if isinstance(x, dict):
        for k in sorted(x, key=str):
            h.update(str(k).encode())
            _digest(x[k], h)
    elif isinstance(x, (list, tuple)):
        for v in x:
            _digest(v, h)
    elif isinstance(x, np.ndarray):
        h.update(str(x.dtype).encode())
        h.update(x.tobytes())
    else:
        h.update(repr(x).encode())
    return h


# Taken from the code before G8 (commit 21bfbd0): the packets, the submissions, the settings, and every decision of every attacker
BEFORE = {("G7_small", 10, 2_506_000_001): ("911173ad68d2ee27", "d2cc01b89907f37b", "ac03a1f740813776", "623d3edb96c39b9d"),
          ("G4_all15_p30", 100, 2_506_000_002): ("9104778b96f7a11d", "4fba60afdd225e3e", "295c2dd24a62d628", "147b3f22ec2c5039"),
          ("G7_linked_off5_7d", 30, 2_506_000_003): ("67e57e86cb2bfc96", "f05befbc69a874ad", "200905c90358a886", "d08dd913534d73fe")}


@pytest.mark.parametrize("key", list(BEFORE))
def test_arm_a_gives_the_results_from_before_the_change(key):
    cid, R, seed = key
    c, cfg = G.REG[cid], G.config(cid, R)
    if "7d" in cid:
        cfg = cfg.with_(measure_s=86400.0)
    mc = G.model_config(cfg)
    m = AT.build_models(mc, seed0=90, runs=1)
    lag = GS.reg_lag(mc, [91]) if "every_link" in c.opts["vantages"] else None
    wt = GS.bundle_weights(cfg.with_(bundle_fill=False), [92]) if cfg.offline_share > 0 else None
    run = S.simulate(cfg, seed)
    got = [run.events, run.subs, cfg.hash_dict(), G.score_run(run, c, m, lag, wt, [1, 2])]
    assert tuple(_digest(x).hexdigest()[:16] for x in got) == BEFORE[key]


def test_arm_a_is_the_final_design_and_the_arms_change_what_the_plan_says():
    for a, b in (("G8_A_one", "G7_small"), ("G8_A_control", "G7_control"), ("G8_A_off5_7d", "G7_linked_off5_7d")):
        R = G.REG[b].Rs[0]
        assert G.config(a, R) == G.config(b, R)
    assert P.Config(relay_release=False, gk_depart=True).hash_dict() == P.Config().hash_dict()
    A = G.config("G8_A_one", 100).hash_dict()
    diff = lambda a: {k: v for k, v in G.config(f"G8_{a}_one", 100).hash_dict().items() if A.get(k, "-") != v}      # noqa: E731
    B = dict(relay_release=True)
    C = dict(B, relay2_mean=0.0)
    assert [diff(a) for a in "BCDEF"] == [B, C, dict(C, cs_mean=0.0), dict(C, gk_depart=False), dict(C, cs_mean=0.0, gk_depart=False)]
    for R in G.G1_R:                                                     # one set of traffic and windows for all arms at one R
        assert len({(G.config(f"G8_{a}_one", R).horizon_s, G.config(f"G8_{a}_one", R).warmup_s) for a in G.G8_ARMS}) == 1
    with pytest.raises(ValueError):
        S.simulate(G.config("G8_B_one", 10).with_(delay_share=1.0), 1)


_runs = {}


def _run(a, R=30, seed=2_507_000_000):
    if (a, R, seed) not in _runs:
        _runs[(a, R, seed)] = S.simulate(G.config(f"G8_{a}_one", R), seed)
    return _runs[(a, R, seed)]


@pytest.mark.parametrize("a", RELAY)
def test_no_packet_leaves_a_second_relay_before_its_release_time(a):
    run = _run(a)
    s, ev, cfg = run.subs, run.events, run.cfg
    assert (cfg.release_every_s, cfg.release_phase_s) == (900.0, 300.0)                           # 5, 20, 35 and 50 past the hour
    n = 0
    for k in ("ev_cred", "ev_ca", "ev_cb"):                                                       # filler and real packets alike
        e = s[k][(s[k] >= 0).all(1)]
        arr, out = ev["t_arr"][e[:, 1]], ev["t_send"][e[:, 2]]
        rel = S.release_time(cfg, arr)
        assert (rel >= arr).all() and (rel - arr < 900.0).all() and np.allclose((rel - 300.0) % 900.0, 0.0)
        assert (out >= rel).all()
        if a in NO_HOLD:
            assert (out - rel < 0.05).all()                                                       # only the processing time is left
        else:
            assert np.median(out - rel) > 60.0
        n += e.shape[0]
    assert n > 10_000


def test_without_a_hold_the_packets_leave_in_a_random_order():
    run = _run("C")
    s, ev = run.subs, run.events
    e = s["ev_cred"]
    arr, out, rel = ev["t_arr"][e[:, 1]], ev["t_send"][e[:, 2]], S.release_time(run.cfg, ev["t_arr"][e[:, 1]])
    r = []
    for t in np.unique(rel):
        k = rel == t
        if k.sum() >= 50:
            r.append(np.corrcoef(np.argsort(np.argsort(arr[k])), np.argsort(np.argsort(out[k])))[0, 1])
    assert len(r) > 10 and abs(np.mean(r)) < 0.05


def test_c_waits_for_no_mark_and_the_postings_for_no_departure_bundle():
    a, c, e = _run("A").subs, _run("C").subs, _run("E").subs
    assert "release" in a and "release" not in c
    wait = lambda s: (np.sort(s["gk_send"], 1)[:, 0] - s["arr_c"])[np.isfinite(s["gk_send"]).all(1)]             # noqa: E731
    assert np.percentile(wait(c), 99) < np.median(wait(a))                                         # its own holds only
    ok = np.isfinite(e["posts"]).all(1) & np.isfinite(c["posts"]).all(1)
    assert (e["posts"][ok] - e["gk_release"][ok] < 0.05).all() and (e["gk_release"][ok] >= e["gk_arr"][ok]).all()
    off = lambda x: np.percentile(np.abs((x - x[0] + P.BUNDLE_S / 2) % P.BUNDLE_S - P.BUNDLE_S / 2), 90)              # noqa: E731
    assert off(c["posts"][ok, 0]) < 0.05 and off(e["posts"][ok, 0]) > 5.0  # one grid per gatekeeper; E has none


# --------------------------------------------------------------------------- every attacker knows the rules of its arm
def _cdf_dist(pdf, x):
    x = np.sort(x[np.isfinite(x)])
    e = pdf.lo + pdf.bw * np.arange(pdf.logd.size + 1)
    c = np.r_[0.0, np.cumsum(np.exp(pdf.logd) * pdf.bw)]
    return np.abs(np.searchsorted(x, e) / x.size - c / c[-1]).max()


PARTS = dict(g="y", gV="gV", fh_q="fh_x", cs_q="cs_x", gk_q="gk_x", c_q="c_x")      # each attacker's density, and what it describes
_models, _delays = {}, {}


def _timing(a):
    if a not in _models:
        _models[a] = AT.build_models(G.model_config(G.config(f"G8_{a}_one", 100)), seed0=2_300_000_000, runs=16)
    return _models[a]


def _true(a):
    """The delays of the real captures in runs of the arm itself, with filler, on other seeds."""
    if a not in _delays:
        acc = {}
        for k in range(10):
            AT._true_samples(S.simulate(G.config(f"G8_{a}_one", 100).with_(bundle_fill=False), 2_507_100_000 + k), acc)
        for k in range(2):
            AT._true_samples(S.simulate(G.config(f"G8_{a}_one", 100), 2_507_200_000 + k), acc)
        _delays[a] = {k: np.concatenate(v) for k, v in acc.items()}
    return _delays[a]


@pytest.mark.parametrize("a", list(G.G8_ARMS))
def test_the_timing_model_of_each_arm_matches_the_simulator(a):
    x = _true(a)
    right = {p: _cdf_dist(_timing(a).pdf[p], x[k]) for p, k in PARTS.items()}
    assert max(right.values()) < 0.08, right
    if a != "A":                                                                                   # and the old model does not
        stale = {p: _cdf_dist(_timing("A").pdf[p], x[k]) for p, k in PARTS.items()}
        assert min(stale[p] for p in ("g", "gV", "cs_q", "c_q")) > 0.2, stale
        # what the quorum's time tells a content server is worth something to it on runs its model has not seen
        m, y = _timing(a).pdf, x["cs_y"]
        k = np.isfinite(y)
        fit = np.zeros(y.size)
        for z, (cs, csq) in enumerate(m["cs_z"]):
            q = x["cs_z"] == z
            fit[q] = cs(x["cs_x"][q], y[q]) + csq(x["cs_x"][q])
        plain = m["cs"](x["cs_x"], y) + m["cs_q"](x["cs_x"])
        k &= np.isfinite(fit) & np.isfinite(plain)
        gain = (fit - plain)[k]                                                                    # with the 80 model runs of the
        assert k.sum() > 0.99 * np.isfinite(y).sum() and np.median(gain) > 0.03                    # cells the mean gains 0.2 to 0.4


@pytest.mark.parametrize("a, b, parts", [("C", "B", ("g", "gV")), ("D", "C", ("hold",)), ("E", "C", ("gk",))])
def test_each_removed_hold_shows_in_the_simulator(a, b, parts):
    s, t = _run(a).subs, _run(b).subs
    if "g" in parts:
        assert np.nanmean(_true(a)["y"]) < np.nanmean(_true(b)["y"]) - 300.0
    if "hold" in parts:                                                                            # F and I before the match: nothing
        assert (s["hold_f"] - s["arr_f"]).max() < 0.05 and np.median(t["hold_f"] - t["arr_f"]) > 30.0
        after = lambda q: np.nanmean((q["ready_f"] - q["det_f"])[q["ok_f"]])                       # noqa: E731
        assert after(s) > 20.0 and abs(after(s) / after(t) - 1.0) < 0.1                            # the hold after the match stays
    if "gk" in parts:
        d = lambda q: np.median((q["posts"] - q["gk_arr"])[np.isfinite(q["posts"])])               # noqa: E731
        assert d(s) < d(t) - 15.0


def _every_link_mass(run, lag, cfg):
    """Of what EveryLink expects of each bundle: the registry frames per submission, and the share of the true frames that it
    expects at all."""
    r = copy.copy(run)
    r.cfg = cfg
    ev = GS.Evidence(r)
    el = GS.EveryLink(r, ev, lag)
    s = run.subs
    own = np.nonzero(S.real_capture(s) & np.isfinite(s["posted"]))[0]
    own = own[AT.scored_mask(run, own)]
    T = run.events["t_send"]
    end = max(float(T.max()), float(el.t.max()))
    A, Bn, N = int(end / 10) + 3, int(end / cfg.reg_bundle_s) + 3, P.N_NODES
    t0 = np.minimum(np.minimum(T[s["ev_cred"][:, 0]], T[s["ev_ca"][:, 0]]), T[s["ev_cb"][:, 0]])
    val = []
    for i, d in zip(own, np.searchsorted(ev.ids, s["src"][own])):
        j = np.nonzero((el.dev == d) & (np.abs(el.t - t0[i]) < 1.0))[0]
        for node, reg in ((s["F"][i], s["reg_f"][i]), (s["I"][i], s["reg_i"][i])):
            val.append(el.R[j[0], N * A + node * Bn + int(round((reg - run.reg_phase) / cfg.reg_bundle_s))])
    mid = (el.t > 5000) & (el.t < cfg.horizon_s - 9000)
    return float(np.median(np.asarray(el.R.sum(1)).ravel()[mid])), float(np.mean(np.array(val) > 1e-6)), float(np.mean(np.log(np.maximum(val, 1e-7))))


@pytest.mark.parametrize("a", list(G.G8_ARMS))
def test_the_every_link_observer_expects_every_frame_where_it_is(a):
    cfg = G.config(f"G8_{a}_one", 30)
    run = _run(a)
    size, covered, fit = _every_link_mass(run, GS.reg_lag(G.model_config(cfg), [2_300_000_100, 2_300_000_101]), cfg)
    assert abs(size - 2.0) < 0.02 and covered > 0.99, (size, covered)                              # one frame from F and one from I
    if a != "A":
        old = G.config("G8_A_one", 30)
        _, c0, f0 = _every_link_mass(run, GS.reg_lag(G.model_config(old), [2_300_000_100]), old)
        assert c0 < 0.5 and fit > f0 + 5.0, (c0, fit, f0)


def test_g8_cells_and_their_statistics():
    x = G.select(["G8"])
    assert len(x) == 6 * (4 + 2 * 3) + 2 and all(G.REG[c].exp == "G8" for c, _ in x)
    assert [G.REG["G8_A_one"].runs_at(R) for R in G.G1_R] == [100, 100, 100, 16]
    e = [c.exp for c in G.CELLS]                                                                   # after G1 to G7: a cell's place seeds
    assert list(dict.fromkeys(e[69:])) == ["G8", "G8L", "G7T"] and set(e[:69]) == {f"G{i}" for i in range(1, 8)}               # its ties
    a, c = G.release_stats(_run("A")), G.release_stats(_run("C"))
    assert "split" not in a and 0.0 < c["split"].mean() < 0.3
    t = G.traffic_stats(_run("C"))
    assert int(c["lost"].sum()) == t["unpublished"] - int(_run("C").bundles["late"][:31].sum())
    k = ~c["lost"]
    assert (c["gap"][k] <= _run("C").cfg.quorum_timeout_s).all()                                   # the 30-minute match window


# --------------------------------------------------------------------------- G8L: the mark with a lead time of 5 minutes
def _cfg(a, R=30, cell="one"):
    return G.config(f"G8L_{a}_{cell}", R)


def test_g8l_changes_the_lead_time_only_and_runs_on_the_traffic_of_g8():
    for cell in ("one", "off5_7d", "off20_7d"):
        A, L = _cfg("A", 30, cell), _cfg("L", 30, cell)
        assert A == G.config(f"G8_A_{cell}", 30) and L == A.with_(release_lead_s=300.0) and L.horizon_s == A.horizon_s
        assert G.REG[f"G8L_A_{cell}"].opts == G.REG[f"G8L_L_{cell}"].opts and G.REG[f"G8L_A_{cell}"].opts["timing"] == 80
        assert G.REG[f"G8L_L_{cell}"].runs == G.REG[f"G8_A_{cell}"].runs
    a, x = _run("A"), S.simulate(_cfg("L"), 2_507_000_000)
    assert np.array_equal(a.subs["t0"], x.subs["t0"]) and np.array_equal(a.subs["src"], x.subs["src"])
    # nobody else's attackers change: the quorum's time counts under relay release and with a short lead time only
    for c in G.CELLS:
        want = c.exp in ("G8", "G8L") and c.name[0] != "A"
        assert G.config(c.id, c.Rs[0]).quorum_tells == want, c.id


def test_with_a_short_lead_time_the_marks_hold_and_some_credentials_miss_them():
    run = S.simulate(_cfg("L"), 2_507_000_000)
    s, ev = run.subs, run.events
    mark = s["release"]
    k = np.nonzero(np.isfinite(mark) & (s["ev_ca"] >= 0).all(1) & (s["ev_cb"] >= 0).all(1))[0]
    dep = ev["t_send"][s["ev_cred"][k, 0]]
    assert (mark[k] - dep > 299.0).all() and (mark[k] - dep < 1201.0).all() and np.allclose((mark[k] - 300.0) % 900.0, 0.0)
    for e in ("ev_ca", "ev_cb"):
        assert (ev["t_send"][s[e][k, 2]] >= mark[k]).all()                                         # content waits for the mark
    go = np.nonzero(np.isfinite(s["gk_send"]).all(1) & np.isfinite(mark))[0]
    assert (s["gk_send"][go].min(1) >= mark[go]).all()                                             # and so does C
    late, a = G.release_stats(run), G.release_stats(_run("A"))
    assert 0.12 < late["late"].mean() < 0.25 and "late" not in a and "split" not in late
    assert (late["gap"][~late["lost"]] <= run.cfg.quorum_timeout_s).all()


def test_the_attackers_know_the_short_lead_time():
    acc = {}
    for k in range(10):
        AT._true_samples(S.simulate(_cfg("L", 100).with_(bundle_fill=False), 2_507_100_000 + k), acc)
    x = {k: np.concatenate(v) for k, v in acc.items()}
    m = AT.build_models(G.model_config(_cfg("L", 100)), seed0=2_300_000_000, runs=16)
    right = {p: _cdf_dist(m.pdf[p], x[k]) for p, k in PARTS.items()}
    stale = {p: _cdf_dist(_timing("A").pdf[p], x[k]) for p, k in PARTS.items()}
    assert max(right.values()) < 0.08, right
    assert min(stale[p] for p in ("g", "cs_q", "c_q")) > 0.2, stale
    late = x["cs_z"] >= 2                                                                          # a quorum over 5 minutes after the content
    assert 0.03 < late.mean() < 0.3
    y, cx = x["cs_y"][late], x["cs_x"][late]
    k = np.isfinite(y)
    fit = np.zeros(y.size)
    for z in np.unique(x["cs_z"][late]).astype(int):
        q = x["cs_z"][late] == z
        fit[q] = m.pdf["cs_z"][z][0](cx[q], y[q]) + m.pdf["cs_z"][z][1](cx[q])
    assert np.median((fit - m.pdf["cs"](cx, y) - m.pdf["cs_q"](cx))[k]) > 0.03                     # it is worth something to it


def test_the_every_link_observer_knows_the_short_lead_time():
    run, cfg, old = S.simulate(_cfg("L"), 2_507_000_000), _cfg("L"), _cfg("A")
    size, covered, fit = _every_link_mass(run, GS.reg_lag(G.model_config(cfg), [2_300_000_100, 2_300_000_101]), cfg)
    assert abs(size - 2.0) < 0.02 and covered > 0.99, (size, covered)
    _, c0, f0 = _every_link_mass(run, GS.reg_lag(G.model_config(old), [2_300_000_100]), old)
    assert c0 < 0.8 and fit > f0 + 1.0, (c0, fit, f0)
