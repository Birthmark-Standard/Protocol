"""Checks of the G series (GPLAN.md): the fixed bundle, the filler path, the release marks, the scorer and the registry."""
import json
import math

import numpy as np
import pytest

from sna import attacks as AT
from sna import f as F
from sna import g as G
from sna import gclass as GC
from sna import gscore as GS
from sna import params as P
from sna import sim as S

from test_e import BEFORE, _fingerprint

D = F.D
DEFAULTS = dict(bundle_slots=0, bundle_s=1800.0, bundle_fill=True, bundle_skip=0.0, offline_share=0.0, offline_mean_s=7200.0,
                release_every_s=0.0, release_phase_s=0.0, release_lead_s=1800.0, delay_share=0.0, delay_every_s=43200.0)


def _cfg(R=30, hours=2.0, **kw):
    return P.Config(real_rate=R / D, decoy_rate=0.0, measure_s=hours * 3600, warmup_len=9000.0, cooldown_len=12000.0,
                    **dict(G.G_DEFAULT, **kw))


# --------------------------------------------------------------------------- defaults, hash, seeds
@pytest.mark.parametrize("key", [(1, "W0"), (100, "W0"), (1, "W2mis"), (1, "W3")])
def test_written_out_g_defaults_give_the_e_runs_bit_for_bit(key):
    R, w = key
    cfg = P.Config(real_rate=R / D, decoy_rate=100 / D, measure_s=2 * 3600, warmup_len=2616.75, cooldown_len=2616.75, workload=w,
                   **DEFAULTS)
    assert _fingerprint(S.simulate(cfg, 3)) == BEFORE[key]


def test_new_fields_leave_every_old_hash_alone():
    base = P.Config().hash_dict()
    assert P.Config(**DEFAULTS).hash_dict() == base
    assert all(f in P.NEW_FIELDS for f in DEFAULTS)
    assert P.Config(bundle_slots=20).hash_dict() == dict(base, bundle_slots=20)
    assert P.Config().max_delay_s == P.Config(bundle_slots=20).max_delay_s


def test_seeds_are_the_series_own():
    assert G.eval_seed(100, 0) != F.eval_seed(100, 0)
    assert G.dry_seed(300, 7) == 2_250_300_007
    assert G.eval_seed(100, 0) == G.eval_seed(100, 0) and 0 <= G.eval_seed(10, 5) < 2 ** 63


# --------------------------------------------------------------------------- the bundle
def test_every_phone_sends_60_packets_every_half_hour():
    cfg = _cfg()
    run = S.simulate(cfg, 11)
    ev, b = run.events, run.bundles
    assert b["sent"][b["T"] < cfg.horizon_s].all()
    m = (ev["src"] == S.EXT) & (ev["t_send"] < cfg.horizon_s)
    dev = ev["ext_src"][m]
    k = np.round((ev["t_send"][m] - b["T"][dev, 0]) / 1800).astype(int)
    n = np.zeros(b["T"].shape, int)
    np.add.at(n, (dev, k), 1)
    assert (n[b["T"] < cfg.horizon_s] == 60).all()
    assert np.allclose(np.diff(b["T"], axis=1), 1800) and np.unique(b["T"][:, 0]).size == cfg.real_devices


def test_queue_is_first_in_first_out_and_holds_twenty_a_bundle():
    run = S.simulate(_cfg(R=10, hours=12.0, bundle_slots=4), 5)           # a small bundle, so queues form
    s, b = run.subs, run.bundles
    own = S.real_capture(s)
    assert b["real"].max() == 4 and (s["dep"][own] > s["t0"][own]).all()
    waited = 0
    for d in range(10):
        q = np.nonzero(own & (s["src"] == d))[0]
        q = q[np.argsort(s["t0"][q])]
        assert (np.diff(s["dep"][q]) >= 0).all()
        step = np.floor((s["t0"][q] - b["T"][d, 0]) / 1800) + 1
        k = np.round((s["dep"][q] - b["T"][d, 0]) / 1800)
        assert (k >= step).all()
        for i in np.nonzero(k > step)[0]:                                # it waited only because the bundle before was full
            assert (k == k[i] - 1).sum() == 4
            waited += 1
    assert waited > 0


def test_scored_captures_without_a_bundle_count_as_not_published():
    cfg = _cfg(R=30, hours=6.0, bundle_slots=1).with_(cooldown_len=0.0)    # one place a bundle, and no time to catch up
    run = S.simulate(cfg, 4)
    t = S.simulate(cfg.with_(bundle_slots=0), 4).subs["t0"]
    want = ((t >= cfg.warmup_s) & (t < cfg.warmup_s + cfg.measure_s)).sum()
    r = G.traffic_stats(run)
    assert run.bundles["late"].sum() > 0 and r["records"].sum() + r["unpublished"] == want


def test_the_bundle_changes_no_capture():
    a, b = S.simulate(_cfg(bundle_slots=0), 4), S.simulate(_cfg(), 4)
    own = S.real_capture(b.subs)
    sent = np.isin(a.subs["t0"], b.subs["t0"][own])
    assert np.array_equal(a.subs["t0"][sent], b.subs["t0"][own]) and np.array_equal(a.subs["src"][sent], b.subs["src"][own])
    assert (~sent).sum() == b.bundles["waiting"].sum() and a.subs["t0"][~sent].min() > b.cfg.horizon_s - 1800
    assert np.array_equal(np.bincount(a.subs["src"], minlength=30), b.bundles["captures"])
    assert (b.subs["dep"] < b.cfg.horizon_s).all()                        # no bundle leaves without its filler at the end


def test_filler_takes_the_whole_path_and_is_never_published():
    run = S.simulate(_cfg(), 6)
    s, ev = run.subs, run.events
    f = s["filler"]
    assert f.mean() > 0.5
    legs = lambda m: np.bincount(ev["leg"][(ev["kind"] == S.K_BIRTHMARK) & (ev["leg"] <= S.CV2) & m[ev["sub"]]], minlength=12)[1:12]  # noqa: E731
    assert (legs(f) == f.sum()).all() and (legs(~f) == (~f).sum()).all()  # nine path legs, CV-1 and CV-2
    late = np.isin(ev["leg"], (S.GK1, S.GK2, S.GK3, S.REG_F, S.REG_I, S.REG_RELAY))
    assert not f[ev["sub"][late]].any()                                   # no gatekeeper packet, no registry frame
    assert not np.isfinite(s["posted"][f]).any() and not s["ok_f"][f].any() and not s["ok_i"][f].any()
    assert np.isfinite(s["posted"][~f]).all()
    assert not S.real_capture(s)[f].any()


