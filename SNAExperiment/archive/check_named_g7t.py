"""Which device does the attacker with linked records name? For the devices that missed over 10% of their bundles.

    python check_named_g7t.py          repeats G7T_delay_off5_7d at R = 30, 100 runs. It needs the raw files and models of G7T

The raw files keep whether a guess is right, not the device it names. This repeats the runs on the same seeds, keeps the named device
as well, and stops if any guess differs from the raw file. It writes nothing. The attacker is that of sna/gscore.py, with one line added."""
from __future__ import annotations

import sys
import gzip
import inspect
import pickle
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # sna/ is one folder up
from sna import g as G
from sna import gscore as GS

OUT = Path(__file__).resolve().parent.parent / "results" / "G7T"
CID, R = "G7T_delay_off5_7d", 30
LOG = []
LINE = "hits.append(int(tie[np.argmax(t[tie])] == d))"


def patch():
    src = inspect.getsource(GS.linked)
    if src.count(LINE) != 1:
        raise SystemExit("the attacker's code has changed, and this check does not fit it any more")
    ns = dict(vars(GS), LOG=LOG)
    exec(src.replace(LINE, LINE + "; LOG.append((v, K, int(d), int(tie[np.argmax(t[tie])])))"), ns)
    GS.linked = ns["linked"]


def one(i):
    patch_once()
    LOG.clear()
    rec = G.work(OUT, CID, R, i)[0][1]
    return i, list(LOG), rec["linked"], rec["traffic"]["missed"]


def patch_once():
    if "LOG" not in GS.linked.__globals__:
        patch()


def raw():
    out = {}
    with gzip.open(OUT / "raw" / f"{G.rec_name(CID, R)}.pkl.gz") as f:
        while True:
            try:
                r = pickle.load(f)
            except EOFError:
                return out
            out[r["run"]] = r


def main():
    old, A = raw(), []
    with ProcessPoolExecutor(4) as ex:
        for i, log, new, missed in ex.map(one, sorted(old)):
            for v in new:
                for K in new[v]:
                    if not np.array_equal(new[v][K][3], old[i]["linked"][v][K][3]):
                        raise SystemExit(f"run {i}, {v}, K = {K}: the guesses differ from the raw file")
            A += [(v, K, missed[d] > 0.10, missed[x] > 0.10, d == x) for v, K, d, x in log]
    print(f"{CID}, R = {R}: {len(old)} runs, every guess equals the raw file. The group: devices that missed over 10% of their bundles")
    for v in dict.fromkeys(a[0] for a in A):
        for K in dict.fromkeys(a[1] for a in A):
            own, named, hit = np.array([a[2:] for a in A if a[0] == v and a[1] == K], bool).T
            print(f"  {G.V_LABEL[v]:42s} K = {K:2d} | the attacker names a device of the group: {100 * named[own].mean():4.1f}% when the records are from the group, "
                  f"{100 * named[~own].mean():4.1f}% when they are not | the group's records named: {100 * hit[own].mean():5.2f}% | "
                  f"right when it names one of the group: {100 * hit[named].mean():4.2f}%")


if __name__ == "__main__":
    main()
