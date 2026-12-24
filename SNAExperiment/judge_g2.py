"""Judge PREDICTIONS_G2.md against a finished G2 run. The rules here are the predictions' failure rules, written before the run.

    python judge_g2.py results/G2            reads results/G2/tables/g.json

It prints every item with its verdict and every number behind it. HOLDS: every check of the item is met. FAILS: at least one
is not. UNDECIDED: nothing failed, but an interval crosses its limit, so more runs are needed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ALL_R, BAR_R, DAYS = (30, 100, 300), (100, 300), (1, 7)
KS = (1, 2, 5, 10, 20, 50)
PLAIN = ("observer", "validator", "content_server")
KNOW = ("observer_informed", "validator_informed")                 # they know when each phone missed its bundles
LIMIT = 0.10
NEAR = 2.0                                                         # item 1: at most this many times a plain guess


class Tables:
    def __init__(self, folder):
        self.rows = {(r["cell"][3:], r["R"], r["vantage"], r["K"], r["group"]): r
                     for r in json.loads((Path(folder) / "tables" / "g.json").read_text()) if r["kind"] == "linked"}

    def rate(self, cell, R, v, K, group="all"):
        return self.rows[(cell, R, v, K, group)]


def pct(r):
    return f"{100 * r['caught']:.2f}% [{100 * r['caught_lo']:.2f}, {100 * r['caught_hi']:.2f}]"


def items(t):
    """[(number, title, verdict, lines)]"""
    out = []

    def add(title, checks):
        words = [ok for ok, _ in checks]
        word = "FAILS" if False in words else "UNDECIDED" if None in words else "HOLDS"
        out.append((len(out) + 1, title, word, [{True: "  ok    ", False: "  MISS  ", None: "  open  "}[ok] + c for ok, c in checks]))

    def limit(cell, R, v, K):
        a = t.rate(cell, R, v, K)
        return {"pass": True, "fail": False}.get(a["verdict"]), f"{cell} R={R} {v} K={K}: {pct(a)}, upper end {100 * a['bar_hi']:.2f}%: {a['verdict']}"

    def higher(a, b, what):
        """a's interval lies wholly above b's."""
        return a["caught_lo"] > b["caught_hi"], f"{what}: {pct(a)} against {pct(b)}"

    c = []
    for d in DAYS:
        for R in ALL_R:
            for v in PLAIN:
                for K in (1, 20, 50):
                    a = t.rate(f"on_{d}d", R, v, K)
                    c.append((a["caught"] <= NEAR * a["guess"], f"on_{d}d R={R} {v} K={K}: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"))
    add("Phones that never miss a bundle: linked photos add nothing", c)

    c = []
    for R in ALL_R:
        a = t.rate("off5_7d", R, "observer_informed", 50)
        c.append((a["caught_lo"] > LIMIT, f"off5_7d R={R} observer_informed K=50: {pct(a)}"))
    add("The attack works on the hourly default", c)

    add("The limit holds with the delay setting on", [limit(f"off5_delay_{d}d", R, v, K) for d in DAYS for R in BAR_R for v in PLAIN + KNOW for K in KS])
    add("It also holds in a crowd of 31 phones", [limit(f"off5_delay_{d}d", 30, v, K) for d in DAYS for v in PLAIN + KNOW for K in KS])
    add("It also holds when phones are offline 20% of the time", [limit(f"off20_delay_{d}d", R, v, K) for d in DAYS for R in BAR_R for v in PLAIN + KNOW for K in KS])

    add("The delay setting beats the hourly default", [
        higher(t.rate(f"{o}_{d}d", R, v, K), t.rate(f"{o}_delay_{d}d", R, v, K), f"{o}_{d}d R={R} {v} K={K}, hourly")
        for o in ("off5", "off20") for d in DAYS for R in ALL_R for v in KNOW for K in (20, 50)])

    add("Knowing which bundles a phone missed is what helps", [
        higher(t.rate(f"off5_{d}d", R, "observer_informed", K), t.rate(f"off5_{d}d", R, "observer", K), f"off5_{d}d R={R} K={K}, knows the gaps")
        for d in DAYS for R in BAR_R for K in (20, 50)])

    add("A larger crowd helps", [
        higher(t.rate(f"off5_{d}d", a, "observer_informed", 20), t.rate(f"off5_{d}d", b, "observer_informed", 20), f"off5_{d}d K=20, R={a} against R={b}")
        for d in DAYS for a, b in ((30, 100), (100, 300))])

    add("Faster publication costs protection for linked photos", [
        higher(t.rate(f"off5_{s}_{d}d", R, "observer_informed", 20), t.rate(f"off5_{d}d", R, "observer_informed", 20), f"{s}_{d}d R={R} K=20 against hourly")
        for s in ("all15", "all30") for d in DAYS for R in BAR_R])

    add("The hourly mark helps against a content server", [
        higher(t.rate(f"off5_no_mark_{d}d", R, "content_server", 20), t.rate(f"off5_{d}d", R, "content_server", 20), f"off5_{d}d R={R} content_server K=20, without the mark")
        for d in DAYS for R in BAR_R])

    c = []
    for R in BAR_R:
        a, b = (t.rate("off5_7d", R, "observer_informed", 50, g) for g in ("missed under 2%", "missed over 10%"))
        c.append((a["caught"] < LIMIT, f"off5_7d R={R} K=50, phones that missed under 2%: {pct(a)}"))
        c.append((b["caught"] > 0.5, f"off5_7d R={R} K=50, phones that missed over 10%: {pct(b)}"))
        a, b = (t.rate("off5_delay_7d", R, "observer_informed", 50, g) for g in ("missed under 2%", "missed over 10%"))
        c.append(higher(b, a, f"off5_delay_7d R={R} K=50, missed over 10% against under 2%"))
    add("The risk sits with phones that miss many bundles", c)

    c = []
    for K in (20, 50):
        a, b = (t.rate("off5_every_link_1d", 100, v, K) for v in ("every_link", "observer_informed"))
        c.append((a["caught_lo"] <= b["caught_hi"], f"off5_every_link_1d R=100 K={K}: {pct(a)} against the observer that knows the gaps {pct(b)}"))
    add("Seeing every link adds nothing here", c)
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