def test_filler_and_real_packets_look_alike_until_c():
    """Same sizes, same first hops, same holds at both relays, same validator turn-round."""
    from scipy.stats import ks_2samp
    run = S.simulate(_cfg(R=100, hours=6.0), 8)
    s, ev = run.subs, run.events
    own = ~s["filler"]
    for x in (ev["size"][s["ev_cred"][:, 0]], s["A"], ev["t_send"][s["ev_cred"][:, 1]] - ev["t_arr"][s["ev_cred"][:, 0]],
              ev["t_send"][s["ev_ca"][:, 2]] - ev["t_arr"][s["ev_ca"][:, 1]], s["cv2_a"] - s["arr_c"]):
        assert ks_2samp(x[own], x[~own]).pvalue > 1e-3


def test_validator_sees_twenty_credentials_from_every_phone():
    cfg = _cfg()
    run = S.simulate(cfg, 9)
    s = run.subs
    k = np.round((s["dep"] - run.bundles["T"][s["src"], 0]) / 1800).astype(int)
    n = np.zeros(run.bundles["T"].shape, int)
    m = s["dep"] < cfg.horizon_s
    np.add.at(n, (s["src"][m], k[m]), 1)
    assert (n[run.bundles["T"] < cfg.horizon_s] == 20).all() and (s["ev_cv2"] >= 0).all()


def test_skipped_and_offline_bundles():
    run = S.simulate(_cfg(R=100, hours=12.0, bundle_skip=1.0), 3)
    b = run.bundles
    m = b["T"] < run.cfg.horizon_s
    assert (b["sent"][m] == (b["real"][m] > 0)).all()
    run = S.simulate(_cfg(R=300, hours=24.0, offline_share=0.2), 3)
    b, s = run.bundles, run.subs
    m = b["T"] < run.cfg.horizon_s
    assert 0.1 < 1 - b["sent"][m].mean() < 0.3
    assert (b["real"][~b["sent"]] == 0).all()                             # nothing leaves while offline
    own = S.real_capture(s) & (s["dep"] < run.cfg.horizon_s)
    assert b["sent"][s["src"][own], np.round((s["dep"][own] - b["T"][s["src"][own], 0]) / 1800).astype(int)].all()


def test_no_system_decoys_and_real_devices_only():
    run = S.simulate(_cfg(R=10), 1)
    assert run.bundles["ids"].size == 10 and (run.subs["src"] < 10).all() and not run.subs["decoy"].any()


def test_bundle_refuses_the_mechanisms_it_replaces():
    for kw in (dict(rule1=True), dict(partial_count=6), dict(edit_share=0.1)):
        with pytest.raises(ValueError):
            S.simulate(_cfg(R=10, **kw), 1)


# --------------------------------------------------------------------------- release marks and the delay setting
def test_relays_and_c_hold_to_the_mark():
    run = S.simulate(_cfg(), 2)
    s, ev = run.subs, run.events
    mark = s["release"]
    lead = run.cfg.release_lead_s
    assert np.allclose((mark - run.cfg.release_phase_s) % 3600, 0)
    assert (mark - s["dep"] >= lead - 1e-6).all() and (mark - s["dep"] <= lead + 3600 + 1e-6).all()
    for k in ("ev_ca", "ev_cb"):
        assert (ev["t_send"][s[k][:, 2]] > mark).all()                    # content leaves the second relay after the mark
    own = ~s["filler"]
    assert (s["gk_send"][own] > mark[own][:, None]).all()                 # C contacts the gatekeepers after it
    assert (ev["t_send"][s["ev_cred"][:, 2]] < mark).mean() > 0.95        # credentials are not held
    assert (s["posted"][own] - mark[own] < 3600).mean() > 0.99            # published in the batch after the mark
    assert np.isfinite(s["posted"][own]).all()                            # and nothing is lost to the quorum timeout


def test_delay_setting_per_phone():
    run = S.simulate(_cfg(R=100, delay_share=0.5).with_(cooldown_len=60_000.0), 2)
    s, on = run.subs, run.bundles["delayed"]
    own = S.real_capture(s)
    held = on[s["src"]]
    assert 0.3 < on.mean() < 0.7
    ph = run.cfg.release_phase_s
    assert np.allclose((s["release"] - ph) % 3600, 0) and np.allclose((s["release"][held] - ph) % 43200, 0)
    assert not np.allclose((s["release"][~held] - ph) % 43200, 0)         # the others keep the hourly mark
    u = s["posted"][own & held & (s["dep"] < 60_000)]
    assert np.isfinite(u).all() and np.unique(np.round(u / 3600) % 12).size <= 2
    v = np.r_[s["cv2_a"] - s["dep"]]                                      # the validator's reply does not show the setting
    assert abs(v[held].mean() - v[~held].mean()) < 5


# --------------------------------------------------------------------------- the scorer
@pytest.fixture(scope="module")
def small():
    """One small run per arm, with models from few runs: enough to compare two ways of scoring it."""
    out = {}
    for arm in ("bundle", "fmech"):
        cfg = P.Config(real_rate=10 / D, decoy_rate=10 / D, measure_s=2 * 3600, warmup_len=9000.0, cooldown_len=12000.0,
                       **dict(F.POP, **G.ARMS[arm]))
        mc = G.model_config(cfg)
        out[arm] = cfg, AT.build_models(mc, seed0=77, runs=2), GS.reg_lag(mc, [80])
    return out


