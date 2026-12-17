"""Experiment E6: the device decoy mechanism and the K-record attacker (PREDICTIONS_E6.md).

The mechanism (params rule1, rule1_skip, partial_ratio, post_phase_zero; sim._rule1 and sim._partials):
  rule 1   every identity, real and decoy alike, sends a full decoy transaction at a random time in every clock hour,
           skipped when the identity already captured earlier in that hour (rule1_skip);
  rule 2   three partial first-hop packets accompany every transaction an identity sends (partial_ratio 1.0);
  batch    records post in a batch on the hour (reg_post_s 3600, post_phase_zero), so a record's public time is the
           hour.
The foundation decoy identities stay as filler: they are the existing decoy population and follow the same rules.

Cells, all at R = 1 with the address layer off. Capture laws: W0 (the default rate), low (every rate x 1/6) and sess
(E3's W2mis: the real device always has sessions). Arms: the control (no mechanism, posting every 120 s as E1 to E5),
rule 1 with the hourly batch, rule 1 at exact times (posting every 120 s, low only), rule 1 without the skip (low
only), and rules 1 and 2 with the hourly batch. Eleven cells.

Observers, all passive: naive; rate-aware with counts fitted per cell; capture-aware; the capture-distinct oracle;
and the baseline observer (baseline_scores). K = 1, 5 and 10, each K > 1 group K consecutive real records of one
device (stride 1, purity 1).

Seeds. Evaluation: the first 8 bytes of SHA-256 of 'sna-e6-eval|R=1|run=<run id>', shifted right one bit. Models:
MODEL_SEED0 onward. Dry runs: DRY_SEED0 + 1000 R + run id. None is used by any earlier experiment, run or model.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import numpy as np

from . import attacks as AT
from . import eexp as EE
from . import experiment as EX
from . import krecord as KR
from . import params as P
from . import sim as S
from . import stronger as ST

ROOT = EE.ROOT
EVAL_TAG = "sna-e6-eval"
MODEL_SEED0 = 1_990_000_000
DRY_SEED0 = 1_995_000_000
TIE_SEED = 19_600_000
SLOT = dict(main=0, hourly=100_000, capture=200_000, capture_hourly=300_000, rate_fit=400_000)
RATE_FIT_RUNS = 200                            # model runs per cell for the fitted count model, as E3 at R = 1
SEED_SETS = EE.SEED_SETS
R = 1
KS = (1, 5, 10)
RUNS = 400                                     # runs per cell of the full run
D = EE.E_PARAMS["D"]
HOURLY_POST_S = 3600.0
# the hourly cells' warm-up and cool-down: the main configuration's (the longest capture to finalization measured in the
# calibration, plus 5 minutes), plus the most an hourly batch can add to a record's wait, 3,600 - 120 s
HOURLY_WARMUP = EE.E_PARAMS["warmup"] + (HOURLY_POST_S - P.REG_POST_S)
HOURLY_COOLDOWN = EE.E_PARAMS["cooldown"] + (HOURLY_POST_S - P.REG_POST_S)
LOW_SCALE = 1.0 / 6.0
LOW_MIN_REAL = 100                             # the low law's window: at least 100 real records per run on average

LAWS = {"W0": dict(scale=1.0, kw={}), "low": dict(scale=LOW_SCALE, kw={}), "sess": dict(scale=1.0, kw=dict(workload="W2mis")),
        "sessm": dict(scale=1.0, kw=dict(workload="W2"))}   # sess matched: E3's joint W2, the device drawn like every decoy
BATCH = dict(reg_post_s=HOURLY_POST_S, post_phase_zero=True)
ARMS = {"control": {}, "r1": dict(rule1=True, **BATCH), "r1exact": dict(rule1=True),
        "r1noskip": dict(rule1=True, rule1_skip=False, **BATCH), "r12": dict(rule1=True, partial_ratio=1.0, **BATCH),
        "batch": dict(BATCH), "r1x3": dict(rule1=True, rule1_rate=3, **BATCH)}
ARM_TEXT = {"control": "control: no mechanism, posting every 120 s", "r1": "rule 1 with skip, hourly batch",
            "r1exact": "rule 1 with skip, exact times (posting every 120 s)", "r1noskip": "rule 1 without skip, hourly batch",
            "r12": "rules 1 and 2 (partial ratio 1.0), hourly batch", "batch": "batch only (hourly batch, no rule 1)",
            "r1x3": "rule 1 at 3 an hour with skip, hourly batch"}
CELLS = (("W0", "control"), ("W0", "r1"), ("W0", "r12"),
         ("low", "control"), ("low", "r1"), ("low", "r1exact"), ("low", "r1noskip"), ("low", "r12"),
         ("sess", "control"), ("sess", "r1"), ("sess", "r12"),
         # the addendum (PREDICTIONS_E6.md), added after the first dry run
         ("W0", "batch"), ("low", "batch"), ("sess", "batch"), ("low", "r1x3"), ("sessm", "control"), ("sessm", "r1"))
ADDENDUM = ("W0_batch", "low_batch", "sess_batch", "low_r1x3", "sessm_control", "sessm_r1")
VARIANTS = tuple(f"{law}_{arm}" for law, arm in CELLS)
OBSERVERS = ("naive", "rate_fit", "capture", "oracle", "baseline")
LABEL = dict(EE.LABEL, rate_fit="rate-aware observer, counts fitted per cell",
             baseline="baseline observer (packet count against the address's own long-run rate)")


# =========================================================================== seeds and configurations
def eval_seed(R_, run_id):
    h = hashlib.sha256(f"{EVAL_TAG}|R={R_:g}|run={run_id}".encode()).digest()
    return int.from_bytes(h[:8], "little") >> 1


def dry_seed(R_, run_id):
    return DRY_SEED0 + 1000 * int(R_) + int(run_id)


_C = {}


def traffic(out, run_id):
    key = ("seed_set", str(out))
    if key not in _C:
        p = Path(out) / "run_info.json"
        _C[key] = json.loads(p.read_text()).get("seed_set", SEED_SETS[0]) if p.exists() else SEED_SETS[0]
    return eval_seed(R, run_id) if _C[key] == SEED_SETS[0] else dry_seed(R, run_id)


def split(variant):
    law, arm = variant.split("_", 1)
    return law, arm


def hourly(variant):
    return ARMS[split(variant)[1]].get("reg_post_s", P.REG_POST_S) == HOURLY_POST_S


def window_s(law):
    """The scored window: W0 and sess as E2 to E5 at R = 1 (200 real records per run on average); low extended to
    LOW_MIN_REAL real records at its rate."""
    if law == "low":
        return LOW_MIN_REAL * D / (R * LAWS["low"]["scale"])
    return EX.window_s(R, D, EE.E_PARAMS["window"])


def config(variant):
    law, arm = split(variant)
    sc = LAWS[law]["scale"]
    hw = hourly(variant)
    return P.Config(real_rate=R / D * sc, decoy_rate=EX.DECOYS / D * sc, measure_s=window_s(law),
                    warmup_len=HOURLY_WARMUP if hw else EE.E_PARAMS["warmup"],
                    cooldown_len=HOURLY_COOLDOWN if hw else EE.E_PARAMS["cooldown"], **LAWS[law]["kw"], **ARMS[arm])


def hourly_config():
    """The main configuration with the hourly batch: what the attacker's timing models are built under for the arms
    with the batch. Rules 1 and 2 do not change any real packet's timing, so the models leave them off."""
    return EE.main_config().with_(**BATCH)


