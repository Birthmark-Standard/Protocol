# Results of the H series: the current design

## In short

- **The design holds.** 19 of 20 predictions hold. Item 4 fails, on system decoys in a crowd of 10 devices. The attacker learned nothing there: in one run of 200 it named the same busy device on about 80% of all records, whoever took the photo. 1,000 new runs give 1.1 times a guess.
- **One record, 100 and 300 devices.** All nine attackers pass the pass bar for the busiest 1% of devices. They name them on 0.7% to 1.0% and 0.3% to 0.5% of their records. A plain guess is right on 1.0% and 0.33%.
- **50 linked records, delay setting on.** All 252 results are below 1 in 10. The highest is 8.6% [7.9, 9.2], with 30 devices offline 20% of the time.
- **50 linked records, delay setting off.** Missed bundles expose a device, as in G7: 52.8%, 43.5% and 36.0% with 30, 100 and 300 devices.
- **Filler.** No party tells a filler packet from a real one with the same kind of mark.
- **Time to publication.** 54 to 55 minutes on average. With the delay setting 18 to 19 hours, for devices that are always online.
- **No capture was lost.** That is 34.4 million records in H1 and H2.
- **Limits that remain.** A crowd of 10 devices without decoys, devices that miss over 10% of their bundles in a crowd of 30, and devices that take more than 192 captures a day with the delay setting.

**In the paper.** Appendix B of the Protocol paper reports these results from version 185 on. `../EVIDENCE.md` shows which file supports which number. The list of what they changed in the paper is in `archive/PAPER_CHANGES_H.md`.

## The run

- **Code and predictions.** Commit `faa8d42`. `PREDICTIONS_H.md` was committed and approved before the run.
- **Runs.** 35 jobs, 10,820 runs. All are complete, and none failed.
- **Machine.** Sam's Windows 11 machine, 16 workers, Python 3.15.2, numpy 2.5.5, scipy 1.18.1. 2 hours 5 minutes.
- **Checks.** `judge_h.py`, run again on a second machine, gives the same output from the same tables.
- **Files.** `results/H/tables/h.md` has every table, `h.json` the same numbers, and `judge_h.txt` every number behind the verdicts. The tables below were made from `h.json` by a script.
- **After the run.** `check_h.py` made three more checks, on item 4 and on the 24-hour places. They have no predictions. Their output is in `results/H_checks/`.

Brackets are 95% intervals, from resampling whole runs. All rates are in percent.

## The predictions

| Item | Verdict | Result |
|---|---|---|
| 1. With 100 and 300 devices every attacker passes the pass bar | Holds | 18 of 18. The highest upper ends are 1.7 against 5.0, and 0.9 against 1.67 |
| 2. Over all records every attacker is near a plain guess | Holds | At most 1.24 times a guess. The limit is 1.5 |
| 3. Among 10 devices the observer of every link does better than a guess, at most twice as well | Holds | 16.9 [15.6, 18.2]. A guess is 10 |
| 4. System decoys bring every attacker in a small crowd near a plain guess | **Fails** | 17 of 18 are within 1.5 times a guess. The observer of every link with 10 devices is at 1.66 times: 1.47 [0.48, 2.96] against 0.88 |
| 5. No attacker has a group of guesses that is right more than half the time | Holds | None in 33 of 35 cases. The other two have 6 and 18 guesses, of more than a million |
| 6. The time from capture to publication | Holds | 54 to 55 minutes, 95% within 66 to 71. With the setting 18.1 to 18.9 hours |
| 7. Every capture that leaves a device publishes | Holds | None lost |
| 8. The delay setting keeps linked records under the limit | Holds | 252 of 252 |
| 9. With 100 devices and more, also for the devices that miss the most | Holds | 12 of 12. The highest is 8.1 [7.1, 9.0] |
| 10. Without the setting, missed bundles expose linked records | Holds | 33.0 to 52.8 |
| 11. Devices that never miss a bundle are not exposed | Holds | At most 0.7 |
| 12. The daily release is a peak of 7 to 11 times the normal rate | Holds | 8.3 to 8.9 times |
| 13. Two places a bundle are too few for the busiest devices with the delay setting | Holds | 6.1% to 6.2% of the devices take more than they can send |
| 14. No party tells a filler packet from a real one with the same kind of mark | Holds | 0.4994 to 0.5015. A coin is 0.5 |
| 15. No party with one role tells which bundles hold a capture | Holds | 0.499 to 0.502. One node with every role 0.504 and 0.506 |
| 16. Every attacker with a classifier passes the pass bar | Holds | 10 of 10 |
| 17. When everyone recognizes filler, every attacker fails the pass bar | Holds | 18 of 18 |
| 18. The filler test finds every planted mistake | Holds | All four |
| 19. Without the marks a content channel server does better than a guess | Holds | 1.9 to 2.1 times |
| 20. Without the filler schedule every attacker fails the pass bar | Holds | 16 of 16 |