@pytest.mark.parametrize("arm", ["bundle", "fmech"])
def test_scorer_makes_the_decisions_of_attacks_compute(small, arm):
    cfg, m, _ = small[arm]
    run = S.simulate(cfg, 31)
    d = GS.decide(run, GS.scores(run, m), np.random.default_rng(0))
    T = AT.compute(run, m, np.random.default_rng(1), vantages=GS.F1_VANTAGES)
    assert set(d["v"]) == set(GS.F1_VANTAGES)
    for v in GS.F1_VANTAGES:
        recs, caught, _, _ = GS.tally(d, v)
        t = T[v]
        dev = run.subs["src"][t["sub"]]
        pos = np.searchsorted(d["ids"], dev)
        assert recs.sum() == dev.size
        a, b = caught.sum(), t["dev_v_correct"].sum()                     # equal but for exact ties
        assert abs(a - b) <= max(3, 0.02 * recs.sum()), (v, a, b)
        assert np.abs(caught - np.bincount(pos, weights=t["dev_v_correct"], minlength=recs.size)).sum() <= max(6, 0.04 * recs.sum()), v


def test_positive_control_and_plain_guess(small):
    cfg, m, _ = small["bundle"]
    c = cfg.with_(decoy_rate=0.0, measure_s=12 * 3600)
    hit = {q: [0, 0] for q in (0.0, 1.0)}
    for k in range(20):
        run = S.simulate(c, 500 + k)
        for q in hit:
            r, x, _, _ = GS.tally(GS.decide(run, GS.scores(run, m, ("observer",), q, np.random.default_rng(k)), np.random.default_rng(k)), "observer")
            hit[q][0] += x.sum()
            hit[q][1] += r.sum()
    off, on = (hit[q][0] / hit[q][1] for q in (0.0, 1.0))                 # ten phones: a guess is 10%
    assert off < 0.15 and on > 1.5 * off


def test_right_and_caught_by_hand():
    d = dict(ids=np.array([0, 1, 2]), us=np.array([10.0, 20.0]), dev=np.array([0, 0, 1, 1]), batch=np.array([0, 0, 0, 1]),
             pub_dev=np.array([0, 0, 1, 1, 2]), pub_batch=np.array([0, 0, 0, 1, 1]),
             v=dict(observer=dict(pick=np.array([[0, 2]]), node=np.array([-1]))))
    recs, caught, named, hit = GS.tally(d, "observer")
    assert recs.tolist() == [2, 2, 0] and caught.tolist() == [2, 0, 0]
    assert named.tolist() == [3, 0, 2] and hit.tolist() == [2, 0, 1]


def test_every_link_accounts_for_every_submission(small):
    """Per real submission it expects three gatekeeper packets and two registry frames, and finds more captures where there
    are more."""
    cfg, m, lag = small["bundle"]
    for kw in (G.NO_MARK, {}):
        c = cfg.with_(decoy_rate=0.0, measure_s=8 * 3600.0, **kw)
        r = []
        for k in range(3):
            run = S.simulate(c, 40 + k)
            el = GS.EveryLink(run, GS.Evidence(run), lag)
            el.fit()
            size = np.asarray(el.R.sum(1)).ravel()[(el.t > 3000) & (el.t < c.horizon_s - 9000)]
            assert 3.5 < np.median(size) <= 5.01
            assert (el.lam <= 20 + 1e-9).all() and (el.lam >= 0).all()
            r.append(G.trace_quality(run, el))
        if kw:                                                            # without the mark it can trace them
            assert np.mean(r) > 0.3


def test_linked_records_and_informed_weights():
    cfg = _cfg(R=30, hours=24.0, offline_share=0.2).with_(warmup_len=20_000.0, cooldown_len=20_000.0)
    m = AT.build_models(G.model_config(cfg), seed0=90, runs=1)
    wt = GS.bundle_weights(cfg.with_(bundle_fill=False), [91, 92])
    run = S.simulate(cfg, 93)
    f = GS.bundle_features(run)
    assert ((f >= 0) == run.bundles["sent"]).all() and wt.size > f.max()
    sc = GS.scores(run, m, ("observer", "validator", "content_server"), wt=wt)
    assert {"observer_informed", "validator_informed"} <= set(sc)
    L = GS.linked(run, sc, ["observer", "observer_informed", "content_server"], (1, 5), np.random.default_rng(0))
    for v in L:
        n1, h1, d1, _ = L[v][1]
        n5, h5, d5, _ = L[v][5]
        assert n1 >= n5 > 0 and h5 <= n5
        cnt = np.bincount(sc["_ev"].true, minlength=sc["_ev"].n_id)
        assert (cnt[d5] >= 5).all()


# --------------------------------------------------------------------------- the registry of cells
def test_registry():
    assert len(G.REG) == len(G.CELLS)
    for cid, R in G.select():
        cfg = G.config(cid, R)
        assert cfg.horizon_s > cfg.measure_s and cfg.real_devices == round(R / D * 1200)
        assert (cfg.decoy_sources == 0) == (not G.REG[cid].decoys)
        assert cfg.reg_post_s == (P.REG_POST_S if G.REG[cid].arm == "none" else G.REG[cid].kw.get("reg_post_s", 3600.0))
    on = G.config("G1_bundle_mixed", 100)
    assert on.release_every_s == 3600 and on.release_phase_s == 2100 and on.release_lead_s == 900
    assert G.config("G1_no_mark", 100) == on.with_(release_every_s=0.0)   # the comparison differs in the mark only
    assert on.bundle_slots == 20 and on.bundle_s == 1800 and not on.rule1 and on.partial_count == -1 and on.decoy_rate == 0
    for R in G.G1_R:                                                      # every G1 arm on the same clock, so captures pair up
        assert len({G.config(c.id, R).horizon_s for c in G.CELLS if c.exp == "G1"}) == 1


def test_interval_cells():
    """15, 30 and 60 minutes at R = 100 and 300: the same captures in every cell, and the records in the batches
    right after their mark."""
    names = ("bundle15", "bundle30", "bundle60", "all15", "all30", "all15_p30", "bundle60_p120")
    for R in (100, 300):
        assert len({G.config(f"G4_{n}", R).horizon_s for n in names}) == 1
    wait = {}
    for n in names:
        cfg = G.config(f"G4_{n}", 100)
        assert (cfg.release_phase_s + 1500) % cfg.reg_post_s == 0
        run = S.simulate(cfg, 12)
        s = run.subs
        own = S.real_capture(s)
        scored = own & (s["t0"] >= cfg.warmup_s) & (s["t0"] < cfg.warmup_s + cfg.measure_s)
        assert np.isfinite(s["posted"][own]).all()
        after = np.round((s["posted"][own] - s["release"][own]) / 60)      # minutes from the mark to the batch
        assert np.isin(after, (10, 25) if cfg.reg_post_s == 900 else (25,)).mean() > 0.97
        wait[n] = (s["posted"][scored] - s["t0"][scored]).mean() / 60
        assert run.bundles["real"].max() <= cfg.bundle_slots
    assert wait["all15"] < wait["all30"] < wait["bundle30"] < wait["bundle60"] and wait["bundle15"] < wait["bundle30"]


