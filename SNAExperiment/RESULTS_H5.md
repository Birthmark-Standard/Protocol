# Results of H5: every photo waits for a 6-hour mark

## In short

- **5 of the 6 predictions hold. Item 2 fails, in one of its 12 rates.** With outages of 8 hours, 100 devices and K = 50, the validator that knows the gaps is right on 22.2% [21.4, 23.0] of its guesses. The range ended at 22%.
- **H5a, outages of 2 hours, K = 10.** The validator that knows the gaps is right on 7.7%, 3.6% and 1.7% of its guesses with 30, 100 and 300 devices. Under the current design it is right on 23.6%, 15.6% and 10.0%. For the observer that knows the gaps it is 8.2%, 3.4% and 1.7%, against 24.7%, 16.2% and 10.5%.
- **H5b, outages of 8 hours, K = 10.** The validator is right on 15.2%, 9.7% and 5.9%, against 23.5%, 17.7% and 12.4%. The segment helps less here, because a long outage can cover the moment at which a segment closes.
- **H5c, one photo.** No attacker does better than 1.21 times a plain guess.
- **H5d, the wait and the load.** Half of the photos publish within 4.6 hours, and 95% within 7.4 to 7.6 hours, with outages of 2 hours. Under the current design it is 0.9 hours, and 2.6 to 3.2 hours. The busiest 10 minutes at the content channel servers are 9.6 to 9.8 times the average over the day, against 5.8 to 6.0 times now.
- **No capture is lost.**
- **A correction to H2.** Without the 24-hour setting, the attackers of H2 that know the gaps were about 1 to 4 points too weak. The results of H5 are not affected, and neither are those with the 24-hour setting that were tested. See "Checks made after the run".

Both attackers above are made stronger than they are. `PREDICTIONS_H5.md` says how. H5 was designed after H1 to H4 were known.

## The run

- **Code and predictions.** Commit `7e79ad4`. `PREDICTIONS_H5.md` was committed and approved before the run, and has not changed.
- **Runs.** 16 jobs, 1,250 runs. All are complete, and none failed.
- **Machine.** A cloud machine with 4 processors, 3 workers, Python 3.11.18, numpy 2.4.6, scipy 1.17.1. 4 hours and 19 minutes from the start to the tables. The machine stops a command after 2 hours, so the run was started again twice. It went on from the finished runs.
- **Models.** The timing models and the weights are those built in the trial. They have the same settings and the same seeds, which no scored run uses.
- **The 24-hour setting.** Its rates come from the same runs of `H2_delay_off5_7d`. They equal those in `results/H/tables/h.json`. It has no runs with outages of 8 hours.
- **Pairs.** Each run of the four 7-day cells has the captures of its partner in `H2_delay_off5_7d`. The outages of 2 hours are the same in three cells, and those of 8 hours in two. This was checked for every run.
- **Checks.** The rates, the ROC areas, the shares of the most confident guesses, the differences, the times, the losses and the peaks were counted a second time from the raw runs with separate code. They are equal. The intervals were not counted a second time.
- **Files.** `results/H5/tables/h5.json` has every number, and `h5.md` the tables for every attacker and every K. `h5_runs.json` has the guesses and the right ones of every run, so the differences can be computed again.

Brackets are 95% intervals, from resampling whole runs 2,000 times. All rates are in percent, and differences in percentage points. The interval of a difference resamples both designs on the same runs.

# The predictions

A prediction holds if the result lies in its range. The interval does not decide.

## 1. 6-hour segments, outages of 2 hours: holds

| Devices | K | Predicted | Observer that knows the gaps | | Validator that knows the gaps | |
|---|---|---|---|---|---|---|
| 30 | 10 | 5% to 9.5% | 8.2 [7.7, 8.8] | Holds | 7.7 [7.1, 8.2] | Holds |
| 30 | 50 | 11% to 22% | 15.8 [14.8, 16.8] | Holds | 17.0 [16.0, 18.0] | Holds |
| 100 | 10 | 2% to 4.5% | 3.4 [3.2, 3.6] | Holds | 3.6 [3.5, 3.8] | Holds |
| 100 | 50 | 6% to 11% | 9.6 [9.2, 9.9] | Holds | 10.0 [9.6, 10.4] | Holds |
| 300 | 10 | 0.8% to 2% | 1.7 [1.5, 1.8] | Holds | 1.7 [1.6, 1.9] | Holds |
| 300 | 50 | 3% to 7% | 5.7 [5.3, 6.0] | Holds | 6.1 [5.7, 6.4] | Holds |

## 2. 6-hour segments, outages of 8 hours: fails in one rate

| Devices | K | Predicted | Observer that knows the gaps | | Validator that knows the gaps | |
|---|---|---|---|---|---|---|
| 30 | 10 | 13% to 23% | 14.8 [14.0, 15.5] | Holds | 15.2 [14.3, 16.0] | Holds |
| 30 | 50 | 26% to 41% | 28.7 [27.4, 30.0] | Holds | 29.1 [27.7, 30.5] | Holds |
| 100 | 10 | 7% to 12% | 9.7 [9.4, 10.1] | Holds | 9.7 [9.4, 10.0] | Holds |
| 100 | 50 | 14% to 22% | 21.8 [21.0, 22.6] | Holds | 22.2 [21.4, 23.0] | **Fails** |
| 300 | 10 | 4.5% to 7.5% | 5.9 [5.6, 6.1] | Holds | 5.9 [5.6, 6.2] | Holds |
| 300 | 50 | 13% to 21% | 14.0 [13.1, 14.8] | Holds | 14.5 [13.7, 15.3] | Holds |

The rate that fails is 22.205%. The trial had 18.2% [16.0, 20.3] there, from 5 runs, and the range was set around it. The observer with the same crowd and K is at 21.8%, also near the upper end.

## 3 to 6

| Item | Predicted | Result | Verdict |
|---|---|---|---|
| 3. One photo, 30, 100 and 300 devices | All nine attackers at most 1.5 times a plain guess | The highest of the 27 is 1.21 times, the validator with 300 devices | Holds |
| 4. Time to publication, 30 devices | Half within 4.2 to 4.9 hours, 95% within 6.8 to 8 hours | 4.58 and 7.43 hours | Holds |
| 4. Time to publication, 100 devices | Half within 4.2 to 4.9 hours, 95% within 6.8 to 8 hours | 4.62 and 7.58 hours | Holds |
| 5. Captures lost | None in any of the five cells | None of 47.6 million records | Holds |
| 6. Busiest 10 minutes at the content channel servers | 8 to 12 times the average after 12:05, and 4 to 6.5 times after the other marks | 9.6 to 9.8 times, and 4.8 to 5.0 times | Holds |

# H5a: outages of 2 hours

## K = 10

