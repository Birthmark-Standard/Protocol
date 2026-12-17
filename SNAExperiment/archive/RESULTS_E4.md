# Results for E4

E4 tests the K-record attacker when its group of K records is spread out (stride: every s-th record of the device, s = 1, 2, 5, 10) or impure (purity: a share of the group's records replaced by other identities' records from the same window, rounded to whole records). It uses the main configuration under W0 at R = 1 and at R = 100 with a 10-hour window, the evaluation seed set and 400 runs per cell. It ran at commit `e181ccd` on 4 worker processes (Linux, Python 3.11.18, numpy 2.4.6, scipy 1.17.1) in 14.7 minutes. The tables are in `results/E4/`, the comparison with `PREDICTIONS_E4.md` in `results/E4/COMPARISON.md`.

Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable.

All 4 items held. The three K = 20 cells at purity 1.0 with stride 2 to 10 have 3 to 12 wrong decisions and are unstable, as item 4 predicted.

## Stride at purity 1.0, R = 1 (item 1)

| Stride | Spacing | K = 3 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|---|
| 1 | 19 min | 6.43% | 13.15% | 51.32% | 95.96% |
| 2 | 39 min | 12.87% | 31.75% | 82.79% | 99.67% (unstable) |
| 5 | 97 min | 19.11% | 42.09% | 89.26% | 99.87% (unstable) |
| 10 | 194 min | 18.97% | 42.08% | 89.76% | 99.88% (unstable) |

Spreading the group out helps the attacker. Records 39 minutes apart are named at 2.4 times the rate of consecutive records at K = 5 (31.75% against 13.15%). Stride 10 gives the same rates as stride 5 (K = 5: 42.08% against 42.09%).

## Purity, R = 1 (item 2)

| Purity (actual) | Stride | K = 3 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|---|
| 1.0 | 1 | 6.43% | 13.15% | 51.32% | 95.96% |
| 0.8 (0.67, 0.80, 0.80, 0.80) | 1 | 5.03% | 10.26% | 27.24% | 51.13% |
| 0.5 (0.33, 0.60, 0.50, 0.50) | 1 | 2.80% | 6.84% | 9.03% | 15.35% |
| 1.0 | 5 | 19.11% | 42.09% | 89.26% | 99.87% (unstable) |
| 0.8 (0.67, 0.80, 0.80, 0.80) | 5 | 7.62% | 21.21% | 45.78% | 72.92% |
| 0.5 (0.33, 0.60, 0.50, 0.50) | 5 | 2.73% | 10.36% | 12.63% | 23.95% |

Actual purity is the share after rounding to whole records, at K = 3, 5, 10 and 20. One foreign record in five about halves the attacker's rate at K = 10 (27.24% against 51.32% at stride 1; 45.78% against 89.26% at stride 5). At purity 0.5 and K = 10 the rate is 6.1 times chance (stride 1) and 7.5 times chance (stride 5).

## R = 100, 10-hour window, K = 5 (item 3)

| Purity | Stride 1 | Stride 5 |
|---|---|---|
| 1.0 | 7.16% [7.05%, 7.27%] | 30.99% [30.71%, 31.28%] |
| 0.8 | 5.58% [5.48%, 5.67%] | 13.35% [13.16%, 13.54%] |

Chance is 0.72% (stride 1) and 0.89% (stride 5). At K = 1 the naive observer is at 4.67% [4.44%, 4.89%] at R = 1 and 2.52% [2.48%, 2.55%] at R = 100.

## Cause of the misses

None. Every item held.
