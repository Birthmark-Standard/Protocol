"""Checks of H5: the 6-hour marks, their release, the attackers that read them, and the command. test_h4.py checks that the cells of H1 to
H3 did not change."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run_h5 as R5                                                    # noqa: E402
from sna import h as H                                                 # noqa: E402
from sna import hscore as HS                                           # noqa: E402
from sna import params as P                                            # noqa: E402
from sna import sim as S                                               # noqa: E402
from test_h4 import _dig, _Here                                  # noqa: E402

SEED, HOUR, DAY = 2_542_000_000, 3600.0, 86400.0
NOW, SEG, NOWL, SEGL = (x for p in R5.PAIRS for x in p[:2])
_R = {}


def _run(cid, N=30, k=0, **kw):
    key = (cid, N, k, tuple(sorted(kw.items())))
    if key not in _R:
        _R[key] = S.simulate(H.config(cid, N).with_(**kw), SEED + k)
    return _R[key]


@pytest.fixture(scope="module")
def models():
    mc = H.model_config(H.config(SEG, 30))
    wc = H.config(SEG, 30).with_(devices=60, real_rate=60 * 3 / HOUR, measure_s=DAY, bundle_fill=False)
    return HS.build_models(mc, SEED + 500, 3), HS.bundle_weights(wc, [SEED + 600, SEED + 601])


# --------------------------------------------------------------------------- nothing that existed changed
def test_the_new_option_is_off_by_default_and_the_cells_are_at_the_end():
    assert P.Config().release_drain_s == 0.0 and "release_drain_s" in P.NEW_FIELDS and "release_drain_s" not in P.Config().hash_dict()
    assert [c.exp for c in H.CELLS[16:]] == ["H5"] * 5 and all(c.exp != "H5" for c in H.CELLS[:16])
    assert {c[:2] for c, _ in H.select()} == {"H1", "H2", "H3"} and len(H.select(["H5"])) == 16
    jobs = json.loads((Path(H.ROOT) / "results" / "H4_dry_run" / "run_info.json").read_text())["jobs"]
    assert all(jobs[f"{c}|N{N}"]["hash"] == H.job_hash(c, N) for c, N in H.select(["H4"]))


def test_the_current_design_is_that_of_h2_on_the_longer_run():
    a, b = H.config(NOW, 30), H.config("H2_off5_7d", 30)
    assert a.with_(warmup_len=b.warmup_len, cooldown_len=b.cooldown_len).hash_dict() == b.hash_dict()
    d = H.config(R5.D24, 30)
    assert all((H.config(c, 30).warmup_len, H.config(c, 30).cooldown_len, H.config(c, 30).measure_s) == (d.warmup_len, d.cooldown_len, d.measure_s) for c in (NOW, SEG, NOWL, SEGL))


def test_the_seven_day_cells_have_the_same_captures_and_outages():
    runs = {c: _run(c, 30, 0) for c in (NOW, SEG, SEGL, R5.D24)}
    cap = {c: np.sort(r.subs["t0"][AT_scored(r)]) for c, r in runs.items()}
    assert cap[NOW].size > 10_000 and np.array_equal(cap[NOW], cap[SEG])
    assert np.isin(cap[R5.D24], cap[NOW]).all()                                # with 2 places, a busy device still has some waiting at the end
    assert all(np.array_equal(runs[NOW].bundles["captures"], r.bundles["captures"]) for r in runs.values())
    assert all(np.array_equal(runs[NOW].bundles["sent"], runs[c].bundles["sent"]) for c in (SEG, R5.D24))
    up = runs[SEGL].bundles["sent"]
    gaps = lambda s: np.diff(np.flatnonzero(np.diff(np.r_[1, s.ravel(), 1].astype(int))))[::2]           # noqa: E731
    assert gaps(up).mean() > 2 * gaps(runs[SEG].bundles["sent"]).mean()                                  # the outages are longer


def AT_scored(run):
    t = run.subs["t0"]
    return S.real_capture(run.subs) & (t >= run.cfg.warmup_s) & (t < run.cfg.warmup_s + run.cfg.measure_s)


# --------------------------------------------------------------------------- the marks and the release
def test_every_ordinary_mark_is_the_next_one_of_four_a_day():
    for k in range(3):                                                         # the clock time of time zero is another hour in each
        run = _run("H5_seg6_single", 10, k)
        s, o = run.subs, ~run.subs["kind"]
        assert np.allclose(np.mod(s["release"][o] + run.clock0 - 300.0, 6 * HOUR), 0.0)
        ahead = s["release"][o] - s["dep"][o]
        assert ahead.min() >= 900.0 - 1e-6 and ahead.max() < 900.0 + 6 * HOUR
        d = s["release"][~o]
        assert np.allclose(np.mod(d + run.clock0, DAY), 12 * HOUR + 300.0)
    assert len({_run("H5_seg6_single", 10, k).clock0 for k in range(3)}) > 1


def test_a_segment_leaves_over_an_hour_in_random_order_and_the_daily_mark_shares_its_queue():
    run = _run("H5_seg6_single", 30)
    s, ev, q = run.subs, run.events, run.queues
    clock = np.round(np.mod(q["mark"] + run.clock0, DAY))
    assert set(clock) == {300.0, 300.0 + 6 * HOUR, 300.0 + 12 * HOUR, 300.0 + 18 * HOUR}
    assert np.unique(np.stack([q["relay"], q["mark"]], 1), axis=0).shape[0] == q["relay"].size            # one queue a relay and mark
    full = (q["mark"] > 1.1 * DAY) & (q["mark"] < run.cfg.warmup_s + run.cfg.measure_s)
    noon = clock == 300.0 + 12 * HOUR
    ratio = q["queue"][full & noon].mean() / q["queue"][full & ~noon].mean()
    assert 1.8 < ratio < 2.2                                                   # 192 and 192 of a device, against 192
    assert (q["last"] - q["mark"] <= HOUR).all() and (q["batch"] == np.ceil(q["queue"] / 60)).all()
    for name, _ in HS.SECOND:
        out = ev["t_send"][s[name][:, 2]] - s["release"]
        assert out.min() >= 0 and 0.4 * HOUR < np.median(out) < 0.8 * HOUR and out.max() < HOUR + 3 * 300.0 + 60.0
    z = s["release"] == np.unique(s["release"])[6]                             # within a segment the order says nothing about the bundle
    out = ev["t_send"][s["ev_ca"][z, 2]]
    assert abs(np.corrcoef(out, s["dep"][z])[0, 1]) < 0.05


def test_every_capture_publishes_after_its_segment():
    run = _run(SEG)
    s = run.subs
    z = AT_scored(run)
    assert np.isfinite(s["posted"][z]).all() and run.bundles["late"].sum() == 0
    wait = s["posted"][z] - s["release"][z]
    assert wait.min() > 0 and wait.max() < 2.2 * HOUR
    assert (np.mod(s["posted"][z], 900.0) < 1e-6).all()


def test_the_drain_needs_the_daily_drain():
    with pytest.raises(ValueError, match="release_drain_s"):
        S.simulate(H.config(SEG, 30).with_(release_drain_s=1800.0), 1)


# --------------------------------------------------------------------------- the attackers
def test_the_attackers_read_the_marks_that_the_devices_wrote(models):
    run = _run(SEG)
    ev = HS.evidence(run)
    o = AT_scored(run)
    assert np.allclose(HS.marks_of(run, run.subs["dep"][o]), run.subs["release"][o])
    b = HS.Bundles(run, ev, models[1])
    assert HS.drained(run.cfg) and not HS.drained(_run(NOW).cfg) and HS.drained(_run(R5.D24).cfg)
    assert b.m.size < 50 and np.allclose(np.diff(b.m), 6 * HOUR)
    y = run.subs["posted"][o] - run.subs["release"][o]
    assert np.isfinite(models[0].pdf["g"](y)).mean() > 0.999                   # the model knows how long a record takes after its mark


def test_the_validator_spreads_what_it_expects_of_a_mark_over_all_that_came_after_it(models):
    """At 12:05 the filler of the 24-hour places arrives too. The validator that knows the gaps must then still give each device the
    share that the observer that knows them gives it."""
    run = _run(SEG)
    sc = HS.scores(run, models[0], ("observer", "validator"), 0.0, np.random.default_rng(1), models[1])
    ev = sc["_ev"]
    noon = np.mod(ev.us + run.clock0 - 300.0 - 12 * HOUR, DAY)
    for part in ((noon > 1200) & (noon < 5000), (noon > 1200 + 6 * HOUR) & (noon < 5000 + 6 * HOUR)):
        a, b = (sc[v][0][part] for v in ("observer_informed", "validator_informed"))
        a, b = a - np.median(a, 1)[:, None], b - np.median(b, 1)[:, None]
        ok = (a > -20) & (b > -20)
        assert part.sum() > 20 and np.abs(a - b)[ok].max() < 0.6               # without it 1.1 at 12:05, for a device with a gap


def test_the_classes_of_waiting_captures():
    assert np.array_equal(HS.gap_edges(H.config(SEG, 30)), HS.GS.GAP_EDGES) and HS.gap_edges(H.config(SEGL, 30)).size == HS.GS.GAP_EDGES.size + 3
    run = _run(SEGL)
    f, sent = HS.bundle_features(run), run.bundles["sent"]
    assert (f[sent] >= 0).all() and (f[~sent] == -1).all() and f.max() < 10 * 9 and np.unique(f[sent] % 9).max() >= 6


def test_all_attackers_run(models):
    rec = H.score_run(_run(SEG, measure_s=3 * DAY), H.REG[SEG], models[0], models[1], None, [3, 1])
    assert set(rec["linked"]) == set(H.LINKERS) | {"observer_informed", "validator_informed"}
    assert all(len(rec["linked"][v][10]) == 6 and rec["linked"][v][10][0] == 90 for v in rec["linked"])
    one = H.score_run(_run("H5_seg6_single", 30), H.REG["H5_seg6_single"], models[0], None, None, [3, 2])
    assert set(one["v"]) == set(HS.ALL_V)


# --------------------------------------------------------------------------- the command and the tables
def test_times_and_peaks():
    raw = [dict(us=np.array([7200.0, 10800.0]), batch=np.array([0, 0, 1]), t0=np.array([0.0, 3600.0, 3600.0]), traffic=dict(lost=1, waiting=2),
                load={r: dict(profile=np.r_[np.full(10, 6.0), np.ones(1430)]) for r in H.ROLES})]
    t = R5.times(raw)
    assert t["median"] == 2.0 and t["longest"] == 2.0 and t["records"] == 3 and t["lost"] == 1 and t["waiting"] == 2
    p = R5.peaks(raw)["content"]
    assert p[0] == pytest.approx(60 / (1490 / 144)) and p[1] == p[2] == p[3] == pytest.approx(10 / (1490 / 144))


def test_it_does_not_start_without_committed_predictions(monkeypatch, tmp_path):
    monkeypatch.setattr(R5, "PREDICTIONS", tmp_path / "PREDICTIONS_H5.md")
    monkeypatch.setattr(R5, "OUT", tmp_path / "H5")
    with pytest.raises(SystemExit, match="is missing"):
        R5.main([])
    assert not (tmp_path / "H5").exists()


def test_the_command_end_to_end(monkeypatch, tmp_path):
    monkeypatch.setattr(R5, "OUT", tmp_path / "H5")
    monkeypatch.setattr(R5, "DRY_RUNS", 2)
    monkeypatch.setattr(H, "QUICK", dict(timing=2, filler=1))
    for c in (NOW, SEG, NOWL, SEGL, R5.D24, R5.SINGLE):
        monkeypatch.setattr(H.REG[c], "Ns", (30,))
    run = H.run
    monkeypatch.setattr(H, "run", lambda *a, **k: run(*a, **dict(k, quick_models=True)))
    monkeypatch.setattr(R5, "ProcessPoolExecutor", _Here)
    assert R5.main(["--dry", "--workers", "2"]) == 0
    d = tmp_path / "H5_dry_run"
    rows = json.loads((d / "tables" / "h5.json").read_text())
    z = [r for r in rows if r["kind"] == "linked"]
    assert len(z) == 4 * 7 * len(H.KS) and len([r for r in rows if r["kind"] == "single"]) == 9 and len([r for r in rows if r["kind"] == "cell"]) == 5
    assert all(set(r["beside"]) == {NOW: set(), SEG: {NOW, R5.D24}, NOWL: set(), SEGL: {NOWL}}[r["cell"]] for r in z)
    now = {(r["vantage"], r["K"]): r["right"][0] for r in z if r["cell"] == NOW}
    for r in z:
        if r["cell"] == SEG:
            b = r["beside"][NOW]
            assert b["right"][0] == now[(r["vantage"], r["K"])] and b["difference"][0] == pytest.approx(r["right"][0] - b["right"][0])
    assert "No rate here is a result" in (d / "tables" / "h5.md").read_text() and (d / "estimate.md").exists()
    size = {p.name: p.stat().st_size for p in (d / "raw").iterdir()}
    assert R5.main(["--dry", "--workers", "2"]) == 0 and size == {p.name: p.stat().st_size for p in (d / "raw").iterdir()}


def test_the_runs_are_reproducible():
    assert _dig(_run("H5_seg6_single", 10, 1)) == _dig(S.simulate(H.config("H5_seg6_single", 10), SEED + 1))
