"""The H series: the current design (PREDICTIONS_H.md). The cell registry, the workers, the seeds, the tables and the one command.

    python -m sna.h all --out results/H             runs H1, H2 and H3 back to back, builds the tables and judges the predictions
    python -m sna.h all --out results/H --dry       a few runs of every cell on dry-run seeds, in results/H_dry_run, and what the
                                                    full run will need: time, memory and disk
    python -m sna.h list | run | tables             as in sna.g
    python run_h4.py, python run_h5.py              H4 and H5, which were added later (PREDICTIONS_H4.md, PREDICTIONS_H5.md)

The design. Every device sends 30 packets (10 submissions) every 15 minutes, filler in every empty place. Every bundle of every
device holds 8 submissions with an ordinary mark and 2 with a 24-hour mark, and a capture takes a place of its device's own
kind. The mark is on all three packets. The second relays B, E and H hold to it, then apply their own hold, and remove it. C, F
and I never see it. After the daily mark each second relay releases its delayed packets in small batches, in random order.

What is shared with the G series: the population (F.POP), the window lengths, the groups by activity, the pass bar, the limit for
linked records, the way intervals are made. What is not: the seeds, and the number of devices, which is set directly.

Seeds. Evaluation: the first 8 bytes of SHA-256 of 'sna-h|N=<devices>|run=<run id>', shifted right one bit. Models: MODEL_SEED0
onward. Dry runs: DRY_SEED0 + 1000 N + run id. None is used by any earlier series."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from . import attacks as AT
from . import eexp as EE
from . import experiment as EX
from . import f as F
from . import g as G
from . import gscore as GS
from . import gclass as GC
from . import hclass as HC
from . import hscore as HS
from . import params as P
from . import sim as S

ROOT = Path(__file__).resolve().parents[1]
EVAL_TAG = "sna-h"
MODEL_SEED0 = 2_600_000_000
DRY_SEED0 = 2_650_000_000
SLOT = dict(timing=0, weights=200_000, filler=300_000, relay=400_000)
LOG_SLOT = 500_000                                       # H4: the lag of the stored log. Not in SLOT, which is part of every cell's hash
PICK_SEED, BOOT_SEED = 23_000_000, 23_100_000
MODEL_RUNS = G.RELAY_TIMING                              # behind every timing model, in every cell
FILLER_MODEL_RUNS = 8                                    # behind the classifiers of the filler test, as in G3
QUICK = dict(timing=4, filler=2)
SEED_SETS = G.SEED_SETS
HOUR, DAY = 3600.0, 86400.0

# --------------------------------------------------------------------------- the design. The first block is not final
CROWDS = (10, 30, 100, 300)                              # real devices, set directly
CAPTURES_H = 3.0                                         # captures an hour, the mean over devices
DAILY_MARK_S = 12 * HOUR + 300.0                         # the 24-hour mark: 12:05
DRAIN_S = 3600.0                                         # the queue present at the daily mark is empty after this long
DRAIN_BATCH_S = 60.0                                     # one batch every so often
DELAY_HOLD_S = 300.0                                     # the second relay's own hold on a delayed packet, after its batch has left

SUBMISSIONS = 10                                         # in a bundle: 30 packets
DELAY_SLOTS = 2                                          # of them with a 24-hour mark, in every bundle on every device
BUNDLE_S = MARK_EVERY_S = 900.0                          # and the registry batches come as often
MARK_PHASE_S = 300.0                                     # 5, 20, 35 and 50 minutes past the hour
LEAD_S = 900.0                                           # a device takes the first mark at least this far ahead
MATCH_WINDOW_S = 7200.0                                  # how long a content server waits for a matching quorum
DECOYS = 103                                             # system decoys, where a cell has them

DESIGN = dict(F.POP, **F.MECH_OFF)
DESIGN.update(reg_post_s=BUNDLE_S, post_phase_zero=True, bundle_slots=SUBMISSIONS, bundle_s=BUNDLE_S, dev_cred_mean=0.0, dev_content_mean=0.0,
              filler_linked=False, release_every_s=MARK_EVERY_S, release_phase_s=MARK_PHASE_S, release_lead_s=LEAD_S, mark_all=True, delay_slots=DELAY_SLOTS,
              delay_every_s=DAY, delay_phase_s=DAILY_MARK_S, delay_drain_s=DRAIN_S, delay_batch_s=DRAIN_BATCH_S, delay_hold_mean=DELAY_HOLD_S,
              quorum_timeout_s=MATCH_WINDOW_S)
NONE = dict(F.POP, **F.MECH_OFF)                         # arm none: no filler schedule, no bundles and no marks, as in G1
SEG6 = dict(release_every_s=6 * HOUR, release_phase_s=MARK_PHASE_S, release_drain_s=DRAIN_S)          # H5: 0:05, 6:05, 12:05 and 18:05
LONG = dict(offline_mean_s=8 * HOUR)                     # H5: outages of 8 hours on average
NO_MARK = dict(release_every_s=0.0, delay_every_s=0.0)   # the places keep their kinds, so the capacity of a bundle stays
DELAY_ON = dict(delay_share=1.0)
OFF5, OFF20 = G.OFF5, G.OFF20
KS = G.KS
LINKERS = ("observer", "validator", "content_server", "every_link", "second_relay")
# For the estimate of the time left: the seconds one run takes, by cell and crowd. Measured by all --dry on a 4-core cloud machine
SECONDS = {(c, n): s for c, d in dict(
    H1_single={10: 0.4, 30: 0.5, 100: 1.0, 300: 2.7},
    H1_decoys={10: 1.8, 30: 1.3},
    H1_delay={10: 0.4, 30: 1.2, 100: 4.6, 300: 15.7},
    H2_off5_7d={30: 7.6, 100: 19.9, 300: 57.7},
    H2_delay_off5_7d={30: 8.3, 100: 24.3, 300: 73.0},
    H2_delay_off20_7d={30: 7.0, 100: 20.6, 300: 63.5},
    H3_filler={100: 4.1, 300: 14.5},
    H3_control={100: 0.9, 300: 2.3},
    H3_plant_split={100: 4.1},
    H3_plant_size={100: 4.2},
    H3_plant_order={100: 4.3},
    H3_plant_hold={100: 4.0},
    H3_none={10: 0.3, 30: 0.4, 100: 1.6, 300: 18.8},
    H3_no_mark={10: 3.9, 30: 4.2, 100: 9.7, 300: 38.2},
    H4_none_off5_7d={30: 1.2, 100: 3.7, 300: 12.9},
    H4_log_off5_7d={30: 2.6, 100: 9.1, 300: 31.5},
    **{f"H5_{a}_7d": {30: 9.0, 100: 24.6, 300: 73.0} for a in ("now_off5", "seg6_off5", "now_long", "seg6_long")},
    H5_seg6_single={10: 1.9, 30: 3.9, 100: 12.0, 300: 37.9}).items() for n, s in d.items()}


@dataclass
class Cell:
    exp: str
    name: str
    Ns: tuple                                            # numbers of real devices
    runs: int | dict
    kw: dict = field(default_factory=dict)               # options on top of the design
    opts: dict = field(default_factory=dict)             # vantages, Ks, window (s), filler_known, classify, arm
    decoys: bool = False
    note: str = ""
    replaces: str = ""

    @property
    def id(self):
        return f"{self.exp}_{self.name}"

    def runs_at(self, N):
        return self.runs[N] if isinstance(self.runs, dict) else self.runs


WEEK = {30: 100, 100: 100, 300: 30}
_K = dict(vantages=LINKERS, Ks=KS, window=7 * DAY)
_C = dict(vantages=("observer", "validator"))
CELLS = (
    Cell("H1", "single", CROWDS, {10: 400, 30: 400, 100: 1000, 300: 400}, opts=dict(vantages=HS.ALL_V), note="the current design, delay setting off",
         replaces="G7_small, G4_all15_p30"),
    Cell("H1", "decoys", (10, 30), 200, decoys=True, opts=dict(vantages=HS.ALL_V), note="with the 103 system decoys", replaces="G7_small_decoys"),
    Cell("H1", "delay", CROWDS, {10: 100, 30: 100, 100: 100, 300: 30}, kw=DELAY_ON, opts=dict(vantages=("observer",), window=2 * DAY),
         note="delay setting on for every device: the time to publication, 2 days"),
    Cell("H2", "off5_7d", (30, 100, 300), WEEK, kw=OFF5, opts=_K, note="delay setting off, offline 5% of the time, 7 days", replaces="G7_linked_off5_7d"),
    Cell("H2", "delay_off5_7d", (30, 100, 300), WEEK, kw=dict(OFF5, **DELAY_ON), opts=_K, note="delay setting on, offline 5%, 7 days", replaces="G7_delay_off5_7d"),
    Cell("H2", "delay_off20_7d", (30, 100, 300), WEEK, kw=dict(OFF20, **DELAY_ON), opts=_K, note="delay setting on, offline 20%, 7 days", replaces="G7_delay_off20_7d"),
    Cell("H3", "filler", (100, 300), {100: 1000, 300: 400}, opts=dict(_C, classify=""), note="the filler test", replaces="G3_filler, G7_filler"),
    Cell("H3", "control", (100, 300), 200, opts=dict(vantages=HS.ALL_V, filler_known=1.0), note="control: everyone recognizes filler", replaces="G7_control"),
    *(Cell("H3", f"plant_{k}", (100,), n, opts=dict(_C, classify=k), note=f"the filler test, planted mistake: {t}", replaces=f"G3_plant_{k}")
      for k, n, t in (("split", 400, "filler fully recognizable by size"), ("size", 400, "filler sizes from the lower 90% of the range"),
                      ("order", 1000, "real packets first in every bundle"), ("hold", 400, "the first relay holds filler 10 s longer"))),
    Cell("H3", "none", CROWDS, 400, opts=dict(vantages=GS.F1_VANTAGES + ("second_relay",), arm="none"), note="no filler schedule: no bundles, no filler, no marks",
         replaces="G1_none_mixed"),
    Cell("H3", "no_mark", CROWDS, 400, kw=NO_MARK, opts=dict(vantages=HS.ALL_V), note="the current design without the publication mark", replaces="G5_unlinked_no_mark"),
    # H4 was added after the full run of H1 to H3. New cells go at the end, because some seeds depend on a cell's place in this list
    Cell("H4", "none_off5_7d", (30, 100, 300), WEEK, kw=OFF5, opts=dict(vantages=("observer", "validator"), Ks=KS, window=7 * DAY, arm="none", detail=True),
         note="no filler schedule, offline 5% of the time, 7 days"),
    Cell("H4", "log_off5_7d", (30, 100, 300), WEEK, kw=OFF5, opts=dict(vantages=("stored_log",), Ks=KS, window=7 * DAY, detail=True),
         note="the traffic of H2_off5_7d, and an attacker with the validator's stored log"),
    # H5, on the longer run of H2_delay_off5_7d, so the captures are the same in all of them
    *(Cell("H5", f"{a}_{o}_7d", (30, 100, 300), WEEK, kw=dict(OFF5, **m, **f), opts=dict(_K, detail=True, long_run=True), note=f"{t}, offline 5%, outages of {u}, 7 days")
      for o, f, u in (("off5", {}, "2 hours"), ("long", LONG, "8 hours")) for a, m, t in (("now", {}, "the current design"), ("seg6", SEG6, "every photo waits for a 6-hour mark"))),
    Cell("H5", "seg6_single", CROWDS, {10: 100, 30: 100, 100: 100, 300: 30}, kw=SEG6, opts=dict(vantages=HS.ALL_V, window=2 * DAY, long_run=True),
         note="every photo waits for a 6-hour mark, one photo at a time, 2 days"),
)
REG = {c.id: c for c in CELLS}
EXPERIMENTS = ("H1", "H2", "H3")                         # what all runs. H4 and H5 have commands of their own, run_h4.py and run_h5.py


# =========================================================================== seeds and configurations
def eval_seed(N, run_id):
    h = hashlib.sha256(f"{EVAL_TAG}|N={N}|run={run_id}".encode()).digest()
    return int.from_bytes(h[:8], "little") >> 1


def dry_seed(N, run_id):
    return DRY_SEED0 + 1000 * int(N) + int(run_id)


_INFO = {}


def _info(out):
    key = str(out)
    if key not in _INFO:
        p = Path(out) / "run_info.json"
        _INFO[key] = json.loads(p.read_text()) if p.exists() else {}
    return _INFO[key]


def traffic(out, N, run_id):
    return dry_seed(N, run_id) if _info(out).get("seed_set") == SEED_SETS[1] else eval_seed(N, run_id)


def quick(out):
    return bool(_info(out).get("quick_models"))


def config(cid, N):
    """The configuration of one cell with N real devices. The scored window holds 200 captures on average or lasts an hour, as
    in the G series. Around it the traffic runs long enough for a steady state and for every bundle that a record can come from."""
    c = REG[cid]
    kw = dict(NONE) if c.opts.get("arm") == "none" else dict(DESIGN)
    kw.update(c.kw)
    per = CAPTURES_H / HOUR
    probe = P.Config(**kw)
    gaps = 2 * probe.offline_mean_s if probe.offline_share > 0 else 0.0
    daily = DAY + LEAD_S + DRAIN_S if probe.delay_share > 0 else 0.0
    if c.opts.get("long_run"):                                         # H5: the run around the window is that of the delay cells
        gaps, daily = 2 * P.Config().offline_mean_s if probe.offline_share > 0 else 0.0, DAY + LEAD_S + DRAIN_S
    return P.Config(real_rate=N * per, devices=N, decoy_rate=DECOYS * per if c.decoys else 0.0,
                    measure_s=c.opts.get("window") or max(EE.E_PARAMS["window"], P.MIN_REAL_PER_RUN / (N * per)),
                    warmup_len=3 * HOUR + daily + gaps, cooldown_len=3.5 * HOUR + daily + gaps, **kw)


def marked(cfg):
    return cfg.bundle_slots > 0 and HS.marked(cfg)


# =========================================================================== models
MODEL_DEVICES = {False: 240, True: 80}                   # by the delay setting: enough records, and a full queue at the daily mark
MODEL_DEVICES_UNMARKED = 4800                            # see model_config


def model_config(cfg):
    """What the timing models are built under: the cell's holds, schedule and marks, no decoys, no filler (it changes no real
    packet's timing) and devices always on. No delay depends on the number of devices, so the crowds of a cell share a model.

    Without marks the delays are counted from the bundle, and a device sends all its bundles at one offset within the 15 minutes.
    The density of the delay then has a bump wherever a busy model device has its offset, and each bump favors or hides the devices
    of a run at that offset. So those models have many devices, all equally busy, with the same number of captures in all."""
    if not marked(cfg):
        return cfg.with_(devices=MODEL_DEVICES_UNMARKED, real_rate=240 * CAPTURES_H / HOUR, workload="W0", diurnal_amp=0.0, decoy_rate=0.0, offline_share=0.0,
                         bundle_fill=False, measure_s=6 * HOUR, warmup_len=3 * HOUR, cooldown_len=3.5 * HOUR)
    n = MODEL_DEVICES[cfg.delay_share > 0]
    daily = DAY + LEAD_S + DRAIN_S if cfg.delay_share > 0 else cfg.release_every_s + LEAD_S + DRAIN_S if cfg.release_drain_s > 0 else 0.0
    return cfg.with_(devices=n, real_rate=n * CAPTURES_H / HOUR, decoy_rate=0.0, offline_share=0.0, bundle_fill=False,
                     measure_s=HOUR if cfg.delay_share > 0 else 6 * HOUR, warmup_len=3 * HOUR + daily, cooldown_len=3.5 * HOUR + daily)


def _load(out, name, build):
    return F._load_or_build(Path(out), f"h_{name}", build)


def models(out, cid, N):
    """(timing models, bundle weights, extras) of one cell. Extras: what the vantages without marks need."""
    c, cfg = REG[cid], config(cid, N)
    mc, q = model_config(cfg), quick(out)
    n = QUICK["timing"] if q else MODEL_RUNS
    h, sd = F._hash(mc.hash_dict()), MODEL_SEED0 + SLOT["timing"]
    if "stored_log" in c.opts["vantages"]:                             # it sees no packet, so it needs no timing model
        return None, None, _load(out, f"log_{h}_n{n}", lambda: HS.log_lag(mc, [MODEL_SEED0 + LOG_SLOT + k for k in range(n)]))
    if marked(cfg):
        m = _load(out, f"timing_{h}_n{n}", lambda: HS.build_models(mc, sd, n))
        extra = None
    else:
        m = _load(out, f"timing_{h}_n{n}", lambda: AT.build_models(mc, seed0=sd, runs=n))
        r0 = MODEL_SEED0 + SLOT["relay"]
        extra = None
        if "second_relay" in c.opts["vantages"]:
            extra = _load(out, f"relay_{h}_n{n}", lambda: dict(
                sr0=HS.LT.EmpiricalLogPDF(HS.release_to_record(mc, [r0 + k for k in range(n)]), 5.0),
                lag=GS.reg_lag(mc, [r0 + k for k in range(n)]) if "every_link" in c.opts["vantages"] else None))
            m.pdf["sr0"] = extra["sr0"]
    wt = None
    if cfg.offline_share > 0 and cfg.bundle_slots > 0:
        wc = cfg.with_(devices=100, real_rate=100 * CAPTURES_H / HOUR, decoy_rate=0.0, measure_s=DAY, bundle_fill=False)
        wt = _load(out, f"weights_{F._hash(wc.hash_dict())}_n{n}", lambda: HS.bundle_weights(wc, [MODEL_SEED0 + SLOT["weights"] + k for k in range(n)]))
    return m, wt, extra


def filler_model(out, cid, N):
    c, cfg = REG[cid], config(cid, N)
    if "classify" not in c.opts:
        return None
    n, kind = QUICK["filler"] if quick(out) else FILLER_MODEL_RUNS, c.opts["classify"]
    m = models(out, cid, N)[0]
    return _load(out, f"filler_{kind or 'none'}_{F._hash(cfg.hash_dict())}_n{n}",
                 lambda: HC.train(cfg, [MODEL_SEED0 + SLOT["filler"] + k for k in range(n)], m, kind))


# =========================================================================== one run
def rec_name(cid, N):
    return f"h__{cid}__N{N}"


ROLES = dict(credential=(S.CRED3,), content=(S.CA3, S.CB3))


def server_load(run):
    """The packets that reach the credential processors and the content servers, per minute after the daily mark: over all servers
    and over the whole days of the scored window; and the busiest minute of any one server. The daily release shows in the first
    minutes after the mark (of filler too, so with the setting off as well)."""
    cfg, ev = run.cfg, run.events
    first = cfg.delay_phase_s - run.clock0
    first += DAY * math.ceil((cfg.warmup_s - first) / DAY)
    days = int((cfg.warmup_s + cfg.measure_s - first) // DAY)
    if days < 1:
        return None
    out = dict(days=days)
    for role, legs in ROLES.items():
        z = np.nonzero(np.isin(ev["leg"], legs) & (ev["t_arr"] >= first) & (ev["t_arr"] < first + days * DAY))[0]
        k = ((ev["t_arr"][z] - first) / 60.0).astype(np.int64)
        per = np.bincount(ev["dst"][z].astype(np.int64) * days * 1440 + k, minlength=P.N_NODES * days * 1440)
        serves = per.reshape(P.N_NODES, -1).sum(1) > 0                          # the gatekeepers of the run are never C, F or I
        out[role] = dict(profile=np.bincount(k % 1440, minlength=1440), servers=int(serves.sum()), top=int(per.max(initial=0)))
    return out


def score_run(run, c, m, wt, extra, seed, filler=None):
    """The decisions of one run, and the attacker with K linked records where the cell asks for it."""
    o, rng = c.opts, lambda k: np.random.default_rng(seed + [k])
    auc = None
    if filler is not None:
        run = GC.plant(run, o["classify"], rng(4))
    if "stored_log" in o["vantages"]:
        sc = HS.stored_log(run, extra, rng(1))
    elif o.get("arm") == "none" and o.get("Ks"):
        sc = HS.scores_none(run, m, o["vantages"])
    elif marked(run.cfg):
        nodes = [int(x) for x in rng(5).permutation(P.N_NODES)[:3]] if o.get("Ks") else None      # linked records: one relay a draw
        sc = HS.scores(run, m, o["vantages"], o.get("filler_known", 0.0), rng(1), wt, nodes)
    else:
        sc = GS.scores(run, m, tuple(v for v in o["vantages"] if v != "second_relay"), 0.0, rng(1), None, extra["lag"])
        sc["second_relay"] = HS.second_relay_unmarked(run, sc, m)
    if filler is not None:
        views = HC.Views(run, m)
        auc, guess = HC.judge(run, views, filler)
        sc.update({k: v for k, v in HC.named(run, views, guess, m).items() if k != "_ev"})
    if not o.get("Ks"):
        break_ties(sc, rng(6))
    rec = GS.decide(run, sc, rng(2))
    if o.get("Ks"):
        rec["linked"] = HS.linked(run, sc, o["Ks"], rng(3), detail=o.get("detail", False))
    if auc is not None:
        rec["filler"] = auc
    if "_el" in sc:
        rec["trace"] = sc["_el"].quality() if isinstance(sc["_el"], HS.Trace) else G.trace_quality(run, sc["_el"])
    return rec


def break_ties(sc, rng):
    """Break ties anew for every batch. Where devices send the same number of packets for every mark, a vantage has exactly the same
    evidence on all of them. gscore.decide orders ties once for the run, so it would name one device for all of a run's records.
    That is right as often on average, but it makes the intervals much wider."""
    for v, x in sc.items():
        if not v.startswith("_") or v == "_combined_cs":
            sc[v] = (x[0].astype(np.float64) + 1e-7 * rng.random(x[0].shape), x[1])


def work(out, cid, N, run_id):
    c, cfg = REG[cid], config(cid, N)
    md, fm = models(out, cid, N), filler_model(out, cid, N)
    t = time.time()
    run = S.simulate(cfg, traffic(out, N, run_id))
    t_sim = time.time() - t
    t = time.time()
    tr = G.traffic_stats(run)
    tr["waiting"] = 0 if run.bundles is None else int(run.bundles["late"][:cfg.real_devices].sum())     # never sent in a bundle
    tr["lost"] = tr["unpublished"] - tr["waiting"]                                                      # sent, and no record
    rec = dict(run=run_id, cell=cid, N=N, sim_seconds=t_sim, traffic=tr)
    if cfg.bundle_slots > 0 and cfg.measure_s > 2 * DAY:
        rec["load"] = server_load(run)
    if run.queues is not None:
        rec["queues"] = dict(largest=int(run.queues["queue"].max()), batch=int(run.queues["batch"].max()),
                             drain=float((run.queues["last"] - run.queues["mark"]).max()))
    rec.update(score_run(run, c, *md, [PICK_SEED, list(REG).index(cid), int(N), int(run_id)], fm))
    rec["score_seconds"] = time.time() - t
    rec["peak_rss_gb"] = F.peak_rss_gb()
    return rec_name(cid, N), rec


# =========================================================================== running
def select(exps=None, cells=None, Ns=None):
    """The chosen cells. Without a choice of experiments or cells: H1 to H3."""
    exps = exps or (None if cells else EXPERIMENTS)
    return [(c.id, N) for c in CELLS for N in c.Ns if (not exps or c.exp in exps) and (not cells or c.id in cells) and (not Ns or N in Ns)]


def need_gb(cid, N):
    """Memory one run needs, in GB, on the high side. Measured: 9.6 GB for 300 devices over 7 days with the delay setting. It
    grows with the packets of the run."""
    cfg = config(cid, N)
    n = cfg.real_devices + cfg.decoy_sources
    return 0.6 + 10.5 * n / 300 * cfg.horizon_s / DAY / 9.7


def seconds(cid, N):
    """How long one run takes on the machine that SECONDS was measured on; a rough guess for a cell that is not in it."""
    cfg = config(cid, N)
    return SECONDS.get((cid, N), 1.0 + 70.0 * (cfg.real_devices + cfg.decoy_sources) / 300 * cfg.horizon_s / DAY / 9.7)


def job_hash(cid, N):
    return F._hash(dict(job="h", cell=[cid, N, config(cid, N).hash_dict(), REG[cid].opts], slots=SLOT, n=[MODEL_RUNS, FILLER_MODEL_RUNS]))


def prepare(out, sel, runs=None, dry=False, quick_models=False, label=None):
    """Check the folder, and write down what is run in it. Returns {(cell, N): runs}."""
    from . import stronger as ST
    out.mkdir(parents=True, exist_ok=True)
    p = out / "run_info.json"
    info = json.loads(p.read_text()) if p.exists() else {}
    seed_set = SEED_SETS[1] if dry else SEED_SETS[0]
    if info.get("seed_set", seed_set) != seed_set:
        raise SystemExit(f"{out} holds runs on the {info['seed_set']} seeds. Use a new folder.")
    if info and bool(info.get("quick_models")) != bool(quick_models):
        raise SystemExit(f"{out} holds runs made with other model settings. Use a new folder.")
    jobs, n_of = info.setdefault("jobs", {}), {}
    for cid, N in sel:
        key, h = f"{cid}|N{N}", job_hash(cid, N)
        if key in jobs and jobs[key]["hash"] != h:
            raise SystemExit(f"{out} holds runs of {key} made under other settings. Use a new folder.")
        n_of[(cid, N)] = runs(cid, N) if callable(runs) else runs if runs is not None else REG[cid].runs_at(N)
        jobs[key] = dict(hash=h, runs=max(n_of[(cid, N)], jobs.get(key, {}).get("runs", 0)))
    info.update(seed_set=seed_set, quick_models=bool(quick_models))
    if dry or label:
        info["label"] = "dry run" + (f": {label}" if label else "") if dry else label
    info.setdefault("code_commit", ST.git_commit())
    info.setdefault("seeds", dict(traffic=f"{DRY_SEED0} + 1000 N + run id" if dry else f"sha256 of '{EVAL_TAG}|N=<devices>|run=<run id>'",
                                  models={k: MODEL_SEED0 + v for k, v in SLOT.items()}, picks=PICK_SEED, boot=BOOT_SEED))
    info.setdefault("versions", EX.versions())
    p.write_text(json.dumps(info, indent=1))
    _INFO.clear()
    return n_of


def _guard(fn, *a):
    """Run one job in a worker. An error comes back as text, so that it ends its own cell and nothing else."""
    try:
        return True, fn(*a)
    except Exception:
        return False, traceback.format_exc()


def _models_job(out, cid, N):
    t = time.time()
    models(out, cid, N)
    filler_model(out, cid, N)
    return time.time() - t


class Progress:
    """The work of the whole series in seconds on the machine of SECONDS, how much of it is done, and how fast it goes here."""

    def __init__(self, say):
        self.say, self.left, self.did, self.spent, self.last = say, {}, 0.0, 0.0, 0.0

    def eta(self, slots):
        """The time left in seconds. slots: {cell: how many of its runs go side by side}."""
        pace = self.spent / self.did if self.did > 0 else 1.0
        return sum(k * seconds(*x) * pace / slots.get(x, 1) for x, k in self.left.items())


def _hm(s):
    return f"{int(s // 3600)} h {int(s % 3600 // 60):02d} min" if s >= 3600 else f"{s / 60:.0f} min"


def slots_of(sel, workers, memory):
    """How many runs of each cell go side by side: as many as the workers and the memory (GB) allow."""
    return {x: workers if memory is None else max(1, min(workers, int(memory / need_gb(*x)))) for x in sel}


def execute(out, sel, n_of, workers, memory, say, progress):
    """Run every missing run of the cells. The cells go in groups by how many of their runs fit in memory side by side, the small
    ones first. A run that fails ends its cell, and the other cells go on. If a worker is killed, most often for memory, the runs in
    flight are tried again one at a time, and a cell whose run then kills a worker again has failed. Returns {(cell, N): why}."""
    import gzip
    import pickle
    from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
    from concurrent.futures.process import BrokenProcessPool
    from . import runner as RN
    failed, slots = {}, slots_of(sel, workers, memory)
    (out / "raw").mkdir(exist_ok=True)
    done = {x: RN.done_runs(out, rec_name(*x)) for x in sel}
    todo = {x: [k for k in range(n_of[x]) if k not in done[x]] for x in sel}
    progress.left.update({x: len(k) for x, k in todo.items()})

    def store(name, rec, handles):
        if name not in handles:
            handles[name] = gzip.open(RN.raw_path(out, name), "ab")
        pickle.dump(rec, handles[name])
        handles[name].flush()

    def go(queue, nw):
        """Work through a queue of (cell, N, run id). Returns the runs that were in flight when a worker was killed."""
        flying, handles, i = {}, {}, 0
        ex = ProcessPoolExecutor(nw, initializer=RN.lower_priority)
        tick = time.time()
        try:
            while flying or i < len(queue):
                while i < len(queue) and len(flying) < nw:             # none waits in line, so all in flight are running
                    x = queue[i][:2]
                    if x not in failed:
                        flying[ex.submit(_guard, work, str(out), *queue[i])] = queue[i]
                    i += 1
                if not flying:
                    break
                got, _ = wait(flying, return_when=FIRST_COMPLETED)
                for f in got:
                    cid, N, k = job = flying[f]
                    ok, r = f.result()
                    del flying[f]
                    x = (cid, N)
                    if ok:
                        store(*r, handles)
                        if x in progress.left:
                            progress.left[x] -= 1
                        progress.did += seconds(cid, N)
                        progress.spent += r[1]["sim_seconds"] + r[1]["score_seconds"]
                    elif x not in failed:
                        failed[x] = f"run {k}: " + r.strip().splitlines()[-1]
                        progress.left.pop(x, None)
                        say(f"h: FAILED {cid}, {N} devices. The other cells go on.\n{r}")
                if time.time() - tick > 60 or (i >= len(queue) and not flying):
                    tick = time.time()
                    now = sum(progress.left.get(x, 0) for x in {q[:2] for q in queue})
                    say(f"h: {len(queue) - now}/{len(queue)} runs of this group. Whole series: about {_hm(progress.eta(progress.slots))} left")
        except BrokenProcessPool:
            say(f"h: a worker was killed, most often for lack of memory. {len(flying)} runs were in flight")
            return list(flying.values()), list(queue[i:])
        finally:
            for h in handles.values():
                h.close()
            ex.shutdown(wait=False, cancel_futures=True)
        return [], []

    for nw in sorted(set(slots.values()), reverse=True):
        group = [x for x in sel if slots[x] == nw and todo[x]]
        if not group:
            continue
        queue = [(*x, k) for x in group for k in todo[x]]
        say(f"h: {len(group)} cells, {len(queue)} runs, {nw} at a time, up to {max(need_gb(*x) for x in group):.1f} GB each")
        width = nw
        while queue:
            again, queue = go(queue, width)
            for job in again:                                          # one at a time: a run that kills its worker again is the cause
                if job[:2] in failed:
                    continue
                bad, _ = go([job], 1)
                if bad:
                    failed[job[:2]] = f"run {job[2]}: its worker was killed, also when it ran alone (memory?)"
                    progress.left.pop(job[:2], None)
                    say(f"h: FAILED {job[0]}, {job[1]} devices: {failed[job[:2]]}. The other cells go on.")
            width = max(1, width // 2) if again else width
            queue = [q for q in queue if q[:2] not in failed]
    return failed


def build_models(out, sel, workers, memory, say):
    """Every model of the cells, side by side. Cells that share a model build it once. Returns {(cell, N): why} for those that fail."""
    from concurrent.futures import ProcessPoolExecutor
    from . import runner as RN
    failed, seen, first, rest = {}, set(), [], []
    for x in sel:                                                      # one cell for each timing model first, then the others
        key = F._hash(model_config(config(*x)).hash_dict())
        (rest if key in seen else first).append(x)
        seen.add(key)
    nw = max(1, min(workers, len(sel), int(memory / 3) if memory else workers))
    t = time.time()
    for part in (first, rest):
        if not part:
            continue
        with ProcessPoolExecutor(nw, initializer=RN.lower_priority) as ex:
            for x, (ok, r) in zip(part, ex.map(_guard, [_models_job] * len(part), [str(out)] * len(part), *zip(*part))):
                if not ok:
                    failed[x] = "models: " + r.strip().splitlines()[-1]
                    say(f"h: FAILED, the models of {x[0]}, {x[1]} devices. The other cells go on.\n{r}")
    say(f"h: models ready after {_hm(time.time() - t)}")
    return failed


def memory_gb(memory):
    if memory is not None:
        return memory
    total = G.machine_gb()
    return 0.8 * total if total else None


def add_time(out, **kw):
    p = Path(out) / "run_info.json"
    info = json.loads(p.read_text())
    el = info.setdefault("elapsed_min", {})
    for k, v in kw.items():
        el[k] = el.get(k, 0.0) + v / 60
    p.write_text(json.dumps(info, indent=1))
    _INFO.clear()


def run(out, exps=None, cells=None, Ns=None, runs=None, workers="auto", label=None, dry=False, quick_models=False, tables=True, memory=None, say=None, progress=None):
    """Run the chosen cells and write the tables. Returns {(cell, N): why} for the cells that failed."""
    from . import runner as RN
    out, sel, say = Path(out), select(exps, cells, Ns), say or (lambda x: print(x, flush=True))
    if not sel:
        raise SystemExit("no cell selected")
    n_of = prepare(out, sel, runs, dry, quick_models, label)
    nw, gb = RN.resolve_workers(workers), memory_gb(memory)
    t0 = time.time()
    failed = build_models(out, sel, nw, gb, say)
    t1 = time.time()
    progress = progress or Progress(say)
    progress.slots = {**getattr(progress, "slots", {}), **slots_of(sel, nw, gb)}
    failed.update(execute(out, [x for x in sel if x not in failed], n_of, nw, gb, say, progress))
    add_time(out, models=t1 - t0, runs=time.time() - t1)
    if tables:
        write_tables(out)
    return failed


# =========================================================================== the one command
PREDICTIONS = ROOT / "PREDICTIONS_H.md"


def committed(path=None):
    """None if the file is there and committed as it is; otherwise what is wrong, in one sentence."""
    path = Path(path or PREDICTIONS)
    if not path.exists():
        return f"{path.name} is missing"

    def git(*a):
        return subprocess.run(["git", *a, "--", path.name], cwd=path.parent, capture_output=True, text=True)
    try:
        if git("ls-files", "--error-unmatch").returncode != 0:
            return f"{path.name} is not committed"
        r = git("status", "--porcelain")
    except OSError as e:
        return f"git did not run ({e}), so it cannot be checked that {path.name} is committed"
    if r.returncode != 0:
        return f"git cannot check {path.name}: {r.stderr.strip()}"
    return f"{path.name} has changes that are not committed" if r.stdout.strip() else None


DRY_RUNS = 2


def dry_runs(cid, N):
    """Runs of one cell in all --dry: enough to time it."""
    return 1 if config(cid, N).measure_s > 2 * DAY else DRY_RUNS


def all_(out, dry=False, workers="auto", memory=None, runs=None, quick_models=False):
    """H1, H2 and H3 back to back, the tables, and the predictions judged. Returns the number of cells that failed."""
    from . import runner as RN
    out = Path(out)
    if not dry:
        why = committed()
        if why:
            raise SystemExit(f"Not started: {why}. The predictions are committed before the run.")
    else:
        out = out.with_name(out.name + "_dry_run")
    out.mkdir(parents=True, exist_ok=True)
    log = out / "run_log.txt"

    def say(x):
        print(x, flush=True)
        with open(log, "a", encoding="utf-8") as f:
            f.write(x + "\n")
    t0 = time.time()
    n_of = runs if runs is not None else dry_runs if dry else None
    nw, gb = RN.resolve_workers(workers), memory_gb(memory)
    say(f"h: {time.strftime('%Y-%m-%d %H:%M')}. {'Dry run' if dry else 'Full run'} of the H series in {out}, {nw} workers" + (f", {gb:.0f} GB" if gb else ""))
    progress = Progress(say)
    for cid, N in select():                                            # the whole series, for the time left
        n = n_of(cid, N) if callable(n_of) else n_of or REG[cid].runs_at(N)
        progress.left[(cid, N)] = len(set(range(n)) - RN.done_runs(out, rec_name(cid, N)))
    progress.slots = slots_of(select(), nw, gb)
    failed = {}
    for e in EXPERIMENTS:
        t = time.time()
        say(f"h: {e} starts")
        try:
            failed.update(run(out, [e], runs=n_of, workers=workers, dry=dry, quick_models=quick_models, label=None if dry else "H series, full run", tables=False, memory=memory,
                              say=say, progress=progress))
        except Exception:                                              # not a cell: the experiment itself. The next one still runs
            failed[(e, "all")] = traceback.format_exc().strip().splitlines()[-1]
            say(f"h: FAILED {e}\n{traceback.format_exc()}")
        say(f"h: {e} ends after {_hm(time.time() - t)}")
    for what, fn in (("tables", lambda: write_tables(out)), ("judge_h.py", lambda: judge(out, say, dry)), *((("the estimate", lambda: estimate(out, say, workers, memory)),) if dry else ())):
        try:
            fn()
            say(f"h: {what} done")
        except Exception:
            failed[(what, "-")] = traceback.format_exc().strip().splitlines()[-1]
            say(f"h: FAILED {what}\n{traceback.format_exc()}")
    say(f"h: finished after {_hm(time.time() - t0)}")
    if failed:
        say("h: these failed. The same command tries them again:")
        for (a, b), why in failed.items():
            say(f"h:   {a}, {b}: {why}")
    else:
        say("h: nothing failed")
    return len(failed)


def judge(out, say=print, dry=False):
    r = subprocess.run([sys.executable, str(ROOT / "judge_h.py"), str(Path(out).resolve())], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip())
    if dry:
        say("h: judge_h.py reads the tables. With one or two runs a cell its verdicts mean nothing, so they are not shown")
        return
    (Path(out) / "judge_h.txt").write_text(r.stdout, encoding="utf-8")
    say("\n".join(x for x in r.stdout.splitlines() if x[:1].strip()))


def estimate(out, say=print, workers="auto", memory=None):
    """From the runs of a dry run: the time, memory and disk of the full run, per cell and in all. Written to estimate.md."""
    from . import runner as RN
    out = Path(out)
    nw, gb = RN.resolve_workers(workers), memory_gb(memory)
    slots, L, tot, disk, peak = slots_of(select(), nw, gb), [], 0.0, 0.0, 0.0
    work_s = 0.0
    for cid, N in select():
        recs = RN.load(out, rec_name(cid, N))
        if not recs:
            continue
        s, n = float(np.mean([r["sim_seconds"] + r["score_seconds"] for r in recs])), REG[cid].runs_at(N)
        mb = RN.raw_path(out, rec_name(cid, N)).stat().st_size / len(recs) / 1e6
        g = float(np.nanmax([r["peak_rss_gb"] for r in recs]))
        L.append(f"| `{cid}` | {N} | {n} | {s:.1f} | {g:.1f} | {slots[(cid, N)]} | {n * s / slots[(cid, N)] / 60:.0f} | {n * mb:.0f} |")
        tot, work_s, disk, peak = tot + n * s / slots[(cid, N)], work_s + n * s, disk + n * mb, max(peak, g)
    models_min = json.loads((out / "run_info.json").read_text()).get("elapsed_min", {}).get("models", 0.0)
    md = sum(f.stat().st_size for f in (out / "models").glob("*")) / 1e6
    head = ["# What the full H run needs, from a dry run", "",
            f"This machine: {os.cpu_count()} processors, {nw} workers" + (f", {gb:.0f} GB for the runs" if gb else "") + ". The seeds are dry-run seeds. No rate here is a result.", "",
            f"- **Time:** about {_hm(tot + 60 * models_min)}. {_hm(work_s)} of work for one worker, and {models_min:.0f} minutes for the models.",
            f"- **Memory:** {peak:.1f} GB for the largest run.", f"- **Disk:** about {(disk + md) / 1000:.1f} GB, of which the models are {md:.0f} MB. The tables add a few MB.", "",
            "| Cell | Devices | Runs | Seconds a run | Peak GB | At a time | Minutes | Disk, MB |", "|---|---|---|---|---|---|---|---|"]
    (out / "estimate.md").write_text("\n".join(head + L) + "\n", encoding="utf-8")
    say("\n".join(head[4:7]))


# =========================================================================== confidence: can an attacker tell which guesses are right?
def guesses(d, v):
    """One vantage of one run: (confidence, guesses, right ones), one row per group of guesses that share a confidence. A guess is
    one record at one compromised node. As in check_conf.py."""
    x, dev, batch = d["v"][v], d["dev"], d["batch"].astype(np.int64)
    if v == "content_server":
        return np.c_[x["conf"], np.ones(x["pick"].size), x["pick"] == dev[x["row"]]]
    B, rows, cs = d["us"].size, [], x.get("cs")
    for z in range(x["pick"].shape[0]):
        own = np.zeros(dev.size, bool)
        if cs is not None:
            m = cs["node"] == x["node"][z]
            own[cs["row"][m]] = True
            rows.append(np.c_[cs["conf"][m], np.ones(m.sum()), cs["pick"][m] == dev[cs["row"][m]]])
        b = batch[~own]
        rows.append(np.c_[x["conf"][z], np.bincount(b, minlength=B), np.bincount(b, weights=x["pick"][z][b] == dev[~own], minlength=B)])
    a = np.concatenate(rows)
    return a[a[:, 1] > 0]


def confidence(a):
    """Rank the guesses from the most confident down. group: the largest group from the top that is right more than half the time.
    auc: the area under the ROC curve, right against wrong guesses."""
    o = np.argsort(-a[:, 0], kind="stable")
    c, n, h = a[o].T
    end = np.r_[np.nonzero(np.diff(c))[0], c.size - 1]
    N_, H_ = np.cumsum(n)[end], np.cumsum(h)[end]
    over = np.nonzero(H_ > 0.5 * N_)[0]
    r, w = np.diff(np.r_[0, H_]), np.diff(np.r_[0, N_ - H_])
    return dict(guesses=int(N_[-1]), auc=float((w * (np.cumsum(r) - 0.5 * r)).sum() / max(r.sum() * w.sum(), 1)), top=float(c[0]),
                half=int(N_[over[-1]]) if over.size else 0, sure=int(n[c >= 0.2].sum()), sure_right=int(h[c >= 0.2].sum()))


# =========================================================================== tables
MISSED = (("never missed", lambda m: m <= 0.0),) + G.MISSED


def verdict_rows(recs, base, seed, guess, rate):
    nr = recs[0]["traffic"]["captures"].size
    pairs = [np.bincount(np.unique(np.stack([r["dev"], r["batch"]], 1), axis=0)[:, 0].astype(np.int64), minlength=nr)[:nr] for r in recs]
    for iv, v in enumerate(recs[0]["v"]):
        T = [GS.tally(r, v) for r in recs]
        for ig, (g, sel) in enumerate(G.GROUPS):
            m = [sel(x) for x in rate]
            rec_, caught, named_, hit = ([t[k][:nr][q].sum() for t, q in zip(T, m)] for k in range(4))
            x, y = G._ratio(caught, rec_, seed + [iv, ig, 0]), G._ratio(hit, named_, seed + [iv, ig, 1])
            word, top = G.verdict(x[1], x[2], int(sum(p[q].sum() for p, q in zip(pairs, m))), guess)
            yield dict(base, kind="rate", vantage=v, group=g, devices=int(sum(q.sum() for q in m)), records=int(sum(rec_)), caught=x[0], caught_lo=x[1],
                       caught_hi=x[2], right=y[0], right_lo=y[1], right_hi=y[2], guess=guess, verdict=word, bar_hi=top, limit=G.PASS_FACTOR * guess)
        yield dict(base, kind="conf", vantage=v, **confidence(np.concatenate([guesses(r, v) for r in recs])))


def linked_rows(recs, base, seed, guess, rate, delay):
    missed = [r["traffic"].get("missed") for r in recs]
    by = [(g, sel, rate) for g, sel in G.GROUPS] + ([(g, sel, missed) for g, sel in MISSED] if missed[0] is not None else [])
    for iv, v in enumerate(recs[0]["linked"]):
        for K in recs[0]["linked"][v]:
            for ig, (g, sel, by_) in enumerate(by):
                num, den, dev = [], [], 0
                for r, x in zip(recs, by_):
                    d, h = r["linked"][v][K][2:4]
                    q = sel(x)[d]
                    num.append(h[q].sum())
                    den.append(q.sum())
                    dev += np.unique(d[q]).size
                x = G._ratio(num, den, seed + [50 + iv, ig, K])
                word, top = G.link_verdict(x[1], x[2], dev)
                yield dict(base, kind="linked", vantage=v, K=K, group=g, decisions=int(sum(den)), devices=int(dev), caught=x[0], caught_lo=x[1], caught_hi=x[2],
                           guess=guess, verdict=word if delay else None, bar_hi=top, limit=G.LINK_LIMIT if delay else None)


def time_rows(recs, base, rate):
    """Capture to publication, over the records that published. waiting: captures of the scored window that no bundle had carried
    by the end of the run, long after it. lost: captures that left and made no record."""
    for g, sel in G.GROUPS:
        m = [sel(x) for x in rate]
        dh = float(sum(q.sum() * r["traffic"]["hours"] for r, q in zip(recs, m)))
        if dh <= 0:
            continue
        lat = np.concatenate([(r["us"][r["batch"]] - r["t0"])[q[r["dev"]]] for r, q in zip(recs, m)]) / 60
        t = lambda k: float(sum(r["traffic"][k][q].sum() for r, q in zip(recs, m)))                          # noqa: E731, B023
        n = max(t("records"), 1e-9)
        z = lat if lat.size else np.array([math.nan])
        yield dict(base, kind="cost", group=g, devices=int(sum(q.sum() for q in m)), captures_h=t("captures") / dh, publish_min=float(z.mean()),
                   publish_median=float(np.median(z)), publish_p95=float(np.percentile(z, 95)), publish_max=float(z.max()), wait_min=t("wait_s") / n / 60,
                   queued=t("queued") / n, mb_day=24 * t("bytes") / dh / 1e6, packets_day=24 * t("packets") / dh, checks_day=24 * t("checks") / dh,
                   gk_day=24 * t("gk_checks") / dh)


NORMAL_AFTER = 120                                       # minutes after the daily mark from which the traffic is the normal one again


def load_rows(recs, base):
    """The packets that reach the credential and content servers around the daily mark, against the normal rate: the mean over the
    minutes from NORMAL_AFTER to the next daily mark."""
    L = [r["load"] for r in recs if r.get("load")]
    for role in ROLES if L else ():
        per = sum(x[role]["profile"] for x in L) / sum(x["days"] * x[role]["servers"] for x in L)            # packets a minute at one server
        normal = float(per[NORMAL_AFTER:].mean())
        hour = per[:NORMAL_AFTER]
        yield dict(base, kind="load", role=role, normal=normal, peak=float(hour.max()), peak_minute=int(hour.argmax()), times=float(hour.max() / normal),
                   release_times=float(per[:int(DRAIN_S // 60)].mean() / normal), ordinary_times=float(per[NORMAL_AFTER:].max() / normal),
                   worst=int(max(x[role]["top"] for x in L)), worst_times=float(max(x[role]["top"] for x in L) / normal))


def cell_rows(recs, cid, N):
    """The table rows of one cell at one crowd from its per-run records."""
    c, cfg = REG[cid], config(cid, N)
    n_id = recs[0]["ids"].size
    base = dict(cell=cid, exp=c.exp, N=N, runs=len(recs))
    rate = [r["traffic"]["captures"] / r["traffic"]["hours"] for r in recs]
    seed = [BOOT_SEED, list(REG).index(cid), int(N)]
    rows = list(verdict_rows(recs, base, seed, 1.0 / n_id, rate))
    for ip, p in enumerate(recs[0].get("filler", {})):
        for il, level in enumerate(recs[0]["filler"][p]):
            x = G._ratio(*zip(*(r["filler"][p][level] for r in recs)), seed + [90 + ip, il])
            rows.append(dict(base, kind="filler", party=p, level=level, auc=x[0], auc_lo=x[1], auc_hi=x[2]))
    if "linked" in recs[0]:
        rows += linked_rows(recs, base, seed, 1.0 / n_id, rate, cfg.delay_share > 0)
    rows += time_rows(recs, base, rate)
    rows += load_rows(recs, base)
    tr = [r["trace"] for r in recs if r.get("trace") is not None]
    q = [r["queues"] for r in recs if r.get("queues")]
    miss = [r["traffic"]["missed"] for r in recs if "missed" in r["traffic"]]
    share = {k: float(np.mean(sel(np.concatenate(miss)))) for k, sel in MISSED} if miss else None
    full = 24 * places_h(cfg) if cfg.bundle_slots > 0 else math.inf
    rows.append(dict(base, kind="run", identities=int(n_id), real_devices=int(recs[0]["traffic"]["captures"].size), sim_s=float(np.mean([r["sim_seconds"] for r in recs])),
                     score_s=float(np.mean([r["score_seconds"] for r in recs])), peak_gb=float(np.nanmax([r["peak_rss_gb"] for r in recs])),
                     records=int(sum(r["dev"].size for r in recs)), lost=int(sum(r["traffic"]["lost"] for r in recs)), waiting=int(sum(r["traffic"]["waiting"] for r in recs)),
                     after_end=int(sum(r["traffic"]["after_end"] for r in recs)), over_capacity=float(np.mean(24 * np.concatenate(rate) > full)), capacity_day=full,
                     trace=float(np.mean(tr)) if tr else math.nan, missed_share=share, queue=max((x["largest"] for x in q), default=None),
                     batch=max((x["batch"] for x in q), default=None), drain_min=max((x["drain"] for x in q), default=math.nan) / 60 if q else None))
    return rows


def places_h(cfg):
    """How many captures an hour a device can send."""
    return (HS.places(cfg) if cfg.mark_all else cfg.bundle_slots) * HOUR / cfg.bundle_s


def _rows_job(a):
    out, cid, N = a
    from . import runner as RN
    recs = sorted(RN.load(out, rec_name(cid, N)), key=lambda r: r["run"])
    return cell_rows(recs, cid, N) if recs else []


def _clean(x):
    if isinstance(x, dict):
        return {k: _clean(v) for k, v in x.items()}
    return None if isinstance(x, float) and not math.isfinite(x) else x


def write_tables(out, workers=4):
    """tables/h.json and tables/h.md."""
    from concurrent.futures import ProcessPoolExecutor
    out = Path(out)
    todo = [(out, cid, N) for cid, N in select() if (out / "raw" / f"{rec_name(cid, N)}.pkl.gz").exists()]
    with ProcessPoolExecutor(max(1, min(workers, len(todo)))) as ex:
        rows = [r for x in ex.map(_rows_job, todo) for r in x]
    d = out / "tables"
    d.mkdir(exist_ok=True)
    (d / "h.json").write_text(json.dumps([_clean(r) for r in rows], indent=1), encoding="utf-8")
    (d / "h.md").write_text(render(rows, json.loads((out / "run_info.json").read_text())), encoding="utf-8")
    return rows


V_LABEL = dict(G.V_LABEL, first_hop="First relay", second_relay="Second relay, reads the marks", cred_processor="C", combined="One node, every role",
               content_server="Content channel server")
_p = G._p


def _ci(r, k="caught"):
    return _p(r[k], r[f"{k}_lo"], r[f"{k}_hi"])


def render(rows, info):
    L = ["# H series tables", "", f"Seeds: {info.get('seed_set')}. {info.get('label', '')}".rstrip(), "",
         "Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are "
         "95%, from resampling runs. The groups are by captures an hour, at the cut points of the G series: 20.1 for the top 1% and 10.3 for the top 5%.", ""]
    for cid, N in dict.fromkeys((r["cell"], r["N"]) for r in rows):
        X = [r for r in rows if r["cell"] == cid and r["N"] == N]
        i = next(r for r in X if r["kind"] == "run")
        of = lambda k: [r for r in X if r["kind"] == k]                                                      # noqa: E731, B023
        L += [f"## {cid}, {N} devices", "", f"{REG[cid].note}. {i['identities'] - i['real_devices']} system decoys, {i['runs']} runs, {i['records']:,} records. A plain guess: "
              f"{_p(1 / i['identities'])}. Pass bar for the top 1%: {_p(G.PASS_FACTOR / i['identities'])}.", ""]
        q, cf = {(r["vantage"], r["group"]): r for r in of("rate")}, {r["vantage"]: r for r in of("conf")}
        L += ["| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |", "|---|---|---|---|---|---|---|"]
        L += [f"| {V_LABEL.get(v, v)} | {q[(v, 'top 1%')]['verdict']} | " + " | ".join(_ci(q[(v, g)]) for g in ("top 1%", "top 5%", "other 95%", "all")) + f" | {_ci(q[(v, 'all')], 'right')} |" for v in cf]
        L += ["", "| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |", "|---|---|---|---|---|---|"]
        L += [f"| {V_LABEL.get(v, v)} | {r['guesses']:,} | {r['auc']:.3f} | {r['top']:.3f} | {r['sure']:,} ({r['sure_right']:,}) | {r['half']:,} ({_p(r['half'] / max(r['guesses'], 1))}) |" for v, r in cf.items()]
        L.append("")
        A = {(r["party"], r["level"]): r for r in of("filler")}
        if A:
            au = lambda r: "-" if r is None else f"{r['auc']:.4f} [{r['auc_lo']:.4f}, {r['auc_hi']:.4f}]"      # noqa: E731
            L += ["Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.", "",
                  "| Party | Is this packet real? Among packets with the same kind of mark | The same, among all packets, for a party that reads marks | Does this bundle hold a capture? |", "|---|---|---|---|"]
            L += [f"| {G.P_LABEL[p]} | {au(A.get((p, 'packet')))} | {au(A.get((p, 'packet_all')))} | {au(A.get((p, 'bundle')))} |" for p in dict.fromkeys(k[0] for k in A)] + [""]
        K = of("linked")
        for g in dict.fromkeys(r["group"] for r in K):
            z = {(r["vantage"], r["K"]): r for r in K if r["group"] == g}
            n = max(r["devices"] for r in z.values())
            L += [f"Records known to share a device. Devices: {g}, {n:,} of them." + (f" The limit is {_p(G.LINK_LIMIT)}." if K[0]["limit"] else ""), "",
                  "| Vantage | " + " | ".join(f"K = {k}" for k in KS) + " |", "|---" * (len(KS) + 1) + "|"]
            L += [f"| {V_LABEL.get(v, v)} | " + " | ".join(_ci(z[(v, k)]) for k in KS) + " |" for v in dict.fromkeys(k[0] for k in z)] + [""]
        L += ["| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |",
              "|---|---|---|---|---|---|---|---|"]
        L += [f"| {r['group']} | {r['devices']} | {r['captures_h']:.2f} | {r['mb_day']:.2f} | {r['checks_day']:.0f} | {r['publish_min']:.0f} / {r['publish_median']:.0f} / {r['publish_p95']:.0f} / "
              f"{r['publish_max']:.0f} | {r['wait_min']:.0f} | {_p(r['queued'])} |" for r in of("cost")] + [""]
        if of("load"):
            L += ["Packets that reach one server, a minute, after the daily mark.", "", "| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | "
                  "Highest minute outside it, times normal | Busiest minute at any one server, times normal |", "|---|---|---|---|---|---|---|---|"]
            L += [f"| {r['role']} | {r['normal']:.1f} | {r['peak']:.1f} | {r['times']:.1f} | {r['peak_minute']} | {r['release_times']:.1f} | {r['ordinary_times']:.1f} | {r['worst_times']:.1f} |" for r in of("load")] + [""]
        if i["missed_share"]:
            L += ["Devices by the share of bundles missed: " + ", ".join(f"{k} {_p(v)}" for k, v in i["missed_share"].items()) + ".", ""]
        if i["queue"]:
            L += [f"Largest queue at a second relay at the daily mark: {i['queue']:,} packets, released in batches of up to {i['batch']}, the last one {i['drain_min']:.0f} minutes after the mark.", ""]
        L += [f"Captures that left and made no record: {i['lost']}. Captures that no bundle had carried by the end of the run: {i['waiting']:,}"
              + (f" ({_p(i['waiting'] / max(i['waiting'] + i['records'], 1))})." if i["waiting"] else ".")
              + (f" Devices that take more than the {i['capacity_day']:.0f} captures a day they can send: {_p(i['over_capacity'])}." if math.isfinite(i["capacity_day"]) else "")
              + (f" Every-link observer, correlation with the true captures per bundle: {i['trace']:.2f}." if math.isfinite(i["trace"]) else ""), "",
              f"Per run: {i['sim_s']:.1f} s to simulate, {i['score_s']:.1f} s to score, {i['peak_gb']:.2f} GB peak.", ""]
    return "\n".join(L)


def _list():
    L = ["| Cell | Devices | Runs | What it is | Replaces |", "|---|---|---|---|---|"]
    L += [f"| `{c.id}` | {', '.join(str(N) for N in c.Ns)} | {', '.join(str(c.runs_at(N)) for N in c.Ns) if isinstance(c.runs, dict) else c.runs} | {c.note} | {c.replaces or '-'} |" for c in CELLS]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m sna.h")
    ap.add_argument("command", choices=["all", "list", "run", "tables"])
    ap.add_argument("--out")
    ap.add_argument("--exp", nargs="+", choices=(*EXPERIMENTS, "H4", "H5"))
    ap.add_argument("--cells", nargs="+", choices=list(REG))
    ap.add_argument("--N", type=int, nargs="+", help="numbers of real devices")
    ap.add_argument("--runs", type=int, default=None, help="runs per cell (default: the cell's own number)")
    ap.add_argument("--workers", default="auto", help="default: half of the processors")
    ap.add_argument("--memory", type=float, default=None, help="GB the workers may use together (default: 80%% of the machine's)")
    ap.add_argument("--label", default=None)
    ap.add_argument("--dry", action="store_true", help="on dry-run seeds. With all: a few runs of every cell, and what the full run needs")
    ap.add_argument("--quick-models", action="store_true", help="models on fewer model runs (smoke runs only)")
    ap.add_argument("--no-tables", action="store_true")
    a = ap.parse_args(argv)
    if a.command == "list":
        print(_list())
        return 0
    if not a.out:
        ap.error("--out is needed")
    if a.command == "tables":
        write_tables(a.out)
        return 0
    if a.command == "all":
        if a.exp or a.cells or a.N or (a.runs and not a.dry) or (a.quick_models and not a.dry):
            ap.error("all runs the whole series as planned. Use run to choose cells, crowds or numbers of runs")
        return 1 if all_(a.out, a.dry, a.workers, a.memory, a.runs, a.quick_models) else 0
    failed = run(a.out, a.exp, a.cells, a.N, a.runs, a.workers, a.label, a.dry, a.quick_models, not a.no_tables, a.memory)
    for (c, n), why in failed.items():
        print(f"h: failed: {c}, {n} devices: {why}")
    return 1 if failed else 0


if __name__ == "__main__":
    for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(_v, "1")
    from sna import h as _module                         # run as sna.h, so pickled objects load under one module name
    sys.exit(_module.main())
