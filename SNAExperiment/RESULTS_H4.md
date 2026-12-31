# Results of H4: photos that an attacker already knows share a device

## In short

- **All 9 predictions hold.** They are the rates at K = 10, for three attackers and three crowds.
- **H4a, without the traffic schedule, K = 10.** The observer names the right device on 96.8%, 94.1% and 89.6% of its guesses with 30, 100 and 300 devices. The validator does so on 97.9%, 94.8% and 90.7%.
- **With the schedule, K = 10.** The same attackers are right on 11.0%, 5.3% and 2.6%, and 9.9%, 4.6% and 2.3%. The versions that also know which bundles each device missed are right on 22.5%, 15.1% and 9.7%, and 21.6%, 13.8% and 9.4%.
- **K = 50, the stress test.** Without the schedule both attackers are right on more than 99.9% of their guesses in every crowd. With it, the strongest of the four H2 rates compared here are 52.8%, 43.5% and 36.0%.
- **H4b, the stored log, K = 10.** The attacker is right on 3.69%, 0.96% and 0.35%. A plain guess is right on 3.33%, 1.00% and 0.33%.
- **The stored log is not exactly at a plain guess everywhere.** In 3 of its 18 rows the whole interval lies above a plain guess. The highest of the three is 1.22 times a plain guess.

K = 10 was chosen after the K = 50 results of H2 were seen. H4 was designed after H1 to H3 were known. The design is in `PREDICTIONS_H4.md`.

## The run

- **Code and predictions.** Commit `e6353bb`. `PREDICTIONS_H4.md` was committed and approved before the run, and has not changed.
- **Runs.** 6 jobs, 460 runs. All are complete, and none failed.
- **Machine.** A cloud machine with 4 processors, 3 workers, Python 3.11.18, numpy 2.4.6, scipy 1.17.1. 30 minutes. The models were already built in the trial, in about 1 minute.
- **The H2 rates.** They come from the same runs of `H2_off5_7d`. All their numbers of guesses and of right guesses equal those in `results/H/tables/h.json`. The intervals can differ from `RESULTS_H.md` in the last digit, because the resamples are different.
- **Pairs.** Each H4b run has exactly the captures and outages of its H2 partner. This was checked for every run. Each H4a run has the same seed as its H2 partner, and a test checks the outages and captures of a run.
- **Checks.** The rates, the ROC areas, the shares of the most confident guesses and the differences were counted a second time from the raw runs with separate code. They are equal. The intervals were not counted a second time.
- **Files.** `results/H4/tables/h4.json` has every number, and `h4.md` the tables. `h4_runs.json` has the guesses and the right ones of every run, so the differences can be computed again.

Brackets are 95% intervals, from resampling whole runs 2,000 times. All rates are in percent, and differences in percentage points. The interval of a difference resamples both arms on the same runs.

## The predictions

A prediction holds if the rate over all guesses lies in its range.

| Item | Devices | Predicted | Result | Verdict |
|---|---|---|---|---|
| 1. Observer without the schedule | 30 | 95% to 99% | 96.8 [96.4, 97.1] | Holds |
| 1. Observer without the schedule | 100 | 91% to 96% | 94.1 [93.8, 94.3] | Holds |
| 1. Observer without the schedule | 300 | 88% to 92% | 89.6 [89.2, 90.0] | Holds |
| 2. Validator without the schedule | 30 | 95% to 99% | 97.9 [97.6, 98.2] | Holds |
| 2. Validator without the schedule | 100 | 92% to 97% | 94.8 [94.4, 95.1] | Holds |
| 2. Validator without the schedule | 300 | 88% to 92% | 90.7 [90.3, 91.0] | Holds |
| 3. Stored log | 30 | 2.0% to 5.0% | 3.69 [3.37, 4.02] | Holds |
| 3. Stored log | 100 | 0.7% to 1.6% | 0.96 [0.84, 1.08] | Holds |
| 3. Stored log | 300 | 0.2% to 0.8% | 0.35 [0.29, 0.40] | Holds |

# H4a: without the schedule

## K = 10

