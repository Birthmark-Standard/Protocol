"""E1: the main model and its controls, against PREDICTIONS_E1.md.

Reads results/E1 (TABLES.md, run_info.json, timing.json, summary.json, controls/, and run_log.txt for item 8).
run_log.txt is the console output of `python -m sna run`; the run phase, the whole-command time and the worker
count are printed there and nowhere else. Cells absent from the folder (an R = 1 dry run has no R = 100 or 300)
are listed as skipped."""
import json
import re
from pathlib import Path

from . import Item, items, require, tables, title

E = "E1"


def compare(src, dst):
    """Judge every item of PREDICTIONS_E1.md on the run in src; write dst/COMPARISON.md."""
    src, dst = Path(src), Path(dst)
    IT = items(E)
    CFG = {"Main": "main", "Every hold off": "no_holds", "Credential path sets the record time": "first_relay_cred",
           "Content paths set the record time": "first_relay_content", "F content path sets the record time": "first_relay_f"}
    CFG_NAME = {v: k for k, v in CFG.items()}
    CELLS = {1: "R1_D100", 100: "R100_D100", 300: "R300_D100"}
    require(src, ("TABLES.md", "run_info.json", "timing.json", "summary.json"), E)
    info = json.loads((src / "run_info.json").read_text(encoding="utf-8"))
    timing = json.loads((src / "timing.json").read_text(encoding="utf-8"))
    summary = json.loads((src / "summary.json").read_text(encoding="utf-8"))
    controls = {c: json.loads((src / "controls" / f"{c}.json").read_text(encoding="utf-8")) for c in CFG.values() if c != "main"
                if (src / "controls" / f"{c}.json").exists()}
    shuffle = json.loads((src / "controls" / "shuffle_test.json").read_text(encoding="utf-8")) if (src / "controls" / "shuffle_test.json").exists() else {}

    def num(x):
        return float(x.replace(",", "").replace("−", "-").replace("+", ""))

    def skip(it, label, why):
        it.lines.append(f"| {label} | - | - | skipped: {why} |")
        it.skipped = getattr(it, "skipped", 0) + 1

    def have(cfg, R):
        return CELLS[R] in timing.get(cfg, {})

    def diag(cfg, kind, cell):
        src = summary if cfg == "main" else controls.get(cfg, {})
        return next((d for d in src.get("diagnostics", []) if d["kind"] == kind and d["cell"] == cell), None)

    its = []
    NOCELL = "this folder has no such cell"

    # 1. D and capture to finalization
    it = Item(1, title(E, 1))
    D = info["D"]["main"]
    it.cell("D, main configuration", f"{D:.2f} s", "1,168.2 s within 0.1 s",
            "held" if abs(D - 1168.2) <= 0.1 else "failed", max(0.0, abs(D - 1168.2) - 0.1), "s")
    for lo, hi, R in re.findall(r"([\d,]+) to ([\d,]+) s at R = (\d+)", IT[1].split("**Basis")[0]):
        R = int(R)
        lab = f"Capture to finalization, mean, R = {R}"
        if not have("main", R):
            skip(it, lab, NOCELL)
            continue
        m = timing["main"][CELLS[R]]["stages"]["capture to finalization"]["mean"]
        lo, hi = num(lo), num(hi)
        w = "held" if lo <= m <= hi else "failed"
        it.cell(lab, f"{m:.1f} s", f"{lo:,.0f} to {hi:,.0f} s", w, max(lo - m, m - hi, 0), "s")
    its.append(it)

    # 2. Counts in flight
    it = Item(2, title(E, 2))
    own = {}
    for row in tables(IT[2].split("**Basis")[0])[0][1]:
        cfg, R, kind = CFG[row[0]], int(row[1].split("=")[1]), row[2].lower()
        lo, hi = (num(x) for x in row[3].split(" to "))
        own[(cfg, R, "decoys" if kind.startswith("decoy") else "real")] = (lo, hi, row[3])
    for cfg in CFG.values():
        for R, cell in CELLS.items():
            for kind in ("real", "decoys"):
                lab = f"{CFG_NAME[cfg]}, R = {R}, {kind}"
                v = info.get("in_flight", {}).get(cfg, {}).get(cell)
                if v is None:
                    skip(it, lab, NOCELL)
                    continue
                x, tgt = v[kind], v["target_real"] if kind == "real" else v["target_decoys"]
                if (cfg, R, kind) in own:
                    lo, hi, printed = own[(cfg, R, kind)]
                    it.cell(lab, f"{x:.3f}", printed, "held" if lo <= x <= hi else "failed", max(lo - x, x - hi, 0), "")
                else:
                    off = abs(x / tgt - 1)
                    m = f"{x:.3f} ({100 * (x / tgt - 1):+.2f}% from {tgt:g}"
                    m += ")" if off <= 0.03 else f"; {100 * (off - 0.03):.2f} percentage points beyond 3%)"
                    it.claim(lab, m, f"within 3% of {tgt:g}", off <= 0.03)
    its.append(it)

    # 3. Confirmations set by the match board; intended path
    it = Item(3, title(E, 3))
    for R, cell in CELLS.items():
        lab = f"Main, R = {R}: confirmations set by the match board"
        if not have("main", R):
            skip(it, lab, NOCELL)
            continue
        x = 100 * timing["main"][cell]["board_share"]
        it.cell(lab, f"{x:.1f}%", "47% to 53%", "held" if 47 <= x <= 53 else "failed", max(47 - x, x - 53, 0))
    INTENDED = {"first_relay_cred": "board_share", "first_relay_content": "content_share", "first_relay_f": "f_path_share"}
    for cfg, key in INTENDED.items():
        for R, cell in CELLS.items():
            lab = f"{CFG_NAME[cfg]}, R = {R}: intended path's share"
            if not have(cfg, R):
                skip(it, lab, NOCELL)
                continue
            x = 100 * timing[cfg][cell][key]
            it.cell(lab, f"{x:.1f}%", "at least 95%", "held" if x >= 95 else "failed", max(95 - x, 0))
    its.append(it)

    # 4. Departure to arrival at C, F or I
    it = Item(4, title(E, 4))
    for R, cell in CELLS.items():
        for pk, at in (("credential", "C"), ("F content", "F"), ("I content", "I")):
            lab = f"Main, R = {R}, {pk} at {at}"
            if not have("main", R):
                skip(it, lab + ": mean and standard deviation", NOCELL)
                continue
            d = timing["main"][cell]["path_delay"][pk]
            it.cell(lab + ", mean", f"{d['mean']:.1f} s", "350 to 372 s", "held" if 350 <= d["mean"] <= 372 else "failed",
                    max(350 - d["mean"], d["mean"] - 372, 0), "s")
            it.cell(lab + ", standard deviation", f"{d['sd']:.1f} s", "250 to 275 s", "held" if 250 <= d["sd"] <= 275 else "failed",
                    max(250 - d["sd"], d["sd"] - 275, 0), "s")
    its.append(it)

    # 5. The shuffle test
    it = Item(5, title(E, 5))
    for R, cell in CELLS.items():
        s = shuffle.get(cell)
        if s is None:
            skip(it, f"Main, R = {R}: shuffle test", NOCELL)
            continue
        mis = s["shuffle_mismatches"] / s["records"]
        m = f"{100 * mis:.3f}% of records"
        m += "" if mis < 0.001 else f"; {100 * (mis - 0.001):.3f} percentage points at or above 0.1%"
        it.claim(f"R = {R}: shuffle mismatches", m, "below 0.1%", mis < 0.001)
        fc = s["feasible_count_mismatches"]
        it.claim(f"R = {R}: feasible-count changes", f"{fc}", "none", fc == 0)
        for k, ex, lab in (("mean_accuracy_over_permutations", "exact_accuracy", "mean shuffled accuracy"),
                           ("mean_chance_over_permutations", "exact_chance", "mean chance rate")):
            off = abs(s[k] / s[ex] - 1)
            m = f"{100 * (s[k] / s[ex] - 1):+.2f}%"
            m += "" if off <= 0.03 else f"; {100 * (off - 0.03):.2f} percentage points beyond 3%"
            it.claim(f"R = {R}: {lab} against exact", m, "within 3%", off <= 0.03)
        cov = 100 * s["interval_coverage"]
        it.cell(f"R = {R}: interval coverage", f"{cov:.1f}%", "90% to 99%", "held" if 90 <= cov <= 99 else "failed",
                max(90 - cov, cov - 99, 0))
    its.append(it)

    # 6. Window halves
    it = Item(6, title(E, 6))
    for R, cell in CELLS.items():
        d = diag("main", "observer by half of the window", cell)
        if d is None:
            skip(it, f"R = {R}: second minus first half", NOCELL)
            continue
        ok = d["change_lo"] <= 0 <= d["change_hi"]
        it.claim(f"R = {R}: second minus first half", f"{100 * d['change']:+.2f} [{100 * d['change_lo']:+.2f}, "
                 f"{100 * d['change_hi']:+.2f}]", "interval contains zero", ok)
    its.append(it)

    # 7. Device-named accuracy and the correlation-rate product
    it = Item(7, title(E, 7))
    VAN = {"Passive observer": "Passive observer", "Content server": "Content server"}
    rows7 = {(r["vantage"], r["cell"]): r for r in summary["rows"]
             if r["config"] == "main" and r.get("subset", "all records") == "all records"}
    prod = {}
    for row in tables(IT[7].split("**Basis")[0])[0][1]:
        v, R = row[0], int(row[1].split("=")[1])
        lab = f"{v}, R = {R}"
        r = rows7.get((VAN[v], CELLS[R]))
        if r is None:
            skip(it, lab + ": accuracy and product", NOCELL)
            continue
        a = 100 * r["dev_accuracy"]
        p = a * (100 + R)
        prod[(v, R)] = p
        if not r.get("stable"):
            it.cell(lab + ", accuracy", f"{a:.2f}%", row[2], "unstable")
            it.cell(lab + ", product", f"{p:.0f}", row[3], "unstable")
            continue
        lo, hi = (num(x.rstrip("%")) for x in row[2].split(" to "))
        it.cell(lab + ", accuracy", f"{a:.2f}%", row[2], "held" if lo <= a <= hi else "failed", max(lo - a, a - hi, 0))
        lo, hi = (num(x) for x in row[3].split(" to "))
        it.cell(lab + ", product", f"{p:.0f}", row[3], "held" if lo <= p <= hi else "failed", max(lo - p, p - hi, 0), "")
    for v in VAN:
        if (v, 100) in prod and (v, 300) in prod:
            it.claim(f"{v}: product at R = 300 above R = 100", f"{prod[(v, 300)]:.0f} against {prod[(v, 100)]:.0f}",
                     "above", prod[(v, 300)] > prod[(v, 100)])
        else:
            skip(it, f"{v}: product at R = 300 above R = 100", NOCELL)
    its.append(it)

    # 8. Cost
    it = Item(8, title(E, 8))
    log = src / "run_log.txt"
    plat = info.get("versions", {}).get("platform", "not recorded")
    if not log.exists():
        skip(it, "Run phase and whole command", f"no run_log.txt in {src.name}/ (the console output of the run); platform {plat}")
    else:
        t = log.read_text(errors="replace")
        w = re.findall(r"^run: (\d+) runs on (\d+) workers", t, flags=re.M)
        ph = re.findall(r"^run: (\d+)/(\d+) runs, ([\d.]+) min elapsed", t, flags=re.M)
        done = re.findall(r"^done in ([\d.]+) min", t, flags=re.M)
        where = f"{w[-1][1]} workers, platform {plat}" if w else f"worker count not in the log, platform {plat}"
        if ph and ph[-1][0] == ph[-1][1]:
            h = float(ph[-1][2]) / 60
            it.cell(f"Run phase ({where})", f"{h:.2f} h", "0.8 to 2.5 h", "held" if 0.8 <= h <= 2.5 else "failed",
                    max(0.8 - h, h - 2.5, 0), "h")
        else:
            skip(it, "Run phase", "the log has no completed run phase")
        if done:
            h = float(done[-1]) / 60
            it.cell(f"Whole command ({where})", f"{h:.2f} h", "1.0 to 3.0 h", "held" if 1.0 <= h <= 3.0 else "failed",
                    max(1.0 - h, h - 3.0, 0), "h")
        else:
            skip(it, "Whole command", "the log has no 'done in' line")
    its.append(it)

    # 9 to 13. Packet type revealed
    def leads(n, cfg, mode):
        it = Item(n, title(E, n))
        text = IT[n].split("**Basis")[0]
        rng = {int(R): (num(a), num(b)) for R, a, b in re.findall(r"R = (\d+) ([−+]?\d+(?:\.\d+)?) to ([−+]?\d+(?:\.\d+)?)", text)}
        for R, cell in CELLS.items():
            d = diag(cfg, "packet type revealed", cell)
            lab = f"{CFG_NAME[cfg]}, R = {R}"
            if d is None:
                skip(it, lab, NOCELL)
                continue
            r = d["typed"]
            x, lo, hi = (100 * r[k] for k in ("dev_contribution", "dev_contribution_lo", "dev_contribution_hi"))
            dp = 4 if mode == "zero" else 2                 # item 11 fails on any non-zero value: show it
            meas = f"{x:+.{dp}f} [{lo:+.{dp}f}, {hi:+.{dp}f}]"
            if not r.get("stable"):
                pr = "0.00 [0.00, 0.00]" if mode == "zero" else f"{rng[R][0]:+.2f} to {rng[R][1]:+.2f}"
                it.cell(lab + ", lead", meas, pr, "unstable")
                continue
            if mode == "zero":
                it.claim(lab + ", lead and interval", meas, "0.00 [0.00, 0.00]", x == 0 and lo == 0 and hi == 0)
                continue
            if mode == "above":
                it.claim(lab + ", interval above zero", meas, "interval above zero", lo > 0)
            a, b = rng[R]
            it.cell(lab + ", lead", f"{x:+.2f}", f"{a:+.2f} to {b:+.2f}", "held" if a <= x <= b else "failed",
                    max(a - x, x - b, 0))
        return it

    its += [leads(9, "main", "range"), leads(10, "first_relay_cred", "range"), leads(11, "no_holds", "zero"),
            leads(12, "first_relay_content", "above"), leads(13, "first_relay_f", "above")]

    L = [f"# {E}: measured against the predictions", "",
         f"Run: `results/{src.name}/`. Ranges are as printed in `PREDICTIONS_E1.md`. A row that misses the stability rule "
         "(at least 50 right and 50 wrong decisions) is reported as unstable and not judged. A skipped line has no data "
         "in this folder.", "",
         "| Item | Verdict | Failed cells (distance outside the range) |", "|---|---|---|"]
    for it in its:
        L.append(f"| {it.n}. {it.name} | {it.word()} | {'; '.join(it.fails) if it.fails else '-'} |")
    cnt = {"held": 0, "failed": 0, "unstable": 0, "skipped": 0}
    for it in its:
        L += ["", f"## {it.n}. {it.name}: {it.word()}", "", "| Cell | Measured | Predicted | Word |", "|---|---|---|---|"]
        L += it.lines
        for line in it.lines:
            w = line.rstrip(" |").split("|")[-1].strip()
            key = "skipped" if w.startswith("skipped") else w
            if key in cnt:
                cnt[key] += 1
    L += ["", "## Counts", "", "| Lines | Count |", "|---|---|"] + [f"| {k} | {v} |" for k, v in cnt.items()]
    iw = [it.word() for it in its]
    L += ["", "| Items | Count |", "|---|---|"] + [f"| {k} | {iw.count(k)} |" for k in ("held", "failed", "unstable", "not judged")]
    (dst / "COMPARISON.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return its
