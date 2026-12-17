"""Fast checks of the E2 to E5 options and attackers."""
import hashlib

import numpy as np
import pytest

from sna import analyze as AN
from sna import attacks as AT
from sna import eexp as EE
from sna import krecord as KR
from sna import params as P
from sna import reporte as RE
from sna import sim as S
from sna import stronger as ST

D = 1168.2274123090758


def _cfg(R=1, hours=2.0, **kw):
    return P.Config(real_rate=R / D, decoy_rate=100 / D, measure_s=hours * 3600, warmup_len=2616.75, cooldown_len=2616.75, **kw)


def _fingerprint(run):
    h = hashlib.sha256()
    for k in sorted(run.events):
        h.update(np.ascontiguousarray(run.events[k]).tobytes())
    for k in sorted(run.subs):
        h.update(k.encode())
        h.update(np.ascontiguousarray(run.subs[k]).tobytes())
    return h.hexdigest()[:16]


# fingerprints of seed 3 made with the code before the address layer and W3 were added
# W1 is now drawn jointly; the earlier W1 rule is W1mis, which must give the earlier run bit for bit
# Fingerprints from the simulator before the joint W1 and W2 draw. W1mis and W2mis carry the earlier W1 and W2 rule.
BEFORE = {(1, "W0"): "d8c6c78649204a9f", (100, "W0"): "5ec10f43b111f58b", (100, "Wmis"): "b3bfdd4efd7f2f65",
          (1, "W3"): "19bdd385da355254", (100, "W3"): "ad685074eff383ff",
          (1, "W3mis"): "96ea2f2381fe2469", (100, "W3mis"): "be4697a5863e008f",
          (1, "W1mis"): "0ed5bdc92397981d", (100, "W1mis"): "8a827cd811ae9e96",
          (1, "W2mis"): "9492c20ebc752024", (100, "W2mis"): "023fe88dc950edc9"}


@pytest.mark.parametrize("key", list(BEFORE))
def test_defaults_give_the_run_bit_for_bit(key):
    R, w = key
    assert _fingerprint(S.simulate(_cfg(R, workload=w), 3)) == BEFORE[key]


def test_written_out_defaults_are_the_defaults():
    a = S.simulate(_cfg(), 5)
    b = S.simulate(_cfg(addr_share=1, addr_share_decoy=-1, addr_pool=1, addr_pool_decoy=-1, addr_mode="per_record",
                        addr_stay=10.0), 5)
    assert _fingerprint(a) == _fingerprint(b)


def test_new_fields_leave_the_hash():
    for f in ("addr_share", "addr_share_decoy", "addr_pool", "addr_pool_decoy", "addr_mode", "addr_stay"):
        assert f in P.NEW_FIELDS
    assert P.Config().hash_dict() == P.Config(addr_share=1).hash_dict()


def _groups(run):
    """address -> identities using it, from the pools."""
    g = {}
    for i, pool in run.addresses.items():
        for a in pool:
            g.setdefault(int(a), []).append(i)
    return g


def test_sharing_matched_groups_real_with_decoys():
    run = S.simulate(_cfg(addr_share=5), 7)
    g = _groups(run)
    sizes = np.array([len(v) for v in g.values()])
    assert (sizes <= 5).all() and (sizes == 5).sum() >= len(g) - 1
    real = [v for v in g.values() if any(i < 100_000 for i in v)]
    assert len(real) == 1 and len(real[0]) == 5 and sum(i >= 100_000 for i in real[0]) == 4
    assert all(len(p) == 1 for p in run.addresses.values())


def test_sharing_unmatched_decoys_alone():
    run = S.simulate(_cfg(addr_share=5, addr_share_decoy=1), 7)
    g = _groups(run)
    for v in g.values():
        if any(i < 100_000 for i in v):
            assert len(v) == 5
        else:
            assert len(v) == 1


def test_churn_pools_and_per_record_draws():
    run = S.simulate(_cfg(R=100, addr_pool=3), 9)
    for i, pool in run.addresses.items():
        assert pool.size == 3 and np.unique(pool).size == 3
    s = run.subs
    for i, a in zip(s["src"], s["addr"]):
        assert a in run.addresses[int(i)]
    real = s["src"] < 100_000
    used = {int(i): set() for i in np.unique(s["src"][real])}
    for i, a in zip(s["src"][real], s["addr"][real]):
        used[int(i)].add(int(a))
    assert np.mean([len(v) == 3 for i, v in used.items() if (s["src"] == i).sum() >= 10]) > 0.9


def test_churn_unmatched_decoys_keep_one_address():
    run = S.simulate(_cfg(addr_pool=2, addr_pool_decoy=1), 9)
    for i, pool in run.addresses.items():
        assert pool.size == (2 if i < 100_000 else 1)