| Devices | Attacker | Without the schedule | H2, same attacker | Difference | H2, knows the gaps | Difference |
|---|---|---|---|---|---|---|
| 30 | Observer | 96.8 [96.4, 97.1] | 11.0 [10.3, 11.6] | 85.8 [85.1, 86.5] | 22.5 [21.5, 23.5] | 74.3 [73.2, 75.3] |
| 30 | Validator | 97.9 [97.6, 98.2] | 9.9 [9.3, 10.5] | 88.0 [87.3, 88.6] | 21.6 [20.7, 22.5] | 76.3 [75.4, 77.2] |
| 100 | Observer | 94.1 [93.8, 94.3] | 5.3 [5.0, 5.5] | 88.8 [88.4, 89.1] | 15.1 [14.6, 15.6] | 79.0 [78.4, 79.5] |
| 100 | Validator | 94.8 [94.4, 95.1] | 4.6 [4.3, 4.8] | 90.2 [89.8, 90.6] | 13.8 [13.4, 14.3] | 80.9 [80.4, 81.5] |
| 300 | Observer | 89.6 [89.2, 90.0] | 2.6 [2.4, 2.8] | 87.0 [86.7, 87.4] | 9.7 [9.3, 10.1] | 79.9 [79.3, 80.4] |
| 300 | Validator | 90.7 [90.3, 91.0] | 2.3 [2.2, 2.5] | 88.3 [88.0, 88.7] | 9.4 [9.0, 9.8] | 81.3 [80.8, 81.7] |

## K = 50, the stress test

| Devices | Attacker | Without the schedule | H2, same attacker | Difference | H2, knows the gaps | Difference |
|---|---|---|---|---|---|---|
| 30 | Observer | 100.0 [100.0, 100.0] | 37.6 [36.2, 39.2] | 62.4 [60.8, 63.8] | 52.8 [51.2, 54.4] | 47.2 [45.6, 48.8] |
| 30 | Validator | 100.0 [100.0, 100.0] | 33.5 [32.0, 34.9] | 66.5 [65.1, 68.0] | 49.6 [48.0, 51.3] | 50.4 [48.7, 52.0] |
| 100 | Observer | 100.0 [100.0, 100.0] | 26.9 [26.1, 27.6] | 73.1 [72.3, 73.9] | 43.5 [42.5, 44.4] | 56.5 [55.6, 57.4] |
| 100 | Validator | 100.0 [100.0, 100.0] | 23.6 [22.9, 24.3] | 76.4 [75.7, 77.1] | 40.0 [39.2, 40.9] | 60.0 [59.1, 60.8] |
| 300 | Observer | 100.0 [100.0, 100.0] | 19.2 [18.3, 20.1] | 80.8 [79.9, 81.7] | 36.0 [35.0, 36.8] | 64.0 [63.2, 64.9] |
| 300 | Validator | 100.0 [100.0, 100.0] | 17.1 [16.5, 17.8] | 82.9 [82.1, 83.5] | 33.0 [32.2, 33.9] | 67.0 [66.1, 67.8] |

## What to know when reading this

- **The difference is that of two whole designs.** Arm "none" is the earlier way of sending. It has no bundles, no filler and no marks. It also publishes every 2 minutes instead of every 15, and its match window is 30 minutes instead of 2 hours. The difference is not the effect of the filler alone.
- **One photo.** At K = 1 the attackers without the schedule are right on 23.6% to 24.2%, 11.3% to 11.9% and 5.8% to 5.9%. `H3_none` had 22.5% to 23.0%, 11.1% to 11.3% and 5.7% to 5.8%, without outages, over 1 to 2.2 hours.
- **Confidence.** From K = 10 on, the most confident 10% of guesses are all right, in every crowd and for both attackers.
- **Lost captures.** 5 captures left a device and made no record, against 11.1 million records. H2 lost none. All five were run again. In each, a content channel server learned of the quorum 30.1 to 31.8 minutes after its packet arrived, just past the 30-minute match window.

# H4b: the stored log

## K = 10

| Devices | Stored log | A plain guess | H2, live validator | H2, live validator that knows the gaps |
|---|---|---|---|---|
| 30 | 3.69 [3.37, 4.02] | 3.33 | 9.9 [9.3, 10.5] | 21.6 [20.7, 22.5] |
| 100 | 0.96 [0.84, 1.08] | 1.00 | 4.6 [4.3, 4.8] | 13.8 [13.4, 14.3] |
| 300 | 0.35 [0.29, 0.40] | 0.33 | 2.3 [2.2, 2.5] | 9.4 [9.0, 9.8] |

## K = 50, the stress test

