"""Print the figures behind the causes of the E1 to E5 misses (RESULTS_E1.md to RESULTS_E5.md).

    python archive/examine_e.py                       # every part that the files on this machine allow
    python archive/examine_e.py --extra-runs DIR      # also run 400 more addr_pool 2 unmatched runs (about 15 min on 4 cores)

E2 to E5 parts read the raw/ folders of archive/results/E2 to E5 and of their dry runs; raw/ folders are not in this
repository and exist on the machine that made a run. E1 parts read the committed files of archive/results/E1 and the E1 dry
runs. archive/results/examine_e.txt is this script's output, with --extra-runs.
"""
import argparse
import json
import math
import shutil
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import eexp as EE  # noqa: E402
from sna import reporte as RE  # noqa: E402
from sna import runner as RN  # noqa: E402
from sna import sim as S  # noqa: E402

RES = Path(__file__).resolve().parent / "results"


def per_run(folder, name, obs, K, key="ok", pair=False, temps=None):
    recs = RE._load(RES / folder, name)
    per = RE.evaluate(recs, obs, K, pair=pair, temps=temps)
    ok = np.array([p[key] for p in per], float)
    n = np.array([p["n"] for p in per], float)
    return recs, ok, n


def rate(ok, n):
    return 100 * ok.sum() / max(n.sum(), 1)


def have(*folders):
    return all((RES / f / "raw").is_dir() for f in folders)


def heading(s):
    print(f"\n## {s}\n")


def w1_tail():
    heading("W1 at R = 1: the device's record count and the naive observer (E3; E5 uses the same runs)")
    for folder in ("E3", "E3_dry_run"):
        _, ok, n = per_run(folder, "e3__W1__R1", "naive", 1)
        q = np.quantile(n, [0, .5, .9, .99, 1]).astype(int)
        o = np.argsort(-n)
        k = len(n) // 10
        t = np.quantile(n, [1 / 3, 2 / 3])
        thirds = [(n <= t[0]), (n > t[0]) & (n <= t[1]), (n > t[1])]
        print(f"{folder}: {len(n)} runs, rate {rate(ok, n):.2f}%. Device records per run: min {q[0]}, median {q[1]}, "
              f"90% {q[2]}, 99% {q[3]}, max {q[4]}. Top 10% of runs by records: {100 * n[o[:k]].sum() / n.sum():.1f}% of "
              f"records, {100 * ok[o[:k]].sum() / max(ok.sum(), 1):.1f}% of right decisions. Rate by third of record count: "
              + ", ".join(f"{rate(ok[m], n[m]):.2f}% ({int(n[m].min())} to {int(n[m].max())})" for m in thirds)
              + f". Correlation of records and per-run rate: {np.corrcoef(n, ok / n)[0, 1]:+.2f}.")
    sd_spread("e3__W1__R1", "naive")


def sd_spread(name, obs, folder="E3"):
    _, okf, nf = per_run(folder, name, obs, 1)
    _, okd, nd = per_run(folder + "_dry_run", name, obs, 1)
    rng = np.random.default_rng(3)
    i = rng.integers(0, okf.size, (20000, okd.size))
    sd_full = np.std(okf[i].sum(1) / nf[i].sum(1))
    i = rng.integers(0, okd.size, (20000, okd.size))
    sd_dry = np.std(okd[i].sum(1) / nd[i].sum(1))
    print(f"{name}, {obs}, K = 1: standard error of a {okd.size}-run rate, resampled from the full run "
          f"{100 * sd_full:.2f} points; from the dry run itself {100 * sd_dry:.2f} points.")


def permutation(name, obs, folder="E3"):
    _, okf, nf = per_run(folder, name, obs, 1)
    _, okd, nd = per_run(folder + "_dry_run", name, obs, 1)
    ok, n = np.r_[okf, okd], np.r_[nf, nd]
    d0 = okf.sum() / nf.sum() - okd.sum() / nd.sum()
    rng = np.random.default_rng(7)
    d = []
    for _ in range(20000):
        i = rng.permutation(ok.size)
        a, b = i[:okf.size], i[okf.size:]
        d.append(ok[a].sum() / n[a].sum() - ok[b].sum() / n[b].sum())
    p = float(np.mean(np.abs(d) >= abs(d0)))
    o = np.argsort(-okf)
    print(f"{name}, {obs}, K = 1: full {rate(okf, nf):.2f}%, dry {rate(okd, nd):.2f}%; permutation p {p:.3f} "
          f"(two-sided, runs as units). Full run: runs with a right decision {100 * np.mean(okf > 0):.0f}%, top 10% of "
          f"runs hold {100 * okf[o[:okf.size // 10]].sum() / max(okf.sum(), 1):.0f}% of right decisions, correlation of "
          f"the device's records and per-run rate {np.corrcoef(nf, okf / np.maximum(nf, 1))[0, 1]:+.2f}. Device records per "
          f"run, standard deviation: full {nf.std():.1f}, dry {nd.std():.1f}.")