# =========================================================================== models
def build_model(name):
    if name == "main":
        return AT.build_models(EE.main_config(), seed0=MODEL_SEED0 + SLOT["main"])
    if name == "hourly":
        return AT.build_models(hourly_config(), seed0=MODEL_SEED0 + SLOT["hourly"])
    if name == "capture":
        return EE.capture_model(MODEL_SEED0 + SLOT["capture"])
    if name == "capture_hourly":
        return EE.capture_model(MODEL_SEED0 + SLOT["capture_hourly"], cfg=hourly_config())
    raise KeyError(name)


MODELS = ("main", "hourly", "capture", "capture_hourly")


def model(out, name):
    import pickle
    if ("model", name) not in _C:
        p = Path(out) / "models" / f"e6_{name}.pkl"
        if p.exists():
            _C[("model", name)] = pickle.loads(p.read_bytes())
        else:
            t = time.time()
            m = build_model(name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(pickle.dumps(m))
            print(f"models (E6, {name}): {time.time() - t:.0f} s", flush=True)
            _C[("model", name)] = m
    return _C[("model", name)]


def _fit_path(out, variant):
    return Path(out) / "models" / f"e6_rate_fit_{variant}.json"


def fit_job(out, variant):
    """The fitted count model of one cell (eexp.rate_fit_model) on the E6 model seeds."""
    p = _fit_path(out, variant)
    if not p.exists():
        m = EE.rate_fit_model(config(variant), [MODEL_SEED0 + SLOT["rate_fit"] + k for k in range(RATE_FIT_RUNS)])
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m))
    return []


