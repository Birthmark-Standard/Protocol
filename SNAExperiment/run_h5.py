"""H5: every photo waits for a mark that comes every 6 hours. The design and the predictions are in PREDICTIONS_H5.md. The cells are
the last five of sna/h.py.

    python run_h5.py                 runs the cells into results/H5 and writes the tables. It goes on from the finished runs when it is
                                     started again. It refuses to start if PREDICTIONS_H5.md is missing or not committed
    python run_h5.py --dry           5 runs of every crowd on dry-run seeds, in results/H5_dry_run, and what the full run needs
    python run_h5.py --tables        only the tables, from the finished runs (with --dry: of the dry run)

The four 7-day cells and H2_delay_off5_7d, the 24-hour setting, have the same captures run by run. The tables set them side by side and
resample the runs in pairs. The runs of H2_delay_off5_7d are read from the raw files of the H series or of check_h.py linkconf, which
are not in the repository. Where they are missing, the cell is run again. Its rates must equal those in results/H/tables/h.json, or
nothing is written."""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np                                                     # noqa: E402

import check_h as CH                                                   # noqa: E402
import run_h4 as R4                                                    # noqa: E402
from sna import gscore as GS, h as H, runner as RN                     # noqa: E402

ROOT = Path(__file__).resolve().parent
OUT, PREDICTIONS = ROOT / "results" / "H5", ROOT / "PREDICTIONS_H5.md"
D24, SINGLE = "H2_delay_off5_7d", "H5_seg6_single"
PAIRS = (("H5_now_off5_7d", "H5_seg6_off5_7d", "outages of 2 hours"), ("H5_now_long_7d", "H5_seg6_long_7d", "outages of 8 hours"))
DRY_RUNS, BOOT, BOOT_SEED = 5, 2000, 24_200_000
pc = R4.pc


def n_runs(cid, N, dry):
    return DRY_RUNS if dry else H.REG[cid].runs_at(N)


def setting24(out, N, n, dry):
    """The runs of the 24-hour setting, or None if they must be run."""
    if dry:
        return R4.runs_of(out, D24, N, n)
    return R4.runs_of(ROOT / "results" / "H", D24, N, n) or CH.link_load(D24, N) or R4.runs_of(out, D24, N, n)


def execute(out, dry, workers, memory, say):
    kw = dict(runs=DRY_RUNS if dry else None, workers=workers, dry=dry, tables=False, memory=memory, say=say, label=None if dry else "H5, full run")
    failed = H.run(out, exps=["H5"], **kw)
    todo = [N for N in H.REG[D24].Ns if setting24(out, N, n_runs(D24, N, dry), dry) is None]
    if todo:
        say(f"h5: {D24} is run for the comparison, with {', '.join(map(str, todo))} devices")
        failed.update(H.run(out, cells=[D24], Ns=todo, **kw))
    return failed


def resamples(N, n):
    b = np.random.default_rng([BOOT_SEED, N]).integers(0, n, (BOOT, n))
    return np.stack([np.bincount(q, minlength=n) for q in b]).astype(float)


def times(raw):
    """Capture to publication in hours, over all scored records, and the captures that did not publish."""
    x = np.concatenate([(r["us"][r["batch"]] - r["t0"]) for r in raw]) / 3600
    return dict(median=float(np.median(x)), p95=float(np.percentile(x, 95)), mean=float(x.mean()), longest=float(x.max()), records=int(x.size),
                lost=int(sum(r["traffic"]["lost"] for r in raw)), waiting=int(sum(r["traffic"]["waiting"] for r in raw)))


def peaks(raw):
    """The busiest 10 minutes in the 6 hours after each of 12:05, 18:05, 0:05 and 6:05, against the average over the day."""
    out = {}
    for role in H.ROLES:
        p = sum(r["load"][role]["profile"] for r in raw).reshape(-1, 10).sum(1)
        out[role] = [float(x) for x in p.reshape(4, 36).max(1) / p.mean()]
    return out


