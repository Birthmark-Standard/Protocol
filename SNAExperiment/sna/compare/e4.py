"""E4: stride and purity, against PREDICTIONS_E4.md."""
from . import *  # noqa: F401,F403

E = "E4"


def compare(src, dst):
    """Read src/TABLES_E4.json, judge every item, write dst/COMPARISON.md."""
    rows = tables_json(src, E)
    IT = items(E)
    R = {(r["cell"], r["K"], r["stride"], r["purity"]): r for r in rows if "rate" in r}

    def meas(r):
        return f"{pct(r['rate'])} [{pct(r['lo'])}, {pct(r['hi'])}]"

    def rate_cell(it, label, r, cell):
        rng = prange(cell)
        if rng is None:
            return
        pred = cell.split("(")[-1].rstrip(")") if "(" in cell else cell
        if not r["stable"]:
            it.cell(label, meas(r), pred, "unstable")
            return
        w, d = judge_range(100 * r["rate"], rng)
        it.cell(label, meas(r), pred, w, d)

    def order(it, label, a, b, want):
        """want: 'above' or 'below' (intervals apart), or 'not above' (within or below)."""
        if want == "above":
            ok = a["lo"] > b["hi"]
        elif want == "below":
            ok = a["hi"] < b["lo"]
        else:
            ok = not (a["lo"] > b["hi"])
        it.claim(label, f"{meas(a)} against {meas(b)}", want + ("" if want == "not above" else ", intervals apart"), ok,
                 not (a["stable"] and b["stable"]))

    its = []
    it = Item(1, title(E, 1))
    h, body = tables(IT[1])[0]
    for row in body:
        K = int(row[0])
        for j, s in ((2, 2), (3, 5), (4, 10)):
            rate_cell(it, f"K = {K}, s = {s}", R[("R = 1", K, s, 1.0)], row[j])
    for K in (5, 10):
        order(it, f"K = {K}: s = 5 above s = 1", R[("R = 1", K, 5, 1.0)], R[("R = 1", K, 1, 1.0)], "above")
    its.append(it)

    it = Item(2, title(E, 2))
    h, body = tables(IT[2])[0]
    for row in body:
        K = int(row[0])
        for j, (p, s) in ((1, (0.8, 1)), (2, (0.8, 5)), (3, (0.5, 1)), (4, (0.5, 5))):
            rate_cell(it, f"K = {K}, p = {p}, s = {s}", R[("R = 1", K, s, p)], row[j])
    for s in (1, 5):
        order(it, f"K = 10, s = {s}: p = 0.8 below p = 1.0", R[("R = 1", 10, s, 0.8)], R[("R = 1", 10, s, 1.0)], "below")
        order(it, f"K = 10, s = {s}: p = 0.5 below p = 0.8", R[("R = 1", 10, s, 0.5)], R[("R = 1", 10, s, 0.8)], "below")
    order(it, "K = 5, s = 5: p = 0.8 below p = 1.0", R[("R = 1", 5, 5, 0.8)], R[("R = 1", 5, 5, 1.0)], "below")
    order(it, "K = 5, s = 5: p = 0.5 below p = 0.8", R[("R = 1", 5, 5, 0.5)], R[("R = 1", 5, 5, 0.8)], "below")
    order(it, "K = 5, s = 1: p = 0.8 within or below p = 1.0", R[("R = 1", 5, 1, 0.8)], R[("R = 1", 5, 1, 1.0)], "not above")
    order(it, "K = 5, s = 1: p = 0.5 within or below p = 0.8", R[("R = 1", 5, 1, 0.5)], R[("R = 1", 5, 1, 0.8)], "not above")
    its.append(it)

    it = Item(3, title(E, 3))
    h, body = tables(IT[3])[0]
    for row in body:
        p = float(row[0].split("=")[1])
        for j, s in ((1, 1), (2, 5)):
            rate_cell(it, f"R = 100, K = 5, p = {p}, s = {s}", R[("R = 100", 5, s, p)], row[j])
    rate_cell(it, "R = 100, K = 1", R[("R = 100", 1, 1, 1.0)], "2.5% (2.4% to 2.7%)")
    its.append(it)

    it = Item(4, title(E, 4))
    for s in (2, 5, 10):
        r = R[("R = 1", 20, s, 1.0)]
        it.claim(f"K = 20, s = {s}", f"{r['right']} right, {r['wrong']} wrong", "unstable", not r["stable"])
    its.append(it)

    write(E, its, header(src, E, "Measured: rate [95% interval]."), dst)
    return its