def rates_fit(out, variant):
    key = ("rate_fit", variant)
    if key not in _C:
        fit_job(out, variant)
        _C[key] = json.loads(_fit_path(out, variant).read_text())
    return _C[key]


# =========================================================================== the baseline observer
def packets_per_transaction(cfg):
    """First-hop packets one transaction puts on the wire: three, plus its rule 2 partial packets."""
    return 3 + int(round(3 * cfg.partial_ratio))


def baseline_scores(cand, u, g, m):
    """The baseline observer (PREDICTIONS_E6.md, item 7). For a record with public time u, its window is the naive
    observer's band of send times [u - y_max, u - y_min), y_min and y_max the ends of the support of the naive density
    g, of width w = y_max - y_min. For each address a with a first-hop packet in the window: n_a its packets in the
    window, N_a its packets over the observed span [T0, T1] (the first and last first-hop packet of the run), and its
    long-run rate estimated from its packets outside the window, lambda_a = max(N_a - n_a, 0.5) / max(T1 - T0 - w, w).
    Under H0 (a did not send the record's transaction) n_a is Poisson with mean mu_a = lambda_a w; under H1 it is
    Poisson with mean mu_a + m, m the packets of one transaction. The score is the log likelihood ratio,
    log LR_a = n_a log(1 + m / mu_a) - m. Labels are cand's (tied)."""
    t, dev = cand["t"], cand["dev"]
    labs_all, N = np.unique(dev, return_counts=True)
    if t.size == 0:
        return [np.zeros(0, np.int64) for _ in u], [np.zeros(0) for _ in u]
    T0, T1 = float(t.min()), float(t.max())
    lo, hi = AT._band(u, g)
    w = float(g.support[1] - g.support[0])
    span = max(T1 - T0 - w, w)
    out_l, out_s = [], []
    for i in range(u.size):
        a, b = np.searchsorted(t, lo[i]), np.searchsorted(t, hi[i])
        lab, n = np.unique(dev[a:b], return_counts=True)
        Na = N[np.searchsorted(labs_all, lab)]
        mu = np.maximum(Na - n, 0.5) / span * w
        out_l.append(lab.astype(np.int64))
        out_s.append(n * np.log1p(m / mu) - m)
    return out_l, out_s


# =========================================================================== workers
def in_flight3(run):
    """Mean transactions in flight over the scored window: the real device's own captures, the real device's rule 1
    decoys, and the decoy population (its captures and its rule 1 decoys)."""
    s, cfg = run.subs, run.cfg
    a, b = cfg.warmup_s, cfg.warmup_s + cfg.measure_s
    ov = np.clip(np.minimum(EX.leaves(s), b) - np.maximum(s["t0"], a), 0.0, None)
    real = S.real_capture(s)
    selfd = (~s["decoy"]) & ~real
    return dict(real=float(ov[real].sum() / (b - a)), device_decoys=float(ov[selfd].sum() / (b - a)),
                decoy_population=float(ov[s["decoy"]].sum() / (b - a)))