| Devices | Stored log | A plain guess | H2, live validator | H2, live validator that knows the gaps |
|---|---|---|---|---|
| 30 | 3.57 [3.15, 3.98] | 3.33 | 33.5 [32.0, 34.9] | 49.6 [48.0, 51.3] |
| 100 | 1.22 [1.09, 1.34] | 1.00 | 23.6 [22.9, 24.3] | 40.0 [39.2, 40.9] |
| 300 | 0.39 [0.34, 0.45] | 0.33 | 17.1 [16.5, 17.8] | 33.0 [32.2, 33.9] |

## What to know when reading this

- **Where it is above a plain guess.** The whole interval lies above it in three rows: 30 devices with K = 10, 3.69 [3.37, 4.02] against 3.33. 100 devices with K = 50, 1.22 [1.09, 1.34] against 1.00. 300 devices with K = 50, 0.39 [0.34, 0.45] against 0.33. In the other 15 rows the interval contains a plain guess.
- **Confidence.** The ROC area is between 0.47 and 0.55 in all 18 rows, where 0.5 is no separation. The rate over all guesses lies in the interval of the most confident 1%, 5% or 10% in 52 of 54 cases. In one of the other two the confident guesses are right more often, and in one less often.
- **Which devices it names.** This was looked at after the run and was not predicted. The count of a date shows how long a device was online, so the attacker mostly names devices with long outages. At K = 10 it names a device that missed more than 10% of its bundles on 51%, 76% and 89% of its guesses. These devices make up 15% to 17% of the guesses.
- **How well it does on those devices.** At K = 10 it is right on 11.6%, 4.6% and 1.9% of the guesses about their records. An attacker that always picks one device of this group at random is right on 21.4%, 6.0% and 2.1% (`results/H_checks/linkconf.txt`). On the records of all other devices the stored log is right on 2.2%, 0.2% and 0.1%.
- **What was not tested.** The log without the schedule, and the log together with any live view.

# All results

- **Right:** how often the attacker names the right device. Each device with at least K scored records gives three guesses, each on K of its records drawn at random. Every guess counts the same.
- **ROC area:** the confidence of right guesses against that of wrong ones.
- **Top 1%, 5% and 10%:** how often the most confident guesses are right, with the number of guesses. Guesses of equal confidence at the cut count in proportion.

## H4a: `H4_none_off5_7d`

### 30 devices: passive observer

100 runs. A plain guess is 3.33%.

| K | Guesses | Right | H2, same place, live | Difference | H2, knows the gaps | Difference |
|---|---|---|---|---|---|---|
| 1 | 9,000 | 23.6 [22.8, 24.4] | 4.2 [4.0, 4.4] | 19.4 [18.5, 20.3] | 6.5 [6.1, 7.0] | 17.1 [16.1, 18.0] |
| 2 | 9,000 | 46.6 [45.3, 47.9] | 5.0 [4.7, 5.2] | 41.7 [40.3, 43.0] | 9.2 [8.6, 9.8] | 37.4 [36.0, 38.8] |
| 5 | 9,000 | 85.0 [84.2, 85.7] | 7.1 [6.7, 7.5] | 77.9 [77.0, 78.6] | 15.4 [14.6, 16.3] | 69.5 [68.3, 70.7] |
| 10 | 9,000 | 96.8 [96.4, 97.1] | 11.0 [10.3, 11.6] | 85.8 [85.1, 86.5] | 22.5 [21.5, 23.5] | 74.3 [73.2, 75.3] |
| 20 | 8,991 | 99.5 [99.4, 99.7] | 19.3 [18.4, 20.2] | 80.3 [79.3, 81.2] | 33.3 [32.0, 34.6] | 66.3 [65.0, 67.5] |
| 50 | 8,814 | 100.0 [100.0, 100.0] | 37.6 [36.2, 39.2] | 62.4 [60.8, 63.8] | 52.8 [51.2, 54.4] | 47.2 [45.6, 48.8] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.654 [0.642, 0.666] | 74.4 [63.3, 82.2] of 90 | 55.6 [50.7, 61.3] of 450 | 48.7 [45.7, 52.2] of 900 |
| 2 | 0.735 [0.726, 0.745] | 100.0 [95.6, 100.0] of 90 | 94.2 [91.8, 96.2] of 450 | 88.3 [86.0, 90.8] of 900 |
| 5 | 0.887 [0.879, 0.894] | 100.0 [100.0, 100.0] of 90 | 100.0 [100.0, 100.0] of 450 | 100.0 [100.0, 100.0] of 900 |
| 10 | 0.964 [0.959, 0.969] | 100.0 [100.0, 100.0] of 90 | 100.0 [100.0, 100.0] of 450 | 100.0 [100.0, 100.0] of 900 |
| 20 | 0.993 [0.989, 0.996] | 100.0 [100.0, 100.0] of 90 | 100.0 [100.0, 100.0] of 450 | 100.0 [100.0, 100.0] of 899 |
| 50 | no wrong guess | 100.0 [100.0, 100.0] of 88 | 100.0 [100.0, 100.0] of 441 | 100.0 [100.0, 100.0] of 881 |

