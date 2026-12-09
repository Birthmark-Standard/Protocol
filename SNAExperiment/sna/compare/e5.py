"""E5: the learning curve and the misspecification ladder, against PREDICTIONS_E5.md."""
from . import *  # noqa: F401,F403

E = "E5"


def compare(src, dst):
    """Read src/TABLES_E5.json, judge every item, write dst/COMPARISON.md."""
    rows = tables_json(src, E)
    IT = items(E)
    R = {(r["variant"], r["model"], r["K"]): r for r in rows if "rate" in r}
    ML = {"n = 1": "lc1", "n = 3": "lc3", "n = 10": "lc10", "n = 30": "lc30", "1: × 0.75 or 1.25": "mis1",
          "2: × 0.5 or 2": "mis2", "3: one gamma density": "gamma", "Rung 1": "mis1", "Rung 2": "mis2", "Rung 3": "gamma"}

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

    def table_ranges(it, n, wl):
        h, body = tables(IT[n])[0]
        for row in body:
            if row[0] not in ML:
                continue
            for j, K in ((1, 1), (2, 5), (3, 10)):
                rate_cell(it, f"{wl}, {row[0]}, K = {K}", R[(wl, ML[row[0]], K)], row[j])

    def near(it, label, a, b, pts):
        d = 100 * abs(a["rate"] - b["rate"])
        it.claim(label, f"{d:.2f} points ({pct(a['rate'])} against {pct(b['rate'])})", f"within {pts:g} points", d <= pts,
                 not (a["stable"] and b["stable"]))

    its = []
    it = Item(1, title(E, 1))
    table_ranges(it, 1, "W0")
    for m in ("lc1", "lc3", "lc10", "lc30"):
        for K, pts in ((1, 1.5), (5, 1.5), (10, 5)):
            near(it, f"W0, {m} against the full set, K = {K}", R[("W0", m, K)], R[("W0", "main", K)], pts)
    its.append(it)

    it = Item(2, title(E, 2))
    table_ranges(it, 2, "W0")
    a, b, c = R[("W0", "mis1", 10)], R[("W0", "main", 10)], R[("W0", "mis2", 10)]
    it.claim("W0, K = 10: rung 1 below rung 0", f"{meas(a)} against {meas(b)}", "below, intervals apart", a["hi"] < b["lo"])
    it.claim("W0, K = 10: rung 2 below rung 1", f"{meas(c)} against {meas(a)}", "below, intervals apart", c["hi"] < a["lo"])
    for m in ("mis1", "mis2", "gamma"):
        near(it, f"W0, K = 1: {m} against rung 0", R[("W0", m, 1)], R[("W0", "main", 1)], 1)
    for K in (1, 5, 10):
        near(it, f"W0, K = {K}: gamma against rung 0", R[("W0", "gamma", K)], R[("W0", "main", K)], 2)
    its.append(it)

    it = Item(3, title(E, 3))
    table_ranges(it, 3, "W1")
    its.append(it)

    it = Item(4, title(E, 4))
    r = R[("W1", "mis2", 10)]
    it.claim("W1, K = 10, rung 2", f"{r['right']} right, {r['wrong']} wrong", "unstable", not r["stable"])
    for m in ("lc1", "lc3", "lc10", "lc30", "main", "mis1", "gamma"):
        r = R[("W1", m, 10)]
        it.lines.append(f"| W1, K = 10, {m} (near the limit; not judged) | {r['right']} right, {r['wrong']} wrong | near the limit | "
                        f"{'stable' if r['stable'] else 'unstable'} |")
    its.append(it)

    write(E, its, header(src, E, "Measured: rate [95% interval]."), dst)
    return its
