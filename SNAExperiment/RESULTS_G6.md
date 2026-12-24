# Results of G6: one 24-hour delay setting for everyone

## In short

- **All five predictions hold.** They and their rules were fixed before the run.
- **24 hours for everyone who uses the setting keeps linked photos well under the limit,** in every case tested. The highest rate is 5.9% [5.4, 6.4], with 31 phones that are offline 20% of the time. With 12 hours that case was at 12.1%. The limit is 10%.
- **It protects the phones that are offline most.** With 103 phones those that missed over 10% of their bundles go from 10.9% to 6.4%, and with 308 phones from 5.3% to 2.3%.
- **A second step for some phones does worse.** It cuts the crowd in two, and each part hides only among its own.
- **The price is time.** The mean time from photo to publication goes from about 7 to 13 or 14 hours.
- **One group stays above 10%:** with 31 phones, those that missed over 10% of their bundles, at 13.0% [10.8, 15.0].

**Recommendation.** The delay setting has one length, 24 hours. It replaces the 12-hour setting.

## The run

- **Code and predictions.** Commit 6e14457. `PREDICTIONS_G6.md` last changed in that commit, before the run. Sam skipped the dry run.
- **Cells and runs.** 4 cells at 3 crowd sizes, 920 runs of 7 days each.
- **Seeds.** Evaluation seeds: SHA-256 of `sna-g|R=<R>|run=<run id>`.
- **Machine.** Sam's Windows 11 machine, 3 to 12 workers by the memory that a cell needs, Python 3.15.2, numpy 2.5.5, scipy 1.18.1.
- **Time.** 35 minutes for the runs and 4 minutes for the models. The largest run needed 13.3 GB.
- **Tables.** `results/G6/tables/g.md` and `g.json`.
- **Checks.** Every job has its runs, under the configuration that was committed. The run log has no errors.

## The predictions

`python judge_g6.py results/G6` prints every number behind this table.

| Item | Verdict | Key figures |
|---|---|---|
| 1. The limit holds with 24-hour marks for everyone | Holds | 144 of 144 verdicts pass |
| 2. With 103 phones and more it also holds for the phones that miss the most | Holds | 8 of 8, at 1.8% to 6.4% |
| 3. 24 hours beat 12 hours | Holds | 12 of 12, by 1.4 to 3.0 times |
| 4. One setting for all beats a second step for some | Holds | 14 of 14 |
| 5. The price in time | Holds | 13.1 to 14.8 hours |

## The three ways side by side

50 linked photos, a week of watching, the passive observer that knows the gaps. *12 hours* is G2's cell. In the *split*, phones that miss over 10% of their bundles have 24 hours and the others 12.

**Phones offline 5% of the time on average**

| Phones | Group | 12 hours for all | Split | 24 hours for all |
|---|---|---|---|---|
| 31 | All | 5.8% | 8.8% | **4.0% [3.6, 4.4]** |
| 31 | Missed 2% to 10% | 5.8% | 10.5% | 4.4% [3.6, 5.1] |
| 31 | Missed over 10% | 20.4% | 25.3% | 13.0% [10.8, 15.0] |
| 103 | All | 3.0% | 3.4% | **1.6% [1.4, 1.8]** |
| 103 | Missed 2% to 10% | 3.0% | 4.4% | 1.4% [1.1, 1.7] |
| 103 | Missed over 10% | 10.9% | 9.5% | 6.4% [5.5, 7.3] |
| 308 | All | 1.1% | 1.2% | **0.5% [0.4, 0.6]** |
| 308 | Missed 2% to 10% | 0.6% | 1.6% | 0.3% [0.2, 0.4] |
| 308 | Missed over 10% | 5.3% | 3.2% | 2.3% [1.7, 2.9] |

**Phones offline 20% of the time on average**

| Phones | Group | 12 hours for all | Split | 24 hours for all |
|---|---|---|---|---|
| 31 | All | 12.1% | 9.8% | **5.9% [5.4, 6.4]** |
| 31 | Missed 2% to 10% | 1.5% | 14.3% | 1.6% [1.1, 2.3] |
| 31 | Missed over 10% | 19.8% | 9.7% | 9.1% [8.3, 10.0] |
| 103 | All | 5.9% | 4.1% | **2.4% [2.2, 2.6]** |
| 103 | Missed 2% to 10% | 0.3% | 5.7% | 0.2% [0.1, 0.4] |
| 103 | Missed over 10% | 9.8% | 4.3% | 3.9% [3.5, 4.3] |
| 308 | All | 3.3% | 1.7% | **1.1% [1.0, 1.2]** |
| 308 | Missed 2% to 10% | 0.1% | 2.1% | 0.0% [0.0, 0.1] |
| 308 | Missed over 10% | 5.5% | 1.9% | 1.9% [1.6, 2.1] |

Phones that missed under 2% are at 1.2% or less in every column.

**What the split does.** It moves the risk to the smaller part. When phones are offline 5% of the time, few phones miss over 10%, and they gain little or lose. When phones are offline 20% of the time, few phones miss under 10%, and those lose: from 1.5% to 14.3% with 31 phones.

## What is left

**31 phones, and the phones among them that are often offline.** 13.0% is above 10%. The limit was set on the average over all phones, and that is met at 4.0%. For this group a larger crowd is what helps: the same phones are at 6.4% among 103. System decoys at launch would add to the crowd, if they use the setting too and copy real gaps. That is not tested.

## What G6 does not show

- **How phones really miss bundles.** The offline pattern is an assumption until the phone test.
- **Few users of the setting.** If the attacker learns who uses it, the crowd is those phones. 31 phones stand for that case.
- **Compromised content servers, and the observer of every link.** G6 has the passive observer and the validator. In G2 the content server did no better than they did with the setting on.

## Files

- `results/G6/`: tables, `run_info.json`, `run_log.txt`, `versions_before_run.txt` and the output of `judge_g6.py`. The raw files are on Sam's machine.