| Devices | Attacker | 6-hour segments | Current design | Difference | 24-hour setting | Difference |
|---|---|---|---|---|---|---|
| 30 | Passive observer | 4.2 [3.8, 4.6] | 11.6 [11.0, 12.3] | -7.4 [-8.2, -6.6] | 3.6 [3.3, 4.0] | 0.6 [0.0, 1.2] |
| 30 | Passive observer that knows the gaps | 8.2 [7.7, 8.8] | 24.7 [23.7, 25.6] | -16.4 [-17.4, -15.4] | 4.2 [3.8, 4.6] | 4.1 [3.3, 4.8] |
| 30 | Observer of every link | 7.9 [7.4, 8.5] | 24.5 [23.4, 25.5] | -16.6 [-17.6, -15.5] | 4.2 [3.8, 4.6] | 3.7 [3.1, 4.3] |
| 30 | Validator | 4.5 [4.2, 5.0] | 10.2 [9.6, 10.9] | -5.7 [-6.5, -4.9] | 4.4 [4.0, 4.9] | 0.1 [-0.4, 0.6] |
| 30 | Validator that knows the gaps | 7.7 [7.1, 8.2] | 23.6 [22.6, 24.5] | -15.9 [-16.9, -14.9] | 4.8 [4.3, 5.2] | 2.9 [2.3, 3.7] |
| 30 | Content channel server | 4.0 [3.6, 4.4] | 11.6 [11.0, 12.2] | -7.6 [-8.4, -6.8] | 4.0 [3.6, 4.3] | 0.0 [-0.6, 0.6] |
| 30 | Second relay | 4.2 [3.8, 4.6] | 11.3 [10.7, 11.9] | -7.0 [-7.8, -6.3] | 3.7 [3.3, 4.0] | 0.6 [0.1, 1.1] |
| 100 | Passive observer | 1.4 [1.3, 1.5] | 5.4 [5.2, 5.6] | -4.0 [-4.3, -3.8] | 1.2 [1.1, 1.3] | 0.2 [0.0, 0.3] |
| 100 | Passive observer that knows the gaps | 3.4 [3.2, 3.6] | 16.2 [15.7, 16.6] | -12.8 [-13.2, -12.3] | 1.4 [1.3, 1.6] | 1.9 [1.7, 2.2] |
| 100 | Observer of every link | 3.4 [3.2, 3.6] | 15.9 [15.5, 16.3] | -12.5 [-12.9, -12.1] | 1.4 [1.3, 1.5] | 2.0 [1.8, 2.2] |
| 100 | Validator | 1.5 [1.4, 1.6] | 4.6 [4.4, 4.8] | -3.1 [-3.3, -2.8] | 1.4 [1.3, 1.6] | 0.1 [-0.1, 0.3] |
| 100 | Validator that knows the gaps | 3.6 [3.5, 3.8] | 15.6 [15.2, 16.0] | -11.9 [-12.4, -11.5] | 1.6 [1.4, 1.7] | 2.1 [1.8, 2.3] |
| 100 | Content channel server | 1.5 [1.3, 1.6] | 5.5 [5.2, 5.7] | -4.0 [-4.3, -3.7] | 1.2 [1.1, 1.3] | 0.2 [0.0, 0.4] |
| 100 | Second relay | 1.5 [1.4, 1.7] | 5.1 [4.9, 5.4] | -3.6 [-3.9, -3.3] | 1.2 [1.1, 1.3] | 0.3 [0.1, 0.6] |
| 300 | Passive observer | 0.6 [0.5, 0.6] | 2.7 [2.5, 2.9] | -2.1 [-2.3, -1.9] | 0.4 [0.3, 0.5] | 0.2 [0.0, 0.3] |
| 300 | Passive observer that knows the gaps | 1.7 [1.5, 1.8] | 10.5 [10.2, 10.8] | -8.8 [-9.2, -8.5] | 0.6 [0.5, 0.7] | 1.1 [0.9, 1.3] |
| 300 | Observer of every link | 1.6 [1.5, 1.7] | 10.4 [10.0, 10.8] | -8.8 [-9.2, -8.4] | 0.6 [0.5, 0.7] | 1.0 [0.8, 1.2] |
| 300 | Validator | 0.6 [0.5, 0.7] | 2.3 [2.1, 2.4] | -1.7 [-1.8, -1.5] | 0.6 [0.5, 0.6] | 0.0 [-0.1, 0.2] |
| 300 | Validator that knows the gaps | 1.7 [1.6, 1.9] | 10.0 [9.6, 10.4] | -8.2 [-8.6, -7.8] | 0.7 [0.6, 0.7] | 1.1 [1.0, 1.2] |
| 300 | Content channel server | 0.5 [0.5, 0.6] | 2.8 [2.6, 3.0] | -2.3 [-2.4, -2.1] | 0.5 [0.4, 0.6] | 0.0 [-0.1, 0.1] |
| 300 | Second relay | 0.5 [0.4, 0.6] | 2.7 [2.5, 2.9] | -2.1 [-2.3, -2.0] | 0.5 [0.4, 0.5] | 0.1 [-0.1, 0.2] |

## K = 50, the stress test

