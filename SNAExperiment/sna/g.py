"""The G series (GPLAN.md): the cell registry, the workers, the seeds and the tables.

The mechanism under test is the fixed bundle. Every device sends 60 packets (20 submissions of 3 packets) every 30 minutes
from a random offset of its own. Captures wait for the next bundle, first in, first out. The empty places are filler, which
runs the whole path to C, F and I, is checked by the validator, and is then dropped by C. The second relays hold content
packets, and C holds after the verdict, to one mark an hour (MARK). The device's own holds, the partial packets and rule 1
are off. The hourly registry batch stays. There are no system decoys by default.

Arms. bundle: G_DEFAULT. fmech: the F mechanism (partials, rule 1, hourly batch). none: no mechanism. Every arm of a cell at
one R runs on the same seeds and the same windows, so real devices take the same captures in each.

R. As in the F series: a real rate of R / D, so 10, 31, 103 and 308 real devices at R = 10, 30, 100 and 300. The cells with
system decoys add 103 decoy identities.

What each run stores (H8). Per scored record its true device, publication time, capture time and departure; per vantage the
identity named for every batch and compromised node, with the share of the posterior it held. Every table is built from
these, so any later question about who was named when can be answered without a new run.

Rates. Caught: the share of a device's records that are attributed to it. Right: of the records attributed to a device,
the share that are its own. Both are given for all devices, the top 1%, the top 5% and the other 95% by captures an hour
(the cut points of the F1 groups, sna/fgroups.py), beside a plain guess (one over the identities present).

Seeds (H9). Evaluation: the first 8 bytes of SHA-256 of 'sna-g|R=<R>|run=<run id>', shifted right one bit. Models:
MODEL_SEED0 onward. Dry runs: DRY_SEED0 + 1000 R + run id. None is used by any C, E or F run or model."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import time
from dataclasses import dataclass, field, replace
from pathlib import Path

import numpy as np

from . import attacks as AT
from . import eexp as EE
from . import experiment as EX
from . import f as F
from . import gclass as GC
from . import gscore as GS
from . import params as P
from . import sim as S

EVAL_TAG = "sna-g"
MODEL_SEED0 = 2_200_000_000
DRY_SEED0 = 2_250_000_000
SLOT = dict(timing=0, reg_lag=100_000, weights=200_000, filler=300_000)
PICK_SEED, BOOT_SEED = 22_000_000, 22_100_000
SEED_SETS = F.SEED_SETS
D = F.D
RUNS = 200
TOP1, TOP5 = 20.058881242808678, 10.257382453708983      # captures an hour: the F1 groups' cut points at R = 100
QUICK = dict(timing=2, reg_lag=1, weights=2, filler=2)
MODEL_N = dict(reg_lag=3, weights=20, filler=8)
RELAY_TIMING = 80          # model runs behind the timing models under relay_release: its delays lie on narrower peaks (tests/test_g8.py)
# The pass bar (GPLAN.md): one limit for every attacker, on the records of the top 1% of devices: this many times a plain
# guess. Pass: the whole interval is below it. Fail: the whole interval is above it. Otherwise undecided: more runs.
PASS_FACTOR = 5.0
# The limit for records known to share a device (GPLAN.md), with the delay setting on: up to 50 of them name the device at most
# 1 time in 10. The hourly default is reported without a limit.
LINK_LIMIT = 0.10

# --------------------------------------------------------------------------- the G defaults
# The hourly mark: the second relays hold content, and C the verdict, to 35 minutes past the hour. The device writes in the
# first mark at least 15 minutes ahead, which leaves time for the verdict; 25 minutes are left to reach the next batch.
MARK = dict(release_every_s=3600.0, release_phase_s=2100.0, release_lead_s=900.0)
NO_MARK = dict(release_every_s=0.0)
BUNDLE = dict(F.MECH_OFF, reg_post_s=3600.0, post_phase_zero=True, bundle_slots=20, bundle_s=1800.0, dev_cred_mean=0.0,
              dev_content_mean=0.0, dev_content_i_mean=-1.0, **MARK)
G_DEFAULT = dict(F.POP, **BUNDLE)
ARMS = dict(bundle=BUNDLE, fmech=F.MECH, none=F.MECH_OFF)
POPS = dict(mixed=F.POP, w0=F.W0_LAW)
def schedule(minutes, submissions=20, whole=True):
    """A bundle of this many submissions every so many minutes. whole: the marks and the registry batches come as often as
    the bundles, each mark 25 minutes before a batch as in MARK. With 15 minutes there is also a batch 10 minutes after each
    mark, and the records that are ready by then publish in it. Otherwise both stay hourly."""
    s = 60.0 * minutes
    kw = dict(bundle_slots=submissions, bundle_s=s)
    if whole:
        kw.update(reg_post_s=s, release_every_s=s, release_phase_s=(-1500.0) % s)
    return kw


UNLINKED = dict(filler_linked=False)
DELAY = dict(delay_share=1.0, delay_every_s=12 * 3600.0)               # on the same clock: 35 minutes past the hour
ALL_V = GS.F1_VANTAGES + ("every_link",)
KS = (1, 2, 5, 10, 20, 50)
DAY = 86400.0


@dataclass
class Cell:
    exp: str
    name: str
    Rs: tuple
    arm: str = "bundle"
    pop: str = "mixed"
    decoys: bool = False                       # system decoys (103 identities)
    kw: dict = field(default_factory=dict)     # options on top of the arm and the population
    opts: dict = field(default_factory=dict)   # vantages, filler_known, Ks, window (s)
    runs: int | dict = RUNS                    # per R where it is a dict
    note: str = ""

    @property
    def id(self):
        return f"{self.exp}_{self.name}"

    def runs_at(self, R):
        return self.runs[R] if isinstance(self.runs, dict) else self.runs


G1_R = (10, 30, 100, 300)
_L = dict(vantages=("observer", "validator", "content_server"), Ks=KS)


def _g2(name, days, note, **kw):
    return Cell("G2", f"{name}_{days}d", (30, 100, 300), kw=kw, opts=dict(_L, window=days * DAY),
                runs=100 if days == 1 else 30,
                note=f"{note}, {days} day{'s' if days > 1 else ''}")


G4_RUNS = {100: 1000, 300: 400}
OFF5, OFF20 = dict(offline_share=0.05), dict(offline_share=0.20)
CELLS = (
    # G1: every vantage, one record at a time
    # (every_link in the bundle arms only: without the bundle the outside observer already does as well, and it is costly)
    *(Cell("G1", f"{arm}_{pop}" + ("_decoys" if dec else ""), G1_R, arm, pop, dec, runs=400,
           opts=dict(vantages=ALL_V if arm == "bundle" else GS.F1_VANTAGES),
           note=f"{arm}, {pop} population, {'with' if dec else 'no'} system decoys")
      for arm in ARMS for pop in POPS for dec in (False, True)),
    Cell("G1", "control", G1_R, runs=400, opts=dict(vantages=ALL_V, filler_known=1.0), note="positive control: everyone recognizes filler"),
    Cell("G1", "no_mark", G1_R, runs=400, kw=NO_MARK, opts=dict(vantages=ALL_V), note="bundle without the hourly mark"),
    # G2: K records known to share a device, over days
    *(_g2(n, d, note, **kw) for d in (1, 7) for n, note, kw in (
        ("on", "always on", {}), ("off5", "offline 5% of the time", OFF5), ("off20", "offline 20% of the time", OFF20),
        ("off5_all15", "offline 5%, bundles, marks and batches every 15 minutes", dict(OFF5, **schedule(15))),
        ("off5_all30", "offline 5%, bundles, marks and batches every 30 minutes", dict(OFF5, **schedule(30))),
        ("off5_no_mark", "offline 5%, without the hourly mark", dict(OFF5, **NO_MARK)),
        ("off5_delay", "offline 5%, delay setting on", dict(OFF5, **DELAY)),
        ("off20_delay", "offline 20%, delay setting on", dict(OFF20, **DELAY)))),
    # G3: the filler test. A classifier per party (gclass.py), on the design and with planted mistakes it has to find
    Cell("G3", "filler", (100, 300), opts=dict(vantages=("observer", "validator"), classify=""), runs={100: 1000, 300: 400}, note="filler test, the locked design"),
    Cell("G3", "filler_no_mark", (100,), kw=NO_MARK, opts=dict(vantages=("observer", "validator"), classify=""), runs=400,
         note="filler test, without the hourly mark"),
    *(Cell("G3", f"plant_{k}", (100,), opts=dict(vantages=("observer", "validator"), classify=k), runs=1000 if k == "order" else 400, note=f"filler test, planted mistake: {n}")
      for k, n in (("split", "filler fully recognizable by size"), ("size", "filler sizes from the lower 90% of the range"),
                   ("order", "real packets first in every bundle"), ("hold", "the first relay holds filler 10 s longer"))),
    # G3: the match rate when a share of the filler is recognized
    *(Cell("G3", f"known{int(100 * q)}", (100,), opts=dict(vantages=ALL_V, filler_known=q), runs=400, note=f"{int(100 * q)}% of filler recognized")
      for q in (0.0, 0.1, 0.5, 1.0)),
    # G4: size, schedule and cost. The locked design has unlinked filler since G5, so these cells have it
    # the interval: 15, 30 and 60 minutes at R = 100 and 300. "bundle": only the bundles change, marks and batches stay
    # hourly. "all": the marks and batches follow. At 60 minutes the two are the same
    *(Cell("G4", f"bundle{m}", (100, 300), kw=dict(UNLINKED, **schedule(m, whole=False)), opts=dict(vantages=ALL_V), runs=G4_RUNS,
           note=f"60 packets every {m} minutes, marks and batches hourly") for m in (15, 30, 60)),
    *(Cell("G4", f"all{m}", (100, 300), kw=dict(UNLINKED, **schedule(m)), opts=dict(vantages=ALL_V), runs=G4_RUNS,
           note=f"60 packets every {m} minutes, marks and batches every {m} minutes") for m in (15, 30)),
    # the same 40 places an hour at every interval, so the same data as the locked bundle
    Cell("G4", "all15_p30", (100, 300), kw=dict(UNLINKED, **schedule(15, 10)), opts=dict(vantages=ALL_V), runs=G4_RUNS,
         note="30 packets every 15 minutes, marks and batches every 15 minutes"),
    Cell("G4", "bundle60_p120", (100, 300), kw=dict(UNLINKED, **schedule(60, 40, False)), opts=dict(vantages=ALL_V), runs=G4_RUNS,
         note="120 packets every 60 minutes, marks and batches hourly"),
    # the size at the locked interval
    *(Cell("G4", f"p{3 * n}", (100,), kw=dict(UNLINKED, **schedule(30, n, False)), opts=dict(vantages=("observer", "validator", "every_link")), runs=400,
           note=f"{3 * n} packets every 30 minutes, marks and batches hourly") for n in (10, 30)),
    *(Cell("G4", f"skip{int(100 * q)}", (100,), kw=dict(UNLINKED, bundle_skip=q), opts=dict(vantages=("observer", "validator")), runs=1000,
           note=f"{int(100 * q)}% of all-filler bundles skipped") for q in (0.2, 0.5, 1.0)),
    # G5: unlinked filler. Filler packets do all that real ones do, but their hashes never match, so no record can form and
    # nobody, C included, knows them. On G1's traffic and windows, so each cell pairs with the G1 cell without "unlinked"
    Cell("G5", "unlinked_decoys", G1_R, kw=UNLINKED, decoys=True, runs=400, opts=dict(vantages=ALL_V), note="unlinked filler, with system decoys"),
    Cell("G5", "unlinked", G1_R, kw=UNLINKED, runs={10: 400, 30: 400, 100: 1000, 300: 400}, opts=dict(vantages=ALL_V),
         note="unlinked filler, no system decoys"),
    Cell("G5", "unlinked_no_mark_decoys", (100,), kw=dict(UNLINKED, **NO_MARK), decoys=True, runs=100, opts=dict(vantages=ALL_V),
         note="unlinked filler, without the hourly mark, with system decoys"),
    Cell("G5", "unlinked_no_mark", G1_R, kw=dict(UNLINKED, **NO_MARK), runs=400, opts=dict(vantages=ALL_V),
         note="unlinked filler, without the hourly mark, no system decoys"),
    Cell("G5", "unlinked_filler_decoys", (100, 300), kw=UNLINKED, decoys=True, opts=dict(vantages=("observer", "validator"), classify=""),
         runs={100: 400, 300: 100}, note="unlinked filler, the filler test, with system decoys"),
    # G2, one more: the observer of every link on G2_off5_1d's design. Ten times the cost of the others, so at one R only
    Cell("G2", "off5_every_link_1d", (100,), kw=OFF5, opts=dict(_L, vantages=("observer", "every_link"), window=DAY), runs=40,
         note="offline 5% of the time, with the observer of every link, 1 day"),
)
CELLS += (
    # G6: the 24-hour step of the delay setting, as G2's 7-day cells. "all": every phone has marks 24 hours apart. "split": the
    # phones that miss more than 10% of their bundles do, the others 12. The attacker sees who misses bundles, so it knows which
    *(Cell("G6", f"{n}_{o}_7d", (30, 100, 300), kw=dict(k, **OFF), opts=dict(vantages=("observer", "validator"), Ks=KS, window=7 * DAY),
           runs={30: 100, 100: 100, 300: 30}, note=f"delay setting on, {t}, offline {o[3:]}%, 7 days")
      for n, OFF, t in (("all24", dict(delay_share=1.0, delay_every_s=DAY), "marks 24 hours apart"),
                        ("split", dict(DELAY, delay_long_miss=0.10), "24 hours for phones that miss over 10% of their bundles, 12 for the others"))
      for o, k in (("off5", OFF5), ("off20", OFF20))),
)
# The final design (GPLAN.md, after G4): 30 packets every 15 minutes, marks and registry batches every 15 minutes, unlinked filler.
# The delay setting is 24 hours for everyone who uses it.
FINAL = dict(UNLINKED, **schedule(15, 10))
DELAY24 = dict(delay_share=1.0, delay_every_s=DAY)
CELLS += (
    # G7: the final design as a whole. One photo at a time at R = 100 and 300 is G4_all15_p30, so it is not run again
    Cell("G7", "small", (10, 30), kw=FINAL, opts=dict(vantages=ALL_V), runs=400, note="the final design, small crowds"),
    Cell("G7", "small_decoys", (10, 30), kw=FINAL, decoys=True, opts=dict(vantages=ALL_V), runs=200, note="the final design, small crowds, with system decoys"),
    Cell("G7", "control", (100, 300), kw=FINAL, opts=dict(vantages=ALL_V, filler_known=1.0), runs=200, note="positive control: everyone recognizes filler"),
    Cell("G7", "filler", (100, 300), kw=FINAL, opts=dict(vantages=("observer", "validator"), classify=""), runs={100: 400, 300: 100},
         note="the filler test on the final design"),
    *(Cell("G7", f"{n}_7d", (30, 100, 300), kw=dict(FINAL, **k), opts=dict(_L, window=7 * DAY), runs={30: 100, 100: 100, 300: 30}, note=f"{t}, 7 days")
      for n, k, t in (("linked_off5", OFF5, "offline 5% of the time, no delay setting"), ("delay_off5", dict(OFF5, **DELAY24), "offline 5%, delay setting on"),
                      ("delay_off20", dict(OFF20, **DELAY24), "offline 20%, delay setting on"))),
)
# G8 (GPLAN.md): the second relays release on their own clock, in place of the publication mark, and some holds are removed. A
# screen, on the dry-run seeds: every arm at one R runs on the same traffic. F runs only if D and E both pass
_RR = dict(FINAL, relay_release=True)
G8_ARMS = dict(A=(FINAL, "the final design, with publication marks"),
               B=(_RR, "relay release"),
               C=(dict(_RR, relay2_mean=0.0), "relay release, no second-relay hold"),
               D=(dict(_RR, relay2_mean=0.0, cs_mean=0.0), "C without the pre-match hold at F and I"),
               E=(dict(_RR, relay2_mean=0.0, gk_depart=False), "C without the gatekeepers' departure bundle"),
               F=(dict(_RR, relay2_mean=0.0, cs_mean=0.0, gk_depart=False), "C without either"))
CELLS += tuple(x for a, (k, t) in G8_ARMS.items() for x in (
    Cell("G8", f"{a}_one", G1_R, kw=k, runs={10: 100, 30: 100, 100: 100, 300: 16}, opts=dict(vantages=ALL_V), note=f"arm {a}, {t}"),
    *(Cell("G8", f"{a}_{o}_7d", (30, 100, 300), kw=dict(k, **off), runs={30: 20, 100: 20, 300: 8}, opts=dict(_L, window=7 * DAY),
           note=f"arm {a}, {t}, offline {o[3:]}%, 7 days") for o, off in (("off5", OFF5), ("off20", OFF20))),
    *((Cell("G8", f"{a}_control", (100,), kw=k, runs=40, opts=dict(vantages=ALL_V, filler_known=1.0),
            note=f"arm {a}, {t}, positive control: everyone recognizes filler"),) if a in "AC" else ())))
# G8L (GPLAN.md): a second screen, the publication mark with a lead time of 5 minutes in place of 15 (arm L). Arm A runs beside it.
# The attackers of both arms have RELAY_TIMING model runs, so arm A is not the one of G8. The traffic is that of G8
G8L_ARMS = dict(A=(FINAL, "the final design, lead time 15 minutes"), L=(dict(FINAL, release_lead_s=300.0), "lead time 5 minutes"))
CELLS += tuple(x for a, (k, t) in G8L_ARMS.items() for x in (
    Cell("G8L", f"{a}_one", G1_R, kw=k, runs={10: 100, 30: 100, 100: 100, 300: 16}, opts=dict(vantages=ALL_V, timing=RELAY_TIMING), note=f"arm {a}, {t}"),
    *(Cell("G8L", f"{a}_{o}_7d", (30, 100, 300), kw=dict(k, **off), runs={30: 20, 100: 20, 300: 8}, opts=dict(_L, window=7 * DAY, timing=RELAY_TIMING),
           note=f"arm {a}, {t}, offline {o[3:]}%, 7 days") for o, off in (("off5", OFF5), ("off20", OFF20))),
    Cell("G8L", f"{a}_control", (100,), kw=k, runs=40, opts=dict(vantages=ALL_V, filler_known=1.0, timing=RELAY_TIMING),
         note=f"arm {a}, {t}, positive control: everyone recognizes filler")))
# G7T (GPLAN.md): four cells of G7 again, with RELAY_TIMING model runs behind the attackers' timing models. Nothing else changes, so
# each cell also takes the random draws of the G7 cell it copies (draws_as)
G7T_CELLS = ("small", "small_decoys", "delay_off5_7d", "delay_off20_7d")
CELLS += tuple(replace(c, exp="G7T", opts=dict(c.opts, timing=RELAY_TIMING), note=f"{c.note}, {RELAY_TIMING} model runs")
               for c in CELLS if c.exp == "G7" and c.name in G7T_CELLS)
REG = {c.id: c for c in CELLS}
EXPERIMENTS = ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G8L", "G7T")
NOT_BUILT = {"G2": "an attacker that works out who uses the delay setting; every_link under the delay setting"}


# =========================================================================== seeds and configurations
def eval_seed(R, run_id):
    h = hashlib.sha256(f"{EVAL_TAG}|R={R:g}|run={run_id}".encode()).digest()
    return int.from_bytes(h[:8], "little") >> 1


def dry_seed(R, run_id):
    return DRY_SEED0 + 1000 * int(R) + int(run_id)


def draws_as(cid):
    """The place in the registry that seeds a cell's random draws: which linked records, how ties fall, and the resampling of
    the intervals. A G7T cell takes that of the G7 cell it copies, every other cell its own."""
    c = REG[cid]
    return list(REG).index(f"G7_{c.name}" if c.exp == "G7T" else cid)


_C = {}


def _info(out):
    key = str(out)
    if key not in _C:
        p = Path(out) / "run_info.json"
        _C[key] = json.loads(p.read_text()) if p.exists() else {}
    return _C[key]


def traffic(out, R, run_id):
    return dry_seed(R, run_id) if _info(out).get("seed_set") == SEED_SETS[1] else eval_seed(R, run_id)


def quick(out):
    return bool(_info(out).get("quick_models"))


def config(cid, R):
    """The configuration of one cell at one R. The windows are the same in every arm of an experiment."""
    c = REG[cid]
    kw = dict(POPS[c.pop])
    kw.update(ARMS[c.arm])
    kw.update(c.kw)
    probe = P.Config(**{k: v for k, v in kw.items()})
    wait = max(probe.release_wait_s, P.Config(**BUNDLE).release_wait_s)      # also in the arms without a mark
    batch = 3600.0 - P.REG_POST_S                                   # the hourly batch, in every arm
    measure = c.opts.get("window") or EX.window_s(R, D, EE.E_PARAMS["window"])
    bundle = max(3600.0 if c.exp == "G4" else 1800.0, probe.bundle_s)        # G4's cells pair up across intervals
    gaps = 2 * probe.offline_mean_s if probe.offline_share > 0 else 0.0
    return P.Config(real_rate=R / D, decoy_rate=EX.DECOYS / D if c.decoys else 0.0, measure_s=measure,
                    warmup_len=EE.E_PARAMS["warmup"] + batch + bundle + wait + gaps,
                    cooldown_len=EE.E_PARAMS["cooldown"] + batch + 3 * bundle + wait + gaps, **kw)


# =========================================================================== models
def model_config(cfg):
    """What the timing models are built under: the cell's holds, schedule and mechanism, no decoys, no filler (it changes
    no real packet's timing), phones always on (an outage changes when a bundle leaves, not what happens after), at a
    volume high enough for samples."""
    kw = dict(decoy_rate=0.0, real_rate=max(cfg.real_rate, 0.2), measure_s=F.MODEL_HOURS * 3600, offline_share=0.0, bundle_skip=0.0,
              filler_linked=True)
    if cfg.bundle_slots > 0:
        kw["bundle_fill"] = False
    if cfg.delay_share > 0:
        kw["measure_s"] = 2 * DAY
    if cfg.delay_long_miss >= 0:                                     # nobody misses a bundle here: the short marks (models() adds the long)
        kw.update(delay_long_miss=-1.0, warmup_len=cfg.warmup_len - cfg.delay_every_s, cooldown_len=cfg.cooldown_len - cfg.delay_every_s)
    return cfg.with_(**kw)


def _load(out, name, build):
    return F._load_or_build(Path(out), f"g_{name}", build)


def models(out, cid, R):
    """(timing models, registry lags, bundle weights) of one cell at one R; the last two None where not needed."""
    c, cfg = REG[cid], config(cid, R)
    mc, q = model_config(cfg), quick(out)
    sfx = "_q" if q else ""
    h = F._hash(mc.hash_dict())
    own = 0 if q else c.opts.get("timing", 0)                        # a cell can ask for its own number of model runs
    n = own or (QUICK["timing"] if q else RELAY_TIMING if cfg.relay_release else None)
    m = _load(out, f"timing_{h}{sfx}" + (f"_n{own}" if own else ""), lambda: AT.build_models(mc, seed0=MODEL_SEED0 + SLOT["timing"], runs=n))
    if cfg.delay_long_miss >= 0:
        far = model_config(cfg.with_(delay_long_miss=-1.0, delay_every_s=2 * cfg.delay_every_s))
        m = copy.copy(m)                                             # the loaded models are shared between cells
        m.far = _load(out, f"timing_{F._hash(far.hash_dict())}{sfx}", lambda: AT.build_models(
            far, seed0=MODEL_SEED0 + SLOT["timing"], runs=QUICK["timing"] if q else None))
    lag = wt = None
    if "every_link" in c.opts["vantages"] or "classify" in c.opts:
        n = (QUICK if q else MODEL_N)["reg_lag"]
        lag = _load(out, f"reglag_{h}{sfx}", lambda: GS.reg_lag(mc, [MODEL_SEED0 + SLOT["reg_lag"] + k for k in range(n)]))
    if cfg.bundle_slots > 0 and (cfg.bundle_skip > 0 or cfg.offline_share > 0):
        n = (QUICK if q else MODEL_N)["weights"]
        wc = cfg.with_(real_rate=100 / D, decoy_rate=0.0, measure_s=DAY, bundle_fill=False, delay_long_miss=-1.0)
        wt = _load(out, f"weights_{F._hash(wc.hash_dict())}{sfx}",
                   lambda: GS.bundle_weights(wc, [MODEL_SEED0 + SLOT["weights"] + k for k in range(n)]))
    return m, lag, wt


def filler_model(out, cid, R):
    """The classifiers of the filler test for one cell at one R; None for the other cells."""
    c, cfg = REG[cid], config(cid, R)
    if "classify" not in c.opts:
        return None
    q = quick(out)
    n, kind = (QUICK if q else MODEL_N)["filler"], c.opts["classify"]
    lag = models(out, cid, R)[1]
    return _load(out, f"filler_{kind or 'none'}_{F._hash(cfg.hash_dict())}_{n}",
                 lambda: GC.train(cfg, [MODEL_SEED0 + SLOT["filler"] + k for k in range(n)], lag, kind))


# =========================================================================== one run
def rec_name(cid, R):
    return f"g__{cid}__R{R:g}"


def traffic_stats(run):
    """Per real device: captures, first-hop packets, credentials the validator checked; and the waits."""
    s, ev, cfg = run.subs, run.events, run.cfg
    nr = cfg.real_devices
    own = S.real_capture(s)
    ext = (ev["src"] == S.EXT) & (ev["ext_src"] < nr)
    sub = np.nonzero(own & np.isfinite(s["posted"]))[0]
    sub = sub[AT.scored_mask(run, sub)]
    scored = np.nonzero(own)[0]
    scored = scored[AT.scored_mask(run, scored)]
    dev = s["src"][sub]
    dep = s["dep"] if "dep" in s else s["t0"]
    # captures of the scored window that had no bundle by the end of the run: they have no row, and count as not published
    lost = 0 if run.bundles is None else int(run.bundles["late"][:nr].sum())
    late = (dep[sub] - s["t0"][sub]) > cfg.bundle_s if cfg.bundle_slots > 0 else np.zeros(sub.size, bool)
    bc = lambda d, w=None: np.bincount(d, weights=w, minlength=nr)[:nr]                  # noqa: E731
    out = {}
    if cfg.bundle_slots > 0 and cfg.offline_share > 0:                         # the share of its bundles each device missed
        b = run.bundles
        out["missed"] = 1.0 - (b["sent"].sum(1) / np.maximum((b["T"] < cfg.horizon_s).sum(1), 1))[:nr]
    out["gk_checks"] = np.bincount(s["src"][s["src"] < nr], weights=np.isfinite(s["gk_send"][s["src"] < nr, 0]).astype(float), minlength=nr)[:nr]
    return dict(out, hours=cfg.horizon_s / 3600, captures=bc(s["src"][own]) if run.bundles is None else run.bundles["captures"][:nr], packets=bc(ev["ext_src"][ext]),
                bytes=bc(ev["ext_src"][ext], ev["size"][ext].astype(float)), checks=bc(s["src"][s["src"] < nr]),
                records=bc(dev), publish_s=bc(dev, s["posted"][sub] - s["t0"][sub]), wait_s=bc(dev, dep[sub] - s["t0"][sub]),
                queued=bc(dev, late.astype(float)), unpublished=int(scored.size - sub.size) + lost,
                after_end=int((s["posted"][sub] > cfg.horizon_s).sum()),       # no packet that late can explain them anyway
                peak_open=None if run.bundles is None else int(run.bundles["real"].max(initial=0)))


def release_stats(run):
    """G8, per scored capture of a real device that left in a bundle: its device; whether no record came of it; how long after
    each content packet the content server learned of the quorum (s); and whether its three packets have different release
    times at their second relays. Under relay_release that is the first time on the relays' clock at or after the arrival.
    With marks the content packets share the device's mark and the credential packet has none, so nothing can differ. With a
    short lead time: whether the credential reached C, after the verdict, later than the mark it should have waited for."""
    s, ev, cfg = run.subs, run.events, run.cfg
    i = np.nonzero(S.real_capture(s))[0]
    i = i[AT.scored_mask(run, i)]
    out = dict(dev=s["src"][i].astype(np.int32), lost=~np.isfinite(s["posted"][i]),
               gap=np.stack([s["known_f"][i] - s["arr_f"][i], s["known_i"][i] - s["arr_i"][i]], 1).astype(np.float32))
    if cfg.relay_release:
        at = np.stack([ev["t_arr"][s[k][i, 1]] for k in ("ev_cred", "ev_ca", "ev_cb")], 1)
        k = np.ceil((at - cfg.release_phase_s) / cfg.release_every_s)
        out["split"] = k.max(1) > k.min(1)
    elif cfg.quorum_tells:
        out["late"] = ev["t_arr"][s["ev_cv2"][i]] > s["release"][i]
    return out


def score_run(run, c, m, lag, wt, seed, filler=None):
    """The decisions of one run, and the attacker with K linked records where the cell asks for it."""
    o = c.opts
    auc = None
    if filler is not None:
        run = GC.plant(run, o["classify"], np.random.default_rng(seed + [4]))
    sc = GS.scores(run, m, o["vantages"], o.get("filler_known", 0.0), np.random.default_rng(seed + [1]), wt, lag)
    if filler is not None:
        views = GC.Views(run, lag)
        auc, guess = GC.judge(run, views, filler)
        sc.update({k: v for k, v in GC.named(run, views, guess, m).items() if k != "_ev"})
    rec = GS.decide(run, sc, np.random.default_rng(seed + [2]))
    if auc is not None:
        rec["filler"] = auc
    if "every_link" in sc:
        rec["trace"] = trace_quality(run, sc["_el"])
    if o.get("Ks"):
        v = [x for x in sc if not x.startswith("_")]
        rec["linked"] = GS.linked(run, sc, v, o["Ks"], np.random.default_rng(seed + [3]), per_dev=o.get("draws", 3))
    return rec


def trace_quality(run, el):
    """How well every_link recovers the captures in each bundle: the correlation with the truth. None without a bundle."""
    if run.bundles is None or el.lam.size < 3:
        return None
    b, cfg = run.bundles, run.cfg
    k = np.round((el.t - b["T"][el.dev, 0]) / cfg.bundle_s).astype(np.int64)
    ok = (k < b["T"].shape[1]) & (el.t > cfg.warmup_s / 2) & (el.t < cfg.warmup_s + cfg.measure_s)
    x, y = el.lam[ok], b["real"][el.dev[ok], k[ok]]
    return float(np.corrcoef(x, y)[0, 1]) if x.size > 2 and x.std() > 0 and y.std() > 0 else None


def work(out, cid, R, run_id):
    c, cfg = REG[cid], config(cid, R)
    t = time.time()
    run = S.simulate(cfg, traffic(out, R, run_id))
    t_sim = time.time() - t
    t = time.time()
    rec = dict(run=run_id, cell=cid, R=R, sim_seconds=t_sim, traffic=traffic_stats(run))
    rec.update(score_run(run, c, *models(out, cid, R), [PICK_SEED, draws_as(cid), int(R), int(run_id)],
                         filler_model(out, cid, R)))
    if c.exp in ("G8", "G8L"):
        rec["release"] = release_stats(run)
    rec["score_seconds"] = time.time() - t
    rec["peak_rss_gb"] = F.peak_rss_gb()
    return [(rec_name(cid, R), rec)]


# =========================================================================== running
def select(exps=None, cells=None, Rs=None):
    return [(c.id, R) for c in CELLS for R in c.Rs
            if (not exps or c.exp in exps) and (not cells or c.id in cells) and (not Rs or R in Rs)]


def need_gb(cid, R):
    """Memory one run needs, in GB, a little on the high side: measured at 12 GB for 308 phones over 7 days of the locked bundle,
    and in proportion to the phones and the days (less than in proportion to a bundle's packets)."""
    cfg = config(cid, R)
    phones = cfg.real_devices + cfg.decoy_sources
    per_day = 48 * 20 if cfg.bundle_slots == 0 else DAY / cfg.bundle_s * cfg.bundle_slots
    nodes = not cfg.filler_linked and any(v in REG[cid].opts["vantages"] for v in GS.NODE_VANTAGES)
    return 1.5 + (1.9 * phones / 308 * per_day / 960 if nodes else 0.0) + (10.5 if cfg.filler_linked else 11.5) * (phones / 308) * (cfg.horizon_s / DAY / 7.3) * (per_day / 960) ** 0.6


def machine_gb():
    """The machine's memory in GB; None where it cannot be read."""
    try:
        import os
        if os.name == "nt":
            import ctypes

            class MS(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong)] + [
                    (k, ctypes.c_ulonglong) for k in ("total", "avail", "tp", "ap", "tv", "av", "ext")]
            m = MS()
            m.dwLength = ctypes.sizeof(MS)
            return m.total / 1e9 if ctypes.WinDLL("kernel32").GlobalMemoryStatusEx(ctypes.byref(m)) else None
        return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9
    except Exception:
        return None