def crowd(a):
    """Every row of one crowd: the 7-day cells."""
    out, N, dry = a
    cells = [c for p in PAIRS for c in p[:2]]
    n = n_runs(cells[0], N, dry)
    recs = {c: R4.runs_of(out, c, N, n) for c in cells}
    old = setting24(out, N, n, dry)
    if old is None or any(r is None for r in recs.values()):
        return N, None, [], {}
    bad = [] if dry else CH.link_reproduces(D24, N, old)[1]
    for c, R in recs.items():
        if any(not np.array_equal(x["rate"], y["rate"]) for x, y in zip(R, old)):
            bad.append(f"{c}, {N} devices: a run has other captures than its partner in {D24}")
        if "_off5_" in c and any(not np.array_equal(x["missed"], y["missed"]) for x, y in zip(R, old)):
            bad.append(f"{c}, {N} devices: a run has other outages than its partner in {D24}")
    if any(not np.array_equal(x["missed"], y["missed"]) for now, seg, _ in PAIRS for x, y in zip(recs[now], recs[seg])):
        bad.append(f"{N} devices: two cells of a pair have other outages")
    M, rows, per = resamples(N, n), [], {}
    for c, R in recs.items():
        raw = RN.load(out, H.rec_name(c, N))
        raw = sorted(raw, key=lambda r: r["run"])[:n]
        extra = dict(time=times(raw), peak=peaks(raw))
        for v in R[0]["linked"]:
            for K in R[0]["linked"][v]:
                s, own = CH.link_stats(R, v, K, M), R4.counts(R, v, K)
                s["over10"] = {k: s["over10"][k] for k in ("devices", "own_guesses", "own_named", "random_pick")}
                s["top"] = [t for t in s["top"] if t["share"] in R4.TOPS]
                per[f"{c}|{N}|{v}|{K}"] = [[int(x) for x in q] for q in own]
                now = next((p[0] for p in PAIRS if p[1] == c), None)
                beside = {}
                if now:
                    for name, other in ((now, recs[now]),) + (((D24, old),) if "_off5_" in c else ()):
                        q = R4.counts(other, v, K)
                        per[f"{name}|{N}|{v}|{K}"] = [[int(x) for x in z] for z in q]
                        beside[name] = dict(right=CH.boot_ratio(M, *q), difference=R4.difference(M, own, q))
                rows.append(dict(kind="linked", cell=c, N=N, runs=n, vantage=v, K=K, guess=1.0 / N, **s, beside=beside))
        rows.append(dict(kind="cell", cell=c, N=N, runs=n, **extra))
    return N, bad, rows, per


def single(a):
    out, N, dry = a
    n = n_runs(SINGLE, N, dry)
    if not RN.raw_path(out, H.rec_name(SINGLE, N)).exists():
        return []
    raw = sorted(RN.load(out, H.rec_name(SINGLE, N)), key=lambda r: r["run"])[:n]
    if len(raw) < n:
        return []
    M, rows = resamples(N, n), []
    for v in raw[0]["v"]:
        t = [GS.tally(r, v) for r in raw]
        x = CH.boot_ratio(M, [q[1][:N].sum() for q in t], [q[0][:N].sum() for q in t])
        rows.append(dict(kind="single", cell=SINGLE, N=N, runs=n, vantage=v, guess=1.0 / N, guesses=int(sum(q[0][:N].sum() for q in t)), named=x, times_guess=[y * N for y in x]))
    return rows + [dict(kind="cell", cell=SINGLE, N=N, runs=n, time=times(raw))]


def render(rows, note):
    of = lambda **k: [r for r in rows if all(r.get(a) == b for a, b in k.items())]                        # noqa: E731
    label = {**CH.LINK_NAME, **{k: x for k, x in H.V_LABEL.items() if k not in CH.LINK_NAME}}
    L = ["# H5 tables", "", note, "", "Rates are in percent. Intervals are 95%, from resampling whole runs 2,000 times. A difference resamples both designs on the same runs.",
         "A guess is one decision: the attacker gets K records of one device and names a device. Each device with at least K scored records gives three.", ""]
    for now, seg, t in PAIRS:
        for N in H.REG[seg].Ns:
            z = of(kind="linked", cell=seg, N=N)
            if not z:
                continue
            d24 = D24 in z[0]["beside"]
            L += [f"## 6-hour segments, {t}, {N} devices", "", f"{z[0]['runs']} runs. A plain guess is {100 / N:.2f}%.", "",
                  "| Attacker | K | Guesses | 6-hour segments | Current design | Difference |" + (" 24-hour setting |" if d24 else "") + " ROC area | Top 1% | Top 5% | Top 10% | Devices that missed over 10% |",
                  "|---" * (12 if d24 else 11) + "|"]
            for r in z:
                auc = "-" if r["auc"][0] is None or not math.isfinite(r["auc"][0]) else "{:.3f} [{:.3f}, {:.3f}]".format(*r["auc"])
                b = r["beside"]
                L.append(f"| {label[r['vantage']]} | {r['K']} | {r['guesses']:,} | {pc(r['right'])} | {pc(b[now]['right'])} | {pc(b[now]['difference'])} | " + (f"{pc(b[D24]['right'])} | " if d24 else "")
                         + auc + " | " + " | ".join(f"{pc(t_['right'])} of {t_['guesses']:,}" for t_ in r["top"]) + f" | {pc(r['over10']['own_named'])} |")
            L.append("")
    if of(kind="single"):
        L += ["## One photo at a time, 6-hour segments", "", "The share of a device's records that the attacker names it for.", "", "| Attacker | " + " | ".join(f"{N} devices" for N in H.REG[SINGLE].Ns) + " |",
              "|---" * (1 + len(H.REG[SINGLE].Ns)) + "|"]
        for v in dict.fromkeys(r["vantage"] for r in of(kind="single")):
            c = {r["N"]: r for r in of(kind="single", vantage=v)}
            L.append(f"| {label.get(v, v)} | " + " | ".join(f"{pc(c[N]['named'], 2)}, {c[N]['times_guess'][0]:.2f} times a guess" if N in c else "-" for N in H.REG[SINGLE].Ns) + " |")
        L.append("")
    L += ["## Time to publication, in hours", "", "| Cell | Devices | Half within | 95% within | Mean | Longest | Records | Lost | Still waiting |", "|---" * 9 + "|"]
    for r in of(kind="cell"):
        x = r["time"]
        L.append(f"| `{r['cell']}` | {r['N']} | {x['median']:.2f} | {x['p95']:.2f} | {x['mean']:.2f} | {x['longest']:.1f} | {x['records']:,} | {x['lost']} | {x['waiting']:,} |")
    L += ["", "## The busiest 10 minutes at the content channel servers, times the average over the day", "", "| Cell | Devices | After 12:05 | After 18:05 | After 0:05 | After 6:05 |", "|---" * 6 + "|"]
    L += [f"| `{r['cell']}` | {r['N']} | " + " | ".join(f"{x:.1f}" for x in r["peak"]["content"]) + " |" for r in of(kind="cell") if "peak" in r]
    return "\n".join(L) + "\n"