| Devices | Attacker | 6-hour segments | Current design | Difference | 24-hour setting | Difference |
|---|---|---|---|---|---|---|
| 30 | Passive observer | 7.3 [6.7, 8.1] | 38.9 [37.2, 40.5] | -31.5 [-33.2, -29.8] | 3.9 [3.6, 4.3] | 3.4 [2.6, 4.2] |
| 30 | Passive observer that knows the gaps | 15.8 [14.8, 16.8] | 55.4 [53.6, 57.1] | -39.6 [-41.0, -38.2] | 4.6 [4.2, 5.1] | 11.2 [10.3, 12.1] |
| 30 | Observer of every link | 15.6 [14.5, 16.6] | 54.5 [53.0, 55.9] | -38.9 [-40.2, -37.6] | 5.1 [4.7, 5.5] | 10.5 [9.5, 11.5] |
| 30 | Validator | 7.5 [6.9, 8.2] | 34.3 [32.7, 35.8] | -26.8 [-28.5, -25.1] | 5.0 [4.6, 5.4] | 2.6 [1.8, 3.3] |
| 30 | Validator that knows the gaps | 17.0 [16.0, 18.0] | 51.0 [49.4, 52.4] | -34.0 [-35.3, -32.8] | 6.1 [5.6, 6.6] | 10.9 [9.8, 11.9] |
| 30 | Content channel server | 7.6 [6.9, 8.3] | 39.4 [37.8, 41.1] | -31.9 [-33.5, -30.3] | 4.1 [3.7, 4.5] | 3.5 [2.8, 4.2] |
| 30 | Second relay | 7.6 [6.9, 8.3] | 38.2 [36.6, 39.7] | -30.6 [-32.2, -29.0] | 3.9 [3.5, 4.3] | 3.7 [3.0, 4.5] |
| 100 | Passive observer | 3.2 [2.9, 3.4] | 26.4 [25.6, 27.1] | -23.2 [-23.9, -22.5] | 1.3 [1.2, 1.4] | 1.9 [1.6, 2.2] |
| 100 | Passive observer that knows the gaps | 9.6 [9.2, 9.9] | 46.9 [46.1, 47.6] | -37.3 [-38.1, -36.6] | 1.8 [1.6, 1.9] | 7.8 [7.4, 8.2] |
| 100 | Observer of every link | 9.2 [8.9, 9.6] | 46.3 [45.5, 47.0] | -37.0 [-37.7, -36.3] | 1.7 [1.6, 1.9] | 7.5 [7.1, 7.9] |
| 100 | Validator | 3.1 [2.9, 3.4] | 23.7 [23.0, 24.4] | -20.6 [-21.2, -19.9] | 1.7 [1.6, 1.9] | 1.4 [1.2, 1.7] |
| 100 | Validator that knows the gaps | 10.0 [9.6, 10.4] | 42.9 [42.1, 43.7] | -32.9 [-33.6, -32.1] | 2.2 [2.0, 2.4] | 7.8 [7.4, 8.3] |
| 100 | Content channel server | 3.4 [3.1, 3.6] | 27.3 [26.6, 28.1] | -24.0 [-24.7, -23.3] | 1.3 [1.2, 1.5] | 2.0 [1.8, 2.3] |
| 100 | Second relay | 3.1 [2.9, 3.4] | 26.2 [25.5, 27.0] | -23.1 [-23.9, -22.4] | 1.2 [1.1, 1.4] | 1.9 [1.6, 2.2] |
| 300 | Passive observer | 1.3 [1.2, 1.4] | 18.5 [17.8, 19.2] | -17.2 [-17.9, -16.6] | 0.5 [0.4, 0.6] | 0.8 [0.6, 0.9] |
| 300 | Passive observer that knows the gaps | 5.7 [5.3, 6.0] | 39.8 [38.9, 40.7] | -34.2 [-35.0, -33.4] | 0.6 [0.5, 0.7] | 5.0 [4.7, 5.4] |
| 300 | Observer of every link | 5.2 [4.9, 5.6] | 39.1 [38.1, 40.1] | -33.8 [-34.7, -32.9] | 0.7 [0.6, 0.8] | 4.6 [4.2, 4.9] |
| 300 | Validator | 1.3 [1.1, 1.5] | 16.6 [15.9, 17.2] | -15.3 [-15.9, -14.6] | 0.7 [0.6, 0.8] | 0.6 [0.4, 0.8] |
| 300 | Validator that knows the gaps | 6.1 [5.7, 6.4] | 36.1 [35.2, 37.0] | -30.0 [-31.0, -29.1] | 0.9 [0.8, 1.0] | 5.2 [4.8, 5.5] |
| 300 | Content channel server | 1.4 [1.2, 1.6] | 19.2 [18.4, 20.0] | -17.8 [-18.5, -17.0] | 0.6 [0.5, 0.7] | 0.8 [0.6, 1.0] |
| 300 | Second relay | 1.4 [1.2, 1.6] | 18.5 [17.8, 19.2] | -17.2 [-17.8, -16.4] | 0.5 [0.4, 0.6] | 0.9 [0.7, 1.1] |

# H5b: outages of 8 hours

## K = 10

| Devices | Attacker | 6-hour segments | Current design | Difference |
|---|---|---|---|---|
| 30 | Passive observer | 7.5 [6.9, 8.1] | 14.9 [14.1, 15.6] | -7.3 [-8.1, -6.5] |
| 30 | Passive observer that knows the gaps | 14.8 [14.0, 15.5] | 24.1 [23.0, 25.2] | -9.3 [-10.3, -8.4] |
| 30 | Observer of every link | 14.7 [13.9, 15.4] | 23.7 [22.6, 24.8] | -9.0 [-9.9, -8.0] |
| 30 | Validator | 6.9 [6.4, 7.4] | 13.4 [12.7, 14.2] | -6.5 [-7.4, -5.8] |
| 30 | Validator that knows the gaps | 15.2 [14.3, 16.0] | 23.5 [22.4, 24.7] | -8.4 [-9.3, -7.5] |
| 30 | Content channel server | 7.6 [7.0, 8.1] | 14.9 [14.2, 15.8] | -7.3 [-8.2, -6.5] |
| 30 | Second relay | 7.9 [7.4, 8.5] | 15.2 [14.6, 15.9] | -7.3 [-8.1, -6.5] |
| 100 | Passive observer | 3.3 [3.1, 3.6] | 8.1 [7.7, 8.4] | -4.8 [-5.2, -4.4] |
| 100 | Passive observer that knows the gaps | 9.7 [9.4, 10.1] | 18.5 [18.0, 19.0] | -8.8 [-9.2, -8.3] |
| 100 | Observer of every link | 9.4 [9.1, 9.8] | 18.2 [17.7, 18.7] | -8.8 [-9.2, -8.3] |
| 100 | Validator | 3.0 [2.8, 3.2] | 7.1 [6.8, 7.5] | -4.1 [-4.5, -3.8] |
| 100 | Validator that knows the gaps | 9.7 [9.4, 10.0] | 17.7 [17.2, 18.1] | -8.0 [-8.4, -7.5] |
| 100 | Content channel server | 3.3 [3.1, 3.5] | 8.0 [7.6, 8.3] | -4.6 [-4.9, -4.3] |
| 100 | Second relay | 3.3 [3.1, 3.5] | 8.1 [7.7, 8.4] | -4.7 [-5.1, -4.4] |
| 300 | Passive observer | 1.6 [1.5, 1.8] | 4.4 [4.2, 4.6] | -2.8 [-3.0, -2.6] |
| 300 | Passive observer that knows the gaps | 5.9 [5.6, 6.1] | 13.3 [12.9, 13.7] | -7.4 [-7.9, -7.0] |
| 300 | Observer of every link | 5.5 [5.2, 5.7] | 12.5 [12.1, 12.8] | -7.0 [-7.4, -6.6] |
| 300 | Validator | 1.3 [1.2, 1.5] | 3.7 [3.6, 3.9] | -2.4 [-2.6, -2.2] |
| 300 | Validator that knows the gaps | 5.9 [5.6, 6.2] | 12.4 [12.0, 12.8] | -6.5 [-6.9, -6.1] |
| 300 | Content channel server | 1.5 [1.4, 1.7] | 4.3 [4.1, 4.6] | -2.8 [-3.1, -2.5] |
| 300 | Second relay | 1.4 [1.3, 1.6] | 4.3 [4.1, 4.6] | -2.9 [-3.1, -2.7] |

## K = 50, the stress test

