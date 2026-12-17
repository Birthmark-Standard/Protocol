"""The passive observer selects first-hop packets by size class, not by byte value.

The padding constants in params.py are stand-ins. This test sets them to the classes of Integration v62 section 7.3
(relay legs 1,340 to 1,380 B, validator legs 2,480 to 2,520 B, gatekeeper fan-out 4,960 to 5,000 B), with the
observer's size-class filter on the same classes, runs the main configuration at R = 1 for three runs, and requires
every decision to equal the decisions under the repo's constants. With the E1 dry run on disk
(archive/results/E1_dry_run/, raw and models), it compares against those stored runs; without it, it computes both sides.
The constants in the repo are not changed."""
from __future__ import annotations

import json
import pickle
from pathlib import Path

import numpy as np
import pytest

from sna import experiment as EX
from sna import params as P
from sna import runner as RN
from sna import sim as S

ROOT = Path(__file__).resolve().parents[1]
STORED = ROOT / "archive" / "results" / "E1_dry_run"
RUNS = 3

RELAY = (1340, 1380)          # Integration v62, section 7.3
VALIDATOR = (2480, 2520)
FANOUT = (4960, 5000)


def _same(a, b, path=""):
    """Paths at which two records differ, ignoring timings."""
    if isinstance(a, dict):
        out = []
        for k in sorted(set(a) | set(b), key=str):
            if k in ("sim_seconds", "score_seconds", "test_seconds"):
                continue
            if k not in a or k not in b:
                out.append(f"{path}/{k}: missing")
            else:
                out += _same(a[k], b[k], f"{path}/{k}")
        return out
    if isinstance(a, (list, tuple)):
        if len(a) != len(b):
            return [f"{path}: length"]
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in _same(x, y, f"{path}[{i}]")]
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        a, b = np.asarray(a), np.asarray(b)
        ok = a.shape == b.shape and (np.array_equal(a, b, equal_nan=True) if a.dtype.kind == "f" else np.array_equal(a, b))
        return [] if ok else [f"{path}: values"]
    if isinstance(a, float) and isinstance(b, float) and np.isnan(a) and np.isnan(b):
        return []
    return [] if a == b else [f"{path}: {a!r} != {b!r}"]


@pytest.fixture
def specified_classes(monkeypatch):
    """The padding classes of Integration v62 section 7.3. The relay class and the fan-out class replace the stand-ins
    in params.py, which the simulator and the observer's filter (attacks.candidates) both read. The simulator pads the
    validator legs (CV-1, CV-2) in the relay class; here they move to the validator class by the same offset, so every
    size is the same draw from a class of the same width."""
    monkeypatch.setattr(P, "PAD_MIN", RELAY[0])
    monkeypatch.setattr(P, "PAD_MAX", RELAY[1])
    monkeypatch.setattr(P, "PAD_GK", FANOUT)
    add = S._Events.add

    def add_with_validator_class(self, t_send, t_arr, src, dst, size, rtype, kind, leg=0, sub=-1, ext_src=-1, ext_dst=-1):
        if np.isscalar(leg) and leg in (S.CV1, S.CV2):
            size = np.asarray(size) + (VALIDATOR[0] - RELAY[0])
        return add(self, t_send, t_arr, src, dst, size, rtype, kind, leg, sub, ext_src, ext_dst)
    monkeypatch.setattr(S._Events, "add", add_with_validator_class)
    yield


def _check_widths():
    assert P.PAD_MAX - P.PAD_MIN == RELAY[1] - RELAY[0] == VALIDATOR[1] - VALIDATOR[0] == FANOUT[1] - FANOUT[0]
    assert P.PAD_GK[1] - P.PAD_GK[0] == FANOUT[1] - FANOUT[0]


def _worker_runs(out, D, win):
    EX._W.clear()
    recs = [EX.worker(str(out), EX.MAIN, 1, k, D, win)[0][1] for k in range(RUNS)]
    EX._W.clear()
    return recs


def _baseline(tmp_path):
    """The stored E1 dry-run runs and their folder, or both sides computed here on a fresh folder."""
    name = EX.rec_name(EX.MAIN, 1)
    if (STORED / "raw" / f"{name}.pkl.gz").exists() and EX.model_path(STORED, EX.MAIN).exists():
        info = json.loads((STORED / "run_info.json").read_text())
        stored = {r["run"]: r for r in RN.load(STORED, name)}
        return STORED, info["D"][EX.MAIN], info["windows"][EX.MAIN], [stored[k] for k in range(RUNS)]
    e = json.loads((ROOT / "sna" / "e_params.json").read_text())
    win = dict(warmup=e["warmup"], window=e["window"], cooldown=e["cooldown"])
    (tmp_path / "run_info.json").write_text(json.dumps({"seed_set": "e1_dry"}))
    EX.ensure_models(tmp_path, EX.MAIN)
    return tmp_path, e["D"], win, _worker_runs(tmp_path, e["D"], win)


def test_specified_padding_classes_give_the_same_decisions(tmp_path, monkeypatch, request):
    _check_widths()
    out, D, win, before = _baseline(tmp_path)
    request.getfixturevalue("specified_classes")
    assert (P.PAD_MIN, P.PAD_MAX, P.PAD_GK) == (*RELAY, FANOUT)
    after = _worker_runs(out, D, win)
    for b, a in zip(before, after):
        assert _same(b["vantages"], a["vantages"]) == []
        assert _same(b["shuffle_test"], a["shuffle_test"]) == []


def test_specified_classes_reach_the_wire(specified_classes):
    """Under the specified classes the first-hop packets carry 1,340 to 1,380 B plus the TLS overhead, the validator
    legs 2,480 to 2,520 B and the fan-out 4,960 to 5,000 B."""
    cfg = EX.config(EX.MAIN, 1, 1168.2274123090758)
    ev = S.simulate(cfg.with_(measure_s=3600.0, real_rate=20 / 1168.2), 5).events
    o = P.TLS13_OVERHEAD
    leg, size = ev["leg"], ev["size"]
    first = (ev["src"] == S.EXT) & (ev["kind"] == S.K_BIRTHMARK)
    assert first.any() and size[first].min() >= RELAY[0] + o and size[first].max() <= RELAY[1] + o
    v = np.isin(leg, (S.CV1, S.CV2)) & (ev["kind"] == S.K_BIRTHMARK)
    assert v.any() and size[v].min() >= VALIDATOR[0] + o and size[v].max() <= VALIDATOR[1] + o
    g = np.isin(leg, (S.GK1, S.GK2, S.GK3))
    assert g.any() and size[g].min() >= FANOUT[0] + o and size[g].max() <= FANOUT[1] + o