def test_run_and_tables(tmp_path):
    out = tmp_path / "g"
    G.run(out, cells=["G1_bundle_mixed", "G1_control"], Rs=(10,), runs=2, workers=2, dry=True, quick_models=True)
    import json
    rows = json.loads((out / "tables" / "g.json").read_text())
    v = {r["vantage"] for r in rows if r["kind"] == "rate" and r["cell"] == "G1_bundle_mixed"}
    assert v == set(G.ALL_V)
    md = (out / "tables" / "g.md").read_text()
    assert "G1_control, R = 10" in md and "dry run" in md and "nan" not in md.lower()
    c = next(r for r in rows if r["kind"] == "cost" and r["cell"] == "G1_bundle_mixed" and r["group"] == "all")
    assert c["publish_median"] < c["publish_p95"] and abs(c["publish_median"] - c["publish_min"]) < 20
    assert abs(c["checks_day"] - 960) < 60 and 1.1 < c["mb_day"] < 1.5
    from sna import runner as RN
    rec = RN.load(out, "g__G1_bundle_mixed__R10")[0]
    assert {"dev", "us", "batch", "t0", "dep", "pub_dev", "v"} <= set(rec)
    assert np.isclose(rec["us"] % 3600, 0).all()


# --------------------------------------------------------------------------- the filler test and the pass bar
def test_trees_learn_a_label_and_a_count():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(20_000, 4))
    y = (rng.random(20_000) < 1 / (1 + np.exp(-2 * (X[:, 0] * X[:, 1] > 0) + 1))).astype(float)      # an interaction only
    z = GC.Trees().fit(X[:10_000], y[:10_000]).score(X[10_000:])
    a, b = GC.concordance(z, y[10_000:].astype(int), np.zeros(10_000, int))
    assert a / b > 0.7
    n = rng.poisson(np.exp(X[:, 2]))
    e = np.exp(GC.Trees(count=True).fit(X[:10_000], n[:10_000]).score(X[10_000:]))
    assert abs(e.mean() / n[10_000:].mean() - 1) < 0.1 and np.corrcoef(e, n[10_000:])[0, 1] > 0.6


def test_concordance_is_the_roc_area_within_strata():
    s, y = np.array([1.0, 2, 3, 10, 11, 12]), np.array([0, 1, 1, 1, 0, 0])
    assert GC.concordance(s, y, np.zeros(6, int)) == (3.0, 9.0)
    assert GC.concordance(s, y, np.array([0, 0, 0, 1, 1, 1])) == (2.0, 4.0)
    assert GC.concordance(np.zeros(6), y, np.zeros(6, int)) == (4.5, 9.0)


@pytest.fixture(scope="module")
def filler():
    cfg = _cfg(R=30, hours=4.0).with_(warmup_len=12_000.0)
    m, lag = AT.build_models(G.model_config(cfg), seed0=70, runs=1), GS.reg_lag(G.model_config(cfg), [71])
    out = {}
    for k in ("", "split", "order"):
        M = GC.train(cfg, [72, 73, 74, 75], lag, k)
        acc, caught = {}, {}
        for i in range(3):
            run = GC.plant(S.simulate(cfg, 80 + i), k, np.random.default_rng(i))
            v = GC.Views(run, lag)
            r, guess = GC.judge(run, v, M)
            d = GS.decide(run, GC.named(run, v, guess, m), np.random.default_rng(i))
            for p in r:
                for lv, ab in r[p].items():
                    acc[(p, lv)] = acc.get((p, lv), 0) + np.array(ab)
            for x in d["v"]:
                t = GS.tally(d, x)
                caught[x] = caught.get(x, 0) + np.array([t[1].sum(), t[0].sum()])
        out[k] = ({q: a / b for q, (a, b) in acc.items()}, {q: a / b for q, (a, b) in caught.items()})
    return out


def test_filler_test_finds_nothing_in_the_design(filler):
    auc, caught = filler[""]
    assert set(p for p, _ in auc) == set(GC.PARTIES) and set(p for p, lv in auc if lv == "bundle") == set(GC.SEES_PHONE)
    for (p, lv), a in auc.items():
        assert abs(a - 0.5) < 0.1, (p, lv, a)                             # three short runs: a whole bundle is one draw
    assert all(c < 0.12 for c in caught.values())


def test_filler_test_finds_planted_mistakes(filler):
    auc, caught = filler["split"]
    assert all(a > 0.95 for (p, lv), a in auc.items() if lv == "packet")
    assert auc[("network", "bundle")] > 0.95 and auc[("validator", "bundle")] > 0.95
    assert caught["filler_network"] > 1.5 * filler[""][1]["filler_network"]                 # and it names phones with it
    auc, _ = filler["order"]
    assert auc[("network", "packet")] > 0.75                              # it knows which packets are real
    assert abs(auc[("network", "bundle")] - 0.5) < 0.12                   # but not how many: order alone gives no count


def test_planting_leaves_the_run_alone():
    run = S.simulate(_cfg(R=10), 3)
    before = {k: v.copy() for k, v in run.events.items()}
    for k in GC.PLANTS:
        p = GC.plant(run, k, np.random.default_rng(0))
        assert any(not np.array_equal(p.events[c], before[c]) for c in before)
    assert all(np.array_equal(run.events[c], before[c]) for c in before)