def worker_groups(sel, workers, memory):
    """[(workers, [(cell, R)])]: the cells that can run side by side, by how many workers fit in memory (GB), small cells first."""
    out = {}
    for x in sel:
        n = workers if memory is None else max(1, min(workers, int(memory / need_gb(*x))))
        n = n if n == workers else next(k for k in (12, 8, 5, 4, 3, 2, 1) if k <= n)          # few groups: less idle time at their ends
        out.setdefault(n, []).append(x)
    return sorted(out.items(), reverse=True)


def job_hash(cid, R):
    c = REG[cid]
    return F._hash(dict(job="g", cell=[cid, R, config(cid, R).hash_dict(), c.opts], slots=SLOT, n=MODEL_N))


def _models_job(a):
    out, cid, R = a
    t = time.time()
    models(out, cid, R)
    filler_model(out, cid, R)
    return f"{cid}|R{R:g}", time.time() - t


def run(out, exps=None, cells=None, Rs=None, runs=None, workers="auto", label=None, dry=False, quick_models=False, tables=True, memory=None):
    from . import runner as RN
    from . import stronger as ST
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    sel = select(exps, cells, Rs)
    if not sel:
        raise SystemExit("no cell selected")
    p = out / "run_info.json"
    info = json.loads(p.read_text()) if p.exists() else {}
    seed_set = SEED_SETS[1] if dry else SEED_SETS[0]
    if info.get("seed_set", seed_set) != seed_set:
        raise SystemExit(f"{out} holds runs on the {info['seed_set']} seeds. Use a new folder.")
    if info and bool(info.get("quick_models")) != bool(quick_models):
        raise SystemExit(f"{out} holds runs made with other model settings. Use a new folder.")
    jobs, n_of = info.setdefault("jobs", {}), {}
    for cid, R in sel:
        key, h = f"{cid}|R{R:g}", job_hash(cid, R)
        if key in jobs and jobs[key]["hash"] != h:
            raise SystemExit(f"{out} holds runs of {key} made under other settings. Use a new folder.")
        n_of[(cid, R)] = runs if runs is not None else REG[cid].runs_at(R)
        jobs[key] = dict(hash=h, runs=max(n_of[(cid, R)], jobs.get(key, {}).get("runs", 0)))
    info.update(seed_set=seed_set, quick_models=bool(quick_models))
    if dry:
        info["label"] = label if (label or "").startswith("dry") else "dry run" + (f": {label}" if label else "")
    elif label:
        info["label"] = label
    info.setdefault("code_commit", ST.git_commit())
    info.setdefault("seeds", dict(traffic=(f"{DRY_SEED0} + 1000 R + run id (model seeds)" if dry else
                                           f"sha256 of '{EVAL_TAG}|R=<R>|run=<run id>'"),
                                  models={k: MODEL_SEED0 + v for k, v in SLOT.items()}, picks=PICK_SEED, boot=BOOT_SEED))
    info.setdefault("versions", EX.versions())
    p.write_text(json.dumps(info, indent=1))
    _C.clear()
    t0 = time.time()
    for a in [(out, cid, R) for cid, R in sel]:                 # the parent builds every model, then the workers load them
        _models_job(a)
    t1 = time.time()
    done = {x: RN.done_runs(out, rec_name(*x)) for x in sel}
    gb = memory if memory is not None else 0.8 * total if (total := machine_gb()) else None
    for nw, group in worker_groups([x for x in sel if set(range(n_of[x])) - done[x]], RN.resolve_workers(workers), gb):
        todo = [(str(out), cid, R, k) for k in range(max(n_of[x] for x in group)) for cid, R in group
                if k < n_of[(cid, R)] and k not in done[(cid, R)]]
        if gb:
            print(f"g: {len(group)} cells that need up to {max(need_gb(*x) for x in group):.1f} GB a run", flush=True)
        RN.execute(todo, work, out, nw, label="g")
    info = json.loads(p.read_text())
    el = info.setdefault("elapsed_min", {})
    el["models"] = el.get("models", 0.0) + (t1 - t0) / 60
    el["runs"] = el.get("runs", 0.0) + (time.time() - t1) / 60
    p.write_text(json.dumps(info, indent=1))
    if tables:
        write_tables(out)