## Item 4: the prediction that failed

**The attacker learned nothing here.** The rate is above the limit because of one run, in which the attacker gave the same answer to about 80% of all records. The verdict stands, because the rule was fixed before the run.

| The observer of every link, 10 devices, 103 decoys | Share of records where the device it names is the source |
|---|---|
| The 200 runs of H | 1.47 [0.48, 2.96] |
| The same without that one run | 0.86 [0.42, 1.49] |
| 1,000 new runs, on seeds that the series does not use | 0.99 [0.76, 1.25] |
| A plain guess | 0.88 |

- **What happened in that run.** The attacker names one device on 81% of the device's own records, and on 79% of all other records. The device has 9.1% of the run's records. When the attacker names it, it is the source 9.2% of the time. That is what the same answer gives without any information.
- **Why it moves the rate so much.** That device takes 34 captures an hour, so it has many records. An attacker that always gives one answer matches all the records of the device it happens to pick. In most runs the pick has few records or is a decoy, and 159 of the 200 runs have no match at all.
- **The attacker cannot tell a match from a miss.** In this cell it never states a confidence above 1.1%, against 0.88% for a plain guess. No group of its guesses is right more than half the time. The ROC area is 0.47, where 0.5 is no separation.
- **The same holds over the 1,000 new runs.** It names the busiest devices on 2.22 [0.26, 5.06] of their own records and on 2.72 [0.18, 6.75] of all others. In the most extreme of these runs the device it names is the source 6.1% of the time, and has 6.1% of the records.

The numbers are in `results/H_checks/item4.txt`, and those on confidence in `results/H/tables/h.md`.

**What to do.** The protocol needs no change for this. In the paper, give both numbers: 1.47 [0.48, 2.96] from the series, and 0.99 [0.76, 1.25] from the 1,000 later runs, with the reason for them. A later series should use 1,000 runs for this cell, and a rule that looks at the whole interval. This rule looked at the rate alone.

The new runs were made after the result was known. They explain it, and do not replace the verdict.

# H1: one record

## 100 and 300 devices

| Vantage | 100 devices, all | 100 devices, busiest 1% | 300 devices, all | 300 devices, busiest 1% |
|---|---|---|---|---|
| Passive observer | 0.97 [0.92, 1.03] | 0.73 [0.48, 1.00] | 0.35 [0.33, 0.38] | 0.38 [0.22, 0.56] |
| Observer of every link | 1.00 [0.92, 1.08] | 0.93 [0.30, 1.71] | 0.33 [0.30, 0.37] | 0.52 [0.20, 0.92] |
| First relay | 1.00 [0.99, 1.01] | 0.98 [0.91, 1.05] | 0.34 [0.33, 0.35] | 0.35 [0.31, 0.39] |
| Second relay | 1.01 [1.00, 1.03] | 0.97 [0.89, 1.05] | 0.34 [0.34, 0.35] | 0.36 [0.32, 0.40] |
| C | 1.01 [0.99, 1.02] | 1.01 [0.94, 1.09] | 0.34 [0.33, 0.34] | 0.33 [0.28, 0.38] |
| Validator | 1.05 [1.00, 1.11] | 1.04 [0.71, 1.40] | 0.39 [0.36, 0.42] | 0.30 [0.14, 0.49] |
| Gatekeeper | 0.99 [0.96, 1.02] | 1.00 [0.80, 1.20] | 0.34 [0.32, 0.36] | 0.41 [0.30, 0.53] |
| Content channel server | 0.99 [0.96, 1.01] | 0.94 [0.85, 1.02] | 0.34 [0.32, 0.35] | 0.31 [0.26, 0.36] |
| One node, every role | 1.00 [0.99, 1.01] | 0.96 [0.90, 1.03] | 0.33 [0.33, 0.34] | 0.34 [0.31, 0.38] |
| A plain guess | 1.00 | 1.00 | 0.33 | 0.33 |

The limits are 5.0 and 1.67 for the busiest 1%. Every interval ends below them.

