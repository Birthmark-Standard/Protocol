"""Judge PREDICTIONS_H.md against a finished H run. The rules here are the predictions' failure rules, written before the run.

    python judge_h.py results/H            reads results/H/tables/h.json

It prints every item with its verdict and every number behind it. HOLDS: every check of the item is met. FAILS: at least one
is not. UNDECIDED: nothing failed, but an interval crosses its limit, so more runs are needed. A cell without tables, because it
failed or was not run, leaves its item UNDECIDED."""
from __future__ import annotations

import json
import sys
from pathlib import Path

CROWDS, BAR, WEEK = (10, 30, 100, 300), (100, 300), (30, 100, 300)
EIGHT = ("observer", "every_link", "first_hop", "cred_processor", "gatekeeper", "combined", "content_server", "validator")
NINE = EIGHT + ("second_relay",)
LINKERS = ("observer", "validator", "content_server", "observer_informed", "validator_informed", "every_link", "second_relay")
KNOW = ("observer_informed", "validator_informed", "every_link")                  # they know which bundles each device missed
KS = (1, 2, 5, 10, 20, 50)
OFF, DELAY = "H2_off5_7d", ("H2_delay_off5_7d", "H2_delay_off20_7d")
RISK, NEVER = "missed over 10%", "never missed"

LIMIT = 0.10                     # linked records, up to 50 of them: at most 1 in 10
NEAR = 1.5                       # "near a plain guess", as in G1 and G7
SMALL_CROWD = 2.0                # item 3: the observer of every link among 10 devices, times a guess
GROUP = 0.0005                   # item 5: the largest group that is right more than half the time, as a share of the guesses
MINUTES, P95 = (50.0, 58.0), 75.0
HOURS = (15.0, 22.0)
PEAK = (7.0, 11.0)               # item 12: the peak minute of the daily release, times the normal rate
OVER = (0.03, 0.10)              # item 13: devices that take more captures than the daily places can carry
COIN, SMALL = (0.49, 0.51), (0.50, 0.52)
PACKET = ("network", "every_link", "first_relay", "second_relay", "validator", "content_server", "combined")
ONE_ROLE = ("network", "every_link", "first_relay", "validator")
NAMERS = ONE_ROLE + ("combined",)
READERS = ("first_relay", "second_relay", "combined")
FOUND = {                        # planted mistake: {party: least packet score}, as in G3 with this design's scratch sample
    "split": {p: 0.95 for p in PACKET},
    "size": {p: 0.55 for p in PACKET},
    "order": dict(network=0.85, every_link=0.85, first_relay=0.58, combined=0.58),
    "hold": dict(first_relay=0.57, combined=0.57)}
BREAKS = {"split": NAMERS, "size": ("network", "every_link")}
NO_MARK = 1.5                    # item 19: a content channel server without the marks, times a guess


class Missing(Exception):
    pass


class Tables:
    def __init__(self, folder):
        self.rows = {}
        for r in json.loads((Path(folder) / "tables" / "h.json").read_text(encoding="utf-8")):
            k = {"linked": (r.get("vantage"), r.get("K"), r.get("group")), "rate": (r.get("vantage"), r.get("group")), "conf": (r.get("vantage"),),
                 "filler": (r.get("party"), r.get("level")), "cost": (r.get("group"),), "load": (r.get("role"),)}.get(r["kind"], ())
            self.rows[(r["kind"], r["cell"], r["N"]) + k] = r

    def get(self, *key):
        if key not in self.rows:
            raise Missing(" ".join(str(x) for x in key))
        return self.rows[key]


def pct(r):
    if r["caught"] is None:
        return "no data"
    return f"{100 * r['caught']:.2f}% [{100 * r['caught_lo']:.2f}, {100 * r['caught_hi']:.2f}]"


def score(r):
    return f"{r['auc']:.4f} [{r['auc_lo']:.4f}, {r['auc_hi']:.4f}]"


