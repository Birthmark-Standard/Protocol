# Results for C4

C4 ran at commit `fe7d698` on the evaluation seed set, with 100 runs per cell, at R = 1 and 100. The window is C2's at R = 1 and 2 hours at R = 100. The tables are in `results/C4/`; `PREDICTIONS_C4.md` states each prediction, its basis and its failure rule.

The full run has no tracer row and no Registry Node row, as `PREDICTIONS_C4.md` records under "Changes before the run". Items 1, 2 and 3, and the parts of items 4, 5 and 6 that use the tracer, were not run. R = 300 was not run.

Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable. An unstable row is marked unstable and is not judged, as the stability rule states.

## Misses

1. **Passive observer under W1, W2 and W-mismatch (item 6), all six cells.**

   | Workload | Predicted R = 1 | Measured R = 1 | Predicted R = 100 | Measured R = 100 |
   |---|---|---|---|---|
   | W1 | 3.3% to 4.8% | 0.43% [0.28%, 0.61%] | 2.0% to 2.7% | 5.05% [4.34%, 5.76%] |
   | W2 | 4% to 8% | 11.04% [9.41%, 12.67%] | 2.0% to 2.8% | 6.78% [5.88%, 7.70%] |
   | W-mismatch | 5.5% to 9% | 28.97% [26.93%, 31.15%] | 2.2% to 2.9% | 10.53% [9.87%, 11.30%] |

2. **Chance under W-mismatch at R = 100 (item 6).** Predicted 0.55%, within 10%. Measured 0.61%, 11.6% above.
3. **K records at K = 3, R = 1, W0 (item 4).** Predicted 11.2% (6.7% to 17.9%). Measured 6.51% [5.76%, 7.24%].
4. **The smallest K above 50% at R = 1 (item 4).** Predicted K = 20. Measured K = 10: 51.44% [49.54%, 53.42%].
5. **The K-record curve under W1 and W2 keeps its shape (item 4).** At R = 1 it does not rise: W1 falls from 0.43% at K = 1 to 0.00% at K = 20, and W2 from 11.04% to 9.44%. At R = 100 it rises, from 5.05% to 6.94% (W1) and 6.78% to 9.40% (W2) at K = 5, against 2.47% to 8.36% under W0.
6. **Edit chains at a 100% same-source share equal the K-record attacker at K = L, at most 10% higher (item 5).**

   | L | Cell | Edit chain | K records, K = L |
   |---|---|---|---|
   | 2 | R = 1 | 9.86% [8.60%, 11.17%] | 5.31% [4.81%, 5.78%] |
   | 3 | R = 1 | 14.76% [12.67%, 16.94%] | 6.18% [5.52%, 6.89%] |
   | 2 | R = 100 | 4.82% [4.39%, 5.25%] | 2.93% [2.76%, 3.10%] |
   | 3 | R = 100 | 8.55% [7.15%, 10.01%] | 3.52% [3.27%, 3.78%] |

7. **The order W0 ≤ W-mismatch for every K at R = 1 (item 6).** Stated without a failure rule. At K = 20, W0 is 95.22% [93.95%, 96.38%] and W-mismatch 94.70% [93.44%, 95.87%]. The W0 row is unstable.

## Not testable from this run

- **The tracer and the Registry Node** (items 1, 2 and 3; in item 4, the K-record attacker on the tracer's posteriors and the device counts beside it; in item 5, L = 1 equal to the tracer; in item 6, the tracer's order). Not run.
- **The ceiling attacker at R = 300** (item 2a). Not run.
- **Equal to C2** (item 6, W0 observer) **and C2's R = 1 decisions** (item 7). The full run uses the fresh evaluation seed set, not C2's traffic. The C2 reproduction test needs C2's raw files, which were not on the machine that ran C4; it was skipped there. For reference, the W0 observer measures 4.67% [4.21%, 5.18%] at R = 1 and 2.47% [2.32%, 2.61%] at R = 100; C2 measured 4.77% and 2.33% (C2's R = 100 window is 1 hour).
- **K = 1 equal to the observer, decision by decision** (item 4). The tables give rates, not decisions. The rates are equal in every cell and workload: 4.67% and 2.47% under W0.

## Predicted against measured

### 2a. Ceiling attacker

Fails if a cell lies outside its range.