**Two attackers are slightly better than a guess over all records.** The validator is at 1.05 and 0.39, which is 1.05 and 1.16 times a guess. The second relay is at 1.01 and 0.34. The differences are small, and the runs are many enough to measure them. So "not measurably better than chance" is too strong a statement for the paper. "At most 1.2 times chance" is right.

## 10 and 30 devices

| Vantage | 10 devices | 30 devices | 10 devices, decoys | 30 devices, decoys |
|---|---|---|---|---|
| Passive observer | 10.21 [9.88, 10.53] | 3.29 [3.10, 3.49] | 0.77 [0.63, 0.91] | 0.76 [0.63, 0.91] |
| Observer of every link | 16.89 [15.58, 18.20] | 4.14 [3.76, 4.54] | 1.47 [0.48, 2.96] | 0.96 [0.69, 1.25] |
| First relay | 9.99 [9.94, 10.05] | 3.36 [3.32, 3.39] | 0.89 [0.86, 0.93] | 0.75 [0.72, 0.77] |
| Second relay | 10.28 [10.18, 10.39] | 3.38 [3.33, 3.43] | 0.88 [0.83, 0.92] | 0.75 [0.71, 0.79] |
| C | 10.01 [9.94, 10.08] | 3.34 [3.29, 3.38] | 0.92 [0.87, 0.96] | 0.78 [0.75, 0.81] |
| Validator | 10.47 [10.15, 10.80] | 3.39 [3.23, 3.56] | 1.13 [0.95, 1.33] | 0.80 [0.66, 0.94] |
| Gatekeeper | 10.01 [9.85, 10.17] | 3.39 [3.29, 3.50] | 0.92 [0.82, 1.04] | 0.75 [0.67, 0.83] |
| Content channel server | 10.08 [9.93, 10.23] | 3.36 [3.26, 3.45] | 0.87 [0.81, 0.94] | 0.72 [0.66, 0.78] |
| One node, every role | 10.15 [10.07, 10.22] | 3.41 [3.37, 3.46] | 0.86 [0.83, 0.90] | 0.76 [0.73, 0.79] |
| A plain guess | 10.00 | 3.33 | 0.88 | 0.75 |

- **Without decoys** the observer of every link does better than a guess, 1.7 times with 10 devices and 1.2 times with 30. The other eight stay within 1.05 times. For the busiest 5% of devices in a crowd of 10 it is at 40.6 [32.4, 48.7].
- **G7 gave 11.8 for this attacker with 10 devices.** The attackers of H are better, so this does not mean that the new design leaks more. In a scratch check with the better attacker, the G7 design gave 18% and the H design 15%.
- **With decoys** all nine are within 1.3 times a guess, but for the observer of every link with 10 devices. Item 4 above explains that one.

## Can an attacker tell which guesses are right?

Rank an attacker's guesses from the most confident down. Is any group from the top right more than half the time?

| Devices | ROC area, nine attackers | Highest confidence stated | Attackers with a group of guesses that is right more than half the time |
|---|---|---|---|
| 10 | 0.50 to 0.55 | 0.167 | None |
| 30 | 0.50 to 0.54 | 0.099 | First relay: 6 of 1,628,920 guesses; C: 18 of 1,384,582 guesses |
| 100 | 0.50 to 0.51 | 0.022 | None |
| 300 | 0.49 to 0.50 | 0.007 | None |

- **In practice no.** The two groups with 30 devices hold 6 and 18 guesses, which is at most about 1 in 77,000.
- **The attackers are never sure.** No guess states a confidence of 0.2 or more, at any crowd size.
- **The ROC area** says whether confidence separates right guesses from wrong ones. 0.5 is no separation. The highest is 0.55, the observer of every link with 10 devices.

## Time and data

| Delay setting | Devices | Mean | 95% within | Longest | Mean, busiest 1% | Captures still waiting at the end |
|---|---|---|---|---|---|---|
| Off | 10 | 54 min | 66 min | 6.0 h | 107 min | 0.1% |
| Off | 30 | 54 min | 68 min | 5.8 h | 85 min | 0.4% |
| Off | 100 | 55 min | 71 min | 5.2 h | 91 min | 0.4% |
| Off | 300 | 55 min | 70 min | 5.2 h | 91 min | 0.6% |
| On | 10 | 18.1 h | 41.8 h | 88.8 h | 64.7 h | 3.7% |
| On | 30 | 18.6 h | 43.9 h | 97.8 h | 70.4 h | 6.8% |
| On | 100 | 18.8 h | 45.2 h | 96.6 h | 69.7 h | 8.9% |
| On | 300 | 18.9 h | 45.6 h | 97.3 h | 72.4 h | 8.6% |

