"""F1 activity groups at R = 100 and 300, built from the stored raw outputs. Read only: no simulation, no rerun.

    python -m sna.fgroups --out results/F1 [--cells F1_main F1_off_mixed ...] [--R 100 300] [--workers 4] [--no-r1-check]

At R = 1 a run has one real device, so the F1 tables group whole runs (sna/f.py, _e1_group_rows). At R = 100 and 300 a
run has about 103 and 308 real devices. Here each scored record goes to its own device's group:

  rate tertiles   cut points over the cell's real devices pooled over all runs, by each device's realized rate (its real
                  captures over the run's horizon, in an hour), with sna/f.py's own grouping code (_group_sets)
  sessions        the device's own sessions flag

Every vantage row is built over all of the vantage's records, as F1's E1-style rows are (sna/report.py, VANTAGES): for
the node vantages that is every node's view of every record.

Each raw file is read one run at a time, twice, as the streamed table build reads it: pass 1 keeps each run's
identities (the cut points need every run), pass 2 keeps from each vantage table only the record's device and its
outcome. A run recorded twice (a resumed run) counts once, from its last record.

Extra analysis, beyond the group rows:
  stage A         per cell, whether the raw file holds each scored record's device and each real device's captures,
                  horizon and sessions flag
  sum check       the tertile groups add up to the cell's rate, and the cell's counts equal TABLES_F.json's E1-style rows
  R = 1 check     the same code at R = 1 gives the counts of the F1 tables' own group rows
  tertile x sessions, realized-rate deciles, the top 5% and top 1% of devices
  concentration   how the right decisions spread over devices: the share held by the devices named most, the share of
                  devices ever named, per-device naming rates, and the rank correlation of naming rate with realized rate
  on minus off    each group's rate in a mechanism-on cell minus the mechanism-off cell, paired by run id
  decoy cover     each tertile's real and rule 1 decoy records an hour

Writes, next to the F1 tables and never over them: TABLES_F_groups_R100_R300.md and .json, and
tables_groups_build_log.txt. If a sum check or the R = 1 check fails, it writes only the build log and stops.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from . import analyze as AN
from . import f as F
from . import report as RP
from . import runner as RN

HEAD = ("F1_main", "F1_off_mixed")
PAIRS = (("F1_main", "F1_off_mixed"), ("F1_w0_bridge", "F1_off_w0"))
DETAIL = ("Passive observer", "Content server")         # deciles, crosses, concentration, on minus off
CORE = ("rate tertile 1 (low)", "rate tertile 2", "rate tertile 3 (high)", "sessions", "no sessions")
TERTILES = CORE[:3]
OUT_STEM = "TABLES_F_groups_R100_R300"
LOG_NAME = "tables_groups_build_log.txt"
BOOT_SEED = 21_600_000                                    # this file's bootstraps (the F seeds use 21,0xx,xxx to 21,5xx,xxx)
MIN_DEV_RECORDS = AN.MIN_DEVICE_RECORDS


def _tables():
    """Each vantage table once, with the row labels that read it."""
    out = {}
    for label, v, _ in RP.VANTAGES:
        out.setdefault(v, []).append(label)
    return out


# =========================================================================== one cell: two passes over its raw file
def _light(idt):
    keep = ("id", "real", "captures", "hours", "sess", "mult", "records", "decoy_records", "decoys")
    d = {k: idt[k] for k in keep if k in idt}
    d["label"] = np.asarray(idt["id"])                    # every vantage table holds the true source id of the record
    return d


def label_map(r, cid, R):
    """The stored device labels are not the source ids: attacks.compute relabels every device through a random
    permutation before scoring (attacks._relabel, so ties break in a random order) and the vantage tables keep the
    relabeled value. The permutation is not stored, but it is the first draw of the run's rng, seeded
    [SHUFFLE_SEED, the cell's index in the registry, R, run id] (f.work), over the sorted labels of every identity
    with a transaction or a packet. Rebuild it from the run's identities, then check it: every decoded record must
    be a real device, and no device may have more scored records at the observer than it posted. Returns
    (decode function, how) or (None, reason)."""
    idt = r["identities"]
    ids = np.asarray(idt["id"], np.int64)
    real = ids[np.asarray(idt["real"])]
    active = (np.asarray(idt["captures"]) > 0) | (np.asarray(idt.get("decoys", 0)) > 0) | (np.asarray(idt.get("packets", 0)) > 0)
    obs = r["vantages"].get("observer")
    for how, pres in (("identities with a transaction or a packet", active), ("every identity", np.ones(ids.size, bool))):
        labels = np.unique(ids[pres])
        rng = np.random.default_rng([F.SHUFFLE_SEED, list(F.REG).index(cid), int(R), int(r["run"])])
        perm = labels[rng.permutation(labels.size)]
        order = np.argsort(perm)
        sperm = perm[order]

        def decode(y, labels=labels, order=order, sperm=sperm):
            y = np.asarray(y, np.int64)
            i = np.searchsorted(sperm, y)
            ok = (i < sperm.size) & (sperm[np.minimum(i, sperm.size - 1)] == y)
            return np.where(ok, labels[order[np.minimum(i, sperm.size - 1)]], -1)
        good = True
        for v, t in r["vantages"].items():
            if "dev" in t and not np.isin(decode(t["dev"]), real).all():
                good = False
                break
        if good and obs is not None and "records" in idt:
            n = np.bincount(np.searchsorted(ids, decode(obs["dev"])), minlength=ids.size)
            good = bool((n <= np.asarray(idt["records"])).all())
        if good:
            return decode, how
    return None, "no rebuilt permutation decodes every record to a real device"


def stage_a(head, lights_ok, tabs_seen, missing):
    """Stage A as a row: (1) the device behind every scored record, (2) each real device's realized rate and sessions."""
    return dict(kind="stage_a", cell=head[0], R=head[1], device_label="yes" if not missing["dev"] else "no",
                device_label_missing=sorted(missing["dev"]), rate_and_sessions="yes" if not missing["idt"] else "no",
                rate_and_sessions_missing=sorted(missing["idt"]), sessions_defined=lights_ok, vantage_tables=sorted(tabs_seen))


def cell_groups(out, name):
    """Every row of one raw file. Returns (rows, peak memory in GB)."""
    p = RN.raw_path(out, name)
    occ, light, head = {}, {}, None
    missing = dict(dev=set(), idt=set())
    hows = set()
    tabs = _tables()
    tabs_seen = set()
    for r in F._stream(p):
        run = int(r["run"])
        occ[run] = occ.get(run, 0) + 1
        if head is None:
            head = (r["cell"], r["R"])
        idt = r.get("identities")
        need = ("id", "real", "captures", "hours", "sess")
        if idt is None:
            missing["idt"].add("identities")
        else:
            missing["idt"].update(k for k in need if k not in idt)
        for v in tabs:
            t = r.get("vantages", {}).get(v)
            if t is None:
                continue
            tabs_seen.add(v)
            if "dev" not in t:
                missing["dev"].add(f"vantages['{v}']['dev']")
        if idt is not None and not missing["idt"]:
            light[run] = dict(run=run, identities=_light(idt))
            if not missing["dev"]:
                dec, how = label_map(r, head[0], head[1])
                if dec is None:
                    missing["dev"].add(f"the map from vantages[...]['dev'] (relabeled) to the source id, run {run}: {how}")
                else:
                    hows.add(how)
    if head is None:
        return [], F.peak_rss_gb()
    cid, R = head
    sess_ok = bool(light) and all((np.asarray(x["identities"]["sess"])[x["identities"]["real"]] >= 0).all() for x in light.values())
    rows = [stage_a(head, sess_ok, tabs_seen, missing)]
    rows[0]["label_map"] = sorted(hows)
    if missing["dev"] or missing["idt"]:
        return rows, F.peak_rss_gb()

    runs = sorted(light)
    lights = [light[k] for k in runs]
    gsets = F._group_sets(lights)
    cut = gsets[CORE[0]][1]
    # per device: realized rate, sessions, its decile and top-share flags, tertile index (pooled cut points)
    rate_all = np.concatenate([x["identities"]["captures"][x["identities"]["real"]] / x["identities"]["hours"] for x in lights])
    dec_cut = np.quantile(rate_all, np.arange(1, 10) / 10)
    top_cut = dict(top5=float(np.quantile(rate_all, 0.95)), top1=float(np.quantile(rate_all, 0.99)))

    def dev_info(x):
        idt = x["identities"]
        m = np.asarray(idt["real"])
        ids = np.asarray(idt["id"])[m]
        rate = np.asarray(idt["captures"])[m] / idt["hours"]
        sess = np.asarray(idt["sess"])[m]
        ter = np.where(rate <= cut["c1"], 0, np.where(rate <= cut["c2"], 1, 2))
        dec = np.searchsorted(dec_cut, rate, side="left")      # decile 0..9 (a rate on a cut point goes below it)
        recs = np.asarray(idt.get("records", np.zeros(m.size)))[m]
        drec = np.asarray(idt.get("decoy_records", np.zeros(m.size)))[m]
        return dict(ids=ids, rate=rate, sess=sess, ter=ter, dec=dec, recs=recs, drec=drec, hours=idt["hours"])

    info = {x["run"]: dev_info(x) for x in lights}
    # group definitions as (name, per-device mask function); the core five use _group_sets' own sets
    core = {g: gsets[g][0] for g in CORE if g in gsets}
    extra = []
    for ti, tn in enumerate(("tertile 1 (low)", "tertile 2", "tertile 3 (high)")):
        for sv, sn in ((1, "sessions"), (0, "no sessions")):
            extra.append(("cross", f"{tn}, {sn}", lambda d, ti=ti, sv=sv: (d["ter"] == ti) & (d["sess"] == sv)))
    for k in range(10):
        extra.append(("decile", f"decile {k + 1}", lambda d, k=k: d["dec"] == k))
    extra.append(("top", "top 5% by realized rate", lambda d: d["rate"] > top_cut["top5"]))
    extra.append(("top", "top 1% by realized rate", lambda d: d["rate"] > top_cut["top1"]))
    extra.append(("top", "the other 95%", lambda d: d["rate"] <= top_cut["top5"]))

    # pass 2: per run and table, the per-device counts of rows, right decisions and the chance sum
    seen = {}
    per = {v: {} for v in tabs}                               # v -> run -> (ids, rows, right, rand) per device
    for r in F._stream(p):
        run = int(r["run"])
        seen[run] = seen.get(run, 0) + 1
        if seen[run] != occ[run] or run not in info:
            continue
        d = info[run]
        decode, _ = label_map(r, cid, R)
        for v in tabs:
            t = r["vantages"].get(v)
            if t is None:
                continue
            dev = decode(t["dev"])
            idx = np.searchsorted(d["ids"], dev)
            n = d["ids"].size
            rows_ = np.bincount(idx, minlength=n).astype(float)
            right = np.bincount(idx, weights=np.asarray(t["dev_v_correct"], float), minlength=n)
            rand = np.bincount(idx, weights=np.asarray(t["dev_v_rand"], float), minlength=n)
            per[v][run] = (rows_, right, rand)
    runs = [k for k in runs if all(k in per[v] for v in tabs_seen)]

    def group_row(kind, gname, label, v, mask_of, rng_key):
        num, den, ch, nr = [], [], [], []
        ndev = 0
        for k in runs:
            m = mask_of(k)
            rows_, right, rand = per[v][k]
            ndev += int(m.sum())
            den.append(rows_[m].sum())
            num.append(right[m].sum())
            ch.append(rand[m].sum())
            nr.append(k)
        num, den, ch = np.array(num), np.array(den), np.array(ch)
        has = den > 0
        tot_den = sum(per[v][k][0].sum() for k in runs)
        tot_num = sum(per[v][k][1].sum() for k in runs)
        if has.sum() == 0:
            rate = lo = hi = math.nan
        else:
            rate, lo, hi = AN.cluster_boot(num[has], den[has], np.random.default_rng(F._seed(BOOT_SEED, *rng_key)))
        right, dec = int(num.sum()), int(den.sum())
        return dict(kind=kind, cell=cid, R=R, vantage=label, group=gname, runs=int(has.sum()), devices=ndev, decisions=dec,
                    right=right, rate=rate, lo=lo, hi=hi, chance=float(ch.sum() / dec) if dec else math.nan,
                    share_records=dec / tot_den if tot_den else math.nan, share_right=right / tot_num if tot_num else math.nan,
                    stable=right >= AN.MIN_EACH and dec - right >= AN.MIN_EACH,
                    _per_run=dict(run=[int(x) for x in nr], num=num.tolist(), den=den.tolist()))

    def core_mask(g):
        return lambda k: np.isin(info[k]["ids"], np.fromiter(core[g][k], np.int64, len(core[g][k])))

    for v, labels in tabs.items():
        if v not in tabs_seen:
            continue
        for label in labels:
            # the whole cell, then the five core groups
            rows.append(group_row("group", "all", label, v, lambda k: np.ones(info[k]["ids"].size, bool), (cid, R, label, "all")))
            for g in CORE:
                if g in core and (g in TERTILES or sess_ok):
                    rows.append(group_row("group", g, label, v, core_mask(g), (cid, R, label, g)))
            if label in DETAIL:
                for kind, gname, f in extra:
                    if kind == "cross" and not sess_ok:
                        continue
                    rows.append(group_row(kind, gname, label, v, lambda k, f=f: f(info[k]), (cid, R, label, gname)))
                rows.append(_concentration(cid, R, label, v, per, info, runs))
    rows += _cover(cid, R, info, runs, sess_ok)
    for r in rows:
        r.setdefault("cut_points_per_hour", dict(cut, deciles=dec_cut.tolist(), **top_cut))
        r.setdefault("population", F.chance_note(F.config(cid, R)))
    return rows, F.peak_rss_gb()


def _concentration(cid, R, label, v, per, info, runs):
    """How the right decisions spread over the cell's real devices (every run's devices pooled)."""
    rows_, right, rate = [], [], []
    for k in runs:
        a, b, _ = per[v][k]
        rows_.append(a)
        right.append(b)
        rate.append(info[k]["rate"])
    rows_, right, rate = np.concatenate(rows_), np.concatenate(right), np.concatenate(rate)
    tot = right.sum()
    order = np.argsort(-right, kind="stable")
    n = right.size

    def top_share(q):
        k = max(1, int(math.ceil(q * n)))
        return float(right[order][:k].sum() / tot) if tot else math.nan
    has = rows_ >= MIN_DEV_RECORDS
    nr = np.where(rows_ > 0, right / np.maximum(rows_, 1), np.nan)
    from scipy.stats import spearmanr
    if has.sum() > 2:
        res = spearmanr(rate[has], nr[has])
        rho = getattr(res, "statistic", getattr(res, "correlation", math.nan))
    else:
        rho = math.nan
    q = (lambda p_: float(np.nanpercentile(nr[has], p_)) if has.any() else math.nan)
    return dict(kind="concentration", cell=cid, R=R, vantage=label, devices=int(n), devices_with_records=int((rows_ > 0).sum()),
                devices_named=int((right > 0).sum()), share_named=float((right > 0).sum() / max((rows_ > 0).sum(), 1)),
                share_right_top1=top_share(0.01), share_right_top5=top_share(0.05), share_right_top10=top_share(0.10),
                min_records=MIN_DEV_RECORDS, devices_min_records=int(has.sum()),
                naming_p50=q(50), naming_p90=q(90), naming_p99=q(99), naming_max=float(np.nanmax(nr[has])) if has.any() else math.nan,
                share_half_or_more=float((nr[has] >= 0.5).mean()) if has.any() else math.nan,
                spearman_rate_naming=float(rho) if rho is not None else math.nan)


def _cover(cid, R, info, runs, sess_ok):
    """Per tertile (and all): real records and rule 1 decoy records an hour per device, and the decoy share."""
    out = []
    for gi, gname in [(None, "all")] + list(enumerate(TERTILES)):
        rec = drec = hrs = 0.0
        ndev = 0
        rate = []
        for k in runs:
            d = info[k]
            m = np.ones(d["ids"].size, bool) if gi is None else d["ter"] == gi
            rec += d["recs"][m].sum()
            drec += d["drec"][m].sum()
            hrs += d["hours"] * m.sum()
            ndev += int(m.sum())
            rate.append(d["rate"][m])
        rate = np.concatenate(rate) if rate else np.zeros(0)
        out.append(dict(kind="cover", cell=cid, R=R, group=gname, devices=ndev, realized_rate_mean=float(rate.mean()) if rate.size else math.nan,
                        records_per_hour=rec / hrs if hrs else math.nan, decoy_records_per_hour=drec / hrs if hrs else math.nan,
                        decoy_share=drec / (rec + drec) if rec + drec else math.nan))
    return out


# =========================================================================== across cells
def sum_checks(rows, tables_f):
    """The tertiles add up to the cell (counts and the record-weighted rate), and the cell's counts equal TABLES_F.json."""
    e1 = {(r["cell"], float(r["R"]), r["vantage"]): r for r in tables_f if r["kind"] == "e1"}
    g = {}
    for r in rows:
        if r["kind"] == "group":
            g[(r["cell"], float(r["R"]), r["vantage"], r["group"])] = r
    out = []
    for (cid, R, label, gname), a in sorted(g.items()):
        if gname != "all":
            continue
        ts = [g.get((cid, R, label, t)) for t in TERTILES]
        ok_parts = all(t is not None for t in ts)
        right = sum(t["right"] for t in ts) if ok_parts else -1
        dec = sum(t["decisions"] for t in ts) if ok_parts else -1
        weighted = sum(t["rate"] * t["decisions"] for t in ts if t["decisions"]) / dec if ok_parts and dec > 0 else math.nan
        ref = e1.get((cid, R, label))
        row = dict(kind="sum_check", cell=cid, R=R, vantage=label, tertile_right=right, tertile_decisions=dec,
                   cell_right=a["right"], cell_decisions=a["decisions"], cell_rate=a["rate"], tertile_weighted_rate=weighted,
                   tables_f_right=None if ref is None else ref["right"], tables_f_decisions=None if ref is None else ref["decisions"],
                   tables_f_rate=None if ref is None else ref["rate"])
        row["tertiles_add_up"] = bool(ok_parts and right == a["right"] and dec == a["decisions"]
                                      and abs(weighted - a["rate"]) < 1e-12)
        row["equals_tables_f"] = None if ref is None else bool(ref["right"] == a["right"] and ref["decisions"] == a["decisions"])
        out.append(row)
    return out


def r1_checks(rows, tables_f):
    """At R = 1 the per-device code must give the counts of the F1 tables' own group rows (a group of runs there)."""
    old = {(r["cell"], r["vantage"], r["group"]): r for r in tables_f if r["kind"] == "e1_group" and float(r["R"]) == 1}
    out = []
    for r in rows:
        if r["kind"] != "group" or float(r["R"]) != 1 or r["group"] not in CORE:
            continue
        o = old.get((r["cell"], r["vantage"], r["group"]))
        if o is None:
            continue
        ok = o["right"] == r["right"] and o["decisions"] == r["decisions"]
        out.append(dict(kind="r1_check", cell=r["cell"], R=1, vantage=r["vantage"], group=r["group"], right=r["right"],
                        decisions=r["decisions"], runs=r["runs"], old_right=o["right"], old_decisions=o["decisions"],
                        old_runs=o["runs"], equal=bool(ok)))
    return out


def on_minus_off(rows):
    """Each group's rate with the mechanism on minus off, paired by run id: both cells use the same evaluation seed for a
    run id. Each cell keeps its own cut points."""
    g = {(r["cell"], float(r["R"]), r["vantage"], r["group"]): r for r in rows
         if r["kind"] in ("group", "cross", "decile", "top") and r["vantage"] in DETAIL}
    out = []
    for on, off in PAIRS:
        for (cid, R, label, gname), a in sorted(g.items()):
            if cid != on or (off, R, label, gname) not in g:
                continue
            b = g[(off, R, label, gname)]
            pa = dict(zip(a["_per_run"]["run"], zip(a["_per_run"]["num"], a["_per_run"]["den"])))
            pb = dict(zip(b["_per_run"]["run"], zip(b["_per_run"]["num"], b["_per_run"]["den"])))
            common = sorted(set(pa) & set(pb))
            if not common:
                continue
            na, da = np.array([pa[k][0] for k in common]), np.array([pa[k][1] for k in common])
            nb, db = np.array([pb[k][0] for k in common]), np.array([pb[k][1] for k in common])
            est = na.sum() / max(da.sum(), 1e-12) - nb.sum() / max(db.sum(), 1e-12)
            rng = np.random.default_rng(F._seed(BOOT_SEED, "diff", on, off, R, label, gname))
            idx = rng.integers(0, len(common), (AN.BOOT, len(common)))
            bs = na[idx].sum(1) / np.maximum(da[idx].sum(1), 1e-12) - nb[idx].sum(1) / np.maximum(db[idx].sum(1), 1e-12)
            lo, hi = np.percentile(bs, [2.5, 97.5])
            out.append(dict(kind="on_minus_off", on=on, off=off, R=R, vantage=label, group=gname, on_rate=a["rate"],
                            off_rate=b["rate"], diff=float(est), lo=float(lo), hi=float(hi), runs=len(common)))
    return out


# =========================================================================== rendering
def _p(x, lo=None, hi=None):
    if x is None or not np.isfinite(x):
        return "n/a"
    s = f"{100 * x:.2f}%"
    if lo is not None and np.isfinite(lo):
        s += f" [{100 * lo:.2f}%, {100 * hi:.2f}%]"
    return s


def _cell_order(c):
    return (0, HEAD.index(c)) if c in HEAD else (1, list(F.REG).index(c) if c in F.REG else 99)


def render(rows, info):
    L = []
    say = L.append
    say("# F1 groups at R = 100 and R = 300\n")
    say("Built from the raw outputs of the F1 full run by `python -m sna.fgroups` (`sna/fgroups.py`). Read only: no "
        "simulation and no rerun. These tables are new. They do not replace `TABLES_F.md` or `TABLES_F.json`.\n")
    say("## Definitions\n")
    say("- **At R = 1** a run has one real device, so the F1 tables group whole runs.")
    say("- **At R = 100 and R = 300** a run has about 103 and 308 real devices. Each scored record goes to its own device's group.")
    say("- **Realized rate:** a real device's captures over its run's horizon, in an hour.")
    say("- **Rate tertiles:** cut points over the cell's real devices, pooled over all runs, by realized rate (sna/f.py, `_group_sets`). "
        "Tertile 1 is at or below the first cut point, tertile 3 above the second.")
    say("- **Sessions:** the device's own sessions flag. W0 cells have no sessions, so they get no sessions rows.")
    say("- **Deciles, top 5% and top 1%:** cut points over the same pooled devices.")
    say("- **Rows of a vantage:** all of the vantage's records, as in F1's E1-style rows. For the node vantages, that is every "
        "node's view of every record.")
    say("- **Interval:** 95%, resampling whole runs (runs with records in the group), as the existing tables.")
    say("- **Unstable:** fewer than 50 right or 50 wrong decisions.")
    say("- **Shares:** the group's share of the cell's records and of its right decisions, at that vantage.")
    say("- **Runs:** the runs with at least one record in the group. **Devices:** the group's real devices over all runs, "
        "with or without records.")
    say("- **The JSON file** also holds the R = 1 rows this code builds for the R = 1 check.\n")
    if info:
        say(f"Code commit of the run: `{info.get('code_commit', 'n/a')}`. Seed set: {info.get('seed_set', 'n/a')}.\n")

    sa = [r for r in rows if r["kind"] == "stage_a"]
    say("## Stage A: what the raw files hold\n")
    say("The vantage tables store each record's device relabeled through the run's tie-break permutation "
        "(attacks.compute, `_relabel`). The permutation is rebuilt from its seed and the run's identities, and checked: "
        "every decoded record is a real device, and no device has more scored records than it posted.\n")
    say("| Cell | R | Device behind every scored record | Realized rate and sessions | Sessions defined | Permutation rebuilt over | Missing |")
    say("|---|---|---|---|---|---|---|")
    for r in sorted(sa, key=lambda r: (float(r["R"]), _cell_order(r["cell"]))):
        miss = ", ".join(r["device_label_missing"] + r["rate_and_sessions_missing"]) or "none"
        say(f"| `{r['cell']}` | {r['R']:g} | {r['device_label']} | {r['rate_and_sessions']} | {'yes' if r['sessions_defined'] else 'no'} | {'; '.join(r.get('label_map', [])) or 'n/a'} | {miss} |")
    say("")

    sc = [r for r in rows if r["kind"] == "sum_check"]
    say("## Sum check\n")
    say("The three tertiles must add up to the cell: the same right decisions and records, so the record-weighted tertile "
        "rate equals the cell's rate. The cell's counts must equal the E1-style rows of `TABLES_F.json`.\n")
    say("| Cell | R | Vantage | Cell rate | Tertiles, weighted | TABLES_F.json | Add up | Equal to TABLES_F |")
    say("|---|---|---|---|---|---|---|---|")
    for r in sorted(sc, key=lambda r: (float(r["R"]), _cell_order(r["cell"]))):
        tf = "n/a" if r["tables_f_rate"] is None else _p(r["tables_f_rate"])
        say(f"| `{r['cell']}` | {r['R']:g} | {r['vantage']} | {_p(r['cell_rate'])} ({r['cell_right']} of {r['cell_decisions']}) | "
            f"{_p(r['tertile_weighted_rate'])} | {tf} | {'yes' if r['tertiles_add_up'] else 'NO'} | "
            f"{'n/a' if r['equals_tables_f'] is None else ('yes' if r['equals_tables_f'] else 'NO')} |")
    say("")

    rc = [r for r in rows if r["kind"] == "r1_check"]
    if rc:
        say("## R = 1 check\n")
        say(f"At R = 1 this code's per-device groups must give the counts of the F1 tables' own group rows. "
            f"{sum(r['equal'] for r in rc)} of {len(rc)} rows are equal.\n")
        bad = [r for r in rc if not r["equal"]]
        if bad:
            say("| Cell | Vantage | Group | Here | F1 tables |")
            say("|---|---|---|---|---|")
            for r in bad:
                say(f"| `{r['cell']}` | {r['vantage']} | {r['group']} | {r['right']} of {r['decisions']}, {r['runs']} runs | "
                    f"{r['old_right']} of {r['old_decisions']}, {r['old_runs']} runs |")
            say("")

    def grp_table(sel, title, note=None):
        rs = [r for r in rows if sel(r)]
        if not rs:
            return
        say(title + "\n")
        if note:
            say(note + "\n")
        say("| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |")
        say("|---|---|---|---|---|---|---|---|---|---|---|---|")
        for r in rs:
            un = "" if r["stable"] else ", unstable"
            say(f"| `{r['cell']}` | {r['R']:g} | {r['vantage']} | {r['group']} | {r['runs']} | {r['devices']} | {r['decisions']} | "
                f"{r['right']} | {_p(r['rate'], r['lo'], r['hi'])}{un} | {_p(r['chance'])} | {_p(r['share_records'])} | {_p(r['share_right'])} |")
        say("")

    Rs = sorted({float(r["R"]) for r in rows if r["kind"] == "group" and float(r["R"]) != 1})
    cells = sorted({r["cell"] for r in rows if r["kind"] == "group"}, key=_cell_order)
    say("## Group rows: passive observer and content server\n")
    for R in Rs:
        for c in cells:
            grp_table(lambda r, R=R, c=c: r["kind"] == "group" and float(r["R"]) == R and r["cell"] == c and r["vantage"] in DETAIL,
                      f"### `{c}`, R = {R:g}")
    say("## High tertile: its share of records and of right decisions\n")
    say("| Cell | R | Vantage | Rate, high tertile | Rate, whole cell | Share of records | Share of right |")
    say("|---|---|---|---|---|---|---|")
    for R in Rs:
        for c in cells:
            for v in DETAIL:
                h = [r for r in rows if r["kind"] == "group" and r["cell"] == c and float(r["R"]) == R and r["vantage"] == v
                     and r["group"] == TERTILES[2]]
                a = [r for r in rows if r["kind"] == "group" and r["cell"] == c and float(r["R"]) == R and r["vantage"] == v
                     and r["group"] == "all"]
                if h and a:
                    h, a = h[0], a[0]
                    say(f"| `{c}` | {R:g} | {v} | {_p(h['rate'], h['lo'], h['hi'])} | {_p(a['rate'], a['lo'], a['hi'])} | "
                        f"{_p(h['share_records'])} | {_p(h['share_right'])} |")
    say("")
    say("## Tertile by sessions\n")
    for R in Rs:
        for c in cells:
            grp_table(lambda r, R=R, c=c: r["kind"] == "cross" and float(r["R"]) == R and r["cell"] == c,
                      f"### `{c}`, R = {R:g}")
    say("## Realized-rate deciles, top 5% and top 1%\n")
    for R in Rs:
        for c in cells:
            grp_table(lambda r, R=R, c=c: r["kind"] in ("decile", "top") and float(r["R"]) == R and r["cell"] == c,
                      f"### `{c}`, R = {R:g}")
    con = [r for r in rows if r["kind"] == "concentration" and float(r["R"]) != 1]
    if con:
        say("## Concentration over devices\n")
        say(f"Every real device of the cell, all runs pooled. Naming rate: a device's right decisions over its rows. The "
            f"naming-rate columns and the rank correlation use devices with at least {MIN_DEV_RECORDS} rows.\n")
        say("| Cell | R | Vantage | Devices | Named at least once | Right held by top 1% / 5% / 10% of devices | "
            "Naming rate p50 / p90 / p99 / max | Devices named on half their rows or more | Rank correlation, realized rate and naming rate |")
        say("|---|---|---|---|---|---|---|---|---|")
        for r in sorted(con, key=lambda r: (float(r["R"]), _cell_order(r["cell"]), r["vantage"])):
            say(f"| `{r['cell']}` | {r['R']:g} | {r['vantage']} | {r['devices']} | {r['devices_named']} ({_p(r['share_named'])} of those with rows) | "
                f"{_p(r['share_right_top1'])} / {_p(r['share_right_top5'])} / {_p(r['share_right_top10'])} | "
                f"{_p(r['naming_p50'])} / {_p(r['naming_p90'])} / {_p(r['naming_p99'])} / {_p(r['naming_max'])} | "
                f"{_p(r['share_half_or_more'])} | {r['spearman_rate_naming']:.3f} |")
        say("")
    om = [r for r in rows if r["kind"] == "on_minus_off" and float(r["R"]) != 1]
    if om:
        say("## Mechanism on minus mechanism off, by group\n")
        say("Paired by run id: both cells use the same evaluation seed for a run id. Each cell keeps its own cut points. "
            "The interval resamples run ids, the same ids in both cells.\n")
        say("| On | Off | R | Vantage | Group | On | Off | On minus off |")
        say("|---|---|---|---|---|---|---|---|")
        for r in om:
            say(f"| `{r['on']}` | `{r['off']}` | {r['R']:g} | {r['vantage']} | {r['group']} | {_p(r['on_rate'])} | {_p(r['off_rate'])} | "
                f"{100 * r['diff']:+.2f} [{100 * r['lo']:+.2f}, {100 * r['hi']:+.2f}] points |")
        say("")
    cv = [r for r in rows if r["kind"] == "cover" and float(r["R"]) != 1]
    if cv:
        say("## Decoy cover by tertile\n")
        say("Per real device, over the run's horizon: real records and rule 1 decoy records an hour, and the decoys' share.\n")
        say("| Cell | R | Group | Devices | Mean realized rate | Real records an hour | Decoy records an hour | Decoy share |")
        say("|---|---|---|---|---|---|---|---|")
        for r in sorted(cv, key=lambda r: (float(r["R"]), _cell_order(r["cell"]))):
            say(f"| `{r['cell']}` | {r['R']:g} | {r['group']} | {r['devices']} | {r['realized_rate_mean']:.2f} | "
                f"{r['records_per_hour']:.2f} | {r['decoy_records_per_hour']:.2f} | {_p(r['decoy_share'])} |")
        say("")
    say("## Group rows: every vantage\n")
    for R in Rs:
        for c in cells:
            grp_table(lambda r, R=R, c=c: r["kind"] == "group" and float(r["R"]) == R and r["cell"] == c,
                      f"### `{c}`, R = {R:g}")
    say("## What the raw files cannot give\n")
    say("- **Volume rank in the hour before a batch.** The raw files keep each record's device and outcome, not its publish "
        "time or the packets each identity sent each hour, so the batch-by-batch analysis of `check_f1_skip.py` cannot be "
        "built from them.")
    return "\n".join(L) + "\n"


# =========================================================================== command line
def _job(out, name):
    t = time.time()
    rows, peak = cell_groups(out, name)
    return name, rows, time.time() - t, peak


def build(out, cells=None, Rs=(100, 300), workers=4, r1_check=True):
    out = Path(out)
    tables_f = json.loads((out / "TABLES_F.json").read_text()) if (out / "TABLES_F.json").exists() else []
    info = json.loads((out / "run_info.json").read_text()) if (out / "run_info.json").exists() else {}
    want_R = [float(R) for R in Rs] + ([1.0] if r1_check else [])
    names = []
    for p in sorted((out / "raw").glob("f__F1_*.pkl.gz")):
        name = p.name[:-len(".pkl.gz")]
        _, cid, rr = name.split("__")
        if (cells is None or cid in cells) and float(rr[1:]) in want_R:
            names.append(name)
    if not names:
        raise SystemExit(f"no F1 raw files for these cells and R under {out / 'raw'}")
    log, rows = [], []
    if workers <= 0:                                       # in this process (tests): peak memory is the process's so far
        done = map(_job, [out] * len(names), names)
        ex = None
    else:
        ex = ProcessPoolExecutor(max(1, min(workers, len(names))), max_tasks_per_child=1)
        done = ex.map(_job, [out] * len(names), names)
    try:
        for name, rs, secs, peak in done:
            rows += rs
            log.append(f"{name}  {secs:.0f} s  peak memory {peak:.2f} GB")
            print(log[-1], flush=True)
    finally:
        if ex is not None:
            ex.shutdown()
    rows += sum_checks([r for r in rows if float(r["R"]) != 1], tables_f)
    if r1_check:
        rows += r1_checks(rows, tables_f)
    rows += on_minus_off(rows)
    head = "Group tables (sna/fgroups.py), one cell per process: seconds and peak memory.\n"
    fails = [r for r in rows if r["kind"] == "stage_a" and (r["device_label"] != "yes" or r["rate_and_sessions"] != "yes")]
    fails += [r for r in rows if r["kind"] == "sum_check" and (not r["tertiles_add_up"] or r["equals_tables_f"] is False)]
    fails += [r for r in rows if r["kind"] == "r1_check" and not r["equal"]]
    if fails:
        msg = ["STOPPED: a check failed. No table was written."] + [json.dumps(r, default=str) for r in fails]
        (out / LOG_NAME).write_text(head + "\n".join(log) + "\n\n" + "\n".join(msg) + "\n")
        print("\n".join(msg), flush=True)
        return 1
    clean = [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]
    for sfx in (".md", ".json"):
        if (out / (OUT_STEM + sfx)).exists():
            raise SystemExit(f"{out / (OUT_STEM + sfx)} exists; this command never writes over a table file")
    (out / (OUT_STEM + ".json")).write_text(json.dumps(clean, indent=1, default=str))
    (out / (OUT_STEM + ".md")).write_text(render(clean, info))
    nsum = sum(r["kind"] == "sum_check" for r in rows)
    nr1 = sum(r["kind"] == "r1_check" for r in rows)
    (out / LOG_NAME).write_text(head + "\n".join(log) + f"\n\nStage A: every cell yes. Sum checks: {nsum} of {nsum} pass. "
                                f"R = 1 checks: {nr1} of {nr1} equal.\n")
    print(f"wrote {OUT_STEM}.md, {OUT_STEM}.json and {LOG_NAME}", flush=True)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m sna.fgroups", description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True, help="the F1 results folder, holding raw/ and TABLES_F.json")
    ap.add_argument("--cells", nargs="*", help="F1 cells (default: every F1 cell with a raw file)")
    ap.add_argument("--R", nargs="*", type=float, default=[100, 300])
    ap.add_argument("--workers", type=int, default=4, help="cells built at once, each in its own process (0: in this process)")
    ap.add_argument("--no-r1-check", action="store_true", help="skip the R = 1 check against the F1 tables' group rows")
    a = ap.parse_args(argv)
    return build(a.out, a.cells, a.R, a.workers, not a.no_r1_check)


if __name__ == "__main__":
    sys.exit(main())
