"""Judge PREDICTIONS_G5.md against a finished G5 run. The rules here are the predictions' failure rules, written before the run.

    python judge_g5.py results/G5            reads the tables of results/G5, results/G1 and results/G3

It prints every item with its verdict and every number behind it. HOLDS: every check of the item is met. FAILS: at least one
is not. UNDECIDED: nothing failed, but an interval crosses its limit, so more runs are needed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALL_R, BAR_R = (10, 30, 100, 300), (100, 300)
SAME = ("observer", "first_hop", "validator", "content_server")           # their evidence is the same as in G1
ATTACKERS = SAME + ("cred_processor", "gatekeeper", "combined", "every_link")
PAIR = (("unlinked_decoys", "bundle_mixed_decoys"), ("unlinked", "bundle_mixed"))
TIE = 0.001                                                               # item 1: ties are broken anew, so not exactly equal
NEAR = 1.5
PACKET = ("network", "every_link", "first_relay", "second_relay", "validator", "content_server", "combined")
BUNDLE = ("network", "every_link", "first_relay", "validator")
COIN = (0.49, 0.51)


class Tables:
    def __init__(self, folder):
        self.rows = [r for f in (Path(folder), ROOT / "results" / "G1", ROOT / "results" / "G3") for r in json.loads((f / "tables" / "g.json").read_text())]

    def _one(self, **kw):
        return next(r for r in self.rows if all(r.get(k) == v for k, v in kw.items()))

    def rate(self, cell, R, v, group="all"):
        return self._one(kind="rate", cell=cell, R=R, vantage=v, group=group)

    def auc(self, cell, R, party, level):
        return self._one(kind="filler", cell=cell, R=R, party=party, level=level)

    def cost(self, cell, R):
        return self._one(kind="cost", cell=cell, R=R, group="all")

    def run(self, cell, R):
        return self._one(kind="run", cell=cell, R=R)


def pct(r):
    return f"{100 * r['caught']:.2f}% [{100 * r['caught_lo']:.2f}, {100 * r['caught_hi']:.2f}]"


def score(r):
    return f"{r['auc']:.4f} [{r['auc_lo']:.4f}, {r['auc_hi']:.4f}]"


def items(t):
    """[(number, title, verdict, lines)]"""
    out = []

    def add(title, checks):
        words = [ok for ok, _ in checks]
        word = "FAILS" if False in words else "UNDECIDED" if None in words else "HOLDS"
        out.append((len(out) + 1, title, word, [{True: "  ok    ", False: "  MISS  ", None: "  open  "}[ok] + c for ok, c in checks]))

    c = []
    for a, b in PAIR:
        for R in ALL_R:
            for v in SAME:
                x, y = t.rate(f"G5_{a}", R, v), t.rate(f"G1_{b}", R, v)
                c.append((abs(x["caught"] - y["caught"]) <= TIE, f"{a} R={R} {v}: {pct(x)} against G1's {pct(y)}"))
    add("Outside attackers do exactly as in G1", c)

    c = []
    for a, b in PAIR:
        for R in ALL_R:
            x, y = t.run(f"G5_{a}", R), t.run(f"G1_{b}", R)
            c.append(((x["records"], x["unpublished"]) == (y["records"], y["unpublished"]),
                      f"{a} R={R}: {x['records']:,} records and {x['unpublished']} unpublished, against G1's {y['records']:,} and {y['unpublished']}"))
    add("The same records publish as in G1, and no filler does", c)

    c = []
    for a, _ in PAIR:
        for R in BAR_R:
            for v in ATTACKERS:
                x = t.rate(f"G5_{a}", R, v, "top 1%")
                c.append(({"pass": True, "fail": False}.get(x["verdict"]),
                          f"{a} R={R} {v}: {pct(x)}, upper end {100 * x['bar_hi']:.2f}%, limit {100 * x['limit']:.2f}%: {x['verdict']}"))
    add("Every attacker passes the pass bar", c)

    c = []
    for a, _ in PAIR:
        for R in ALL_R[1:]:
            for v in ATTACKERS:
                x = t.rate(f"G5_{a}", R, v)
                c.append((x["caught"] <= NEAR * x["guess"], f"{a} R={R} {v}: {pct(x)}, {x['caught'] / x['guess']:.2f} times a guess"))
    add("Over all devices, every attacker is near a plain guess", c)

    x, y = t.rate("G5_unlinked", 10, "every_link"), t.rate("G1_bundle_mixed", 10, "every_link")
    add("Ten phones: the every-link leak shrinks", [(x["caught_hi"] < y["caught_lo"], f"R=10 every_link, no system decoys: {pct(x)} against G1's {pct(y)}")])

    c = [(COIN[0] < x["auc_lo"] and x["auc_hi"] < COIN[1] or (False if x["auc_lo"] >= COIN[1] or x["auc_hi"] <= COIN[0] else None), f"R={R} {p}, {lv}: {score(x)}")
         for R in BAR_R for lv, ps in (("packet", PACKET), ("bundle", BUNDLE)) for p in ps for x in (t.auc("G5_unlinked_filler_decoys", R, p, lv),)]
    add("No party tells filler from real packets", c)

    x, y = t.auc("G5_unlinked_filler_decoys", 100, "combined", "bundle"), t.auc("G3_filler", 100, "combined", "bundle")
    add("One node with every role learns less", [(x["auc_hi"] < y["auc_lo"], f"R=100 combined, bundle: {score(x)} against G3's {score(y)}")])

    c = []
    for R in ALL_R:
        x, y = t.rate("G5_unlinked_no_mark", R, "content_server"), t.rate("G5_unlinked", R, "content_server")
        c.append((x["caught_lo"] > y["caught_hi"], f"R={R} content_server: without the mark {pct(x)}, with it {pct(y)}"))
    add("The hourly mark is still needed", c)

    c = []
    for a, _ in PAIR:
        for R in ALL_R:
            x = t.cost(f"G5_{a}", R)
            c.append((920 <= x["gk_day"] <= 1000, f"{a} R={R}: each gatekeeper checks {x['gk_day']:.0f} submissions per phone a day. Photos: {24 * x['captures_h']:.0f}"))
    add("The cost: the gatekeepers carry the filler", c)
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
