# Results of G7T: the G7 numbers hold with better-trained attackers

## In short

- **All five predictions hold.** No limit fails.
- **Better training changed little.** Of the 212 rates that the predictions use, 32 for single records and 180 for linked records, no difference has a 95% interval that excludes zero. Of 30 further rates in the delay cells two do: one went down by 0.5 points and one up by 0.1.
- **One photo, 10 phones.** The highest rate is 12.1% [10.9, 13.3] without decoys and 1.3% [0.5, 2.3] with them. The paper says 11.8% and 1.2%.
- **Linked photos with the delay setting.** The highest rate is 4.8% [4.4, 5.3]. All 180 results are below 1 in 10. The paper says 4.9% and all 180.
- **Phones that miss over 10% of their bundles,** 50 linked records: 12.2%, 5.6% and 2.1% with 31, 103 and 308 phones. The paper says 14.1%, 5.9% and 2.1%.
- **Two statements in the paper need new words,** not only new numbers. With 10 phones one vantage is above chance, not two. With the delay setting one record is close to chance, not at chance. See "What changes in the paper".

**Recommendation.** Use the G7T numbers in the paper for these four cells. They rest on the better-trained attackers, and the claims stay the same.

## The run

- **Code and predictions.** Commit `dbec428`. `PREDICTIONS_G7T.md` was committed before the run, in `b2dfb78`. A note on Sam's approval was added just after the start, before any result was read.
- **Cells and runs.** 4 cells, 10 jobs, 1,660 runs. Only `timing=RELAY_TIMING` differs from G7: 80 model runs in place of 32 for the small crowds and 3 or 4 for the delay cells.
- **Same traffic.** The records, decisions, phones and waiting times equal those of G7 in every row. `compare_g7t.py` stops if the records, decisions or phones differ.
- **Not changed by the setting.** The registry lag of the observer of every link still rests on 3 model runs, and the captures behind missed bundles on 20, as in G7. Sam approved this before the run.
- **Machine.** A Linux cloud machine with 4 cores and 16 GB, Python 3.11.18, numpy 2.4.6, scipy 1.17.1. G7 ran on Sam's Windows machine.
- **Interruptions.** The machine stops a program after 2 hours. The run was stopped twice and resumed from its finished runs.
- **Memory.** A run with 308 phones first needed more memory than the machine has. The simulator now frees its buffers earlier. Its output is the same bit for bit.
- **Checks.** Every job has all its runs. The run log has no errors.
- **Files.** `results/G7T/tables/g.md` has the tables, `compare.md` every rate beside G7's, also for the activity groups, and `conf.txt` the confidence analysis.

**How to read a difference.** It is G7T minus G7, in points. Its 95% interval treats the two runs as independent, because the raw files of G7 are not in this repository. The runs share their traffic, so the interval is likely too wide. A small real change can hide in it.

## The predictions

`python judge_g7t.py results/G7T` prints every number behind this table. The items keep their G7 numbers.

| Item | Verdict | G7 | G7T |
|---|---|---|---|
| 1. Small crowds: every attacker is near a plain guess | Holds | 32 of 32, at most 1.18 times a guess | 32 of 32, at most 1.21 times a guess |
| 4. The delay setting keeps linked photos under the limit | Holds | 180 of 180, highest 4.9% [4.4, 5.5] | 180 of 180, highest 4.8% [4.4, 5.3] |
| 5. With 103 phones and more, also for the phones that miss the most | Holds | 8 of 8, at 1.4% to 6.0% | 8 of 8, at 1.2% to 5.6% |
| 6. It protects as well as on the old schedule | Holds | 12 of 12, every rate below G6's | 12 of 12, every rate below G6's |
| 8. The waiting times | Holds | 49 and 50 minutes, 12.8 to 14.5 hours | The same |

In item 6 the attackers of G6 keep their old training.

## The highest rates

| Number | Attacker | G7 | G7T | A plain guess |
|---|---|---|---|---|
| Single record, 10 phones, no decoys | Observer of every link | 11.8% [10.6, 13.0] | 12.1% [10.9, 13.3] | 10.0% |
| Single record, 10 phones, with decoys | C | 1.2% [0.5, 2.2] | 1.3% [0.5, 2.3] | 0.9% |
| Linked records, delay setting | Passive observer that knows the gaps, 31 phones offline 20% of the time, K = 50 | 4.9% [4.4, 5.5] | 4.8% [4.4, 5.3] | 3.2% |

**Below 1 in 10:** all 180 linked results, with their whole intervals. The same holds in G7.

## Phones that miss over 10% of their bundles

50 linked records, delay setting on, percent. The paper uses the passive observer that knows the gaps, with phones offline 5% of the time.

| Offline | Phones | Attacker | G7 | G7T | Difference |
|---|---|---|---|---|---|
| 5% | 31 | Passive observer that knows the gaps | 14.1 [12.2, 16.1] | 12.2 [10.2, 14.2] | -1.9 [-4.7, +0.9] |
| 5% | 31 | Validator that knows the gaps | 13.5 [11.5, 15.6] | 12.5 [10.5, 14.5] | -1.0 [-3.9, +1.8] |
| 5% | 103 | Passive observer that knows the gaps | 5.9 [5.3, 6.6] | 5.6 [5.0, 6.3] | -0.3 [-1.2, +0.6] |
| 5% | 103 | Validator that knows the gaps | 5.6 [4.9, 6.3] | 5.0 [4.3, 5.8] | -0.6 [-1.6, +0.4] |
| 5% | 308 | Passive observer that knows the gaps | 2.1 [1.7, 2.6] | 2.1 [1.7, 2.5] | +0.0 [-0.7, +0.6] |
| 5% | 308 | Validator that knows the gaps | 2.0 [1.6, 2.3] | 1.7 [1.3, 2.1] | -0.3 [-0.8, +0.3] |
| 20% | 31 | Passive observer that knows the gaps | 7.5 [6.7, 8.4] | 7.4 [6.7, 8.1] | -0.1 [-1.2, +1.0] |
| 20% | 31 | Validator that knows the gaps | 7.5 [6.7, 8.2] | 7.0 [6.3, 7.8] | -0.5 [-1.5, +0.6] |
| 20% | 103 | Passive observer that knows the gaps | 3.3 [3.0, 3.6] | 3.1 [2.8, 3.4] | -0.2 [-0.6, +0.2] |
| 20% | 103 | Validator that knows the gaps | 3.2 [2.9, 3.5] | 3.0 [2.8, 3.3] | -0.1 [-0.5, +0.3] |
| 20% | 308 | Passive observer that knows the gaps | 1.3 [1.1, 1.6] | 1.2 [1.0, 1.4] | -0.1 [-0.4, +0.2] |
| 20% | 308 | Validator that knows the gaps | 1.4 [1.2, 1.6] | 1.3 [1.1, 1.5] | -0.1 [-0.4, +0.1] |