# =========================================================================== tables
def verdict(lo, hi, clusters, guess):
    """The pass bar for one interval. A device named for a batch is right or wrong on all its records there, so clusters (the
    device and batch pairs scored) is the real sample. With few right picks, resampling runs gives an interval that is too
    short (zero right picks give none at all), so its upper end is at least the exact binomial one for zero right picks."""
    if clusters <= 0 or not math.isfinite(hi):
        return "no data", math.nan
    hi = max(hi, 1.0 - 0.025 ** (1.0 / clusters))
    limit = PASS_FACTOR * guess
    return ("pass" if hi < limit else "fail" if lo > limit else "undecided"), hi


def link_verdict(lo, hi, devices):
    """The limit for linked records, for one interval. devices: the devices scored, the real sample, as in verdict()."""
    if devices <= 0 or not math.isfinite(hi):
        return "no data", math.nan
    hi = max(hi, 1.0 - 0.025 ** (1.0 / devices))
    return ("pass" if hi < LINK_LIMIT else "fail" if lo > LINK_LIMIT else "undecided"), hi


GROUPS = (("all", lambda r: np.ones(r.size, bool)), ("top 1%", lambda r: r > TOP1), ("top 5%", lambda r: r > TOP5),
          ("other 95%", lambda r: r <= TOP5))