- **The mean covers captures that published.** With the delay setting some captures of the busiest devices still wait at the end of the run. See "Two places a bundle for the 24-hour mark".
- **Data.** 1.33 MB per device and day, in 2,880 packets. The size of the crowd and the delay setting do not change it.
- **Checks.** A device causes 960 checks a day at the validator and 960 at each gatekeeper.
- **Lost records.** None, in any cell of H1 and H2. The 2-hour match window is long enough.

# H2: linked records

An attacker knows that K records come from one device, and watches for a week. Devices are offline 5% or 20% of the time.

## Delay setting off

50 linked records, devices offline 5% of the time.

| Attacker | 30 devices | 100 devices | 300 devices |
|---|---|---|---|
| Passive observer | 37.6 [36.2, 39.2] | 26.9 [26.1, 27.6] | 19.2 [18.3, 20.0] |
| Passive observer that knows the gaps | 52.8 [51.3, 54.4] | 43.5 [42.6, 44.4] | 36.0 [35.0, 36.8] |
| Observer of every link | 52.6 [51.0, 54.1] | 43.1 [42.3, 43.9] | 35.7 [34.8, 36.6] |
| Validator | 33.5 [32.1, 34.9] | 23.6 [23.0, 24.3] | 17.1 [16.5, 17.8] |
| Validator that knows the gaps | 49.6 [48.0, 51.2] | 40.0 [39.2, 40.9] | 33.0 [32.2, 33.9] |
| Content channel server | 38.7 [37.3, 40.0] | 28.2 [27.4, 28.9] | 20.3 [19.4, 21.1] |
| Second relay | 38.1 [36.6, 39.5] | 26.9 [26.2, 27.7] | 19.4 [18.5, 20.2] |
| A plain guess | 3.3 | 1.0 | 0.3 |

## Delay setting on

50 linked records, devices offline 5% of the time.

| Attacker | 30 devices | 100 devices | 300 devices |
|---|---|---|---|
| Passive observer | 3.9 [3.5, 4.3] | 1.3 [1.2, 1.4] | 0.5 [0.4, 0.6] |
| Passive observer that knows the gaps | 4.6 [4.2, 5.1] | 1.8 [1.6, 1.9] | 0.6 [0.5, 0.7] |
| Observer of every link | 5.1 [4.7, 5.5] | 1.7 [1.6, 1.9] | 0.7 [0.6, 0.8] |
| Validator | 5.0 [4.6, 5.4] | 1.7 [1.6, 1.9] | 0.7 [0.6, 0.8] |
| Validator that knows the gaps | 6.1 [5.6, 6.6] | 2.2 [2.0, 2.4] | 0.9 [0.7, 1.0] |
| Content channel server | 4.1 [3.7, 4.5] | 1.3 [1.2, 1.5] | 0.6 [0.5, 0.7] |
| Second relay | 3.9 [3.5, 4.2] | 1.2 [1.1, 1.4] | 0.5 [0.4, 0.6] |
| A plain guess | 3.3 | 1.0 | 0.3 |

50 linked records, devices offline 20% of the time.

| Attacker | 30 devices | 100 devices | 300 devices |
|---|---|---|---|
| Passive observer | 6.5 [5.9, 7.1] | 2.7 [2.4, 2.9] | 1.5 [1.3, 1.6] |
| Passive observer that knows the gaps | 7.3 [6.6, 8.0] | 3.3 [3.0, 3.6] | 1.7 [1.6, 1.9] |
| Observer of every link | 7.8 [7.2, 8.5] | 3.3 [3.0, 3.5] | 1.6 [1.5, 1.8] |
| Validator | 7.5 [6.8, 8.1] | 2.8 [2.6, 3.0] | 1.5 [1.3, 1.7] |
| Validator that knows the gaps | 8.6 [7.9, 9.2] | 3.3 [3.1, 3.6] | 1.6 [1.5, 1.8] |
| Content channel server | 6.4 [5.9, 7.0] | 2.6 [2.4, 2.9] | 1.6 [1.4, 1.8] |
| Second relay | 6.5 [5.8, 7.1] | 2.6 [2.4, 2.8] | 1.5 [1.4, 1.6] |
| A plain guess | 3.3 | 1.0 | 0.3 |