def test_pass_bar():
    g = 1 / 103
    assert G.verdict(0.0, 0.03, 500, g)[0] == "pass"
    assert G.verdict(0.06, 0.09, 500, g)[0] == "fail"
    assert G.verdict(0.03, 0.09, 500, g)[0] == "undecided"
    assert G.verdict(0.0, 0.0, 20, g)[0] == "undecided"                   # no right pick in 20 tries proves little
    assert G.verdict(0.0, 0.0, 200, g)[0] == "pass"
    assert G.verdict(math.nan, math.nan, 0, g)[0] == "no data"


def test_filler_cell_runs_end_to_end(tmp_path):
    out = tmp_path / "g"
    G.run(out, cells=["G3_plant_split"], Rs=(100,), runs=2, workers=2, dry=True, quick_models=True)
    md = (out / "tables" / "g.md").read_text()
    assert "Is this packet real?" in md and "Validator with the classifier" in md and "Pass bar" in md and "nan" not in md.lower()


def test_judge_reads_every_item():
    """judge_g1.py on made-up tables: everything holds, then one broken number breaks its item and no other."""
    import judge_g1 as J

    class Fake(J.Tables):
        def __init__(self, change=()):
            self.change = dict(change)

        def rate(self, cell, R, v, group="all"):
            g = 1 / ({10: 10, 30: 31, 100: 103, 300: 308}[R] + (103 if cell.endswith("decoys") else 0))
            k = {"control": 8.0, "fmech_mixed": 8.0}.get(cell, 1.0)
            if cell == "no_mark":
                k = 3.0 if v in ("content_server", "every_link") else 1.0
            if cell == "bundle_mixed" and R == 10 and v == "every_link":
                k = 1.5
            k = self.change.get((cell, R, v, group), k)
            x = k * g
            word = "fail" if 0.8 * k > 5 else "pass" if 1.2 * k < 5 else "undecided"
            return dict(caught=x, caught_lo=0.8 * x, caught_hi=1.2 * x, guess=g, verdict=word, bar_hi=1.2 * x, limit=5 * g)

        def f1_rate(self, cell, R, v):
            r = self.rate("none_w0_decoys", R, v)
            return dict(rate=r["caught"], lo=r["caught_lo"], hi=r["caught_hi"])

        def cost(self, cell, R, group="all"):
            return dict(publish_min=87.0 if group == "all" else 104.0, mb_day=1.33, checks_day=960.0)

        def run(self, cell, R):
            return dict(unpublished=self.change.get("lost", 0), records=10_000)
    v = lambda t: {n: w for n, _, w, _ in J.items(t)}                     # noqa: E731
    assert v(Fake()) == {n: "HOLDS" for n in range(1, 10)}
    broken = {2: (("bundle_mixed", 100, "validator", "top 1%"), 9.0), 3: (("control", 300, "observer", "top 1%"), 1.0),
              4: (("bundle_w0", 30, "gatekeeper", "all"), 1.6), 7: (("no_mark", 30, "every_link", "all"), 1.1),
              8: (("bundle_mixed_decoys", 10, "every_link", "all"), 2.5), 9: ("lost", 11)}
    for n, x in broken.items():
        w = v(Fake([x]))
        assert w[n] == "FAILS" and all(w[k] == "HOLDS" for k in w if k != n), (n, w)
    assert v(Fake([(("bundle_mixed", 300, "validator", "top 1%"), 4.5)]))[2] == "UNDECIDED"


def test_judge_g3_reads_every_item():
    """judge_g3.py on made-up tables: everything holds, then one broken number breaks its item and no other."""
    import judge_g3 as J

    class Fake(J.Tables):
        def __init__(self, change=()):
            self.change = dict(change)

        def auc(self, cell, R, party, level):
            a = 0.5
            if cell.startswith("plant_") and level == "packet":
                a = J.FOUND[cell[6:]].get(party, 0.48) + 0.02
            elif cell == "plant_split":
                a = 0.96
            elif party == "combined" and level == "bundle":
                a = 0.53 if cell == "filler_no_mark" else 0.508
            elif cell == "filler_no_mark":
                a = 0.54
            a = self.change.get((cell, R, party, level), a)
            return dict(auc=a, auc_lo=a - 0.003, auc_hi=a + 0.003)

        def rate(self, cell, R, v, group="all"):
            p = v.replace("filler_", "")
            k = {"known50": 20.0, "plant_hold": 1.4}.get(cell, 1.0)
            if p in J.BREAKS.get(cell[6:], ()) or (cell, v) == ("known10", "validator"):
                k = 20.0
            k = self.change.get((cell, R, v, group), k)
            g = {100: 1 / 103, 300: 1 / 308}[R]
            word = "fail" if 0.8 * k > 5 else "pass" if 1.2 * k < 5 else "undecided"
            return dict(caught=k * g, caught_lo=0.8 * k * g, caught_hi=1.2 * k * g, guess=g, verdict=word, bar_hi=1.2 * k * g, limit=5 * g)
    v = lambda t: {n: w for n, _, w, _ in J.items(t)}                     # noqa: E731
    assert v(Fake()) == {n: "HOLDS" for n in range(1, 12)}
    broken = {1: (("filler", 300, "second_relay", "packet"), 0.52), 2: (("filler", 100, "validator", "bundle"), 0.52),
              3: (("filler", 300, "combined", "bundle"), 0.53), 4: (("filler", 300, "filler_validator", "top 1%"), 9.0),
              5: (("filler", 100, "filler_network", "all"), 1.6), 6: (("plant_size", 100, "content_server", "packet"), 0.54),
              7: (("plant_size", 100, "filler_validator", "top 1%"), 2.0), 8: (("plant_order", 100, "network", "bundle"), 0.53),
              9: (("plant_hold", 100, "filler_first_relay", "all"), 1.1), 10: (("filler_no_mark", 100, "every_link", "bundle"), 0.502),
              11: (("known10", 100, "validator", "top 1%"), 2.0)}
    for n, x in broken.items():
        w = v(Fake([x]))
        assert w[n] == "FAILS" and all(w[k] == "HOLDS" for k in w if k != n), (n, w)
    for n, x in {2: (("filler", 300, "first_relay", "bundle"), 0.508), 4: (("filler", 100, "filler_network", "top 1%"), 4.5)}.items():
        assert v(Fake([x]))[n] == "UNDECIDED"