With 31 phones offline 5% of the time the group is still above 1 in 10, as in G7. It had no prediction, there or here.

**What this rate means.** It is the share of the group's own records that the attacker names correctly. It does not say how sure the attacker is. Two checks on the 31 phones show the difference:

- **The attacker often names this group whoever took the photos.** With 50 linked records it names one of these phones 58% of the time when the photos are theirs, and 50% of the time when they are not.
- **When it names one of them, it is right 3.6% of the time.** A plain guess is right 3.2% of the time.

So the high rate comes mostly from the attacker's habit of naming these phones. With one record the habit is stronger: the group is at 18.3% (17.2% in G7), and a guess that names one of them is right 3.7% of the time. The source is `check_named_g7t.py`, with its output in `results/G7T/check_named.txt`. It was not in the plan of G7T, has no prediction, and covers 31 phones offline 5% of the time only.

## Every other number of Appendix B that rests on these cells

**B.2, records scored.** 80,918 with 10 devices and 79,574 with 31. The same.

**B.3, small crowds.**

| Number | G7 | G7T |
|---|---|---|
| 31 devices, range over the eight vantages. Chance is 3.23% | 2.99% to 3.19% | 3.23% to 3.49% |
| 10 devices, observer of every link. Chance is 10% | 11.78% [10.60, 13.04] | 12.13% [10.90, 13.33] |
| 10 devices, content channel server | 10.71% [10.11, 11.39] | 10.29% [9.67, 11.00] |
| Vantages above chance with 10 devices | 2 of 8 | 1 of 8, the observer of every link |
| Vantages above chance with 31 devices | 0 of 8 | 0 of 8 |

"Above chance" means that the whole interval lies above it.

**B.4, confidence.**

| Number | G7 | G7T |
|---|---|---|
| Vantages with a group right more than half the time, 10 and 31 devices | 0 of 8 and 0 of 8 | 0 of 8 and 0 of 8 |
| ROC area with 10 devices, over the vantages | 0.50 to 0.57 | 0.50 to 0.54 |
| The highest of them | Observer of every link | Observer of every link |
| ROC area with 31 devices. The paper does not give it | 0.48 to 0.50 | 0.50 to 0.52 |
| 10 devices, content channel server: guesses with a stated confidence of 0.2 or more | 33,162 | 2,637 |
| Its highest confidence | 0.96 | 0.97 |
| How often those guesses are right | 10.7% | 10.8% |

The better-trained content channel server states a high confidence far less often. High confidence still carries no information.

**B.5, Table B.4.** The passive observer that knows the gaps, delay setting on, phones offline 5% of the time, percent.

| K | 31 devices, G7 | 31 devices, G7T | 103 devices, G7 | 103 devices, G7T | 308 devices, G7 | 308 devices, G7T |
|---|---|---|---|---|---|---|
| 1 | 3.4 | 3.6 | 1.0 | 1.0 | 0.4 | 0.4 |
| 5 | 3.5 | 3.6 | 1.2 | 1.2 | 0.3 | 0.3 |
| 10 | 3.8 | 3.5 | 1.2 | 1.2 | 0.4 | 0.4 |
| 20 | 3.7 | 3.6 | 1.4 | 1.3 | 0.5 | 0.4 |
| 50 | 3.9 [3.5, 4.3] | 3.6 [3.2, 4.0] | 1.4 [1.3, 1.6] | 1.4 [1.2, 1.5] | 0.4 [0.4, 0.5] | 0.4 [0.4, 0.5] |

The columns without the delay setting come from other cells and were not run again.

**B.5, one record with the delay setting.** The paper says that it is at chance. The passive observer that knows the gaps, K = 1, percent:

| Offline | Devices | Chance | G7 | G7T |
|---|---|---|---|---|
| 5% | 31 | 3.2 | 3.4 [3.1, 3.8] | 3.6 [3.3, 4.0] |
| 5% | 103 | 1.0 | 1.0 [0.9, 1.1] | 1.0 [0.9, 1.1] |
| 5% | 308 | 0.3 | 0.4 [0.3, 0.4] | 0.4 [0.3, 0.4] |
| 20% | 31 | 3.2 | 3.5 [3.2, 3.9] | 3.7 [3.4, 4.1] |
| 20% | 103 | 1.0 | 1.1 [1.0, 1.2] | 1.1 [1.0, 1.3] |
| 20% | 308 | 0.3 | 0.4 [0.4, 0.5] | 0.4 [0.3, 0.5] |

The paper refers to the rows with devices offline 5% of the time. With 31 devices the new interval lies above chance there, and the rate is 0.4 points above it. Over all five attackers and six settings, 7 of 30 intervals lie above chance in G7T, and 6 of 30 did in G7. The highest rate is 1.25 times chance. "Close to chance" fits both runs.

This table counts every device the same. The cells also score every record alone, where busy devices count more. There the same attacker is at 2.63% [2.31, 2.98] with 31 devices, which is below chance. All 30 of these rates are at the end of this file.

**B.5, the group that missed over 10% of its bundles.** It has 16% of all devices, as before. "Only the smallest crowd is above 1 in 10" still holds. So does the statement that these devices carry most of the risk.

**B.7, waiting times.** 49 minutes with 10 devices, and 12.8 to 14.5 hours with the delay setting. The same.

## What changes in the paper

`PAPER_DRAFT_G.md` and `ANALYSIS_G.md` are not edited. These are the places that G7T touches.

| Place | Now | With G7T |
|---|---|---|
| B.3, small crowds | 2.99% to 3.19% | 3.23% to 3.49% |
| B.3, small crowds | **Two vantages are above chance** by a small margin. The observer of every link at 11.78% [10.60, 13.04], the content channel server at 10.71% [10.11, 11.39] | **One vantage is above chance** by a small margin. The observer of every link at 12.13% [10.90, 13.33] |
| B.4, ROC area with 10 devices | 0.50 to 0.57 | 0.50 to 0.54 |
| B.4, high confidence | 33,162 guesses, up to 0.96, right on 10.7% | 2,637 guesses, up to 0.97, right on 10.8% |
| B.5, the highest linked rate | 4.9% [4.4, 5.5] | 4.8% [4.4, 5.3] |
| B.5, Table B.4 | The three delay columns | The G7T columns above |
| B.5, one record | With the delay setting it is **at chance** | With the delay setting it is **close to chance**: 3.6%, 1.0% and 0.4%, against 3.2%, 1.0% and 0.3% |
| B.5, uneven risk | 14.1% [12.2, 16.1], 5.9% [5.3, 6.6], 2.1% [1.7, 2.6] | 12.2% [10.2, 14.2], 5.6% [5.0, 6.3], 2.1% [1.7, 2.5] |
| Highest rate with 10 devices | 11.8% and 1.2% | 12.1% and 1.3% |
| B.2, training | Not stated | The attackers of these cells use 80 model runs. The others keep theirs |