All are below 1 in 10, with their whole intervals. So are the results for 1, 2, 5, 10 and 20 linked records.

## By the number of linked records

The passive observer that knows the gaps, devices offline 5% of the time.

| K | 30 devices, no delay | 30 devices, delay | 100 devices, no delay | 100 devices, delay | 300 devices, no delay | 300 devices, delay |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.8 | 3.5 | 1.2 | 2.2 | 0.4 |
| 2 | 9.2 | 3.7 | 5.6 | 1.2 | 2.9 | 0.4 |
| 5 | 15.4 | 3.8 | 9.3 | 1.2 | 5.2 | 0.5 |
| 10 | 22.5 | 4.2 | 15.1 | 1.4 | 9.7 | 0.6 |
| 20 | 33.3 | 4.5 | 24.8 | 1.5 | 18.1 | 0.6 |
| 50 | 52.8 [51.3, 54.4] | 4.6 [4.2, 5.1] | 43.5 [42.6, 44.4] | 1.8 [1.6, 1.9] | 36.0 [35.0, 36.8] | 0.6 [0.5, 0.7] |
| Chance | 3.3 | 3.3 | 1.0 | 1.0 | 0.3 | 0.3 |

## By the number of missed bundles

50 linked records. Each number is that of the best of the three attackers that know the gaps.

| Delay setting, offline | Devices | Never missed a bundle | Missed 2% to 10% | Missed over 10% | Share of devices in the last group |
|---|---|---|---|---|---|
| Off, 5% | 30 | 4.4 [3.3, 5.6] | 74.3 [72.5, 76.2] | 98.5 [97.7, 99.2] | 15% |
| Off, 5% | 100 | 0.7 [0.5, 0.9] | 58.2 [57.0, 59.4] | 98.3 [97.9, 98.7] | 17% |
| Off, 5% | 300 | 0.0 [0.0, 0.0] | 44.8 [43.5, 45.9] | 96.8 [96.3, 97.3] | 16% |
| On, 5% | 30 | 1.2 [0.6, 1.8] | 6.0 [5.1, 6.8] | 17.1 [14.6, 19.6] | 15% |
| On, 5% | 100 | 0.0 [0.0, 0.1] | 1.8 [1.5, 2.1] | 8.1 [7.1, 9.0] | 16% |
| On, 5% | 300 | 0.0 [0.0, 0.1] | 0.5 [0.3, 0.6] | 4.1 [3.4, 4.8] | 16% |
| On, 20% | 30 | 0.3 [0.0, 0.8] | 2.9 [2.0, 3.7] | 12.8 [11.8, 14.0] | 60% |
| On, 20% | 100 | 0.0 [0.0, 0.0] | 0.4 [0.2, 0.5] | 5.4 [5.0, 5.8] | 60% |
| On, 20% | 300 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.1] | 2.9 [2.6, 3.1] | 60% |

- **Devices that never miss a bundle are safe without the setting,** with 100 devices and more. With 30 devices the best attacker reaches 4.4, against a guess of 3.3.
- **Devices that miss over 10% need the setting.** Without it they are named on nearly all of their records. With it they are below 1 in 10 from 100 devices up.
- **With 30 devices this group stays above 1 in 10,** at 17.1 and 12.8. This had no prediction. G7T had 12.5 and 7.4.
- **What the rate means.** It is the share of the group's records that the attacker names correctly. It does not say how often a guess is right. In G7T a guess that named one of these devices was right 3.6% of the time, against 3.2% for a plain guess. That check was not repeated here.

## Load of the daily release

Packets that arrive at a server, as a multiple of the normal rate. Ranges are over the three crowd sizes.

| Servers | Delay setting, offline | Busiest minute | Average over the release hour | After an ordinary mark |
|---|---|---|---|---|
| Credential (C) | Off, 5% | 8.3 to 8.6 | 6.3 to 6.4 | 2.6 |
| Credential (C) | On, 5% | 8.6 to 8.9 | 6.6 to 6.7 | 2.6 |
| Credential (C) | On, 20% | 8.7 to 8.9 | 6.6 to 6.7 | 2.6 |
| Content channel (F and I) | Off, 5% | 8.3 to 8.5 | 6.3 to 6.4 | 2.6 |
| Content channel (F and I) | On, 5% | 8.6 to 8.8 | 6.6 to 6.7 | 2.6 |
| Content channel (F and I) | On, 20% | 8.6 to 8.9 | 6.6 to 6.7 | 2.6 |