| Workload | Cell | Predicted | Measured | Result |
|---|---|---|---|---|
| W0 | R = 1 | 10.5% (10.0% to 11.0%) | 10.50% [10.04%, 10.92%] | Met |
| W0 | R = 100 | 5.3% (5.1% to 5.6%) | 5.43% [5.25%, 5.61%] | Met |
| W0 | R = 300 | 2.67% (2.55% to 2.80%) | | Not run |
| W1 | R = 1 | 10.5% (10.0% to 11.0%) | 10.53% [10.09%, 10.95%] | Met |
| W1 | R = 100 | 5.9% (5.5% to 6.3%) | 5.82% [5.64%, 6.00%] | Met |
| W2 | R = 1 | 12.0% (11.0% to 13.0%) | 11.78% [11.35%, 12.24%] | Met |
| W2 | R = 100 | 6.3% (5.7% to 6.9%) | 6.43% [6.21%, 6.66%] | Met |
| W-mismatch | R = 1 | 12.0% (11.0% to 13.0%) | 11.74% [11.34%, 12.16%] | Met |
| W-mismatch | R = 100 | 6.3% (5.7% to 6.9%) | 6.51% [6.31%, 6.71%] | Met |

### 4. K records, on the observer's posteriors

| K | Cell | Predicted | Measured | Result |
|---|---|---|---|---|
| 1 | R = 1 | Equal to the observer, decision by decision | 4.67%, the observer's rate | Not testable decision by decision |
| 2 | R = 1 | 7.9% (4.7% to 12.6%) | 5.23% [4.72%, 5.78%] | Met |
| 3 | R = 1 | 11.2% (6.7% to 17.9%) | 6.51% [5.76%, 7.24%] | Missed |
| 5 | R = 1 | 18.2% (10.9% to 29.1%) | 13.05% [11.92%, 14.21%] | Met |
| 10 | R = 1 | 36.7% (22% to 59%) | 51.44% [49.54%, 53.42%] | Met |
| 20 | R = 1 | 67.5% (40% to 100%) | 95.22% [93.95%, 96.38%] | Unstable (46 wrong decisions); inside |
| 1 | R = 100 | Equal to the observer | 2.47%, the observer's rate | Not testable decision by decision |
| 2 | R = 100 | 3.9% (2.3% to 6.2%) | 2.80% [2.61%, 2.99%] | Met |
| 3 | R = 100 | 5.6% (3.4% to 9.0%) | 3.60% [3.34%, 3.85%] | Met |
| 5 | R = 100 | 9.5% (5.7% to 15.2%) | 8.36% [7.77%, 9.00%] | Met |

| Statement | Measured | Result |
|---|---|---|
| At R = 1 the smallest tested K above 50% is 20 | K = 10 (51.44%) | Missed |
| At R = 100 no K up to 5 reaches 50% | 8.36% at K = 5 | Met |
| Under W1 and W2 the curve keeps its shape, from each workload's K = 1 rate | See the table below | Missed at R = 1 |

| Workload | Cell | K = 1 | K = 2 | K = 3 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|---|---|---|
| W0 | R = 1 | 4.67% | 5.23% | 6.51% | 13.05% | 51.44% | 95.22% (unstable) |
| W1 | R = 1 | 0.43% | 0.38% (unstable) | 0.33% (unstable) | 0.15% (unstable) | 0.05% (unstable) | 0.00% (unstable) |
| W2 | R = 1 | 11.04% | 11.09% | 10.63% | 10.57% | 10.07% | 9.44% |
| W-mismatch | R = 1 | 28.97% | 29.63% | 30.72% | 37.12% | 62.72% | 94.70% |
| W0 | R = 100 | 2.47% | 2.80% | 3.60% | 8.36% | | |
| W1 | R = 100 | 5.05% | 5.47% | 5.94% | 6.94% | 11.60% | 25.78% |
| W2 | R = 100 | 6.78% | 7.32% | 8.04% | 9.40% | 14.82% | 34.00% |
| W-mismatch | R = 100 | 10.53% | 11.37% | 12.54% | 15.03% | | |

### 5. Edit chains, on the observer's posteriors