def rate_aware():
    heading("Rate-aware observers at R = 1 (E3): dry run against full run")
    for name, obs in (("e3__W1__R1", "naive"), ("e3__W3__R1", "rate"), ("e3__W3mis__R1", "rate"),
                      ("e3__W3mis__R1", "rate_fit"), ("e3__W2mis__R1", "rate")):
        permutation(name, obs)
    sd_spread("e3__W3__R1", "rate")


ALONE_NOTE = ("addr_share 5 with addr_share_decoy 1: 101 identities (1 device, 100 decoys) are placed in a random order "
              "and cut into groups of 5, which leaves one group of 1. The device is alone on its address when it lands "
              "in that group: probability 1/101 per run.")


def alone_runs(seed_of, n):
    cfg = EE.config("e3", "share5u", 1)
    out = []
    for run in range(n):
        pool = S._assign_addresses(cfg, seed_of(1, run))["pool"]
        addr = pool[0][0]
        if sum(1 for v in pool.values() if addr in v) == 1:
            out.append(run)
    return out


def share5u():
    heading("addr_share 5, unmatched (E2 and E3): runs with the device alone on its address")
    print(ALONE_NOTE)
    full, dry = alone_runs(EE.eval_seed, 400), alone_runs(EE.dry_seed, 40)
    lam = 400 / 101
    p = 1 - sum(math.exp(-lam) * lam ** j / math.factorial(j) for j in range(len(full)))
    print(f"Evaluation seeds, runs 0 to 399: {len(full)} runs {full} (expected {lam:.2f}; P(at least {len(full)}) {p:.3f}). "
          f"Dry-run seeds, runs 0 to 39: {len(dry)} runs (expected {40 / 101:.2f}; P(none) {math.exp(-40 / 101):.2f}).")
    if not have("E2", "E3"):
        return
    alone = set(full)
    for folder, name, cases in (("E2", "e2__share5u__R1", [("naive", K) for K in (1, 3, 5, 10, 20)] +
                                 [("volume", K) for K in (1, 5, 10)]),
                                ("E3", "e3__share5u__R1", [(o, K) for o in ("rate", "rate_fit") for K in (1, 5, 10)])):
        recs = RE._load(RES / folder, name)
        keep = np.array([r["run"] not in alone for r in recs])
        for obs, K in cases:
            per = RE.evaluate(recs, obs, K)
            ok = np.array([p["ok"] for p in per], float)
            n = np.array([p["n"] for p in per], float)
            r_alone = ok[~keep].sum() / n[~keep].sum()
            print(f"{folder} {obs} K = {K}: every run {rate(ok, n):.2f}%; without those runs {rate(ok[keep], n[keep]):.2f}% "
                  f"({int((n - ok)[keep].sum())} wrong decisions); in those runs {100 * r_alone:.2f}%.")


def _one(a):
    out, k = a
    return EE.work(out, "e2", 1, "pool2u", k)[0][1]


def pool2u(extra):
    heading("addr_pool 2, unmatched, K = 20 (E2)")
    full = RE._load(RES / "E2", "e2__pool2u__R1")
    T = RE.temperatures(full, "naive")
    _, okd, nd = per_run("E2_dry_run", "e2__pool2u__R1", "naive", 20, temps=T)
    _, okf, nf = per_run("E2", "e2__pool2u__R1", "naive", 20, temps=T)
    print(f"Dry run, 40 runs: {int(okd.sum())} right of {int(nd.sum())}. Full run, 400 runs: {int(okf.sum())} right of "
          f"{int(nf.sum())} ({rate(okf, nf):.2f}%), a right decision in {int((okf > 0).sum())} runs.")
    print(f"Temperature fitted on the dry run {RE.temperatures(RE._load(RES / 'E2_dry_run', 'e2__pool2u__R1'), 'naive')[0]:.4f}, "
          f"on the full run {T[0]:.4f}.")
    if not extra:
        return
    extra = Path(extra)
    sets = (("dry-run seeds, runs 40 to 399", "E2_dry_run", range(40, 400)),
            ("evaluation seeds, runs 400 to 599", "E2", range(400, 600)))
    for label, src, runs in sets:
        d = extra / src
        d.mkdir(parents=True, exist_ok=True)
        shutil.copy(RES / src / "run_info.json", d / "run_info.json")
        if not (d / "models").exists():
            (d / "models").symlink_to(RES / src / "models", target_is_directory=True)
        with Pool(4) as p:
            recs = p.map(_one, [(str(d), k) for k in runs])
        RE._V.clear()                     # its cache is keyed by id(); freed records' ids are reused
        for K in (10, 20):
            per = RE.evaluate(recs, "naive", K, temps=T)
            ok = np.array([q["ok"] for q in per], float)
            n = np.array([q["n"] for q in per], float)
            print(f"{label}, K = {K}: {int(ok.sum())} right of {int(n.sum())} ({rate(ok, n):.2f}%), a right decision in "
                  f"{int((ok > 0).sum())} of {len(per)} runs.")