MISSED = (("missed under 2%", lambda m: m < 0.02), ("missed 2% to 10%", lambda m: (m >= 0.02) & (m <= 0.10)), ("missed over 10%", lambda m: m > 0.10))


def _ratio(num, den, seed, B=2000):
    """Sum over runs of num / den with a 95% interval from resampling runs."""
    num, den = np.asarray(num, float), np.asarray(den, float)
    if den.sum() <= 0:
        return math.nan, math.nan, math.nan
    b = np.random.default_rng(seed).integers(0, num.size, (B, num.size))
    d = den[b].sum(1)
    q = np.where(d > 0, num[b].sum(1) / np.maximum(d, 1e-12), np.nan)
    lo, hi = np.nanpercentile(q, [2.5, 97.5])
    return float(num.sum() / den.sum()), float(lo), float(hi)


def cell_rows(recs, cid, R):
    """The table rows of one cell at one R from its per-run records."""
    c = REG[cid]
    rows, base = [], dict(cell=cid, exp=c.exp, R=R, arm=c.arm, pop=c.pop, decoys=c.decoys, runs=len(recs))
    n_id = recs[0]["ids"].size
    nr = recs[0]["traffic"]["captures"].size
    rate = [r["traffic"]["captures"] / r["traffic"]["hours"] for r in recs]
    seed = [BOOT_SEED, draws_as(cid), int(R)]
    pairs = [np.bincount(np.unique(np.stack([r["dev"], r["batch"]], 1), axis=0)[:, 0].astype(np.int64), minlength=nr)[:nr] for r in recs]
    for iv, v in enumerate(recs[0]["v"]):
        T = [GS.tally(r, v) for r in recs]
        for ig, (g, sel) in enumerate(GROUPS):
            m = [sel(x) for x in rate]
            col = lambda k: [t[k][:nr][q].sum() for t, q in zip(T, m)]                   # noqa: E731, B023
            rec_, caught, named, hit = (col(k) for k in range(4))
            x = _ratio(caught, rec_, seed + [iv, ig, 0])
            y = _ratio(hit, named, seed + [iv, ig, 1])
            word, top = verdict(x[1], x[2], int(sum(p[q].sum() for p, q in zip(pairs, m))), 1.0 / n_id)
            rows.append(dict(base, kind="rate", vantage=v, group=g, devices=int(sum(q.sum() for q in m)), records=int(sum(rec_)),
                             caught=x[0], caught_lo=x[1], caught_hi=x[2], n_caught=int(sum(caught)), right=y[0], right_lo=y[1],
                             right_hi=y[2], named=int(sum(named)), guess=1.0 / n_id,
                             verdict=word, bar_hi=top, limit=PASS_FACTOR / n_id))
    for ip, p in enumerate(recs[0].get("filler", {})):
        for il, level in enumerate(recs[0]["filler"][p]):
            x = _ratio(*zip(*(r["filler"][p][level] for r in recs)), seed + [90 + ip, il])
            rows.append(dict(base, kind="filler", party=p, level=level, auc=x[0], auc_lo=x[1], auc_hi=x[2]))
    if "linked" in recs[0]:
        missed = [r["traffic"].get("missed") for r in recs]
        by = [(g, sel, rate) for g, sel in GROUPS] + ([(g, sel, missed) for g, sel in MISSED] if missed[0] is not None else [])
        delay = config(cid, R).delay_share > 0
        for iv, v in enumerate(recs[0]["linked"]):
            for K in recs[0]["linked"][v]:
                for ig, (g, sel, by_) in enumerate(by):
                    num, den, dev = [], [], 0
                    for r, x in zip(recs, by_):
                        _, _, d, h = r["linked"][v][K]
                        q = sel(x)[d]
                        num.append(h[q].sum())
                        den.append(q.sum())
                        dev += np.unique(d[q]).size
                    x = _ratio(num, den, seed + [50 + iv, ig, K])
                    word, top = link_verdict(x[1], x[2], dev) if delay else (None, x[2])
                    rows.append(dict(base, kind="linked", vantage=v, K=K, group=g, decisions=int(sum(den)), devices=int(dev), caught=x[0],
                                     caught_lo=x[1], caught_hi=x[2], guess=1.0 / n_id, verdict=word, bar_hi=top, limit=LINK_LIMIT if delay else None))
    for g, sel in GROUPS:
        m = [sel(x) for x in rate]
        t = lambda k: float(sum(r["traffic"][k][q].sum() for r, q in zip(recs, m)))      # noqa: E731, B023
        dh = float(sum(q.sum() * r["traffic"]["hours"] for r, q in zip(recs, m)))
        n = max(t("records"), 1e-9)
        # per record: capture to publication (real devices come first in ids, so dev indexes the group)
        lat = np.concatenate([(r["us"][r["batch"]] - r["t0"])[q[r["dev"]]] for r, q in zip(recs, m)]) / 60
        med, p95 = np.percentile(lat, [50, 95]) if lat.size else (math.nan, math.nan)
        if dh > 0:
            rows.append(dict(base, kind="cost", publish_median=float(med), publish_p95=float(p95), group=g, devices=int(sum(q.sum() for q in m)), captures_h=t("captures") / dh,
                             gk_day=24 * t("gk_checks") / dh if "gk_checks" in recs[0]["traffic"] else math.nan,
                             mb_day=24 * t("bytes") / dh / 1e6, packets_day=24 * t("packets") / dh, checks_day=24 * t("checks") / dh,
                             publish_min=t("publish_s") / n / 60, wait_min=t("wait_s") / n / 60, queued=t("queued") / n))
    tr = [r["trace"] for r in recs if r.get("trace") is not None]
    rows.append(dict(base, kind="run", identities=int(n_id), real_devices=int(nr), sim_s=float(np.mean([r["sim_seconds"] for r in recs])),
                     score_s=float(np.mean([r["score_seconds"] for r in recs])), peak_gb=float(np.nanmax([r["peak_rss_gb"] for r in recs])),
                     unpublished=int(sum(r["traffic"]["unpublished"] for r in recs)), after_end=int(sum(r["traffic"]["after_end"] for r in recs)),
                     records=int(sum(r["dev"].size for r in recs)), trace=float(np.mean(tr)) if tr else math.nan))
    return rows


