"""Checks of H4: outages without the schedule, the validator's stored log, and that nothing in H1 to H3 changed."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run_h4 as R4                                                    # noqa: E402
from sna import attacks as AT                                          # noqa: E402
from sna import gscore as GS                                           # noqa: E402
from sna import h as H                                                 # noqa: E402
from sna import hscore as HS                                           # noqa: E402
from sna import sim as S                                               # noqa: E402

NONE, LOG, H2 = R4.NONE, R4.LOG, R4.H2
SEED, DAY = 2_540_000_000, 86400.0
_R = {}


def _run(cid, N=30, k=0, **kw):
    key = (cid, N, k, tuple(sorted(kw.items())))
    if key not in _R:
        _R[key] = S.simulate(H.config(cid, N).with_(**kw), SEED + k)
    return _R[key]


# --------------------------------------------------------------------------- nothing that existed changed
def _dig(run):
    m = hashlib.sha256()
    for part in (run.events, run.subs, run.bundles or {}, run.queues or {}):
        for k in sorted(part):
            a = np.asarray(part[k])
            m.update(k.encode())
            m.update(str(a.dtype).encode())
            m.update(a.tobytes())
    return m.hexdigest()[:16]


# made with the code of main before H4 (f2916a6), numpy 2.4.6: every cell of H1 to H3 at its smallest crowd, seed DRY_SEED0 + 1000 N + 900
BEFORE = {"H1_single": "9bcde88a04150fd7",
          "H1_decoys": "bf526d95208af2d5",
          "H1_delay": "69a3155617fab107",
          "H2_off5_7d": "0e14b326e256a499",
          "H2_delay_off5_7d": "faafcdf2a36da02e",
          "H2_delay_off20_7d": "e68eea8dbd31c2f6",
          "H3_filler": "5a5a7027e8347c57",
          "H3_control": "5a5a7027e8347c57",
          "H3_plant_split": "5a5a7027e8347c57",
          "H3_plant_size": "5a5a7027e8347c57",
          "H3_plant_order": "5a5a7027e8347c57",
          "H3_plant_hold": "5a5a7027e8347c57",
          "H3_none": "6c93f7e403e773c1",
          "H3_no_mark": "5c6c96f0af008b74"}


@pytest.mark.parametrize("cid", [c.id for c in H.CELLS if c.exp in H.EXPERIMENTS])
def test_the_cells_of_h1_to_h3_reproduce_bit_for_bit(cid):
    N = min(H.REG[cid].Ns)
    if np.__version__ != "2.4.6":
        pytest.skip("the fingerprints were made with numpy 2.4.6")
    assert _dig(S.simulate(H.config(cid, N), H.DRY_SEED0 + 1000 * N + 900)) == BEFORE[cid]


def test_the_settings_and_places_of_h1_to_h3_are_those_of_the_full_run():
    jobs = json.loads((Path(H.ROOT) / "results" / "H" / "run_info.json").read_text())["jobs"]
    old = [(c.id, N) for c in H.CELLS if c.exp in H.EXPERIMENTS for N in c.Ns]
    assert {f"{c}|N{N}" for c, N in old} == set(jobs) and all(jobs[f"{c}|N{N}"]["hash"] == H.job_hash(c, N) for c, N in old)
    assert [c.id for c in H.CELLS].index(NONE) == 14 and [c.id for c in H.CELLS].index(LOG) == 15 and list(H.REG).index(H2) == 3


def test_all_runs_h1_to_h3_only():
    assert H.EXPERIMENTS == ("H1", "H2", "H3") and {c[:2] for c, _ in H.select()} == set(H.EXPERIMENTS)
    assert H.select(["H4"]) == [(c, N) for c in (NONE, LOG) for N in (30, 100, 300)] == H.select(cells=[NONE, LOG])


# --------------------------------------------------------------------------- H4a: the traffic
def test_both_arms_have_the_same_captures_and_the_same_outages():
    a, b = _run(NONE), _run(H2)
    assert a.cfg.horizon_s == b.cfg.horizon_s and a.clock0 == b.clock0 and a.bundles is None
    w = [S.World(H.config(c, 30), SEED) for c in (NONE, H2)]
    x, y = (S._outages(z, 30, False)[2] for z in w)
    assert x == y and sum(map(len, x)) > 20
    own = lambda r: set(zip(r.subs["src"][S.real_capture(r.subs)].tolist(), r.subs["t0"][S.real_capture(r.subs)].tolist()))      # noqa: E731
    p, q = own(a), own(b)                                                      # only captures that wait at the very end can differ
    assert len(p) > 10_000 and max((t for _, t in p ^ q), default=1e9) > a.cfg.warmup_s + a.cfg.measure_s
    # the bundles that H2 left out are the ones inside these outages
    T, sent = b.bundles["T"], b.bundles["sent"]
    off = np.zeros(T.shape, bool)
    for i, z in enumerate(x):
        for s, e in z:
            off[i] |= (T[i] >= s) & (T[i] < e)
    assert (sent == (~off & (T < b.cfg.horizon_s))).all() and off.any()


def test_a_capture_in_an_outage_leaves_when_it_ends_and_any_other_at_once():
    run = _run(NONE)
    s, out = run.subs, S._outages(S.World(run.cfg, SEED), 30, False)[2]
    n = 0
    for d, t, dep in zip(s["src"], s["t0"], s["dep"]):
        e = [e for a, e in out[d] if a <= t < e]
        assert dep == (e[0] if e else t)
        n += bool(e)
    assert 0.01 * s["t0"].size < n < 0.15 * s["t0"].size
    first = run.events["t_send"][np.stack([s[k][:, 0] for k in ("ev_cred", "ev_ca", "ev_cb")])]
    assert (first >= s["dep"]).all()                                           # then the device's own holds, as in H3_none
    assert np.isfinite(s["posted"][AT.scored_mask(run, np.arange(s["t0"].size))]).all()


def test_without_outages_the_arm_is_that_of_h3_none():
    cfg = H.config("H3_none", 30)
    a = S.simulate(cfg, SEED)
    b = S.simulate(H.config(NONE, 30).with_(offline_share=0.0, measure_s=cfg.measure_s, warmup_len=cfg.warmup_len, cooldown_len=cfg.cooldown_len), SEED)
    assert _dig(a) == _dig(b)
    assert H.model_config(H.config(NONE, 30)).hash_dict() == H.model_config(cfg).hash_dict()          # and it has the same timing models


def test_the_batchwise_scores_are_those_of_gscore():
    run = _run(NONE, measure_s=0.25 * DAY)
    m = AT.build_models(H.model_config(run.cfg).with_(devices=200), seed0=SEED + 500, runs=2)
    a, b = GS.scores(run, m, ("observer", "validator")), HS.scores_none(run, m)
    for v in ("observer", "validator"):
        assert a[v][0].shape == b[v][0].shape and a[v][0].shape[0] > 100
        assert np.allclose(a[v][0], b[v][0], rtol=0, atol=1e-9)
        assert (np.argmax(a[v][0], 1) == np.argmax(b[v][0], 1)).all()
    with pytest.raises(ValueError):
        HS.scores_none(run, m, ("gatekeeper",))


# --------------------------------------------------------------------------- H4b: the stored log
@pytest.fixture(scope="module")
def lag():
    return HS.log_lag(H.model_config(H.config(LOG, 30)), [SEED + 600 + k for k in range(4)])


def test_the_log_has_a_random_id_a_date_and_a_device_and_nothing_else():
    run = _run(LOG)
    log = HS.validator_log(run, np.random.default_rng(1))
    s = run.subs
    assert set(log) == {"tx_id", "date", "device"} and log["date"].size == s["src"].size and s["filler"].sum() > 0.8 * s["src"].size
    assert (np.diff(log["tx_id"]) > 0).all()                                   # ordered by the random id, so the order says nothing
    t = run.events["t_arr"][s["ev_cv1"]] + run.clock0
    want = np.zeros((30, 10), int)
    np.add.at(want, (s["src"], np.floor(t / DAY).astype(int)), 1)
    got = np.zeros((30, 10), int)
    np.add.at(got, (log["device"], log["date"]), 1)
    assert (got == want).all()
    assert abs(np.corrcoef(np.arange(t.size), log["date"])[0, 1]) < 0.01       # and none is left in the dates
    assert _dig(_run(LOG)) == _dig(_run(H2))                                   # the traffic is that of H2


def test_its_scores_depend_on_the_counts_per_device_and_date_only(lag):
    run = _run(LOG)
    clock, ids = np.unique(run.subs["posted"][np.isfinite(run.subs["posted"])])[200:500] + run.clock0, np.arange(30)
    log = HS.validator_log(run, np.random.default_rng(1))
    o = np.random.default_rng(2).permutation(log["date"].size)
    a, b = HS.scores_log(log, clock, ids, lag), HS.scores_log(dict(date=log["date"][o], device=log["device"][o]), clock, ids, lag)
    assert np.array_equal(a, b) and a.shape == (300, 30)


def test_the_probability_of_each_date(lag):
    assert 0 < lag[0] and lag[-1] < 3600                                        # minutes, so only records just after midnight have two dates
    mid = float(np.median(lag))
    last, p = HS.date_shares(np.array([5 * DAY, 5 * DAY + mid, 5 * DAY + lag[-1] + 1.0, 5 * DAY + 0.5 * DAY]), lag)
    assert np.allclose(p.sum(1), 1.0)
    date = [{int(d) - j: float(x) for j, x in enumerate(q)} for d, q in zip(last, p)]
    assert date[0][4] == 1.0                                                   # published at 00:00: received the day before
    assert abs(date[1][5] - 0.5) < 0.01 and abs(date[1][4] - 0.5) < 0.01
    assert date[2][5] == 1.0 and date[3][5] == 1.0
    # against the truth: records published in the first hour after midnight
    x, y = [], []
    for k in range(3):
        run = _run(LOG, 100, k)
        s = run.subs
        z = np.nonzero(np.isfinite(s["posted"]))[0]
        u, t = s["posted"][z] + run.clock0, run.events["t_arr"][s["ev_cv1"][z]] + run.clock0
        m = np.mod(u, DAY) <= 3600
        last, p = HS.date_shares(u[m], lag)
        x.append(p[:, 0])
        y.append(np.floor(t[m] / DAY) == last)
    x, y = np.concatenate(x), np.concatenate(y)
    assert x.size > 300
    for v in np.unique(x):
        q = x == v
        assert abs(y[q].mean() - v) < 5 * np.sqrt(max(v * (1 - v), 0.002) / q.sum()) + 0.02, v


def test_with_every_device_always_online_the_log_gives_chance(lag):
    rate = {K: [] for K in (1, 10, 50)}
    for k in range(16):
        run = _run(LOG, 30, k, offline_share=0.0)
        got = H.score_run(run, H.REG[LOG], None, None, lag, [3, k])["linked"]["stored_log"]
        for K in rate:
            rate[K].append(got[K][1] / got[K][0])
        _R.pop((LOG, 30, k, (("offline_share", 0.0),)))
    for K, r in rate.items():
        assert abs(np.mean(r) - 1 / 30) < 4 * max(np.std(r, ddof=1), 0.004) / np.sqrt(len(r)), (K, np.mean(r))


def test_the_log_finds_a_planted_signal(lag):
    """Records on the dates on which only one device was online name that device."""
    ids, clock = np.arange(5), np.arange(1, 8) * DAY + 0.5 * DAY
    n = np.full((9, 5), 960)
    n[:, 2] = [960, 0, 960, 0, 960, 0, 960, 0, 960]
    log = dict(date=np.repeat(np.arange(9), n.sum(1)), device=np.concatenate([np.repeat(ids, q) for q in n]))
    L = HS.scores_log(log, clock, ids, lag)
    assert (np.argmin(L[[0, 2, 4, 6]], 1) == 2).all() and np.allclose(L[[1, 3, 5]], np.log(960))


# --------------------------------------------------------------------------- the command and the tables
def test_the_paired_difference():
    M = np.stack([np.bincount(q, minlength=6) for q in np.random.default_rng(0).integers(0, 6, (2000, 6))]).astype(float)
    n = np.full(6, 100.0)
    a = np.array([90, 40, 70, 20, 60, 50.0])
    d = R4.difference(M, (a, n), (a - 10, n))
    assert np.allclose(d, 0.10)                                                # the runs vary, the pairs do not
    assert R4.difference(M, (a, n), (np.full(6, 50.0), n))[1] < 0 < R4.difference(M, (a, n), (np.full(6, 50.0), n))[2]


def test_it_does_not_start_without_committed_predictions(monkeypatch, tmp_path):
    monkeypatch.setattr(R4, "PREDICTIONS", tmp_path / "PREDICTIONS_H4.md")
    monkeypatch.setattr(R4, "OUT", tmp_path / "H4")
    with pytest.raises(SystemExit, match="is missing"):
        R4.main([])
    assert not (tmp_path / "H4").exists()


def test_the_command_end_to_end(monkeypatch, tmp_path):
    """Two runs of the smallest crowd: runs, partners, tables, and going on from finished runs."""
    monkeypatch.setattr(R4, "OUT", tmp_path / "H4")
    monkeypatch.setattr(R4, "DRY_RUNS", 2)
    monkeypatch.setattr(H, "QUICK", dict(timing=2, filler=1))
    for c in (NONE, LOG, H2):
        monkeypatch.setattr(H.REG[c], "Ns", (30,))
    run = H.run
    calls = []
    monkeypatch.setattr(H, "run", lambda *a, **k: (calls.append(1), run(*a, **dict(k, quick_models=True)))[1])
    monkeypatch.setattr(R4, "ProcessPoolExecutor", _Here)
    assert R4.main(["--dry", "--workers", "2"]) == 0
    d = tmp_path / "H4_dry_run"
    rows = json.loads((d / "tables" / "h4.json").read_text())
    assert len(rows) == 3 * len(H.KS) and {r["vantage"] for r in rows} == {"observer", "validator", "stored_log"} and len(calls) == 2
    for r in rows:
        assert [t["share"] for t in r["top"]] == [0.01, 0.05, 0.10] and r["guesses"] > 100 and len(r["h2"]) == 2
        assert all(len(x["difference"]) == 3 for x in r["h2"].values())
    per = json.loads((d / "tables" / "h4_runs.json").read_text())
    r = next(r for r in rows if r["vantage"] == "observer" and r["K"] == 10)
    hit, n = per[f"{NONE}|30|observer|10"]
    assert sum(n) == r["guesses"] and abs(sum(hit) / sum(n) - r["right"][0]) < 1e-12
    assert "No rate here is a result" in (d / "tables" / "h4.md").read_text() and (d / "estimate.md").exists()
    size = {p.name: p.stat().st_size for p in (d / "raw").iterdir()}
    assert R4.main(["--dry", "--workers", "2"]) == 0 and size == {p.name: p.stat().st_size for p in (d / "raw").iterdir()}


class _Here:
    """An executor that works in this process, so that what a test replaced stays replaced."""
    def __init__(self, *a, **k):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def map(self, fn, xs):
        return [fn(x) for x in xs]
