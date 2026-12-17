# Results for E5

E5 tests how much the naive observer's timing model matters. The learning curve fits the model on 1, 3, 10 and 30 model runs against the full set. The misspecification ladder fits it on configurations with every hold's mean × 0.75 or 1.25 (rung 1), × 0.5 or 2 (rung 2), or as one gamma density with no per-hop structure (rung 3), against the exact model (rung 0). Workloads W0 and W1, at R = 1, the evaluation seed set and 400 runs per cell. It ran at commit `e181ccd` on 4 worker processes (Linux, Python 3.11.18, numpy 2.4.6, scipy 1.17.1) in 10.8 minutes. The tables are in `results/E5/`, the comparison with `PREDICTIONS_E5.md` in `results/E5/COMPARISON.md`. The causes below come from `examine_e.py`; its output is `results/examine_e.txt`.

Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable.

Of the 4 items, 2 held and 2 failed.

## Misses

1. **W1 (item 3).** All 21 cells of the item lie above their ranges. Under every model the rate is 7.4% to 7.9% at K = 1, 7.4% to 8.4% at K = 5 and 7.7% to 9.6% at K = 10, against upper ends of 1.55% to 4.1%. Example: the model fitted on 1 model run, 7.92% [4.77%, 11.02%] at K = 1 against 0.17% to 3.6%.
2. **Cells expected to be unstable (item 4).** W1 at K = 10 under rung 2 has 615 right decisions, against about 40 expected; it is stable.

## Causes of the misses

1. **W1 (misses 1 and 2).** The same cause as E3's W1 misses (`RESULTS_E3.md`): E5's W1 runs are E3's W1 runs (the full set's rate is 7.95% in both). At R = 1 the one real device draws one rate multiplier per run, and the observer names it only in the runs where it is busy: the top 10% of runs by the device's record count hold 96% of the right decisions. The dry run's 40 runs did not reach the busy tail (1.69% against 7.95%; a random 40 of the full run's runs differ this much with probability 0.22), and the ranges took their width from the dry run's own interval, about 8 times too narrow. The same busy runs give rung 2 its 615 right decisions at K = 10.

## The learning curve, W0 (item 1, held)

| Model | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| 1 model run | 4.66% | 13.09% | 49.53% |
| 3 model runs | 4.68% | 13.24% | 51.29% |
| 10 model runs | 4.70% | 13.32% | 51.91% |
| 30 model runs | 4.70% | 13.18% | 51.61% |
| Full set (94 runs) | 4.67% | 13.15% | 51.32% |

A model fitted on one model run (3,213 records) names the device as often as the full set: within 0.02 points at K = 1, 0.06 at K = 5 and 1.79 at K = 10.

## The misspecification ladder, W0 (item 2, held)

| Rung | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| 0: exact | 4.67% [4.45%, 4.89%] | 13.15% [12.66%, 13.62%] | 51.32% [50.25%, 52.44%] |
| 1: × 0.75 or 1.25 | 4.55% [4.33%, 4.79%] | 11.31% [10.86%, 11.78%] | 44.08% [43.04%, 45.17%] |
| 2: × 0.5 or 2 | 3.99% [3.75%, 4.23%] | 5.41% [5.05%, 5.76%] | 16.10% [15.35%, 16.96%] |
| 3: one gamma density | 4.69% [4.47%, 4.91%] | 13.96% [13.46%, 14.45%] | 52.89% [51.80%, 53.99%] |

- A model whose holds are off by a quarter loses 0.12 points at K = 1 and 7.2 points at K = 10. Off by half or double, it loses 0.7 points at K = 1 and 35.2 points at K = 10.
- One gamma density with no per-hop structure does as well as the exact model at every K (52.89% against 51.32% at K = 10).

## W1

| Model | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| Full set | 7.95% | 8.28% | 9.66% |
| 1 model run | 7.92% | 8.26% | 9.30% |
| Rung 2: × 0.5 or 2 | 7.44% | 7.41% | 7.68% |
| Rung 3: one gamma density | 7.94% | 8.37% | 9.63% |

Intervals are wide (about ±3 points at K = 1) for the reason given under the causes. Under W1 the model matters even less than under W0: rung 2 loses 0.5 points at K = 1 and 2.0 points at K = 10.