def _rows_job(a):
    out, cid, R = a
    from . import runner as RN
    recs = sorted(RN.load(out, rec_name(cid, R)), key=lambda r: r["run"])
    return cell_rows(recs, cid, R) if recs else []


def write_tables(out, workers=4):
    from concurrent.futures import ProcessPoolExecutor
    out = Path(out)
    todo = [(out, cid, R) for cid, R in select() if (out / "raw" / f"{rec_name(cid, R)}.pkl.gz").exists()]
    with ProcessPoolExecutor(min(workers, max(len(todo), 1))) as ex:
        rows = [r for x in ex.map(_rows_job, todo) for r in x]
    d = out / "tables"
    d.mkdir(exist_ok=True)
    clean = [{k: (None if isinstance(v, float) and not math.isfinite(v) else v) for k, v in r.items()} for r in rows]
    (d / "g.json").write_text(json.dumps(clean, indent=1))
    info = json.loads((out / "run_info.json").read_text())
    (d / "g.md").write_text(render(rows, info))
    return rows


def _p(x, lo=None, hi=None):
    if x is None or not math.isfinite(x):
        return "-"
    return f"{100 * x:.2f}%" + (f" [{100 * lo:.2f}, {100 * hi:.2f}]" if lo is not None else "")


V_LABEL = dict(observer="Passive observer", observer_informed="Passive observer, knows the gaps", every_link="Observer of every link",
               first_hop="First hop", cred_processor="Credential processor", gatekeeper="Gatekeeper", combined="Combined",
               content_server="Content server", validator="Validator", validator_informed="Validator, knows the gaps",
               filler_network="Passive observer with the classifier", filler_every_link="Observer of every link with the classifier",
               filler_first_relay="First relay with the classifier", filler_combined="One node, every role, with the classifier",
               filler_validator="Validator with the classifier")