| Devices | Attacker | 6-hour segments | Current design | Difference |
|---|---|---|---|---|
| 30 | Passive observer | 16.2 [15.2, 17.1] | 36.8 [35.3, 38.2] | -20.6 [-21.9, -19.4] |
| 30 | Passive observer that knows the gaps | 28.7 [27.4, 30.0] | 42.3 [40.7, 44.0] | -13.6 [-14.8, -12.6] |
| 30 | Observer of every link | 28.0 [26.6, 29.4] | 42.2 [40.6, 43.8] | -14.2 [-15.3, -13.2] |
| 30 | Validator | 15.1 [14.2, 16.2] | 32.9 [31.4, 34.4] | -17.8 [-19.3, -16.4] |
| 30 | Validator that knows the gaps | 29.1 [27.7, 30.5] | 41.8 [40.0, 43.4] | -12.7 [-13.9, -11.5] |
| 30 | Content channel server | 16.2 [15.0, 17.4] | 37.0 [35.5, 38.6] | -20.9 [-22.2, -19.6] |
| 30 | Second relay | 16.6 [15.6, 17.8] | 36.6 [35.2, 38.0] | -20.0 [-21.3, -18.7] |
| 100 | Passive observer | 8.9 [8.3, 9.4] | 28.3 [27.1, 29.4] | -19.4 [-20.4, -18.5] |
| 100 | Passive observer that knows the gaps | 21.8 [21.0, 22.6] | 38.2 [37.3, 39.1] | -16.4 [-17.1, -15.7] |
| 100 | Observer of every link | 21.1 [20.2, 21.8] | 37.8 [36.9, 38.7] | -16.8 [-17.3, -16.1] |
| 100 | Validator | 7.9 [7.4, 8.4] | 25.5 [24.6, 26.4] | -17.6 [-18.4, -16.8] |
| 100 | Validator that knows the gaps | 22.2 [21.4, 23.0] | 36.5 [35.7, 37.4] | -14.3 [-15.0, -13.7] |
| 100 | Content channel server | 9.2 [8.7, 9.7] | 28.8 [27.6, 29.8] | -19.6 [-20.5, -18.7] |
| 100 | Second relay | 8.9 [8.3, 9.5] | 28.2 [27.2, 29.3] | -19.3 [-20.2, -18.5] |
| 300 | Passive observer | 4.2 [3.8, 4.7] | 18.1 [16.5, 19.6] | -13.8 [-15.1, -12.5] |
| 300 | Passive observer that knows the gaps | 14.0 [13.1, 14.8] | 31.1 [29.8, 32.3] | -17.1 [-18.1, -16.1] |
| 300 | Observer of every link | 13.3 [12.6, 14.1] | 30.7 [29.5, 31.9] | -17.4 [-18.2, -16.4] |
| 300 | Validator | 3.5 [3.1, 3.9] | 16.6 [15.4, 17.8] | -13.1 [-14.2, -12.1] |
| 300 | Validator that knows the gaps | 14.5 [13.7, 15.3] | 31.0 [29.9, 31.9] | -16.4 [-17.4, -15.5] |
| 300 | Content channel server | 4.2 [3.8, 4.6] | 17.9 [16.5, 19.3] | -13.7 [-14.9, -12.4] |
| 300 | Second relay | 4.2 [3.8, 4.5] | 17.6 [16.2, 19.1] | -13.5 [-14.7, -12.2] |

# What to know when reading this

- **The 24-hour setting stays better.** With outages of 2 hours and K = 10, the attackers that know the gaps are right on 1.1 to 4.1 points fewer guesses under it than under 6-hour segments. At K = 50 the difference is 5.0 to 11.2 points.
- **Without knowledge of the gaps, the two are close at K = 10.** For the passive observer, the validator, the content channel server and the second relay, 6-hour segments are at most 0.6 points above the 24-hour setting.
- **Devices with long gaps stay the most exposed.** See the table below.
- **The observer of every link** learns of a gap from the traffic itself. It comes close to the observer that is told the gaps, in every crowd.

## Devices that missed more than 10% of their bundles

How often the attacker that knows the gaps is right on the records of these devices, under 6-hour segments:

| Outages | Devices | Attacker | K = 10 | K = 50 |
|---|---|---|---|---|
| 2 h | 30 | Observer | 31.6 [29.0, 34.1] | 50.8 [47.4, 54.4] |
| 2 h | 30 | Validator | 28.6 [25.8, 31.5] | 49.3 [46.3, 52.5] |
| 2 h | 100 | Observer | 14.0 [12.9, 15.0] | 34.2 [32.4, 36.1] |
| 2 h | 100 | Validator | 15.1 [14.0, 16.2] | 35.1 [33.4, 36.8] |
| 2 h | 300 | Observer | 7.8 [7.0, 8.7] | 22.7 [21.2, 24.3] |
| 2 h | 300 | Validator | 7.7 [6.8, 8.6] | 24.1 [22.5, 25.7] |
| 8 h | 30 | Observer | 56.9 [53.7, 59.9] | 84.1 [81.5, 86.5] |
| 8 h | 30 | Validator | 58.2 [54.9, 61.5] | 82.7 [79.6, 85.5] |
| 8 h | 100 | Observer | 42.0 [40.3, 43.6] | 75.9 [73.9, 77.8] |
| 8 h | 100 | Validator | 40.8 [39.3, 42.3] | 76.2 [74.3, 78.1] |
| 8 h | 300 | Observer | 28.5 [26.7, 30.2] | 59.1 [56.6, 61.5] |
| 8 h | 300 | Validator | 28.5 [27.1, 30.0] | 60.5 [58.0, 62.9] |

# H5c: one photo

Times a plain guess, under 6-hour segments. With 10 devices there was no prediction.

| Attacker | 10 devices | 30 devices | 100 devices | 300 devices |
|---|---|---|---|---|
| Passive observer | 0.98 [0.94, 1.02] | 1.04 [0.98, 1.10] | 1.00 [0.95, 1.06] | 1.00 [0.91, 1.10] |
| Observer of every link | 1.14 [0.98, 1.30] | 1.11 [0.93, 1.32] | 0.96 [0.83, 1.10] | 1.18 [0.84, 1.58] |
| Validator | 1.07 [1.03, 1.11] | 1.11 [1.06, 1.16] | 1.09 [1.04, 1.14] | 1.21 [1.12, 1.29] |
| Content channel server | 0.99 [0.98, 1.00] | 1.00 [0.99, 1.01] | 1.00 [0.99, 1.01] | 0.99 [0.97, 1.01] |
| Second relay | 1.02 [1.00, 1.04] | 1.02 [1.00, 1.04] | 1.02 [1.00, 1.03] | 1.00 [0.98, 1.02] |
| First relay | 1.00 [0.98, 1.01] | 1.01 [0.99, 1.02] | 1.00 [0.98, 1.01] | 0.96 [0.93, 1.00] |
| Credential processor | 1.00 [0.99, 1.01] | 1.00 [0.99, 1.01] | 0.99 [0.98, 1.00] | 1.00 [0.99, 1.02] |
| Gatekeeper | 1.01 [0.99, 1.03] | 1.01 [0.98, 1.04] | 1.00 [0.97, 1.03] | 1.03 [0.98, 1.08] |
| One node, every role | 1.02 [1.00, 1.03] | 1.01 [1.00, 1.03] | 1.01 [1.00, 1.03] | 0.97 [0.95, 0.99] |

# H5d: the wait and the load

## Time to publication, in hours