def test_sticky_stays():
    run = S.simulate(_cfg(R=100, hours=30, addr_pool=3, addr_mode="sticky", addr_stay=10.0), 11)
    s = run.subs
    lens = []
    for i in np.unique(s["src"]):
        rows = np.nonzero(s["src"] == i)[0]
        a = s["addr"][rows[np.argsort(s["t0"][rows])]]
        change = np.nonzero(np.diff(a))[0]
        lens += list(np.diff(change))
    assert 8.0 < np.mean(lens) < 12.0


def test_truth_follows_the_identity_and_the_wire_shows_the_address():
    a = S.simulate(_cfg(), 13)
    b = S.simulate(_cfg(addr_share=5, addr_pool=2), 13)
    for k in ("t0", "src", "decoy"):
        assert np.array_equal(a.subs[k], b.subs[k])
    ev = b.events
    first = b.subs["ev_cred"][:, 0]
    assert np.array_equal(ev["ext_src"][first], b.subs["addr"])
    assert (b.subs["addr"] >= P.ADDR_OFFSET).all()
    rec = AT.records(b)
    assert np.array_equal(rec["dev"], b.subs["src"][rec["sub"]])


def test_w3_has_the_diurnal_shape_and_mean():
    cfg = _cfg(R=100, hours=96, workload="W3")
    run = S.simulate(cfg, 17)
    t = run.subs["t0"]
    hour = (t % P.DAY_S) / 3600
    peak = ((hour > 12) & (hour < 16)).sum()
    trough = ((hour > 0) & (hour < 4)).sum()
    assert 2.5 < peak / trough < 5.5
    expect = (cfg.real_rate + cfg.decoy_rate) * cfg.horizon_s
    assert abs(t.size / expect - 1) < 0.05


def test_w3mis_decoys_are_flat():
    run = S.simulate(_cfg(R=100, hours=96, workload="W3mis"), 17)
    s = run.subs
    hour = (s["t0"] % P.DAY_S) / 3600
    dec = s["decoy"]
    r = lambda m: (m & (hour > 12) & (hour < 16)).sum() / max((m & (hour > 0) & (hour < 4)).sum(), 1)  # noqa: E731
    assert 0.8 < r(dec) < 1.25
    assert r(~dec) > 2.5


@pytest.fixture(scope="module")
def small_models():
    return AT.build_models(P.Config(), seed0=EE.MODEL_SEED0, runs=3)


def test_observer_pass_reproduces_the_engine(small_models):
    run = S.simulate(_cfg(), 21)
    tab, col = EE.base_pass(run, small_models, 1, 0)
    labs, scs = KR.vectors(col, tab["_rec"]["sub"].size)
    l2, s2 = EE.observer_pass(tab["_cand"], small_models.pdf["g"], tab["_rec"]["u"])
    for a, b, c, d in zip(labs, scs, l2, s2):
        assert np.array_equal(a, c) and np.allclose(b, d)


def test_decide_without_the_address_layer_is_krecord(small_models):
    run = S.simulate(_cfg(), 23)
    tab, col = EE.base_pass(run, small_models, 1, 0)
    meta = EE.meta_of(run, tab)
    labs, scs = KR.vectors(col, tab["_rec"]["sub"].size)
    for rows, d in RE.groups(meta, 3, 1):
        recs = [(labs[i], scs[i]) for i in rows]
        ok, nall, tin = KR.decide(recs, 1.3, d)
        r = RE.decide(recs, 1.3, meta["pools"][d], d)
        assert r["ok"] == ok and r["nall"] == nall and r["strict"] == ok
        assert r["ch"] == ((1.0 / nall) if (tin and nall) else 0.0)


def test_temperatures_match_c2_without_the_address_layer(small_models):
    recs, recs_c2 = [], []
    for k in range(4):
        run = S.simulate(_cfg(), 30 + k)
        tab, col = EE.base_pass(run, small_models, 1, k)
        meta = EE.meta_of(run, tab)
        meta.pop("labels")
        recs.append(dict(run=k, meta=meta, obs={"naive": EE.pack(*KR.vectors(col, tab["_rec"]["sub"].size))}))
        recs_c2.append(dict(run=k, vantages={"observer": tab["observer"]}))
    assert RE.temperatures(recs, "naive") == KR.temperatures(recs_c2)


def test_groups_by_stride_are_every_sth_record():
    meta = dict(ident=np.zeros(30, np.int64), u=np.arange(30.0)[::-1].copy())
    gs = RE.groups(meta, 3, 5)
    assert len(gs) == 10
    for rows, _ in gs:
        assert np.all(np.diff(np.sort(meta["u"][rows])) == 5)


