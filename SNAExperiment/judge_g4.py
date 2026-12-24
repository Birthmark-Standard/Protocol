"""Judge PREDICTIONS_G4.md against a finished G4 run. The rules here are the predictions' failure rules, written before the run.

    python judge_g4.py results/G4            reads results/G4/tables/g.json

It prints every item with its verdict and every number behind it. HOLDS: every check of the item is met. FAILS: at least one
is not. UNDECIDED: nothing failed, but an interval crosses its limit, so more runs are needed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

BAR_R = (100, 300)
ATTACKERS = ("observer", "every_link", "first_hop", "cred_processor", "gatekeeper", "combined", "content_server", "validator")
FASTER = ("bundle15", "all15", "all30", "all15_p30")                      # candidates that publish sooner than the locked schedule
SCHEDULES = FASTER + ("bundle30", "bundle60", "bundle60_p120")
NEAR = 1.5
MINUTES = dict(bundle15=(74, 83), bundle30=(83, 93), bundle60=(98, 116), all15=(45, 52), all30=(68, 76), all15_p30=(46, 54), bundle60_p120=(96, 107))
DATA = dict(bundle15=2.66, bundle30=1.33, bundle60=0.665, all15=2.66, all30=1.33, all15_p30=1.33, bundle60_p120=1.33, p30=0.665, p90=1.995)


class Tables:
    def __init__(self, folder):
        self.rows = json.loads((Path(folder) / "tables" / "g.json").read_text())

    def _one(self, **kw):
        return next(r for r in self.rows if all(r.get(k) == v for k, v in kw.items()))

    def rate(self, cell, R, v, group="all"):
        return self._one(kind="rate", cell=f"G4_{cell}", R=R, vantage=v, group=group)

    def cost(self, cell, R, group="all"):
        return self._one(kind="cost", cell=f"G4_{cell}", R=R, group=group)


def pct(r):
    return f"{100 * r['caught']:.2f}% [{100 * r['caught_lo']:.2f}, {100 * r['caught_hi']:.2f}]"


def items(t):
    """[(number, title, verdict, lines)]"""
    out = []

    def add(title, checks):
        words = [ok for ok, _ in checks]
        word = "FAILS" if False in words else "UNDECIDED" if None in words else "HOLDS"
        out.append((len(out) + 1, title, word, [{True: "  ok    ", False: "  MISS  ", None: "  open  "}[ok] + c for ok, c in checks]))

    c = []
    for s in FASTER:
        for R in BAR_R:
            for v in ATTACKERS:
                a = t.rate(s, R, v, "top 1%")
                c.append(({"pass": True, "fail": False}.get(a["verdict"]),
                          f"{s} R={R} {v}: {pct(a)}, upper end {100 * a['bar_hi']:.2f}%, limit {100 * a['limit']:.2f}%: {a['verdict']}"))
    add("The faster schedules pass the pass bar", c)

    c = []
    for s in SCHEDULES:
        for R in BAR_R:
            for v in ATTACKERS:
                a = t.rate(s, R, v)
                c.append((a["caught"] <= NEAR * a["guess"], f"{s} R={R} {v}: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"))
    add("Over all devices, every schedule is near a plain guess", c)

    c = []
    for s, (lo, hi) in MINUTES.items():
        for R in BAR_R:
            x = t.cost(s, R)["publish_min"]
            c.append((lo <= x <= hi, f"{s} R={R}: {x:.1f} minutes on average, predicted {lo} to {hi}"))
    add("The schedule sets the waiting time", c)

    c = []
    for s in FASTER:
        a, b = (t.cost(s, R)["publish_min"] for R in BAR_R)
        c.append((abs(a - b) <= 3.0, f"{s}: {a:.1f} minutes with 103 phones, {b:.1f} with 308"))
    add("The size of the crowd does not", c)

    c = []
    for s, mb in DATA.items():
        for R in BAR_R if s not in ("p30", "p90") else (100,):
            x = t.cost(s, R)
            c.append((abs(x["mb_day"] / mb - 1) <= 0.05, f"{s} R={R}: {x['mb_day']:.2f} MB a day, {x['gk_day']:.0f} checks per phone a day at each gatekeeper"))
    add("The data follows the number of packets", c)

    c = []
    for R in BAR_R:
        a, b = (t.cost(s, R, "top 1%")["publish_min"] for s in ("bundle30", "bundle15"))
        c.append((a - b >= 15.0, f"R={R}, the top 1%: {a:.0f} minutes with bundles every 30 minutes, {b:.0f} with 15"))
    add("Bundles every 15 minutes shorten the queue of the busiest phones", c)

    c = []
    for v in ("observer_informed", "validator_informed"):
        a, b = t.rate("skip100", 100, v), t.rate("skip50", 100, v)
        c.append((a["caught"] >= 2 * a["guess"], f"skip100 {v}: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"))
        c.append((b["caught_lo"] > b["guess"], f"skip50 {v}: {pct(b)}, a guess is {100 * b['guess']:.2f}%"))
    add("Leaving out filler bundles gives phones away", c)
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