P_LABEL = dict(network="Outside observer", every_link="Observer of every link", first_relay="First relay", second_relay="Second relay",
               validator="Validator", content_server="Content server, on arrival", combined="One node, every role")


def render(rows, info):
    L = ["# G series tables", "", f"Seeds: {info.get('seed_set')}. {info.get('label', '')}".rstrip(), "",
         "Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that "
         "are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the F1 "
         "groups.", ""]
    for cid, R in dict.fromkeys((r["cell"], r["R"]) for r in rows):
        X = [r for r in rows if r["cell"] == cid and r["R"] == R]
        i = next(r for r in X if r["kind"] == "run")
        L += [f"## {cid}, R = {R:g}", "", f"{REG[cid].note}. {i['real_devices']} real devices, {i['identities'] - i['real_devices']} system "
              f"decoys, {i['runs']} runs, {i['records']:,} records. A plain guess: {_p(1 / i['identities'])}.", ""]
        q = {(r["vantage"], r["group"]): r for r in X if r["kind"] == "rate"}
        L += [f"Pass bar for the top 1%: {_p(PASS_FACTOR / i['identities'])}, {PASS_FACTOR:g} times a plain guess. It applies to the mixed "
              "population at R = 100 and 300.", ""]
        L += ["| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |", "|---|---|---|---|---|---|---|---|"]
        for v in dict.fromkeys(k[0] for k in q):
            a = {g: q[(v, g)] for g, _ in GROUPS}
            ct = lambda g: _p(a[g]["caught"], a[g]["caught_lo"], a[g]["caught_hi"])        # noqa: E731, B023
            rt = lambda g: _p(a[g]["right"], a[g]["right_lo"], a[g]["right_hi"])           # noqa: E731, B023
            L.append(f"| {V_LABEL.get(v, v)} | {a['top 1%']['verdict']} | {ct('top 1%')} | {rt('top 1%')} | {ct('top 5%')} | {ct('other 95%')} | {ct('all')} | {rt('all')} |")
        L.append("")
        A = {(r["party"], r["level"]): r for r in X if r["kind"] == "filler"}
        if A:
            L += ["Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.", "",
                  "| Party | Is this packet real? | Does this bundle hold a real submission? |", "|---|---|---|"]
            au = lambda r: "-" if r is None else f"{r['auc']:.3f} [{r['auc_lo']:.3f}, {r['auc_hi']:.3f}]"          # noqa: E731
            L += [f"| {P_LABEL[p]} | {au(A.get((p, 'packet')))} | {au(A.get((p, 'bundle')))} |" for p in dict.fromkeys(k[0] for k in A)]
            L.append("")
        for g in dict.fromkeys(r["group"] for r in X if r["kind"] == "linked"):
            K = [r for r in X if r["kind"] == "linked" and r["group"] == g]
            ks = sorted({r["K"] for r in K})
            L += [f"Records known to share a device. Devices: {g}." + (f" The limit is {_p(LINK_LIMIT)}." if K[0]["limit"] else ""), "", "| Vantage | " + " | ".join(f"K = {k}" for k in ks) + " |", "|---" * (len(ks) + 1) + "|"]
            for v in dict.fromkeys(r["vantage"] for r in K):
                z = {r["K"]: r for r in K if r["vantage"] == v}
                L.append(f"| {V_LABEL.get(v, v)} | " + " | ".join(_p(z[k]["caught"], z[k]["caught_lo"], z[k]["caught_hi"]) for k in ks) + " |")
            L.append("")
        L += ["| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |",
              "|---|---|---|---|---|---|---|---|"]
        for r in (r for r in X if r["kind"] == "cost"):
            L.append(f"| {r['group']} | {r['devices']} | {r['captures_h']:.2f} | {r['mb_day']:.2f} | {r['checks_day']:.0f} | {r['publish_min']:.0f} / {r['publish_median']:.0f} / {r['publish_p95']:.0f} | "
                     f"{r['wait_min']:.0f} | {_p(r['queued'])} |")
        L += ["", f"Per run: {i['sim_s']:.1f} s to simulate, {i['score_s']:.1f} s to score, {i['peak_gb']:.2f} GB peak. Records not published: "
              f"{i['unpublished']}. Published after the end of the traffic: {i['after_end']}."
              + (f" Every-link observer, correlation with the true captures per bundle: {i['trace']:.2f}." if math.isfinite(i["trace"]) else ""), ""]
    return "\n".join(L)