- **The peak does not depend on how many people use the setting.** Every device sends 2 of its 10 submissions with a 24-hour mark, filler or not.
- **It lasts one hour, once a day.** The queue at a second relay was empty 59 minutes after the mark. The longest queue had 9,016 packets, with 300 devices.
- **If this is too much for a server,** the release can be spread over more than an hour. The queue is the same, so three times the length gives about a third of the extra load. That is an estimate, not a simulation. It adds up to that time to the delay.

## Two places a bundle for the 24-hour mark

With the delay setting on a device can send 192 captures a day. A device that takes more builds a queue.

| Offline | Devices | Devices that take more than 192 a day | Captures of the week that had not left by the end | Mean time to publication, the others |
|---|---|---|---|---|
| 5% | 30 | 6.1% | 8.2% | 23.3 h |
| 5% | 100 | 6.1% | 9.9% | 23.5 h |
| 5% | 300 | 6.2% | 10.0% | 23.9 h |
| 20% | 30 | 6.1% | 13.5% | 26.8 h |
| 20% | 100 | 6.1% | 15.3% | 27.0 h |
| 20% | 300 | 6.2% | 15.7% | 27.2 h |

Outages make the queues longer. A separate check changes only the number of places. The shares are for devices that are always online:

| Places a bundle | Captures a day | Devices that take more | Captures still waiting | Peak at the content channel servers |
|---|---|---|---|---|
| **2, as now** | 192 | 6.2% | 6.1% | 9.1 times normal |
| 3 | 288 | 2.4% | 2.5% | 13.4 times |
| 4 | 384 | 1.0% | 1.3% | Not simulated |
| 5 | 480 | 0.5% | 0.7% | 27.5 times |

The peak comes from 24 runs with 30 devices, offline 20% of the time. In those runs 15.1% of the captures still waited with 2 places, 7.1% with 3 and 2.1% with 5. The number of places made no measurable difference to linked records: 7.4 to 7.9 with 2 places, 7.3 to 7.7 with 3, and 6.7 to 7.1 with 5.

**Recommendation.** Keep 2 places for now, and say in the paper that the setting has a limit of 192 captures a day. The capture rates are an assumption. If real devices take this many, 3 places is the next step. It leaves less than half as many captures waiting, and the peak grows by half.

# H3: controls

## Filler

Area under the ROC curve. 0.5 is a coin. For packets, a real packet is compared with filler that has the same kind of mark.

| Party | Packet, 100 devices | Packet, 300 devices | Bundle, 100 devices | Bundle, 300 devices |
|---|---|---|---|---|
| Outside observer | 0.5002 [0.4998, 0.5005] | 0.4997 [0.4993, 0.5000] | 0.4992 [0.4981, 0.5002] | 0.4998 [0.4987, 0.5007] |
| Observer of every link | 0.5002 [0.4999, 0.5005] | 0.4997 [0.4993, 0.5000] | 0.5021 [0.5008, 0.5034] | 0.5016 [0.5005, 0.5028] |
| First relay | 0.5009 [0.4998, 0.5019] | 0.5002 [0.4991, 0.5013] | 0.4995 [0.4985, 0.5004] | 0.5002 [0.4992, 0.5011] |
| Second relay | 0.5015 [0.4996, 0.5034] | 0.5004 [0.4988, 0.5020] | - | - |
| Validator | 0.5006 [0.4994, 0.5017] | 0.4998 [0.4987, 0.5008] | 0.5002 [0.4988, 0.5016] | 0.4991 [0.4981, 0.5002] |
| Content channel server, on arrival | 0.5000 [0.4996, 0.5004] | 0.4994 [0.4989, 0.4998] | - | - |
| One node, every role | 0.5009 [0.4996, 0.5020] | 0.5002 [0.4991, 0.5012] | 0.5057 [0.5051, 0.5063] | 0.5041 [0.5035, 0.5047] |

- **The first and the second relay read the marks.** In a crowd where nobody uses the delay setting, they know that the 2 places with a 24-hour mark hold filler. Over all packets their score is 0.61. These are the same 2 places in every bundle of every device, so this names nobody.
- **With its classifier,** every attacker passes the pass bar: 0.8 to 1.1 with 100 devices, and 0.2 to 0.4 with 300.

## Planted mistakes

100 devices. The limit for the busiest 1% is 5.0.

