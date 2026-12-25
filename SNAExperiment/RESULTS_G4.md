# Results of G4: interval, size and cost

## In short

- **All seven predictions hold.** They and their rules were fixed before the run.
- **A faster schedule is as safe for single photos.** All seven schedules pass the pass bar for all eight attackers, at R = 100 and 300. Over all records they are at 0.90 to 1.13 times a plain guess.
- **30 packets every 15 minutes is the best trade.** With marks and registry batches every 15 minutes too, photos publish after 51 minutes on average in place of 88. The data and the checks stay the same: 1.33 MB and 960 a day.
- **The schedule sets the waiting time, and the crowd does not.** 103 and 308 phones differ by less than a minute.
- **Bundles every 60 minutes halve the data,** and photos wait 110 minutes, the busiest phones 215.
- **Filler bundles cannot be left out to save data.** A phone that sends only bundles with photos is named three times as often as by a guess, and the pass bar fails.

**Recommendation.** Change the locked schedule to 30 packets every 15 minutes, with marks and registry batches every 15 minutes. The conditions are below.

## The run

- **Code and predictions.** Commit 081f916. `PREDICTIONS_G4.md` last changed at ee028f4, before the run. Sam skipped the dry run.
- **Cells and runs.** 12 cells, 13,600 runs: 1,000 per schedule at R = 100 and 400 at R = 300, 400 for the size cells, 1,000 for the skip cells.
- **Seeds.** Evaluation seeds: SHA-256 of `sna-g|R=<R>|run=<run id>`.
- **Machine.** Sam's Windows 11 machine, 8 to 20 workers by the memory that a cell needs, Python 3.15.2, numpy 2.5.5, scipy 1.18.1.
- **Time.** 7.0 hours for the runs and 6 minutes for the models. The largest run needed 5.3 GB.
- **Tables.** `results/G4/tables/g.md` and `g.json`.
- **Checks.** Every job has its runs, under the configuration that was committed. The run log has no errors.

## The predictions

`python judge_g4.py results/G4` prints every number behind this table.

| Item | Verdict | Key figures |
|---|---|---|
| 1. The faster schedules pass the pass bar | Holds | 64 of 64 |
| 2. Over all devices, every schedule is near a plain guess | Holds | 0.90 to 1.13 times a guess in 112 rates |
| 3. The schedule sets the waiting time | Holds | 14 of 14 in their ranges |
| 4. The size of the crowd does not | Holds | 0.0 to 0.7 minutes apart |
| 5. The data follows the number of packets | Holds | 16 of 16 |
| 6. Bundles every 15 minutes shorten the queue of the busiest phones | Holds | 118 to 87 minutes, and 123 to 87 |
| 7. Leaving out filler bundles gives phones away | Holds | 4 of 4 |

## The schedules side by side

103 phones. The 308-phone figures are within 1 minute on average, and within 5 for the top 1%. The last column is the highest rate of any attacker on the records of the top 1%. The limit is 4.85%.

| Packets | Bundles every | Publishes every | Mean wait | 95% of photos within | Top 1% of phones, mean | Data a day | Gatekeeper checks per phone a day | Top 1% named, highest |
|---|---|---|---|---|---|---|---|---|
| 60 (locked) | 30 min | Hour | 88 min | 120 min | 118 min | 1.33 MB | 960 | 1.79% [0.78, 3.02] |
| 60 | 15 min | Hour | 78 min | 106 min | 87 min | 2.66 MB | 1,920 | 1.73% [0.92, 2.67] |
| 60 | 60 min | Hour | 110 min | 175 min | 215 min | 0.67 MB | 480 | 0.95% [0.49, 1.74] |
| 120 | 60 min | Hour | 102 min | 145 min | 131 min | 1.33 MB | 960 | 0.86% [0.45, 1.40] |
| 60 | 30 min | 30 min | 73 min | 94 min | 103 min | 1.33 MB | 960 | 0.91% [0.35, 1.58] |
| 60 | 15 min | 15 min | 49 min | 64 min | 58 min | 2.66 MB | 1,920 | 1.56% [0.50, 3.00] |
| **30** | **15 min** | **15 min** | **51 min** | **67 min** | **83 min** | **1.33 MB** | **960** | **1.00% [0.20, 2.25]** |
| 30 | 30 min | Hour | 96 min | 164 min | 203 min | 0.67 MB | 480 | 1.81% [0.40, 3.52] |
| 90 | 30 min | Hour | 86 min | 118 min | 105 min | 2.00 MB | 1,440 | 1.90% [0.29, 4.22] |

- **Most of the wait is the hourly mark and batch.** Bundles every 15 minutes alone save 10 minutes. When the marks and batches follow, they save 37.
- **Smaller and more often is better than larger and less often.** 30 packets every 15 minutes, 60 every 30 and 120 every 60 carry the same number of photos. They publish after 51, 73 (or 88 with hourly batches) and 102 minutes.

