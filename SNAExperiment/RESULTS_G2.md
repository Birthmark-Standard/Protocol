# Results of G2: linked photos and the delay setting

## In short

- **All twelve predictions hold.** They and their rules were fixed before the run.
- **The delay setting keeps linked photos under the limit.** An attacker that knows 50 photos of one phone and watches for a week names it 5.8% of the time with 31 phones, 3.0% with 103 and 1.1% with 308. The limit is 10%.
- **Without the setting, linked photos are exposed.** The same attacker is right 49%, 39% and 31% of the time.
- **The cause is missed bundles.** A phone that never misses a bundle cannot be found, not even with 50 photos and a week. A phone that is offline cannot be the source of a photo published just then, and that rules it out.
- **The risk is uneven.** Phones that miss over 10% of their bundles carry most of it. With the delay setting they are at 20.4%, 10.9% and 5.3%.
- **The setting costs time.** The mean time to publication goes from about 1.8 to 7.3 hours.

## The run

- **Code and predictions.** Commit 074600a. `PREDICTIONS_G2.md` last changed in that commit, before the run. Sam skipped the dry run.
- **Cells and runs.** 17 cells, 3,160 runs: 100 per cell for 1 day, 30 for 7 days, and 40 for the observer of every link.
- **Seeds.** Evaluation seeds: SHA-256 of `sna-g|R=<R>|run=<run id>`.
- **Machine.** Sam's Windows 11 machine, 2 to 20 workers by the memory that a cell needs, Python 3.15.2, numpy 2.5.5, scipy 1.18.1.
- **Time.** 2.6 hours for the runs and 6 minutes for the models. The largest run needed 15.0 GB.
- **Tables.** `results/G2/tables/g.md` and `g.json`.
- **Checks.** Every job has its runs, under the configuration that was committed. The run log has no errors.

## The predictions

`python judge_g2.py results/G2` prints every number behind this table.

| Item | Verdict | Key figures |
|---|---|---|
| 1. Phones that never miss a bundle: linked photos add nothing | Holds | 0.77 to 1.12 times a guess in 54 rates |
| 2. The attack works on the hourly default | Holds | 49.0%, 38.7% and 30.6% at R = 30, 100 and 300 |
| 3. The limit holds with the delay setting on | Holds | 120 of 120 verdicts pass. The highest rate is 3.0% |
| 4. It also holds in a crowd of 31 phones | Holds | 60 of 60. The highest is 6.3% [5.4, 7.3] |
| 5. It also holds when phones are offline 20% of the time | Holds | 120 of 120. The highest is 6.0% |
| 6. The delay setting beats the hourly default | Holds | 48 of 48, by 5 to 50 times |
| 7. Knowing which bundles a phone missed is what helps | Holds | 8 of 8 |
| 8. A larger crowd helps | Holds | 4 of 4 |
| 9. Faster publication costs protection for linked photos | Holds | 8 of 8 |
| 10. The hourly mark helps against a content server | Holds | 4 of 4 |
| 11. The risk sits with phones that miss many bundles | Holds | 6 of 6 |
| 12. Seeing every link adds nothing here | Holds | 8.8% against 16.1% at K = 20 |

## How often is a phone named?

Unless stated otherwise, the attacker is the passive observer that knows which bundles each phone missed, and phones are offline 5% of the time.

**A week of watching**

| K linked photos | Hourly, 103 phones | Hourly, 308 phones | Delay on, 103 phones | Delay on, 308 phones |
|---|---|---|---|---|
| 1 | 3.0% | 1.3% | 1.4% | 0.4% |
| 5 | 6.4% | 3.5% | 1.2% | 0.5% |
| 10 | 11.6% | 6.9% | 1.4% | 0.6% |
| 20 | 20.6% | 13.7% | 2.1% | 0.9% |
| 50 | 38.7% [37.7, 39.8] | 30.6% [30.1, 31.2] | 3.0% [2.7, 3.3] | 1.1% [0.9, 1.3] |
| *A plain guess* | *1.0%* | *0.3%* | *1.0%* | *0.3%* |

**50 linked photos, a week of watching**

| Phones offline | Setting | 31 phones | 103 phones | 308 phones |
|---|---|---|---|---|
| Never | Hourly | 3.3% | 1.0% | 0.3% |
| 5% of the time | Hourly | 49.0% [46.2, 51.4] | 38.7% [37.7, 39.8] | 30.6% [30.1, 31.2] |
| 5% of the time | Delay on | 5.8% [4.8, 6.7] | 3.0% [2.7, 3.3] | 1.1% [0.9, 1.3] |
| 20% of the time | Hourly | 81.6% [78.8, 84.1] | 75.2% [73.8, 76.5] | 69.9% [69.0, 70.9] |
| 20% of the time | Delay on | **12.1% [10.6, 13.6]** | 5.9% [5.3, 6.5] | 3.3% [3.1, 3.5] |

In the first row the attacker is the passive observer. No bundle is missed there, so there is nothing more to know.

**One combination is over the limit:** 31 phones that are offline 20% of the time. The predictions left it open and it carries no verdict.

## Who is at risk

50 linked photos, a week of watching, phones offline 5% of the time on average.

| Bundles missed | Share of phones | Hourly, 103 phones | Delay on, 31 phones | Delay on, 103 phones | Delay on, 308 phones |
|---|---|---|---|---|---|
| Under 2% | 41% | 3.0% | 0.3% | 0.0% | 0.0% |
| 2% to 10% | 43% | 51.1% | 5.8% | 3.0% | 0.6% |
| Over 10% | 16% | 93.5% | **20.4% [16.4, 25.1]** | **10.9% [9.1, 12.6]** | 5.3% [4.4, 6.3] |