| Design | Devices | Half within | 95% within | Longest | Still waiting |
|---|---|---|---|---|---|
| Current design, 2 h outages | 30 | 0.90 | 2.57 | 36 | 15 of 1,515,153 |
| Current design, 2 h outages | 100 | 0.90 | 3.09 | 122 | 14,403 of 5,047,114 |
| Current design, 2 h outages | 300 | 0.90 | 3.17 | 66 | 4,024 of 4,533,473 |
| 6-hour segments, 2 h outages | 30 | 4.58 | 7.43 | 42 | 15 of 1,515,153 |
| 6-hour segments, 2 h outages | 100 | 4.62 | 7.58 | 126 | 14,403 of 5,047,114 |
| 6-hour segments, 2 h outages | 300 | 4.63 | 7.60 | 72 | 4,024 of 4,533,473 |
| Current design, 8 h outages | 30 | 0.90 | 4.65 | 77 | 804 of 1,515,153 |
| Current design, 8 h outages | 100 | 0.90 | 6.24 | 113 | 14,987 of 5,047,114 |
| Current design, 8 h outages | 300 | 0.90 | 7.30 | 76 | 5,087 of 4,533,473 |
| 6-hour segments, 8 h outages | 30 | 4.63 | 8.54 | 83 | 804 of 1,515,153 |
| 6-hour segments, 8 h outages | 100 | 4.68 | 10.08 | 119 | 14,987 of 5,047,114 |
| 6-hour segments, 8 h outages | 300 | 4.70 | 11.02 | 82 | 5,087 of 4,533,473 |
| 6-hour segments, always online, 2 days | 10 | 4.41 | 7.15 | 23 | 0 of 145,693 |
| 6-hour segments, always online, 2 days | 30 | 4.47 | 7.21 | 21 | 0 of 430,635 |
| 6-hour segments, always online, 2 days | 100 | 4.52 | 7.34 | 69 | 1,935 of 1,443,617 |
| 6-hour segments, always online, 2 days | 300 | 4.51 | 7.28 | 43 | 389 of 1,293,666 |

- **Still waiting.** These captures were still on their device at the end of the run. They are not in the times. Counted as later than all others, they move the 95% time with 100 devices and outages of 2 hours from 7.58 to 7.65 hours.
- **The longest waits** come from devices with long queues. The current design has the same queues.

## The busiest 10 minutes

At the content channel servers, in times the average over the day. The credential processors have the same figures.

| Design | After 12:05 | After 18:05, 0:05 and 6:05 |
|---|---|---|
| Current design | 5.8 to 6.0 | 1.0 |
| 6-hour segments | 9.6 to 9.8 | 4.8 to 5.0 |

# Checks made after the run

These were not predicted.

## The attackers of H2 that know the gaps were too weak without the 24-hour setting

**What was seen.** The cell `H5_now_off5_7d` has the same design as `H2_off5_7d`. Without knowledge of the gaps, the passive observer is right about as often in both at K = 10: 11.6%, 5.4% and 2.7% here, and 11.0%, 5.3% and 2.6% in H2. With it, the rates are higher here: 24.7%, 16.2% and 10.5%, against 22.5%, 15.1% and 9.7%.

**The cause.** An attacker that knows the gaps has to know how many captures a bundle holds after a gap. It learns this from simulated runs, called the weights here. For `H2_off5_7d` those runs are about 1.6 days long. For all four 7-day cells of H5 and for the cells of H2 with the 24-hour setting they are 3.7 days long. The likely reason is that a run of 1.6 days is too short to tell a device that is often offline from one that had a single long outage. The test below shows the effect of the length. It does not show the reason.

**The test.** The same runs were scored with the weights as used, with weights from as many runs of more than 7 days, and with weights from five times as many runs of the same length. The first number is the rate with the weights as used, the second with the new ones, in percent. Then the difference with its 95% interval. There are 40 runs for each row with 100 devices, and 100 runs with 30 devices. The scripts of this test are not in the repository.

| Cell | Devices | Weights from | Observer, K = 10 | Observer, K = 50 | Validator, K = 10 | Validator, K = 50 |
|---|---|---|---|---|---|---|
| H2, without the 24-hour setting, 2 h outages | 100 | 7-day runs | 15.2 to 16.9, +1.64 ± 0.37 | 44.2 to 47.2, +2.93 ± 0.39 | 14.6 to 15.9, +1.36 ± 0.35 | 41.0 to 43.5, +2.52 ± 0.27 |
| H2, without the 24-hour setting, 2 h outages | 100 | 5 times the runs | 15.2 to 15.3, +0.11 ± 0.10 | 44.2 to 44.4, +0.13 ± 0.14 | 14.6 to 14.7, +0.09 ± 0.12 | 41.0 to 41.1, +0.18 ± 0.10 |
| H2, 24-hour setting, offline 5% | 30 | 7-day runs | 4.3 to 4.5, +0.13 ± 0.16 | 5.1 to 5.2, +0.03 ± 0.14 | 4.7 to 4.7, +0.06 ± 0.14 | 6.7 to 6.6, -0.09 ± 0.16 |
| H2, 24-hour setting, offline 20% | 30 | 7-day runs | 5.8 to 5.9, +0.11 ± 0.16 | 7.8 to 7.7, -0.10 ± 0.16 | 6.4 to 6.4, +0.04 ± 0.14 | 8.4 to 8.4, -0.02 ± 0.16 |
| Current design, 2 h outages | 100 | 7-day runs | 16.5 to 16.6, +0.03 ± 0.08 | 46.5 to 46.5, +0.01 ± 0.10 | 15.4 to 15.4, -0.02 ± 0.06 | 42.8 to 42.8, -0.00 ± 0.08 |
| Current design, 2 h outages | 100 | 5 times the runs | 16.5 to 16.5, +0.02 ± 0.06 | 46.5 to 46.5, +0.05 ± 0.10 | 15.4 to 15.5, +0.08 ± 0.10 | 42.8 to 42.9, +0.02 ± 0.10 |
| 6-hour segments, 2 h outages | 100 | 7-day runs | 3.7 to 3.7, +0.03 ± 0.06 | 9.4 to 9.4, -0.01 ± 0.08 | 3.7 to 3.8, +0.04 ± 0.06 | 10.1 to 10.1, +0.01 ± 0.08 |
| 6-hour segments, 2 h outages | 100 | 5 times the runs | 3.7 to 3.8, +0.04 ± 0.06 | 9.4 to 9.4, -0.00 ± 0.08 | 3.7 to 3.7, +0.02 ± 0.04 | 10.1 to 10.1, +0.03 ± 0.06 |
| 6-hour segments, 8 h outages | 100 | 7-day runs | 10.0 to 10.1, +0.05 ± 0.18 | 22.9 to 22.9, +0.09 ± 0.25 | 10.2 to 10.3, +0.14 ± 0.16 | 23.4 to 23.5, +0.10 ± 0.27 |
| 6-hour segments, 8 h outages | 100 | 5 times the runs | 10.0 to 10.1, +0.10 ± 0.12 | 22.9 to 22.9, +0.03 ± 0.12 | 10.2 to 10.2, +0.05 ± 0.14 | 23.4 to 23.5, +0.14 ± 0.12 |

**What follows:**

- **H2 without the 24-hour setting.** With 100 devices, the attackers that know the gaps are about 1.5 points too low at K = 10, and 2.5 to 3 points at K = 50. More runs do not help. Longer ones do. `H5_now_off5_7d` has the better figures for all three crowds.
- **H2 with the 24-hour setting.** It is not affected in the two rows tested. One of them has the highest of the 252 results that are below 1 in 10.
- **H5.** It is not affected. The largest change in its cells is +0.14 points.
- **H4.** Its comparison with H2 used the lower rates. At K = 10 its differences were 74 points and more. With the better rates they are 72 points and more, so its conclusions do not change.

# Confidence of the attackers that know the gaps

