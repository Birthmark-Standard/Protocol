"""Judge PREDICTIONS_G7T.md against a finished G7T run, with the rules of judge_g7.py.

    python judge_g7t.py results/G7T           reads the tables of that folder, and those of results/G7 and results/G6

G7T repeats four cells of G7. The items of G7 that rest on those cells alone are judged again, with the rules, limits and numbers
of G7. The other three (the control, the filler test, no delay setting) are not run again and not printed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import judge_g7 as J

ITEMS = (1, 4, 5, 6, 8)


class Tables(J.Tables):
    """The tables of G7 and G6, with the rows of G7T in the places of the G7 rows they repeat."""

    def __init__(self, folder):
        super().__init__(J.ROOT / "results" / "G7")
        old = {k for k in self.rows if k[1].split("_", 1)[1] in CELLS and k[1].startswith("G7_")}
        for k in old:                                      # a row that G7T does not have must not pass as a G7 row
            del self.rows[k]
        for r in json.loads((Path(folder) / "tables" / "g.json").read_text()):
            if r["cell"].startswith("G7T_"):
                k = {"linked": (r.get("vantage"), r.get("K"), r.get("group")), "rate": (r.get("vantage"), r.get("group")),
                     "cost": (r.get("group"),)}.get(r["kind"], ())
                self.rows[(r["kind"], "G7_" + r["cell"][4:], r["R"]) + k] = r


CELLS = ("small", "small_decoys", "delay_off5_7d", "delay_off20_7d")


def items(t):
    return [x for x in J.items(t) if x[0] in ITEMS]


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    folder = next(x for x in a if not x.startswith("-"))
    for n, title, word, lines in items(Tables(folder)):
        print(f"{n}. {title}: {word}")
        if "-q" not in a:
            print("\n".join(lines))


if __name__ == "__main__":
    main()
