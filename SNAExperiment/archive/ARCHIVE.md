# Archive: rounds C1 to C6 and E1 to E6

Archived record. The Protocol paper reports the G series, with F1 as the baseline. These rounds are not reported.

Any test the paper uses is run again in the F series (`../FPLAN.md`). The files of these rounds stay as they are.

Layout. These files were moved here, unchanged, from the top of `SNAExperiment/` (`git mv`, so each keeps its history). Paths in this file and in the archived files are relative to this folder: `results/C1/` is `archive/results/C1/`. `results/ARCHIVE_MANIFEST.txt` lists every file as it was before the move, with its size and, for tracked and model files, its SHA-256.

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

C6's two runs also carry the tags `sna-c6-run1` (42509f0) and `sna-c6-run2` (d3d9fc4).

The gitignored `raw/` and `models/` folders of each round live under `results/<round>/` on the machine that ran it. They are not in the repository and were not moved.