def e1():
    heading("E1 (committed files)")
    for f in ("E1", "E1_dry_run", "E1_dry_run_r1"):
        srcs = {"main": json.loads((RES / f / "summary.json").read_text())}
        for c in ("no_holds", "first_relay_cred", "first_relay_content", "first_relay_f"):
            p = RES / f / "controls" / f"{c}.json"
            if p.exists():
                srcs[c] = json.loads(p.read_text())
        for cfg, s in srcs.items():
            for d in s["diagnostics"]:
                if d["kind"] == "observer by half of the window" and d["cell"] == "R1_D100":
                    print(f"Window halves, {f}, {cfg}, R = 1: {100 * d['change']:+.2f} [{100 * d['change_lo']:+.2f}, "
                          f"{100 * d['change_hi']:+.2f}]")
    c = json.loads((RES / "E1" / "controls" / "no_holds.json").read_text())
    t = next(d for d in c["diagnostics"] if d["kind"] == "packet type revealed" and d["cell"] == "R300_D100")["typed"]
    h = next(d for d in c["diagnostics"] if d["kind"] == "observer by half of the window" and d["cell"] == "R300_D100")
    n = h["n_first"] + h["n_second"]
    print(f"Every hold off, R = 300: typed minus pooled {t['dev_contribution']:.3e} of {n} records = "
          f"{t['dev_contribution'] * n:.1f} decision(s).")
    for f in ("E1", "E1_dry_run"):
        s = json.loads((RES / f / "summary.json").read_text())
        for r in s["rows"]:
            if r["config"] == "main" and r.get("subset", "all records") == "all records" and r["cell"] == "R300_D100" \
                    and r["vantage"] in ("Passive observer", "Content server"):
                print(f"{f}, {r['vantage']}, R = 300: {100 * r['dev_accuracy']:.2f}% [{100 * r['dev_ci_lo']:.2f}, "
                      f"{100 * r['dev_ci_hi']:.2f}]")
        d = next(d for d in s["diagnostics"] if d["kind"] == "packet type revealed" and d["cell"] == "R1_D100")["typed"]
        print(f"{f}, main, R = 1, typed lead {100 * d['dev_contribution']:+.2f} [{100 * d['dev_contribution_lo']:+.2f}, "
              f"{100 * d['dev_contribution_hi']:+.2f}]")
    for f in ("E1", "E1_dry_run"):
        i = json.loads((RES / f / "run_info.json").read_text())
        cost, rpc = i["cost"], i["runs_per_cell"]
        one = sum(c["sim_seconds"] + c["score_seconds"] + c["test_seconds"] for cells in cost.values() for c in cells.values())
        ws = sum((c["sim_seconds"] + c["score_seconds"] + c["test_seconds"]) * rpc[cfg]
                 for cfg, cells in cost.items() for c in cells.values())
        print(f"Cost, {f}: one run of every cell {one:.0f} worker-seconds; the run's total {ws / 3600:.1f} worker-hours; "
              f"platform {i['versions']['platform']}.")
    log = (RES / "E1" / "run_log.txt").read_text(encoding="utf-8", errors="replace")
    last = [x for x in log.splitlines() if x.startswith("run: 1500/1500")]
    if last:
        m = float(last[-1].split(",")[1].split()[0])
        print(f"E1 run phase {m:.1f} min on 22 workers: {m * 22 / 60:.1f} worker-hours available.")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--extra-runs", help="folder for 400 extra addr_pool 2 unmatched runs (E2 part)")
    a = ap.parse_args(argv)
    e1()
    share5u()
    if have("E2", "E2_dry_run"):
        pool2u(a.extra_runs)
    else:
        print("\n(E2 raw files absent: addr_pool 2 part skipped)")
    if have("E3", "E3_dry_run"):
        w1_tail()
        rate_aware()
    else:
        print("\n(E3 raw files absent: W1 and rate-aware parts skipped)")


if __name__ == "__main__":
    sys.exit(main())