The statements that need new words are in bold.

**One sentence worth adding to B.5,** after the uneven risk: with 31 devices, when the attacker names one of these devices it is right 3.6% of the time, against 3.2% by chance. It shows that the high rate is not a guess an attacker can act on.

## Every single-record result

All phones, percent, with 95% intervals. The difference is in points.

### Without decoys, 10 phones (`G7T_small`, R = 10)

A plain guess is 10.00%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 10.67 [9.60, 11.84] | 10.55 [9.49, 11.73] | -0.12 [-1.70, +1.47] |
| Observer of every link | 1 | 11.78 [10.60, 13.04] | 12.13 [10.90, 13.33] | +0.36 [-1.41, +2.04] |
| Content channel server | 1 | 10.71 [10.11, 11.39] | 10.29 [9.67, 11.00] | -0.43 [-1.35, +0.51] |
| First relay | 1 | 10.66 [9.53, 11.85] | 10.54 [9.47, 11.64] | -0.13 [-1.72, +1.46] |
| C | 1 | 10.75 [9.64, 11.87] | 10.47 [9.44, 11.47] | -0.27 [-1.80, +1.21] |
| Gatekeeper | 1 | 10.53 [9.50, 11.59] | 10.37 [9.38, 11.35] | -0.17 [-1.61, +1.27] |
| One node, every role | 1 | 10.74 [9.72, 11.75] | 10.45 [9.53, 11.44] | -0.29 [-1.66, +1.13] |
| Validator | 1 | 9.81 [9.50, 10.13] | 9.86 [9.55, 10.18] | +0.05 [-0.39, +0.50] |

### Without decoys, 31 phones (`G7T_small`, R = 30)

A plain guess is 3.23%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 2.99 [2.59, 3.47] | 3.42 [3.02, 3.86] | +0.43 [-0.20, +1.03] |
| Observer of every link | 1 | 2.99 [2.60, 3.47] | 3.41 [3.00, 3.84] | +0.42 [-0.21, +1.00] |
| Content channel server | 1 | 3.19 [3.01, 3.38] | 3.32 [3.12, 3.53] | +0.13 [-0.15, +0.41] |
| First relay | 1 | 2.99 [2.59, 3.47] | 3.43 [3.05, 3.87] | +0.44 [-0.17, +1.03] |
| C | 1 | 3.11 [2.75, 3.52] | 3.41 [3.06, 3.82] | +0.30 [-0.24, +0.84] |
| Gatekeeper | 1 | 3.08 [2.74, 3.47] | 3.49 [3.13, 3.90] | +0.41 [-0.12, +0.94] |
| One node, every role | 1 | 3.11 [2.77, 3.52] | 3.42 [3.10, 3.78] | +0.31 [-0.21, +0.81] |
| Validator | 1 | 3.10 [2.92, 3.29] | 3.23 [3.06, 3.40] | +0.12 [-0.13, +0.38] |

### With decoys, 10 phones (`G7T_small_decoys`, R = 10)

A plain guess is 0.91%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 1.14 [0.44, 2.18] | 1.25 [0.49, 2.25] | +0.11 [-1.18, +1.33] |
| Observer of every link | 1 | 1.13 [0.44, 2.18] | 1.19 [0.37, 2.13] | +0.06 [-1.27, +1.23] |
| Content channel server | 1 | 0.93 [0.66, 1.30] | 1.03 [0.74, 1.41] | +0.10 [-0.37, +0.56] |
| First relay | 1 | 1.17 [0.45, 2.15] | 1.28 [0.51, 2.28] | +0.11 [-1.14, +1.34] |
| C | 1 | 1.21 [0.50, 2.23] | 1.29 [0.50, 2.29] | +0.07 [-1.21, +1.31] |
| Gatekeeper | 1 | 0.90 [0.52, 1.38] | 1.24 [0.55, 2.13] | +0.34 [-0.50, +1.30] |
| One node, every role | 1 | 1.17 [0.59, 2.11] | 1.25 [0.55, 2.20] | +0.08 [-1.09, +1.19] |
| Validator | 1 | 0.77 [0.62, 0.93] | 0.85 [0.71, 0.99] | +0.08 [-0.13, +0.29] |

### With decoys, 31 phones (`G7T_small_decoys`, R = 30)

A plain guess is 0.75%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 0.64 [0.36, 0.98] | 0.68 [0.44, 0.95] | +0.04 [-0.37, +0.43] |
| Observer of every link | 1 | 0.66 [0.38, 0.99] | 0.70 [0.48, 0.96] | +0.04 [-0.36, +0.42] |
| Content channel server | 1 | 0.63 [0.53, 0.73] | 0.71 [0.61, 0.82] | +0.08 [-0.07, +0.22] |
| First relay | 1 | 0.64 [0.37, 0.97] | 0.64 [0.42, 0.88] | +0.01 [-0.39, +0.37] |
| C | 1 | 0.62 [0.40, 0.88] | 0.68 [0.49, 0.89] | +0.05 [-0.26, +0.36] |
| Gatekeeper | 1 | 0.64 [0.45, 0.85] | 0.73 [0.51, 0.98] | +0.09 [-0.22, +0.40] |
| One node, every role | 1 | 0.62 [0.43, 0.82] | 0.70 [0.51, 0.90] | +0.07 [-0.20, +0.35] |
| Validator | 1 | 0.75 [0.61, 0.89] | 0.75 [0.60, 0.90] | +0.00 [-0.20, +0.21] |

## Every linked result with the delay setting

All phones, percent, with 95% intervals. The difference is in points. K = 1 is one record from each phone, drawn three times.

### 31 phones, offline 5% of the time (`G7T_delay_off5_7d`, R = 30)