### 30 devices: validator

100 runs. A plain guess is 3.33%.

| K | Guesses | Right | H2, same place, live | Difference | H2, knows the gaps | Difference |
|---|---|---|---|---|---|---|
| 1 | 9,000 | 24.2 [23.3, 25.1] | 3.9 [3.4, 4.3] | 20.3 [19.4, 21.2] | 6.6 [6.0, 7.2] | 17.6 [16.5, 18.7] |
| 2 | 9,000 | 48.2 [46.9, 49.5] | 4.7 [4.3, 5.0] | 43.5 [42.2, 44.9] | 9.4 [8.8, 10.1] | 38.7 [37.2, 40.2] |
| 5 | 9,000 | 86.1 [85.2, 86.9] | 6.8 [6.3, 7.4] | 79.2 [78.3, 80.2] | 15.1 [14.4, 15.9] | 70.9 [69.7, 72.1] |
| 10 | 9,000 | 97.9 [97.6, 98.2] | 9.9 [9.3, 10.5] | 88.0 [87.3, 88.6] | 21.6 [20.7, 22.5] | 76.3 [75.4, 77.2] |
| 20 | 8,991 | 99.9 [99.8, 99.9] | 17.8 [16.9, 18.6] | 82.1 [81.3, 82.9] | 31.1 [29.9, 32.3] | 68.8 [67.6, 69.9] |
| 50 | 8,814 | 100.0 [100.0, 100.0] | 33.5 [32.0, 34.9] | 66.5 [65.1, 68.0] | 49.6 [48.0, 51.3] | 50.4 [48.7, 52.0] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.641 [0.627, 0.656] | 75.6 [66.7, 84.4] of 90 | 57.6 [52.2, 61.8] of 450 | 48.8 [45.6, 52.0] of 900 |
| 2 | 0.745 [0.735, 0.756] | 98.9 [96.7, 100.0] of 90 | 95.8 [93.8, 97.6] of 450 | 91.1 [89.1, 92.9] of 900 |
| 5 | 0.891 [0.883, 0.898] | 100.0 [100.0, 100.0] of 90 | 100.0 [100.0, 100.0] of 450 | 100.0 [99.7, 100.0] of 900 |
| 10 | 0.971 [0.965, 0.977] | 100.0 [100.0, 100.0] of 90 | 100.0 [100.0, 100.0] of 450 | 100.0 [100.0, 100.0] of 900 |
| 20 | 0.997 [0.995, 0.998] | 100.0 [100.0, 100.0] of 90 | 100.0 [100.0, 100.0] of 450 | 100.0 [100.0, 100.0] of 899 |
| 50 | no wrong guess | 100.0 [100.0, 100.0] of 88 | 100.0 [100.0, 100.0] of 441 | 100.0 [100.0, 100.0] of 881 |

### 100 devices: passive observer

100 runs. A plain guess is 1.00%.

