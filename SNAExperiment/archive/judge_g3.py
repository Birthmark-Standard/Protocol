"""Judge PREDICTIONS_G3.md against a finished G3 run. The rules here are the predictions' failure rules, written before the run.

    python judge_g3.py results/G3            reads results/G3/tables/g.json

It prints every item with its verdict and every number behind it. HOLDS: every check of the item is met. FAILS: at least one
is not. UNDECIDED: nothing failed, but an interval crosses its limit, so more runs are needed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

BAR_R = (100, 300)
ALL = ("network", "every_link", "first_relay", "second_relay", "validator", "content_server", "combined")
ONE_ROLE = ("network", "every_link", "first_relay", "validator")          # see the phone, and play one role
NAMERS = ONE_ROLE + ("combined",)                                         # see the phone: they can name it with the classifier
ATTACKERS = ("observer", "every_link", "first_hop", "cred_processor", "gatekeeper", "combined", "content_server", "validator")
COIN = (0.49, 0.51)                                                       # "no better than a coin": the whole interval in here
SMALL = 0.52                                                              # "a very small signal": the whole interval below it
NEAR = 1.5                                                                # as in G1
FOUND = {                                                                 # planted mistake: {party: least packet score}
    "split": {p: 0.95 for p in ALL},
    "size": {p: 0.55 for p in ALL},
    "order": dict(network=0.85, every_link=0.85, first_relay=0.60, combined=0.60),
    "hold": dict(first_relay=0.57, combined=0.57)}
BREAKS = {"split": NAMERS, "size": ("network", "every_link", "validator")}


class Tables:
    def __init__(self, folder):
        self.rows = json.loads((Path(folder) / "tables" / "g.json").read_text())

    def auc(self, cell, R, party, level):
        return next(r for r in self.rows if r["kind"] == "filler" and r["cell"] == f"G3_{cell}" and r["R"] == R and r["party"] == party and r["level"] == level)

    def rate(self, cell, R, v, group="all"):
        return next(r for r in self.rows if r["kind"] == "rate" and r["cell"] == f"G3_{cell}" and r["R"] == R and r["vantage"] == v and r["group"] == group)


def score(r):
    return f"{r['auc']:.4f} [{r['auc_lo']:.4f}, {r['auc_hi']:.4f}]"


def pct(r):
    return f"{100 * r['caught']:.2f}% [{100 * r['caught_lo']:.2f}, {100 * r['caught_hi']:.2f}]"


def items(t):
    """[(number, title, verdict, lines)]"""
    out = []

    def add(title, checks):
        """checks: (True, False or None for undecided, text)"""
        words = [ok for ok, _ in checks]
        word = "FAILS" if False in words else "UNDECIDED" if None in words else "HOLDS"
        out.append((len(out) + 1, title, word, [{True: "  ok    ", False: "  MISS  ", None: "  open  "}[ok] + c for ok, c in checks]))

    def inside(a, lo, hi):
        """True: the whole interval is between lo and hi. False: the whole interval is outside. None: it crosses a limit."""
        if lo < a["auc_lo"] and a["auc_hi"] < hi:
            return True
        return False if a["auc_lo"] >= hi or a["auc_hi"] <= lo else None

    def coin(cell, R, p, level):
        a = t.auc(cell, R, p, level)
        return inside(a, *COIN), f"{cell} R={R} {p}, {level}: {score(a)}"

    def bar(cell, R, p, want, prefix="filler_"):
        a = t.rate(cell, R, prefix + p, "top 1%")
        ok = {want: True, "undecided": None}.get(a["verdict"], False)
        return ok, f"{cell} R={R} {p}: {pct(a)}, upper end {100 * a['bar_hi']:.2f}%, limit {100 * a['limit']:.2f}%: {a['verdict']}"

    add("No party tells a filler packet from a real one", [coin("filler", R, p, "packet") for R in BAR_R for p in ALL])

    add("No party with one role tells which bundles hold a photo", [coin("filler", R, p, "bundle") for R in BAR_R for p in ONE_ROLE])

    c = []
    for R in BAR_R:
        a = t.auc("filler", R, "combined", "bundle")
        c.append((inside(a, 0.5, SMALL), f"filler R={R} combined, bundle: {score(a)}"))
    add("One node with every role gets a very small signal", c)

    add("Every attacker with a classifier passes the pass bar", [bar("filler", R, p, "pass") for R in BAR_R for p in NAMERS])

    c = []
    for R in BAR_R:
        for p in NAMERS:
            a = t.rate("filler", R, f"filler_{p}")
            c.append((a["caught"] <= NEAR * a["guess"], f"filler R={R} {p}: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"))
    add("Over all devices, a classifier leaves every attacker near a plain guess", c)

    c = []
    for k, least in FOUND.items():
        for p, lo in least.items():
            a = t.auc(f"plant_{k}", 100, p, "packet")
            c.append((a["auc_lo"] > lo, f"plant_{k} {p}, packet: {score(a)}, least {lo:.2f}"))
    for p in ("network", "every_link", "validator"):
        a = t.auc("plant_split", 100, p, "bundle")
        c.append((a["auc_lo"] > 0.9, f"plant_split {p}, bundle: {score(a)}, least 0.90"))
    add("The test finds every planted mistake", c)

    add("Filler that size gives away fails the pass bar", [bar(f"plant_{k}", 100, p, "fail") for k, ps in BREAKS.items() for p in ps])

    add("Order alone does no harm", [coin("plant_order", 100, p, "bundle") for p in ONE_ROLE] + [bar("plant_order", 100, p, "pass") for p in NAMERS])

    c = []
    for p in ("first_relay", "combined"):
        a = t.rate("plant_hold", 100, f"filler_{p}")
        c.append((a["caught_lo"] > a["guess"], f"plant_hold {p}, all records: {pct(a)}, a guess is {100 * a['guess']:.2f}%"))
    add("Ten seconds more at the first relay is enough to help it", c)

    c = []
    for p in ("every_link", "combined"):
        a, b = t.auc("filler", 100, p, "bundle"), t.auc("filler_no_mark", 100, p, "bundle")
        c.append((b["auc_lo"] > a["auc_hi"], f"{p}, bundle: with the mark {score(a)}, without {score(b)}"))
    add("The hourly mark hides which bundles hold a photo", c)

    add("A little recognizable filler is already too much", [bar("known10", 100, "validator", "fail", "")]
        + [bar("known50", 100, v, "fail", "") for v in ATTACKERS])
    return out


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    folder = next(x for x in a if not x.startswith("-"))
    for n, title, word, lines in items(Tables(folder)):
        print(f"{n}. {title}: {word}")
        if "-q" not in a:
            print("\n".join(lines))


if __name__ == "__main__":
    main()