def test_linked_limit_and_groups(tmp_path):
    """The limit for linked records: 1 in 10, with the delay setting on only; and the groups by missed bundles."""
    assert G.link_verdict(0.0, 0.0, 20)[0] == "undecided"                 # no right guess on 20 devices proves little
    assert G.link_verdict(0.0, 0.0, 200)[0] == "pass" and G.link_verdict(0.02, 0.05, 500)[0] == "pass"
    assert G.link_verdict(0.08, 0.12, 500)[0] == "undecided" and G.link_verdict(0.12, 0.2, 500)[0] == "fail"
    assert G.link_verdict(math.nan, math.nan, 0)[0] == "no data"
    out = tmp_path / "g"
    G.run(out, cells=["G2_off5_1d", "G2_off5_delay_1d"], Rs=(30,), runs=2, workers=2, dry=True, quick_models=True)
    rows = [r for r in json.loads((out / "tables" / "g.json").read_text()) if r["kind"] == "linked"]
    on = [r for r in rows if "delay" in r["cell"]]
    assert on and all(r["limit"] == 0.10 and r["verdict"] for r in on) and all(r["verdict"] is None for r in rows if r not in on)
    one = {r["group"]: r["devices"] for r in on if r["vantage"] == "observer" and r["K"] == 1}
    assert one["all"] == sum(n for g, n in one.items() if g.startswith("missed")) == one["top 5%"] + one["other 95%"]
    assert "The limit is 10.00%" in (out / "tables" / "g.md").read_text()


def test_unlinked_filler():
    """Unlinked filler does all that real packets do and makes no record; what leaves the phones, and what publishes when, is
    as in the design with linked filler."""
    for kw in ({}, dict(decoy_rate=10 / D)):
        a = S.simulate(_cfg(R=30).with_(**kw), 5)
        b = S.simulate(_cfg(R=30, filler_linked=False).with_(**kw), 5)
        s, u = a.subs, b.subs
        f = u["filler"]
        assert np.array_equal(s["posted"], u["posted"], equal_nan=True) and not np.isfinite(u["posted"][f]).any()
        assert np.array_equal(a.events["t_send"][a.events["src"] == S.EXT], b.events["t_send"][b.events["src"] == S.EXT])
        assert np.isfinite(u["gk_send"]).all() and np.isfinite(u["posts"]).all()      # all of it reaches the gatekeepers' boards
        assert not np.isfinite(s["gk_send"][f]).any()                                 # and in the design none of it does
        assert not u["ok_f"][f].any() and not u["ok_i"][f].any()                      # the content servers drop it
        w = u["gk_send"].mean(1) - np.maximum(u["cv2_a"], u["release"])
        assert abs(w[f].mean() - w[~f].mean()) < 6                                    # C treats both alike


def test_unlinked_filler_blinds_c(small):
    """C's sends tell the observer of every link nothing any more, and one node with every role learns nothing as C."""
    cfg, m, lag = small["bundle"]
    c = cfg.with_(decoy_rate=0.0, measure_s=6 * 3600.0, filler_linked=False)
    run = S.simulate(c, 44)
    el = GS.EveryLink(run, GS.Evidence(run), lag)
    el.fit()
    size = np.asarray(el.R.sum(1)).ravel()[(el.t > 3000) & (el.t < c.horizon_s - 9000)]
    assert 1.0 < np.median(size) <= 2.01                                  # two registry frames, no gatekeeper packets
    v = GC.Views(run, lag)
    linked = GC.Views(S.simulate(c.with_(filler_linked=True), 44), lag)
    assert len(v.units("combined")["extra"]) == 2 and len(linked.units("combined")["extra"]) == 4
    assert G.config("G5_unlinked_decoys", 100) == G.config("G1_bundle_mixed_decoys", 100).with_(filler_linked=False)
    assert G.model_config(G.config("G5_unlinked", 30)) == G.model_config(G.config("G1_bundle_mixed", 30))


def test_large_runs_get_fewer_workers():
    sel = G.select(["G1", "G2", "G3"])
    assert G.worker_groups(sel, 20, None) == [(20, sel)]
    by = {x: n for n, group in G.worker_groups(sel, 20, 54.0) for x in group}
    assert set(by) == set(sel) and all(n * G.need_gb(*x) <= 54.0 or n == 1 for x, n in by.items())
    assert by[("G1_bundle_mixed", 100)] == 20 and by[("G2_off5_7d", 300)] <= 5 and by[("G2_off5_all15_7d", 300)] <= 3
    assert G.need_gb("G2_off5_7d", 300) >= 12 and G.need_gb("G2_off5_7d", 100) >= 4.2
    assert G.machine_gb() > 1


def test_judge_g2_reads_every_item():
    """judge_g2.py on made-up tables: everything holds, then one broken number breaks its item and no other."""
    import judge_g2 as J

    class Fake(J.Tables):
        def __init__(self, change=()):
            self.change = dict(change)

        def rate(self, cell, R, v, K, group="all"):
            g = {30: 1 / 31, 100: 1 / 103, 300: 1 / 308}[R]
            if cell.startswith("on"):
                x = g
            elif "delay" in cell:
                x = {"missed under 2%": 0.002, "missed over 10%": 0.2}.get(group, 0.04)
            elif group != "all":
                x = 0.02 if "under" in group else 0.9
            elif "no_mark" in cell or "all" in cell:
                x = 0.9
            else:
                x = {30: 0.6, 100: 0.4, 300: 0.25}[R] * (1.0 if v in J.KNOW else 0.5)
            x = self.change.get((cell, R, v, K, group), x)
            word = "pass" if 1.1 * x < 0.1 else "fail" if 0.9 * x > 0.1 else "undecided"
            return dict(caught=x, caught_lo=0.9 * x, caught_hi=1.1 * x, bar_hi=1.1 * x, guess=g, verdict=word)
    v = lambda t: {n: w for n, _, w, _ in J.items(t)}                     # noqa: E731
    assert v(Fake()) == {n: "HOLDS" for n in range(1, 13)}
    ob = "observer_informed"
    broken = {1: (("on_7d", 300, "validator", 50, "all"), 0.01), 3: (("off5_delay_7d", 100, "content_server", 5, "all"), 0.2),
              4: (("off5_delay_1d", 30, "observer", 50, "all"), 0.2), 5: (("off20_delay_7d", 300, "validator", 1, "all"), 0.2),
              6: (("off20_7d", 300, "validator_informed", 50, "all"), 0.04), 7: (("off5_1d", 300, "observer", 50, "all"), 0.25),
              8: (("off5_1d", 30, ob, 20, "all"), 0.4), 9: (("off5_all30_7d", 300, ob, 20, "all"), 0.25),
              10: (("off5_no_mark_1d", 100, "content_server", 20, "all"), 0.2), 11: (("off5_7d", 100, ob, 50, "missed over 10%"), 0.4),
              12: (("off5_every_link_1d", 100, "every_link", 50, "all"), 0.8)}
    for n, x in broken.items():
        w = v(Fake([x]))
        assert w[n] == "FAILS" and all(w[k] == "HOLDS" for k in w if k != n), (n, w)
    assert v(Fake([(("off5_delay_7d", 100, "observer", 50, "all"), 0.095)]))[3] == "UNDECIDED"


