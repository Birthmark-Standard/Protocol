# Results for E3

E3 tests observers that use more than timing. Workloads: W0 (every identity at the device rate), W1 (each identity's rate a lognormal multiple of the device rate), W2 (W1 with sessions for 20% of identities), W3 (a daily cycle for every identity) and W3mis (real devices W3, decoys W0), at R = 1 and 100. At R = 1 also W1mis and W2mis (the real device differs from the decoys) and `addr_share` 5 with unmatched decoys. Observers: the naive observer; the rate-aware observer with Poisson counts and with counts fitted per workload; the capture-aware observer; and the capture-distinct oracle (an upper bound). It uses the evaluation seed set and 400 runs per cell. It ran at commit `e181ccd` on 4 worker processes (Linux, Python 3.11.18, numpy 2.4.6, scipy 1.17.1) in 84.7 minutes, from scratch after a container restart ended the first attempt at about 850 of 5,200 runs. The tables are in `results/E3/`, the comparison with `PREDICTIONS_E3.md` in `results/E3/COMPARISON.md`. The causes below come from `examine_e.py`; its output is `results/examine_e.txt`.

Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable. Under address sharing rates are at the address level.

Of the 7 items, 1 held, 5 failed and 1 (the dropped record-mix arm) has nothing to judge.

## Misses

1. **W1 at R = 1 (items 1, 2 and 3).** Every observer except the Poisson rate-aware one is above its range at K = 1, 5 and 10. K = 1: naive 7.95% [4.87%, 11.27%] against 0.08% to 3.3%; fitted 10.28% against 0.12% to 2.2%; capture-aware 8.01% against 0.44% to 3.4%; oracle 8.14% against 0.23% to 3.7%. K = 10: naive 9.66% against 0.00% to 2.5%; oracle 16.74% against 1.79% to 13.1%. Leads: Poisson rate-aware at K = 1, −5.16 [−8.44, −1.78] against −1.7 to +5.1; fitted at K = 1, 5 and 10, +2.33, +2.41 and +1.65 against upper ends of +0.5, +0.6 and +1.3.
2. **W2 at R = 1 (item 2).** Slightly above: fitted 12.15% (K = 5) and 13.27% (K = 10) against 11.3% and 13.0%; capture-aware 18.81% (K = 10) against 18.6%.
3. **Rate-aware observers under W3, W3mis and W2mis at R = 1 (items 1 and 2).** Poisson: W3 4.25% [3.49%, 4.99%] against 0.19% to 3.2% (K = 1) and 12.33% against 3.5% to 12.2% (K = 5); W3mis 6.93% against 0.48% to 4.6% (K = 1), 12.87% against 0.24% to 9.1% (K = 5), 20.47% against 2.7% to 18.9% (K = 10); W2mis 0.59% against 0.00% to 0.14% (K = 1) and 2.23% against 0.20% to 2.2% (K = 5). Fitted, W3mis: 8.13% against 2.1% to 6.5% (K = 1) and 17.46% against 4.6% to 15.7% (K = 5).
4. **W3mis, fitted rate-aware leads (items 3 and 4).** K = 1: +0.02 [−0.88, +0.97] against −5.5 to −0.6; item 4 predicted a lead below zero. K = 5: −3.28 [−5.27, −1.12] against −15.2 to −4.2.
5. **`addr_share` 5, unmatched (items 1, 2 and 7).** Both rate-aware observers: 98.22% and 98.20% at K = 1, and 98.21% to 98.22% at K = 5 and 10, against 99.96% (K = 1), 99.8% (K = 5) and 99.6% (K = 10) to 100.0%. Naive at K = 5 and 10: 98.36% and 98.99% against 99.8% and 99.6% to 100.0%. Item 7 expected the rate-aware cells to be unstable for lack of wrong decisions; they have 139 to 1,434 wrong decisions.

## Causes of the misses

1. **W1 and W2 at R = 1: a few runs carry the rate (misses 1 and 2).** At R = 1 there is one real device, and under W1 it draws one rate multiplier per run. Its records per run range from 13 to 1,432 (median 134). The observer names it only when it is busy: in the third of runs with the fewest records (13 to 95) the naive rate is 0.00%, in the middle third 0.08%, in the top third (200 to 1,432) 11.68%. The top 10% of runs hold 96% of the right decisions. The rate counts records, so it is the busy runs' rate. The dry run's 40 runs reached 536 records at most and gave 1.69%. A random 40 of the full run's runs would differ from the rest this much with probability 0.22, so the dry value is an ordinary 40-run draw. The ranges took their width from the dry run's own interval, whose standard error was 0.59 points; resampled from the full run, a 40-run rate has a standard error of 4.96 points. The ranges were about 8 times too narrow. W2 (W1 with sessions) has the same cause. E5 uses the same W1 runs (`RESULTS_E5.md`).
2. **Rate-aware observers under W3, W3mis and W2mis (misses 3 and 4).** The rate-aware observers name the device in some runs and not others, and how often tracks the device's own record count (correlation +0.68 to +0.73 under W3 and W3mis). Under W3, 55% of runs have a right decision and the top 10% of runs hold 59% of them. The dry run's device counts were less spread (standard deviation 11.5 against 14.6). The permutation test of dry against full, with runs as units, gives p = 0.044 (W3, Poisson), 0.041 (W3mis, Poisson), 0.030 (W3mis, fitted) and 0.051 (W2mis, Poisson): an unlucky dry draw, not a difference in the code. The code that E3 runs is unchanged from the dry run's commit (`63a78d0`) to `e181ccd`, and the dry run and the full run use the same rate models (`rate_model` and `rate_fit_model` agree to the last digit). The dry run's interval again understated the spread (standard error 0.58 points against 1.26 for W3, Poisson). The naive observer, which does not depend on the count, moved little (W3mis 7.33% against 8.11%), so the fitted observer's lead over it under W3mis moved from −3.05 to +0.02.
3. **`addr_share` 5, unmatched (miss 5).** The same 7 runs as in E2 (`RESULTS_E2.md`): runs 37, 145, 176, 182, 196, 333 and 389 put the device alone on its address, where it looks like an unmatched decoy. The rate-aware observers name it in none of those runs' decisions and in every other run's decisions: without the 7 runs they give 100.00% (Poisson) and 99.99% (fitted) at K = 1 and 100.00% at K = 5 and 10, with 0 to 9 wrong decisions. Those 7 runs supply every wrong decision that made the cells stable.

## Each observer at K = 1

| Workload | Cell | Naive | Rate-aware, Poisson | Rate-aware, fitted | Capture-aware | Oracle | Chance |
|---|---|---|---|---|---|---|---|
| W0 | R = 1 | 4.67% | 4.58% | 4.34% | 4.74% | 4.78% | 1.11% |
| W0 | R = 100 | 2.49% | 2.49% | 2.44% | 2.53% | 2.58% | 0.55% |
| W1 | R = 1 | 7.95% | 2.79% | 10.28% | 8.01% | 8.14% | 1.36% |
| W1 | R = 100 | 4.85% | 4.80% | 4.44% | 4.82% | 4.91% | 0.68% |
| W2 | R = 1 | 11.61% | 3.18% | 11.80% | 11.66% | 11.74% | 1.39% |
| W2 | R = 100 | 7.06% | 6.79% | 5.83% | 7.07% | 7.10% | 0.69% |
| W3 | R = 1 | 4.70% | 4.25% | 4.21% | 4.76% | 4.86% | 1.12% |
| W3 | R = 100 | 4.04% | 4.03% | 4.02% | 4.16% | 4.23% | 0.83% |
| W3mis | R = 1 | 8.11% | 6.93% | 8.13% | 7.83% | 7.68% | 1.11% |
| W3mis | R = 100 | 0.53% | 5.83% | 5.84% | 0.62% | 0.66% | 0.66% |
| W1mis | R = 1 | 0.29% | 0.00% | 29.65% | 0.38% | 0.53% | 1.36% |
| W2mis | R = 1 | 11.25% | 0.59% | 34.14% | 11.25% | 11.33% | 1.40% |
| `addr_share` 5, unmatched | R = 1 | 76.48% | 98.22% | 98.20% | 72.19% | 67.90% | 1.15% |

Chance is the naive observer's. Intervals are in `results/E3/TABLES_E3.md`.

## Each observer's K-record attacker at R = 1

| Workload | K | Naive | Rate-aware, Poisson | Rate-aware, fitted | Capture-aware | Oracle |
|---|---|---|---|---|---|---|
| W0 | 5 | 13.15% | 12.33% | 11.75% | 30.00% | 32.21% |
| W0 | 10 | 51.32% | 45.23% | 41.08% | 87.47% | 89.47% |
| W1 | 5 | 8.28% | 16.58% | 10.69% | 10.69% | 12.05% |
| W1 | 10 | 9.66% | 21.46% | 11.31% | 14.12% | 16.74% |
| W2 | 5 | 11.70% | 16.94% | 12.15% | 14.32% | 15.30% |
| W2 | 10 | 12.79% | 21.90% | 13.27% | 18.81% | 21.62% |
| W3 | 5 | 17.38% | 12.33% | 15.35% | 28.74% | 30.38% |
| W3 | 10 | 42.01% | 24.60% | 35.76% | 69.72% | 72.70% |
| W3mis | 5 | 20.74% | 12.87% | 17.46% | 34.13% | 36.22% |
| W3mis | 10 | 60.61% | 20.47% | 35.72% | 88.98% | 90.60% |
| W1mis | 5 | 0.11% (unstable) | 0.00% (unstable) | 56.95% | 2.51% | 3.28% |
| W1mis | 10 | 0.01% (unstable) | 0.48% (unstable) | 75.14% | 1.86% | 3.17% |
| W2mis | 5 | 10.78% | 2.23% | 54.13% | 12.84% | 13.44% |
| W2mis | 10 | 10.37% | 19.92% | 75.67% | 15.99% | 17.84% |
| `addr_share` 5, unmatched | 5 | 98.36% | 98.21% | 98.21% | 86.37% | 84.28% |
| `addr_share` 5, unmatched | 10 | 98.99% | 98.22% | 98.22% | 99.56% (unstable) | 99.55% (unstable) |

- **Grouping records by capture.** The capture-aware observer, which counts each capture once and requires a group's K records to come from K distinct captures, gains the most when identities share one rate: at K = 10, 87.47% against the naive 51.32% (W0), 69.72% against 42.01% (W3) and 88.98% against 60.61% (W3mis). Under W1 and W2, where rates differ by identity, it gains 4.5 to 6.0 points at K = 10.
- **Rate-aware observers.** The fitted rate-aware observer names the device far more often when the real device differs from the decoys: 29.65% against 0.29% (W1mis, K = 1) and 75.67% against 10.37% (W2mis, K = 10). Under W3mis at R = 100 both rate-aware observers reach 5.8% while the naive observer is at 0.53%, below chance.
- **Unmatched decoys under sharing.** Outside the 7 runs with the device alone, the Poisson rate-aware observer names the device's shared address in every decision, and the fitted one misses 9 decisions at K = 1 and none at K = 5 and 10.

## Capture inference (item 5, held)

The capture-aware observer groups an address's packets into captures from the wire. In every cell the inferred captures match the true count within 2 (W0, R = 1: 8,265,535 against 8,265,533), and all but at most 4 have three packets. The share of inferred captures that are exactly one true capture is 60.2% (W0, R = 1; predicted 57% to 64%), 44.7% to 47.6% under W1 and W2, and 55.8% to 81.2% under W3 and W3mis.

## Not judged

- **The record-mix arm (item 6).** Dropped before the run, as the item states.
