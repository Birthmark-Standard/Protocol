# Results of E6: the device decoy mechanism

## The run

- Code and predictions: commit 01e51e0 on `sna-e6`. `PREDICTIONS_E6.md` is unchanged since that commit.
- 17 cells, R = 1, 400 runs per cell, 6,800 runs.
- Evaluation seeds: sha256 of `sna-e6-eval|R=1|run=<id>`. No new seeds.
- Machine: the cloud container, 4 workers, 16 GB memory, Python 3.11.18, numpy 2.4.6, scipy 1.17.1.
- Real time: the 6,800 runs took 92.5 minutes (23:45:54 to about 01:18 UTC). The tables took 54 minutes more (see below). Start to finished tables: 2 hours 37 minutes.
- Tables: `results/E6/TABLES_E6.md` and `results/E6/TABLES_E6.json`.

### Models

The count, timing and capture models were copied, not rebuilt. `results/E6/models_reused.json` records each file, its source folder and its sha256.

- From `results/E6_dry_run`: `e6_main`, `e6_hourly`, `e6_capture`, `e6_capture_hourly`, and the rate fits of the 11 original cells.
- From `results/E6_dry_run_addendum`: the rate fits of the 6 addendum cells.
- Hash check: fresh builds from the same model seeds of all four timing and capture models, and of one rate fit per law (`W0_r1`, `low_r1`, `sess_r1`, `sessm_r1`). All eight are bit-identical to the copies. No model was rebuilt.

### Reading of "within"

"Within the interval" in A1, A4 and A5 means the point estimate lies inside the other row's interval. Stage A, commit 0479e52, first stated this reading. It is used here alone.

### The table step

The run process finished all 6,800 runs and wrote `run_info.json` and `costs.json`. It was then stopped by the container's memory limit (14 GB in use) while it built the tables. No table was written.

The tables were then built from the raw files with the committed code. Each cell went through `sna.e6.rows` in its own process. The rows were joined in cell order and written by `sna.e6.render`, as `write_tables` does. No code was changed and no run was repeated. The largest cells need 11.2 GB and 11.7 GB alone. `results/E6/tables_build_log.txt` gives the time and peak memory per cell.

### Checks

- The bit-for-bit tests of the defaults pass at 01e51e0 (`tests/test_e.py` and `tests/test_e6.py`, 19 tests).
- Every cell has 400 runs (`costs.json`).

## Reported first: the baseline observer beats the naive observer at sess

Item 7 says: "If it beats the naive observer in the mechanism arms, report that first: the mechanism's protection came from heterogeneity and not from cancellation."

It does. At sess, in every mechanism arm and at every K, the baseline observer is above the naive observer with the intervals wholly apart. By the item's rule, the mechanism's protection at sess comes from heterogeneity and not from cancellation.

| Arm | K | Baseline | Naive |
|---|---|---|---|
| control | 1 | 20.46% [19.73%, 21.18%] | 11.52% [10.76%, 12.26%] |
| control | 5 | 22.26% [21.48%, 23.05%] | 11.29% [10.52%, 12.04%] |
| control | 10 | 29.00% [28.03%, 29.97%] | 10.35% [9.48%, 11.25%] |
| batch only | 1 | 16.63% [15.77%, 17.54%] | 5.00% [4.31%, 5.71%] |
| batch only | 5 | 17.14% [16.32%, 18.03%] | 4.30% [3.68%, 4.91%] |
| batch only | 10 | 18.75% [17.74%, 19.71%] | 3.48% [2.93%, 4.04%] |
| rule 1 + batch | 1 | 18.75% [17.89%, 19.65%] | 4.91% [4.26%, 5.60%] |
| rule 1 + batch | 5 | 19.18% [18.24%, 20.09%] | 4.27% [3.66%, 4.93%] |
| rule 1 + batch | 10 | 20.86% [19.79%, 21.91%] | 3.46% [2.91%, 4.02%] |
| rules 1 and 2 + batch | 1 | 18.59% [17.70%, 19.53%] | 4.89% [4.20%, 5.57%] |
| rules 1 and 2 + batch | 5 | 19.05% [18.16%, 20.02%] | 4.27% [3.66%, 4.88%] |
| rules 1 and 2 + batch | 10 | 20.80% [19.76%, 21.84%] | 3.48% [2.92%, 4.06%] |

The control row is shown for reference. It is not a mechanism arm. At sess matched (sessm) the baseline observer is not above the naive observer.

## Summary of the comparison

| Item | Word |
|---|---|
| A5. Batch alone does not touch the profile leak | contradicts |
| 5. Rule 2 | partly |
| 7. Baseline observer (open) | partly |
| A4. Matching removes the profile leak | partly |
| 1. Regression guard | agrees |
| 2. Hourly batch removes the silence cue | agrees |
| 3. The mechanism lowers the naive observer's K = 5 and K = 10 | agrees |
| 4. The skip | agrees |
| 6. Sessions stay exposed | agrees |
| A1. The batch carries most of the W0 effect | agrees |
| A2. Rule 1 helps sparse devices | agrees |
| A3. A higher decoy rate helps further, but not to chance | agrees |