def test_judge_g5_reads_every_item():
    """judge_g5.py on made-up tables: everything holds, then one broken number breaks its item and no other."""
    import judge_g5 as J

    class Fake(J.Tables):
        def __init__(self, change=()):
            self.change = dict(change)

        def rate(self, cell, R, v, group="all"):
            g = 1 / ({10: 10, 30: 31, 100: 103, 300: 308}[R] + (103 if cell.endswith("decoys") else 0))
            k = 3.0 if "no_mark" in cell and v == "content_server" else 1.5 if (cell, R, v) == ("G1_bundle_mixed", 10, "every_link") else 1.0
            k = self.change.get((cell, R, v, group), k)
            word = "pass" if 1.1 * k < 5 else "fail" if 0.9 * k > 5 else "undecided"
            return dict(caught=k * g, caught_lo=0.9 * k * g, caught_hi=1.1 * k * g, bar_hi=1.1 * k * g, limit=5 * g, guess=g, verdict=word)

        def auc(self, cell, R, party, level):
            a = 0.509 if cell == "G3_filler" else 0.503
            a = self.change.get((cell, R, party, level), a)
            return dict(auc=a, auc_lo=a - 0.002, auc_hi=a + 0.002)

        def cost(self, cell, R):
            return dict(gk_day=self.change.get(("gk", cell, R), 960.0), captures_h=3.0)

        def run(self, cell, R):
            return dict(records=self.change.get(("records", cell, R), 1000), unpublished=0)
    v = lambda t: {n: w for n, _, w, _ in J.items(t)}                     # noqa: E731
    assert v(Fake()) == {n: "HOLDS" for n in range(1, 10)}
    broken = {1: (("G5_unlinked", 100, "validator", "all"), 1.2), 2: (("records", "G5_unlinked_decoys", 30), 999),
              3: (("G5_unlinked_decoys", 300, "gatekeeper", "top 1%"), 9.0), 4: (("G5_unlinked", 30, "every_link", "all"), 1.6),
              5: (("G5_unlinked", 10, "every_link", "all"), 1.4), 6: (("G5_unlinked_filler_decoys", 300, "validator", "bundle"), 0.52),
              7: (("G5_unlinked_filler_decoys", 100, "combined", "bundle"), 0.508), 8: (("G5_unlinked_no_mark", 30, "content_server", "all"), 1.1),
              9: (("gk", "G5_unlinked", 10), 72.0)}
    for n, x in broken.items():
        w = v(Fake([x]))
        assert w[n] == "FAILS" and all(w[k] == "HOLDS" for k in w if k != n), (n, w)
    assert v(Fake([(("G5_unlinked", 100, "combined", "top 1%"), 4.8)]))[3] == "UNDECIDED"


def test_long_marks_per_phone():
    """delay_long_miss: phones that miss more than the share have 24-hour marks, the others 12, and the attacker knows both."""
    cfg = G.config("G6_split_off20_7d", 30).with_(measure_s=2 * 86400.0, bundle_fill=False)
    run = S.simulate(cfg, 11)
    s, b = run.subs, run.bundles
    missed = 1 - b["sent"].sum(1) / (b["T"] < cfg.horizon_s).sum(1)
    assert (b["long"] == (missed > 0.10)).all() and 0 < b["long"].sum() < b["long"].size
    far, ph = b["long"][s["src"]], cfg.release_phase_s
    assert np.allclose((s["release"][far] - ph) % 86400, 0) and np.allclose((s["release"] - ph) % 43200, 0)
    assert not np.allclose((s["release"][~far] - ph) % 86400, 0)
    u = np.unique(s["posted"][far & np.isfinite(s["posted"])])
    assert (GS._far_batch(run, u) == 2).all() and (GS._far_batch(run, u + 43200) == 0).all()
    same = S.simulate(cfg.with_(delay_long_miss=-1.0, warmup_len=cfg.warmup_len, cooldown_len=cfg.cooldown_len), 11)
    assert "long" not in same.bundles and np.array_equal(same.subs["dep"], s["dep"])            # only the marks change
    a, c = G.config("G6_split_off5_7d", 100), G.config("G2_off5_delay_7d", 100)
    assert G.model_config(a) == G.model_config(c) and a.warmup_len == G.config("G6_all24_off5_7d", 100).warmup_len
    with pytest.raises(ValueError):
        GS.scores(run, None, ("observer", "content_server"))


def test_g4_has_the_locked_design():
    assert all(not G.config(c.id, R).filler_linked for c in G.CELLS if c.exp == "G4" for R in c.Rs)
    assert G.config("G4_bundle30", 100).with_(warmup_len=0.0, cooldown_len=0.0) == G.config("G5_unlinked", 100).with_(warmup_len=0.0, cooldown_len=0.0)