def items(t):
    """[(number, title, verdict, lines)]"""
    out = []

    def add(title, checks):
        """checks: functions that give (True, False or None for undecided, text)."""
        got = []
        for c in checks:
            try:
                got.append(c())
            except Missing as e:
                got.append((None, f"no data: {e}"))
        words = [ok for ok, _ in got]
        word = "FAILS" if False in words else "UNDECIDED" if None in words else "HOLDS"
        out.append((len(out) + 1, title, word, [{True: "  ok    ", False: "  MISS  ", None: "  open  "}[ok] + x for ok, x in got]))

    def bar(cell, N, v, want):
        def f():
            a = t.get("rate", cell, N, v, "top 1%")
            top = "-" if a["bar_hi"] is None else f"{100 * a['bar_hi']:.2f}%"
            return {want: True, "undecided": None, "no data": None}.get(a["verdict"], False), f"{cell} {N} devices, {v}, top 1%: {pct(a)}, upper end {top}, limit {100 * a['limit']:.2f}%: {a['verdict']}"
        return f

    def near(cell, N, v, times=NEAR):
        def f():
            a = t.get("rate", cell, N, v, "all")
            return a["caught"] <= times * a["guess"], f"{cell} {N} devices, {v}: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"
        return f

    def link(cell, N, v, K, group="all"):
        def f():
            a = t.get("linked", cell, N, v, K, group)
            top = a["bar_hi"]
            ok = None if top is None else True if top < LIMIT else False if a["caught_lo"] > LIMIT else None
            return ok, f"{cell} {N} devices, {v}, K={K}, {group}: {pct(a)}, upper end {'-' if top is None else f'{100 * top:.2f}%'}"
        return f

    def inside(cell, N, p, level, lim=COIN):
        def f():
            a = t.get("filler", cell, N, p, level)
            ok = True if lim[0] < a["auc_lo"] and a["auc_hi"] < lim[1] else False if a["auc_lo"] >= lim[1] or a["auc_hi"] <= lim[0] else None
            return ok, f"{cell} {N} devices, {p}, {level}: {score(a)}"
        return f

    def least(cell, N, p, level, lo):
        def f():
            a = t.get("filler", cell, N, p, level)
            return a["auc_lo"] > lo, f"{cell} {N} devices, {p}, {level}: {score(a)}, least {lo:.2f}"
        return f

    # ------------------------------------------------------------------ H1
    add("With 100 and 300 devices every attacker passes the pass bar", [bar("H1_single", N, v, "pass") for N in BAR for v in NINE])

    add("Over all records every attacker is near a plain guess", [near("H1_single", N, v) for N in WEEK for v in NINE]
        + [near("H1_single", 10, v) for v in NINE if v != "every_link"])

    def small():
        a = t.get("rate", "H1_single", 10, "every_link", "all")
        ok = a["caught_lo"] > a["guess"] and a["caught"] <= SMALL_CROWD * a["guess"]
        return ok, f"H1_single 10 devices, every_link: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"
    add("Among 10 devices the observer of every link does better than a guess, at most twice as well", [small])

    add("System decoys bring every attacker in a small crowd near a plain guess", [near("H1_decoys", N, v) for N in (10, 30) for v in NINE])

    def group(N, v):
        def f():
            a = t.get("conf", "H1_single", N, v)
            return a["half"] <= GROUP * a["guesses"], f"H1_single {N} devices, {v}: {a['half']} of {a['guesses']:,} guesses ({100 * a['half'] / a['guesses']:.4f}%), ROC area {a['auc']:.3f}"
        return f
    add("No attacker has a group of guesses that is right more than half the time", [group(N, v) for N in CROWDS for v in NINE if (N, v) != (10, "every_link")])

    def quick(N):
        def f():
            a = t.get("cost", "H1_single", N, "all")
            return MINUTES[0] <= a["publish_min"] <= MINUTES[1] and a["publish_p95"] <= P95, f"H1_single {N} devices: mean {a['publish_min']:.1f} minutes, 95% within {a['publish_p95']:.1f}, longest {a['publish_max']:.0f}"
        return f

    def slow(N):
        def f():
            a = t.get("cost", "H1_delay", N, "all")
            return HOURS[0] <= a["publish_min"] / 60 <= HOURS[1], f"H1_delay {N} devices: mean {a['publish_min'] / 60:.1f} hours, 95% within {a['publish_p95'] / 60:.1f}, longest {a['publish_max'] / 60:.1f}"
        return f
    add("The time from capture to publication", [quick(N) for N in CROWDS] + [slow(N) for N in CROWDS])

    def lost(cell, N):
        def f():
            a = t.get("run", cell, N)
            return a["lost"] == 0, f"{cell} {N} devices: {a['lost']} lost of {a['records'] + a['lost']:,} that left"
        return f
    add("Every capture that leaves a device publishes", [lost("H1_single", N) for N in CROWDS] + [lost("H1_decoys", N) for N in (10, 30)] + [lost("H1_delay", N) for N in CROWDS]
        + [lost(c, N) for c in (OFF,) + DELAY for N in WEEK])

    # ------------------------------------------------------------------ H2
    add("The delay setting keeps linked records under the limit", [link(c, N, v, K) for c in DELAY for N in WEEK for v in LINKERS for K in KS])
    add("With 100 devices and more, also for the devices that miss the most", [link(c, N, v, 50, RISK) for c in DELAY for N in BAR for v in KNOW])

    def exposed(N, v):
        def f():
            a = t.get("linked", OFF, N, v, 50, "all")
            return a["caught_lo"] > LIMIT, f"{OFF} {N} devices, {v}, K=50: {pct(a)}"
        return f
    add("Without the setting, missed bundles expose linked records", [exposed(N, v) for N in WEEK for v in KNOW])
    add("Devices that never miss a bundle are not exposed", [link(OFF, N, v, 50, NEVER) for N in BAR for v in LINKERS])

    def peak(c, N, role):
        def f():
            a = t.get("load", c, N, role)
            return PEAK[0] <= a["times"] <= PEAK[1], (f"{c} {N} devices, {role} servers: {a['times']:.1f} times the normal rate in the peak minute, {a['release_times']:.1f} over the release hour. "
                                                      f"The peak after an ordinary mark is {a['ordinary_times']:.1f}")
        return f
    add("The daily release is a peak of 7 to 11 times the normal rate", [peak(c, N, r) for c in (OFF,) + DELAY for N in WEEK for r in ("credential", "content")])

    def full(c, N):
        def f():
            a = t.get("run", c, N)
            return OVER[0] <= a["over_capacity"] <= OVER[1] and a["waiting"] > 0, (f"{c} {N} devices: {100 * a['over_capacity']:.1f}% of devices take more than {a['capacity_day']:.0f} captures a day. "
                                                                                 f"{100 * a['waiting'] / (a['waiting'] + a['records']):.1f}% of the captures had not left by the end")
        return f
    add("Two places a bundle are too few for the busiest devices with the delay setting", [full(c, N) for c in DELAY for N in BAR])

    # ------------------------------------------------------------------ H3
    add("No party tells a filler packet from a real one with the same kind of mark", [inside("H3_filler", N, p, "packet") for N in BAR for p in PACKET])
    add("No party with one role tells which bundles hold a capture", [inside("H3_filler", N, p, "bundle") for N in BAR for p in ONE_ROLE]
        + [inside("H3_filler", N, "combined", "bundle", SMALL) for N in BAR])
    add("Every attacker with a classifier passes the pass bar", [bar("H3_filler", N, f"filler_{p}", "pass") for N in BAR for p in NAMERS])
    add("When everyone recognizes filler, every attacker fails the pass bar", [bar("H3_control", N, v, "fail") for N in BAR for v in NINE])
    add("The filler test finds every planted mistake", [least(f"H3_plant_{k}", 100, p, "packet", lo) for k, w in FOUND.items() for p, lo in w.items()]
        + [bar(f"H3_plant_{k}", 100, f"filler_{p}", "fail") for k, w in BREAKS.items() for p in w])

    def helped(N):
        def f():
            a = t.get("rate", "H3_no_mark", N, "content_server", "all")
            return a["caught_lo"] > NO_MARK * a["guess"], f"H3_no_mark {N} devices, content_server: {pct(a)}, {a['caught'] / a['guess']:.2f} times a guess"
        return f
    add("Without the marks a content channel server does better than a guess", [helped(N) for N in CROWDS])
    add("Without the filler schedule every attacker fails the pass bar", [bar("H3_none", N, v, "fail") for N in BAR for v in NINE if v != "every_link"])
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
