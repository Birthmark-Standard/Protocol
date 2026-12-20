"""sna/fgroups.py: F1 activity groups at R > 1 from stored raw outputs. Small cases on the F dry seeds with quick
models, in a temporary folder: the tertiles add up to the cell, the cell equals the E1-style rows, R = 1 gives the F1
tables' own group rows, and a raw file without the record's device stops the build."""
import gzip
import json
import pickle

import pytest

from sna import f as F
from sna import fgroups as G
from sna import report as RP


def _write_raw(out, name, recs):
    (out / "raw").mkdir(exist_ok=True)
    with gzip.open(out / "raw" / f"{name}.pkl.gz", "ab") as fh:
        for r in recs:
            pickle.dump(r, fh)


@pytest.fixture(scope="module")
def made(tmp_path_factory):
    """Two small F1-style vantage cells: one at R = 1 (2-hour window), one at R = 100 (10-minute window), 4 runs each,
    with one run recorded twice; and their TABLES_F.json rows from sna/f.py's own build."""
    mp = pytest.MonkeyPatch()
    out = tmp_path_factory.mktemp("fgroups")
    cells = [F.Cell("F1", "tg1", (1,), "vantages", {}, dict(window={1: 2 * 3600.0})),
             F.Cell("F1", "tg100", (100,), "vantages", {}, dict(window={100: 600.0}))]
    for c in cells:
        mp.setitem(F.REG, c.id, c)
    (out / "run_info.json").write_text(json.dumps({"seed_set": F.SEED_SETS[1], "quick_models": True}))
    F._C.clear()
    rows = []
    for c in cells:
        R = c.Rs[0]
        name = F.rec_name(c.id, R)
        recs = {k: F.work(out, c.id, R, k)[0][1] for k in range(4)}
        _write_raw(out, name, [recs[2], recs[0], recs[3]])
        _write_raw(out, name, [recs[1], recs[0]])
        rows += F.cell_rows(out, name)
    (out / "TABLES_F.json").write_text(json.dumps(rows, default=str))
    yield out, cells, rows
    mp.undo()


def test_groups_build_and_checks(made):
    out, cells, rows = made
    assert G.build(out, Rs=(100,), workers=0) == 0
    res = json.loads((out / (G.OUT_STEM + ".json")).read_text())
    sa = [r for r in res if r["kind"] == "stage_a"]
    assert len(sa) == 2 and all(r["device_label"] == "yes" and r["rate_and_sessions"] == "yes" for r in sa)
    sc = [r for r in res if r["kind"] == "sum_check"]
    assert sc and all(r["tertiles_add_up"] and r["equals_tables_f"] for r in sc)
    assert {r["vantage"] for r in sc} == {label for label, _, _ in RP.VANTAGES}
    r1 = [r for r in res if r["kind"] == "r1_check"]
    assert r1 and all(r["equal"] for r in r1)
    g = [r for r in res if r["kind"] == "group" and r["R"] == 100 and r["vantage"] == "Passive observer"]
    by = {r["group"]: r for r in g}
    t = [by[x] for x in G.TERTILES]
    assert sum(x["decisions"] for x in t) == by["all"]["decisions"]
    assert sum(x["right"] for x in t) == by["all"]["right"]
    assert sum(x["devices"] for x in t) == by["all"]["devices"] == 4 * 103
    assert abs(sum(x["share_records"] for x in t) - 1) < 1e-12
    assert by["sessions"]["decisions"] + by["no sessions"]["decisions"] == by["all"]["decisions"]
    dec = [r for r in res if r["kind"] == "decile" and r["R"] == 100 and r["vantage"] == "Passive observer"]
    assert len(dec) == 10 and sum(r["decisions"] for r in dec) == by["all"]["decisions"]
    md = (out / (G.OUT_STEM + ".md")).read_text()
    for head in ("## Stage A", "## Sum check", "## R = 1 check", "## High tertile", "## Concentration over devices"):
        assert head in md
    with pytest.raises(SystemExit):                     # never over an existing table file
        G.build(out, Rs=(100,), workers=0)


def test_missing_device_label_stops_the_build(made, tmp_path):
    out, cells, rows = made
    c = cells[1]
    name = F.rec_name(c.id, 100)
    recs = [r for r in F._stream(out / "raw" / f"{name}.pkl.gz")]
    for r in recs:
        for t in r["vantages"].values():
            t.pop("dev", None)
    _write_raw(tmp_path, name, recs)
    (tmp_path / "TABLES_F.json").write_text(json.dumps(rows, default=str))
    assert G.build(tmp_path, Rs=(100,), workers=0, r1_check=False) == 1
    assert not (tmp_path / (G.OUT_STEM + ".md")).exists()
    log = (tmp_path / G.LOG_NAME).read_text()
    assert "STOPPED" in log and "['dev']" in log


def test_a_wrong_permutation_seed_stops_the_build(made, tmp_path, monkeypatch):
    """The relabeling permutation is rebuilt from its seed; with the wrong seed no record decodes and nothing is written."""
    out, cells, rows = made
    name = F.rec_name(cells[1].id, 100)
    _write_raw(tmp_path, name, list(F._stream(out / "raw" / f"{name}.pkl.gz")))
    (tmp_path / "TABLES_F.json").write_text(json.dumps(rows, default=str))
    monkeypatch.setattr(F, "SHUFFLE_SEED", F.SHUFFLE_SEED + 1)
    assert G.build(tmp_path, Rs=(100,), workers=0, r1_check=False) == 1
    assert "relabeled" in (tmp_path / G.LOG_NAME).read_text()
    assert not (tmp_path / (G.OUT_STEM + ".json")).exists()
