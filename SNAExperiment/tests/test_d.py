"""Fast checks of the D1 to D4 options and attackers."""
import hashlib

import numpy as np
import pytest

from sna import analyze as AN
from sna import attacks as AT
from sna import dexp as DX
from sna import krecord as KR
from sna import params as P
from sna import reportd as RD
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
BEFORE = {(1, "W0"): "d8c6c78649204a9f", (100, "W0"): "5ec10f43b111f58b", (100, "W1"): "8a827cd811ae9e96",
          (100, "Wmis"): "b3bfdd4efd7f2f65"}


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
    return AT.build_models(P.Config(), seed0=DX.MODEL_SEED0, runs=3)


def test_observer_pass_reproduces_the_engine(small_models):
    run = S.simulate(_cfg(), 21)
    tab, col = DX.base_pass(run, small_models, 1, 0)
    labs, scs = KR.vectors(col, tab["_rec"]["sub"].size)
    l2, s2 = DX.observer_pass(tab["_cand"], small_models.pdf["g"], tab["_rec"]["u"])
    for a, b, c, d in zip(labs, scs, l2, s2):
        assert np.array_equal(a, c) and np.allclose(b, d)


def test_decide_without_the_address_layer_is_krecord(small_models):
    run = S.simulate(_cfg(), 23)
    tab, col = DX.base_pass(run, small_models, 1, 0)
    meta = DX.meta_of(run, tab)
    labs, scs = KR.vectors(col, tab["_rec"]["sub"].size)
    for rows, d in RD.groups(meta, 3, 1):
        recs = [(labs[i], scs[i]) for i in rows]
        ok, nall, tin = KR.decide(recs, 1.3, d)
        r = RD.decide(recs, 1.3, meta["pools"][d], d)
        assert r["ok"] == ok and r["nall"] == nall and r["strict"] == ok
        assert r["ch"] == ((1.0 / nall) if (tin and nall) else 0.0)


def test_temperatures_match_c2_without_the_address_layer(small_models):
    recs, recs_c2 = [], []
    for k in range(4):
        run = S.simulate(_cfg(), 30 + k)
        tab, col = DX.base_pass(run, small_models, 1, k)
        meta = DX.meta_of(run, tab)
        meta.pop("labels")
        recs.append(dict(run=k, meta=meta, obs={"naive": DX.pack(*KR.vectors(col, tab["_rec"]["sub"].size))}))
        recs_c2.append(dict(run=k, vantages={"observer": tab["observer"]}))
    assert RD.temperatures(recs, "naive") == KR.temperatures(recs_c2)


def test_groups_by_stride_are_every_sth_record():
    meta = dict(ident=np.zeros(30, np.int64), u=np.arange(30.0)[::-1].copy())
    gs = RD.groups(meta, 3, 5)
    assert len(gs) == 10
    for rows, _ in gs:
        assert np.all(np.diff(np.sort(meta["u"][rows])) == 5)


def test_misspecified_holds():
    a, b = DX.misspecified(1), DX.misspecified(2)
    base = P.Config()
    for h in DX.HOLDS:
        x, y, z = getattr(base, h), getattr(a, h), getattr(b, h)
        assert np.isclose(y / x, 1.25) or np.isclose(y / x, 0.75)
        assert (y > x) == (z > x)
        assert np.isclose(z / x, 2.0) or np.isclose(z / x, 0.5)


def test_rate_model_without_the_address_layer_is_c3s():
    from sna import decoys as DC
    cfg = _cfg(R=1)
    seeds = [DX.MODEL_SEED0 + DX.SLOT["rate"] + k for k in range(2)]
    assert DX.rate_model(cfg, seeds) == DC.rate_model(cfg, seeds)


def test_seed_sets_are_new():
    assert DX.eval_seed(1, 0) != ST.eval_seed(1, 0)
    assert DX.MODEL_SEED0 > 1_000_500_000 and DX.DRY_SEED0 - DX.MODEL_SEED0 >= 50_000_000
    h = hashlib.sha256(b"sna-d-fresh|R=1|run=0").digest()
    assert DX.eval_seed(1, 0) == int.from_bytes(h[:8], "little") >> 1
