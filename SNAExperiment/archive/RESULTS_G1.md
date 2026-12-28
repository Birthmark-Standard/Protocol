# Results of G1: the bundle holds

## In short

- **The bundle passes the pass bar for all eight attackers at R = 100 and at R = 300.** The items and the bar were fixed before the run.
- **The busiest phones are hidden.** At R = 100 the passive observer names the top 1% on 1.21% of their records. A plain guess is right on 0.97%. Under the F mechanism the figure is 61.12%, and with no mechanism 60.50%.
- **Being an insider does not help.** At R = 100 and 300 no compromised component does better than the passive observer.
- **The hourly mark is needed.** Without it a compromised content server is right three to four times as often as a plain guess.
- **Eight of nine predictions hold.** Item 9 fails on one part: a few very busy phones had photos still waiting when their run ended. The cause is known and there is a fix to test.
- **Ten phones are too few on their own.** System decoys close that gap, as predicted.

G1 tests one record at a time, with filler that no party can recognize. G2 tests linked records. G3 tests the filler.

## The run

- **Code and predictions.** Commit 2a23d9d. `PREDICTIONS_G1.md` last changed in that commit, before the run.
- **Cells and runs.** 14 cells at R = 10, 30, 100 and 300. 400 runs per cell, and 1,000 for `G1_bundle_mixed` at R = 100. 23,000 runs in total.
- **Seeds.** Evaluation seeds: SHA-256 of `sna-g|R=<R>|run=<run id>`. Models from 2,200,000,000.
- **Machine.** Sam's Windows 11 machine, 20 workers, Python 3.15.2, numpy 2.5.5, scipy 1.18.1.
- **Time.** 4.1 hours for the runs and 5 minutes for the models. Peak memory was 1.15 GB per worker.
- **Tables.** `results/G1/tables/g.md` and `g.json`.
- **Checks.** Every job has its runs. The configuration of every job is the same as in the dry run. The run log has no errors.

## The predictions

`python judge_g1.py results/G1` prints every number behind this table.

| Item | Verdict | Key figures |
|---|---|---|
| 1. The new scorer agrees with F1 | Holds | 1 of 28 comparisons misses, 2 are allowed |
| 2. The bundle passes the pass bar | Holds | 16 of 16 verdicts are "pass" |
| 3. The control fails the pass bar | Holds | 46% to 56% at R = 100, 23% to 28% at R = 300 |
| 4. Over all devices, near a plain guess | Holds | 0.96 to 1.14 times a guess in 48 comparisons. The limit was 1.5 |
| 5. No insider does better | Holds | 12 of 12 |
| 6. The bundle beats the F mechanism | Holds | 4 of 4, with the intervals far apart |
| 7. The hourly mark closes both leaks | Holds | 10 of 10 |
| 8. Ten devices | Holds | 14.28% without system decoys, 1.01% with them |
| 9. The cost | Fails | 9 of 12 checks hold. The three misses are records not published by the end of a run |

## Item 2: the pass bar

The records of the top 1% of devices. The limit is five times a plain guess: 4.85% at R = 100 and 1.62% at R = 300.

| Attacker | R = 100 | R = 300 |
|---|---|---|
| Passive observer | 1.21% [0.46, 2.13] | 0.25% [0.02, 0.62] |
| Observer of every link | 0.79% [0.23, 1.52] | 0.37% [0.09, 0.72] |
| First hop | 1.12% [0.45, 2.01] | 0.30% [0.05, 0.65] |
| Credential processor | 1.22% [0.47, 2.18] | 0.10% [0.02, 0.22] |
| Gatekeeper | 0.98% [0.34, 1.86] | 0.10% [0.02, 0.21] |
| Combined | 1.12% [0.44, 2.04] | 0.10% [0.02, 0.21] |
| Content server | 0.85% [0.43, 1.51] | 0.24% [0.13, 0.37] |
| Validator | 1.04% [0.56, 1.62] | 0.38% [0.10, 0.78] |
| *A plain guess* | *0.97%* | *0.32%* |