Word rule: *contradicts* when every judged check of the item's failure rule fails; *agrees* when every judged check holds and every judged row lies in its range; *partly* otherwise. A row unstable in the full run (fewer than 50 right or 50 wrong decisions) is reported and not judged.

## Comparison with the predictions

Contradictions first. Each entry: the committed text, the full-run checks against the item's failure rule, its rows against the ranges of `PREDICTIONS_E6.md`, and one word. A row unstable in the full run is reported and not judged.


### A5. Batch alone does not touch the profile leak: contradicts

**Committed.** At sess (W2mis), the baseline observer's K = 1 rate with batch only is within the interval of its rate with rule 1 and the batch. Can fail.

**Full run.** sess, baseline K = 1: batch only inside rule 1 with the batch's interval: fails.

**Ranges.** 0 of 4 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `sess_batch`, baseline, K = 1 | 16.63% [15.77%, 17.54%] | 12.49% to 19.56% |
| `sess_r1`, baseline, K = 1 | 18.75% [17.89%, 19.65%] | 16.27% to 23.49% |
| `sess_control`, baseline, K = 1 | 20.46% [19.73%, 21.18%] | 18.17% to 25.13% |
| `sess_batch`, naive, K = 1 | 5.00% [4.31%, 5.71%] | 1.56% to 7.51% |

### 5. Rule 2: partly

**Committed.** The naive and rate-aware observers' rates with rules 1 and 2 equal the rule 1 arm's within the intervals, because partials on every submission scale the clue and the background together. The capture-aware observer's K rates fall below the rule 1 arm's, because partials break its grouping of three packets into captures. The oracle, told the true captures, falls less or not at all. Can fail.

**Full run.** W0, naive, K = 1: rules 1 and 2 overlap rule 1: holds; W0, naive, K = 5: rules 1 and 2 overlap rule 1: holds; W0, naive, K = 10: rules 1 and 2 overlap rule 1: holds; W0, fitted rate-aware, K = 1: rules 1 and 2 overlap rule 1: holds; W0, fitted rate-aware, K = 5: rules 1 and 2 overlap rule 1: holds; W0, fitted rate-aware, K = 10: rules 1 and 2 overlap rule 1: holds; W0, capture-aware, K = 5: rules 1 and 2 below rule 1: fails; W0, K = 5: the oracle falls no more than the capture-aware (+0.45 against +0.39 points): fails; W0, capture-aware, K = 10: rules 1 and 2 below rule 1: holds; W0, K = 10: the oracle falls no more than the capture-aware (+2.87 against +2.50 points): fails; low, naive, K = 1: rules 1 and 2 overlap rule 1: holds; low, naive, K = 5: rules 1 and 2 overlap rule 1: holds; low, naive, K = 10: rules 1 and 2 overlap rule 1: holds; low, fitted rate-aware, K = 1: rules 1 and 2 overlap rule 1: holds; low, fitted rate-aware, K = 5: rules 1 and 2 overlap rule 1: holds; low, fitted rate-aware, K = 10: rules 1 and 2 overlap rule 1: holds; low, capture-aware, K = 5: rules 1 and 2 below rule 1: holds; low, K = 5: the oracle falls no more than the capture-aware (+6.07 against +4.74 points): fails; low, capture-aware, K = 10: rules 1 and 2 below rule 1: holds; low, K = 10: the oracle falls no more than the capture-aware (+28.34 against +23.61 points): fails; sess, naive, K = 1: rules 1 and 2 overlap rule 1: holds; sess, naive, K = 5: rules 1 and 2 overlap rule 1: holds; sess, naive, K = 10: rules 1 and 2 overlap rule 1: holds; sess, fitted rate-aware, K = 1: rules 1 and 2 overlap rule 1: holds; sess, fitted rate-aware, K = 5: rules 1 and 2 overlap rule 1: holds; sess, fitted rate-aware, K = 10: rules 1 and 2 overlap rule 1: holds; sess, capture-aware, K = 5: rules 1 and 2 below rule 1: fails; sess, K = 5: the oracle falls no more than the capture-aware (+0.67 against -0.19 points): fails; sess, capture-aware, K = 10: rules 1 and 2 below rule 1: fails; sess, K = 10: the oracle falls no more than the capture-aware (+1.13 against +0.06 points): fails.

