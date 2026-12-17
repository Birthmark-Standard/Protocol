"""Checks of the F series options (FPLAN.md B1 to B14) and the F registry."""
import copy
import hashlib
import pickle

import numpy as np
import pytest

from sna import attacks as AT
from sna import e6 as E6
from sna import eexp as EE
from sna import experiment as EX
from sna import f as F
from sna import fclass as FC
from sna import params as P
from sna import reporte as RE
from sna import sim as S
from sna import stronger as ST

from test_e import BEFORE, _fingerprint
from test_e6 import BEFORE_RATE, BEFORE_RATE_CFG

D = 1168.2274123090758
NEW = dict(rule1_skip_window=2400.0, partial_count=6, partial_random=True, partial_drop="later", diurnal_amp=0.6,
           filler_workload="W0", batch_min_wait_s=60.0, clock_random_start=True)
DEFAULTS = dict(rule1_skip_window=0.0, partial_count=-1, partial_random=False, partial_drop="", diurnal_amp=0.0,
                filler_workload="", batch_min_wait_s=0.0, clock_random_start=False)


def _cfg(R=1, scale=1.0, hours=6.0, **kw):
    return P.Config(real_rate=R * scale / D, decoy_rate=100 * scale / D, measure_s=hours * 3600, warmup_len=2616.75,
                    cooldown_len=2616.75, **kw)


# --------------------------------------------------------------------------- defaults, hash, seeds
@pytest.mark.parametrize("key", [(1, "W0"), (100, "W0"), (1, "W2mis"), (1, "W3")])
def test_written_out_f_defaults_give_the_e_runs_bit_for_bit(key):
    R, w = key
    cfg = P.Config(real_rate=R / D, decoy_rate=100 / D, measure_s=2 * 3600, warmup_len=2616.75, cooldown_len=2616.75,
                   workload=w, **DEFAULTS)
    assert _fingerprint(S.simulate(cfg, 3)) == BEFORE[key]


@pytest.mark.parametrize("key", list(BEFORE_RATE))
def test_written_out_f_defaults_give_the_e6_runs_bit_for_bit(key):
    sc, kw = BEFORE_RATE_CFG[key]
    cfg = P.Config(real_rate=sc / D, decoy_rate=100 * sc / D, measure_s=6 * 3600, warmup_len=2616.75, cooldown_len=2616.75,
                   **kw, **DEFAULTS)
    assert _fingerprint(S.simulate(cfg, 23)) == BEFORE_RATE[key]


def test_new_fields_change_the_hash_and_nothing_else():
    base = P.Config().hash_dict()
    assert all(f in P.NEW_FIELDS for f in NEW)
    assert P.Config(**DEFAULTS).hash_dict() == base
    for f, v in NEW.items():
        d = P.Config(**{f: v}).hash_dict()
        assert d[f] == v and {k: x for k, x in d.items() if k != f} == base


def test_options_without_their_switch_leave_the_run_alone():
    """Options that act only through another option change nothing on their own (B2, B4, B5)."""
    a = S.simulate(_cfg(hours=2), 5)
    for kw in (dict(partial_random=True), dict(partial_drop="later"), dict(partial_drop="first_relay"),
               dict(clock_random_start=True), dict(diurnal_amp=0.6)):
        assert _fingerprint(S.simulate(_cfg(hours=2, **kw), 5)) == _fingerprint(a), kw