A plain guess is 3.23%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 3.42 [3.13, 3.71] | 3.40 [3.12, 3.68] | -0.02 [-0.42, +0.38] |
| Passive observer | 2 | 3.25 [2.95, 3.56] | 3.35 [3.03, 3.68] | +0.11 [-0.34, +0.55] |
| Passive observer | 5 | 3.30 [2.95, 3.67] | 3.30 [2.97, 3.66] | +0.00 [-0.49, +0.50] |
| Passive observer | 10 | 3.55 [3.16, 3.94] | 3.43 [3.05, 3.80] | -0.12 [-0.66, +0.41] |
| Passive observer | 20 | 3.37 [3.00, 3.78] | 3.36 [3.02, 3.71] | -0.01 [-0.54, +0.50] |
| Passive observer | 50 | 3.55 [3.24, 3.87] | 3.61 [3.30, 3.94] | +0.05 [-0.39, +0.51] |
| Passive observer that knows the gaps | 1 | 3.44 [3.11, 3.76] | 3.65 [3.34, 3.96] | +0.20 [-0.24, +0.66] |
| Passive observer that knows the gaps | 2 | 3.56 [3.22, 3.88] | 3.55 [3.20, 3.89] | -0.01 [-0.48, +0.48] |
| Passive observer that knows the gaps | 5 | 3.49 [3.20, 3.80] | 3.61 [3.24, 4.00] | +0.12 [-0.36, +0.60] |
| Passive observer that knows the gaps | 10 | 3.76 [3.39, 4.14] | 3.45 [3.08, 3.83] | -0.31 [-0.84, +0.22] |
| Passive observer that knows the gaps | 20 | 3.68 [3.39, 4.00] | 3.57 [3.24, 3.93] | -0.11 [-0.57, +0.35] |
| Passive observer that knows the gaps | 50 | 3.92 [3.50, 4.33] | 3.61 [3.21, 4.03] | -0.31 [-0.88, +0.28] |
| Content channel server | 1 | 3.06 [2.76, 3.39] | 3.05 [2.75, 3.38] | -0.01 [-0.45, +0.43] |
| Content channel server | 2 | 3.44 [3.14, 3.77] | 3.47 [3.13, 3.83] | +0.03 [-0.45, +0.50] |
| Content channel server | 5 | 3.25 [2.94, 3.59] | 3.28 [2.99, 3.59] | +0.03 [-0.42, +0.47] |
| Content channel server | 10 | 3.48 [3.14, 3.83] | 3.25 [2.93, 3.59] | -0.24 [-0.71, +0.25] |
| Content channel server | 20 | 3.23 [2.90, 3.54] | 3.14 [2.81, 3.47] | -0.09 [-0.54, +0.38] |
| Content channel server | 50 | 3.62 [3.24, 3.99] | 3.31 [3.00, 3.64] | -0.31 [-0.80, +0.19] |
| Validator | 1 | 3.59 [3.28, 3.91] | 3.51 [3.20, 3.84] | -0.09 [-0.53, +0.37] |
| Validator | 2 | 3.57 [3.16, 3.97] | 3.45 [3.06, 3.87] | -0.12 [-0.67, +0.47] |
| Validator | 5 | 3.09 [2.77, 3.40] | 2.95 [2.62, 3.28] | -0.14 [-0.59, +0.32] |
| Validator | 10 | 3.51 [3.19, 3.82] | 3.29 [2.93, 3.66] | -0.22 [-0.70, +0.27] |
| Validator | 20 | 3.62 [3.30, 3.96] | 3.60 [3.25, 3.97] | -0.02 [-0.51, +0.46] |
| Validator | 50 | 3.61 [3.26, 3.99] | 3.55 [3.20, 3.90] | -0.05 [-0.58, +0.44] |
| Validator that knows the gaps | 1 | 3.46 [3.14, 3.80] | 3.54 [3.22, 3.86] | +0.08 [-0.39, +0.53] |
| Validator that knows the gaps | 2 | 3.52 [3.16, 3.87] | 3.53 [3.20, 3.86] | +0.01 [-0.47, +0.50] |
| Validator that knows the gaps | 5 | 3.33 [3.04, 3.62] | 3.42 [3.10, 3.73] | +0.09 [-0.35, +0.51] |
| Validator that knows the gaps | 10 | 3.68 [3.35, 4.03] | 3.62 [3.31, 3.94] | -0.05 [-0.52, +0.40] |
| Validator that knows the gaps | 20 | 3.63 [3.27, 4.02] | 3.54 [3.21, 3.93] | -0.09 [-0.60, +0.44] |
| Validator that knows the gaps | 50 | 4.06 [3.66, 4.45] | 3.75 [3.39, 4.11] | -0.31 [-0.84, +0.23] |

### 103 phones, offline 5% of the time (`G7T_delay_off5_7d`, R = 100)

A plain guess is 0.97%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 1.03 [0.93, 1.13] | 0.97 [0.87, 1.07] | -0.06 [-0.20, +0.08] |
| Passive observer | 2 | 1.02 [0.90, 1.14] | 1.02 [0.91, 1.13] | +0.01 [-0.16, +0.16] |
| Passive observer | 5 | 1.10 [0.98, 1.22] | 1.06 [0.94, 1.18] | -0.04 [-0.21, +0.13] |
| Passive observer | 10 | 1.11 [1.01, 1.22] | 1.05 [0.96, 1.15] | -0.06 [-0.20, +0.08] |
| Passive observer | 20 | 1.09 [0.98, 1.19] | 1.08 [0.98, 1.19] | -0.01 [-0.15, +0.14] |
| Passive observer | 50 | 1.07 [0.96, 1.18] | 0.97 [0.86, 1.08] | -0.10 [-0.25, +0.06] |
| Passive observer that knows the gaps | 1 | 0.99 [0.89, 1.08] | 1.00 [0.90, 1.11] | +0.01 [-0.13, +0.16] |
| Passive observer that knows the gaps | 2 | 1.10 [0.99, 1.21] | 1.07 [0.97, 1.17] | -0.03 [-0.18, +0.12] |
| Passive observer that knows the gaps | 5 | 1.21 [1.11, 1.32] | 1.16 [1.06, 1.27] | -0.05 [-0.20, +0.09] |
| Passive observer that knows the gaps | 10 | 1.17 [1.06, 1.28] | 1.17 [1.07, 1.27] | -0.01 [-0.15, +0.15] |
| Passive observer that knows the gaps | 20 | 1.44 [1.30, 1.57] | 1.30 [1.17, 1.44] | -0.13 [-0.32, +0.06] |
| Passive observer that knows the gaps | 50 | 1.44 [1.30, 1.59] | 1.36 [1.23, 1.49] | -0.08 [-0.28, +0.11] |
| Content channel server | 1 | 1.02 [0.93, 1.10] | 1.04 [0.94, 1.14] | +0.02 [-0.11, +0.16] |
| Content channel server | 2 | 0.91 [0.81, 1.01] | 0.83 [0.74, 0.93] | -0.08 [-0.22, +0.06] |
| Content channel server | 5 | 0.98 [0.87, 1.10] | 0.97 [0.86, 1.09] | -0.01 [-0.17, +0.15] |
| Content channel server | 10 | 1.05 [0.94, 1.16] | 1.04 [0.94, 1.14] | -0.01 [-0.15, +0.13] |
| Content channel server | 20 | 1.17 [1.07, 1.27] | 1.06 [0.95, 1.16] | -0.11 [-0.26, +0.03] |
| Content channel server | 50 | 1.15 [1.04, 1.26] | 1.09 [0.97, 1.21] | -0.06 [-0.22, +0.10] |
| Validator | 1 | 0.99 [0.89, 1.09] | 0.99 [0.89, 1.08] | -0.01 [-0.14, +0.13] |
| Validator | 2 | 0.97 [0.87, 1.07] | 0.94 [0.83, 1.04] | -0.04 [-0.18, +0.11] |
| Validator | 5 | 1.11 [1.00, 1.21] | 1.02 [0.91, 1.12] | -0.09 [-0.25, +0.06] |
| Validator | 10 | 1.03 [0.93, 1.14] | 0.93 [0.82, 1.04] | -0.10 [-0.26, +0.05] |
| Validator | 20 | 1.16 [1.05, 1.27] | 1.14 [1.02, 1.26] | -0.02 [-0.18, +0.14] |
| Validator | 50 | 1.09 [0.99, 1.19] | 1.08 [0.98, 1.17] | -0.02 [-0.15, +0.12] |
| Validator that knows the gaps | 1 | 1.15 [1.04, 1.26] | 1.12 [1.02, 1.22] | -0.03 [-0.18, +0.12] |
| Validator that knows the gaps | 2 | 1.14 [1.02, 1.26] | 1.14 [1.04, 1.24] | +0.00 [-0.16, +0.16] |
| Validator that knows the gaps | 5 | 1.20 [1.10, 1.31] | 1.15 [1.04, 1.25] | -0.06 [-0.21, +0.09] |
| Validator that knows the gaps | 10 | 1.28 [1.17, 1.38] | 1.17 [1.06, 1.28] | -0.10 [-0.26, +0.05] |
| Validator that knows the gaps | 20 | 1.27 [1.17, 1.39] | 1.15 [1.04, 1.25] | -0.13 [-0.28, +0.02] |
| Validator that knows the gaps | 50 | 1.41 [1.27, 1.55] | 1.24 [1.11, 1.38] | -0.17 [-0.36, +0.03] |