**Ranges.** 0 of 72 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `W0_r1`, naive, K = 1 | 2.30% [2.02%, 2.59%] | 1.60% to 4.30% |
| `W0_r12`, naive, K = 1 | 2.32% [2.04%, 2.62%] | 1.38% to 3.99% |
| `W0_r1`, naive, K = 5 | 2.50% [2.20%, 2.80%] | 1.49% to 4.20% |
| `W0_r12`, naive, K = 5 | 2.55% [2.26%, 2.86%] | 1.37% to 4.07% |
| `W0_r1`, naive, K = 10 | 3.06% [2.65%, 3.49%] | 1.44% to 4.69% |
| `W0_r12`, naive, K = 10 | 3.05% [2.66%, 3.46%] | 1.13% to 4.75% |
| `W0_r1`, fitted rate-aware, K = 1 | 2.32% [1.88%, 2.82%] | 0.72% to 3.86% |
| `W0_r12`, fitted rate-aware, K = 1 | 2.35% [1.91%, 2.83%] | 0.72% to 3.49% |
| `W0_r1`, fitted rate-aware, K = 5 | 2.55% [2.01%, 3.21%] | 0.86% to 3.81% |
| `W0_r12`, fitted rate-aware, K = 5 | 2.57% [2.03%, 3.16%] | 0.82% to 3.60% |
| `W0_r1`, fitted rate-aware, K = 10 | 3.35% [2.62%, 4.27%] | 0.66% to 4.46% |
| `W0_r12`, fitted rate-aware, K = 10 | 3.20% [2.47%, 4.06%] | 0.73% to 4.38% |
| `W0_r1`, capture-aware, K = 1 | 2.42% [2.13%, 2.71%] | 1.37% to 4.11% |
| `W0_r12`, capture-aware, K = 1 | 2.39% [2.08%, 2.69%] | 1.43% to 3.95% |
| `W0_r1`, capture-aware, K = 5 | 2.26% [2.03%, 2.51%] | 1.12% to 3.68% |
| `W0_r12`, capture-aware, K = 5 | 1.88% [1.64%, 2.12%] | 1.27% to 3.28% |
| `W0_r1`, capture-aware, K = 10 | 5.27% [4.74%, 5.83%] | 4.91% to 9.41% |
| `W0_r12`, capture-aware, K = 10 | 2.78% [2.41%, 3.16%] | 0.72% to 3.63% |
| `W0_r1`, oracle, K = 1 | 2.35% [2.06%, 2.66%] | 1.35% to 4.41% |
| `W0_r12`, oracle, K = 1 | 2.36% [2.08%, 2.66%] | 1.33% to 3.83% |
| `W0_r1`, oracle, K = 5 | 2.25% [2.03%, 2.47%] | 1.09% to 3.34% |
| `W0_r12`, oracle, K = 5 | 1.79% [1.57%, 2.01%] | 0.49% to 2.41% |
| `W0_r1`, oracle, K = 10 | 5.15% [4.68%, 5.63%] | 3.84% to 8.18% |
| `W0_r12`, oracle, K = 10 | 2.28% [1.96%, 2.61%] | 0.57% to 3.27% |
| `low_r1`, naive, K = 1 | 5.10% [4.75%, 5.48%] | 2.67% to 5.42% |
| `low_r12`, naive, K = 1 | 5.05% [4.69%, 5.42%] | 2.81% to 5.58% |
| `low_r1`, naive, K = 5 | 19.71% [18.75%, 20.70%] | 14.47% to 23.50% |
| `low_r12`, naive, K = 5 | 19.53% [18.59%, 20.50%] | 14.47% to 23.76% |
| `low_r1`, naive, K = 10 | 47.89% [46.26%, 49.52%] | 41.93% to 56.78% |
| `low_r12`, naive, K = 10 | 47.89% [46.29%, 49.51%] | 42.82% to 56.93% |
| `low_r1`, fitted rate-aware, K = 1 | 4.36% [3.76%, 5.06%] | 1.50% to 4.71% |
| `low_r12`, fitted rate-aware, K = 1 | 4.36% [3.70%, 5.07%] | 1.48% to 5.32% |
| `low_r1`, fitted rate-aware, K = 5 | 10.69% [9.13%, 12.39%] | 3.29% to 13.42% |
| `low_r12`, fitted rate-aware, K = 5 | 10.66% [9.08%, 12.34%] | 2.91% to 12.78% |
| `low_r1`, fitted rate-aware, K = 10 | 17.94% [15.70%, 20.31%] | 6.75% to 21.68% |
| `low_r12`, fitted rate-aware, K = 10 | 17.65% [15.29%, 19.81%] | 6.77% to 21.66% |
| `low_r1`, capture-aware, K = 1 | 4.83% [4.48%, 5.20%] | 3.70% to 6.58% |
| `low_r12`, capture-aware, K = 1 | 5.02% [4.66%, 5.40%] | 2.78% to 5.71% |
| `low_r1`, capture-aware, K = 5 | 10.07% [9.31%, 10.76%] | 8.35% to 14.94% |
| `low_r12`, capture-aware, K = 5 | 5.33% [4.86%, 5.81%] | 3.02% to 7.62% |
| `low_r1`, capture-aware, K = 10 | 39.56% [38.03%, 41.16%] | 30.34% to 44.08% |
| `low_r12`, capture-aware, K = 10 | 15.94% [14.78%, 17.04%] | 6.98% to 16.80% |
| `low_r1`, oracle, K = 1 | 4.83% [4.46%, 5.20%] | 3.26% to 6.17% |
| `low_r12`, oracle, K = 1 | 4.99% [4.63%, 5.36%] | 2.95% to 5.60% |
| `low_r1`, oracle, K = 5 | 10.59% [9.82%, 11.33%] | 7.99% to 14.03% |
| `low_r12`, oracle, K = 5 | 4.52% [4.04%, 5.03%] | 3.15% to 7.99% |
| `low_r1`, oracle, K = 10 | 39.03% [37.37%, 40.66%] | 30.75% to 44.71% |
| `low_r12`, oracle, K = 10 | 10.69% [9.67%, 11.70%] | 5.03% to 12.55% |
| `sess_r1`, naive, K = 1 | 4.91% [4.26%, 5.60%] | 2.01% to 7.90% |
| `sess_r12`, naive, K = 1 | 4.89% [4.20%, 5.57%] | 1.82% to 7.74% |
| `sess_r1`, naive, K = 5 | 4.27% [3.66%, 4.93%] | 1.71% to 6.92% |
| `sess_r12`, naive, K = 5 | 4.27% [3.66%, 4.88%] | 1.28% to 7.10% |
| `sess_r1`, naive, K = 10 | 3.46% [2.91%, 4.02%] | 0.81% to 6.26% |
| `sess_r12`, naive, K = 10 | 3.48% [2.92%, 4.06%] | 0.89% to 6.18% |
| `sess_r1`, fitted rate-aware, K = 1 | 26.75% [25.23%, 28.23%] | 23.99% to 33.11% |
| `sess_r12`, fitted rate-aware, K = 1 | 26.67% [25.15%, 28.09%] | 23.82% to 33.20% |
| `sess_r1`, fitted rate-aware, K = 5 | 27.44% [25.76%, 29.08%] | 24.22% to 34.57% |
| `sess_r12`, fitted rate-aware, K = 5 | 27.41% [25.75%, 28.97%] | 24.47% to 34.44% |
| `sess_r1`, fitted rate-aware, K = 10 | 29.40% [27.58%, 31.25%] | 24.63% to 37.74% |
| `sess_r12`, fitted rate-aware, K = 10 | 29.38% [27.54%, 31.15%] | 25.23% to 37.64% |
| `sess_r1`, capture-aware, K = 1 | 4.95% [4.26%, 5.65%] | 1.73% to 8.65% |
| `sess_r12`, capture-aware, K = 1 | 4.75% [4.10%, 5.43%] | 1.79% to 8.54% |
| `sess_r1`, capture-aware, K = 5 | 5.06% [4.45%, 5.66%] | 2.77% to 7.86% |
| `sess_r12`, capture-aware, K = 5 | 5.25% [4.65%, 5.85%] | 1.37% to 6.63% |
| `sess_r1`, capture-aware, K = 10 | 4.92% [4.34%, 5.52%] | 2.23% to 8.12% |
| `sess_r12`, capture-aware, K = 10 | 4.86% [4.21%, 5.55%] | 1.59% to 6.99% |
| `sess_r1`, oracle, K = 1 | 4.93% [4.29%, 5.65%] | 1.54% to 7.74% |
| `sess_r12`, oracle, K = 1 | 4.78% [4.09%, 5.46%] | 1.95% to 7.86% |
| `sess_r1`, oracle, K = 5 | 4.44% [3.84%, 5.05%] | 2.19% to 7.44% |
| `sess_r12`, oracle, K = 5 | 3.77% [3.23%, 4.31%] | 1.24% to 6.39% |
| `sess_r1`, oracle, K = 10 | 4.78% [4.17%, 5.33%] | 1.67% to 6.66% |
| `sess_r12`, oracle, K = 10 | 3.65% [3.15%, 4.21%] | 1.71% to 6.37% |