def test_f_seeds_are_new():
    ev = {F.eval_seed(R, k) for R in (1, 100, 300) for k in range(1000)}
    assert len(ev) == 3000
    h = hashlib.sha256(b"sna-f|R=100|run=7").digest()
    assert F.eval_seed(100, 7) == int.from_bytes(h[:8], "little") >> 1
    old = {EE.eval_seed(R, k) for R in (1, 100) for k in range(400)} | {E6.eval_seed(1, k) for k in range(400)}
    old |= {ST.eval_seed(R, k) for R in (1, 100, 300) for k in range(400)}
    old |= {EX.traffic_seed(R, k, s) for s in ("c2", "e1") for R in (1, 100, 300) for k in range(100)}
    assert not ev & old
    f_ranges = [(F.MODEL_SEED0, F.MODEL_SEED0 + max(F.SLOT.values()) + 100_000), (F.dry_seed(1, 0), F.dry_seed(300, 999) + 1)]
    old_r = [(EX.MODEL_SEED0, EX.MODEL_SEED0 + 1_000_000), (EE.MODEL_SEED0, EE.MODEL_SEED0 + max(EE.SLOT.values()) + 100_000),
             (EE.DRY_SEED0, EE.dry_seed(100, 400)), (EX.E1_DRY_SEED0, EX.E1_DRY_SEED0 + 1000 * 300 + 100),
             (EX.E1_DRY_R1_SEED0, EX.E1_DRY_R1_SEED0 + 1000 * 300 + 100), (EX.CAL_SEED0, EX.CAL_SEED0 + EX.CAL_RUNS),
             (E6.MODEL_SEED0, E6.MODEL_SEED0 + max(E6.SLOT.values()) + 100_000), (E6.dry_seed(1, 0), E6.dry_seed(1, 999) + 1)]
    for a, b in f_ranges:
        for c, d in old_r:
            assert b <= c or d <= a, ((a, b), (c, d))
    assert F.dry_seed(300, 999) < F.DRY_SEED0 + 1_000_000 and F.MODEL_SEED0 + 1_000_000 < F.DRY_SEED0
    olds = {EX.SHUFFLE_SEED, E6.TIE_SEED, EE.TIE_SEED, EE.OTHERS_SEED, EE.SIGN_SEED, EE.PURITY_SEED, EE.BOOT_SEED,
            EE.GAMMA_SEED, ST.CEIL_SEED if hasattr(ST, "CEIL_SEED") else -1}
    news = {F.TIE_SEED, F.SHUFFLE_SEED, F.OTHERS_SEED, F.PURITY_SEED, F.SIGN_SEED, F.BOOT_SEED}
    assert len(news) == 6 and not news & olds


# --------------------------------------------------------------------------- B1: the skip window
def test_skip_window_39_minutes_skips_and_41_fires():
    """One synthetic device with two real submissions: one leaves 39 minutes before an hour's trigger, the other 41
    minutes before another hour's trigger. The first trigger is skipped, the second fires."""
    cfg = P.Config(real_rate=1 / 1200, decoy_rate=0.0, measure_s=10 * 3600, warmup_len=0.0, cooldown_len=0.0, rule1=True,
                   rule1_skip_window=2400.0)
    w = S.World(cfg, 41)
    trig = copy.deepcopy(w.rng_rule1)
    nh = int(np.ceil(cfg.horizon_s / 3600))
    u = np.sort(np.arange(nh)[None, :, None] * 3600.0 + trig.uniform(0.0, 3600.0, (1, nh, 1)), axis=2)[0, :, 0]
    h_skip, h_fire = 3, 7
    send = np.array([u[h_skip] - 39 * 60, u[h_fire] - 41 * 60])
    ids = w.ev.add(np.repeat(send, 3), np.repeat(send, 3) + 0.05, S.EXT, 0, 450, P.RT_APPDATA, S.K_BIRTHMARK)
    ids = ids.reshape(2, 3)
    w.lat_tab[0] = np.full((1, P.N_NODES), 0.05)
    real = dict(t0=send - 30.0, src=np.zeros(2, np.int64), ev_cred=ids[:, :1], ev_ca=ids[:, 1:2], ev_cb=ids[:, 2:3])
    dec = dict(t0=np.zeros(0), src=np.zeros(0, np.int64))
    (out,) = S._rule1(w, real, dec, 2)
    fired = out["t0"]
    assert not np.isclose(fired, u[h_skip]).any()
    assert np.isclose(fired, u[h_fire]).any()
    # every other trigger fires unless a send is within 40 minutes before it
    for h in range(nh):
        near = ((u[h] - send) < 2400) & ((u[h] - send) >= 0)
        assert np.isclose(fired, u[h]).any() == (not near.any() and u[h] < cfg.horizon_s)


def test_skip_window_uses_the_send_time_not_the_capture():
    run = S.simulate(_cfg(1, 1 / 6, hours=24, rule1=True, rule1_skip_window=2400.0), 9)
    s, ev = run.subs, run.events
    caps = S.real_capture(s) | (s["decoy"] & ~s["self_decoy"])
    first = np.minimum(np.minimum(ev["t_send"][s["ev_cred"][:, 0]], ev["t_send"][s["ev_ca"][:, 0]]), ev["t_send"][s["ev_cb"][:, 0]])
    for i in np.unique(s["src"][s["self_decoy"]])[:20]:
        snd = np.sort(first[caps & (s["src"] == i)])
        for u in s["t0"][s["self_decoy"] & (s["src"] == i)]:
            before = snd[snd <= u]
            assert before.size == 0 or u - before[-1] >= 2400.0