### 308 phones, offline 5% of the time (`G7T_delay_off5_7d`, R = 300)

A plain guess is 0.32%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 0.34 [0.26, 0.41] | 0.33 [0.26, 0.40] | +0.00 [-0.10, +0.10] |
| Passive observer | 2 | 0.31 [0.25, 0.38] | 0.27 [0.22, 0.33] | -0.04 [-0.12, +0.05] |
| Passive observer | 5 | 0.32 [0.26, 0.38] | 0.34 [0.27, 0.40] | +0.02 [-0.07, +0.11] |
| Passive observer | 10 | 0.40 [0.34, 0.46] | 0.43 [0.37, 0.50] | +0.03 [-0.05, +0.12] |
| Passive observer | 20 | 0.38 [0.31, 0.44] | 0.35 [0.28, 0.41] | -0.03 [-0.13, +0.06] |
| Passive observer | 50 | 0.39 [0.31, 0.49] | 0.37 [0.29, 0.46] | -0.02 [-0.14, +0.10] |
| Passive observer that knows the gaps | 1 | 0.36 [0.30, 0.42] | 0.38 [0.31, 0.44] | +0.01 [-0.07, +0.10] |
| Passive observer that knows the gaps | 2 | 0.30 [0.24, 0.36] | 0.29 [0.23, 0.35] | -0.01 [-0.10, +0.07] |
| Passive observer that knows the gaps | 5 | 0.31 [0.25, 0.39] | 0.27 [0.22, 0.34] | -0.04 [-0.13, +0.05] |
| Passive observer that knows the gaps | 10 | 0.44 [0.38, 0.51] | 0.38 [0.32, 0.45] | -0.06 [-0.15, +0.04] |
| Passive observer that knows the gaps | 20 | 0.49 [0.40, 0.59] | 0.44 [0.37, 0.51] | -0.05 [-0.18, +0.06] |
| Passive observer that knows the gaps | 50 | 0.44 [0.36, 0.53] | 0.42 [0.37, 0.48] | -0.02 [-0.12, +0.08] |
| Content channel server | 1 | 0.33 [0.27, 0.39] | 0.35 [0.30, 0.40] | +0.01 [-0.07, +0.09] |
| Content channel server | 2 | 0.34 [0.28, 0.41] | 0.36 [0.29, 0.42] | +0.01 [-0.08, +0.11] |
| Content channel server | 5 | 0.31 [0.25, 0.36] | 0.37 [0.31, 0.44] | +0.06 [-0.02, +0.15] |
| Content channel server | 10 | 0.36 [0.31, 0.41] | 0.33 [0.29, 0.38] | -0.03 [-0.09, +0.04] |
| Content channel server | 20 | 0.40 [0.32, 0.50] | 0.35 [0.29, 0.43] | -0.05 [-0.16, +0.06] |
| Content channel server | 50 | 0.35 [0.28, 0.42] | 0.36 [0.30, 0.42] | +0.01 [-0.08, +0.10] |
| Validator | 1 | 0.32 [0.26, 0.38] | 0.32 [0.26, 0.39] | +0.01 [-0.08, +0.10] |
| Validator | 2 | 0.33 [0.26, 0.40] | 0.37 [0.30, 0.45] | +0.04 [-0.07, +0.14] |
| Validator | 5 | 0.31 [0.24, 0.39] | 0.34 [0.26, 0.41] | +0.03 [-0.08, +0.13] |
| Validator | 10 | 0.28 [0.22, 0.34] | 0.31 [0.25, 0.39] | +0.03 [-0.06, +0.13] |
| Validator | 20 | 0.35 [0.27, 0.43] | 0.26 [0.21, 0.33] | -0.08 [-0.18, +0.02] |
| Validator | 50 | 0.34 [0.28, 0.41] | 0.36 [0.29, 0.43] | +0.01 [-0.08, +0.11] |
| Validator that knows the gaps | 1 | 0.30 [0.24, 0.35] | 0.32 [0.26, 0.38] | +0.02 [-0.06, +0.11] |
| Validator that knows the gaps | 2 | 0.38 [0.31, 0.44] | 0.35 [0.28, 0.41] | -0.03 [-0.12, +0.07] |
| Validator that knows the gaps | 5 | 0.40 [0.34, 0.46] | 0.38 [0.31, 0.45] | -0.02 [-0.11, +0.08] |
| Validator that knows the gaps | 10 | 0.45 [0.38, 0.52] | 0.46 [0.37, 0.54] | +0.00 [-0.11, +0.12] |
| Validator that knows the gaps | 20 | 0.52 [0.42, 0.62] | 0.46 [0.38, 0.55] | -0.05 [-0.18, +0.07] |
| Validator that knows the gaps | 50 | 0.43 [0.36, 0.51] | 0.35 [0.28, 0.42] | -0.08 [-0.19, +0.02] |

### 31 phones, offline 20% of the time (`G7T_delay_off20_7d`, R = 30)