### 7. Baseline observer (open): partly

**Committed.** At W0 and low it equals the naive observer within the intervals, because every identity has the same rate. At sess it is open. If it beats the naive observer in the mechanism arms, report that first: the mechanism's protection came from heterogeneity and not from cancellation.

**Full run.** `W0_control`, K = 1: baseline overlaps naive: fails; `W0_control`, K = 5: baseline overlaps naive: fails; `W0_control`, K = 10: baseline overlaps naive: fails; `W0_r1`, K = 1: baseline overlaps naive: holds; `W0_r1`, K = 5: baseline overlaps naive: holds; `W0_r1`, K = 10: baseline overlaps naive: holds; `W0_r12`, K = 1: baseline overlaps naive: holds; `W0_r12`, K = 5: baseline overlaps naive: holds; `W0_r12`, K = 10: baseline overlaps naive: holds; `low_control`, K = 1: baseline overlaps naive: fails; `low_control`, K = 5: baseline overlaps naive: not judged (unstable); `low_control`, K = 10: baseline overlaps naive: not judged (unstable); `low_r1`, K = 1: baseline overlaps naive: fails; `low_r1`, K = 5: baseline overlaps naive: fails; `low_r1`, K = 10: baseline overlaps naive: fails; `low_r1exact`, K = 1: baseline overlaps naive: fails; `low_r1exact`, K = 5: baseline overlaps naive: fails; `low_r1exact`, K = 10: baseline overlaps naive: not judged (unstable); `low_r1noskip`, K = 1: baseline overlaps naive: holds; `low_r1noskip`, K = 5: baseline overlaps naive: fails; `low_r1noskip`, K = 10: baseline overlaps naive: fails; `low_r12`, K = 1: baseline overlaps naive: holds; `low_r12`, K = 5: baseline overlaps naive: fails; `low_r12`, K = 10: baseline overlaps naive: fails.