| K | Guesses | Right | H2, same place, live | Difference | H2, knows the gaps | Difference |
|---|---|---|---|---|---|---|
| 1 | 30,000 | 11.3 [10.9, 11.6] | 1.4 [1.3, 1.5] | 9.9 [9.5, 10.3] | 3.5 [3.3, 3.7] | 7.8 [7.4, 8.2] |
| 2 | 30,000 | 29.3 [28.7, 29.9] | 1.7 [1.6, 1.8] | 27.7 [27.0, 28.3] | 5.6 [5.4, 5.9] | 23.7 [23.0, 24.4] |
| 5 | 30,000 | 72.7 [72.0, 73.3] | 2.9 [2.8, 3.0] | 69.8 [69.1, 70.4] | 9.3 [9.0, 9.6] | 63.4 [62.7, 64.0] |
| 10 | 29,997 | 94.1 [93.8, 94.3] | 5.3 [5.0, 5.5] | 88.8 [88.4, 89.1] | 15.1 [14.6, 15.6] | 79.0 [78.4, 79.5] |
| 20 | 29,970 | 99.4 [99.3, 99.4] | 10.9 [10.4, 11.3] | 88.5 [88.0, 89.0] | 24.8 [24.2, 25.4] | 74.5 [73.9, 75.2] |
| 50 | 29,421 | 100.0 [100.0, 100.0] | 26.9 [26.1, 27.6] | 73.1 [72.3, 73.9] | 43.5 [42.5, 44.4] | 56.5 [55.6, 57.4] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.644 [0.633, 0.655] | 40.0 [34.7, 46.0] of 300 | 30.1 [27.7, 32.5] of 1,500 | 25.4 [23.8, 26.9] of 3,000 |
| 2 | 0.714 [0.706, 0.720] | 91.7 [88.3, 94.7] of 300 | 77.9 [75.4, 80.6] of 1,500 | 67.4 [65.5, 69.5] of 3,000 |
| 5 | 0.862 [0.857, 0.867] | 100.0 [100.0, 100.0] of 300 | 99.9 [99.8, 100.0] of 1,500 | 99.8 [99.7, 100.0] of 3,000 |
| 10 | 0.950 [0.945, 0.953] | 100.0 [100.0, 100.0] of 300 | 100.0 [100.0, 100.0] of 1,500 | 100.0 [100.0, 100.0] of 3,000 |
| 20 | 0.989 [0.987, 0.991] | 100.0 [100.0, 100.0] of 300 | 100.0 [100.0, 100.0] of 1,498 | 100.0 [100.0, 100.0] of 2,997 |
| 50 | 1.000 [1.000, 1.000] | 100.0 [100.0, 100.0] of 294 | 100.0 [100.0, 100.0] of 1,471 | 100.0 [100.0, 100.0] of 2,942 |

### 100 devices: validator

100 runs. A plain guess is 1.00%.

| K | Guesses | Right | H2, same place, live | Difference | H2, knows the gaps | Difference |
|---|---|---|---|---|---|---|
| 1 | 30,000 | 11.9 [11.5, 12.3] | 1.3 [1.1, 1.4] | 10.6 [10.2, 11.0] | 3.5 [3.4, 3.7] | 8.3 [8.0, 8.7] |
| 2 | 30,000 | 30.1 [29.5, 30.8] | 1.5 [1.4, 1.7] | 28.6 [27.9, 29.2] | 5.6 [5.3, 5.8] | 24.6 [23.9, 25.2] |
| 5 | 30,000 | 74.6 [74.0, 75.3] | 2.5 [2.4, 2.7] | 72.1 [71.4, 72.8] | 8.7 [8.4, 9.0] | 65.8 [65.2, 66.5] |
| 10 | 29,997 | 94.8 [94.4, 95.1] | 4.6 [4.3, 4.8] | 90.2 [89.8, 90.6] | 13.8 [13.4, 14.3] | 80.9 [80.4, 81.5] |
| 20 | 29,970 | 99.6 [99.5, 99.7] | 9.8 [9.4, 10.2] | 89.8 [89.4, 90.3] | 23.0 [22.4, 23.6] | 76.6 [76.0, 77.3] |
| 50 | 29,421 | 100.0 [100.0, 100.0] | 23.6 [22.9, 24.3] | 76.4 [75.7, 77.1] | 40.0 [39.2, 40.9] | 60.0 [59.1, 60.8] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.652 [0.642, 0.661] | 45.0 [38.3, 51.3] of 300 | 30.5 [27.9, 33.2] of 1,500 | 25.5 [23.8, 27.2] of 3,000 |
| 2 | 0.719 [0.712, 0.725] | 92.7 [89.3, 95.7] of 300 | 79.7 [77.3, 81.7] of 1,500 | 70.6 [68.8, 72.2] of 3,000 |
| 5 | 0.867 [0.863, 0.872] | 100.0 [100.0, 100.0] of 300 | 100.0 [100.0, 100.0] of 1,500 | 100.0 [99.9, 100.0] of 3,000 |
| 10 | 0.958 [0.955, 0.961] | 100.0 [100.0, 100.0] of 300 | 100.0 [100.0, 100.0] of 1,500 | 100.0 [100.0, 100.0] of 3,000 |
| 20 | 0.992 [0.989, 0.994] | 100.0 [100.0, 100.0] of 300 | 100.0 [100.0, 100.0] of 1,498 | 100.0 [100.0, 100.0] of 2,997 |
| 50 | 1.000 [1.000, 1.000] | 100.0 [100.0, 100.0] of 294 | 100.0 [100.0, 100.0] of 1,471 | 100.0 [100.0, 100.0] of 2,942 |