A plain guess is 3.23%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 3.45 [3.11, 3.78] | 3.51 [3.17, 3.83] | +0.05 [-0.42, +0.53] |
| Passive observer | 2 | 3.73 [3.39, 4.09] | 3.73 [3.38, 4.11] | +0.00 [-0.50, +0.51] |
| Passive observer | 5 | 3.35 [2.97, 3.74] | 3.43 [3.02, 3.86] | +0.08 [-0.49, +0.65] |
| Passive observer | 10 | 3.78 [3.40, 4.18] | 3.90 [3.51, 4.35] | +0.13 [-0.44, +0.71] |
| Passive observer | 20 | 4.15 [3.68, 4.60] | 4.11 [3.64, 4.57] | -0.03 [-0.69, +0.62] |
| Passive observer | 50 | 3.98 [3.57, 4.40] | 3.81 [3.38, 4.24] | -0.18 [-0.77, +0.43] |
| Passive observer that knows the gaps | 1 | 3.54 [3.19, 3.86] | 3.73 [3.41, 4.05] | +0.19 [-0.26, +0.67] |
| Passive observer that knows the gaps | 2 | 3.18 [2.86, 3.49] | 3.37 [3.06, 3.69] | +0.18 [-0.25, +0.64] |
| Passive observer that knows the gaps | 5 | 4.12 [3.72, 4.52] | 3.92 [3.54, 4.31] | -0.19 [-0.75, +0.36] |
| Passive observer that knows the gaps | 10 | 3.86 [3.46, 4.26] | 3.72 [3.32, 4.10] | -0.14 [-0.70, +0.41] |
| Passive observer that knows the gaps | 20 | 4.49 [4.05, 4.94] | 4.19 [3.78, 4.64] | -0.30 [-0.91, +0.33] |
| Passive observer that knows the gaps | 50 | 4.94 [4.43, 5.46] | 4.83 [4.39, 5.27] | -0.11 [-0.79, +0.56] |
| Content channel server | 1 | 3.46 [3.13, 3.80] | 3.58 [3.24, 3.94] | +0.12 [-0.36, +0.61] |
| Content channel server | 2 | 3.52 [3.14, 3.87] | 3.49 [3.12, 3.86] | -0.02 [-0.54, +0.50] |
| Content channel server | 5 | 3.77 [3.35, 4.20] | 3.55 [3.13, 3.97] | -0.23 [-0.83, +0.37] |
| Content channel server | 10 | 3.52 [3.14, 3.92] | 3.38 [3.03, 3.74] | -0.14 [-0.67, +0.38] |
| Content channel server | 20 | 3.74 [3.31, 4.15] | 3.64 [3.23, 4.07] | -0.10 [-0.68, +0.51] |
| Content channel server | 50 | 4.01 [3.58, 4.48] | 3.84 [3.40, 4.31] | -0.18 [-0.82, +0.46] |
| Validator | 1 | 3.32 [3.04, 3.60] | 3.26 [2.98, 3.54] | -0.06 [-0.46, +0.33] |
| Validator | 2 | 3.26 [2.92, 3.59] | 3.22 [2.90, 3.55] | -0.04 [-0.50, +0.43] |
| Validator | 5 | 3.49 [3.18, 3.82] | 3.71 [3.35, 4.05] | +0.22 [-0.26, +0.68] |
| Validator | 10 | 3.59 [3.18, 4.00] | 3.62 [3.26, 4.00] | +0.03 [-0.52, +0.59] |
| Validator | 20 | 3.93 [3.56, 4.26] | 3.57 [3.24, 3.92] | -0.36 [-0.83, +0.15] |
| Validator | 50 | 3.87 [3.48, 4.27] | 3.98 [3.52, 4.44] | +0.11 [-0.49, +0.72] |
| Validator that knows the gaps | 1 | 3.44 [3.06, 3.82] | 3.26 [2.92, 3.60] | -0.18 [-0.69, +0.33] |
| Validator that knows the gaps | 2 | 3.44 [3.08, 3.78] | 3.47 [3.09, 3.85] | +0.03 [-0.49, +0.56] |
| Validator that knows the gaps | 5 | 3.66 [3.28, 4.05] | 3.65 [3.30, 4.00] | -0.01 [-0.54, +0.51] |
| Validator that knows the gaps | 10 | 4.19 [3.80, 4.64] | 4.08 [3.67, 4.49] | -0.12 [-0.72, +0.46] |
| Validator that knows the gaps | 20 | 4.37 [3.97, 4.77] | 4.19 [3.78, 4.61] | -0.18 [-0.75, +0.40] |
| Validator that knows the gaps | 50 | 4.91 [4.47, 5.37] | 4.62 [4.17, 5.12] | -0.30 [-0.93, +0.38] |

### 103 phones, offline 20% of the time (`G7T_delay_off20_7d`, R = 100)