**Ranges.** 0 of 32 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `W0_control`, baseline, K = 1 | 3.17% [2.96%, 3.39%] | 2.37% to 4.30% |
| `W0_control`, baseline, K = 5 | 3.72% [3.41%, 4.01%] | 2.47% to 4.72% |
| `W0_control`, baseline, K = 10 | 7.34% [6.76%, 7.93%] | 5.17% to 9.19% |
| `W0_r1`, baseline, K = 1 | 2.26% [1.98%, 2.55%] | 1.04% to 3.56% |
| `W0_r1`, baseline, K = 5 | 2.31% [2.05%, 2.58%] | 0.99% to 3.81% |
| `W0_r1`, baseline, K = 10 | 2.53% [2.17%, 2.91%] | 0.48% to 3.87% |
| `W0_r12`, baseline, K = 1 | 2.36% [2.06%, 2.66%] | 1.05% to 3.48% |
| `W0_r12`, baseline, K = 5 | 2.32% [2.05%, 2.59%] | 1.11% to 3.69% |
| `W0_r12`, baseline, K = 10 | 2.52% [2.18%, 2.91%] | 0.57% to 4.04% |
| `low_control`, baseline, K = 1 | 7.76% [7.37%, 8.18%] | 5.83% to 9.92% |
| `low_control`, baseline, K = 5 | 88.47% [87.68%, 89.26%] | 84.47% to 90.97% |
| `low_control`, baseline, K = 10 | 100.00% [100.00%, 100.00%], unstable | 99.21% to 100.00% |
| `low_r1`, baseline, K = 1 | 4.29% [3.97%, 4.61%] | 2.63% to 5.67% |
| `low_r1`, baseline, K = 5 | 9.40% [8.77%, 10.04%] | 6.31% to 11.66% |
| `low_r1`, baseline, K = 10 | 21.09% [19.89%, 22.34%] | 17.87% to 27.09% |
| `low_r1exact`, baseline, K = 1 | 7.07% [6.75%, 7.43%] | 5.40% to 8.13% |
| `low_r1exact`, baseline, K = 5 | 41.41% [40.37%, 42.45%] | 35.21% to 46.31% |
| `low_r1exact`, baseline, K = 10 | 87.71% [86.72%, 88.69%] | 84.46% to 92.41% |
| `low_r1noskip`, baseline, K = 1 | 4.81% [4.48%, 5.16%] | 1.79% to 5.02% |
| `low_r1noskip`, baseline, K = 5 | 12.01% [11.32%, 12.73%] | 7.44% to 13.07% |
| `low_r1noskip`, baseline, K = 10 | 32.07% [30.44%, 33.64%] | 24.04% to 37.45% |
| `low_r12`, baseline, K = 1 | 4.36% [4.04%, 4.70%] | 2.72% to 5.78% |
| `low_r12`, baseline, K = 5 | 9.63% [9.01%, 10.30%] | 6.47% to 12.51% |
| `low_r12`, baseline, K = 10 | 21.41% [20.19%, 22.70%] | 17.68% to 27.28% |
| `sess_control`, baseline, K = 1 | 20.46% [19.73%, 21.18%] | 18.17% to 25.13% |
| `sess_control`, baseline, K = 5 | 22.26% [21.48%, 23.05%] | 20.14% to 27.11% |
| `sess_control`, baseline, K = 10 | 29.00% [28.03%, 29.97%] | 27.07% to 35.34% |
| `sess_r1`, baseline, K = 1 | 18.75% [17.89%, 19.65%] | 16.27% to 23.49% |
| `sess_r1`, baseline, K = 5 | 19.18% [18.24%, 20.09%] | 17.53% to 24.50% |
| `sess_r1`, baseline, K = 10 | 20.86% [19.79%, 21.91%] | 18.32% to 26.38% |
| `sess_r12`, baseline, K = 1 | 18.59% [17.70%, 19.53%] | 16.50% to 23.67% |
| `sess_r12`, baseline, K = 5 | 19.05% [18.16%, 20.02%] | 17.23% to 24.67% |
| `sess_r12`, baseline, K = 10 | 20.80% [19.76%, 21.84%] | 18.31% to 26.14% |

### A4. Matching removes the profile leak: partly

**Committed.** At sess matched, the baseline and fitted rate-aware observers' K = 1 rates are within the naive observer's interval, in both the control and the mechanism arm. Basis: E3's W2 law, where the fitted observer's K = 1 rate was about the naive observer's. Can fail.

**Full run.** `sessm_control`, baseline K = 1 inside the naive interval: fails; `sessm_control`, fitted rate-aware K = 1 inside the naive interval: holds; `sessm_r1`, baseline K = 1 inside the naive interval: fails; `sessm_r1`, fitted rate-aware K = 1 inside the naive interval: holds.

**Ranges.** 0 of 6 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `sessm_control`, naive, K = 1 | 10.62% [6.96%, 14.58%] | 1.99% to 21.32% |
| `sessm_control`, baseline, K = 1 | 5.48% [4.13%, 6.92%] | 1.74% to 17.52% |
| `sessm_control`, fitted rate-aware, K = 1 | 8.04% [5.44%, 11.10%] | 1.49% to 16.29% |
| `sessm_r1`, naive, K = 1 | 8.24% [4.09%, 12.91%] | 0.00% to 24.20% |
| `sessm_r1`, baseline, K = 1 | 4.09% [3.03%, 5.26%] | 0.00% to 17.43% |
| `sessm_r1`, fitted rate-aware, K = 1 | 5.26% [2.83%, 8.57%] | 0.00% to 19.95% |