def work(out, variant, run_id):
    cfg = config(variant)
    t = time.time()
    run = S.simulate(cfg, traffic(out, run_id))
    t_sim = time.time() - t
    t = time.time()
    hw = hourly(variant)
    m = model(out, "hourly" if hw else "main")
    rng = np.random.default_rng([TIE_SEED, R, int(run_id)])
    hk = ST._Hooks()
    tab = AT.compute(run, m, rng, vantages=("observer",), hooks=hk.dict())
    col = hk.col
    meta = EE.meta_of(run, tab)
    n = tab["_rec"]["sub"].size
    vec = KR.vectors(col, n)
    obs = {"naive": EE.pack(*vec)}
    rf = rates_fit(out, variant)
    obs["rate_fit"] = EE.pack(*EE.rate_scores(run, tab, vec, rf, fitted=True))
    cand, u, g = tab["_cand"], tab["_rec"]["u"], m.pdf["g"]
    capm = model(out, "capture_hourly" if hw else "capture")
    for name, inf in (("capture", True), ("oracle", False)):
        ids, L, cap_addr = EE.capture_scores(cand, u, g, capm, inferred=inf)
        obs[name] = dict(EE.pack(ids, L), cap_addr=cap_addr.astype(np.int64))
    obs["baseline"] = EE.pack(*baseline_scores(cand, u, g, packets_per_transaction(cfg)))
    cl = EE.clusters(cand, capm["span"], True)
    true = cand["sub"] >= 0
    s = run.subs
    kw = dict(capture_inference=dict(captures_inferred=int(cl["n"].size), captures_true=int(np.unique(cand["sub"][true]).size),
                                     full=int((cl["n"] == 3).sum()), exact=EE.exact_captures(cand, cl["cid"])),
              rate_fit_model=dict(runs=rf["runs"], pi_real=rf["pi_real"], real_mean=float(np.mean(rf["real"])),
                                  real_sd=float(np.std(rf["real"])), decoy_mean=float(np.mean(rf["decoy"])),
                                  decoy_sd=float(np.std(rf["decoy"]))),
              flight=in_flight3(run),
              counts=dict(transactions=int(s["t0"].size), real_captures=int(S.real_capture(s).sum()),
                          rule1_decoys=int(s["self_decoy"].sum()) if "self_decoy" in s else 0,
                          device_rule1_decoys=int((s["self_decoy"] & ~s["decoy"]).sum()) if "self_decoy" in s else 0,
                          partial_packets=int((run.events["kind"] == S.K_PARTIAL).sum()),
                          candidates=int(cand["t"].size), scored_records=int(n)))
    meta.pop("labels")
    return [(rec_name(variant), EE._record(run_id, run, meta, obs, t_sim, time.time() - t, **kw))]


def rec_name(variant):
    return f"e6__{variant}__R1"


def tasks(out, runs, done, variants=VARIANTS):
    return [(str(out), v, k) for k in range(runs) for v in variants if k not in done(rec_name(v))]


def job_hash(variants=VARIANTS):
    blob = json.dumps(dict(job="e6", cells=[list(c) for c in CELLS if f"{c[0]}_{c[1]}" in variants],
                           configs={v: config(v).hash_dict() for v in variants},
                           main_config_hash=EE.E_PARAMS["main_config_hash"], models=MODELS, observers=OBSERVERS, KS=KS,
                           rate_fit_runs=RATE_FIT_RUNS), sort_keys=True, default=str)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


def run(out, runs=None, workers="auto", label=None, dry=False, variants=None, models_from=None):
    """Run the cells (default: all) into out. models_from: a results folder whose timing and capture models are copied
    in first; they come from the same model seeds, so they are the models this run would build."""
    import shutil
    from . import runner as RN
    variants = tuple(VARIANTS if variants is None else variants)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    p = out / "run_info.json"
    info = json.loads(p.read_text()) if p.exists() else {}
    seed_set = SEED_SETS[1] if dry else SEED_SETS[0]
    if info.get("seed_set", seed_set) != seed_set:
        raise SystemExit(f"{out} holds runs on the {info['seed_set']} seeds. Use a new folder.")
    info["seed_set"] = seed_set
    h = job_hash(variants)
    old = info.get("jobs", {}).get("e6")
    if old and old["hash"] != h:
        raise SystemExit(f"{out} holds e6 runs made under other settings. Use a new folder.")
    n = runs if runs is not None else RUNS
    info.setdefault("jobs", {})["e6"] = dict(hash=h, cells=[list(c) for c in CELLS if f"{c[0]}_{c[1]}" in variants],
                                             runs=max(n, (old or {}).get("runs", 0)))
    if models_from is not None:
        info.setdefault("models_copied_from", str(models_from))
        for name in MODELS:
            src, dst = Path(models_from) / "models" / f"e6_{name}.pkl", out / "models" / f"e6_{name}.pkl"
            if src.exists() and not dst.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, dst)
    if dry:
        label = label if (label or "").startswith("dry") else "dry run" + (f": {label}" if label else "")
    if label:
        info["label"] = label
    info.setdefault("code_commit", ST.git_commit())
    info.setdefault("predictions_commit", {"E6": ST.git_commit(ROOT / "archive" / "PREDICTIONS_E6.md")})
    info.setdefault("main_config_hash", EE.E_PARAMS["main_config_hash"])
    info.setdefault("seeds", dict(traffic=(f"sha256 of '{EVAL_TAG}', the volume and the run id" if not dry else
                                           f"{DRY_SEED0} + 1000 R + run id (model seeds)"),
                                  models={k: MODEL_SEED0 + v for k, v in SLOT.items()}, tie=TIE_SEED))
    info.setdefault("windows", {v: dict(warmup=config(v).warmup_s, window=config(v).measure_s,
                                        cooldown=config(v).cooldown_len) for v in variants})
    v = EX.versions()
    if "versions" not in info:
        info["versions"] = v
    elif info["versions"] != v:
        info.setdefault("versions_on_resume", []).append(v)
    p.write_text(json.dumps(info, indent=1))
    t0 = time.time()
    for name in MODELS:
        model(out, name)
    RN.execute([(str(out), v) for v in variants if not _fit_path(out, v).exists()], fit_job, out, workers,
               label="fitted count models")
    t_models = time.time() - t0
    done = lambda name: RN.done_runs(out, name)  # noqa: E731
    t1 = time.time()
    RN.execute(tasks(out, n, done, variants), work, out, workers, label="e6")
    info = json.loads(p.read_text())
    info.setdefault("elapsed_min", {})["models"] = info.get("elapsed_min", {}).get("models", 0.0) + t_models / 60
    info["elapsed_min"]["e6"] = info["elapsed_min"].get("e6", 0.0) + (time.time() - t1) / 60
    p.write_text(json.dumps(info, indent=1))
    dry_ = info.get("label", "").startswith("dry")
    (out / ("costs_dry_run.json" if dry_ else "costs.json")).write_text(json.dumps(costs(out), indent=1))
    write_tables(out, dry_)


