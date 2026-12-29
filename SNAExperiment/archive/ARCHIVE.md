# Archive: rounds C1 to C6, E1 to E6, F1, and G1 to G8

Archived record. The current experiment is the H series (`../PREDICTIONS_H.md`), on a design that changed after G7. Its results are in `../RESULTS_H.md`. `ANALYSIS_G.md` has those of the G series. The Protocol paper reports the H series from version 185 on. From the rounds in this folder it uses one control of G4, in its Appendix B.6. `../../EVIDENCE.md` shows where each number comes from.

The F series stops after F1 (`FPLAN.md`). The files of these rounds stay as they are.

Layout. These files were moved here, unchanged, from the top of `SNAExperiment/` (`git mv`, so each keeps its history). Paths in this file and in the archived files are relative to this folder: `results/C1/` is `archive/results/C1/`. `results/ARCHIVE_MANIFEST.txt` lists every file as it was before the move, with its size and, for tracked and model files, its SHA-256. F1 and then G were moved later, and each has a section of its own at the end of the manifest.

The commit column gives the code commit recorded in the full run's `run_info.json`. Where a run recorded none, it gives the commit that added the results, marked "results".

| Round | Commit | Results folder | Predictions file | Results file |
|---|---|---|---|---|
| C1 | 3bc3182 (results) | `results/C1/` | `PREDICTIONS_C1.md` | `RESULTS_C1.md` |
| C2 | d70ca20 | `results/C2/` | `PREDICTIONS_C2.md` | `RESULTS_C2.md` |
| C3 | fe7d698 | `results/C3/`, `results/C3_dry_run/` | `PREDICTIONS_C3.md` | `RESULTS_C3.md` |
| C4 | fe7d698 | `results/C4/`, `results/C4_dry_run/` | `PREDICTIONS_C4.md` | `RESULTS_C4.md` |
| C5 | fe7d698 | `results/C5/`, `results/C5_dry_run/` | `PREDICTIONS_C5.md` | `RESULTS_C5.md` |
| C6, first run | 42509f0 | `results/C6/`, `results/C6_dry_run/` | `PREDICTIONS_C6.md` | `RESULTS_C6.md` |
| C6, second run | d3d9fc4 | `results/C6_second/`, `results/C6_second_dry_run/` | `PREDICTIONS_C6.md` | `RESULTS_C6.md` |
| E1 | 022ccee (results) | `results/E1/`, `results/E1_dry_run/`, `results/E1_dry_run_r1/` | `PREDICTIONS_E1.md` | `RESULTS_E1.md` |
| E2 | e181ccd | `results/E2/`, `results/E2_dry_run/` | `PREDICTIONS_E2.md` | `RESULTS_E2.md` |
| E3 | e181ccd | `results/E3/`, `results/E3_dry_run/` | `PREDICTIONS_E3.md` | `RESULTS_E3.md` |
| E4 | e181ccd | `results/E4/`, `results/E4_dry_run/` | `PREDICTIONS_E4.md` | `RESULTS_E4.md` |
| E5 | e181ccd | `results/E5/`, `results/E5_dry_run/` | `PREDICTIONS_E5.md` | `RESULTS_E5.md` |
| E6 | 01e51e0 | `results/E6/`, `results/E6_dry_run/`, `results/E6_dry_run_addendum/` | `PREDICTIONS_E6.md` | `RESULTS_E6.md` |
| F1 | 9bf908b | `results/F1/`, `results/F1_dry_run/`, `results/F1_skip_check/` | `PREDICTIONS_F1.md` | `RESULTS_F1.md`, `ANALYSIS_F1.md` |