### 1. Regression guard: agrees

**Committed.** The control at W0 reproduces `REFERENCE_R1` in `sna/reporte.py` (K = 1 4.67% [4.21, 5.18], K = 5 13.05% [11.92, 14.21], K = 10 51.44% [49.54, 53.42]), and the bit-for-bit tests pass. Can fail.

**Full run.** K = 1 overlaps the reference [4.21%, 5.18%]: holds; K = 5 overlaps the reference [11.92%, 14.21%]: holds; K = 10 overlaps the reference [49.54%, 53.42%]: holds; the bit-for-bit tests pass.

**Ranges.** 0 of 3 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `W0_control`, naive, K = 1 | 4.71% [4.47%, 4.93%] | 3.62% to 5.44% |
| `W0_control`, naive, K = 5 | 13.17% [12.60%, 13.73%] | 11.66% to 15.09% |
| `W0_control`, naive, K = 10 | 52.10% [51.11%, 53.10%] | 47.84% to 56.01% |

### 2. Hourly batch removes the silence cue: agrees

**Committed.** At the low law, the rule 1 arm at exact times has higher naive K = 5 and K = 10 rates than the rule 1 arm with the hourly batch. Basis: with one decoy an hour, a 38-minute window holds a given decoy identity's packets only about 63% of the time, and the hourly batch widens the window to about 98 minutes. Can fail.

**Full run.** low, K = 5: exact times above the batch: holds; low, K = 10: exact times above the batch: not judged (unstable).

**Ranges.** 0 of 3 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `low_r1exact`, naive, K = 5 | 88.50% [87.77%, 89.22%] | 83.27% to 89.89% |
| `low_r1`, naive, K = 5 | 19.71% [18.75%, 20.70%] | 14.47% to 23.50% |
| `low_r1exact`, naive, K = 10 | 99.95% [99.87%, 100.00%], unstable | 99.23% to 100.00% |
| `low_r1`, naive, K = 10 | 47.89% [46.26%, 49.52%] | 41.93% to 56.78% |

### 3. The mechanism lowers the naive observer's K = 5 and K = 10: agrees

**Committed.** At W0 and low, the rule 1 arm with the batch is below the control. A rough hand estimate puts K = 10 near 10% at W0 from the batch alone. Treat that number as a guess; the dry run replaces it. Can fail.

**Full run.** W0, K = 5: rule 1 with the batch below the control: holds; W0, K = 10: rule 1 with the batch below the control: holds; low, K = 5: rule 1 with the batch below the control: not judged (unstable); low, K = 10: rule 1 with the batch below the control: not judged (unstable).

**Ranges.** 0 of 6 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `W0_control`, naive, K = 5 | 13.17% [12.60%, 13.73%] | 11.66% to 15.09% |
| `W0_r1`, naive, K = 5 | 2.50% [2.20%, 2.80%] | 1.49% to 4.20% |
| `W0_control`, naive, K = 10 | 52.10% [51.11%, 53.10%] | 47.84% to 56.01% |
| `W0_r1`, naive, K = 10 | 3.06% [2.65%, 3.49%] | 1.44% to 4.69% |
| `low_control`, naive, K = 5 | 99.59% [99.44%, 99.73%], unstable | 98.65% to 100.00% |
| `low_r1`, naive, K = 5 | 19.71% [18.75%, 20.70%] | 14.47% to 23.50% |
| `low_control`, naive, K = 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% |
| `low_r1`, naive, K = 10 | 47.89% [46.26%, 49.52%] | 41.93% to 56.78% |

### 4. The skip: agrees

**Committed.** At the low law, the arm with the skip has a naive K = 1 rate no higher than the arm without it. Basis: the skip removes the extra submission in about half of single captures. Caveat: a regular schedule has less background variance, so the net effect could be nil. Can fail.

**Full run.** low, K = 1: with the skip not above without it: holds.

**Ranges.** 0 of 2 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `low_r1`, naive, K = 1 | 5.10% [4.75%, 5.48%] | 2.67% to 5.42% |
| `low_r1noskip`, naive, K = 1 | 5.31% [4.95%, 5.70%] | 2.46% to 5.48% |

### 6. Sessions stay exposed: agrees

**Committed.** At the sess law, every arm's K = 1 rate is above chance, and no arm brings it to chance. Can fail.

**Full run.** sess, control: naive K = 1 wholly above chance (1.38%): holds; sess, r1: naive K = 1 wholly above chance (0.99%): holds; sess, r12: naive K = 1 wholly above chance (0.99%): holds.

**Ranges.** 0 of 3 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `sess_control`, naive, K = 1 | 11.52% [10.76%, 12.26%] | 9.64% to 15.90% |
| `sess_r1`, naive, K = 1 | 4.91% [4.26%, 5.60%] | 2.01% to 7.90% |
| `sess_r12`, naive, K = 1 | 4.89% [4.20%, 5.57%] | 1.82% to 7.74% |

### A1. The batch carries most of the W0 effect: agrees

**Committed.** At W0 the batch-only arm's naive K = 10 rate is within the interval of the rule 1 with batch arm. Basis: a busy device rarely lets the hourly decoy fire, so rule 1 adds little at W0. Can fail.

**Full run.** W0, K = 10: batch only inside rule 1 with the batch's interval: holds.