- **ROC area:** the confidence of right guesses against that of wrong ones. 0.5 is no separation.
- **Top 1%, 5% and 10%:** how often the most confident guesses are right, with the number of guesses. Guesses of equal confidence at the cut count in proportion.

## 6-hour segments, outages of 2 hours

| Devices | Attacker | K | Guesses | Right | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|---|---|---|---|
| 30 | Observer | 1 | 9,000 | 4.2 [3.9, 4.6] | 0.560 [0.532, 0.589] | 15.6 [7.9, 21.6] of 90 | 10.2 [7.3, 12.4] of 450 | 6.8 [5.3, 8.4] of 900 |
| 30 | Observer | 2 | 9,000 | 5.2 [4.8, 5.6] | 0.582 [0.557, 0.606] | 10.0 [4.4, 15.6] of 90 | 10.0 [7.1, 12.2] of 450 | 8.2 [6.4, 9.8] of 900 |
| 30 | Observer | 5 | 9,000 | 6.2 [5.7, 6.7] | 0.598 [0.575, 0.622] | 32.2 [20.0, 37.8] of 90 | 14.2 [10.7, 17.3] of 450 | 11.4 [9.3, 13.7] of 900 |
| 30 | Observer | 10 | 9,000 | 8.2 [7.7, 8.8] | 0.636 [0.616, 0.656] | 41.1 [31.1, 53.3] of 90 | 23.3 [19.1, 27.3] of 450 | 18.3 [16.2, 20.6] of 900 |
| 30 | Observer | 20 | 8,988 | 10.9 [10.2, 11.5] | 0.677 [0.659, 0.697] | 73.3 [61.3, 83.3] of 90 | 43.2 [38.5, 48.4] of 449 | 32.8 [28.9, 36.1] of 899 |
| 30 | Observer | 50 | 8,817 | 15.8 [14.8, 16.8] | 0.765 [0.747, 0.784] | 97.7 [94.3, 100.0] of 88 | 77.1 [71.5, 81.6] of 441 | 57.4 [52.4, 61.6] of 882 |
| 30 | Validator | 1 | 9,000 | 4.5 [4.1, 4.9] | 0.560 [0.531, 0.589] | 8.9 [3.3, 13.3] of 90 | 7.1 [4.9, 9.8] of 450 | 6.4 [4.9, 8.2] of 900 |
| 30 | Validator | 2 | 9,000 | 5.0 [4.6, 5.4] | 0.586 [0.557, 0.616] | 13.3 [6.7, 21.1] of 90 | 9.8 [7.1, 12.4] of 450 | 9.3 [7.3, 11.3] of 900 |
| 30 | Validator | 5 | 9,000 | 6.3 [6.0, 6.8] | 0.608 [0.585, 0.631] | 33.3 [22.2, 43.3] of 90 | 16.2 [12.9, 19.6] of 450 | 12.8 [10.7, 14.7] of 900 |
| 30 | Validator | 10 | 9,000 | 7.7 [7.1, 8.2] | 0.650 [0.632, 0.670] | 47.8 [33.3, 58.9] of 90 | 22.4 [18.0, 27.1] of 450 | 17.3 [15.1, 19.6] of 900 |
| 30 | Validator | 20 | 8,988 | 11.0 [10.3, 11.7] | 0.679 [0.660, 0.696] | 68.9 [56.7, 76.6] of 90 | 41.0 [35.8, 45.7] of 449 | 31.8 [28.7, 34.7] of 899 |
| 30 | Validator | 50 | 8,817 | 17.0 [16.0, 18.0] | 0.734 [0.716, 0.751] | 95.5 [90.4, 98.9] of 88 | 77.3 [71.9, 82.6] of 441 | 58.0 [53.7, 62.9] of 882 |
| 100 | Observer | 1 | 30,000 | 1.6 [1.5, 1.8] | 0.576 [0.551, 0.599] | 3.7 [2.0, 5.9] of 300 | 2.8 [2.0, 3.5] of 1,500 | 2.5 [2.0, 3.0] of 3,000 |
| 100 | Observer | 2 | 30,000 | 1.9 [1.7, 2.0] | 0.569 [0.547, 0.591] | 5.3 [3.0, 7.7] of 300 | 3.4 [2.5, 4.1] of 1,500 | 3.2 [2.6, 3.9] of 3,000 |
| 100 | Observer | 5 | 30,000 | 2.6 [2.4, 2.8] | 0.620 [0.603, 0.636] | 12.0 [8.3, 15.3] of 300 | 6.9 [5.8, 8.1] of 1,500 | 5.5 [4.9, 6.2] of 3,000 |
| 100 | Observer | 10 | 30,000 | 3.4 [3.2, 3.6] | 0.656 [0.637, 0.674] | 19.0 [14.0, 24.7] of 300 | 11.7 [10.1, 13.4] of 1,500 | 9.1 [8.1, 10.2] of 3,000 |
| 100 | Observer | 20 | 29,964 | 5.5 [5.3, 5.8] | 0.701 [0.687, 0.714] | 40.3 [34.6, 47.6] of 300 | 24.2 [22.0, 26.3] of 1,498 | 17.5 [16.1, 18.8] of 2,996 |
| 100 | Observer | 50 | 29,385 | 9.6 [9.2, 9.9] | 0.765 [0.753, 0.776] | 89.5 [84.3, 93.6] of 294 | 52.0 [48.6, 55.9] of 1,469 | 38.1 [35.4, 40.6] of 2,938 |
| 100 | Validator | 1 | 30,000 | 1.7 [1.6, 1.9] | 0.550 [0.524, 0.576] | 3.9 [2.0, 6.0] of 300 | 3.1 [2.3, 3.9] of 1,500 | 2.5 [1.9, 3.0] of 3,000 |
| 100 | Validator | 2 | 30,000 | 1.9 [1.8, 2.1] | 0.569 [0.546, 0.592] | 5.7 [3.0, 8.3] of 300 | 3.9 [3.0, 5.1] of 1,500 | 3.3 [2.6, 3.9] of 3,000 |
| 100 | Validator | 5 | 30,000 | 2.6 [2.5, 2.8] | 0.609 [0.591, 0.628] | 11.7 [7.7, 14.7] of 300 | 7.1 [5.8, 8.4] of 1,500 | 5.6 [4.9, 6.3] of 3,000 |
| 100 | Validator | 10 | 30,000 | 3.6 [3.5, 3.8] | 0.645 [0.628, 0.661] | 23.3 [19.0, 28.0] of 300 | 12.0 [10.5, 13.5] of 1,500 | 9.8 [8.8, 10.7] of 3,000 |
| 100 | Validator | 20 | 29,964 | 5.5 [5.2, 5.7] | 0.691 [0.676, 0.706] | 40.7 [34.7, 46.7] of 300 | 22.6 [20.2, 24.4] of 1,498 | 17.7 [16.5, 18.9] of 2,996 |
| 100 | Validator | 50 | 29,385 | 10.0 [9.6, 10.4] | 0.765 [0.756, 0.774] | 87.4 [82.9, 91.2] of 294 | 53.6 [50.5, 56.8] of 1,469 | 38.9 [36.7, 41.0] of 2,938 |
| 300 | Observer | 1 | 27,000 | 0.8 [0.7, 0.9] | 0.556 [0.524, 0.586] | 2.6 [1.5, 3.8] of 270 | 1.6 [1.0, 2.1] of 1,350 | 1.3 [0.9, 1.7] of 2,700 |
| 300 | Observer | 2 | 27,000 | 0.7 [0.6, 0.8] | 0.575 [0.529, 0.620] | 0.7 [0.0, 1.5] of 270 | 1.1 [0.5, 1.9] of 1,350 | 1.2 [0.7, 1.6] of 2,700 |
| 300 | Observer | 5 | 27,000 | 1.1 [1.0, 1.2] | 0.612 [0.582, 0.641] | 3.0 [0.7, 5.2] of 270 | 3.0 [2.1, 4.1] of 1,350 | 2.6 [2.0, 3.1] of 2,700 |
| 300 | Observer | 10 | 26,997 | 1.7 [1.5, 1.8] | 0.654 [0.625, 0.683] | 12.6 [8.5, 15.9] of 270 | 6.1 [4.7, 7.7] of 1,350 | 4.6 [3.8, 5.5] of 2,700 |
| 300 | Observer | 20 | 26,976 | 2.8 [2.6, 3.0] | 0.713 [0.693, 0.734] | 24.4 [17.8, 30.0] of 270 | 12.0 [10.3, 13.9] of 1,349 | 9.9 [8.8, 10.9] of 2,698 |
| 300 | Observer | 50 | 26,406 | 5.7 [5.3, 6.0] | 0.778 [0.761, 0.794] | 78.4 [70.8, 83.4] of 264 | 38.8 [35.5, 41.7] of 1,320 | 26.3 [24.5, 28.1] of 2,641 |
| 300 | Validator | 1 | 27,000 | 0.7 [0.6, 0.8] | 0.585 [0.551, 0.617] | 1.5 [0.0, 4.1] of 270 | 1.5 [0.9, 2.1] of 1,350 | 1.2 [0.8, 1.5] of 2,700 |
| 300 | Validator | 2 | 27,000 | 0.7 [0.6, 0.8] | 0.586 [0.551, 0.623] | 2.2 [0.7, 4.1] of 270 | 1.6 [1.0, 2.1] of 1,350 | 1.4 [1.0, 1.9] of 2,700 |
| 300 | Validator | 5 | 27,000 | 1.3 [1.1, 1.4] | 0.614 [0.584, 0.642] | 6.3 [3.7, 9.3] of 270 | 3.7 [2.6, 4.8] of 1,350 | 2.7 [2.0, 3.4] of 2,700 |
| 300 | Validator | 10 | 26,997 | 1.7 [1.6, 1.9] | 0.665 [0.638, 0.690] | 13.7 [10.0, 18.2] of 270 | 6.4 [5.2, 7.6] of 1,350 | 4.9 [4.1, 5.5] of 2,700 |
| 300 | Validator | 20 | 26,976 | 3.0 [2.8, 3.2] | 0.705 [0.690, 0.721] | 24.1 [17.4, 29.7] of 270 | 13.2 [11.4, 15.0] of 1,349 | 9.7 [8.7, 10.7] of 2,698 |
| 300 | Validator | 50 | 26,406 | 6.1 [5.7, 6.4] | 0.774 [0.759, 0.790] | 76.1 [66.6, 83.7] of 264 | 38.4 [36.1, 40.8] of 1,320 | 26.9 [25.0, 28.8] of 2,641 |