def costs(out):
    from . import runner as RN
    res = {}
    for v in VARIANTS:
        recs = RN.load(out, rec_name(v))
        if not recs:
            continue
        res[v] = dict(sim=float(np.mean([r["sim_seconds"] for r in recs])), score=float(np.mean([r["score_seconds"] for r in recs])),
                      runs=len(recs)) if recs else None
    return res


# =========================================================================== tables
def volume(v, counts):
    """Mean first-hop packets an hour per identity over the run's horizon, for the real device and for a decoy identity:
    each transaction puts 3 packets on the first hop, plus its partial packets."""
    cfg = config(v)
    ppt, hours = packets_per_transaction(cfg), cfg.horizon_s / 3600.0
    real_tx = counts["real_captures"] + counts["device_rule1_decoys"]
    dec_tx = counts["transactions"] - real_tx
    return dict(real=real_tx * ppt / (cfg.real_devices * hours), decoy=dec_tx * ppt / (cfg.decoy_sources * hours))


def _folder_of(out, extra, v):
    from . import runner as RN
    for f in (out,) + tuple(extra):
        if RN.load(f, rec_name(v)):
            return Path(f)
    return None


def rows(out, extra=()):
    """The table rows of every cell found in out, or else in the extra folders (in order)."""
    from . import reporte as RE
    res = []
    for v in VARIANTS:
        f = _folder_of(out, extra, v)
        if f is None:
            continue
        recs = RE._load(f, rec_name(v))
        temps = {o: RE.temperatures(recs, o) for o in OBSERVERS}
        law, arm = split(v)
        for K in KS:
            pers = {o: RE.evaluate(recs, o, K, temps=temps[o]) for o in OBSERVERS}
            for o in OBSERVERS:
                for q in pers[o]:
                    q["K"] = K
                r_ = dict(experiment="E6", variant=v, law=law, arm=arm, cell="R = 1", observer=o, K=K,
                          grouping="given" if K > 1 else "none", purity=1.0, stride=1,
                          **RE.row(pers[o], 1, seed=RE._seed("e6", v, K, o)))
                a = [q["ok"] for q in pers[o]]
                b = [q["ok"] for q in pers["naive"]]
                den = [q["n"] for q in pers[o]]
                r_["lead"], r_["lead_lo"], r_["lead_hi"] = RE.boot_diff(a, b, den, RE._seed("e6", v, K, o, "lead"))
                res.append(r_)
        fl = {k: float(np.mean([r["flight"][k] for r in recs])) for k in recs[0]["flight"]}
        cn = {k: float(np.mean([r["counts"][k] for r in recs])) for k in recs[0]["counts"]}
        ci = [r["capture_inference"] for r in recs]
        res.append(dict(experiment="E6", variant=v, law=law, arm=arm, observer="cell", K=0, runs=len(recs), flight=fl,
                        counts=cn, volume=volume(v, cn), folder=f.name, window=config(v).measure_s, warmup=config(v).warmup_s,
                        capture_inference={k: int(sum(c[k] for c in ci)) for k in ci[0]},
                        sim_seconds=float(np.mean([r["sim_seconds"] for r in recs])),
                        score_seconds=float(np.mean([r["score_seconds"] for r in recs]))))
    return res