**Ranges.** 0 of 3 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `W0_batch`, naive, K = 10 | 3.10% [2.69%, 3.48%] | 1.81% to 5.60% |
| `W0_r1`, naive, K = 10 | 3.06% [2.65%, 3.49%] | 1.44% to 4.69% |
| `W0_control`, naive, K = 10 | 52.10% [51.11%, 53.10%] | 47.84% to 56.01% |

### A2. Rule 1 helps sparse devices: agrees

**Committed.** At low, the batch-only arm's naive K = 5 and K = 10 rates are above those of rule 1 with batch, with the intervals wholly apart. Basis: rule 1 adds background where there was little. Can fail.

**Full run.** low, K = 5: batch only wholly above rule 1 with the batch: holds; low, K = 10: batch only wholly above rule 1 with the batch: holds.

**Ranges.** 0 of 4 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `low_control`, naive, K = 5 | 99.59% [99.44%, 99.73%], unstable | 98.65% to 100.00% |
| `low_batch`, naive, K = 5 | 48.75% [47.61%, 49.89%] | 43.42% to 54.05% |
| `low_r1`, naive, K = 5 | 19.71% [18.75%, 20.70%] | 14.47% to 23.50% |
| `low_control`, naive, K = 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% |
| `low_batch`, naive, K = 10 | 96.95% [96.39%, 97.48%] | 91.92% to 98.77% |
| `low_r1`, naive, K = 10 | 47.89% [46.26%, 49.52%] | 41.93% to 56.78% |

### A3. A higher decoy rate helps further, but not to chance: agrees

**Committed.** At low, rule 1 at 3 an hour has naive K = 5 and K = 10 rates below rule 1 at 1 an hour, with the intervals wholly apart, and K = 10 stays above chance. Basis: protection against K grows in proportion to background volume, so about 2.5 times the background buys about 2.5 times the records. A rough hand estimate puts K = 10 near 15% to 25%. Treat that as a guess. Can fail.

**Full run.** low, K = 5: 3 an hour wholly below 1 an hour: holds; low, K = 10: 3 an hour wholly below 1 an hour: holds; low, K = 10, 3 an hour: wholly above chance (0.99%): holds.

**Ranges.** 0 of 4 judged rows outside their ranges.

| Row | Full run | Predicted range |
|---|---|---|
| `low_r1x3`, naive, K = 5 | 7.21% [6.65%, 7.83%] | 4.31% to 9.36% |
| `low_r1`, naive, K = 5 | 19.71% [18.75%, 20.70%] | 14.47% to 23.50% |
| `low_r1x3`, naive, K = 10 | 12.98% [11.93%, 14.10%] | 7.70% to 16.07% |
| `low_r1`, naive, K = 10 | 47.89% [46.26%, 49.52%] | 41.93% to 56.78% |

## Which part does what (full run)

Rates are the share of right decisions, with 95% intervals. Fitted rate-aware and baseline are at K = 1. The sessm law has no batch-only cell and no rules 1 and 2 cell.

| Law | Arm | Naive, K = 1 | Naive, K = 5 | Naive, K = 10 | Fitted rate-aware, K = 1 | Baseline, K = 1 |
|---|---|---|---|---|---|---|
| W0 | control: no mechanism, posting every 120 s | 4.71% [4.47%, 4.93%] | 13.17% [12.60%, 13.73%] | 52.10% [51.11%, 53.10%] | 4.70% [4.24%, 5.24%] | 3.17% [2.96%, 3.39%] |
| W0 | batch only (hourly batch, no rule 1) | 2.51% [2.21%, 2.80%] | 2.54% [2.24%, 2.83%] | 3.10% [2.69%, 3.48%] | 2.56% [2.02%, 3.16%] | 2.35% [2.05%, 2.64%] |
| W0 | rule 1 with skip, hourly batch | 2.30% [2.02%, 2.59%] | 2.50% [2.20%, 2.80%] | 3.06% [2.65%, 3.49%] | 2.32% [1.88%, 2.82%] | 2.26% [1.98%, 2.55%] |
| W0 | rules 1 and 2 (partial ratio 1.0), hourly batch | 2.32% [2.04%, 2.62%] | 2.55% [2.26%, 2.86%] | 3.05% [2.66%, 3.46%] | 2.35% [1.91%, 2.83%] | 2.36% [2.06%, 2.66%] |
| low | control: no mechanism, posting every 120 s | 12.40% [12.02%, 12.76%] | 99.59% [99.44%, 99.73%], unstable | 100.00% [100.00%, 100.00%], unstable | 12.13% [11.37%, 12.96%] | 7.76% [7.37%, 8.18%] |
| low | batch only (hourly batch, no rule 1) | 6.12% [5.72%, 6.54%] | 48.75% [47.61%, 49.89%] | 96.95% [96.39%, 97.48%] | 5.88% [5.27%, 6.51%] | 5.11% [4.73%, 5.51%] |
| low | rule 1 with skip, hourly batch | 5.10% [4.75%, 5.48%] | 19.71% [18.75%, 20.70%] | 47.89% [46.26%, 49.52%] | 4.36% [3.76%, 5.06%] | 4.29% [3.97%, 4.61%] |
| low | rules 1 and 2 (partial ratio 1.0), hourly batch | 5.05% [4.69%, 5.42%] | 19.53% [18.59%, 20.50%] | 47.89% [46.29%, 49.51%] | 4.36% [3.70%, 5.07%] | 4.36% [4.04%, 4.70%] |
| sess | control: no mechanism, posting every 120 s | 11.52% [10.76%, 12.26%] | 11.29% [10.52%, 12.04%] | 10.35% [9.48%, 11.25%] | 33.28% [31.91%, 34.54%] | 20.46% [19.73%, 21.18%] |
| sess | batch only (hourly batch, no rule 1) | 5.00% [4.31%, 5.71%] | 4.30% [3.68%, 4.91%] | 3.48% [2.93%, 4.04%] | 27.37% [25.82%, 28.85%] | 16.63% [15.77%, 17.54%] |
| sess | rule 1 with skip, hourly batch | 4.91% [4.26%, 5.60%] | 4.27% [3.66%, 4.93%] | 3.46% [2.91%, 4.02%] | 26.75% [25.23%, 28.23%] | 18.75% [17.89%, 19.65%] |
| sess | rules 1 and 2 (partial ratio 1.0), hourly batch | 4.89% [4.20%, 5.57%] | 4.27% [3.66%, 4.88%] | 3.48% [2.92%, 4.06%] | 26.67% [25.15%, 28.09%] | 18.59% [17.70%, 19.53%] |
| sessm | control: no mechanism, posting every 120 s | 10.62% [6.96%, 14.58%] | 10.94% [6.89%, 15.30%] | 11.65% [7.40%, 16.53%] | 8.04% [5.44%, 11.10%] | 5.48% [4.13%, 6.92%] |
| sessm | batch only (hourly batch, no rule 1) | no such cell | | | | |
| sessm | rule 1 with skip, hourly batch | 8.24% [4.09%, 12.91%] | 8.37% [4.17%, 13.63%] | 8.34% [3.85%, 13.75%] | 5.26% [2.83%, 8.57%] | 4.09% [3.03%, 5.26%] |
| sessm | rules 1 and 2 (partial ratio 1.0), hourly batch | no such cell | | | | |

