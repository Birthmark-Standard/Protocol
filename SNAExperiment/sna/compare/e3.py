"""E3: the observer ladder on the W workloads, against PREDICTIONS_E3.md."""
from . import *  # noqa: F401,F403

E = "E3"


def compare(src, dst):
    """Read src/TABLES_E3.json, judge every item, write dst/COMPARISON.md."""
    rows = tables_json(src, E)
    IT = items(E)
    R = {(r["variant"], r["cell"], r["observer"], r["K"]): r for r in rows if "rate" in r}
    CI = {(r["variant"], r["cell"]): r for r in rows if r.get("observer") == "capture inference"}
    WL = {"W0": "W0", "W1": "W1", "W2": "W2", "W3": "W3", "W3mis": "W3mis", "W1mis": "W1mis", "W2mis": "W2mis",
          "`addr_share` 5 unmatched (address level)": "share5u", "`addr_share` 5 unmatched": "share5u"}
    OBS = ["naive", "rate", "rate_fit", "capture", "oracle"]
    OL = {"Capture-aware": "capture", "Oracle (upper bound)": "oracle", "Rate-aware, fitted": "rate_fit",
          "Rate-aware, Poisson": "rate"}
    NAME = {"naive": "naive", "rate": "Poisson", "rate_fit": "fitted", "capture": "capture-aware", "oracle": "oracle"}

    def rate_cell(it, label, r, cell):
        rng = prange(cell)
        if rng is None:
            return
        meas = f"{pct(r['rate'])} [{pct(r['lo'])}, {pct(r['hi'])}]"
        pred = cell.split("(")[-1].rstrip(")") if "(" in cell else cell
        if not r["stable"]:
            it.cell(label, meas, pred, "unstable")
            return
        w, d = judge_range(100 * r["rate"], rng)
        it.cell(label, meas, pred, w, d)

    def lead_cell(it, label, r, cell):
        rng = prange(cell)
        meas = f"{100 * r['lead']:+.2f} [{100 * r['lead_lo']:+.2f}, {100 * r['lead_hi']:+.2f}]"
        if not r["stable"]:
            it.cell(label, meas, cell, "unstable")
            return
        w, d = judge_range(100 * r["lead"], rng)
        it.cell(label, meas, cell, w, d)

    its = []
    it = Item(1, title(E, 1))
    h, body = tables(IT[1])[0]
    for row in body:
        v, cell = WL[row[0]], row[1]
        for j, o in enumerate(OBS, start=2):
            rate_cell(it, f"{row[0]}, {cell}, {NAME[o]}", R[(v, cell, o, 1)], row[j])
    its.append(it)

    it = Item(2, title(E, 2))
    h, body = tables(IT[2])[0]
    for row in body:
        v, K = WL[row[0]], int(row[1])
        for j, o in enumerate(OBS, start=2):
            rate_cell(it, f"{row[0]}, K = {K}, {NAME[o]}", R[(v, "R = 1", o, K)], row[j])
    its.append(it)

    it = Item(3, title(E, 3))
    h, body = tables(IT[3])[0]
    for row in body:
        v, o = WL[row[0]], OL[row[1]]
        for j, K in ((2, 1), (3, 5), (4, 10)):
            lead_cell(it, f"{row[0]}, {row[1]}, K = {K}", R[(v, "R = 1", o, K)], row[j])
    for (v, cell, o, K), r in sorted(R.items()):
        if cell == "R = 100" and o != "naive" and not (v == "W3mis" and o in ("rate", "rate_fit")):
            x = 100 * r["lead"]
            it.claim(f"{v}, R = 100, {NAME[o]}, K = 1", f"{x:+.2f}", "−2.7 to +0.7", -2.7 <= x <= 0.7, not r["stable"])
    its.append(it)

    it = Item(4, title(E, 4))

    def sign(label, r, want, rng=None):
        x = 100 * r["lead"]
        meas = f"{x:+.2f} [{100 * r['lead_lo']:+.2f}, {100 * r['lead_hi']:+.2f}]"
        if want == "neg":
            it.claim(label, meas, "below zero", x < 0, not r["stable"])
        elif want == "nonpos":
            it.claim(label, meas, "at or below zero", x <= 0, not r["stable"])
        else:
            ok = x > 0 and (rng is None or rng[0] <= x <= rng[1])
            it.claim(label, meas, "above zero" + (f", {rng[0]:+.1f} to {rng[1]:+.1f}" if rng else ""), ok, not r["stable"])

    for K in (1, 5, 10):
        for o in ("rate", "rate_fit"):
            sign(f"W3mis, R = 1, K = {K}, {NAME[o]}", R[("W3mis", "R = 1", o, K)], "neg")
    sign("W3mis, R = 100, Poisson", R[("W3mis", "R = 100", "rate", 1)], "pos", (4.6, 5.7))
    sign("W3mis, R = 100, fitted", R[("W3mis", "R = 100", "rate_fit", 1)], "pos", (4.5, 5.7))
    for o in ("rate", "rate_fit"):
        sign(f"`addr_share` 5 unmatched, K = 1, {NAME[o]}", R[("share5u", "R = 1", o, 1)], "pos", (21.3, 24.9))
    for v in ("W1mis", "W2mis"):
        for K in (1, 5):
            sign(f"{v}, K = {K}, Poisson", R[(v, "R = 1", "rate", K)], "nonpos")
        for K in (1, 5, 10):
            sign(f"{v}, K = {K}, fitted", R[(v, "R = 1", "rate_fit", K)], "pos")
    for K in (5, 10):
        sign(f"W1, K = {K}, Poisson", R[("W1", "R = 1", "rate", K)], "pos")
    its.append(it)

    it = Item(5, title(E, 5))
    c = CI[("W0", "R = 1")]
    d = abs(c["captures_inferred"] / c["captures_true"] - 1)
    it.claim("W0, R = 1: inferred against true captures", f"{c['captures_inferred']:,} against {c['captures_true']:,} "
             f"({100 * d:.3f}%)", "within 0.1%", d <= 0.001)
    x = c["exact"] / c["captures_inferred"]
    it.cell("W0, R = 1: inferred captures that are exactly one true capture", f"{100 * x:.1f}%", "57% to 64%",
            *judge_range(100 * x, (57, 64)))
    its.append(it)

    it = Item(6, title(E, 6))
    it.lines.append("| No prediction: the item states that the arm is dropped. | - | - | - |")
    its.append(it)

    it = Item(7, title(E, 7))
    exp = [("W1mis", "naive", 5), ("W1mis", "naive", 10), ("W1mis", "rate", 1), ("W1mis", "rate", 5)]
    exp += [("share5u", o, K) for o in ("rate", "rate_fit") for K in (1, 5, 10)] + [("share5u", "capture", 10),
                                                                                     ("share5u", "oracle", 10)]
    for v, o, K in exp:
        r = R[(v, "R = 1", o, K)]
        it.claim(f"{v}, K = {K}, {NAME[o]}", f"{r['right']} right, {r['wrong']} wrong", "unstable", not r["stable"])
    for v, o, K in (("W1mis", "rate", 10), ("W2mis", "rate", 1), ("W1", "naive", 10), ("W1", "rate_fit", 10)):
        r = R[(v, "R = 1", o, K)]
        it.lines.append(f"| {v}, K = {K}, {NAME[o]} (near the limit; not judged) | {r['right']} right, {r['wrong']} wrong | "
                        f"near the limit | {'stable' if r['stable'] else 'unstable'} |")
    its.append(it)

    write(E, its, header(src, E, "Measured: rate or lead [95% interval]."), dst)
    return its