def write_tables(out, dry=False, extra=()):
    out = Path(out)
    rs = rows(out, extra)
    name = "TABLES_E6" + ("_dry_run" if dry else "")
    (out / f"{name}.json").write_text(json.dumps(rs, indent=1, default=str))
    (out / f"{name}.md").write_text(render(rs, dry))


def render(rs, dry):
    from . import reporte as RE
    pct = RE.pct
    L = []
    if dry:
        L.append("DRY RUN on model seeds. These are not results of E6.\n")
    L.append("# Experiment E6\n")
    cell = lambda r: f"{r['law']}, {ARM_TEXT[r['arm']]}"  # noqa: E731
    n_ = lambda r: f"{r['decisions']:,} ({r['right']:,} right, {r['wrong']:,} wrong; {r['runs']} runs)"  # noqa: E731
    lead = lambda r: "-" if r["observer"] == "naive" else f"{100 * r['lead']:+.2f} [{100 * r['lead_lo']:+.2f}, {100 * r['lead_hi']:+.2f}]"  # noqa: E731
    cols = [("Cell", cell), ("Observer", lambda r: LABEL[r["observer"]]), ("Rate", lambda r: pct(r["rate"], r["lo"], r["hi"])),
            ("Chance", lambda r: pct(r["chance"])), ("Lead over naive", lead), ("Decisions", n_),
            ("Stability", RE.stab)]
    obs = [r for r in rs if r["observer"] != "cell"]
    L.append("## K = 1: each observer, no grouping given\n")
    L.append("Lead: the observer's rate minus the naive observer's on the same records, in points.\n")
    L.append(RE._k1_table([r for r in obs if r["K"] == 1], cols))
    L.append("\n## K > 1: each observer's K-record attacker\n")
    L.append(RE.HANDICAP + " The capture-aware observer and the oracle require the K records to come from K distinct "
             "captures of the named address.\n")
    L.append(RE._k1_table([r for r in obs if r["K"] > 1], [("K", lambda r: str(r["K"])), ("Grouping", lambda r: r["grouping"]),
                                                            ("Purity", lambda r: "1"), ("Stride", lambda r: "1")] + cols))
    cells = [r for r in rs if r["observer"] == "cell"]
    by = {(r["variant"], r["observer"], r["K"]): r for r in obs}
    L.append("\n## Which part does what\n")
    L.append("For each law: the control, the hourly batch alone, rule 1 with the batch, and rules 1 and 2 with the batch. "
             "The naive observer at K = 1, 5 and 10, and the baseline and fitted rate-aware observers at K = 1.\n")
    for law in ("W0", "low", "sess"):
        arms = [a for a in ("control", "batch", "r1", "r12") if (f"{law}_{a}", "naive", 1) in by]
        if not arms:
            continue
        L.append(f"\n### {law}\n")
        L.append("| Arm | Naive, K = 1 | Naive, K = 5 | Naive, K = 10 | Baseline, K = 1 | Fitted rate-aware, K = 1 |\n"
                 "|---|---|---|---|---|---|\n")
        for a in arms:
            v = f"{law}_{a}"
            q = lambda o, K: pct(by[(v, o, K)]["rate"], by[(v, o, K)]["lo"], by[(v, o, K)]["hi"])  # noqa: E731
            L.append(f"| {ARM_TEXT[a]} | {q('naive', 1)} | {q('naive', 5)} | {q('naive', 10)} | {q('baseline', 1)} | "
                     f"{q('rate_fit', 1)} |\n")
    L.append("\n## Volume\n")
    L.append("Mean first-hop packets an hour per identity over the run's horizon (3 per transaction, plus its partial packets), "
             "for the real device and for a decoy identity, beside the transactions in flight over the scored window.\n")
    L.append("| Cell | Real device, packets an hour | Decoy identity, packets an hour | Real in flight | "
             "Device's rule 1 decoys in flight | Decoy population in flight |\n|---|---|---|---|---|---|\n")
    for r in cells:
        f, vo = r["flight"], r["volume"]
        L.append(f"| {cell(r)} | {vo['real']:.2f} | {vo['decoy']:.2f} | {f['real']:.3f} | {f['device_decoys']:.3f} | "
                 f"{f['decoy_population']:.2f} |\n")
    L.append("\n## Cells: windows, in flight and traffic\n")
    L.append("Per run, means over the runs. In flight over the scored window: the real device's own captures, its rule 1 "
             "decoys, and the decoy population (captures and rule 1 decoys of the decoy identities).\n")
    L.append("| Cell | Warm-up | Window | Real in flight | Device's rule 1 decoys in flight | Decoy population in flight | "
             "Real captures | Rule 1 decoys | Partial packets | Scored records | Runs |\n|---|---|---|---|---|---|---|---|---|---|---|\n")
    for r in cells:
        f, c = r["flight"], r["counts"]
        L.append(f"| {cell(r)} | {r['warmup']:.0f} s | {r['window'] / 3600:.1f} h | {f['real']:.3f} | {f['device_decoys']:.3f} | "
                 f"{f['decoy_population']:.2f} | {c['real_captures']:.1f} | {c['rule1_decoys']:.0f} | {c['partial_packets']:.0f} | "
                 f"{c['scored_records']:.1f} | {r['runs']} |\n")
    L.append("\n## Capture inference\n")
    L.append("| Cell | Inferred | True | Inferred with three packets | Exactly one true capture |\n|---|---|---|---|---|\n")
    for r in cells:
        ci = r["capture_inference"]
        L.append(f"| {cell(r)} | {ci['captures_inferred']:,} | {ci['captures_true']:,} | {ci['full']:,} | {ci['exact']:,} |\n")
    ctl = {r["K"]: r for r in obs if r["variant"] == "W0_control" and r["observer"] == "naive"}
    if ctl:
        L.append("\n## Regression guard\n")
        L.append("The W0 control (no mechanism) against the reference values of the K-record attacker at R = 1. The guard "
                 "holds when the two intervals overlap.\n")
        L.append("| K | Reference | Control | Intervals overlap |\n|---|---|---|---|\n")
        for K, (c, lo, hi) in RE.REFERENCE_R1.items():
            if K in ctl:
                r = ctl[K]
                ov = r["lo"] * 100 <= hi and lo <= r["hi"] * 100
                L.append(f"| {K} | {c:.2f}% [{lo:.2f}%, {hi:.2f}%] | {pct(r['rate'], r['lo'], r['hi'])} | {'yes' if ov else 'no'} |\n")
    L.append("\n## Cost\n")
    L.append("| Cell | Simulation, s per run | Scoring, s per run |\n|---|---|---|\n")
    for r in cells:
        L.append(f"| {cell(r)} | {r['sim_seconds']:.1f} | {r['score_seconds']:.1f} |\n")
    text = "\n".join(L)
    while "|\n\n|" in text:
        text = text.replace("|\n\n|", "|\n|")
    return text


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(prog="python -m sna.e6")
    ap.add_argument("--runs", type=int, default=None, help=f"runs per cell (default {RUNS})")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", default="auto")
    ap.add_argument("--label", default=None)
    ap.add_argument("--dry", action="store_true", help="a dry run on model seeds, labelled as one")
    ap.add_argument("--tables", action="store_true", help="only rewrite the tables from the raw files")
    ap.add_argument("--cells", nargs="+", choices=VARIANTS, help="run these cells only (default: every cell)")
    ap.add_argument("--models-from", help="a results folder whose E6 timing and capture models are copied in first")
    ap.add_argument("--with", dest="extra", nargs="*", default=[],
                    help="further results folders whose cells the tables include when this folder lacks them")
    a = ap.parse_args(argv)
    if a.tables:
        info = json.loads((Path(a.out) / "run_info.json").read_text())
        write_tables(Path(a.out), info.get("label", "").startswith("dry"), tuple(Path(x) for x in a.extra))
        return
    run(a.out, a.runs, a.workers, a.label, a.dry, a.cells, a.models_from)
    if a.extra:
        info = json.loads((Path(a.out) / "run_info.json").read_text())
        write_tables(Path(a.out), info.get("label", "").startswith("dry"), tuple(Path(x) for x in a.extra))


if __name__ == "__main__":
    from sna import e6 as _module               # run as sna.e6, so pickled models load under one module name
    _module.main()
