"""G7T beside G7: every rate of the four cells, old and new, with the difference.

    python compare_g7t.py results/G7T          reads the tables of that folder and of results/G7, and the raw files of G7T

It writes compare.json and compare.md into the folder's tables, and conf.txt with the confidence analysis of the small crowds
(check_conf.py). The two runs share their traffic, but the raw files of G7 are not here, so the interval of a difference treats
them as independent (MOVER, from the two intervals). That makes it too wide, never too narrow, as long as the two agree."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import check_conf as CC
from judge_g7t import CELLS
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import g as G

ROOT = Path(__file__).resolve().parent


def load(folder, exp):
    out = {}
    for r in json.loads((Path(folder) / "tables" / "g.json").read_text()):
        e, name = r["cell"].split("_", 1)
        if e == exp and name in CELLS:
            out[(r["kind"], name, r["R"], r.get("vantage"), r.get("K"), r.get("group"))] = r
    return out


def difference(old, new):
    """New minus old, each (rate, low end, high end), with a 95% interval."""
    d = new[0] - old[0]
    return d, d - math.hypot(new[0] - new[1], old[2] - old[0]), d + math.hypot(new[2] - new[0], old[0] - old[1])


def compare(old, new):
    if set(old) != set(new):
        raise SystemExit(f"the two runs do not have the same rows: {sorted(set(old) ^ set(new), key=str)[:5]}")
    rows = []
    for k, a in old.items():
        b = new[k]
        same = {"run": ("runs", "records", "unpublished", "after_end"), "rate": ("records", "devices"), "linked": ("decisions", "devices")}.get(k[0], ("devices",))
        for f in same:                                     # the same traffic, or the comparison means nothing
            if a[f] != b[f]:
                raise SystemExit(f"{k}: {f} is {a[f]} in G7 and {b[f]} in G7T")
        if k[0] in ("rate", "linked") and a["caught"] is not None:
            o, n = ([r[x] for x in ("caught", "caught_lo", "caught_hi")] for r in (a, b))
            rows.append(dict(kind=k[0], cell=k[1], R=k[2], vantage=k[3], K=k[4], group=k[5], old=o, new=n, diff=difference(o, n),
                             guess=a["guess"], old_verdict=a["verdict"], new_verdict=b["verdict"]))
        if k[0] == "cost":
            rows.append(dict(kind="cost", cell=k[1], R=k[2], group=k[5], old=a["publish_min"], new=b["publish_min"]))
    return rows


def pc(x, sign=""):
    return f"{100 * x[0]:{sign}.2f} [{100 * x[1]:{sign}.2f}, {100 * x[2]:{sign}.2f}]"


def render(rows):
    L = ["# G7T beside G7: every rate", "", "Percent, with 95% intervals. The difference is in points. Its interval treats the two runs as independent.", "",
         "K is the number of linked records. \"Every record\" scores each record alone, so busy devices count more. With K = 1 every device counts the same.", ""]
    for name in CELLS:
        for R in dict.fromkeys(r["R"] for r in rows if r["cell"] == name):
            X = [r for r in rows if r["cell"] == name and r["R"] == R]
            L += [f"## {name}, R = {R:g}", ""]
            for g in dict.fromkeys(r["group"] for r in X if r["kind"] != "cost"):
                Y = [r for r in X if r["group"] == g and r["kind"] != "cost"]
                if Y:
                    L += [f"Devices: {g}. A plain guess: {100 * Y[0]['guess']:.2f}.", "", "| Attacker | K | G7 | G7T | Difference |", "|---|---|---|---|---|"]
                    L += [f"| {G.V_LABEL[r['vantage']]} | {r['K'] or 'every record'} | {pc(r['old'])} | {pc(r['new'])} | {pc(r['diff'], '+')} |" for r in Y] + [""]
    return "\n".join(L)


def main(folder):
    folder = Path(folder).resolve()
    rows = compare(load(ROOT / "results" / "G7", "G7"), load(folder, "G7T"))
    (folder / "tables" / "compare.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    (folder / "tables" / "compare.md").write_text(render(rows), encoding="utf-8")
    CC.RES = folder.parent
    (folder / "tables" / "conf.txt").write_text("\n".join(x for R in (10, 30) for x in CC.of_raw((folder.name, "G7T_small", R))) + "\n", encoding="utf-8")
    print(f"{len(rows)} rows, the same traffic in both runs")


if __name__ == "__main__":
    main(sys.argv[1])
