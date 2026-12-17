import argparse
import importlib
from pathlib import Path

from . import EXPERIMENTS, ROOT


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m sna.compare", description="Compare an E run with its predictions.")
    ap.add_argument("experiment", choices=EXPERIMENTS)
    ap.add_argument("--dir", type=Path, help="results folder to read (default: archive/results/<experiment>)")
    ap.add_argument("--to", type=Path, help="folder for COMPARISON.md (default: the folder read)")
    a = ap.parse_args(argv)
    src = a.dir or ROOT / "archive" / "results" / a.experiment
    if not src.is_dir():
        raise SystemExit(f"{src} does not exist. Run {a.experiment} first.")
    dst = a.to or src
    dst.mkdir(parents=True, exist_ok=True)
    its = importlib.import_module(f"sna.compare.{a.experiment.lower()}").compare(src, dst)
    words = [it.word() for it in its]
    print(f"{dst / 'COMPARISON.md'}: " + ", ".join(f"{words.count(w)} {w}" for w in ("held", "failed", "unstable", "not judged")))
    return its


if __name__ == "__main__":
    main()