### 300 devices: passive observer

30 runs. A plain guess is 0.33%.

| K | Guesses | Right | H2, same place, live | Difference | H2, knows the gaps | Difference |
|---|---|---|---|---|---|---|
| 1 | 27,000 | 5.8 [5.5, 6.2] | 0.4 [0.4, 0.5] | 5.4 [5.0, 5.7] | 2.2 [2.0, 2.3] | 3.6 [3.2, 4.0] |
| 2 | 27,000 | 17.4 [17.0, 17.8] | 0.6 [0.5, 0.7] | 16.8 [16.4, 17.3] | 2.9 [2.7, 3.0] | 14.6 [14.1, 15.0] |
| 5 | 27,000 | 60.5 [60.0, 61.1] | 1.2 [1.1, 1.3] | 59.3 [58.8, 59.9] | 5.2 [5.0, 5.5] | 55.3 [54.7, 55.9] |
| 10 | 26,997 | 89.6 [89.2, 90.0] | 2.6 [2.4, 2.8] | 87.0 [86.7, 87.4] | 9.7 [9.3, 10.1] | 79.9 [79.3, 80.4] |
| 20 | 26,967 | 98.6 [98.4, 98.7] | 6.4 [5.9, 6.8] | 92.2 [91.8, 92.6] | 18.1 [17.4, 18.7] | 80.5 [79.9, 81.1] |
| 50 | 26,421 | 100.0 [100.0, 100.0] | 19.2 [18.3, 20.1] | 80.8 [79.9, 81.7] | 36.0 [35.0, 36.8] | 64.0 [63.2, 64.9] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.652 [0.639, 0.663] | 21.5 [15.9, 25.9] of 270 | 15.8 [14.0, 17.9] of 1,350 | 13.6 [12.1, 15.2] of 2,700 |
| 2 | 0.702 [0.692, 0.711] | 80.0 [75.2, 83.3] of 270 | 56.5 [54.4, 58.9] of 1,350 | 45.2 [43.5, 47.2] of 2,700 |
| 5 | 0.844 [0.840, 0.848] | 100.0 [100.0, 100.0] of 270 | 99.9 [99.8, 100.0] of 1,350 | 99.8 [99.6, 99.9] of 2,700 |
| 10 | 0.943 [0.939, 0.946] | 100.0 [100.0, 100.0] of 270 | 100.0 [100.0, 100.0] of 1,350 | 100.0 [100.0, 100.0] of 2,700 |
| 20 | 0.988 [0.986, 0.990] | 100.0 [100.0, 100.0] of 270 | 100.0 [100.0, 100.0] of 1,348 | 100.0 [100.0, 100.0] of 2,697 |
| 50 | 1.000 [1.000, 1.000] | 100.0 [100.0, 100.0] of 264 | 100.0 [100.0, 100.0] of 1,321 | 100.0 [100.0, 100.0] of 2,642 |

### 300 devices: validator

30 runs. A plain guess is 0.33%.