A plain guess is 0.97%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 1.05 [0.95, 1.15] | 1.04 [0.95, 1.14] | -0.01 [-0.14, +0.13] |
| Passive observer | 2 | 1.14 [1.03, 1.25] | 1.08 [0.97, 1.18] | -0.06 [-0.21, +0.10] |
| Passive observer | 5 | 1.15 [1.06, 1.25] | 1.15 [1.04, 1.26] | -0.01 [-0.16, +0.14] |
| Passive observer | 10 | 1.29 [1.16, 1.42] | 1.22 [1.08, 1.35] | -0.07 [-0.26, +0.11] |
| Passive observer | 20 | 1.51 [1.38, 1.65] | 1.42 [1.29, 1.56] | -0.09 [-0.29, +0.10] |
| Passive observer | 50 | 1.50 [1.35, 1.66] | 1.52 [1.37, 1.68] | +0.02 [-0.20, +0.24] |
| Passive observer that knows the gaps | 1 | 1.12 [1.01, 1.22] | 1.15 [1.03, 1.26] | +0.03 [-0.12, +0.19] |
| Passive observer that knows the gaps | 2 | 1.06 [0.94, 1.19] | 1.03 [0.92, 1.14] | -0.03 [-0.20, +0.14] |
| Passive observer that knows the gaps | 5 | 1.29 [1.18, 1.41] | 1.24 [1.11, 1.36] | -0.06 [-0.23, +0.11] |
| Passive observer that knows the gaps | 10 | 1.47 [1.33, 1.62] | 1.39 [1.26, 1.53] | -0.08 [-0.27, +0.12] |
| Passive observer that knows the gaps | 20 | 1.63 [1.49, 1.77] | 1.62 [1.48, 1.76] | -0.01 [-0.21, +0.19] |
| Passive observer that knows the gaps | 50 | 1.99 [1.83, 2.16] | 1.89 [1.73, 2.05] | -0.10 [-0.33, +0.13] |
| Content channel server | 1 | 1.07 [0.98, 1.17] | 1.06 [0.96, 1.16] | -0.02 [-0.16, +0.12] |
| Content channel server | 2 | 1.23 [1.10, 1.35] | 1.18 [1.06, 1.30] | -0.05 [-0.22, +0.13] |
| Content channel server | 5 | 1.23 [1.12, 1.34] | 1.16 [1.05, 1.27] | -0.07 [-0.23, +0.09] |
| Content channel server | 10 | 1.37 [1.24, 1.50] | 1.27 [1.14, 1.40] | -0.10 [-0.28, +0.08] |
| Content channel server | 20 | 1.38 [1.24, 1.53] | 1.32 [1.18, 1.46] | -0.06 [-0.27, +0.14] |
| Content channel server | 50 | 1.55 [1.40, 1.70] | 1.45 [1.31, 1.59] | -0.10 [-0.30, +0.11] |
| Validator | 1 | 1.04 [0.94, 1.13] | 1.03 [0.94, 1.12] | -0.01 [-0.14, +0.12] |
| Validator | 2 | 1.20 [1.08, 1.32] | 1.21 [1.08, 1.33] | +0.01 [-0.17, +0.18] |
| Validator | 5 | 1.11 [1.00, 1.23] | 1.06 [0.95, 1.18] | -0.05 [-0.21, +0.12] |
| Validator | 10 | 1.34 [1.21, 1.48] | 1.29 [1.15, 1.43] | -0.06 [-0.25, +0.14] |
| Validator | 20 | 1.48 [1.34, 1.61] | 1.40 [1.26, 1.53] | -0.08 [-0.27, +0.11] |
| Validator | 50 | 1.61 [1.47, 1.75] | 1.55 [1.42, 1.69] | -0.06 [-0.25, +0.14] |
| Validator that knows the gaps | 1 | 1.15 [1.04, 1.26] | 1.21 [1.10, 1.33] | +0.07 [-0.09, +0.23] |
| Validator that knows the gaps | 2 | 1.12 [1.02, 1.24] | 1.11 [0.99, 1.22] | -0.02 [-0.18, +0.14] |
| Validator that knows the gaps | 5 | 1.29 [1.16, 1.43] | 1.29 [1.17, 1.42] | +0.00 [-0.19, +0.18] |
| Validator that knows the gaps | 10 | 1.65 [1.50, 1.81] | 1.59 [1.45, 1.74] | -0.06 [-0.28, +0.15] |
| Validator that knows the gaps | 20 | 1.68 [1.54, 1.81] | 1.56 [1.42, 1.71] | -0.11 [-0.31, +0.09] |
| Validator that knows the gaps | 50 | 1.94 [1.77, 2.11] | 1.86 [1.72, 2.03] | -0.07 [-0.30, +0.16] |

### 308 phones, offline 20% of the time (`G7T_delay_off20_7d`, R = 300)

A plain guess is 0.32%.

| Attacker | K | G7 | G7T | Difference |
|---|---|---|---|---|
| Passive observer | 1 | 0.38 [0.32, 0.43] | 0.35 [0.29, 0.41] | -0.03 [-0.10, +0.06] |
| Passive observer | 2 | 0.42 [0.34, 0.50] | 0.38 [0.29, 0.47] | -0.04 [-0.16, +0.08] |
| Passive observer | 5 | 0.36 [0.30, 0.44] | 0.36 [0.30, 0.43] | +0.00 [-0.10, +0.09] |
| Passive observer | 10 | 0.51 [0.44, 0.57] | 0.49 [0.42, 0.57] | -0.01 [-0.11, +0.09] |
| Passive observer | 20 | 0.57 [0.48, 0.66] | 0.55 [0.46, 0.64] | -0.01 [-0.15, +0.11] |
| Passive observer | 50 | 0.61 [0.50, 0.73] | 0.62 [0.52, 0.73] | +0.00 [-0.15, +0.16] |
| Passive observer that knows the gaps | 1 | 0.44 [0.37, 0.52] | 0.39 [0.33, 0.45] | -0.05 [-0.15, +0.05] |
| Passive observer that knows the gaps | 2 | 0.46 [0.38, 0.53] | 0.44 [0.37, 0.51] | -0.02 [-0.12, +0.08] |
| Passive observer that knows the gaps | 5 | 0.46 [0.37, 0.56] | 0.47 [0.38, 0.56] | +0.00 [-0.13, +0.14] |
| Passive observer that knows the gaps | 10 | 0.56 [0.47, 0.65] | 0.60 [0.49, 0.70] | +0.04 [-0.10, +0.17] |
| Passive observer that knows the gaps | 20 | 0.66 [0.57, 0.75] | 0.64 [0.56, 0.72] | -0.02 [-0.14, +0.09] |
| Passive observer that knows the gaps | 50 | 0.81 [0.69, 0.93] | 0.73 [0.61, 0.85] | -0.08 [-0.25, +0.09] |
| Content channel server | 1 | 0.34 [0.28, 0.39] | 0.33 [0.27, 0.39] | -0.01 [-0.09, +0.07] |
| Content channel server | 2 | 0.34 [0.28, 0.39] | 0.34 [0.28, 0.39] | +0.00 [-0.08, +0.08] |
| Content channel server | 5 | 0.40 [0.32, 0.47] | 0.48 [0.40, 0.56] | +0.08 [-0.02, +0.19] |
| Content channel server | 10 | 0.44 [0.36, 0.52] | 0.41 [0.35, 0.48] | -0.02 [-0.12, +0.08] |
| Content channel server | 20 | 0.54 [0.46, 0.63] | 0.55 [0.45, 0.64] | +0.01 [-0.12, +0.13] |
| Content channel server | 50 | 0.60 [0.50, 0.70] | 0.64 [0.53, 0.74] | +0.04 [-0.11, +0.18] |
| Validator | 1 | 0.37 [0.30, 0.43] | 0.35 [0.30, 0.40] | -0.02 [-0.10, +0.06] |
| Validator | 2 | 0.40 [0.30, 0.49] | 0.39 [0.30, 0.48] | -0.01 [-0.14, +0.13] |
| Validator | 5 | 0.51 [0.41, 0.60] | 0.52 [0.42, 0.64] | +0.02 [-0.12, +0.16] |
| Validator | 10 | 0.51 [0.43, 0.59] | 0.49 [0.42, 0.57] | -0.02 [-0.13, +0.09] |
| Validator | 20 | 0.56 [0.48, 0.65] | 0.57 [0.48, 0.67] | +0.00 [-0.12, +0.13] |
| Validator | 50 | 0.69 [0.59, 0.79] | 0.67 [0.58, 0.77] | -0.01 [-0.15, +0.12] |
| Validator that knows the gaps | 1 | 0.31 [0.25, 0.39] | 0.33 [0.27, 0.39] | +0.02 [-0.07, +0.10] |
| Validator that knows the gaps | 2 | 0.37 [0.31, 0.43] | 0.37 [0.31, 0.43] | +0.00 [-0.09, +0.09] |
| Validator that knows the gaps | 5 | 0.49 [0.43, 0.56] | 0.45 [0.39, 0.52] | -0.04 [-0.13, +0.05] |
| Validator that knows the gaps | 10 | 0.62 [0.54, 0.70] | 0.61 [0.53, 0.70] | -0.01 [-0.13, +0.11] |
| Validator that knows the gaps | 20 | 0.68 [0.57, 0.79] | 0.60 [0.51, 0.69] | -0.08 [-0.22, +0.06] |
| Validator that knows the gaps | 50 | 0.84 [0.74, 0.96] | 0.78 [0.69, 0.89] | -0.06 [-0.21, +0.09] |

