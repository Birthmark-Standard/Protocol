"""check_h.py gapweights: what it changes, and its table against those of H2."""
import json

import pytest

import check_h as C
from sna import h as H

DAY = 86400.0


def asked(monkeypatch, tmp_path, f):
    """The settings and seeds for which f learns bundle weights, without running them."""
    got = []
    monkeypatch.setattr(C.HS, "bundle_weights", lambda cfg, seeds: got.append((cfg, list(seeds))) or 0)
    monkeypatch.setattr(H, "_load", lambda out, name, build: build() if name.startswith("weights") else None)
    f()
    return got[0]


def test_only_the_length_of_the_runs_changes(monkeypatch, tmp_path):
    old, seeds = asked(monkeypatch, tmp_path, lambda: H.models(tmp_path, C.GAP_CELL, 100))
    same, _ = asked(monkeypatch, tmp_path, lambda: C.gap_weights(DAY))
    new, new_seeds = asked(monkeypatch, tmp_path, lambda: C.gap_weights(7 * DAY))
    assert same.hash_dict() == old.hash_dict() and new_seeds == seeds and len(seeds) == H.MODEL_RUNS
    a, b = old.hash_dict(), new.hash_dict()
    assert {k for k in a if a[k] != b[k]} == {"measure_s"}
    assert new.measure_s == H.config(C.GAP_CELL, 30).measure_s == 7 * DAY


def test_the_written_table_against_h2():
    p = C.OUT / "gapweights.json"
    if not p.exists():
        pytest.skip("gapweights has not run")
    rows = json.loads(p.read_text())
    key = lambda r: (r["N"], r["vantage"], r["K"], r["group"])           # noqa: E731
    old = {key(r): r for r in json.loads(C.STORED.read_text()) if r["kind"] == "linked" and r["cell"] == C.GAP_CELL}
    assert {key(r) for r in rows} == set(old)
    for r in rows:
        z = old[key(r)]
        assert r["h2"] == [z["caught"], z["caught_lo"], z["caught_hi"]] and r["decisions"] == z["decisions"]
        if r["vantage"] not in C.GAP_KNOW:
            assert r["caught"] == z["caught"] and r["caught_hi"] == z["caught_hi"]
        if r["group"] == "all":
            assert abs(r["difference"][0] - (r["caught"] - z["caught"])) < 1e-12