def test_judge_g6_reads_every_item():
    import judge_g6 as J

    class Fake(J.Tables):
        def __init__(self, change=()):
            self.change = dict(change)

        def rate(self, cell, R, v, K, group="all"):
            x = 0.2 if "split" in cell else 0.08 if cell.startswith("G2") else 0.03
            x = self.change.get((cell, R, v, K, group), x)
            return dict(caught=x, caught_lo=0.9 * x, caught_hi=1.1 * x, bar_hi=1.1 * x, verdict="pass" if 1.1 * x < 0.1 else "fail" if 0.9 * x > 0.1 else "undecided")

        def hours(self, cell, R):
            return self.change.get((cell, R), 13.5)
    v = lambda t: {n: w for n, _, w, _ in J.items(t)}                     # noqa: E731
    assert v(Fake()) == {n: "HOLDS" for n in range(1, 6)}
    ob = "observer_informed"
    broken = {1: (("G6_all24_off20_7d", 30, "validator", 5, "all"), 0.2), 2: (("G6_all24_off20_7d", 100, ob, 50, J.RISK), 0.2),
              3: (("G2_off5_delay_7d", 300, ob, 50, "all"), 0.03), 4: (("G6_split_off5_7d", 30, ob, 50, J.RISK), 0.03),
              5: (("G6_all24_off5_7d", 100), 17.0)}
    for n, x in broken.items():
        w = v(Fake([x]))
        assert w[n] == "FAILS" and all(w[k] == "HOLDS" for k in w if k != n), (n, w)


def test_judge_g4_reads_every_item():
    import judge_g4 as J

    class Fake(J.Tables):
        def __init__(self, change=()):
            self.change = dict(change)

        def rate(self, cell, R, v, group="all"):
            g = {100: 1 / 103, 300: 1 / 308}[R]
            k = self.change.get((cell, R, v, group), 3.0 if "skip" in cell else 1.0)
            word = "pass" if 1.1 * k < 5 else "fail" if 0.9 * k > 5 else "undecided"
            return dict(caught=k * g, caught_lo=0.9 * k * g, caught_hi=1.1 * k * g, bar_hi=1.1 * k * g, limit=5 * g, guess=g, verdict=word)

        def cost(self, cell, R, group="all"):
            m = sum(J.MINUTES.get(cell, (80, 90))) / 2 + (30 if group != "all" and cell == "bundle30" else 0)
            return dict(publish_min=self.change.get((cell, R, group), m), mb_day=self.change.get(("mb", cell, R), J.DATA.get(cell, 1.0)), gk_day=960.0)
    v = lambda t: {n: w for n, _, w, _ in J.items(t)}                     # noqa: E731
    assert v(Fake()) == {n: "HOLDS" for n in range(1, 8)}
    broken = {1: (("all15", 300, "combined", "top 1%"), 9.0), 2: (("bundle60", 100, "validator", "all"), 1.6), 3: (("bundle60", 300, "all"), 120.0),
              4: (("all30", 300, "all"), 75.5), 5: (("mb", "p90", 100), 1.0), 6: (("bundle30", 100, "top 1%"), 90.0),
              7: (("skip50", 100, "observer_informed", "all"), 1.05)}
    for n, x in broken.items():
        w = v(Fake([x]))
        assert w[n] == "FAILS" and all(w[k] == "HOLDS" for k in w if k != n), (n, w)
    assert v(Fake([(("all15", 100, "observer", "top 1%"), 4.8)]))[1] == "UNDECIDED"


def test_final_design_and_judge_g7():
    import judge_g7 as J
    c = G.config("G7_small", 30)
    assert (c.bundle_slots, c.bundle_s, c.release_every_s, c.release_phase_s, c.reg_post_s, c.filler_linked) == (10, 900.0, 900.0, 300.0, 900.0, False)
    d = G.config("G7_delay_off5_7d", 100)
    assert d.delay_every_s == 86400 and d.delay_share == 1.0 and d.bundle_slots == 10 and d.offline_share == 0.05
    assert G.config("G4_all15_p30", 100).with_(warmup_len=0.0, cooldown_len=0.0) == G.config("G7_control", 100).with_(warmup_len=0.0, cooldown_len=0.0)

    class Fake(J.Tables):
        def __init__(self, change=()):
            self.change = dict(change)

        def get(self, *k):
            kind, cell, R = k[:3]
            if kind == "filler":
                a = self.change.get(k, 0.5)
                return dict(auc=a, auc_lo=a - 0.002, auc_hi=a + 0.002)
            if kind == "cost":
                return dict(publish_min=self.change.get(k, 50.0 if "small" in cell else 13.5 * 60))
            if kind == "linked":
                x = self.change.get(k, 0.4 if "linked" in cell else 0.03)
                return dict(caught=x, caught_lo=0.9 * x, caught_hi=1.1 * x, bar_hi=1.1 * x, verdict="pass" if 1.1 * x < 0.1 else "fail" if 0.9 * x > 0.1 else "undecided")
            g = 1 / ({10: 10, 30: 31, 100: 103, 300: 308}[R] + (103 if "decoys" in cell else 0))
            m = self.change.get(k, 9.0 if "control" in cell else 1.0)
            return dict(caught=m * g, caught_lo=0.9 * m * g, caught_hi=1.1 * m * g, bar_hi=1.1 * m * g, limit=5 * g, guess=g,
                        verdict="pass" if 1.1 * m < 5 else "fail" if 0.9 * m > 5 else "undecided")
    v = lambda t: {n: w for n, _, w, _ in J.items(t)}                     # noqa: E731
    assert v(Fake()) == {n: "HOLDS" for n in range(1, 9)}
    ob = "observer_informed"
    broken = {1: (("rate", "G7_small_decoys", 10, "every_link", "all"), 2.0), 2: (("rate", "G7_control", 300, "validator", "top 1%"), 1.0),
              3: (("filler", "G7_filler", 100, "combined", "packet"), 0.52), 4: (("linked", "G7_delay_off5_7d", 30, "content_server", 5, "all"), 0.2),
              5: (("linked", "G7_delay_off20_7d", 300, ob, 50, J.RISK), 0.2), 6: (("linked", "G6_all24_off5_7d", 100, ob, 50, "all"), 0.01),
              7: (("linked", "G7_linked_off5_7d", 300, ob, 50, "all"), 0.05), 8: (("cost", "G7_small", 10, "all"), 60.0)}
    for n, x in broken.items():
        w = v(Fake([x]))
        assert w[n] == "FAILS" and all(w[k] == "HOLDS" for k in w if k != n), (n, w)