def test_misspecified_holds():
    a, b = EE.misspecified(1), EE.misspecified(2)
    base = P.Config()
    for h in EE.HOLDS:
        x, y, z = getattr(base, h), getattr(a, h), getattr(b, h)
        assert np.isclose(y / x, 1.25) or np.isclose(y / x, 0.75)
        assert (y > x) == (z > x)
        assert np.isclose(z / x, 2.0) or np.isclose(z / x, 0.5)


def test_rate_model_without_the_address_layer_is_c3s():
    from sna import decoys as DC
    cfg = _cfg(R=1)
    seeds = [EE.MODEL_SEED0 + EE.SLOT["rate"] + k for k in range(2)]
    assert EE.rate_model(cfg, seeds) == DC.rate_model(cfg, seeds)


def test_seed_sets_are_new():
    assert EE.eval_seed(1, 0) != ST.eval_seed(1, 0)
    assert EE.MODEL_SEED0 > 1_000_500_000 and EE.DRY_SEED0 - EE.MODEL_SEED0 >= 50_000_000
    h = hashlib.sha256(b"sna-e-eval|R=1|run=0").digest()
    assert EE.eval_seed(1, 0) == int.from_bytes(h[:8], "little") >> 1


def test_distinct_captures_stop_one_capture_explaining_every_record():
    """Address 1 has one capture that fits all three records best; address 2 has three captures, one per record.
    Summing per record favours address 1; requiring distinct captures names address 2."""
    cap_addr = np.array([1, 2, 2, 2, 3], np.int64)
    caps, recs = [], []
    for i in range(3):
        ids = np.array([0, 1 + i, 4], np.int64)
        L = np.array([np.log(0.5), np.log(0.3), np.log(0.2)])
        caps.append((ids, L))
        recs.append(EE.capture_to_address(ids, L, cap_addr))
    soft = RE.decide(recs, 1.0, np.array([2]), 2)
    dist = RE.decide_distinct(recs, caps, cap_addr, 1.0, np.array([2]), 2)
    assert soft["ok"] == 0 and dist["ok"] == 1


def test_capture_to_address_sums_captures():
    lab, sc = EE.capture_to_address(np.array([0, 1, 2]), np.log(np.array([0.2, 0.3, 0.5])), np.array([7, 7, 9]))
    assert list(lab) == [7, 9] and np.allclose(np.exp(sc), [0.5, 0.5])


def test_fitted_rate_model_without_the_address_layer_counts_real_and_decoy():
    cfg = _cfg(R=1)
    m = EE.rate_fit_model(cfg, [EE.MODEL_SEED0 + EE.SLOT["rate_fit"] + k for k in range(2)])
    assert len(m["real"]) == 2 and len(m["decoy"]) == 2 * cfg.decoy_sources
    assert np.isclose(m["pi_real"], cfg.real_devices / (cfg.real_devices + cfg.decoy_sources))


def test_e1_traffic_seeds_are_new():
    from sna import experiment as EX
    c2 = {EX.traffic_seed(R, k) for R in (1, 100, 300) for k in range(100)}
    e1 = {EX.traffic_seed(R, k, "e1") for R in (1, 100, 300) for k in range(100)}
    dry = {EX.traffic_seed(R, k, "e1_dry") for R in (1, 100, 300) for k in range(100)}
    r1 = {EX.traffic_seed(R, k, "e1_dry_r1") for R in (1, 100, 300) for k in range(100)}
    assert not (c2 & e1) and not (c2 & dry) and not (e1 & dry) and len(e1) == 300
    assert not (r1 & (c2 | e1 | dry)) and len(r1) == 300
    assert not (r1 & {EX.CAL_SEED0 + k for k in range(EX.CAL_RUNS)})
    h = hashlib.sha256(b"sna-e1|R=1|run=0").digest()
    assert EX.traffic_seed(1, 0, "e1") == int.from_bytes(h[:8], "little") >> 1


def test_e1_worker_reads_the_seed_set(tmp_path):
    import json
    from sna import experiment as EX
    assert EX.seed_set_of(tmp_path) == "c2"
    (tmp_path / "run_info.json").write_text(json.dumps({"seed_set": "e1"}))
    assert EX.seed_set_of(tmp_path) == "e1"


