"""The F series (FPLAN.md): the cell registry, the workers, the seeds and the tables.

The F defaults. Every identity, real device or filler, runs the device decoy mechanism: rule 1 (one decoy trigger an
hour, skipped when the identity's last real submission left less than 40 minutes earlier), six partial packets with
every submission (dropped after the first relay: partial_drop "later"), and the hourly batch (records post on the
hour). The population is the joint W2 law with the W3 daily factor on top. Every option of a cell is written on top of
these defaults; a cell that turns the mechanism off says so.

R. As in E2 to E6, a cell's real rate is R / D and its filler rate 100 / D, D the main configuration's calibrated mean
delay (e_params.json): about R real devices and 100 fillers per R, each at one capture per 20 minutes on average. F6
sets its real devices and fillers directly (one capture per 20 minutes each).

Workers.
  vantages   every vantage of AT.compute, E1's run statistics and the label-shuffle test (F1, and F3's drop-point cells)
  krecord    the passive observer's per-record scores for the Forensic Attacker (the K-record attacker told K records
             share one device): naive, fitted rate-aware, capture-aware, oracle, baseline, and per cell the volume-only
             observer, the observer under other models, the classifier discount, or the records of other identities
  cost       no attacker: traffic and latency only (F10)
Every run also records each identity's traffic, the batch each record published in, and the real devices' realized
rates and session status, for the per-group tables.

Models. Every model is fitted on its cell's own configuration on the F model seeds: the timing models (attacks.
build_models), the capture model, the fitted count model and the Decoy-Classifier. A model is keyed by the hash of the
configuration it is built under, so cells that differ only in R share it.

Seeds. Evaluation: the first 8 bytes of SHA-256 of 'sna-f|R=<R>|run=<run id>', shifted right one bit. Models:
MODEL_SEED0 onward. Dry runs: DRY_SEED0 + 1000 R + run id. Tie order, shuffle and other draws: the *_SEED constants.
None is used by any C or E run or model.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import pickle
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from . import attacks as AT
from . import decoys as DC
from . import devscore as DS
from . import e6 as E6
from . import eexp as EE
from . import experiment as EX
from . import fclass as FC
from . import krecord as KR
from . import params as P
from . import sim as S
from . import stronger as ST

ROOT = EE.ROOT
EVAL_TAG = "sna-f"
MODEL_SEED0 = 2_100_000_000
DRY_SEED0 = 2_150_000_000
SLOT = dict(timing=0, capture=100_000, rate_fit=200_000, classifier=300_000, mis1=400_000, mis2=500_000, off=600_000)
TIE_SEED, SHUFFLE_SEED, OTHERS_SEED, PURITY_SEED, SIGN_SEED, BOOT_SEED = (21_000_000, 21_100_000, 21_200_000, 21_300_000,
                                                                         21_400_000, 21_500_000)
SEED_SETS = ("evaluation", "model (dry run)")
D = EE.E_PARAMS["D"]
RUNS = 200                                     # placeholder runs per cell; each experiment's prompt sets its own
RATE_FIT_RUNS = {1: 200, 100: 20, 300: 10}     # model runs per cell for the fitted count model
CLASSIFIER_RUNS = {1: 20, 100: 4, 300: 2}      # model runs per cell for the Decoy-Classifier
QUICK = dict(timing=2, capture=100_000, rate_fit=6, classifier=2)   # smoke runs only: models on fewer model runs
MODEL_HOURS = 6.0                              # the scored window of the model configurations (models loop to their
                                               #   sample counts, so this sets only how many model runs that takes)
SHUFFLE_K = 200

# --------------------------------------------------------------------------- the F defaults
MECH = dict(rule1=True, rule1_skip_window=2400.0, partial_count=6, partial_drop="later", reg_post_s=3600.0,
            post_phase_zero=True)
MECH_OFF = dict(rule1=False, rule1_skip_window=0.0, partial_count=-1, partial_drop="", reg_post_s=P.REG_POST_S,
                post_phase_zero=False)
POP = dict(workload="W2", diurnal_amp=P.DIURNAL_AMP, clock_random_start=True)
F_DEFAULT = dict(POP, **MECH)
W0_LAW = dict(workload="W0", diurnal_amp=0.0, clock_random_start=False)
HOLD_KEYS = ("relay1_mean", "relay2_mean", "dev_cred_mean", "dev_content_mean", "dev_content_i_mean", "c_hold_mean",
             "v_hold_mean", "fanout_mean", "gk_mean", "gk_inclusion", "cs_mean", "post_match", "pm_mean", "reg_bundle_s")
KS_F2 = (1, 2, 5, 10, 20, 50)
KS_SHORT = (1, 5, 10)
OBS_F2 = ("naive", "rate_fit", "capture", "oracle", "baseline")
OBS_SHORT = ("naive", "rate_fit", "baseline")
F9_MODELS = ("lc1", "lc3", "lc10", "lc30", "mis1", "mis2", "off")
F9_RUNG = {"mis1": (0.75, 1.25), "mis2": (0.5, 2.0)}       # x0.75 to x1.25 and x0.5 to x2, each hold's direction fixed
F11_STRIDES = (1, 2, 5, 10)
F11_KS = (3, 5, 10, 20)
F11_PURITY = ((1.0, (1, 2, 5, 10)), (0.8, (1, 5)), (0.5, (1, 5)))
F11_R100 = dict(K=(5,), strides=(1, 5), purity=(1.0, 0.8))
N_OTHERS = 400
VANTAGE_SET = ("observer", "first_hop", "cred_processor", "gatekeeper", "combined", "content_server", "validator")


@dataclass
class Cell:
    exp: str
    name: str
    Rs: tuple
    kind: str                                  # vantages, krecord or cost
    kw: dict = field(default_factory=dict)     # options on top of F_DEFAULT
    opts: dict = field(default_factory=dict)   # observers, Ks, windows, set sizes, ...
    runs: int = RUNS
    note: str = ""

    @property
    def id(self):
        return f"{self.exp}_{self.name}"


def _ctl(name):
    """One of E1's controls: its holds, with the F mechanism and population on. E1's controls post at intake
    (reg_post_s 0); here the hourly batch posts them, as every F run."""
    return {k: v for k, v in EX.CONFIGS[name].items() if k != "reg_post_s"}


SLOW_CONTROLS = ("first_relay_content", "first_relay_f")
_K2 = dict(observers=OBS_F2, Ks=KS_F2, groups=True, window={100: 72_000.0})
_K3 = dict(observers=("naive", "rate_fit", "capture", "baseline"), Ks=KS_SHORT, groups=True)
_KS = dict(observers=OBS_SHORT, Ks=KS_SHORT, groups=True)
BATCH_ONLY = dict(MECH_OFF, reg_post_s=3600.0, post_phase_zero=True)
BATCH_R1 = dict(BATCH_ONLY, rule1=True, rule1_skip_window=2400.0)


def _f6(n_real, n_fill, know=False):
    win = 233_645.48246181518 if n_real == 1 else 72_000.0
    return dict(_KS, set=(n_real, n_fill), know_fillers=know, window={1: win})


CELLS = (
    # F1: the baseline, every vantage, K = 1
    Cell("F1", "main", (1, 100, 300), "vantages", note="the F defaults"),
    Cell("F1", "w0_bridge", (1, 100, 300), "vantages", W0_LAW, note="W0 population, mechanism on"),
    Cell("F1", "off_w0", (1, 100, 300), "vantages", dict(W0_LAW, **MECH_OFF), note="E1's main configuration on F seeds"),
    Cell("F1", "off_mixed", (1, 100, 300), "vantages", dict(MECH_OFF), note="the F population, mechanism off"),
    # E1's two content-hold controls run at R = 1 and 100 only: their R = 300 runs take hours each (FPLAN.md)
    *(Cell("F1", f"ctl_{c}", (1, 100) if c in SLOW_CONTROLS else (1, 100, 300), "vantages", _ctl(c),
           note=f"E1 control {c}, mechanism on") for c in EX.CONTROLS),
    # F2: the Forensic Attacker against K
    Cell("F2", "on", (1, 100), "krecord", {}, _K2, note="mechanism on"),
    Cell("F2", "off", (1, 100), "krecord", dict(MECH_OFF), _K2, note="mechanism off, the same population"),
    # F3: what each part buys. Build-up arms, then one part at a time around the plan (the plan is F2_on)
    Cell("F3", "control", (1, 100), "krecord", dict(MECH_OFF), _K3, note="build-up: no mechanism"),
    Cell("F3", "batch", (1, 100), "krecord", dict(BATCH_ONLY), _K3, note="build-up: batch only"),
    Cell("F3", "batch_r1", (1, 100), "krecord", dict(BATCH_R1), _K3, note="build-up: batch and rule 1"),
    Cell("F3", "plan", (1, 100), "krecord", {}, _K3, note="build-up: batch, rule 1 and partials (the plan)"),
    Cell("F3", "p0", (1, 100), "krecord", dict(partial_count=0), _K3, note="partials 0"),
    Cell("F3", "p2", (1, 100), "krecord", dict(partial_count=2), _K3, note="partials 2"),
    Cell("F3", "p12", (1, 100), "krecord", dict(partial_count=12), _K3, note="partials 12"),
    Cell("F3", "prand", (1, 100), "krecord", dict(partial_random=True), _K3, note="partials random, mean 6"),
    Cell("F3", "d0", (1, 100), "krecord", dict(rule1=False, rule1_skip_window=0.0), _K3, note="decoys 0 an hour"),
    Cell("F3", "d2", (1, 100), "krecord", dict(rule1_rate=2), _K3, note="decoys 2 an hour"),
    Cell("F3", "d3", (1, 100), "krecord", dict(rule1_rate=3), _K3, note="decoys 3 an hour"),
    Cell("F3", "skip_none", (1, 100), "krecord", dict(rule1_skip_window=0.0, rule1_skip=False), _K3, note="no skip"),
    Cell("F3", "exact", (1, 100), "krecord", dict(reg_post_s=P.REG_POST_S, post_phase_zero=False), _K3,
         note="no hourly batch: posting every 120 s"),
    Cell("F3", "drop_later", (1, 100), "vantages", {}, dict(vantages=("observer", "first_hop", "combined")),
         note="partial drop point later"),
    Cell("F3", "drop_first_relay", (1, 100), "vantages", dict(partial_drop="first_relay"),
         dict(vantages=("observer", "first_hop", "combined")), note="partial drop point first_relay"),
    # F4: the Decoy-Classifier and the discounted Forensic Attacker
    Cell("F4", "plan", (1, 100), "krecord", {}, dict(observers=("naive", "discount"), Ks=KS_SHORT, groups=True,
                                                     classifier=True), note="labeled traffic, AUC per vantage"),
    # F6: set size and filler share (R = 1: the attacked device is one of the set's real devices)
    Cell("F6", "n101", (1,), "krecord", {}, _f6(1, 100), note="101 identities, 1 real"),
    Cell("F6", "n201", (1,), "krecord", {}, _f6(1, 200), note="201 identities, 1 real"),
    Cell("F6", "n501", (1,), "krecord", {}, _f6(1, 500), note="501 identities, 1 real"),
    Cell("F6", "n101_f90", (1,), "krecord", {}, _f6(10, 91), note="101 identities, 91 fillers"),
    Cell("F6", "n101_f50", (1,), "krecord", {}, _f6(51, 50), note="101 identities, 50 fillers"),
    Cell("F6", "n101_f10", (1,), "krecord", {}, _f6(91, 10), note="101 identities, 10 fillers"),
    Cell("F6", "n101_know", (1,), "krecord", {}, _f6(1, 100, know=True), note="the attacker knows the fillers"),
    Cell("F6", "n101_f50_know", (1,), "krecord", {}, _f6(51, 50, know=True), note="50 fillers, known"),
    # F7: shared addresses and churn, with partials
    *(Cell("F7", n, (1, 100), "krecord", kw, dict(observers=("naive", "volume"), Ks=KS_SHORT, pair=n.startswith(("pool", "sticky"))),
           note=note) for n, kw, note in (
        ("share1", {}, "one identity per address"), ("share5", dict(addr_share=5), "5 identities per address"),
        ("share20", dict(addr_share=20), "20 identities per address"), ("pool2", dict(addr_pool=2), "2 addresses per identity"),
        ("pool3", dict(addr_pool=3), "3 addresses per identity"),
        ("sticky3", dict(addr_pool=3, addr_mode="sticky", addr_stay=10.0), "3 addresses, sticky"))),
    # F9: attacker model mismatch
    Cell("F9", "plan", (1, 100), "krecord", {}, dict(observers=("naive",) + F9_MODELS, Ks=KS_SHORT),
         note="the naive observer under mis-fitted models"),
    # F10: cost and time to verified (no attacker)
    Cell("F10", "plan", (100,), "cost", {}, note="the F defaults"),
    Cell("F10", "off", (100,), "cost", dict(MECH_OFF), note="mechanism off"),
    # F11: weaker grouping
    Cell("F11", "plan", (1, 100), "krecord", {}, dict(observers=("naive",), others=True, window={100: 36_000.0}),
         note="stride and purity as E4"),
    # F12: dependence on the activity law
    Cell("F12", "mixed", (1, 100), "krecord", {}, _KS, note="W2 joint with the daily factor (the F default)"),
    Cell("F12", "W0", (1, 100), "krecord", dict(W0_LAW), _KS, note="W0"),
    Cell("F12", "W1", (1, 100), "krecord", dict(workload="W1", diurnal_amp=0.0), _KS, note="W1 joint"),
    Cell("F12", "W2", (1, 100), "krecord", dict(workload="W2", diurnal_amp=0.0), _KS, note="W2 joint"),
    Cell("F12", "W3", (1, 100), "krecord", dict(workload="W3", diurnal_amp=0.0), _KS, note="W3"),
    Cell("F12", "fill_w0", (1, 100), "krecord", dict(filler_workload="W0"), _KS, note="real mixed, fillers W0"),
    Cell("F12", "fill_w1", (1, 100), "krecord", dict(filler_workload="W1"), _KS, note="real mixed, fillers W1"),
)
REG = {c.id: c for c in CELLS}
EXPERIMENTS = ("F1", "F2", "F3", "F4", "F6", "F7", "F9", "F10", "F11", "F12")
NOT_BUILT = {"F5": "design note only (F5_DESIGN.md)", "F8": "optional, not built"}


# =========================================================================== peak memory
def peak_rss_gb():
    """This process's peak resident memory in GB: ru_maxrss on Linux (kB) and macOS (bytes); the peak working set on
    Windows, which has no resource module; NaN where neither is available."""
    try:
        import resource
        r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return r / 1e9 if sys.platform == "darwin" else r / 1e6
    except ImportError:
        pass
    try:
        import ctypes
        from ctypes import wintypes

        class PMC(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD), ("PeakWorkingSetSize", ctypes.c_size_t),
                        ("WorkingSetSize", ctypes.c_size_t), ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPagedPoolUsage", ctypes.c_size_t), ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaNonPagedPoolUsage", ctypes.c_size_t), ("PagefileUsage", ctypes.c_size_t),
                        ("PeakPagefileUsage", ctypes.c_size_t)]
        # Own library objects with declared types: without a HANDLE restype, ctypes passes the pseudo-handle as a 32-bit
        # int and the call fails (the F1 full run's tables showed NaN on Windows).
        k32, psapi = ctypes.WinDLL("kernel32"), ctypes.WinDLL("psapi")
        k32.GetCurrentProcess.restype = wintypes.HANDLE
        k32.GetCurrentProcess.argtypes = ()
        psapi.GetProcessMemoryInfo.restype = wintypes.BOOL
        psapi.GetProcessMemoryInfo.argtypes = (wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD)
        c = PMC()
        c.cb = ctypes.sizeof(PMC)
        if psapi.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(c), c.cb):
            return c.PeakWorkingSetSize / 1e9
    except Exception:
        pass
    return math.nan


# =========================================================================== seeds and configurations
def eval_seed(R, run_id):
    h = hashlib.sha256(f"{EVAL_TAG}|R={R:g}|run={run_id}".encode()).digest()
    return int.from_bytes(h[:8], "little") >> 1


def dry_seed(R, run_id):
    return DRY_SEED0 + 1000 * int(R) + int(run_id)


_C = {}


def _info(out):
    key = ("info", str(out))
    if key not in _C:
        p = Path(out) / "run_info.json"
        _C[key] = json.loads(p.read_text()) if p.exists() else {}
    return _C[key]


def traffic(out, R, run_id):
    return dry_seed(R, run_id) if _info(out).get("seed_set") == SEED_SETS[1] else eval_seed(R, run_id)


def quick(out):
    return bool(_info(out).get("quick_models"))


def holds_changed(kw):
    return any(k in kw for k in HOLD_KEYS)


def config(cid, R):
    """The configuration of one cell at one R."""
    c = REG[cid]
    kw = dict(F_DEFAULT)
    kw.update(c.kw)
    if "set" in c.opts:
        n_r, n_f = c.opts["set"]
        real, dec = n_r / (P.INTERVAL_MIN * 60), n_f / (P.INTERVAL_MIN * 60)
    else:
        real, dec = R / D, EX.DECOYS / D
    measure = c.opts.get("window", {}).get(R, EX.window_s(R, D, EE.E_PARAMS["window"]))
    if holds_changed(c.kw):
        warm = cool = -1.0                     # other holds: the bound on capture to posting
    else:
        extra = (max(kw["reg_post_s"], P.REG_POST_S) - P.REG_POST_S) + kw.get("batch_min_wait_s", 0.0)
        warm, cool = EE.E_PARAMS["warmup"] + extra, EE.E_PARAMS["cooldown"] + extra
    return P.Config(real_rate=real, decoy_rate=dec, measure_s=measure, warmup_len=warm, cooldown_len=cool, **kw)


def mechanism_off(cfg):
    return cfg.with_(**MECH_OFF)


def chance_note(cfg):
    return f"{cfg.real_devices} real devices and {cfg.decoy_sources} fillers"


# =========================================================================== models
def _hash(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:16]


def model_config(cfg):
    """What the timing and capture models are built under: the cell's configuration with its own holds, schedule and
    mechanism, no fillers, at a volume high enough for samples, over a MODEL_HOURS window."""
    return cfg.with_(decoy_rate=0.0, real_rate=max(cfg.real_rate, 0.2), measure_s=MODEL_HOURS * 3600)


def _load_or_build(out, name, build):
    if ("model", str(out), name) in _C:
        return _C[("model", str(out), name)]
    p = Path(out) / "models" / f"f_{name}.pkl"
    if p.exists():
        m = pickle.loads(p.read_bytes())
    else:
        t = time.time()
        m = build()
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_bytes(pickle.dumps(m))
        tmp.replace(p)
        print(f"models (F, {name}): {time.time() - t:.0f} s", flush=True)
    _C[("model", str(out), name)] = m
    return m


def timing_model(out, cfg, variant="own"):
    """The observer's timing models. variant: own (the cell's configuration), lc<n> (n model runs), mis1 or mis2 (every
    hold's mean mis-set, direction fixed by SIGN_SEED), off (fitted on the mechanism-off configuration)."""
    mc = model_config(cfg)
    q = quick(out)
    if variant in ("own",) or variant.startswith("lc"):
        runs = int(variant[2:]) if variant.startswith("lc") else (QUICK["timing"] if q else None)
        if variant.startswith("lc") and q:
            runs = min(runs, QUICK["timing"])
        key = f"timing_{_hash(mc.hash_dict())}" + (f"_lc{runs}" if variant.startswith("lc") else ("_q" if q else ""))
        return _load_or_build(out, key, lambda: AT.build_models(mc, seed0=MODEL_SEED0 + SLOT["timing"], runs=runs))
    if variant in F9_RUNG:
        up = np.random.default_rng(SIGN_SEED).random(len(EE.HOLDS)) < 0.5
        dn, upf = F9_RUNG[variant]
        mm = mc.with_(**{h: getattr(mc, h) * (upf if u else dn) for h, u in zip(EE.HOLDS, up)})
        key = f"timing_{_hash(mm.hash_dict())}_{variant}" + ("_q" if q else "")
        return _load_or_build(out, key, lambda: AT.build_models(mm, seed0=MODEL_SEED0 + SLOT[variant],
                                                                runs=QUICK["timing"] if q else None))
    if variant == "off":
        mm = mechanism_off(mc)
        key = f"timing_{_hash(mm.hash_dict())}_off" + ("_q" if q else "")
        return _load_or_build(out, key, lambda: AT.build_models(mm, seed0=MODEL_SEED0 + SLOT["off"],
                                                                runs=QUICK["timing"] if q else None))
    raise KeyError(variant)


def capture_model(out, cfg):
    mc = model_config(cfg)
    q = quick(out)
    key = f"capture_{_hash(mc.hash_dict())}" + ("_q" if q else "")
    return _load_or_build(out, key, lambda: EE.capture_model(MODEL_SEED0 + SLOT["capture"],
                                                             min_samples=QUICK["capture"] if q else 600_000, cfg=mc))


def rate_fit(out, cfg, R):
    q = quick(out)
    n = QUICK["rate_fit"] if q else RATE_FIT_RUNS[int(R)]
    key = f"ratefit_{_hash(cfg.hash_dict())}_{n}"
    return _load_or_build(out, key, lambda: EE.rate_fit_model(cfg, [MODEL_SEED0 + SLOT["rate_fit"] + k for k in range(n)]))


def classifier(out, cfg, R):
    """The Decoy-Classifier of each vantage, trained on the cell's runs on the F model seeds."""
    q = quick(out)
    n = QUICK["classifier"] if q else CLASSIFIER_RUNS[int(R)]
    key = f"classifier_{_hash(cfg.hash_dict())}_{n}"

    def build():
        acc = {v: [] for v in FC.VANTAGES}
        for k in range(n):
            run = S.simulate(cfg, MODEL_SEED0 + SLOT["classifier"] + k)
            for v in FC.VANTAGES:
                acc[v].append(FC.units(run, v))
        return {v: FC.fit(u) for v, u in acc.items()}
    return _load_or_build(out, key, build)


def models_of(out, cid, R):
    """Every model a cell at one R needs, built (or loaded) in the parent before the runs."""
    c, cfg = REG[cid], config(cid, R)
    if c.kind == "cost":
        return
    timing_model(out, cfg)
    obs = c.opts.get("observers", ())
    if "rate_fit" in obs:
        rate_fit(out, cfg, R)
    if "capture" in obs or "oracle" in obs:
        capture_model(out, cfg)
    for v in F9_MODELS:
        if v in obs:
            timing_model(out, cfg, v)
    if c.opts.get("classifier"):
        classifier(out, cfg, R)


# =========================================================================== per-run measurements
def _mult_group(mult):
    """The activity group of a multiplier: the tertiles of the lognormal law (low, middle, high)."""
    from scipy.stats import norm
    lo, hi = (np.exp(-P.W_SIGMA ** 2 / 2 + P.W_SIGMA * norm.ppf(q)) for q in (1 / 3, 2 / 3))
    return np.where(mult < lo, 0, np.where(mult < hi, 1, 2)).astype(np.int8)


def identities(run, tie=None):
    """Per identity (real devices, then fillers): its id (tied label when tie is given), real or filler, first-hop
    packets, captures, rule 1 decoys, records, multiplier and session status (NaN and -1 outside the joint law)."""
    s, ev, cfg = run.subs, run.events, run.cfg
    ids = np.r_[np.arange(cfg.real_devices if cfg.real_rate > 0 else 0), 100_000 + np.arange(cfg.decoy_sources)].astype(np.int64)
    ext = ev["src"] == S.EXT
    if run.addresses is not None:            # the address layer: count by the truth (the event's transaction's identity)
        own = np.where(ev["sub"] >= 0, s["src"][np.maximum(ev["sub"], 0)], -1)
        pk_src = own[ext]
    else:
        pk_src = ev["ext_src"][ext]
    real = S.real_capture(s)
    sd = s["self_decoy"] if "self_decoy" in s else np.zeros(s["t0"].size, bool)
    cap_src = np.where(real | (s["decoy"] & ~sd), s["src"], -1)
    rec = np.isfinite(s["posted"])
    def count(x):
        x = np.asarray(x, np.int64)
        i = np.clip(np.searchsorted(ids, x), 0, ids.size - 1)
        ok = ids[i] == x
        return np.bincount(i[ok], minlength=ids.size)
    out = dict(id=ids, real=ids < 100_000, packets=count(pk_src), captures=count(cap_src),
               decoys=count(np.where(sd, s["src"], -1)), records=count(np.where(rec & ~sd, s["src"], -1)),
               decoy_records=count(np.where(rec & sd, s["src"], -1)), hours=cfg.horizon_s / 3600.0)
    mult = np.full(ids.size, np.nan)
    sess = np.full(ids.size, -1, np.int8)
    if run.population is not None and "real_mult" in run.population:
        nr = int(out["real"].sum())
        mult[:nr], sess[:nr] = run.population["real_mult"], run.population["real_sess"]
        mult[nr:], sess[nr:] = run.population["decoy_mult"], run.population["decoy_sess"]
    out.update(mult=mult, sess=sess)
    if tie is not None:
        out["label"] = tie(ids)
    return out


def batches(run):
    """FPLAN.md B3: the publish time and batch index of every record (sim.batch_offsets), summarised as the count of real
    records in the scored window by how many batches after capture they published, and capture to publish latency."""
    s, cfg = run.subs, run.cfg
    sub = np.nonzero(np.isfinite(s["posted"]))[0]
    sub = sub[AT.scored_mask(run, sub)]
    b = S.batch_offsets(run, sub)
    lat = b["u"] - s["t0"][sub]
    after = np.bincount(np.clip(b["after"], 0, 5), minlength=6) if cfg.reg_post_s > 0 else np.zeros(6, np.int64)
    return dict(after=after.astype(np.int64), records=int(sub.size), latency_hist=np.histogram(lat, bins=np.arange(0, 6 * 3600 + 60, 60))[0],
                latency_mean=float(lat.mean()) if lat.size else math.nan)


def longest_ok(run):
    fin = run.subs["final"] - run.subs["t0"]
    longest = float(np.nanmax(fin)) if np.isfinite(fin).any() else 0.0
    if longest > run.cfg.warmup_s:
        raise RuntimeError(f"a transaction took {longest:.1f} s from capture to posting, longer than the "
                           f"{run.cfg.warmup_s:.1f} s warm-up. Stopping, as the run requires.")
    return longest


def weighted_pass(cand, g, u, wlog, truth_sub, truth_dev):
    """The observer with a per-packet weight: each packet's likelihood g(u - s) times exp(wlog) (the classifier
    discount)."""
    n = u.size
    lo, hi = AT._band(u, g)
    col = DS.Collector(n, cand["dev"])

    def fn(rows, k0, k1):
        return dict(obs=g(u[rows][:, None] - cand["t"][None, k0:k1]) + wlog[None, k0:k1])
    AT.score_blocks(lo, hi, cand, fn, dict(sub=truth_sub, dev=truth_dev), ("obs",),
                    extra=lambda nm, rows, a, b, W, is_t: col(rows, a, b, W))
    return KR.vectors(col, n)


def others(run, tab, R, run_id, cand, g):
    """F11: N_OTHERS records introduced in the window, of any identity, drawn at random and scored by the observer."""
    s, cfg = run.subs, run.cfg
    sub = np.nonzero(np.isfinite(s["posted"]) & (s["t0"] >= cfg.warmup_s) & (s["t0"] < cfg.warmup_s + cfg.measure_s))[0]
    rng = np.random.default_rng([OTHERS_SEED, int(R), int(run_id)])
    pick = np.sort(rng.choice(sub, size=min(N_OTHERS, sub.size), replace=False))
    uu = s["posted"][pick]
    ident = tab["_tie"](s["src"][pick].astype(np.int64))
    v = EE.observer_pass(cand, g, uu, pick.astype(np.int64), ident)
    return dict(ident=ident, u=uu, vec=EE.pack(*v))


# =========================================================================== workers
def rec_name(cid, R):
    return f"f__{cid}__R{R:g}"


def work(out, cid, R, run_id):
    c = REG[cid]
    cfg = config(cid, R)
    t = time.time()
    run = S.simulate(cfg, traffic(out, R, run_id))
    t_sim = time.time() - t
    t = time.time()
    rec = dict(run=run_id, sim_seconds=t_sim, batches=batches(run), cell=cid, R=R)
    if c.kind == "cost":
        rec["identities"] = identities(run)
        rec["flight"] = E6.in_flight3(run)
    elif c.kind == "vantages":
        rec.update(vantage_record(run, timing_model(out, cfg), np.random.default_rng(
            [SHUFFLE_SEED, list(REG).index(cid), int(R), int(run_id)]), c.opts.get("vantages")))
        rec["identities"] = identities(run)
    else:
        rec.update(krecord(out, c, cfg, run, R, run_id))
    rec["score_seconds"] = time.time() - t
    rec["peak_rss_gb"] = peak_rss_gb()                  # the worker process's peak so far
    return [(rec_name(cid, R), rec)]


def vantage_record(run, m, rng, vantages=None):
    """Every vantage (or the given ones), E1's run statistics and the label-shuffle test: what EX.worker records."""
    longest = longest_ok(run)
    tables = AT.compute(run, m, rng, vantages=vantages)
    out = dict(vantages=tables, stats=EX.run_stats(run), longest=longest, transactions=int(run.subs["t0"].size))
    out["shuffle_test"] = AT.shuffle_test(run, m, rng, SHUFFLE_K)
    return out


def krecord(out, c, cfg, run, R, run_id):
    longest_ok(run)
    o = c.opts
    m = timing_model(out, cfg)
    drop = None
    if o.get("know_fillers"):
        drop = np.unique(run.subs["src"][run.subs["decoy"]]).astype(np.int64)     # every filler identity's address
    rng = np.random.default_rng([TIE_SEED, int(R), int(run_id)])
    hk = ST._Hooks()
    tab = AT.compute(run, m, rng, drop_dev=drop, vantages=("observer",), hooks=hk.dict())
    meta = EE.meta_of(run, tab)
    n = tab["_rec"]["sub"].size
    vec = KR.vectors(hk.col, n)
    cand, u, g = tab["_cand"], tab["_rec"]["u"], m.pdf["g"]
    tsub, tdev = tab["_rec"]["sub"].astype(np.int64), tab["_rec"]["dev"]
    obs = {"naive": EE.pack(*vec)}
    kw = {}
    for name in o.get("observers", ()):
        if name == "rate_fit":
            rf = rate_fit(out, cfg, R)
            obs[name] = EE.pack(*EE.rate_scores(run, tab, vec, rf, fitted=True))
        elif name in ("capture", "oracle"):
            capm = capture_model(out, cfg)
            ids, L, cap_addr = EE.capture_scores(cand, u, g, capm, inferred=name == "capture")
            pk = EE.pack(ids, L)
            pk["lab"] = pk["lab"].astype(np.int32)       # capture indices: int32 on disk (reporte.vectors reads them as int64)
            obs[name] = dict(pk, cap_addr=cap_addr.astype(np.int64))
        elif name == "baseline":
            k = cfg.partial_count if cfg.partial_count >= 0 else int(round(3 * cfg.partial_ratio))
            obs[name] = EE.pack(*E6.baseline_scores(cand, u, g, 3 + k))
        elif name == "volume" and int(R) == 1:
            obs[name] = EE.pack(*EE.observer_pass(cand, EE.Flat(g), u, tsub, tdev))
        elif name in F9_MODELS:
            mm = timing_model(out, cfg, name)
            obs[name] = EE.pack(*EE.observer_pass(cand, mm.pdf["g"], u, tsub, tdev))
        elif name == "discount":
            cl = classifier(out, cfg, R)
            un = FC.units(run, "observer")
            p = FC.predict(cl["observer"], un["X"])
            p_sub = np.zeros(run.subs["t0"].size)
            p_sub[un["sub"]] = p
            tx = run.events["sub"][cand["ev"]].astype(np.int64)
            wlog = np.log(np.clip(1.0 - p_sub[np.maximum(tx, 0)], 1e-6, 1.0))
            obs[name] = EE.pack(*weighted_pass(cand, g, u, wlog, tsub, tdev))
    if o.get("classifier"):
        cl = classifier(out, cfg, R)
        res = {}
        for v in FC.VANTAGES:
            un = FC.units(run, v)
            res[v] = dict(score=FC.predict(cl[v], un["X"]).astype(np.float32), label=un["label"], real=un["real"].astype(np.int8))
        kw["classifier"] = res
    if o.get("others"):
        kw["others"] = others(run, tab, R, run_id, cand, g)
    if "capture" in obs:
        capm = capture_model(out, cfg)
        cl_ = EE.clusters(cand, capm["span"], True)
        kw["capture_inference"] = dict(captures_inferred=int(cl_["n"].size), full=int((cl_["n"] == 3).sum()),
                                       exact=EE.exact_captures(cand, cl_["cid"]))
    meta.pop("labels")
    idt = identities(run, tab["_tie"])
    return dict(meta=meta, obs=obs, identities=idt, flight=E6.in_flight3(run), candidates=int(cand["t"].size),
                scored_records=int(n), **kw)


def tasks(out, cells, runs, done):
    out_ = []
    for k in range(runs):
        for cid, R in cells:
            if k not in done(rec_name(cid, R)):
                out_.append((str(out), cid, R, k))
    return out_


def job_hash(cells):
    blob = dict(job="f", cells=[[cid, R, config(cid, R).hash_dict(), REG[cid].kind, REG[cid].opts] for cid, R in cells],
                mech=MECH, pop=POP, slots=SLOT, rate_fit=RATE_FIT_RUNS, classifier=CLASSIFIER_RUNS)
    return _hash(blob)


def select(exps=None, cells=None, Rs=None):
    """(cell id, R) pairs: every cell of the given experiments (default all), or the given cells, at the given R."""
    out = []
    for c in CELLS:
        if exps and c.exp not in exps:
            continue
        if cells and c.id not in cells:
            continue
        for R in c.Rs:
            if Rs and R not in Rs:
                continue
            out.append((c.id, R))
    return out


def run(out, exps=None, cells=None, Rs=None, runs=None, workers="auto", label=None, dry=False, quick_models=False,
        tables=True):
    from . import runner as RN
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    sel = select(exps, cells, Rs)
    p = out / "run_info.json"
    info = json.loads(p.read_text()) if p.exists() else {}
    seed_set = SEED_SETS[1] if dry else SEED_SETS[0]
    if info.get("seed_set", seed_set) != seed_set:
        raise SystemExit(f"{out} holds runs on the {info['seed_set']} seeds. Use a new folder.")
    if info and bool(info.get("quick_models")) != bool(quick_models):
        raise SystemExit(f"{out} holds runs made with other model settings. Use a new folder.")
    jobs = info.setdefault("jobs", {})
    n = runs if runs is not None else RUNS
    for cid, R in sel:                         # one entry per cell and R, so cells can be run and resumed apart
        key, h = f"{cid}|R{R:g}", job_hash([(cid, R)])
        if key in jobs and jobs[key]["hash"] != h:
            raise SystemExit(f"{out} holds runs of {key} made under other settings. Use a new folder.")
        jobs[key] = dict(hash=h, runs=max(n, jobs.get(key, {}).get("runs", 0)))
    info.update(seed_set=seed_set, quick_models=bool(quick_models))
    if dry:
        info["label"] = label if (label or "").startswith("dry") else "dry run" + (f": {label}" if label else "")
    elif label:
        info["label"] = label
    info.setdefault("code_commit", ST.git_commit())
    info.setdefault("seeds", dict(traffic=(f"sha256 of '{EVAL_TAG}|R=<R>|run=<run id>'" if not dry else
                                           f"{DRY_SEED0} + 1000 R + run id (model seeds)"),
                                  models={k: MODEL_SEED0 + v for k, v in SLOT.items()}, tie=TIE_SEED, shuffle=SHUFFLE_SEED,
                                  others=OTHERS_SEED, purity=PURITY_SEED, signs=SIGN_SEED, boot=BOOT_SEED))
    v = EX.versions()
    if "versions" not in info:
        info["versions"] = v
    elif info["versions"] != v:
        info.setdefault("versions_on_resume", []).append(v)
    p.write_text(json.dumps(info, indent=1))
    _C.pop(("info", str(out)), None)
    t0 = time.time()
    model_t = {}
    for cid, R in sel:
        t = time.time()
        models_of(out, cid, R)
        model_t[f"{cid}|R{R:g}"] = time.time() - t
    t_models = time.time() - t0
    t1 = time.time()
    done = lambda name: RN.done_runs(out, name)  # noqa: E731
    RN.execute(tasks(out, sel, n, done), work, out, workers, label="f")
    info = json.loads(p.read_text())
    el = info.setdefault("elapsed_min", {})
    el["models"] = el.get("models", 0.0) + t_models / 60
    el["runs"] = el.get("runs", 0.0) + (time.time() - t1) / 60
    info.setdefault("model_seconds", {}).update(model_t)
    p.write_text(json.dumps(info, indent=1))
    if tables:
        write_tables(out)


# =========================================================================== tables
def _boot(num, den, seed):
    from . import analyze as AN
    return AN.cluster_boot(num, den, np.random.default_rng(seed))


def _rows_vantages(recs, cid, R):
    rows = []
    names = sorted({v for r in recs for v in r["vantages"]})
    for v in names:
        subsets = [("all", None)]
        if v in ("first_hop",):
            subsets.append(("took part", lambda t: (t["took_part_A"] == 1) | (t["took_part_DG"] == 1)))
        if v in ("cred_processor", "combined"):
            subsets.append(("took part", lambda t: t["took_part"] == 1))
        for sname, sel in subsets:
            num, den, ch = [], [], []
            for r in recs:
                t = r["vantages"][v]
                m = np.ones(t["sub"].size, bool) if sel is None else sel(t)
                num.append(float(t["dev_v_correct"][m].sum()))
                den.append(float(m.sum()))
                ch.append(float(t["dev_v_rand"][m].sum()))
            rate, lo, hi = _boot(num, den, _seed("v", cid, R, v, sname))
            right = int(sum(num))
            rows.append(dict(kind="vantage", cell=cid, R=R, vantage=v, subset=sname, rate=rate, lo=lo, hi=hi,
                             chance=sum(ch) / max(sum(den), 1), decisions=int(sum(den)), right=right,
                             stable=right >= 50 and int(sum(den)) - right >= 50, runs=len(recs)))
    return rows


def _seed(*a):
    import zlib
    return zlib.crc32(repr(("f",) + a).encode())


def _group_sets(recs):
    """Per run, the real devices (tied labels) of each group: realized-rate tertiles (cut points over every device of the
    cell) and sessions yes or no."""
    rates = [r["identities"]["captures"][r["identities"]["real"]] / r["identities"]["hours"] for r in recs]
    allr = np.concatenate(rates) if rates else np.zeros(0)
    if allr.size < 3:
        return {}
    c1, c2 = np.quantile(allr, [1 / 3, 2 / 3])
    out = {}
    for name, f in (("rate tertile 1 (low)", lambda x, s: x <= c1), ("rate tertile 2", lambda x, s: (x > c1) & (x <= c2)),
                    ("rate tertile 3 (high)", lambda x, s: x > c2), ("sessions", lambda x, s: s == 1),
                    ("no sessions", lambda x, s: s == 0)):
        sets = {}
        for r in recs:
            idt = r["identities"]
            m = idt["real"]
            x = idt["captures"][m] / idt["hours"]
            sets[r["run"]] = {int(v) for v in idt["label"][m][f(x, idt["sess"][m])]}
        out[name] = (sets, dict(c1=float(c1), c2=float(c2)))
    return out


def _rows_krecord(recs, cid, R):
    from . import reporte as RE
    c = REG[cid]
    o = c.opts
    rows = []
    cfg = config(cid, R)
    obs = ("naive",) + tuple(x for x in o.get("observers", ()) if x != "naive" and x in recs[0]["obs"])
    groups = [("all", None, None)]
    if o.get("groups"):
        groups += [(n, s, cut) for n, (s, cut) in _group_sets(recs).items()]
    if o.get("others"):
        plan = []
        Rk = F11_R100 if int(R) == 100 else None
        for pur, strides in F11_PURITY:
            for st in strides:
                for K in F11_KS:
                    if Rk and (K not in Rk["K"] or st not in Rk["strides"] or pur not in Rk["purity"]):
                        continue
                    plan.append(("naive", K, st, pur))
    else:
        plan = [(ob, K, 1, 1.0) for ob in obs for K in o.get("Ks", KS_SHORT)]
    temps = {}
    for ob, K, st, pur in plan:
        if ob not in temps:
            temps[ob] = {0: 1.0, 1: 1.0} if ob == "volume" else RE.temperatures(recs, ob)
        for gname, sets, cut in groups:
            dev = None if sets is None else (lambda r, sets=sets: sets[r["run"]])
            per = RE.evaluate(recs, ob, K, stride=st, purity=pur, pair=bool(o.get("pair")), temps=temps[ob], devices=dev,
                              purity_seed=PURITY_SEED)
            for q in per:
                q["K"] = K
            r_ = dict(kind="krecord", cell=cid, R=R, observer=ob, K=K, stride=st, purity=pur, group=gname,
                      **RE.row(per, 1, pair=bool(o.get("pair")), seed=_seed("k", cid, R, ob, K, st, pur, gname)))
            if r_["decisions"] == 0:
                r_["not_run"] = (f"no device had {K * st} records in its {cfg.measure_s / 3600:.1f}-hour window"
                                 + (f" in group {gname}" if gname != "all" else ""))
            if cut:
                r_["cut_points_per_hour"] = cut
            rows.append(r_)
    if o.get("classifier"):
        for v in FC.VANTAGES:
            for sub_ in ("all", "real devices"):
                pr = []
                for r in recs:
                    x = r["classifier"][v]
                    m = np.ones(x["label"].size, bool) if sub_ == "all" else x["real"] == 1
                    pr.append((x["score"][m], x["label"][m]))
                a, lo, hi = FC.auc_boot(pr, _seed("auc", cid, R, v, sub_))
                rows.append(dict(kind="auc", cell=cid, R=R, vantage=v, subset=sub_, auc=a, lo=lo, hi=hi, chance=0.5,
                                 units=int(sum(p[0].size for p in pr)), decoys=int(sum(int(p[1].sum()) for p in pr)),
                                 runs=len(recs)))
    return rows


def _rows_traffic(recs, cid, R):
    """Per cell: packets and records an hour per identity by activity group, the batch shares and the latency."""
    idt = [r["identities"] for r in recs]
    rows = []

    def agg(sel_name, sel):
        pk, rc, dc, n = 0.0, 0.0, 0.0, 0
        for x in idt:
            m = sel(x)
            pk += float((x["packets"][m] / x["hours"]).sum())
            rc += float((x["records"][m] / x["hours"]).sum())
            dc += float((x["decoy_records"][m] / x["hours"]).sum())
            n += int(m.sum())
        return dict(kind="traffic", cell=cid, R=R, group=sel_name, identities=n, packets_per_hour=pk / max(n, 1),
                    records_per_hour=rc / max(n, 1), decoy_records_per_hour=dc / max(n, 1))
    rows.append(agg("real devices", lambda x: x["real"]))
    rows.append(agg("fillers", lambda x: ~x["real"]))
    if np.isfinite(idt[0]["mult"]).any():
        for gi, gname in enumerate(("low", "middle", "high")):
            rows.append(agg(f"real, activity {gname}", lambda x, gi=gi: x["real"] & (_mult_group(np.nan_to_num(x["mult"], nan=1.0)) == gi)))
        rows.append(agg("real, sessions", lambda x: x["real"] & (x["sess"] == 1)))
        rows.append(agg("real, no sessions", lambda x: x["real"] & (x["sess"] == 0)))
    after = np.sum([r["batches"]["after"] for r in recs], 0).astype(float)
    tot = max(after.sum(), 1.0)
    hist = np.sum([r["batches"]["latency_hist"] for r in recs], 0)
    cum = np.cumsum(hist) / max(hist.sum(), 1)
    rows.append(dict(kind="batch", cell=cid, R=R, records=int(after.sum()), first_batch=after[0] / tot, second_batch=after[1] / tot,
                     later=after[2:].sum() / tot, latency_mean_s=float(np.nanmean([r["batches"]["latency_mean"] for r in recs])),
                     latency_p95_s=float(60 * (np.searchsorted(cum, 0.95) + 1)), runs=len(recs)))
    return rows


def cell_rows(out, name, stream=True):
    """Every table row of one raw file (one cell at one R). By default the raw file is streamed run by run
    (_cell_rows_stream); stream=False loads every run at once (the reference the streamed tables are tested against)."""
    if stream:
        return _cell_rows_stream(out, name)
    from . import reporte as RE
    from . import runner as RN
    RE._V.clear()
    recs = sorted(RN.load(out, name), key=lambda r: r["run"])
    if not recs:
        return []
    cid, R = recs[0]["cell"], recs[0]["R"]
    kind = REG[cid].kind
    rows = []
    if kind == "vantages":
        rows += _rows_vantages(recs, cid, R)
        rows += _rows_e1style(recs, cid, R)
    elif kind == "krecord":
        rows += _rows_krecord(recs, cid, R)
    rows += _rows_traffic(recs, cid, R)
    cost = dict(kind="cost", cell=cid, R=R, runs=len(recs), sim_seconds=float(np.mean([r["sim_seconds"] for r in recs])),
                score_seconds=float(np.mean([r["score_seconds"] for r in recs])),
                peak_rss_gb=float(max(r.get("peak_rss_gb", math.nan) for r in recs)))
    rows.append(cost)
    cfg = config(cid, R)
    for r in rows:
        r.setdefault("population", chance_note(cfg))
    return rows


class _Damaged(Exception):
    pass


def _stream(path):
    """Every record of a raw file in file order, one at a time (gzip members read in sequence). A file the stream cannot
    read to its end (a member cut off in the middle) raises _Damaged; the caller then falls back to runner.load."""
    import gzip
    import zlib
    try:
        with gzip.open(path, "rb") as fh:
            while True:
                try:
                    yield pickle.load(fh)
                except EOFError:
                    return
    except (OSError, zlib.error, pickle.UnpicklingError, ValueError, TypeError, AttributeError, IndexError) as e:
        raise _Damaged(str(e)) from e


def _vantage_sums(r):
    """One run's sums for every vantage and subset: (right, rows, chance), as _rows_vantages takes them."""
    out = {}
    for v, t in r["vantages"].items():
        subsets = [("all", None)]
        if v in ("first_hop",):
            subsets.append(("took part", lambda t: (t["took_part_A"] == 1) | (t["took_part_DG"] == 1)))
        if v in ("cred_processor", "combined"):
            subsets.append(("took part", lambda t: t["took_part"] == 1))
        for sname, sel in subsets:
            m = np.ones(t["sub"].size, bool) if sel is None else sel(t)
            out[(v, sname)] = (float(t["dev_v_correct"][m].sum()), float(m.sum()), float(t["dev_v_rand"][m].sum()))
    return out


def _k_plan(c, R, obs_keys):
    o = c.opts
    obs = ("naive",) + tuple(x for x in o.get("observers", ()) if x != "naive" and x in obs_keys)
    if o.get("others"):
        plan = []
        Rk = F11_R100 if int(R) == 100 else None
        for pur, strides in F11_PURITY:
            for st in strides:
                for K in F11_KS:
                    if Rk and (K not in Rk["K"] or st not in Rk["strides"] or pur not in Rk["purity"]):
                        continue
                    plan.append(("naive", K, st, pur))
        return plan
    return [(ob, K, 1, 1.0) for ob in obs for K in o.get("Ks", KS_SHORT)]


def _rows_e1style(recs, cid, R):
    """F1's vantage rows built as E1's report builds them (report.VANTAGES, analyze.metrics), so they compare with
    archive/results/E1 row for row: per vantage over all its records, the device-level rate with its interval, chance,
    and the area under the ROC curve of the calibrated confidence; then the label shuffle of each vantage. T, the
    identities a guess is among, is the cell's real devices plus fillers. Every run is loaded at once (F1's tables are
    small)."""
    from . import analyze as AN
    from . import report as RP
    cfg = config(cid, R)
    spec = dict(key=f"R{R:g}", R=float(R), T=float(cfg.real_devices + cfg.decoy_sources))
    rng = np.random.default_rng(_seed("e1style", cid, R))
    have = set(recs[0]["vantages"])
    rows = []
    for label, v, took in RP.VANTAGES:
        if v not in have:
            continue
        r = AN.metrics(recs, v, spec, rng, t=RP._table(recs, v, took), name=label)
        rows.append(dict(kind="e1", cell=cid, R=R, vantage=label, rate=r["dev_accuracy"], lo=r["dev_ci_lo"], hi=r["dev_ci_hi"],
                         chance=r["dev_random"], auc=r.get("auc"), auc_lo=r.get("auc_lo"), auc_hi=r.get("auc_hi"),
                         decisions=int(r["n"]), right=int(r["dev_n_correct"]), stable=bool(r["stable"]), runs=len(recs)))
    rows += _shuffle_rows(recs, cid, R, rng, have)
    rows += _e1_group_rows(recs, cid, R, spec, rng, have)
    return rows


SHUFFLE_CHECK = "bootstrap"    # how the label shuffle is judged: "bootstrap" (as E1) or "permutation" (FPLAN.md, A1)


def _shuffle_rows(recs, cid, R, rng, have):
    """The label shuffle of each vantage. bootstrap (the default, as E1's report): the shuffled rate under the one
    permutation of each run, its interval resampling whole runs, against the mean of the per-record chance. permutation:
    the observer's shuffled rate against its permutation distribution: the stored shuffle test's 200 permutations per run,
    summed over runs, give the cell's rate under each permutation set; the comparator is its exact mean (per record with a
    pick, one over the run's identities), and the shuffle passes when the rate lies inside the 2.5 to 97.5 percentiles.
    No permutation draws are stored for the other vantages: they get the exact comparator and no pass or fail."""
    from . import analyze as AN
    from . import report as RP
    rows = []
    st = [r.get("shuffle_test") for r in recs]
    for label, v, _ in RP.VANTAGES:
        if label == "First hop, content" or v not in have:
            continue
        t = AN.stack(recs, v)
        a, lo, hi = RP._acc(t["dev_s_correct"], t["run"], rng)
        chance = float(t["dev_s_rand"].sum() / t["dev_s_rand"].size)
        name = label.replace("First hop, credential", "First hop")
        row = dict(kind="shuffle", cell=cid, R=R, vantage=name, rate=a, lo=lo, hi=hi, chance=chance,
                   decisions=int(t["sub"].size), passed=bool(lo <= chance <= hi), runs=len(recs))
        if SHUFFLE_CHECK == "permutation" and all(x is not None for x in st):
            n = t["sub"].size
            L = {int(r["run"]): float(s_["L"]) for r, s_ in zip(recs, st)}
            if v == "observer":
                ck = np.array([s_["correct_k"] for s_ in st], float)
                nn = float(sum(s_["n"] for s_ in st))
                perm = ck.sum(0) / nn
                exact = float(sum(s_["exact_correct"] for s_ in st) / nn)
                plo, phi = (float(x) for x in np.percentile(perm, [2.5, 97.5]))
                row.update(check="permutation", chance=exact, lo=plo, hi=phi, passed=bool(plo <= a <= phi),
                           permutations=int(ck.shape[1]))
            else:
                has = (t["dev_n_feas"] > 0).astype(float)
                exact = float(sum(has[t["run"] == k].sum() / L[k] for k in L) / max(n, 1))
                row.update(check="permutation (no draws stored: comparator only)", chance=exact, lo=float("nan"),
                           hi=float("nan"), passed=None)
        rows.append(row)
    return rows


def _e1_group_rows(recs, cid, R, spec, rng, have):
    """F1 at R = 1: each vantage's rate by the real device's realized-rate tertile and by sessions, with the grouping
    code of F2 (_group_sets). At R = 1 a run has one real device, so a group is a set of runs. At R = 100 and 300 the
    vantage tables do not store each record's device label, so no groups are built there."""
    from . import analyze as AN
    from . import report as RP
    if int(R) != 1 or not all("identities" in r for r in recs):
        return []
    lights = []
    for r in recs:
        idt = dict(r["identities"])
        idt["label"] = idt["id"]                  # one real device a run: its own id stands for its tied label
        lights.append(dict(run=r["run"], identities=idt))
    rows = []
    for gname, (sets, cut) in _group_sets(lights).items():
        sub = [r for r in recs if sets[r["run"]]]
        for label, v, took in RP.VANTAGES:
            if v not in have:
                continue
            if not sub:
                rows.append(dict(kind="e1_group", cell=cid, R=R, vantage=label, group=gname, runs=0, rate=float("nan"),
                                 lo=float("nan"), hi=float("nan"), chance=float("nan"), decisions=0, right=0, stable=False,
                                 cut_points_per_hour=cut))
                continue
            m = AN.metrics(sub, v, spec, rng, t=RP._table(sub, v, took), name=label)
            rows.append(dict(kind="e1_group", cell=cid, R=R, vantage=label, group=gname, runs=len(sub),
                             rate=m.get("dev_accuracy", float("nan")), lo=m.get("dev_ci_lo", float("nan")),
                             hi=m.get("dev_ci_hi", float("nan")), chance=m.get("dev_random", float("nan")),
                             decisions=int(m["n"]), right=int(m.get("dev_n_correct", 0)), stable=bool(m.get("stable", False)),
                             cut_points_per_hour=cut))
    return rows


def _cell_rows_stream(out, name):
    """The table rows of one raw file, streamed: no more than one run's record is held at a time. Pass 1 keeps each run's
    small parts (identities, batches, classifier scores, vantage sums) and its terms of the temperature fit; pass 2
    decides each run's groups. Every sum and bootstrap then runs over the runs in run order, as the all-at-once path's,
    so the rows are the same bit for bit. A run recorded twice (a resumed run) counts once, from its last record, as in
    runner.load."""
    from . import reporte as RE
    from . import runner as RN
    p = RN.raw_path(out, name)
    if not p.exists():
        return []
    try:
        return _stream_rows(p)
    except _Damaged as e:
        print(f"{name}: the raw file cannot be streamed ({e}); reading it whole", flush=True)
        RE._V.clear()
        return cell_rows(out, name, stream=False)


def _stream_rows(p):
    from . import reporte as RE
    occ, light, vsums, terms, head = {}, {}, {}, {}, None
    for r in _stream(p):
        run = int(r["run"])
        occ[run] = occ.get(run, 0) + 1
        if head is None:
            head = (r["cell"], r["R"], tuple(r.get("obs", {})))
        cid, R = head[0], head[1]
        c = REG[cid]
        light[run] = dict(run=run, identities=r["identities"], batches=r["batches"], classifier=r.get("classifier"),
                          sim_seconds=r["sim_seconds"], score_seconds=r["score_seconds"], peak_rss_gb=r.get("peak_rss_gb", math.nan))
        if c.kind == "vantages":
            vsums[run] = _vantage_sums(r)
        elif c.kind == "krecord":
            for ob in {pl[0] for pl in _k_plan(c, R, head[2])}:
                if ob != "volume":
                    terms.setdefault(ob, {})[run] = RE.temperature_terms(r, ob)
        RE._V.clear()
    if head is None:
        return []
    cid, R = head[0], head[1]
    c = REG[cid]
    runs = sorted(light)
    lights = [light[k] for k in runs]
    rows = []
    if c.kind == "vantages":
        names = sorted({v for k in runs for v, _ in vsums[k]})
        for v in names:
            for sname in [s_ for (v_, s_) in vsums[runs[0]] if v_ == v]:
                num = [vsums[k][(v, sname)][0] for k in runs]
                den = [vsums[k][(v, sname)][1] for k in runs]
                ch = [vsums[k][(v, sname)][2] for k in runs]
                rate, lo, hi = _boot(num, den, _seed("v", cid, R, v, sname))
                right = int(sum(num))
                rows.append(dict(kind="vantage", cell=cid, R=R, vantage=v, subset=sname, rate=rate, lo=lo, hi=hi,
                                 chance=sum(ch) / max(sum(den), 1), decisions=int(sum(den)), right=right,
                                 stable=right >= 50 and int(sum(den)) - right >= 50, runs=len(runs)))
        from . import runner as RN
        recs = sorted(RN.load(p.parent.parent, p.name[:-len(".pkl.gz")]), key=lambda r: r["run"])
        rows += _rows_e1style(recs, cid, R)
        del recs
    elif c.kind == "krecord":
        o = c.opts
        cfg = config(cid, R)
        plan = _k_plan(c, R, head[2])
        temps = {ob: ({0: 1.0, 1: 1.0} if ob == "volume" else RE.temperatures_from([terms[ob][k] for k in runs]))
                 for ob in {pl[0] for pl in plan}}
        groups = [("all", None, None)]
        if o.get("groups"):
            groups += [(n, s_, cut) for n, (s_, cut) in _group_sets(lights).items()]
        acc = {}
        seen = {}
        for r in _stream(p):
            run = int(r["run"])
            seen[run] = seen.get(run, 0) + 1
            if seen[run] != occ[run]:              # an earlier record of a run recorded again: the last one counts
                continue
            for ob, K, st, pur in plan:
                for gname, sets, cut in groups:
                    dev = None if sets is None else (lambda r_, sets=sets: sets[r_["run"]])
                    per = RE.evaluate([r], ob, K, stride=st, purity=pur, pair=bool(o.get("pair")), temps=temps[ob],
                                      devices=dev, purity_seed=PURITY_SEED)
                    acc.setdefault((ob, K, st, pur, gname), {})[run] = per[0]
            RE._V.clear()
        for ob, K, st, pur in plan:
            for gname, sets, cut in groups:
                per = [acc[(ob, K, st, pur, gname)][k] for k in runs]
                for q in per:
                    q["K"] = K
                r_ = dict(kind="krecord", cell=cid, R=R, observer=ob, K=K, stride=st, purity=pur, group=gname,
                          **RE.row(per, 1, pair=bool(o.get("pair")), seed=_seed("k", cid, R, ob, K, st, pur, gname)))
                if r_["decisions"] == 0:
                    r_["not_run"] = (f"no device had {K * st} records in its {cfg.measure_s / 3600:.1f}-hour window"
                                     + (f" in group {gname}" if gname != "all" else ""))
                if cut:
                    r_["cut_points_per_hour"] = cut
                rows.append(r_)
        if o.get("classifier"):
            for v in FC.VANTAGES:
                for sub_ in ("all", "real devices"):
                    pr = []
                    for x_ in lights:
                        x = x_["classifier"][v]
                        m = np.ones(x["label"].size, bool) if sub_ == "all" else x["real"] == 1
                        pr.append((x["score"][m], x["label"][m]))
                    a, lo, hi = FC.auc_boot(pr, _seed("auc", cid, R, v, sub_))
                    rows.append(dict(kind="auc", cell=cid, R=R, vantage=v, subset=sub_, auc=a, lo=lo, hi=hi, chance=0.5,
                                     units=int(sum(p_[0].size for p_ in pr)), decoys=int(sum(int(p_[1].sum()) for p_ in pr)),
                                     runs=len(runs)))
    rows += _rows_traffic(lights, cid, R)
    rows.append(dict(kind="cost", cell=cid, R=R, runs=len(runs), sim_seconds=float(np.mean([x["sim_seconds"] for x in lights])),
                     score_seconds=float(np.mean([x["score_seconds"] for x in lights])),
                     peak_rss_gb=float(max(x["peak_rss_gb"] for x in lights))))
    cfg = config(cid, R)
    for r in rows:
        r.setdefault("population", chance_note(cfg))
    return rows


def write_tables(out, shuffle_check="bootstrap"):
    """The tables, one cell at a time, each in its own process; the time and peak memory of each are logged. A shuffle
    check other than the default writes its tables next to the default ones (suffix _shuffle_<check>), never over them."""
    out = Path(out)
    sfx = "" if shuffle_check == "bootstrap" else f"_shuffle_{shuffle_check}"
    rows_dir = out / f"tables{sfx}"
    rows_dir.mkdir(parents=True, exist_ok=True)
    log = []
    names = sorted(p.name[:-len(".pkl.gz")] for p in (out / "raw").glob("f__*.pkl.gz"))
    for name in names:
        t = time.time()
        res = subprocess.run([sys.executable, "-m", "sna.f", "rows", "--out", str(out), "--name", name,
                              "--shuffle-check", shuffle_check],
                             cwd=str(ROOT), capture_output=True, text=True)
        if res.returncode != 0:
            raise SystemExit(f"tables of {name} failed:\n{res.stderr[-3000:]}")
        peak = res.stdout.strip().splitlines()[-1]
        log.append(f"{name}  {time.time() - t:.0f} s  {peak}")
        print(log[-1], flush=True)
    (out / f"tables_build_log{sfx}.txt").write_text("Tables, one cell per process: seconds and peak memory.\n" + "\n".join(log) + "\n")
    rows = []
    for name in names:
        p = rows_dir / f"{name}.json"
        if p.exists():
            rows += json.loads(p.read_text())
    rows += f1_supplementary(rows)
    info = _info(out)
    (out / f"TABLES_F{sfx}.json").write_text(json.dumps(rows, indent=1, default=str))
    (out / f"TABLES_F{sfx}.md").write_text(render(rows, info.get("seed_set") == SEED_SETS[1]))
    if sfx:
        return
    build = {ln.split()[0]: ln for ln in log}
    (out / "costs.json").write_text(json.dumps({f"{r['cell']}|R{r['R']:g}": dict(
        runs=r["runs"], sim_seconds=r["sim_seconds"], score_seconds=r["score_seconds"], run_peak_rss_gb=r["peak_rss_gb"],
        tables=build.get(rec_name(r["cell"], r["R"]), "")) for r in rows if r["kind"] == "cost"}, indent=1))


def f1_supplementary(rows):
    """Supplementary F1 rows (PREDICTIONS_F1.md, the section on items 5 and 6). They do not replace the judged rows.
    Item 5: per cell and R, the best vantage's rate divided by the passive observer's (E1's main run: about 1.17).
    Item 6: per R, the stable rows with an ROC area above 0.60, counted for F1_main and for the control cells apart."""
    e = [r for r in rows if r["kind"] == "e1" and REG[r["cell"]].exp == "F1"]
    out = []
    for cid, R in sorted({(r["cell"], r["R"]) for r in e}):
        cr = {r["vantage"]: r for r in e if r["cell"] == cid and r["R"] == R}
        pas = cr.get("Passive observer")
        if pas is None or not pas["rate"]:
            continue
        best = max(cr.values(), key=lambda r: r["rate"])
        out.append(dict(kind="f1_boost", cell=cid, R=R, best=best["vantage"], best_rate=best["rate"], passive=pas["rate"],
                        ratio=best["rate"] / pas["rate"]))
    for R in sorted({r["R"] for r in e}):
        for part, sel in (("F1_main", lambda c: c == "F1_main"), ("controls", lambda c: c.startswith("F1_ctl_"))):
            rr = [r for r in e if r["R"] == R and sel(r["cell"]) and r.get("auc") is not None and r["stable"]]
            out.append(dict(kind="f1_auc_split", cell="F1_main" if part == "F1_main" else "F1_ctl_no_holds", part=part, R=R,
                            measurable=len(rr), above=sum(1 for r in rr if r["auc"] > 0.60)))
    return out


def _pct(x, lo=None, hi=None):
    if x is None or not np.isfinite(x):
        return "n/a"
    s = f"{100 * x:.2f}%"
    if lo is not None and np.isfinite(lo):
        s += f" [{100 * lo:.2f}, {100 * hi:.2f}]"
    return s


def render(rows, dry):
    L = []
    if dry:
        L.append("DRY RUN on model seeds. These are not results of the F series.\n")
    L.append("# F series tables\n")
    L.append("Every rate is the share of right decisions with its 95% interval (runs resampled), and chance beside it. "
             "A row with fewer than 50 right or 50 wrong decisions is marked unstable.\n")
    for exp in EXPERIMENTS:
        rs = [r for r in rows if REG[r["cell"]].exp == exp]
        if not rs:
            continue
        L.append(f"\n## {exp}\n")
        v = [r for r in rs if r["kind"] == "vantage"]
        if v:
            L.append("| Cell | R | Vantage | Rows | Device named | Chance | Decisions |\n|---|---|---|---|---|---|---|")
            for r in v:
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['vantage']} | {r['subset']} | {_pct(r['rate'], r['lo'], r['hi'])}"
                         f"{'' if r['stable'] else ', unstable'} | {_pct(r['chance'])} | {r['decisions']:,} |")
        e = [r for r in rs if r["kind"] == "e1"]
        if e:
            L.append("\n| Cell | R | Vantage (as E1) | Device named | Chance | ROC area of confidence | Decisions |\n"
                     "|---|---|---|---|---|---|---|")
            for r in e:
                auc = f"{r['auc']:.3f} [{r['auc_lo']:.3f}, {r['auc_hi']:.3f}]" if r.get("auc") is not None and np.isfinite(r["auc"]) else "n/a"
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['vantage']} | {_pct(r['rate'], r['lo'], r['hi'])}"
                         f"{'' if r['stable'] else ', unstable'} | {_pct(r['chance'])} | {auc} | {r['decisions']:,} |")
        sh = [r for r in rs if r["kind"] == "shuffle"]
        if sh:
            perm = any(r.get("check") for r in sh)
            if perm:
                L.append("\nLabel shuffle judged against its permutation distribution: the observer's interval is the 2.5 to 97.5 "
                         "percentiles of the cell's rate over 200 stored permutation sets, the comparator its exact mean.")
            L.append("\n| Cell | R | Label shuffle | Device named | Interval | Comparator | Inside |\n|---|---|---|---|---|---|---|")
            for r in sh:
                inside = "not judged" if r["passed"] is None else ("yes" if r["passed"] else "no")
                ivl = f"[{_pct(r['lo'])}, {_pct(r['hi'])}]" if np.isfinite(r["lo"]) else "none"
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['vantage']} | {_pct(r['rate'])} | {ivl} | {_pct(r['chance'])} | {inside} |")
        eg = [r for r in rs if r["kind"] == "e1_group"]
        if eg:
            L.append("\n| Cell | R | Group (real device) | Runs | Vantage | Device named | Chance | Decisions |\n"
                     "|---|---|---|---|---|---|---|---|")
            for r in eg:
                val = "no runs" if not r["runs"] else _pct(r["rate"], r["lo"], r["hi"]) + ("" if r["stable"] else ", unstable")
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['group']} | {r['runs']} | {r['vantage']} | {val} | {_pct(r['chance'])} | "
                         f"{r['decisions']:,} |")
        fb = [r for r in rs if r["kind"] == "f1_boost"]
        if fb:
            L.append("\nSupplementary (item 5): the best vantage against the passive observer.\n\n"
                     "| Cell | R | Best vantage | Its rate | Passive observer | Ratio |\n|---|---|---|---|---|---|")
            for r in fb:
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['best']} | {_pct(r['best_rate'])} | {_pct(r['passive'])} | {r['ratio']:.2f} |")
        fa = [r for r in rs if r["kind"] == "f1_auc_split"]
        if fa:
            L.append("\nSupplementary (item 6): stable rows with an ROC area above 0.60.\n\n"
                     "| R | Cells | Measurable rows | Above 0.60 |\n|---|---|---|---|")
            for r in fa:
                L.append(f"| {r['R']:g} | {r['part']} | {r['measurable']} | {r['above']} |")
        k = [r for r in rs if r["kind"] == "krecord"]
        if k:
            L.append("\n| Cell | R | Observer | K | Stride | Purity | Group | Named | Chance | Decisions |\n"
                     "|---|---|---|---|---|---|---|---|---|---|")
            for r in k:
                val = (f"not run: {r['not_run']}" if r.get("not_run") else
                       _pct(r["rate"], r["lo"], r["hi"]) + ("" if r["stable"] else ", unstable"))
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['observer']} | {r['K']} | {r['stride']} | {r['purity']:g} | "
                         f"{r['group']} | {val} | {_pct(r['chance'])} | {r['decisions']:,} |")
        a = [r for r in rs if r["kind"] == "auc"]
        if a:
            L.append("\n| Cell | R | Vantage | Units | AUC | Chance | Decoy units | Units scored |\n|---|---|---|---|---|---|---|---|")
            for r in a:
                ci = f"{r['auc']:.3f} [{r['lo']:.3f}, {r['hi']:.3f}]" if np.isfinite(r["auc"]) else "n/a"
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['vantage']} | {r['subset']} | {ci} | 0.500 | {r['decoys']:,} | {r['units']:,} |")
        t = [r for r in rs if r["kind"] == "traffic"]
        if t:
            L.append("\n| Cell | R | Identities | Count | First-hop packets an hour | Records an hour | Decoy records an hour |\n"
                     "|---|---|---|---|---|---|---|")
            for r in t:
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['group']} | {r['identities']:,} | {r['packets_per_hour']:.2f} | "
                         f"{r['records_per_hour']:.2f} | {r['decoy_records_per_hour']:.2f} |")
        b = [r for r in rs if r["kind"] == "batch"]
        if b:
            L.append("\n| Cell | R | Real records | First batch | Second batch | Later | Mean capture to publish | 95th percentile |\n"
                     "|---|---|---|---|---|---|---|---|")
            for r in b:
                L.append(f"| `{r['cell']}` | {r['R']:g} | {r['records']:,} | {_pct(r['first_batch'])} | {_pct(r['second_batch'])} | "
                         f"{_pct(r['later'])} | {r['latency_mean_s'] / 60:.1f} min | {r['latency_p95_s'] / 60:.0f} min |")
    return "\n".join(L) + "\n"