| K | Guesses | Right | H2, same place, live | Difference | H2, knows the gaps | Difference |
|---|---|---|---|---|---|---|
| 1 | 27,000 | 5.9 [5.6, 6.2] | 0.5 [0.4, 0.6] | 5.4 [5.1, 5.7] | 2.0 [1.8, 2.2] | 3.9 [3.6, 4.3] |
| 2 | 27,000 | 18.4 [17.9, 18.9] | 0.5 [0.5, 0.6] | 17.8 [17.3, 18.4] | 2.7 [2.5, 2.9] | 15.6 [15.1, 16.2] |
| 5 | 27,000 | 63.2 [62.5, 64.0] | 1.0 [0.9, 1.1] | 62.3 [61.5, 63.0] | 5.3 [5.1, 5.5] | 58.0 [57.2, 58.7] |
| 10 | 26,997 | 90.7 [90.3, 91.0] | 2.3 [2.2, 2.5] | 88.3 [88.0, 88.7] | 9.4 [9.0, 9.8] | 81.3 [80.8, 81.7] |
| 20 | 26,967 | 99.0 [98.9, 99.1] | 5.6 [5.3, 6.0] | 93.4 [93.0, 93.7] | 16.7 [16.0, 17.3] | 82.3 [81.7, 83.0] |
| 50 | 26,421 | 100.0 [100.0, 100.0] | 17.1 [16.5, 17.8] | 82.9 [82.1, 83.5] | 33.0 [32.2, 33.9] | 67.0 [66.1, 67.8] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.644 [0.627, 0.661] | 24.1 [19.3, 29.3] of 270 | 16.4 [14.7, 18.5] of 1,350 | 13.0 [11.7, 14.6] of 2,700 |
| 2 | 0.709 [0.702, 0.717] | 84.1 [78.9, 88.9] of 270 | 60.8 [58.4, 63.5] of 1,350 | 50.9 [48.8, 53.1] of 2,700 |
| 5 | 0.851 [0.848, 0.855] | 100.0 [100.0, 100.0] of 270 | 99.9 [99.8, 100.0] of 1,350 | 99.8 [99.6, 100.0] of 2,700 |
| 10 | 0.945 [0.942, 0.948] | 100.0 [100.0, 100.0] of 270 | 100.0 [100.0, 100.0] of 1,350 | 100.0 [100.0, 100.0] of 2,700 |
| 20 | 0.990 [0.988, 0.991] | 100.0 [100.0, 100.0] of 270 | 100.0 [100.0, 100.0] of 1,348 | 100.0 [100.0, 100.0] of 2,697 |
| 50 | 1.000 [1.000, 1.000] | 100.0 [100.0, 100.0] of 264 | 100.0 [100.0, 100.0] of 1,321 | 100.0 [100.0, 100.0] of 2,642 |

## H4b: `H4_log_off5_7d`

### 30 devices: stored log

100 runs. A plain guess is 3.33%.

| K | Guesses | Right | H2, same place, live | H2, knows the gaps | 
|---|---|---|---|---|
| 1 | 9,000 | 3.52 [3.12, 3.92] | 3.9 [3.4, 4.3] | 6.6 [6.0, 7.2] |
| 2 | 9,000 | 3.33 [2.98, 3.71] | 4.7 [4.3, 5.0] | 9.4 [8.8, 10.1] |
| 5 | 9,000 | 3.22 [2.87, 3.60] | 6.8 [6.3, 7.4] | 15.1 [14.4, 15.9] |
| 10 | 9,000 | 3.69 [3.37, 4.02] | 9.9 [9.3, 10.5] | 21.6 [20.7, 22.5] |
| 20 | 8,991 | 3.54 [3.15, 3.92] | 17.8 [16.9, 18.6] | 31.1 [29.9, 32.3] |
| 50 | 8,814 | 3.57 [3.15, 3.98] | 33.5 [32.0, 34.9] | 49.6 [48.0, 51.3] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.509 [0.478, 0.542] | 7.4 [2.6, 10.9] of 90 | 3.3 [2.1, 5.1] of 450 | 3.8 [2.6, 5.5] of 900 |
| 2 | 0.500 [0.470, 0.531] | 4.4 [1.1, 8.9] of 90 | 4.0 [2.4, 5.6] of 450 | 3.7 [2.6, 5.0] of 900 |
| 5 | 0.505 [0.474, 0.537] | 1.1 [0.0, 4.4] of 90 | 2.2 [1.1, 4.0] of 450 | 2.8 [1.8, 3.9] of 900 |
| 10 | 0.500 [0.471, 0.528] | 3.3 [0.0, 6.7] of 90 | 3.1 [1.6, 4.7] of 450 | 3.3 [2.3, 4.3] of 900 |
| 20 | 0.495 [0.466, 0.525] | 1.1 [0.0, 3.3] of 90 | 2.4 [1.1, 3.8] of 450 | 3.1 [1.9, 4.5] of 899 |
| 50 | 0.524 [0.492, 0.559] | 6.8 [2.3, 12.0] of 88 | 3.6 [1.8, 5.4] of 441 | 3.7 [2.5, 5.1] of 881 |

### 100 devices: stored log

100 runs. A plain guess is 1.00%.

