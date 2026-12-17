"""Compare an E run with its predictions file and write COMPARISON.md.

    python -m sna.compare E1                       # reads archive/results/E1, writes archive/results/E1/COMPARISON.md
    python -m sna.compare E3 --dir archive/results/E3      # the folder to read
    python -m sna.compare E1 --dir archive/results/E1_dry_run --to /tmp/x   # write elsewhere

One line per predictions item (one per cell or part): the measured value, the range as printed in PREDICTIONS_E<n>.md,
and one word: held, failed or unstable. A failed line names the cell and the distance outside the range. A cell that
misses the stability rule (at least 50 right and 50 wrong decisions) is reported as unstable and not judged.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NUM = r"[−+-]?\d+(?:\.\d+)?"
EXPERIMENTS = ("E1", "E2", "E3", "E4", "E5")


class Incomplete(SystemExit):
    """The results folder lacks a file the comparison needs."""


def require(src, names, e):
    for name in names:
        if not (Path(src) / name).exists():
            raise Incomplete(f"{src} is incomplete: {name} is missing. Run {e} to the end first.")


def items(e):
    """The predictions file, split by '## n.' headings: {n: text}."""
    s = (ROOT / "archive" / f"PREDICTIONS_{e}.md").read_text(encoding="utf-8")
    parts = re.split(r"^## (\d+)\. ", s, flags=re.M)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def title(e, n):
    return items(e)[n].splitlines()[0].strip()


def tables(text):
    """Every markdown table in a text block: list of (header, rows), each row a list of cells."""
    out, cur = [], None
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cur is None:
                cur = [cells, []]
            elif set(line.replace("|", "").strip()) <= set("-: "):
                continue
            else:
                cur[1].append(cells)
        elif cur is not None:
            out.append(tuple(cur))
            cur = None
    if cur is not None:
        out.append(tuple(cur))
    return out


def f(x):
    return float(x.replace("−", "-").replace("+", ""))


def prange(cell):
    """A printed range: '4.5% (3.8% to 5.1%)' or '0.00% to 0.79%' or '+0.16 (−0.3 to +0.6)'. Returns (lo, hi) in the
    printed unit (percent or points), or None."""
    m = re.search(rf"\(({NUM})%? to ({NUM})%?\)", cell)
    if m:
        return f(m.group(1)), f(m.group(2))
    m = re.fullmatch(rf"\s*({NUM})%? to ({NUM})%?\s*", cell)
    if m:
        return f(m.group(1)), f(m.group(2))
    return None


def tables_json(src, e):
    require(src, (f"TABLES_{e}.json", "run_info.json"), e)
    return json.loads((Path(src) / f"TABLES_{e}.json").read_text(encoding="utf-8"))


def header(src, e, measured):
    info = json.loads((Path(src) / "run_info.json").read_text(encoding="utf-8"))
    runs = info["jobs"][e.lower()]["runs"]
    return f"Full run: `results/{Path(src).name}/`, {runs} runs per cell. {measured}"


def pct(x, d=2):
    return f"{100 * x:.{d}f}%"


def judge_range(val, rng):
    """val and rng in the same unit. Returns (word, distance outside)."""
    lo, hi = rng
    if val < lo:
        return "failed", lo - val
    if val > hi:
        return "failed", val - hi
    return "held", 0.0


class Item:
    def __init__(self, n, name):
        self.n, self.name, self.lines, self.fails, self.unstable, self.held = n, name, [], [], [], 0

    def cell(self, label, measured, predicted, word, dist=None, unit="points"):
        if word == "failed":
            self.fails.append(f"{label}: {measured}, {dist:.2f}{' ' + unit if unit else ''} outside {predicted}")
        elif word == "unstable":
            self.unstable.append(label)
        else:
            self.held += 1
        self.lines.append(f"| {label} | {measured} | {predicted} | {word} |")

    def claim(self, label, measured, predicted, ok, unstable=False):
        word = "unstable" if unstable else ("held" if ok else "failed")
        if word == "failed":
            self.fails.append(f"{label}: {measured}, predicted {predicted}")
        elif word == "unstable":
            self.unstable.append(label)
        else:
            self.held += 1
        self.lines.append(f"| {label} | {measured} | {predicted} | {word} |")

    def word(self):
        if self.fails:
            return "failed"
        if self.held == 0 and self.unstable:
            return "unstable"
        if self.held == 0:
            return "not judged"
        return "held"


def write(e, its, head, dst):
    L = [f"# {e}: measured against the predictions", "", head, "",
         "Verdict per item: failed if any judged cell or claim fails; unstable if every cell of the item misses the "
         "stability rule (at least 50 right and 50 wrong decisions); held otherwise. A cell that misses the stability "
         "rule is reported and not judged. Ranges are as printed in the predictions file.", "",
         "| Item | Verdict | Failed cells (distance outside the range) |", "|---|---|---|"]
    for it in its:
        L.append(f"| {it.n}. {it.name} | {it.word()} | {'; '.join(it.fails) if it.fails else '-'} |")
    for it in its:
        L += ["", f"## {it.n}. {it.name}: {it.word()}", "", "| Cell | Measured | Predicted | Word |", "|---|---|---|---|"]
        L += it.lines
    (Path(dst) / "COMPARISON.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return its