| Statement | Measured | Result |
|---|---|---|
| At 100%, a chain of L records equals the K-record attacker at K = L within its interval, at most 10% higher | L = 2 and 3 at both cells are 1.6 to 2.4 times the K-record rate (see the misses). L = 4 has no K = 4 row. L = 5 at R = 1 (29.82%) is unstable; L = 4 at R = 100 is unstable | Missed |
| At 50%, lower than at 100% for every L of 2 or more | R = 1: 7.53% against 9.86% (L = 2), 8.54% against 14.76% (L = 3). R = 100: 3.60% against 4.82% (L = 2), 4.29% against 8.55% (L = 3). L = 4 and 5 unstable at 50% | Met |
| At 50%, about the K-record rate at K = 1 + (L − 1) / 2 | L = 3 against K = 2 at 50%: 8.54% against 5.01% (R = 1), 4.29% against 3.09% (R = 100) | No range given; not judged |
| At L = 1 both shares equal the tracer | | Not testable |

The rows by length:

| Share | Cell | L = 1 | L = 2 | L = 3 | L = 4 | L = 5 |
|---|---|---|---|---|---|---|
| 100% | R = 1 | 4.52% | 9.86% | 14.76% | 25.08% | 29.82% (unstable) |
| 50% | R = 1 | 4.87% | 7.53% | 8.54% | 10.27% (unstable) | 14.29% (unstable) |
| 100% | R = 100 | 2.50% | 4.82% | 8.55% | 7.69% (unstable) | |
| 50% | R = 100 | 2.64% | 3.60% | 4.29% | 0.00% (unstable) | |

### 6. Workloads

Fails if a chance differs by more than 10%, a rate lies outside its range, or a count in flight is off by more than 3%.

| Workload | Chance, R = 1 | Observer, R = 1 | Chance, R = 100 | Observer, R = 100 | Result |
|---|---|---|---|---|---|
| W0 | 1.11% → 1.11% | Equal to C2 | 0.55% → 0.55% | Equal to C2 | Chance met; observer not testable |
| W1 | 1.36% → 1.37% | 3.3% to 4.8% → 0.43% | 0.68% → 0.68% | 2.0% to 2.7% → 5.05% | Chance met; observer missed |
| W2 | 1.39% → 1.40% | 4% to 8% → 11.04% | 0.68% → 0.70% | 2.0% to 2.8% → 6.78% | Chance met; observer missed |
| W-mismatch | 1.11% → 1.11% | 5.5% to 9% → 28.97% | 0.55% → 0.61% | 2.2% to 2.9% → 10.53% | Chance missed at R = 100; observer missed |

Each cell reads predicted → measured.

**Counts in flight within 3% of their targets.** Met. Largest gaps: real −1.61% (W2 and W-mismatch, R = 1), decoys −0.93% (chains at 50%, R = 100).

**The K-record attacker keeps the order W0 ≤ W-mismatch for every K at R = 1.** Missed at K = 20 by the point estimates (95.22% against 94.70%), where the W0 row is unstable. Met at K = 1 to 10.

### Rows above the bound shown beside them

The tables show the bound from the posting schedule, 10.50% at R = 1 and 5.33% at R = 100, beside every observer and ceiling row. These rows are above it:

| Row | Measured | Bound shown |
|---|---|---|
| Observer, W2, R = 1 | 11.04% | 10.50% |
| Observer, W-mismatch, R = 1 | 28.97% | 10.50% |
| Observer, W2, R = 100 | 6.78% | 5.33% |
| Observer, W-mismatch, R = 100 | 10.53% | 5.33% |
| Ceiling, W1, R = 1 and 100 | 10.53% and 5.82% | 10.50% and 5.33% |
| Ceiling, W2, R = 1 and 100 | 11.78% and 6.43% | 10.50% and 5.33% |
| Ceiling, W-mismatch, R = 1 and 100 | 11.74% and 6.51% | 10.50% and 5.33% |
| Ceiling, W0 and chains at 100%, R = 100 | 5.43% and 5.42% | 5.33% |

`PREDICTIONS_C4.md` gives the bound for W0, and item 2a gives each workload's ceiling.

### Reporting the bound

The K-record and edit-chain rows are marked not applicable, as the file states. Met.

## The run

| | |
|---|---|
| Code | commit `fe7d698` (`run_info.json`) |
| Seeds | the evaluation seed set (`eval_seed` in `sna/stronger.py`) |
| Job | `c4_obs`, 100 runs |
| Machine | Windows 11, Python 3.14.10, numpy 2.4.4, scipy 1.18.1, 22 worker processes, Python's UTF-8 mode on |
| Wall time | 1.5 minutes |

The console output is `results/C4/run_log.txt` and the installed packages are `results/C4/versions_before_run.txt`. The raw files are on the machine that made the run.
