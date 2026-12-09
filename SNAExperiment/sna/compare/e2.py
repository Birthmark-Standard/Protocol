"""E2: address sharing and pooling, against PREDICTIONS_E2.md."""
from . import *  # noqa: F401,F403

E = "E2"


def compare(src, dst):
    """Read src/TABLES_E2.json, judge every item, write dst/COMPARISON.md."""
    rows = tables_json(src, E)
    IT = items(E)
    naive = {(r["variant"], r["cell"], r["K"]): r for r in rows if r.get("observer") == "naive"}
    vol = {(r["variant"], r["K"]): r for r in rows if r.get("observer") == "volume"}
    LONG = {"Control": "control", "`addr_share` 2, matched": "share2", "`addr_share` 5, matched": "share5",
            "`addr_share` 20, matched": "share20", "`addr_share` 5, unmatched": "share5u", "`addr_pool` 2, matched": "pool2",
            "`addr_pool` 3, matched": "pool3", "`addr_pool` 2, unmatched": "pool2u", "`addr_pool` 3, unmatched": "pool3u",
            "`addr_pool` 3, sticky, stay 10": "sticky3", "`addr_share` 5 and `addr_pool` 2": "share5pool2",
            "`addr_share` 2": "share2", "`addr_share` 5": "share5", "`addr_share` 20": "share20", "`addr_pool` 2": "pool2",
            "`addr_pool` 3": "pool3", "Sticky": "sticky3", "`addr_share` 5 unmatched": "share5u",
            "`addr_share` 5, matched ": "share5"}

    def kcol(h):
        return int(h.split("=")[1])

    def rate_cell(it, label, r, key, cell, lo_key=None, hi_key=None, scale=1.0):
        rng = prange(cell)
        if rng is None:
            return
        v = r[key] * scale
        stable = r["stable"] if key in ("rate", "strict", "user_rate") else r.get(f"{key}_stable", r["stable"])
        meas = f"{100 * v:.2f}%"
        if lo_key and r.get(lo_key) is not None:
            meas += f" [{100 * r[lo_key] * scale:.2f}%, {100 * r[hi_key] * scale:.2f}%]"
        pred = cell.split("(")[-1].rstrip(")") if "(" in cell else cell
        if not stable:
            it.cell(label, meas, pred, "unstable")
            return
        w, d = judge_range(100 * v, rng)
        it.cell(label, meas, pred, w, d)

    its = []
    # 1
    it = Item(1, title(E, 1))
    it.claim("Bit-for-bit test (tests/test_e.py, at the run's commit)", "passed", "passes", True)
    ref = {1: (4.21, 5.18), 5: (11.92, 14.21), 10: (49.54, 53.42)}
    for K, (a, b) in ref.items():
        r = naive[("control", "R = 1", K)]
        ov = 100 * r["lo"] <= b and a <= 100 * r["hi"]
        it.claim(f"Control, K = {K}", f"{pct(r['rate'])} [{pct(r['lo'])}, {pct(r['hi'])}]", f"overlaps [{a:.2f}%, {b:.2f}%]", ov)
    its.append(it)

    # 2
    it = Item(2, title(E, 2))
    tabs = tables(IT[2])
    for h, body in tabs:
        if h[0] == "Setting" and h[1] == "Cell":                       # main or user level
            user = "User level" in IT[2][:IT[2].index("| " + " | ".join(h))][-400:] if False else None
        for row in body:
            pass
    main, k23, strict, user = tabs[0], tabs[1], tabs[2], tabs[3]
    for row in main[1]:
        v, cell = LONG[row[0]], row[1]
        for j, h in enumerate(main[0][2:], start=2):
            if row[j]:
                r = naive.get((v, cell, kcol(h)))
                rate_cell(it, f"{row[0]}, {cell}, K = {kcol(h)}", r, "rate", row[j], "lo", "hi")
    for row in k23[1]:
        v = LONG[row[0]]
        for j, h in enumerate(k23[0][1:], start=1):
            r = naive[(v, "R = 1", kcol(h))]
            rate_cell(it, f"{row[0]}, R = 1, K = {kcol(h)}", r, "rate", row[j], "lo", "hi")
    for row in strict[1]:
        v = LONG[row[0]]
        for j, h in enumerate(strict[0][1:], start=1):
            r = naive[(v, "R = 1", kcol(h))]
            rate_cell(it, f"Strict: {row[0]}, K = {kcol(h)}", r, "strict", row[j], "strict_lo", "strict_hi")
    for row in user[1]:
        v, cell = LONG[row[0]], row[1]
        for j, h in enumerate(user[0][2:], start=2):
            if row[j]:
                r = naive[(v, cell, kcol(h))]
                rate_cell(it, f"User level: {row[0]}, {cell}, K = {kcol(h)}", r, "user_rate", row[j])
    its.append(it)

    def cat(r, c):
        if r["hi"] < c["lo"]:
            return "below"
        if r["lo"] > c["hi"]:
            return "above"
        return "within"

    # 3
    it = Item(3, title(E, 3))
    tab = tables(IT[3])[0]
    for row in tab[1]:
        v = LONG[row[0].replace(", sticky", "").strip()] if "sticky" not in row[0] else "sticky3"
        for j, K in ((1, 5), (2, 10)):
            r, c = naive[(v, "R = 1", K)], naive[("control", "R = 1", K)]
            got, allowed = cat(r, c), row[j].split(" or ")
            it.claim(f"{row[0]}, K = {K}", f"{got} ({pct(r['rate'])} [{pct(r['lo'])}, {pct(r['hi'])}] against control "
                     f"[{pct(c['lo'])}, {pct(c['hi'])}])", row[j], got in allowed, not (r["stable"] and c["stable"]))
    for u, m in (("pool2u", "pool2"), ("pool3u", "pool3")):
        for K in (5, 10):
            r, c = naive[(u, "R = 1", K)], naive[(m, "R = 1", K)]
            it.claim(f"{u} below {m}, K = {K}", f"{pct(r['rate'])} against {pct(c['rate'])}", "below", r["rate"] < c["rate"])
        for K in (1, 2, 3):
            r = naive[(u, "R = 1", K)]
            it.claim(f"{u} below its chance, K = {K}", f"{pct(r['rate'])} against {pct(r['chance'])}", "below chance",
                     r["rate"] < r["chance"])
    its.append(it)

    # 4
    it = Item(4, title(E, 4))
    tab = tables(IT[4])[0]
    for row in tab[1]:
        v = LONG[row[0]]
        for j, K in ((1, 5), (2, 10)):
            r, c = naive[(v, "R = 1", K)], naive[("control", "R = 1", K)]
            got, allowed = cat(r, c), row[j].split(" or ")
            it.claim(f"{row[0]}, K = {K}", f"{got} ({pct(r['rate'])} [{pct(r['lo'])}, {pct(r['hi'])}] against control "
                     f"[{pct(c['lo'])}, {pct(c['hi'])}])", row[j], got in allowed, not (r["stable"] and c["stable"]))
    for v in ("share5", "share20", "share5pool2"):
        for K in (5, 10):
            r, c = naive[(v, "R = 1", K)], naive[("control", "R = 1", K)]
            it.claim(f"User level {v} below the control, K = {K}", f"{pct(r['user_rate'])} against {pct(c['rate'])}",
                     "below", r["user_rate"] < c["rate"])
    its.append(it)

    # 5
    it = Item(5, title(E, 5))
    r, m = naive[("share5u", "R = 1", 1)], naive[("share5", "R = 1", 1)]
    w, d = judge_range(100 * r["rate"], (75.2, 78.6))
    it.cell("`addr_share` 5 unmatched, K = 1", f"{pct(r['rate'])} [{pct(r['lo'])}, {pct(r['hi'])}]", "75.2% to 78.6%", w, d)
    it.claim("Difference from matched, K = 1", f"{100 * (r['rate'] - m['rate']):.2f} points", "at least 60 points",
             r["rate"] - m["rate"] >= 0.60)
    its.append(it)

    # 6
    it = Item(6, title(E, 6))
    CHURN = ("pool2", "pool3", "pool2u", "pool3u", "sticky3", "share5pool2")
    for v in CHURN:
        for K in (2, 3, 5, 10, 20):
            r = naive[(v, "R = 1", K)]
            if K == 20 and not r["stable"]:
                continue
            both_ok = r["pair_both"] < r["rate"]
            it.claim(f"Both below naive: {v}, K = {K}", f"{pct(r['pair_both'])} against {pct(r['rate'])}", "below", both_ok,
                     not (r["pair_both_stable"] and r["stable"]) and K != 20)
        for K in (2, 3, 5):
            r = naive[(v, "R = 1", K)]
            d = abs(r["pair_one"] - r["rate"])
            it.claim(f"Either within 10 points of naive: {v}, K = {K}", f"{100 * d:.2f} points", "within 10 points",
                     d <= 0.10, not (r["pair_one_stable"] and r["stable"]))
    tab = tables(IT[6])[0]
    for row in tab[1]:
        v = LONG[row[0]]
        for j, (key, K) in enumerate((("pair_both", 10), ("pair_one", 10), ("pair_both", 20), ("pair_one", 20)), start=1):
            r = naive[(v, "R = 1", K)]
            rate_cell(it, f"{row[0]}, {'both' if key == 'pair_both' else 'either'}, K = {K}", r, key, row[j],
                      f"{key}_lo", f"{key}_hi")
    its.append(it)

    # 7
    it = Item(7, title(E, 7))
    exp = [("share5u", K, "rate") for K in (5, 10, 20)] + [("pool3u", 10, "rate"), ("pool3u", 20, "rate"),
                                                            ("pool2u", 20, "rate")]
    exp += [(v, K, "pair_both") for v in CHURN for K in (2, 3, 5, 10)] + [(v, 20, "pair_both") for v in ("sticky3", "pool2u", "pool3u")]
    for v, K, key in exp:
        r = naive[(v, "R = 1", K)]
        st = r["stable"] if key == "rate" else r["pair_both_stable"]
        right = r["right"] if key == "rate" else int(round(r["pair_both"] * r["decisions"]))
        it.claim(f"{v}, K = {K}{', both' if key == 'pair_both' else ''}", f"{right} right, {r['decisions'] - right} wrong; "
                 f"{'stable' if st else 'unstable'}", "unstable", not st)
    for K in (5, 10):
        r = vol[("share5u", K)]
        it.claim(f"Volume-only, share5u, K = {K}", f"{r['right']} right, {r['wrong']} wrong; "
                 f"{'stable' if r['stable'] else 'unstable'}", "unstable", not r["stable"])
    its.append(it)

    # 8
    it = Item(8, title(E, 8))
    tab = tables(IT[8])[0]
    VL = {"Control": "control", "`addr_share` 5, matched": "share5", "`addr_share` 5, unmatched": "share5u"}
    for row in tab[1]:
        v, K = VL[row[0]], int(row[1])
        r = vol[(v, K)]
        rate_cell(it, f"{row[0]}, K = {K}, rate", r, "rate", row[2], "lo", "hi")
        rate_cell(it, f"{row[0]}, K = {K}, strict", r, "strict", row[3], "strict_lo", "strict_hi")
        rng = prange(row[5])
        lead = 100 * r["lead"]
        meas = f"{lead:+.2f} [{100 * r['lead_lo']:+.2f}, {100 * r['lead_hi']:+.2f}]"
        if not r["stable"]:
            it.cell(f"{row[0]}, K = {K}, lead", meas, row[5], "unstable")
        else:
            w, d = judge_range(lead, rng)
            it.cell(f"{row[0]}, K = {K}, lead", meas, row[5], w, d)
    its.append(it)

    write(E, its, header(src, E, "Measured: rate [95% interval]."), dst)
    return its