def tables(out, dry, say):
    with ProcessPoolExecutor(3) as ex:
        got = list(ex.map(crowd, [(out, N, dry) for N in H.REG[D24].Ns]))
        one = [r for x in ex.map(single, [(out, N, dry) for N in H.REG[SINGLE].Ns]) for r in x]
    for N, bad, *_ in got:
        if bad is None:
            say(f"h5: {N} devices: runs are missing, so this crowd has no table yet")
        elif bad:
            raise SystemExit("h5: stopped, nothing is written.\n" + "\n".join(bad[:40]))
    rows = [r for x in got for r in x[2]] + one
    d = Path(out) / "tables"
    d.mkdir(exist_ok=True)
    (d / "h5.json").write_text(json.dumps(R4.clean(rows), indent=1), encoding="utf-8")
    (d / "h5_runs.json").write_text(json.dumps({k: v for x in got for k, v in x[3].items()}), encoding="utf-8")
    note = f"A trial on dry-run seeds, {DRY_RUNS} runs a crowd. No rate here is a result." if dry else "The full run, on the evaluation seeds of the H series."
    (d / "h5.md").write_text(render(rows, note), encoding="utf-8")
    say(f"h5: tables written to {d}")


def estimate(out, workers, memory, say):
    """What the full run needs, from the runs of the dry run."""
    nw, gb = RN.resolve_workers(workers), H.memory_gb(memory)
    L, tot = [], 0.0
    for cid, N in [*H.select(["H5"]), *((D24, N) for N in H.REG[D24].Ns)]:
        recs = RN.load(out, H.rec_name(cid, N)) if RN.raw_path(out, H.rec_name(cid, N)).exists() else []
        if not recs:
            continue
        n, slots = H.REG[cid].runs_at(N), H.slots_of([(cid, N)], nw, gb)[(cid, N)]
        s, g = float(np.mean([r["sim_seconds"] + r["score_seconds"] for r in recs])), max(r["peak_rss_gb"] for r in recs)
        need = cid != D24 or setting24(OUT, N, n, False) is None
        m = n * s / slots / 60 if need else 0.0
        tot += m
        L.append(f"| `{cid}` | {N} | {n if need else 'on file'} | {s:.1f} | {g:.1f} | {slots} | {m:.0f} |")
    md = json.loads((Path(out) / "run_info.json").read_text())["elapsed_min"]["models"]
    head = ["# What the full H5 run needs, from a dry run", "", f"This machine: {os.cpu_count()} processors, {nw} workers" + (f", {gb:.0f} GB for the runs" if gb else "")
            + ". The seeds are dry-run seeds. No rate here is a result.", "", f"- **Time:** about {H._hm(60 * (tot + md))}, of which the models are {md:.0f} minutes.", "",
            "| Cell | Devices | Runs | Seconds a run | Peak GB | At a time | Minutes |", "|---|---|---|---|---|---|---|"]
    (Path(out) / "estimate.md").write_text("\n".join(head + L) + "\n", encoding="utf-8")
    say(head[4])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--tables", action="store_true")
    ap.add_argument("--workers", default="auto", help="default: half of the processors")
    ap.add_argument("--memory", type=float, default=None, help="GB the workers may use together (default: 80%% of the machine's)")
    a = ap.parse_args(argv)
    out = OUT.with_name("H5_dry_run") if a.dry else OUT
    if not a.dry and not a.tables:
        why = H.committed(PREDICTIONS)
        if why:
            raise SystemExit(f"Not started: {why}. The predictions are committed before the run.")
    out.mkdir(parents=True, exist_ok=True)

    def say(x):
        print(x, flush=True)
        with open(out / "run_log.txt", "a", encoding="utf-8") as f:
            f.write(x + "\n")
    t, failed = time.time(), {}
    if not a.tables:
        say(f"h5: {time.strftime('%Y-%m-%d %H:%M')}. {'Dry run' if a.dry else 'Full run'} in {out}")
        failed = execute(out, a.dry, a.workers, a.memory, say)
    tables(out, a.dry, say)
    if a.dry and not a.tables:
        estimate(out, a.workers, a.memory, say)
    for (c, N), why in failed.items():
        say(f"h5: FAILED {c}, {N} devices: {why}. The same command tries it again")
    say(f"h5: finished after {(time.time() - t) / 60:.0f} min")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