| Mistake | Best packet score | Busiest 1% named, best attacker | Attackers that fail the pass bar |
|---|---|---|---|
| Filler fully recognizable by size | 1.000 | 43.7 [39.6, 48.0] | 5 of 5 |
| Filler sizes from the lower 90% of the range | 0.633 | 17.3 [15.0, 19.9] | 3 of 5 |
| Real packets first in every bundle | 0.882 | 1.4 [1.3, 1.5] | 0 of 5 |
| The first relay holds filler 10 s longer | 0.606 | 3.8 [3.5, 4.0] | 0 of 5 |

The test finds all four. Two of them do not expose devices by themselves, as predicted. For the second mistake the validator also fails the bar, which had no prediction.

## What each part of the design is for

The lowest and the highest attacker, in percent. A plain guess is 1.0 and 0.33.

| Setting | Busiest 1%, 100 devices | Busiest 1%, 300 devices | All records, 100 devices | All records, 300 devices |
|---|---|---|---|---|
| The current design | 0.7 to 1.0 | 0.3 to 0.5 | 1.0 to 1.1 | 0.3 to 0.4 |
| Everyone recognizes filler | 44.0 to 49.3 | 20.1 to 25.6 | 8.4 to 8.7 | 3.5 to 3.5 |
| No filler schedule | 56.6 to 57.5 | 36.4 to 36.8 | 11.1 to 11.7 | 5.7 to 6.0 |
| No marks | 0.9 to 2.3 | 0.0 to 0.7 | 1.0 to 2.1 | 0.3 to 0.7 |

- **When everyone recognizes filler,** every attacker fails the pass bar. So the test can detect a failure.
- **Without the filler schedule** every attacker fails it too. The busiest devices are named on more than half of their records with 100 devices.
- **Without the marks** the content channel server names a device about twice as often as a guess, at every crowd size:

| Devices | Content channel server, with marks | Without marks | Times a guess, without |
|---|---|---|---|
| 10 | 10.08 [9.93, 10.23] | 19.40 [19.06, 19.75] | 1.9 |
| 30 | 3.36 [3.26, 3.45] | 6.74 [6.59, 6.89] | 2.0 |
| 100 | 0.99 [0.96, 1.01] | 2.12 [2.06, 2.18] | 2.1 |
| 300 | 0.34 [0.32, 0.35] | 0.71 [0.69, 0.73] | 2.1 |

# What the H series does not show

- **What comes from the design and what from the attackers.** Both changed after G7. The linked rates with the delay setting are higher than in G7T. The number of 24-hour places is not the reason, by the check above. The better attackers are the likely one. No run separates the two.
- **How often real devices miss bundles, and how many captures they take.** The linked rates, the waiting times and the 192-a-day limit rest on assumptions.
- **A crowd in which only some use the delay setting.** All devices of a cell have the same setting.
- **An attacker that delays or drops packets, or several nodes together.**
- **That an app and the servers get it right.**

# Added later: better attackers without the delay setting

This was made after H5 was finished. It was not predicted. The text above is unchanged.

**In short.** Without the delay setting, the three attackers that know the gaps were too weak. With better training and 50 linked records, the passive observer is right on 54.4%, 46.4% and 39.7% of its guesses with 30, 100 and 300 devices. Above it is 52.8%, 43.5% and 36.0%. The same test on the results with the delay setting, in two rows, showed no change.

## The cause and the rerun

- **The cause.** These attackers learn from 80 simulated runs how many captures a bundle holds after a gap. For `H2_off5_7d` those runs were 1.6 days long. The scored runs are longer than 7 days. `RESULTS_H5.md` has the test that shows that the length matters and the number of runs does not.
- **The rerun.** All 230 runs of `H2_off5_7d` were simulated again, on the same seeds. The attackers now learn from 80 runs that are as long as the scored ones. Nothing else changes.
- **Checks.** With the old training, every linked rate and interval equals `results/H/tables/h.json`. The four attackers that do not know the gaps do not change with the new training. A second count of the raw runs, with separate code, gives the same rates.
- **A second cell agrees.** `H5_now_off5_7d` has the same design and other captures. At K = 50 the passive observer that knows the gaps is right there on 55.4%, 46.9% and 39.8%.
- **Files.** `python check_h.py gapweights` makes `results/H_checks/gapweights.txt` and `gapweights.json`.

## 50 linked records

Devices offline 5% of the time. The difference is in percentage points, on the same runs. This replaces three rows of "Delay setting off".