# =========================================================================== command line
def _list():
    L = ["| Cell | Experiment | R | Worker | Runs per cell | Options | Note |", "|---|---|---|---|---|---|---|"]
    for c in CELLS:
        L.append(f"| `{c.id}` | {c.exp} | {', '.join(f'{R:g}' for R in c.Rs)} | {c.kind} | {c.runs} | "
                 f"{json.dumps(c.kw, default=str) if c.kw else 'F defaults'} | {c.note} |")
    for k, v in NOT_BUILT.items():
        L.append(f"| | {k} | | | | | {v} |")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m sna.f")
    ap.add_argument("command", choices=["list", "run", "rows"])
    ap.add_argument("--out")
    ap.add_argument("--exp", nargs="+", help="experiments (default: every built one)")
    ap.add_argument("--cells", nargs="+", help="cell ids")
    ap.add_argument("--R", type=float, nargs="+", help="volumes")
    ap.add_argument("--runs", type=int, default=None, help=f"runs per cell (default {RUNS})")
    ap.add_argument("--workers", default="auto")
    ap.add_argument("--label", default=None)
    ap.add_argument("--dry", action="store_true", help="a dry run on model seeds, labelled as one")
    ap.add_argument("--quick-models", action="store_true", help="models on fewer model runs (smoke runs only)")
    ap.add_argument("--tables", action="store_true", help="only rewrite the tables from the raw files")
    ap.add_argument("--no-tables", action="store_true", help="run without writing the tables (write them later with --tables)")
    ap.add_argument("--name", help="rows: the raw file")
    ap.add_argument("--shuffle-check", default="bootstrap", choices=("bootstrap", "permutation"),
                    help="how the label shuffle is judged (default: bootstrap, as E1)")
    a = ap.parse_args(argv)
    if a.command == "list":
        print(_list())
        return
    if a.command == "rows":
        global SHUFFLE_CHECK
        SHUFFLE_CHECK = a.shuffle_check
        rows = cell_rows(Path(a.out), a.name)
        sfx = "" if a.shuffle_check == "bootstrap" else f"_shuffle_{a.shuffle_check}"
        p = Path(a.out) / f"tables{sfx}" / f"{a.name}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(rows, indent=1, default=str))
        print(f"peak memory {peak_rss_gb():.2f} GB")
        return
    if a.tables:
        write_tables(Path(a.out), a.shuffle_check)
        return
    Rs = tuple(int(x) if float(x).is_integer() else x for x in a.R) if a.R else None
    run(a.out, a.exp, a.cells, Rs, a.runs, a.workers, a.label, a.dry, a.quick_models, tables=not a.no_tables)


if __name__ == "__main__":
    from sna import f as _module               # run as sna.f, so pickled models load under one module name
    _module.main()