## Leaving out filler bundles

R = 100, all records, the attackers that know which bundles were left out. A plain guess is 0.97%.

| Bundles without a photo that are not sent | Data a day | Passive observer | Validator | Top 1% of phones, highest |
|---|---|---|---|---|
| None | 1.33 MB | 1.00% | 0.98% | 1.79% |
| 20% | 1.22 MB | 1.37% [1.26, 1.48] | 1.30% [1.22, 1.39] | 1.82%, passes |
| 50% | 1.04 MB | 2.15% [2.03, 2.28] | 2.07% [1.96, 2.17] | 3.72%, undecided |
| 100% | 0.76 MB | 2.93% [2.77, 3.12] | 3.05% [2.90, 3.21] | 8.18% [6.55, 10.05], fails |

Even leaving out one in five is measurable, and this is for one photo at a time. For linked photos a missed bundle counts far more (`RESULTS_G2.md`).

## The 15-minute schedule where G4 did not look

`check_g4.py` tests 30 packets every 15 minutes in five more places, on scratch seeds. It carries no prediction.

**10 and 30 phones** (200 runs each, no system decoys). Every attacker is near a plain guess: at most 1.20 times with 10 phones (the observer of every link, 11.95% [10.51, 13.36]) and at most 1.11 times with 31.

**The filler test** (80 runs, R = 100). No party tells a packet: 0.497 to 0.500. The bundle scores of the parties with one role are at 0.498 to 0.503. The node with every role is at 0.505 [0.503, 0.507]. It names nobody better than a guess.

**Whole days** (20,600 phone-days):

| Schedule | Mean wait | Top 1% of phones, mean | Photos over 3 hours |
|---|---|---|---|
| Locked | 91 min | 151 min | 1.19% |
| 30 packets every 15 minutes | 61 min | 122 min | 0.94% |
| 60 packets every 15 minutes | 55 min | 60 min | 0.01% |

This check counts the schedule only and leaves out one of the batches of the 15-minute schedules, so it puts them about 6 minutes too high. The order is what counts.

**The 24-hour delay setting on top of it** (20 runs of a week, phones offline 5% of the time, 50 linked photos). It protects as well as on the locked schedule:

| Phones | Group | 15-minute schedule | Locked schedule (G6) |
|---|---|---|---|
| 31 | All | 4.2% [3.0, 5.6] | 4.0% [3.6, 4.4] |
| 31 | Missed over 10% | 15.0% [9.4, 21.0] | 13.0% [10.8, 15.0] |
| 103 | All | 1.5% [1.1, 1.8] | 1.6% [1.4, 1.8] |
| 103 | Missed over 10% | 4.9% [3.3, 6.4] | 6.4% [5.5, 7.3] |

**Linked photos without the delay setting** (20 runs of a week, 103 phones, offline 5% of the time). With 20 linked photos 24.9% [23.6, 26.1] against 20.6% on the locked schedule, and with 50 linked photos 45.7% [44.2, 47.2] against 38.7%.

## What to choose

| | Locked | 30 packets every 15 minutes | 60 packets every 15 minutes |
|---|---|---|---|
| Mean wait | 88 min | 51 min | 49 min |
| Busiest 1% of phones over whole days | 151 min | 122 min | 60 min |
| Data and checks | 1.33 MB, 960 | 1.33 MB, 960 | 2.66 MB, 1,920 |
| One photo | Safe | Safe | Safe |
| 20 linked photos, a week, no delay setting, 103 phones | 20.6% | 24.9% | 26.9% |
| 50 linked photos, a week, the 24-hour setting, 103 phones | 1.6% | 1.5% | Not measured |

**30 packets every 15 minutes** is better than the locked schedule at no cost in data. 60 packets every 15 minutes adds one thing: it ends the queues of the busiest 1% of phones, for twice the data and twice the checks.

**The conditions.**

1. **Phones can send every 15 minutes in the background.** A missed bundle is what gives linked photos away. If phones manage 30 minutes reliably but not 15, the locked schedule is the safer one. Only the phone test can show it.
2. **Linked photos without the delay setting lose some protection.** 24.9% against 20.6%. Neither is safe. The delay setting is what protects them.

## What G4 does not show

- **How phones miss bundles.** Every phone in G4 is always on.
- **A schedule that changes.** If the schedule changes, every phone has to change together. A phone on another schedule stands out.

## Files

- `results/G4/`: tables, `run_info.json`, `run_log.txt`, `versions_before_run.txt` and the output of `judge_g4.py`. The raw files are on Sam's machine.
- `results/G4_checks/`: the output of `check_g4.py`.
