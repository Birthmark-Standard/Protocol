"""Judge PREDICTIONS_G6.md against a finished G6 run. The rules here are the predictions' failure rules, written before the run.

    python judge_g6.py results/G6            reads the tables of results/G6 and results/G2

It prints every item with its verdict and every number behind it. HOLDS: every check of the item is met. FAILS: at least one
is not. UNDECIDED: nothing failed, but an interval crosses its limit, so more runs are needed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KS, ALL_R, BAR_R, OFF = (1, 2, 5, 10, 20, 50), (30, 100, 300), (100, 300), ("off5", "off20")
V, KNOW = ("observer", "validator", "observer_informed", "validator_informed"), ("observer_informed", "validator_informed")
RISK = "missed over 10%"


class Tables:
    def __init__(self, folder):
        self.link, self.wait = {}, {}
        for f in (Path(folder), ROOT / "results" / "G2"):
            for r in json.loads((f / "tables" / "g.json").read_text()):
                if r["kind"] == "linked":
                    self.link[(r["cell"], r["R"], r["vantage"], r["K"], r["group"])] = r
                elif r["kind"] == "cost" and r["group"] == "all":
                    self.wait[(r["cell"], r["R"])] = r

    def rate(self, cell, R, v, K, group="all"):
        return self.link[(cell, R, v, K, group)]

    def hours(self, cell, R):
        return self.wait[(cell, R)]["publish_min"] / 60


def pct(r):
    return f"{100 * r['caught']:.2f}% [{100 * r['caught_lo']:.2f}, {100 * r['caught_hi']:.2f}]"


def items(t):
    """[(number, title, verdict, lines)]"""
    out = []

    def add(title, checks):
        words = [ok for ok, _ in checks]
        word = "FAILS" if False in words else "UNDECIDED" if None in words else "HOLDS"
        out.append((len(out) + 1, title, word, [{True: "  ok    ", False: "  MISS  ", None: "  open  "}[ok] + c for ok, c in checks]))

    def limit(cell, R, v, K, group="all"):
        a = t.rate(cell, R, v, K, group)
        return {"pass": True, "fail": False}.get(a["verdict"]), f"{cell} R={R} {v} K={K} {group}: {pct(a)}, upper end {100 * a['bar_hi']:.2f}%: {a['verdict']}"

    def higher(a, b, what):
        return a["caught_lo"] > b["caught_hi"], f"{what}: {pct(a)} against {pct(b)}"

    add("The limit holds with 24-hour marks for everyone", [limit(f"G6_all24_{o}_7d", R, v, K) for o in OFF for R in ALL_R for v in V for K in KS])
    add("With 103 phones and more it also holds for the phones that miss the most", [
        limit(f"G6_all24_{o}_7d", R, v, 50, RISK) for o in OFF for R in BAR_R for v in KNOW])
    add("24 hours beat 12 hours", [
        higher(t.rate(f"G2_{o}_delay_7d", R, v, 50), t.rate(f"G6_all24_{o}_7d", R, v, 50), f"{o} R={R} {v} K=50, 12 hours")
        for o in OFF for R in ALL_R for v in KNOW])
    add("One setting for all beats a second step for some", [
        higher(t.rate(f"G6_split_{o}_7d", R, v, 50, g), t.rate(f"G6_all24_{o}_7d", R, v, 50, g), f"{o} R={R} {v} K=50, {g}, split")
        for o, R, g in [(o, R, "all") for o in OFF for R in ALL_R] + [("off5", 30, RISK)] for v in KNOW])
    c = []
    for o in OFF:
        for R in ALL_R:
            x = t.hours(f"G6_all24_{o}_7d", R)
            c.append((12.0 <= x <= 16.0, f"{o} R={R}: {x:.1f} hours from photo to publication on average, 12-hour marks {t.hours(f'G2_{o}_delay_7d', R):.1f}"))
    add("The price in time", c)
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