# --------------------------------------------------------------------------- B2: partial count
def test_fixed_six_partials_are_e6s_ratio_two_draw_for_draw():
    a = S.simulate(_cfg(hours=2, rule1=True, partial_ratio=2.0), 13)
    b = S.simulate(_cfg(hours=2, rule1=True, partial_count=6), 13)
    assert _fingerprint(a) == _fingerprint(b)
    assert (a.events["kind"] == S.K_PARTIAL).sum() == 6 * a.subs["t0"].size


def test_random_partials_are_poisson_with_mean_six():
    run = S.simulate(_cfg(1, hours=6, rule1=True, partial_count=6, partial_random=True), 13)
    ev = run.events
    m = ev["kind"] == S.K_PARTIAL
    n = np.bincount(ev["sub"][m], minlength=run.subs["t0"].size)
    assert abs(n.mean() - 6.0) < 0.15 and abs(n.var() - 6.0) < 0.6
    # the rest of the run is drawn as with a fixed count
    a = S.simulate(_cfg(1, hours=6, rule1=True, partial_count=6), 13)
    for k in ("t0", "src", "posted"):
        assert np.array_equal(a.subs[k], run.subs[k], equal_nan=True)


# --------------------------------------------------------------------------- B3: batch outputs
def test_batch_offsets_on_the_hour():
    run = S.simulate(_cfg(1, hours=12, rule1=True, reg_post_s=3600.0, post_phase_zero=True), 17)
    b = S.batch_offsets(run)
    assert np.allclose(b["u"], 3600.0 * b["batch"])
    assert (b["after"] >= 0).all() and set(np.unique(b["after"])) <= {0, 1, 2}
    s = run.subs
    assert np.allclose(np.ceil(s["t0"][b["sub"]] / 3600.0) + b["after"], b["batch"])


def test_batch_cut_off_option():
    a = S.simulate(_cfg(1, hours=6, reg_post_s=3600.0, post_phase_zero=True), 19)
    b = S.simulate(_cfg(1, hours=6, reg_post_s=3600.0, post_phase_zero=True, batch_min_wait_s=600.0), 19)
    ok = np.isfinite(a.subs["posted"])
    assert ((b.subs["posted"][ok] - b.subs["intake"][ok]) >= 600.0).all()
    assert (b.subs["posted"][ok] >= a.subs["posted"][ok]).all()


# --------------------------------------------------------------------------- B4: partial drop point
def test_drop_point_later_forwards_partials_and_leaves_the_rest():
    a = S.simulate(_cfg(hours=2, rule1=True, partial_count=6), 21)
    b = S.simulate(_cfg(hours=2, rule1=True, partial_count=6, partial_drop="later"), 21)
    c = S.simulate(_cfg(hours=2, rule1=True, partial_count=6, partial_drop="first_relay"), 21)
    assert _fingerprint(a) == _fingerprint(c)                  # first_relay: the same wire as E6's partials
    for k in ("t0", "src", "posted"):
        assert np.array_equal(a.subs[k], b.subs[k], equal_nan=True)
    pa = a.events["kind"] == S.K_PARTIAL
    fwd = b.partial_fwd
    assert fwd.shape[0] == pa.sum()
    ev = b.events
    assert (ev["src"][fwd[:, 1]] == ev["dst"][fwd[:, 0]]).all() and (ev["dst"][fwd[:, 1]] != ev["dst"][fwd[:, 0]]).all()
    assert (ev["t_send"][fwd[:, 1]] >= ev["t_arr"][fwd[:, 0]]).all()
    ca, cb = AT.candidates(a), AT.candidates(b)
    assert np.array_equal(ca["t"], cb["t"])                     # the observer sees the same first-hop packets
    part = cb["sub"] < 0
    assert np.isnan(ca["hold"][part]).all() and np.isfinite(cb["hold"][part]).all()