The groups hold 842 devices at R = 100 and 1,072 at R = 300. The highest upper end is 2.18% at R = 100 and 0.78% at R = 300. Both are less than half of the limit.

## The passive observer, by crowd size and group

No system decoys, mixed population.

| R | Group | Plain guess | No mechanism | F mechanism | Bundle |
|---|---|---|---|---|---|
| 10 | All | 10.00% | 41.48% | 34.81% | 11.05% [9.99, 12.21] |
| 30 | All | 3.23% | 21.52% | 17.75% | 3.22% [2.80, 3.71] |
| 100 | All | 0.97% | 11.59% | 9.87% | 1.06% [0.96, 1.18] |
| 300 | All | 0.32% | 5.91% | 4.87% | 0.35% [0.29, 0.41] |
| 100 | Top 1% | 0.97% | 60.50% | 61.12% | 1.21% [0.46, 2.13] |
| 100 | Top 5% | 0.97% | 36.36% | 35.11% | 1.29% [0.89, 1.72] |
| 100 | Other 95% | 0.97% | 3.69% | 1.82% | 0.99% [0.92, 1.06] |
| 300 | Top 1% | 0.32% | 36.08% | 37.18% | 0.25% [0.02, 0.62] |
| 300 | Top 5% | 0.32% | 19.75% | 17.79% | 0.38% [0.18, 0.63] |
| 300 | Other 95% | 0.32% | 1.39% | 0.65% | 0.33% [0.29, 0.38] |

The F mechanism helps the other 95% and does nothing for the top 1%. The bundle brings every group to a plain guess. At R = 10 and 30 the top 1% holds too few devices for a tight interval.

## Item 7: what the hourly mark does

All records, mixed population, no system decoys.

| Attacker | R | With the mark | Without the mark | Without, times a guess |
|---|---|---|---|---|
| Content server | 10 | 10.84% | 29.14% | 2.9 |
| Content server | 30 | 3.13% | 10.70% | 3.3 |
| Content server | 100 | 0.97% | 3.41% | 3.5 |
| Content server | 300 | 0.33% | 1.19% | 3.7 |
| Observer of every link | 10 | 14.28% | 25.11% | 2.5 |
| Observer of every link | 30 | 3.36% | 6.17% | 1.9 |

## Item 8: ten phones

At R = 10 the observer of every link is right on 14.28% of records [13.00, 15.57]. A guess is 10%. For the top 5% of devices it is 25.53% [18.39, 32.79]. With 103 system decoys the rates are 1.01% and 1.60%, against a guess of 0.91%.

At R = 30 it is 3.36% [2.93, 3.82] against 3.23%. This supports system decoys at launch, until about 30 phones are active.

## Item 9: the queue of very busy phones

**What failed.** At most 1 record in 1,000 may be unpublished when its run ends. The shares are 1.0, 2.8 and 4.6 in 1,000 at R = 30, 100 and 300. The other nine checks hold: 88 minutes to publication, 118 for the top 1%, 1.33 MB and 960 credential checks a day.

**Why.** A phone sends at most 20 photos per bundle, which is 40 an hour. A phone that takes more than that for hours builds a queue. A few queues outlast the run. W0 has no such phones and no unpublished record.

**It does not change item 2.** Unpublished records are not scored, so they were checked.

- **R = 100.** If all 878 were records of the top 1% and all were named, the passive observer's rate would be 4.47%, still under the 4.85% limit.
- **R = 300.** `check_g1.py late` gives the runs 12 more hours, so that these photos are published and scored. The passive observer, the validator, the gatekeeper and the content server named 0 of 1,053 such photos. They come from 19 phones and 44 pairs of phone and batch. More than one in four would have to be named to bring the top 1% up to the limit.

**G1's run understates the wait of the busiest phones.** Each run starts with empty queues and lasts part of a day. `check_g1.py queue` follows 20,600 phone-days on scratch seeds:

| Bundle | Data per day | Mean, all photos | Mean, busiest 1% of phones | Photos over 3 hours | Phones with a photo over 3 hours |
|---|---|---|---|---|---|
| 60 packets every 30 minutes (locked) | 1.33 MB | 91 min | 150 min | 1.58% | 0.67% |
| 90 packets every 30 minutes | 2.0 MB | 86 min | 100 min | 0.40% | 0.22% |
| 120 packets every 30 minutes | 2.7 MB | 86 min | 92 min | 0.15% | 0.08% |
| 60 packets every 15 minutes | 2.7 MB | 78 min | 85 min | 0.15% | 0.08% |
| 30 packets every 15 minutes | 1.33 MB | 83 min | 144 min | 1.52% | 0.63% |

3.4% of phones have an hour with more than 40 photos. About 0.03% take more than 960 a day, which is more than the locked bundle can ever carry. The queues of all other phones empty again.

**The fix to test.** 60 packets every 15 minutes with the hourly mark. It cuts photos over 3 hours by about ten times and shortens the wait for everyone. It costs twice the data. It is already in the G4 plan as `G4_bundle15`, at R = 100 and 300. The design stays as locked until G4 has measured its privacy.

## Item 1: the one miss

The validator at R = 300 in `G1_none_w0_decoys` is 1.43% [1.39, 1.48], against F1's 1.57% [1.49, 1.64]. `check_g1.py scorer` traces it. On the same 40 runs, F1's scorer gives 1.526% and the new one 1.531%. On 600 fresh runs the new one gives 1.42% and 1.45%. F1's figure came from 100 runs and was high by chance. The dry run's misses for the passive observer do not return: 1.36% against F1's 1.33%.

## Reported without a prediction

**System decoys at R = 100 and 300.** With the bundle they add 103 identities to the crowd and nothing more. The passive observer's rate goes from 1.06% to 0.46% at R = 100, and a guess goes from 0.97% to 0.49%. At R = 300 it goes from 0.35% to 0.22%, and a guess from 0.32% to 0.24%. The design does not need them at that size.

**How sure can the attacker be.** This is the "right" rate: of the records attributed to a phone, the share that are its own. Over all phones the passive observer is right on 1.02% at R = 100. For the top 1% it is 6.63% [6.01, 7.40]. This is not a leak. A busy phone owns a larger share of the records in a batch, so a random name is also right more often: 6.9% in a scratch sample of 400 runs. For comparison, the F mechanism gives 11.28% there.

**All bundle cells.** The tables hold 384 rates for the four bundle cells. Ten have an interval wholly above a plain guess. Eight are at R = 10. The other two are one result, the validator at R = 30 in W0, at 1.05 times a guess. About ten are expected by chance alone. The leak of the observer of every link at R = 10 is the only large one.

## What G1 does not show

- **Linked records.** If the attacker knows that several records come from one phone, its evidence adds up. That is G2.
- **Filler.** G1 assumes that no party can tell filler from real packets, except C. That is G3. The control shows the price if it is wrong: 46.21% for the top 1% at R = 100.
- **Phones that miss bundles.** Every phone here is always on and always on time. Real phones limit background work. That needs the phone test, and G2 with offline gaps.
- **Behavior outside the model.** The population is F1's: lognormal rates, sessions for 20% of phones, and a daily factor.

## Next

1. **G3, the filler test.** All of G1 rests on it.
2. **G2, linked records.** It needs Sam's limit for them first.
3. **G4, interval and size,** with `G4_bundle15` as the candidate for the queue.

## Files

- `results/G1/`: tables, `run_info.json`, `run_log.txt`, `versions_before_run.txt`. The log and the versions file are UTF-16, the default of Windows PowerShell. The raw files are on Sam's machine.
- `results/G1/judge_g1.txt`: the output of `judge_g1.py`.
- `results/G1_checks/`: the output of `check_g1.py`.
