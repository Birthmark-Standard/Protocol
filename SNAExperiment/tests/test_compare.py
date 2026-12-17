"""python -m sna.compare: refuses incomplete folders, and judges the committed runs."""
import json
import shutil

import pytest

from sna.compare import ROOT
from sna.compare.__main__ import main

RESULTS = ROOT / "archive" / "results"
E1_FILES = ("TABLES.md", "run_info.json", "timing.json", "summary.json")


def copy_e1(src, dst, files=E1_FILES):
    dst.mkdir()
    for name in files:
        shutil.copy(src / name, dst / name)
    shutil.copytree(src / "controls", dst / "controls")
    return dst


@pytest.mark.parametrize("missing", ["TABLES.md", "run_info.json"])
def test_e1_refuses_an_incomplete_folder(tmp_path, missing):
    src = copy_e1(RESULTS / "E1_dry_run_r1", tmp_path / "E1", [f for f in E1_FILES if f != missing])
    with pytest.raises(SystemExit) as e:
        main(["E1", "--dir", str(src)])
    assert str(e.value) == f"{src} is incomplete: {missing} is missing. Run E1 to the end first."
    assert not (src / "COMPARISON.md").exists()


def test_e1_refuses_a_missing_folder(tmp_path):
    with pytest.raises(SystemExit, match="does not exist. Run E1 first."):
        main(["E1", "--dir", str(tmp_path / "E1")])


def test_e1_judges_the_r1_dry_run(tmp_path):
    its = main(["E1", "--dir", str(RESULTS / "E1_dry_run_r1"), "--to", str(tmp_path)])
    words = {it.n: it.word() for it in its}
    assert sorted(words) == list(range(1, 14))
    assert words.pop(8) == "not judged"                 # no run_log.txt in the dry-run folder
    assert set(words.values()) == {"held"}
    text = (tmp_path / "COMPARISON.md").read_text(encoding="utf-8")
    assert "| Main, R = 100, real | - | - | skipped: this folder has no such cell |" in text


def test_e1_item_8_reads_the_console_log(tmp_path):
    src = copy_e1(RESULTS / "E1_dry_run_r1", tmp_path / "E1")
    (src / "run_log.txt").write_text("run: 1500 runs on 22 workers\nrun: 1500/1500 runs, 90.0 min elapsed, ETA 0.0 min\n"
                                     "done in 200.0 min; results in results/E1\n", encoding="utf-8")
    its = main(["E1", "--dir", str(src)])
    it = next(it for it in its if it.n == 8)
    assert it.word() == "failed"
    assert it.fails == [f"Whole command (22 workers, platform {platform(src)}): 3.33 h, 0.33 h outside 1.0 to 3.0 h"]
    assert any(line.startswith("| Run phase (22 workers") and line.endswith("| held |") for line in it.lines)


def platform(src):
    return json.loads((src / "run_info.json").read_text(encoding="utf-8"))["versions"]["platform"]


@pytest.mark.parametrize("e", ["E2", "E3", "E4", "E5"])
def test_committed_comparisons_are_reproduced(tmp_path, e):
    if not (RESULTS / e / "COMPARISON.md").exists():
        pytest.skip(f"no results/{e}")
    main([e, "--to", str(tmp_path)])
    assert (tmp_path / "COMPARISON.md").read_text(encoding="utf-8") == (RESULTS / e / "COMPARISON.md").read_text(encoding="utf-8")