## Volume, every cell (full run)

First-hop packets an hour per identity, over the run's horizon. In flight: mean counts at a time in the window.

| Cell | Real device, first-hop packets an hour | Decoy identity, first-hop packets an hour | Real in flight | Device's rule 1 decoys in flight | Decoy population in flight |
|---|---|---|---|---|---|
| `W0_control` | 9.25 | 9.24 | 0.997 | 0.000 | 99.50 |
| `W0_r1` | 10.17 | 10.17 | 2.484 | 0.248 | 273.37 |
| `W0_r12` | 20.33 | 20.35 | 2.484 | 0.248 | 273.37 |
| `low_control` | 1.54 | 1.54 | 0.166 | 0.000 | 16.57 |
| `low_r1` | 3.89 | 3.89 | 0.412 | 0.624 | 103.86 |
| `low_r1exact` | 3.89 | 3.89 | 0.166 | 0.253 | 41.84 |
| `low_r1noskip` | 4.54 | 4.54 | 0.412 | 0.807 | 122.08 |
| `low_r12` | 7.77 | 7.77 | 0.412 | 0.624 | 103.86 |
| `sess_control` | 9.20 | 9.25 | 0.990 | 0.000 | 99.55 |
| `sess_r1` | 10.39 | 10.60 | 2.480 | 0.309 | 284.56 |
| `sess_r12` | 20.77 | 21.20 | 2.480 | 0.309 | 284.56 |
| `W0_batch` | 9.23 | 9.24 | 2.484 | 0.000 | 248.50 |
| `low_batch` | 1.54 | 1.54 | 0.412 | 0.000 | 41.41 |
| `sess_batch` | 9.22 | 9.26 | 2.480 | 0.000 | 248.87 |
| `low_r1x3` | 9.43 | 9.43 | 0.412 | 2.122 | 253.48 |
| `sessm_control` | 9.36 | 9.24 | 1.008 | 0.000 | 99.43 |
| `sessm_r1` | 10.61 | 10.59 | 2.500 | 0.347 | 284.39 |

## Rows that moved beyond the dry-run ranges

Five of the 255 rows lie outside the ranges of `PREDICTIONS_E6.md`. All five are the fitted rate-aware observer. All five moved up. The dry run and the full run used the same fitted model files, so the move does not come from the models.

- `low_r1noskip`, fitted rate-aware, K = 1: 4.69% [3.93%, 5.56%]; dry 2.81%, range 1.61% to 4.00%
- `W0_batch`, fitted rate-aware, K = 10: 3.29% [2.32%, 4.47%]; dry 1.15%, range 0.02% to 2.28%
- `low_batch`, fitted rate-aware, K = 1: 5.88% [5.27%, 6.51%]; dry 4.30%, range 3.07% to 5.53%
- `low_r1x3`, fitted rate-aware, K = 1: 3.04% [2.00%, 4.25%]; dry 1.44%, range 0.18% to 2.70%
- `low_r1x3`, fitted rate-aware, K = 5: 4.29% [2.94%, 5.85%]; dry 1.77%, range 0.00% to 4.17%