| Attacker | Devices | In H2 | With better training | Difference |
|---|---|---|---|---|
| Passive observer that knows the gaps | 30 | 52.8 [51.3, 54.4] | 54.4 [52.7, 56.1] | 1.6 [1.0, 2.1] |
| Passive observer that knows the gaps | 100 | 43.5 [42.6, 44.4] | 46.4 [45.6, 47.3] | 3.0 [2.7, 3.3] |
| Passive observer that knows the gaps | 300 | 36.0 [35.0, 36.8] | 39.7 [38.8, 40.6] | 3.8 [3.5, 4.1] |
| Observer of every link | 30 | 52.6 [51.0, 54.1] | 54.4 [52.8, 56.0] | 1.8 [1.3, 2.3] |
| Observer of every link | 100 | 43.1 [42.3, 43.9] | 45.8 [45.0, 46.6] | 2.7 [2.4, 3.0] |
| Observer of every link | 300 | 35.7 [34.8, 36.6] | 39.0 [37.9, 40.0] | 3.3 [2.9, 3.7] |
| Validator that knows the gaps | 30 | 49.6 [48.0, 51.2] | 51.0 [49.5, 52.7] | 1.4 [1.0, 1.8] |
| Validator that knows the gaps | 100 | 40.0 [39.2, 40.9] | 42.5 [41.7, 43.3] | 2.5 [2.2, 2.8] |
| Validator that knows the gaps | 300 | 33.0 [32.2, 33.9] | 36.1 [35.2, 37.0] | 3.1 [2.8, 3.4] |

## By the number of linked records, with better training

The passive observer that knows the gaps, devices offline 5% of the time. This replaces the three columns "no delay" above.

| K | 30 devices | 100 devices | 300 devices |
|---|---|---|---|
| 1 | 6.5 [6.1, 7.0] | 3.8 [3.6, 4.0] | 2.3 [2.1, 2.5] |
| 2 | 9.7 [9.1, 10.3] | 6.0 [5.7, 6.2] | 3.1 [2.9, 3.3] |
| 5 | 16.1 [15.3, 17.0] | 10.1 [9.8, 10.5] | 5.9 [5.7, 6.2] |
| 10 | 24.3 [23.3, 25.4] | 16.7 [16.3, 17.2] | 10.8 [10.4, 11.3] |
| 20 | 35.9 [34.7, 37.3] | 27.4 [26.8, 28.1] | 20.7 [19.9, 21.4] |
| 50 | 54.4 [52.7, 56.1] | 46.4 [45.6, 47.3] | 39.7 [38.8, 40.6] |
| Chance | 3.3 | 1.0 | 0.3 |

## By the number of missed bundles, with better training

50 linked records. Each number is that of the best of the three attackers that know the gaps. This replaces the three rows "Off, 5%" above.

| Devices | Never missed a bundle | Missed 2% to 10% | Missed over 10% |
|---|---|---|---|
| 30 | 4.4 [3.4, 5.6] | 77.2 [75.5, 79.0] | 98.4 [97.7, 99.1] |
| 100 | 0.7 [0.5, 0.9] | 64.8 [63.7, 65.9] | 98.2 [97.8, 98.6] |
| 300 | 0.0 [0.0, 0.0] | 53.3 [52.1, 54.4] | 96.6 [96.1, 97.1] |

- **The gain is in the middle group.** For devices that miss 2% to 10% of their bundles it is 2.9, 6.6 and 8.5 points.
- **Devices that never miss a bundle** are as safe as before.

## What changes and what does not

- **Item 10 holds.** The rates are 36.1 to 54.4, instead of 33.0 to 52.8. The lowest lower end of an interval is 35.2, against the 10 of the prediction.
- **Item 11 holds.** The highest rate is 0.7, as before.
- **The other 18 predictions** do not rest on these three attackers in this cell.
- **The delay setting.** For those cells the attackers learned from runs of 3.7 days. Runs of more than 7 days did not change the two rows tested, both with 30 devices. One of them has the highest of the 252 results. See `RESULTS_H5.md`. Those cells were not run again.
- **Confidence.** `results/H_checks/linkconf.txt` has the confidence of the attackers of H2. For these three in this cell, Table 3 of `gapweights.txt` replaces it. With 100 devices and K = 10, the most confident 10% of the passive observer's guesses are right 60.9% of the time, instead of 56.6%.
- **H4.** It compares its rates with those of H2. The smallest difference at K = 10 is 72.5 points instead of 74.3, and at K = 50 45.6 instead of 47.2. Its conclusions do not change.
- **The paper.** Version 185 of the Protocol paper has the rates of H2 as they were.