def test_e_params_equal_the_main_run_info():
    import json
    from pathlib import Path
    from sna import experiment as EX
    p = Path(__file__).resolve().parent.parent / "archive" / "results" / "C" "2" / "run_info.json"
    if not p.exists():
        pytest.skip("the main experiment's run_info.json is not here")
    d = json.loads(p.read_text())
    e = EE.E_PARAMS
    assert e["D"] == d["D"]["main"] and e["main_config_hash"] == d["config_hash"] == EX.config_hash()
    for k in ("warmup", "window", "cooldown"):
        assert e[k] == d["windows"]["main"][k]
    assert e["window_R1"] == EX.window_s(1, e["D"], e["window"])


def test_no_e_code_reads_the_main_results_folder():
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent / "sna"
    needle = "results/" + "C2"
    for f in ("eexp.py", "reporte.py", "e_params.json", "cli.py", "report.py"):
        assert needle not in (root / f).read_text(), f


def test_w1_w2_draw_the_real_device_like_a_decoy():
    """Over many runs at R = 1, the real device's multiplier comes from the decoys' distribution and its session share
    is the decoys'; one scaling constant serves every identity."""
    from scipy import stats
    real_m, dec_m, real_s, dec_s = [], [], [], []
    for sd in range(300):
        w = S.World(_cfg(workload="W2"), 1000 + sd)
        j = S._joint_draw(w, True)
        real_m.append(j["real"][0][0])
        real_s.append(j["real"][1][0])
        dec_m.append(j["decoy"][0])
        dec_s.append(j["decoy"][1])
        m_all = np.r_[j["real"][0], j["decoy"][0]]
        s_all = np.r_[j["real"][1], j["decoy"][1]]
        assert np.isclose(j["C"], np.mean(m_all * np.where(s_all, S.SESSION_BOOST, 1.0)))
    dec_m = np.concatenate(dec_m)
    assert stats.ks_2samp(real_m, dec_m).pvalue > 0.01
    assert abs(np.mean(real_s) - P.SESSION_SHARE) < 0.07 and abs(np.concatenate(dec_s).mean() - P.SESSION_SHARE) < 0.01


def test_w1mis_w2mis_keep_the_earlier_rule():
    """Under W1mis the one real device's capture count is Poisson at the device rate (no multiplier); under W2mis it
    always has sessions, which keep its mean rate and spread its count far beyond a Poisson count."""
    c1, c2 = [], []
    for sd in range(40):
        for wl, acc in (("W1mis", c1), ("W2mis", c2)):
            run = S.simulate(_cfg(hours=30, workload=wl), 2000 + sd)
            acc.append(int((~run.subs["decoy"]).sum()))
    c1, c2 = np.array(c1), np.array(c2)
    assert c1.var() / c1.mean() < 2.0
    assert c2.var() / c2.mean() > 2.5
    assert abs(c2.mean() / c1.mean() - 1) < 0.25


def test_new_w1_leaves_other_workloads_alone():
    assert _fingerprint(S.simulate(_cfg(R=100, workload="Wmis"), 3)) == BEFORE[(100, "Wmis")]


def test_volume_attacker_counts_the_naive_observers_packets(small_models):
    """Each candidate address of the naive observer, scored by its count of first-hop packets inside the record's
    window where the naive density is nonzero; the same addresses as the naive observer."""
    run = S.simulate(_cfg(), 25)
    tab, col = EE.base_pass(run, small_models, 1, 0)
    cand, u, g = tab["_cand"], tab["_rec"]["u"], small_models.pdf["g"]
    labs, _ = KR.vectors(col, u.size)
    lv, sv = EE.observer_pass(cand, EE.Flat(g), u)
    lo, hi = AT._band(u, g)
    for i in range(0, u.size, max(1, u.size // 40)):
        assert np.array_equal(lv[i], labs[i])
        k = np.nonzero((cand["t"] >= lo[i]) & (cand["t"] < hi[i]))[0]
        k = k[np.isfinite(g(u[i] - cand["t"][k]))]
        a, c = np.unique(cand["dev"][k], return_counts=True)
        assert np.array_equal(a, lv[i]) and np.array_equal(c, np.rint(np.exp(sv[i])).astype(int))


def test_volume_decision_sums_counts_and_breaks_ties_by_label():
    lab = lambda *x: np.array(x, np.int64)  # noqa: E731
    sc = lambda *x: np.log(np.array(x, float)).astype(np.float32)  # noqa: E731
    recs = [(lab(3, 5, 9), sc(4, 1, 2)), (lab(5, 9), sc(6, 1))]
    r = RE.decide_volume(recs, np.array([5]), 5)          # 3: 4, 5: 7, 9: 3
    assert r["ok"] == 1 and r["strict"] == 1 and r["nall"] == 2 and r["ch"] == 0.5
    r = RE.decide_volume([(lab(3, 5), sc(2, 2))], np.array([5]), 5)
    assert r["ok"] == 0                                    # a tie goes to the lowest label
