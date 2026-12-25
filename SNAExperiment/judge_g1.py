"""Judge PREDICTIONS_G1.md against a finished G1 run. The rules here are the predictions' failure rules, written before the run.

    python judge_g1.py results/G1            reads results/G1/tables/g.json and archive/results/F1/TABLES_F.json

It prints every item with its verdict and every number behind it. HOLDS: every check of the item is met. FAILS: at least one
is not (more than the item allows). UNDECIDED: the pass bar needs more runs, and nothing failed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BAR_R = (100, 300)
ALL_R = (10, 30, 100, 300)
ATTACKERS = ("observer", "every_link", "first_hop", "cred_processor", "gatekeeper", "combined", "content_server", "validator")
INSIDERS = ATTACKERS[2:]
NEAR = 1.5                    # "near a plain guess": the rate is at most this many times it
BRIDGE = (("G1_none_w0_decoys", "F1_off_w0"), ("G1_fmech_mixed_decoys", "F1_main"))
BRIDGE_MISS = 2               # of 28 comparisons


class Tables:
    def __init__(self, folder):
        self.rows = json.loads((Path(folder) / "tables" / "g.json").read_text())
        self.f1 = json.loads((ROOT / "archive" / "results" / "F1" / "TABLES_F.json").read_text())

    def rate(self, cell, R, v, group="all"):
        return next(r for r in self.rows if r["kind"] == "rate" and r["cell"] == f"G1_{cell}" and r["R"] == R and r["vantage"] == v and r["group"] == group)

    def cost(self, cell, R, group="all"):
        return next(r for r in self.rows if r["kind"] == "cost" and r["cell"] == f"G1_{cell}" and r["R"] == R and r["group"] == group)

    def run(self, cell, R):
        return next(r for r in self.rows if r["kind"] == "run" and r["cell"] == f"G1_{cell}" and r["R"] == R)

    def f1_rate(self, cell, R, v):
        return next(r for r in self.f1 if r.get("kind") == "vantage" and r["cell"] == cell and r["R"] == R and r["vantage"] == v and r["subset"] == "all")


def pct(r):
    return f"{100 * r['caught']:.2f}% [{100 * r['caught_lo']:.2f}, {100 * r['caught_hi']:.2f}]"


def above(a, b):
    """a's interval lies wholly above b's."""
    return a["caught_lo"] > b["caught_hi"]


def items(t):
    """[(number, title, verdict, lines)]"""
    out = []

    def add(n, title, checks, allow=0, undecided=False):
        bad = [c for ok, c in checks if not ok]
        word = "FAILS" if len(bad) > allow else ("UNDECIDED" if undecided else "HOLDS")
        out.append((n, title, word, [("  ok    " if ok else "  MISS  ") + c for ok, c in checks]))

    c = []
    for g, f in BRIDGE:
        for R in BAR_R:
            for v in ("observer",) + INSIDERS:
                a, b = t.rate(g[3:], R, v), t.f1_rate(f, R, v)
                c.append((a["caught_lo"] <= b["hi"] and b["lo"] <= a["caught_hi"],
                          f"{g} R={R} {v}: {pct(a)} against {f} {100 * b['rate']:.2f}% [{100 * b['lo']:.2f}, {100 * b['hi']:.2f}]"))
    add(1, "The new scorer agrees with F1", c, allow=BRIDGE_MISS)

    c, und = [], False
    for R in BAR_R:
        for v in ATTACKERS:
            a = t.rate("bundle_mixed", R, v, "top 1%")
            und |= a["verdict"] == "undecided"
            c.append((a["verdict"] != "fail", f"R={R} {v}: {pct(a)}, upper end {100 * a['bar_hi']:.2f}%, limit {100 * a['limit']:.2f}%: {a['verdict']}"))
    add(2, "The bundle passes the pass bar", c, undecided=und)

    c = []
    for R in BAR_R:
        for v in ATTACKERS:
            a = t.rate("control", R, v, "top 1%")
            c.append((a["verdict"] == "fail", f"R={R} {v}: {pct(a)}, limit {100 * a['limit']:.2f}%: {a['verdict']}"))
    add(3, "The control fails the pass bar", c)

    c = []
    for cell in ("bundle_mixed", "bundle_w0"):
        for R in ALL_R[1:]:
            for v in ATTACKERS:
                a = t.rate(cell, R, v)
                c.append((a["caught"] <= NEAR * a["guess"], f"{cell} R={R} {v}: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"))
    add(4, "Over all devices, every attacker is near a plain guess", c)

    c = []
    for R in BAR_R:
        o = t.rate("bundle_mixed", R, "observer")
        for v in INSIDERS:
            a = t.rate("bundle_mixed", R, v)
            c.append((not above(a, o), f"R={R} {v}: {pct(a)} against the passive observer {pct(o)}"))
    add(5, "No insider does better than the passive observer", c)

    c = []
    for R in BAR_R:
        for g in ("all", "top 1%"):
            a, b = t.rate("bundle_mixed", R, "observer", g), t.rate("fmech_mixed", R, "observer", g)
            c.append((above(b, a), f"R={R} {g}: bundle {pct(a)}, F mechanism {pct(b)}"))
    add(6, "The bundle beats the F mechanism", c)

    c = []
    for R in ALL_R:
        a, b = t.rate("bundle_mixed", R, "content_server"), t.rate("no_mark", R, "content_server")
        c.append((above(b, a), f"content server R={R}: with the mark {pct(a)}, without {pct(b)}"))
        c.append((2.0 <= b["caught"] / b["guess"] <= 5.0, f"content server R={R}, without the mark: {b['caught'] / b['guess']:.2f} times a guess"))
    for R in (10, 30):
        a, b = t.rate("bundle_mixed", R, "every_link"), t.rate("no_mark", R, "every_link")
        c.append((above(b, a), f"every link R={R}: with the mark {pct(a)}, without {pct(b)}"))
    add(7, "The hourly mark closes both leaks", c)

    c = []
    a = t.rate("bundle_mixed", 10, "every_link")
    c.append((a["caught_lo"] > a["guess"], f"no decoys: {pct(a)}, a guess is {100 * a['guess']:.2f}%"))
    a = t.rate("bundle_mixed_decoys", 10, "every_link")
    c.append((a["caught"] <= 2 * a["guess"], f"with decoys: {pct(a)}, a guess is {100 * a['guess']:.2f}%"))
    add(8, "Ten phones: a leak without launch decoys, none with them", c)

    c = []
    for R in BAR_R:
        a, b = t.cost("bundle_mixed", R), t.cost("bundle_mixed", R, "top 1%")
        c.append((82 <= a["publish_min"] <= 95, f"R={R} mean minutes to publication: {a['publish_min']:.1f}"))
        c.append((b["publish_min"] > a["publish_min"], f"R={R} the top 1%: {b['publish_min']:.1f}"))
        c.append((1.25 <= a["mb_day"] <= 1.40, f"R={R} MB a day: {a['mb_day']:.2f}"))
        c.append((920 <= a["checks_day"] <= 1000, f"R={R} validator checks a day: {a['checks_day']:.0f}"))
    for R in ALL_R:
        r = t.run("bundle_mixed", R)
        c.append((r["unpublished"] <= 0.001 * r["records"], f"R={R} records not published by the end of a run: {r['unpublished']} of {r['records']:,}"))
    add(9, "The cost", c)
    return out


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    quiet = "-q" in a
    folder = next(x for x in a if not x.startswith("-"))
    for n, title, word, lines in items(Tables(folder)):
        print(f"{n}. {title}: {word}")
        if not quiet:
            print("\n".join(lines))


if __name__ == "__main__":
    main()
