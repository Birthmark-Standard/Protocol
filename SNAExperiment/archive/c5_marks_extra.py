"""C5 quantities the tables do not carry, read from a C5 results folder's raw files.

Run from SNAExperiment/ in the checkout that made the run:

    python archive/c5_marks_extra.py archive/results/C5 > c5_marks_extra.json

For each setting and cell it prints, over every run:
  marked           the target's marked transactions in the window
  no_record        the share of them with no posted record (for a drop setting: no posted resubmission)
  no_record_by_path  the same, split by the marked packet's path (credential, F content, I content)
  fixed_node_share the mean share of the target's transactions that one fixed node relayed first
  withheld, withheld_dropped  the other transactions withheld or delayed, and how many of them never posted
It writes nothing.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import runner as RN  # noqa: E402

PATHS = ("credential", "F content", "I content")


def main(out):
    out = Path(out)
    res = {}
    for p in sorted((out / "raw").glob("c5__*.pkl.gz")):
        name = p.name[:-len(".pkl.gz")]
        _, setting, cell = name.split("__")
        recs = RN.load(out, name)
        has = np.concatenate([np.asarray(r["marks"]["has_record"]) for r in recs]) if recs else np.zeros(0)
        path = np.concatenate([np.asarray(r["marks"]["path"]) for r in recs]) if recs else np.zeros(0)
        by_path = {}
        for k, label in enumerate(PATHS):
            sel = path == k
            if sel.any():
                by_path[label] = dict(marked=int(sel.sum()), no_record=float(1 - has[sel].mean()))
        fixed = [r.get("fixed_node_share") for r in recs if r.get("fixed_node_share") == r.get("fixed_node_share")]
        res[f"{setting} {cell}"] = dict(
            runs=len(recs), marked=int(has.size), no_record=float(1 - has.mean()) if has.size else None,
            no_record_by_path=by_path,
            fixed_node_share=float(np.mean(fixed)) if fixed else None,
            withheld=int(sum(r.get("withheld", 0) for r in recs)),
            withheld_dropped=int(sum(r.get("withheld_dropped", 0) for r in recs)))
    json.dump(res, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "archive/results/C5")