def _list():
    L = ["| Cell | R | Runs | Note |", "|---|---|---|---|"]
    L += [f"| `{c.id}` | {', '.join(f'{R:g}' for R in c.Rs)} | {', '.join(str(c.runs_at(R)) for R in c.Rs) if isinstance(c.runs, dict) else c.runs} | {c.note} |" for c in CELLS]
    L += [f"| not built | | | {k}: {v} |" for k, v in NOT_BUILT.items()]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m sna.g")
    ap.add_argument("command", choices=["list", "run", "tables"])
    ap.add_argument("--out")
    ap.add_argument("--exp", nargs="+", choices=EXPERIMENTS)
    ap.add_argument("--cells", nargs="+", choices=list(REG))
    ap.add_argument("--R", type=float, nargs="+")
    ap.add_argument("--runs", type=int, default=None, help="runs per cell (default: the cell's own number)")
    ap.add_argument("--workers", default="auto")
    ap.add_argument("--memory", type=float, default=None, help="GB the workers may use together (default: 80%% of the machine's); "
                    "cells with large runs get fewer workers")
    ap.add_argument("--label", default=None)
    ap.add_argument("--dry", action="store_true", help="a dry run on model seeds, labelled as one")
    ap.add_argument("--quick-models", action="store_true", help="models on fewer model runs (smoke runs only)")
    ap.add_argument("--no-tables", action="store_true")
    a = ap.parse_args(argv)
    if a.command == "list":
        print(_list())
        return
    if not a.out:
        ap.error("--out is needed")
    if a.command == "tables":
        write_tables(a.out)
        return
    Rs = tuple(int(x) if float(x).is_integer() else x for x in a.R) if a.R else None
    run(a.out, a.exp, a.cells, Rs, a.runs, a.workers, a.label, a.dry, a.quick_models, tables=not a.no_tables, memory=a.memory)


if __name__ == "__main__":
    import os
    for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(_v, "1")
    from sna import g as _module               # run as sna.g, so pickled objects load under one module name
    _module.main()
