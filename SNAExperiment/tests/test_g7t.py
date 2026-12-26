"""Checks of G7T (GPLAN.md): four cells of G7 again, with more training for the attackers and no other change."""
import pytest

import compare_g7t as C
import judge_g7 as J
import judge_g7t as JT
from sna import g as G

PAIRS = [(f"G7T_{n}", f"G7_{n}") for n in G.G7T_CELLS]


@pytest.mark.parametrize("new, old", PAIRS)
def test_only_the_training_differs(new, old):
    a, b = G.REG[new], G.REG[old]
    assert a.opts == dict(b.opts, timing=G.RELAY_TIMING) and "timing" not in b.opts
    assert (a.Rs, a.arm, a.pop, a.decoys, a.kw, a.runs) == (b.Rs, b.arm, b.pop, b.decoys, b.kw, b.runs)
    assert all(G.config(new, R) == G.config(old, R) for R in a.Rs)
    assert G.draws_as(new) == G.draws_as(old) == list(G.REG).index(old)


def test_the_cells_and_the_draws_of_all_other_cells_are_as_before():
    assert [c.name for c in G.CELLS if c.exp == "G7T"] == list(G.G7T_CELLS) == list(JT.CELLS)
    assert all(G.draws_as(c) == i for i, c in enumerate(G.REG) if not c.startswith("G7T"))
    assert sum(G.REG[c].runs_at(R) for c, R in G.select(["G7T"])) == 1660


def test_every_timing_model_of_the_cells_gets_the_80_runs(monkeypatch, tmp_path):
    built = []
    monkeypatch.setattr(G, "_load", lambda out, name, build: built.append((name, build())) or name)
    monkeypatch.setattr(G.GS, "reg_lag", lambda mc, seeds: ("lag", len(seeds)))
    monkeypatch.setattr(G.GS, "bundle_weights", lambda wc, seeds: ("weights", len(seeds)))
    monkeypatch.setattr(G.AT, "build_models", lambda mc, seed0, runs: ("timing", seed0, runs))
    for cid, R in G.select(["G7T"]):
        del built[:]
        G.models(tmp_path, cid, R)
        t = [(n, b) for n, b in built if n.startswith("timing_")]
        assert len(t) == 1 and t[0][0].endswith("_n80") and t[0][1] == ("timing", G.MODEL_SEED0, 80)
        # what the setting does not reach: the registry lag of the observer of every link, and the captures behind missed bundles
        assert [b for n, b in built if not n.startswith("timing_")] == [("lag", 3) if "small" in cid else ("weights", 20)]


def test_the_judge_takes_the_new_rows_and_the_old_rules(tmp_path):
    import json
    rows = json.loads((J.ROOT / "results" / "G7" / "tables" / "g.json").read_text())
    new = [dict(r, cell="G7T_" + r["cell"][3:]) for r in rows if r["cell"][3:] in JT.CELLS]
    (tmp_path / "tables").mkdir()
    f = tmp_path / "tables" / "g.json"
    f.write_text(json.dumps(new))
    v = lambda: {n: w for n, _, w, _ in JT.items(JT.Tables(tmp_path))}                     # noqa: E731
    assert v() == {n: "HOLDS" for n in JT.ITEMS}
    old, now = C.load(J.ROOT / "results" / "G7", "G7"), C.load(tmp_path, "G7T")
    out = C.compare(old, now)
    assert all(r["diff"][0] == 0 and r["diff"][1] <= 0 <= r["diff"][2] for r in out if r["kind"] != "cost")
    assert sum(r["kind"] == "linked" and r["group"] == "all" for r in out) == 180
    bad = next(r for r in new if (r["kind"], r["cell"], r["R"], r.get("vantage"), r.get("K"), r.get("group")) == ("linked", "G7T_delay_off20_7d", 30, "validator", 5, "all"))
    bad.update(verdict="fail")
    f.write_text(json.dumps(new))
    assert v() == {1: "HOLDS", 4: "FAILS", 5: "HOLDS", 6: "HOLDS", 8: "HOLDS"}
    f.write_text(json.dumps([r for r in new if r["cell"] != "G7T_small"]))
    with pytest.raises(KeyError):
        v()


def test_a_difference_and_its_interval():
    d, lo, hi = C.difference((0.10, 0.09, 0.12), (0.13, 0.10, 0.14))
    assert (round(d, 6), round(lo, 6), round(hi, 6)) == (0.03, round(0.03 - (0.03 ** 2 + 0.02 ** 2) ** 0.5, 6), round(0.03 + (0.01 ** 2 + 0.01 ** 2) ** 0.5, 6))
