"""Run every ProVerif model and twin in this folder, and compare the results with expected_results.txt.

    python run_all.py                       # needs proverif 2.05 on the PATH
    python run_all.py --proverif PATH       # or say where the program is
    python run_all.py --write               # write expected_results.txt again from this run

Prints one line per file. Ends with exit code 0 if every result is the expected one, and 1 if not.
Needs Python 3.8 or later and no packages. All files together take a few seconds.
"""
import argparse
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED = HERE / "expected_results.txt"


def results(proverif, path):
    """The RESULT lines that ProVerif prints for one file, in order, each once."""
    r = subprocess.run([proverif, str(path)], cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    lines = list(dict.fromkeys(x.strip() for x in r.stdout.splitlines() if x.startswith("RESULT")))
    return lines if r.returncode == 0 and lines else [f"ERROR: exit code {r.returncode}"] + r.stdout.splitlines()[-3:]


def read_expected():
    out, name = {}, None
    for line in EXPECTED.read_text(encoding="utf-8").splitlines():
        if line.startswith("== "):
            name = line[3:]
            out[name] = []
        elif name and line:
            out[name].append(line)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--proverif", default="proverif", help="the ProVerif program")
    ap.add_argument("--write", action="store_true", help="write expected_results.txt from this run")
    a = ap.parse_args()
    program = shutil.which(a.proverif)
    if program is None:
        sys.exit(f"ProVerif was not found: {a.proverif}. Install version 2.05, or pass --proverif PATH.")
    program = os.path.abspath(program)
    version = subprocess.run([program, "--help"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace").stdout.split(". ")[0]
    files = sorted(HERE.glob("*.pv")) + sorted((HERE / "twins").glob("*.pv"))
    names = [f.relative_to(HERE).as_posix() for f in files]
    with ThreadPoolExecutor(os.cpu_count() or 2) as ex:
        got = dict(zip(names, ex.map(lambda f: results(program, f), files)))
    if a.write:
        if any(v[0].startswith("ERROR") for v in got.values()):
            sys.exit("Not written: " + ", ".join(n for n, v in got.items() if v[0].startswith("ERROR")))
        head = f"The RESULT lines that {version} prints for every file in this folder. Made by run_all.py --write.\n"
        EXPECTED.write_bytes((head + "".join(f"\n== {n}\n" + "\n".join(v) + "\n" for n, v in got.items())).encode("utf-8"))
        print(f"Wrote {EXPECTED.name}: {len(got)} files, {version}")
        return 0
    want = read_expected()
    bad = 0
    print(f"{version}, {len(got)} files")
    for n in sorted(set(want) | set(got), key=lambda n: (n.startswith("twins/"), n)):
        same = got.get(n) == want.get(n)
        bad += not same
        print(f"{'as expected' if same else 'DIFFERENT  '}  {n}")
        if not same:
            print("    expected:", *want.get(n, ["no entry in expected_results.txt"]), sep="\n      ")
            print("    got:", *got.get(n, ["the file is missing"]), sep="\n      ")
    print(f"\n{len(set(want) | set(got)) - bad} as expected, {bad} different")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