The limit was set on the average over all phones, so these groups have no verdict of their own. Read against the same 10%, the last group is over it with 31 phones, at it with 103, and under it with 308.

## The fix: 24-hour marks for phones that are often offline

With marks 24 hours apart in place of 12, more phones have sent something before every mark, so a missed bundle rules out fewer of them. `check_g2.py` tests it on scratch seeds, 12 runs of a week per cell, both versions on the same photos. It carries no prediction.

50 linked photos, the passive observer that knows the gaps:

| Phones | Offline | All phones, 12 h | All phones, 24 h | Missed over 10%, 12 h | Missed over 10%, 24 h |
|---|---|---|---|---|---|
| 31 | 5% | 7.8% [5.9, 9.9] | 3.4% [2.3, 4.4] | 17.7% [9.5, 27.4] | 7.0% [2.0, 11.1] |
| 31 | 20% | 12.8% [10.9, 14.7] | 6.2% [4.6, 7.6] | 19.6% [16.3, 23.1] | 9.2% [6.7, 11.9] |
| 103 | 5% | 3.0% [2.3, 3.6] | 1.2% [0.9, 1.4] | 10.3% [7.4, 13.8] | 3.3% [1.5, 5.1] |
| 103 | 20% | 6.0% [5.1, 6.9] | 1.9% [1.3, 2.5] | 9.8% [8.4, 11.1] | 3.0% [2.2, 3.9] |

- **It cuts the risk to between a third and a half.** With 103 phones even the phones that miss the most bundles are far under 10%.
- **The price is time.** The mean time to publication goes from about 7 to 13 or 14 hours.
- **Proposal, for Sam to decide.** Offer two steps in the delay setting, 12 and 24 hours. The app can count its own missed bundles and suggest 24 hours to a phone that misses more than 10%. Nobody else has to know. If this is adopted, it needs its own predictions and a full run.
- **What to watch.** A phone on 24-hour marks publishes only at every second 12-hour mark. The crowd at a mark is the phones that could have published then. The test above had every phone on the same setting.

## Latency against protection

20 linked photos, a week of watching, phones offline 5% of the time. The time is the median from photo to publication, at 103 phones.

| Bundles, marks and batches | Time to publication | Data a day | 31 phones | 103 phones | 308 phones |
|---|---|---|---|---|---|
| Every 15 minutes | 49 min | 2.5 MB | 36.6% | 26.9% | 20.3% |
| Every 30 minutes | 72 min | 1.3 MB | 37.8% | 28.0% | 20.9% |
| Bundles every 30 minutes, marks and batches every hour (locked) | 88 min | 1.3 MB | 29.7% | 20.6% | 13.7% |
| Delay setting on | 7.2 hours | 1.3 MB | 5.2% | 2.1% | 0.9% |

- **A larger crowd pays for speed.** 308 phones on the 15-minute schedule are named as often as 103 phones on the locked one: 20.3% against 20.6%.
- **15 minutes protects as well as 30 minutes** and publishes 23 minutes sooner, for twice the data. So if the schedule gets faster, going straight to 15 minutes is the better step.
- **None of the hourly or faster schedules protects linked photos.** That stays the job of the delay setting.

## The hourly mark

A compromised content server, 50 linked photos, a week of watching:

| | 31 phones | 103 phones | 308 phones |
|---|---|---|---|
| With the mark | 30.5% | 20.5% | 14.0% |
| Without the mark | 51.6% | 32.2% | 21.2% |

## What G2 does not show

- **How phones really miss bundles.** Everything here rests on the assumed offline pattern: 5% or 20% of the time, in outages of 2 hours on average. The phone test gives the real one. It is now the most important open input.
- **Who uses the setting.** If only some phones use it and the attacker learns which, the crowd is those phones. The column for 31 phones shows that case.
- **A watcher that loses the trail.** The attacker here follows every phone for the whole week. A change of address breaks that, and lowers the rates.

## Files

- `results/G2/`: tables, `run_info.json`, `run_log.txt`, `versions_before_run.txt` and the output of `judge_g2.py`. The raw files are on Sam's machine.
- `results/G2_checks/marks.txt`: the output of `check_g2.py`.


## Addendum: the 24-hour step needs one setting for all

This section was appended after the results above were written. It corrects the proposal in "The fix: 24-hour marks".

That test had every phone on 24-hour marks. The proposal was different: 12 hours for most phones, and 24 for those that miss many bundles. An attacker that follows the phones sees who misses bundles, so it can work out who is on 24 hours. Those phones then hide only among each other.

A scratch sample of both ways shows the effect. 50 linked photos, a week of watching, phones offline 5% of the time, 40 runs per cell. The rates are for the phones that missed over 10% of their bundles.

| Phones | 12 hours for all (G2) | 24 hours only for these phones | 24 hours for all |
|---|---|---|---|
| 31 | 20.4% [16.4, 25.1] | 24.7% [20.8, 28.8] | 12.2% [9.5, 15.1] |
| 103 | 10.9% [9.1, 12.6] | 8.0% [6.4, 9.7] | 4.9% [3.6, 6.2] |

So the 24-hour step protects these phones only when everyone who uses the delay setting has it. G6 tests both ways in full (`PREDICTIONS_G6.md`).