## 6-hour segments, outages of 8 hours

| Devices | Attacker | K | Guesses | Right | ROC area | Top 1% | Top 5% | Top 10% |
|---|---|---|---|---|---|---|---|---|
| 30 | Observer | 1 | 9,000 | 5.9 [5.4, 6.3] | 0.636 [0.610, 0.660] | 21.1 [13.1, 29.2] of 90 | 15.8 [12.6, 19.1] of 450 | 13.4 [10.8, 15.4] of 900 |
| 30 | Observer | 2 | 9,000 | 7.2 [6.7, 7.7] | 0.648 [0.625, 0.669] | 26.7 [16.7, 37.8] of 90 | 16.9 [13.8, 21.3] of 450 | 16.1 [13.7, 18.3] of 900 |
| 30 | Observer | 5 | 9,000 | 10.9 [10.2, 11.5] | 0.702 [0.682, 0.721] | 68.9 [58.9, 77.8] of 90 | 44.4 [40.2, 49.3] of 450 | 33.7 [30.3, 36.7] of 900 |
| 30 | Observer | 10 | 9,000 | 14.8 [14.0, 15.5] | 0.765 [0.750, 0.779] | 95.6 [87.8, 98.9] of 90 | 68.2 [63.1, 73.1] of 450 | 54.6 [50.6, 58.3] of 900 |
| 30 | Observer | 20 | 8,988 | 20.7 [19.7, 21.8] | 0.808 [0.793, 0.822] | 100.0 [100.0, 100.0] of 90 | 93.1 [89.8, 95.6] of 449 | 78.6 [74.7, 82.6] of 899 |
| 30 | Observer | 50 | 8,817 | 28.7 [27.4, 30.0] | 0.861 [0.850, 0.872] | 100.0 [100.0, 100.0] of 88 | 99.1 [97.5, 100.0] of 441 | 98.1 [96.3, 99.3] of 882 |
| 30 | Validator | 1 | 9,000 | 5.7 [5.2, 6.2] | 0.633 [0.610, 0.658] | 14.4 [8.9, 23.3] of 90 | 11.3 [8.5, 14.2] of 450 | 10.2 [8.6, 12.0] of 900 |
| 30 | Validator | 2 | 9,000 | 7.7 [7.1, 8.2] | 0.660 [0.637, 0.681] | 34.4 [26.7, 43.3] of 90 | 22.2 [18.4, 25.3] of 450 | 17.2 [14.9, 19.8] of 900 |
| 30 | Validator | 5 | 9,000 | 11.3 [10.7, 11.9] | 0.695 [0.676, 0.711] | 72.2 [61.1, 82.2] of 90 | 41.6 [36.9, 46.0] of 450 | 31.3 [28.1, 34.0] of 900 |
| 30 | Validator | 10 | 9,000 | 15.2 [14.3, 16.0] | 0.762 [0.747, 0.778] | 94.4 [87.8, 98.9] of 90 | 68.9 [64.9, 73.6] of 450 | 53.9 [50.7, 57.8] of 900 |
| 30 | Validator | 20 | 8,988 | 21.3 [20.4, 22.3] | 0.792 [0.777, 0.805] | 100.0 [100.0, 100.0] of 90 | 96.2 [92.9, 98.0] of 449 | 79.6 [76.0, 82.7] of 899 |
| 30 | Validator | 50 | 8,817 | 29.1 [27.7, 30.5] | 0.847 [0.835, 0.858] | 100.0 [100.0, 100.0] of 88 | 99.5 [98.9, 100.0] of 441 | 97.8 [96.1, 99.0] of 882 |
| 100 | Observer | 1 | 30,000 | 2.7 [2.5, 2.9] | 0.629 [0.607, 0.649] | 7.0 [4.3, 9.7] of 300 | 5.3 [4.2, 6.7] of 1,500 | 5.2 [4.4, 6.1] of 3,000 |
| 100 | Observer | 2 | 30,000 | 3.8 [3.6, 4.1] | 0.641 [0.626, 0.657] | 19.7 [15.7, 24.3] of 300 | 11.8 [10.5, 13.3] of 1,500 | 8.7 [7.8, 9.6] of 3,000 |
| 100 | Observer | 5 | 30,000 | 6.1 [5.8, 6.3] | 0.714 [0.701, 0.727] | 47.3 [42.7, 53.7] of 300 | 28.5 [26.1, 30.8] of 1,500 | 20.5 [19.0, 22.0] of 3,000 |
| 100 | Observer | 10 | 30,000 | 9.7 [9.4, 10.1] | 0.782 [0.773, 0.791] | 88.7 [84.0, 92.3] of 300 | 55.6 [53.0, 58.5] of 1,500 | 40.9 [38.9, 42.8] of 3,000 |
| 100 | Observer | 20 | 29,964 | 14.8 [14.3, 15.3] | 0.827 [0.816, 0.837] | 99.7 [99.0, 100.0] of 300 | 85.4 [83.3, 87.6] of 1,498 | 68.0 [65.7, 70.1] of 2,996 |
| 100 | Observer | 50 | 29,385 | 21.8 [21.0, 22.6] | 0.860 [0.840, 0.877] | 100.0 [100.0, 100.0] of 294 | 98.8 [98.0, 99.5] of 1,469 | 85.2 [77.1, 93.8] of 2,938 |
| 100 | Validator | 1 | 30,000 | 2.8 [2.6, 3.0] | 0.643 [0.625, 0.661] | 8.3 [5.3, 11.3] of 300 | 6.1 [5.1, 7.4] of 1,500 | 5.6 [4.8, 6.3] of 3,000 |
| 100 | Validator | 2 | 30,000 | 3.8 [3.6, 4.0] | 0.648 [0.632, 0.663] | 17.3 [13.0, 21.7] of 300 | 10.7 [9.1, 12.3] of 1,500 | 8.8 [7.8, 9.9] of 3,000 |
| 100 | Validator | 5 | 30,000 | 6.2 [6.0, 6.5] | 0.706 [0.694, 0.719] | 47.7 [41.3, 54.3] of 300 | 28.4 [26.1, 30.9] of 1,500 | 20.8 [19.2, 22.4] of 3,000 |
| 100 | Validator | 10 | 30,000 | 9.7 [9.4, 10.0] | 0.765 [0.754, 0.776] | 84.0 [79.7, 89.0] of 300 | 53.0 [50.3, 55.3] of 1,500 | 39.0 [37.3, 40.7] of 3,000 |
| 100 | Validator | 20 | 29,964 | 15.1 [14.6, 15.7] | 0.825 [0.816, 0.834] | 98.7 [96.7, 99.7] of 300 | 86.4 [84.3, 88.5] of 1,498 | 68.7 [66.3, 70.8] of 2,996 |
| 100 | Validator | 50 | 29,385 | 22.2 [21.4, 23.0] | 0.856 [0.835, 0.872] | 100.0 [100.0, 100.0] of 294 | 99.0 [98.2, 99.6] of 1,469 | 86.1 [79.0, 94.0] of 2,938 |
| 300 | Observer | 1 | 27,000 | 1.3 [1.2, 1.4] | 0.583 [0.555, 0.613] | 4.0 [1.3, 6.1] of 270 | 2.5 [1.7, 3.3] of 1,350 | 2.1 [1.6, 2.6] of 2,700 |
| 300 | Observer | 2 | 27,000 | 1.7 [1.6, 1.8] | 0.614 [0.585, 0.641] | 5.6 [3.3, 7.5] of 270 | 4.7 [3.8, 5.9] of 1,350 | 3.9 [3.1, 4.7] of 2,700 |
| 300 | Observer | 5 | 27,000 | 3.3 [3.1, 3.4] | 0.719 [0.702, 0.735] | 31.5 [25.6, 37.4] of 270 | 15.6 [13.7, 17.5] of 1,350 | 11.4 [10.2, 12.6] of 2,700 |
| 300 | Observer | 10 | 26,997 | 5.9 [5.6, 6.1] | 0.778 [0.759, 0.794] | 67.0 [60.4, 73.7] of 270 | 36.8 [33.9, 39.8] of 1,350 | 26.4 [24.4, 28.3] of 2,700 |
| 300 | Observer | 20 | 26,976 | 9.4 [8.9, 9.8] | 0.839 [0.828, 0.849] | 97.0 [93.7, 98.5] of 270 | 71.0 [68.0, 74.1] of 1,349 | 50.3 [47.4, 52.9] of 2,698 |
| 300 | Observer | 50 | 26,406 | 14.0 [13.1, 14.8] | 0.822 [0.798, 0.848] | 100.0 [100.0, 100.0] of 264 | 94.2 [91.4, 96.6] of 1,320 | 70.8 [66.1, 76.2] of 2,641 |
| 300 | Validator | 1 | 27,000 | 1.3 [1.1, 1.4] | 0.571 [0.546, 0.595] | 2.7 [1.1, 5.2] of 270 | 2.5 [1.6, 3.2] of 1,350 | 2.1 [1.7, 2.7] of 2,700 |
| 300 | Validator | 2 | 27,000 | 1.5 [1.4, 1.7] | 0.639 [0.614, 0.665] | 8.9 [5.9, 12.2] of 270 | 5.2 [4.3, 6.2] of 1,350 | 4.2 [3.5, 4.9] of 2,700 |
| 300 | Validator | 5 | 27,000 | 3.3 [3.2, 3.5] | 0.710 [0.691, 0.728] | 32.6 [27.4, 36.7] of 270 | 16.2 [14.4, 17.9] of 1,350 | 11.7 [10.7, 12.7] of 2,700 |
| 300 | Validator | 10 | 26,997 | 5.9 [5.6, 6.2] | 0.767 [0.753, 0.780] | 67.0 [61.5, 73.0] of 270 | 36.5 [34.0, 39.2] of 1,350 | 26.1 [24.3, 27.6] of 2,700 |
| 300 | Validator | 20 | 26,976 | 9.7 [9.3, 10.1] | 0.832 [0.823, 0.841] | 98.1 [96.3, 99.6] of 270 | 71.5 [67.8, 74.6] of 1,349 | 49.8 [46.9, 52.4] of 2,698 |
| 300 | Validator | 50 | 26,406 | 14.5 [13.7, 15.3] | 0.821 [0.797, 0.846] | 100.0 [100.0, 100.0] of 264 | 94.9 [92.1, 97.2] of 1,320 | 72.3 [67.7, 77.5] of 2,641 |

The other five attackers are in `results/H5/tables/h5.md`.

# What was not tested

- Other lengths of segment, and devices of which only some have the 24-hour setting on.
- The 24-hour setting with outages of 8 hours.
- The filler test of H3 under the new marks.
- Outages at a fixed time of day, such as every night.
- Whether people accept the wait.