| K | Guesses | Right | H2, same place, live | H2, knows the gaps | 
|---|---|---|---|---|
| 1 | 30,000 | 1.03 [0.94, 1.12] | 1.3 [1.1, 1.4] | 3.5 [3.4, 3.7] |
| 2 | 30,000 | 1.04 [0.94, 1.14] | 1.5 [1.4, 1.7] | 5.6 [5.3, 5.8] |
| 5 | 30,000 | 0.98 [0.87, 1.09] | 2.5 [2.4, 2.7] | 8.7 [8.4, 9.0] |
| 10 | 29,997 | 0.96 [0.84, 1.08] | 4.6 [4.3, 4.8] | 13.8 [13.4, 14.3] |
| 20 | 29,970 | 1.07 [0.96, 1.19] | 9.8 [9.4, 10.2] | 23.0 [22.4, 23.6] |
| 50 | 29,421 | 1.22 [1.09, 1.34] | 23.6 [22.9, 24.3] | 40.0 [39.2, 40.9] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.513 [0.485, 0.542] | 1.4 [0.0, 2.5] of 300 | 0.9 [0.6, 1.4] of 1,500 | 1.2 [0.9, 1.5] of 3,000 |
| 2 | 0.506 [0.472, 0.543] | 0.7 [0.0, 2.0] of 300 | 0.9 [0.4, 1.4] of 1,500 | 1.0 [0.6, 1.4] of 3,000 |
| 5 | 0.512 [0.482, 0.541] | 0.7 [0.0, 1.7] of 300 | 1.0 [0.5, 1.5] of 1,500 | 1.1 [0.7, 1.4] of 3,000 |
| 10 | 0.533 [0.499, 0.567] | 0.3 [0.0, 1.3] of 300 | 1.2 [0.7, 1.8] of 1,500 | 1.1 [0.8, 1.6] of 3,000 |
| 20 | 0.491 [0.458, 0.523] | 1.0 [0.0, 2.0] of 300 | 1.0 [0.5, 1.6] of 1,498 | 0.9 [0.6, 1.3] of 2,997 |
| 50 | 0.539 [0.502, 0.576] | 1.0 [0.1, 2.7] of 294 | 1.6 [1.0, 2.3] of 1,471 | 1.7 [1.2, 2.2] of 2,942 |

### 300 devices: stored log

30 runs. A plain guess is 0.33%.

| K | Guesses | Right | H2, same place, live | H2, knows the gaps | 
|---|---|---|---|---|
| 1 | 27,000 | 0.38 [0.33, 0.43] | 0.5 [0.4, 0.6] | 2.0 [1.8, 2.2] |
| 2 | 27,000 | 0.33 [0.28, 0.38] | 0.5 [0.5, 0.6] | 2.7 [2.5, 2.9] |
| 5 | 27,000 | 0.34 [0.28, 0.41] | 1.0 [0.9, 1.1] | 5.3 [5.1, 5.5] |
| 10 | 26,997 | 0.35 [0.29, 0.40] | 2.3 [2.2, 2.5] | 9.4 [9.0, 9.8] |
| 20 | 26,967 | 0.36 [0.27, 0.44] | 5.6 [5.3, 6.0] | 16.7 [16.0, 17.3] |
| 50 | 26,421 | 0.39 [0.34, 0.45] | 17.1 [16.5, 17.8] | 33.0 [32.2, 33.9] |

| K | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|
| 1 | 0.548 [0.513, 0.584] | 0.5 [0.0, 0.8] of 270 | 0.7 [0.4, 0.8] of 1,350 | 0.5 [0.3, 0.7] of 2,700 |
| 2 | 0.550 [0.495, 0.610] | 0.7 [0.0, 1.5] of 270 | 0.4 [0.1, 0.7] of 1,350 | 0.4 [0.2, 0.6] of 2,700 |
| 5 | 0.493 [0.439, 0.552] | 0.7 [0.0, 1.9] of 270 | 0.4 [0.1, 1.0] of 1,350 | 0.4 [0.1, 0.7] of 2,700 |
| 10 | 0.469 [0.405, 0.531] | 0.4 [0.0, 1.1] of 270 | 0.3 [0.0, 0.7] of 1,350 | 0.3 [0.1, 0.4] of 2,700 |
| 20 | 0.545 [0.478, 0.615] | 0.0 [0.0, 0.7] of 270 | 0.6 [0.2, 1.0] of 1,348 | 0.5 [0.3, 0.8] of 2,697 |
| 50 | 0.527 [0.464, 0.590] | 1.1 [0.0, 2.3] of 264 | 0.5 [0.1, 1.1] of 1,321 | 0.4 [0.1, 0.8] of 2,642 |
