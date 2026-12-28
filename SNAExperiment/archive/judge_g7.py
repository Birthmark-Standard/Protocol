"""Judge PREDICTIONS_G7.md against a finished G7 run. The rules here are the predictions' failure rules, written before the run.

    python judge_g7.py results/G7            reads the tables of results/G7 and results/G6

It prints every item with its verdict and every number behind it. HOLDS: every check of the item is met. FAILS: at least one
is not. UNDECIDED: nothing failed, but an interval crosses its limit, so more runs are needed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ATTACKERS = ("observer", "every_link", "first_hop", "cred_processor", "gatekeeper", "combined", "content_server", "validator")
KS, ALL_R, BAR_R, OFF = (1, 2, 5, 10, 20, 50), (30, 100, 300), (100, 300), ("off5", "off20")
KNOW = ("observer_informed", "validator_informed")
LINKERS = ("observer", "validator", "content_server") + KNOW
RISK, LIMIT, NEAR, COIN = "missed over 10%", 0.10, 1.5, (0.49, 0.51)
PACKET = ("network", "every_link", "first_relay", "second_relay", "validator", "content_server", "combined")
BUNDLE = ("network", "every_link", "first_relay", "validator")


class Tables:
    def __init__(self, folder):
        self.rows = {}
        for f in (Path(folder), ROOT / "results" / "G6"):
            for r in json.loads((f / "tables" / "g.json").read_text()):
                k = {"linked": (r.get("vantage"), r.get("K"), r.get("group")), "rate": (r.get("vantage"), r.get("group")),
                     "filler": (r.get("party"), r.get("level")), "cost": (r.get("group"),)}.get(r["kind"], ())
                self.rows[(r["kind"], r["cell"], r["R"]) + k] = r

    def get(self, *key):
        return self.rows[key]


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
        a = t.get("linked", cell, R, v, K, group)
        return {"pass": True, "fail": False}.get(a["verdict"]), f"{cell[3:]} R={R} {v} K={K} {group}: {pct(a)}, upper end {100 * a['bar_hi']:.2f}%: {a['verdict']}"

    c = []
    for R in (10, 30):
        for v in ATTACKERS:
            a = t.get("rate", "G7_small", R, v, "all")
            c.append((a["caught"] <= NEAR * a["guess"], f"small R={R} {v}: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"))
        for v in ATTACKERS:
            a = t.get("rate", "G7_small_decoys", R, v, "all")
            c.append((a["caught_lo"] <= a["guess"], f"small_decoys R={R} {v}: {pct(a)}, a guess is {100 * a['guess']:.2f}%"))
    add("Small crowds: every attacker is near a plain guess", c)

    c = []
    for R in BAR_R:
        for v in ATTACKERS:
            a = t.get("rate", "G7_control", R, v, "top 1%")
            c.append(({"fail": True, "pass": False}.get(a["verdict"]), f"control R={R} {v}: {pct(a)}, limit {100 * a['limit']:.2f}%: {a['verdict']}"))
    add("The control fails the pass bar", c)

    c = []
    for R in BAR_R:
        for lv, ps in (("packet", PACKET), ("bundle", BUNDLE)):
            for p in ps:
                a = t.get("filler", "G7_filler", R, p, lv)
                ok = True if COIN[0] < a["auc_lo"] and a["auc_hi"] < COIN[1] else False if a["auc_lo"] >= COIN[1] or a["auc_hi"] <= COIN[0] else None
                c.append((ok, f"R={R} {p}, {lv}: {a['auc']:.4f} [{a['auc_lo']:.4f}, {a['auc_hi']:.4f}]"))
    add("No party tells filler from real packets", c)

    add("The delay setting keeps linked photos under the limit", [limit(f"G7_delay_{o}_7d", R, v, K) for o in OFF for R in ALL_R for v in LINKERS for K in KS])
    add("With 103 phones and more, also for the phones that miss the most", [limit(f"G7_delay_{o}_7d", R, v, 50, RISK) for o in OFF for R in BAR_R for v in KNOW])

    c = []
    for o in OFF:
        for R in ALL_R:
            for v in KNOW:
                a, b = t.get("linked", f"G7_delay_{o}_7d", R, v, 50, "all"), t.get("linked", f"G6_all24_{o}_7d", R, v, 50, "all")
                c.append((a["caught_lo"] <= b["caught_hi"], f"{o} R={R} {v}: {pct(a)} against {pct(b)} on the old schedule"))
    add("It protects as well as on the old schedule", c)

    c = []
    for R in ALL_R:
        a = t.get("linked", "G7_linked_off5_7d", R, "observer_informed", 50, "all")
        c.append((a["caught_lo"] > LIMIT, f"R={R} observer_informed K=50, no delay setting: {pct(a)}"))
    add("Without the setting, linked photos are exposed", c)

    c = []
    for R in (10, 30):
        x = t.get("cost", "G7_small", R, "all")["publish_min"]
        c.append((46 <= x <= 55, f"R={R}: {x:.1f} minutes from photo to publication on average"))
    for o in OFF:
        for R in ALL_R:
            x = t.get("cost", f"G7_delay_{o}_7d", R, "all")["publish_min"] / 60
            c.append((11.5 <= x <= 16.0, f"delay setting, {o} R={R}: {x:.1f} hours"))
    add("The waiting times", c)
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