## Every record of the delay cells, scored alone

All phones, percent, with 95% intervals. The difference is in points. Neither the paper nor a prediction uses these rates.

| Offline | Phones | Attacker | A plain guess | G7 | G7T | Difference |
|---|---|---|---|---|---|---|
| 5% | 31 | Passive observer | 3.23 | 3.17 [2.70, 3.62] | 2.64 [2.31, 2.99] | -0.53 [-1.09, +0.05] |
| 5% | 31 | Passive observer that knows the gaps | 3.23 | 3.03 [2.58, 3.48] | 2.63 [2.31, 2.98] | -0.39 [-0.96, +0.17] |
| 5% | 31 | Content channel server | 3.23 | 3.11 [2.74, 3.51] | 2.63 [2.37, 2.90] | -0.48 [-0.96, -0.02] |
| 5% | 31 | Validator | 3.23 | 3.14 [2.92, 3.37] | 3.13 [2.85, 3.45] | -0.01 [-0.37, +0.38] |
| 5% | 31 | Validator that knows the gaps | 3.23 | 3.17 [2.97, 3.37] | 3.18 [2.96, 3.41] | +0.01 [-0.29, +0.31] |
| 5% | 103 | Passive observer | 0.97 | 1.05 [0.85, 1.30] | 0.91 [0.78, 1.04] | -0.14 [-0.43, +0.10] |
| 5% | 103 | Passive observer that knows the gaps | 0.97 | 1.05 [0.84, 1.28] | 0.93 [0.81, 1.06] | -0.12 [-0.38, +0.13] |
| 5% | 103 | Content channel server | 0.97 | 1.01 [0.87, 1.20] | 0.93 [0.84, 1.03] | -0.08 [-0.29, +0.09] |
| 5% | 103 | Validator | 0.97 | 0.96 [0.90, 1.02] | 1.06 [0.98, 1.13] | +0.10 [+0.00, +0.19] |
| 5% | 103 | Validator that knows the gaps | 0.97 | 1.03 [0.97, 1.10] | 1.03 [0.96, 1.11] | +0.00 [-0.09, +0.11] |
| 5% | 308 | Passive observer | 0.32 | 0.36 [0.25, 0.50] | 0.40 [0.29, 0.51] | +0.04 [-0.13, +0.19] |
| 5% | 308 | Passive observer that knows the gaps | 0.32 | 0.36 [0.25, 0.48] | 0.40 [0.33, 0.49] | +0.04 [-0.10, +0.18] |
| 5% | 308 | Content channel server | 0.32 | 0.35 [0.25, 0.46] | 0.36 [0.30, 0.43] | +0.01 [-0.11, +0.13] |
| 5% | 308 | Validator | 0.32 | 0.35 [0.31, 0.40] | 0.36 [0.32, 0.41] | +0.01 [-0.06, +0.07] |
| 5% | 308 | Validator that knows the gaps | 0.32 | 0.36 [0.32, 0.41] | 0.37 [0.33, 0.41] | +0.01 [-0.05, +0.07] |
| 20% | 31 | Passive observer | 3.23 | 3.29 [2.79, 3.83] | 2.89 [2.51, 3.31] | -0.40 [-1.06, +0.25] |
| 20% | 31 | Passive observer that knows the gaps | 3.23 | 3.40 [3.03, 3.77] | 3.18 [2.89, 3.48] | -0.22 [-0.69, +0.26] |
| 20% | 31 | Content channel server | 3.23 | 3.29 [2.87, 3.76] | 2.86 [2.51, 3.29] | -0.42 [-1.01, +0.17] |
| 20% | 31 | Validator | 3.23 | 3.09 [2.84, 3.35] | 2.98 [2.71, 3.30] | -0.10 [-0.48, +0.30] |
| 20% | 31 | Validator that knows the gaps | 3.23 | 3.31 [3.02, 3.65] | 3.34 [3.05, 3.66] | +0.03 [-0.42, +0.46] |
| 20% | 103 | Passive observer | 0.97 | 0.98 [0.78, 1.21] | 1.02 [0.86, 1.21] | +0.04 [-0.24, +0.32] |
| 20% | 103 | Passive observer that knows the gaps | 0.97 | 0.99 [0.87, 1.11] | 1.08 [0.97, 1.20] | +0.10 [-0.07, +0.26] |
| 20% | 103 | Content channel server | 0.97 | 0.99 [0.83, 1.19] | 1.01 [0.89, 1.16] | +0.02 [-0.21, +0.24] |
| 20% | 103 | Validator | 0.97 | 1.00 [0.94, 1.07] | 1.01 [0.94, 1.10] | +0.01 [-0.09, +0.12] |
| 20% | 103 | Validator that knows the gaps | 0.97 | 1.12 [1.00, 1.25] | 1.12 [1.00, 1.24] | +0.00 [-0.18, +0.17] |
| 20% | 308 | Passive observer | 0.32 | 0.31 [0.24, 0.40] | 0.34 [0.27, 0.41] | +0.03 [-0.08, +0.13] |
| 20% | 308 | Passive observer that knows the gaps | 0.32 | 0.31 [0.25, 0.38] | 0.36 [0.29, 0.42] | +0.05 [-0.05, +0.14] |
| 20% | 308 | Content channel server | 0.32 | 0.31 [0.24, 0.39] | 0.35 [0.29, 0.41] | +0.04 [-0.06, +0.14] |
| 20% | 308 | Validator | 0.32 | 0.32 [0.28, 0.36] | 0.29 [0.26, 0.33] | -0.02 [-0.07, +0.03] |
| 20% | 308 | Validator that knows the gaps | 0.32 | 0.36 [0.30, 0.42] | 0.40 [0.34, 0.46] | +0.04 [-0.04, +0.12] |

Two differences exclude zero. With phones offline 5% of the time, the content channel server goes down by 0.48 points with 31 phones, and the validator goes up by 0.10 points with 103.