def test_drop_point_first_relay_leaves_partials_out_at_their_first_hop():
    cfg = _cfg(100, hours=1, rule1=True, partial_count=6, partial_drop="first_relay")
    run = S.simulate(cfg, 21)
    m = AT.build_models(cfg.with_(partial_drop=""), seed0=F.MODEL_SEED0 + 999_000, runs=1)
    hk = ST._Hooks()
    tab = AT.compute(run, m, np.random.default_rng(1), vantages=("first_hop",), hooks=hk.dict())
    cand = tab["_cand"]
    assert "partial" in cand and cand["partial"].sum() > 0
    seen = {}

    def node(X, rows, lo, hi, W):
        own = (cand["node"][lo:hi, 0] == X) & cand["partial"][lo:hi]
        seen[X] = seen.get(X, 0) + int(np.isfinite(W[:, own]).sum())
    hk2 = {"node": node}
    AT.compute(run, m, np.random.default_rng(1), vantages=("first_hop",), hooks=hk2)
    assert sum(seen.values()) == 0


# --------------------------------------------------------------------------- B5: population law
def test_w2_joint_with_zero_amplitude_is_w2_joint_bit_for_bit():
    a = S.simulate(_cfg(100, hours=2, workload="W2"), 3)
    b = S.simulate(_cfg(100, hours=2, workload="W2", diurnal_amp=0.0, clock_random_start=True), 3)
    assert _fingerprint(a) == _fingerprint(b)