| G1 | 2a23d9d | `results/G1/`, `results/G1_checks/`, `results/G1_dry_run/` | `PREDICTIONS_G1.md` | `RESULTS_G1.md` |
| G2 | 074600a | `results/G2/`, `results/G2_checks/` | `PREDICTIONS_G2.md` | `RESULTS_G2.md` |
| G3 | dcb874b | `results/G3/`, `results/G3_checks/`, `results/G3_dry_run/` | `PREDICTIONS_G3.md` | `RESULTS_G3.md` |
| G4 | 081f916 | `results/G4/`, `results/G4_checks/` | `PREDICTIONS_G4.md` | `RESULTS_G4.md` |
| G5 | d0f97d6 | `results/G5/`, `results/G5_checks/` | `PREDICTIONS_G5.md` | `RESULTS_G5.md` |
| G6 | 6e14457 | `results/G6/` | `PREDICTIONS_G6.md` | `RESULTS_G6.md` |
| G7 | 7078852 | `results/G7/` | `PREDICTIONS_G7.md` | `RESULTS_G7.md` |
| G7T, part of G7 with better-trained attackers | dbec428 | `results/G7T/` | `PREDICTIONS_G7T.md` | `RESULTS_G7T.md` |
| G8, two screens | a3d5c2b, 0b5d45e | `results/G8_screen/`, `results/G8_lead/` | None | `RESULTS_G8_SCREEN.md`, `RESULTS_G8_LEAD.md` |

The F series also has its plan, `FPLAN.md`, the design note for F5, `F5_DESIGN.md`, and the costs of its smoke run, `smoke/costs.json`. F2 to F12 were not run.

**The README of these rounds** is `README_C_E.md`. It was the README of `SNAExperiment/` until the G series was finished, and it is unchanged. Its paths start from `SNAExperiment/`. One thing has changed since: `python -m sna run` now needs `--out DIR`. It used to write to `results/E1/` in this folder when no folder was given.

**The G series.** `ANALYSIS_G.md` pulls it together, `GPLAN.md` is its plan, and `README_G.md` was the README of `SNAExperiment/` until the H series was built. The numbers behind the analysis are in `results/analysis_g.json`, `results/analysis_g.txt` and `results/analysis_g_conf.txt`. `PHONE_TEST.md` is a plan for a test on real phones. It is based on the G design, and was set aside until an app is built. Its checks are in `results/phone_checks/`. `PAPER_DRAFT_G.md` is a draft of the paper's Appendix B with the numbers of the G series, and `PAPER_CHANGES_G.md` lists the other places in the paper that it changed. `PAPER_CHANGES_H.md` lists what the H series changed after that.

**Older references.** The files of the G series are not edited. They were written when they stood at the top of `SNAExperiment/`. Where one names a file of the G series or a folder under `results/`, it is in this folder. Where one says `archive/`, that is this folder too. The comments in `../sna/` and `../tests/` also name `GPLAN.md` and `FPLAN.md`, which are here.

**Scripts.** Six scripts of these rounds are here too: `compare_r1.py`, `conf_tail.py`, `c5_marks_extra.py`, `examine_e.py`, `check_f1_skip.py` and `analyze_f1.py`. Run them from `SNAExperiment/`, for example `python archive/examine_e.py`. The simulator they use stays in `sna/`.

The scripts of the G series are here as well: `judge_g1.py` to `judge_g7.py`, `judge_g7t.py`, `analyze_g.py`, `check_conf.py`, `check_g1.py` to `check_g5.py`, `check_named_g7t.py`, `check_phone.py`, `compare_g7t.py` and `screen_g8.py`. Run them from `SNAExperiment/` with the new paths, for example `python archive/judge_g7.py archive/results/G7`. Only their paths were changed after the move. The check scripts read raw files and models from `../results/`, where these still are on the machine that made them, and write new output there, so they do not write over the archived output. `compare_g7t.py` and `screen_g8.py` take a folder that holds the tables and the raw files together. For them, copy the archived folder back beside its raw files first. `python -m sna.g run --out FOLDER --exp G7` still runs an experiment again.

`check_f1_skip.py` writes to `../results/F1_skip_check/`, so it does not write over the archived output.

Some files name the tags `sna-c6-run1` and `sna-c6-run2`. These tags are not on GitHub. They stand for the commits 42509f0 and d3d9fc4.

The gitignored `raw/` and `models/` folders of each round live under `results/<round>/` on the machine that ran it. They are not in the repository and were not moved.