def test_daily_factor_on_w2_keeps_the_mean_and_has_the_shape():
    days = 2.0
    base = _cfg(1, hours=24 * days, workload="W2")
    cnt0, cnt1, hist = [], [], np.zeros(24)
    for sd in range(3):
        a = S.simulate(base.with_(warmup_len=0.0, cooldown_len=0.0), 50 + sd)
        b = S.simulate(base.with_(warmup_len=0.0, cooldown_len=0.0, diurnal_amp=0.6), 50 + sd)
        cnt0.append(a.subs["t0"].size)
        cnt1.append(b.subs["t0"].size)
        hist += np.bincount((np.mod(b.subs["t0"], 86400) // 3600).astype(int), minlength=24)
    assert abs(np.sum(cnt1) / np.sum(cnt0) - 1) < 0.03
    peak, trough = hist[13:16].mean(), hist[1:4].mean()
    assert peak / trough > 3.0                              # 1.6 against 0.4 at the extremes
    # the multipliers and sessions are the joint draw's
    assert np.array_equal(a.population["real_mult"], b.population["real_mult"])


def test_random_clock_start_is_a_whole_hour_per_run():
    cfg = _cfg(100, hours=2, workload="W2", diurnal_amp=0.6, clock_random_start=True)
    starts = {S.simulate(cfg, sd).population["clock0"] for sd in range(12)}
    assert len(starts) > 3 and all(x % 3600 == 0 and 0 <= x < 86400 for x in starts)


# --------------------------------------------------------------------------- B6: fillers
def test_fillers_on_their_own_law_leave_the_real_traffic_alone():
    a = S.simulate(_cfg(100, hours=2, workload="W2", diurnal_amp=0.6), 7)
    b = S.simulate(_cfg(100, hours=2, workload="W2", diurnal_amp=0.6, filler_workload="W0"), 7)
    ra, rb = ~a.subs["decoy"], ~b.subs["decoy"]
    assert np.array_equal(a.subs["t0"][ra], b.subs["t0"][rb])
    # W0 fillers: every filler at one rate
    _, c = np.unique(b.subs["src"][b.subs["decoy"]], return_counts=True)
    assert c.var() < 3 * c.mean()


def test_f6_sets_are_exact():
    for cid, (n_r, n_f) in (("F6_n101", (1, 100)), ("F6_n201", (1, 200)), ("F6_n101_f50", (51, 50)), ("F6_n101_f10", (91, 10))):
        cfg = F.config(cid, 1)
        assert (cfg.real_devices, cfg.decoy_sources) == (n_r, n_f), cid


# --------------------------------------------------------------------------- B7, B8: groups and K
def test_groups_device_filter():
    meta = dict(ident=np.array([1, 2, 1, 2, 1, 3]), u=np.arange(6.0))
    assert [(list(r), d) for r, d in RE.groups(meta, 2, 1, devices={1})] == [([0, 2], 1)]
    assert len(RE.groups(meta, 1, 1, devices={2, 3})) == 3


def test_k_sweep_and_windows():
    c = F.REG["F2_on"]
    assert c.opts["Ks"] == (1, 2, 5, 10, 20, 50)
    assert F.config("F2_on", 100).measure_s == 72_000.0
    assert F.config("F2_on", 1).measure_s == EX.window_s(1, D, 3600.0)


# --------------------------------------------------------------------------- B9: classifier
def test_classifier_separates_separable_units_and_auc_matches():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(2000, 7))
    y = (X[:, 0] + 0.1 * rng.normal(size=2000) > 0).astype(np.int8)
    m = FC.fit([dict(X=X, label=y)])
    p = FC.predict(m, X)
    assert FC.auc(p, y) > 0.97
    from sna import analyze as AN
    assert abs(FC.auc(p, y) - AN.auc_clustered(p, y, np.zeros(y.size))["auc"]) < 1e-12
    est, lo, hi = FC.auc_boot([(p[:1000], y[:1000]), (p[1000:], y[1000:])], 1, reps=50)
    assert lo <= est <= hi


def test_classifier_units_label_rule1_decoys():
    run = S.simulate(_cfg(1, hours=6, rule1=True, rule1_skip_window=2400.0, partial_count=6), 31)
    for v in FC.VANTAGES:
        un = FC.units(run, v)
        assert un["X"].shape[1] == len(FC.FEATURES)
        assert np.array_equal(un["label"].astype(bool), run.subs["self_decoy"][un["sub"]])
    obs = FC.units(run, "observer")
    assert obs["sub"].size == run.subs["t0"].size


# --------------------------------------------------------------------------- B13, B14: the registry
def test_registry_covers_the_plan():
    exps = {c.exp for c in F.CELLS}
    assert exps == {"F1", "F2", "F3", "F4", "F6", "F7", "F9", "F10", "F11", "F12"}
    assert set(F.NOT_BUILT) == {"F5", "F8"}
    assert len({c.id for c in F.CELLS}) == len(F.CELLS)
    for c in F.CELLS:
        assert c.runs > 0 and c.Rs
        for R in c.Rs:
            F.config(c.id, R)
    assert {R for c in F.CELLS if c.exp == "F1" for R in c.Rs} == {1, 100, 300}
    assert all(c.Rs == (1,) for c in F.CELLS if c.exp == "F6")
    for c in F.CELLS:
        if c.exp not in ("F1", "F6", "F10"):
            assert c.Rs == (1, 100), c.id
    # every F cell runs the mechanism unless its options turn it off
    on = F.config("F1_main", 1)
    assert on.rule1 and on.rule1_skip_window == 2400.0 and on.partial_count == 6 and on.reg_post_s == 3600.0
    assert on.post_phase_zero and on.workload == "W2" and on.diurnal_amp == P.DIURNAL_AMP and on.partial_drop == "later"


# --------------------------------------------------------------------------- F1 against E1
def test_f1_mechanism_off_w0_cell_reproduces_e1_decisions(tmp_path):
    """Code regression only: F1's mechanism-off W0 cell, given E1's seed, models and tie order, gives E1's worker's
    tables."""
    R, run_id = 1, 0
    win = dict(warmup=EE.E_PARAMS["warmup"], window=EE.E_PARAMS["window"], cooldown=EE.E_PARAMS["cooldown"])
    assert F.config("F1_off_w0", R) == EX.config(EX.MAIN, R, D, win)
    m = AT.build_models(P.Config(**EX.CONFIGS[EX.MAIN]), seed0=EX.MODEL_SEED0, runs=2)
    (tmp_path / "models").mkdir()
    (tmp_path / "models" / "main.pkl").write_bytes(pickle.dumps(m))
    (tmp_path / "run_info.json").write_text('{"seed_set": "e1"}')
    EX._W.clear()
    (_, e1), = EX.worker(tmp_path, EX.MAIN, R, run_id, D, win)
    run = S.simulate(F.config("F1_off_w0", R), EX.traffic_seed(R, run_id, "e1"))
    rng = np.random.default_rng([EX.SHUFFLE_SEED, list(EX.CONFIGS).index(EX.MAIN), int(R), run_id])
    f1 = F.vantage_record(run, m, rng)
    assert set(f1["vantages"]) == set(e1["vantages"])
    for v, t in e1["vantages"].items():
        for k, x in t.items():
            assert np.array_equal(np.asarray(x), np.asarray(f1["vantages"][v][k]), equal_nan=True), (v, k)
    for k, x in e1["shuffle_test"].items():
        assert np.array_equal(np.asarray(x), np.asarray(f1["shuffle_test"][k])), k


# --------------------------------------------------------------------------- the streamed tables (FPLAN.md, Sam's decision 1)
def test_slow_controls_are_not_run_at_r300():
    for c in ("F1_ctl_first_relay_content", "F1_ctl_first_relay_f"):
        assert F.REG[c].Rs == (1, 100)
    assert F.REG["F1_ctl_no_holds"].Rs == (1, 100, 300) and F.REG["F1_main"].Rs == (1, 100, 300)


def _write_raw(out, name, recs):
    import gzip
    (out / "raw").mkdir(exist_ok=True)
    with gzip.open(out / "raw" / f"{name}.pkl.gz", "ab") as fh:
        for r in recs:
            pickle.dump(r, fh)
            fh.flush()


def test_streamed_tables_equal_the_all_at_once_tables(tmp_path, monkeypatch):
    """A small case of each table kind: the rows of the streamed build equal those of the build that loads every run at
    once, bit for bit. The raw files hold the runs out of order, in two gzip members, with one run recorded twice."""
    import json
    tk = F.Cell("T", "k", (1,), "krecord", {}, dict(observers=("naive", "rate_fit", "capture", "oracle", "baseline", "volume"),
                                                  Ks=(1, 2), groups=True, classifier=True, pair=True, window={1: 6 * 3600.0}))
    to = F.Cell("T", "o", (1,), "krecord", {}, dict(observers=("naive",), others=True, window={1: 6 * 3600.0}))
    tv = F.Cell("T", "v", (1,), "vantages", {}, dict(window={1: 2 * 3600.0}))
    for c in (tk, to, tv):
        monkeypatch.setitem(F.REG, c.id, c)
    (tmp_path / "run_info.json").write_text(json.dumps({"seed_set": F.SEED_SETS[1], "quick_models": True}))
    F._C.clear()
    for c in (tk, to, tv):
        name = F.rec_name(c.id, 1)
        recs = {k: F.work(tmp_path, c.id, 1, k)[0][1] for k in range(4)}
        _write_raw(tmp_path, name, [recs[2], recs[0], recs[3]])
        _write_raw(tmp_path, name, [recs[1], recs[0]])               # a second member; run 0 again
        a = F.cell_rows(tmp_path, name, stream=False)
        b = F.cell_rows(tmp_path, name, stream=True)
        assert json.dumps(a, default=str) == json.dumps(b, default=str), c.id
        assert any(r["kind"] in ("krecord", "vantage") for r in a)
        assert [r for r in a if r["kind"] == "cost"][0]["runs"] == 4
    assert any(r["kind"] == "auc" for r in F.cell_rows(tmp_path, F.rec_name(tk.id, 1)))


# --------------------------------------------------------------------------- F1 follow-up: shuffle check and groups
def test_permutation_shuffle_check_and_f1_groups(tmp_path, monkeypatch):
    """The permutation check judges the observer's label shuffle against its stored permutation draws and leaves every
    other row alone; F1 at R = 1 gets group rows whose runs add up to the cell's runs."""
    import json
    tv = F.Cell("T", "v", (1,), "vantages", {}, dict(window={1: 2 * 3600.0}))
    monkeypatch.setitem(F.REG, tv.id, tv)
    (tmp_path / "run_info.json").write_text(json.dumps({"seed_set": F.SEED_SETS[1], "quick_models": True}))
    F._C.clear()
    name = F.rec_name(tv.id, 1)
    _write_raw(tmp_path, name, [F.work(tmp_path, tv.id, 1, k)[0][1] for k in range(4)])
    a = F.cell_rows(tmp_path, name)
    monkeypatch.setattr(F, "SHUFFLE_CHECK", "permutation")
    b = F.cell_rows(tmp_path, name)
    sa = {r["vantage"]: r for r in a if r["kind"] == "shuffle"}
    sb = {r["vantage"]: r for r in b if r["kind"] == "shuffle"}
    assert sb["Passive observer"]["check"] == "permutation" and sb["Passive observer"]["lo"] <= sb["Passive observer"]["hi"]
    assert all(sb[v]["passed"] is None for v in sb if v != "Passive observer")
    assert all(sa[v]["rate"] == sb[v]["rate"] for v in sa)
    rest = lambda rows: [json.dumps(r, default=str) for r in rows if r["kind"] != "shuffle"]  # noqa: E731
    assert rest(a) == rest(b)
    g = [r for r in a if r["kind"] == "e1_group" and r["vantage"] == "Passive observer"]
    by = {r["group"]: r["runs"] for r in g}
    assert by["rate tertile 1 (low)"] + by["rate tertile 2"] + by["rate tertile 3 (high)"] == 4
    assert by["sessions"] + by["no sessions"] == 4
