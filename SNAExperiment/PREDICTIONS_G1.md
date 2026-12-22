# Predictions for G1: does the bundle hold?

Written before any G1 run, the dry run included. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

G1 asks how often a single public registry record names its device under the fixed bundle, for every attacker, at four crowd sizes. It compares the bundle with the F mechanism and with no mechanism.

**The rules are also code.** `python judge_g1.py results/G1` reads the finished tables and prints HOLDS, FAILS or UNDECIDED for each item. Where this text and the code differ, the code decides.

## Parameters

| Parameter | Value |
|---|---|
| Bundle (the locked design, `GPLAN.md`) | 60 packets (20 submissions of 3 packets) every 30 minutes, from a random offset per device. Filler in every empty place, on the full path to C, F and I, checked by the validator, dropped by C. First in, first out. Second relays hold content, and C holds the verdict, to 35 minutes past the hour. Records publish on the hour. No partials, no rule 1, no device holds. |
| Population | Mixed: the F population (lognormal rates, 20% of devices with sessions, the daily factor). W0: one equal, constant rate. |
| R | 10, 30, 100 and 300: 10, 31, 103 and 308 real devices. |
| System decoys | None. The cells named `decoys` add 103. |
| Cells | `bundle`, `fmech` (the F mechanism) and `none` (no mechanism), each in the mixed population and in W0, each without and with system decoys. `control`: everyone recognizes filler. `no_mark`: the bundle without the hourly mark. 14 cells. |
| Attackers | Passive observer, observer of every link, first hop, credential processor, gatekeeper, combined, content server, validator. The observer of every link runs in the bundle cells only. |
| Runs per cell | 400, proposed. Sam sets the final number. |
| Seeds | The first 8 bytes of SHA-256 of `sna-g\|R=<R>\|run=<run id>`. Every cell at one R runs on the same seeds and windows, so real devices take the same photos in each. |
| Rates | Caught: the share of a device's records that are attributed to it, with a 95% interval that resamples whole runs. |
| Top 1% | Devices with more than 20.06 captures an hour, the cut point of the F1 groups. |
| A plain guess | One over the identities present: 10%, 3.2%, 0.97% and 0.32% without system decoys. |
| The pass bar | Five times a plain guess, on the records of the top 1%, for every attacker: 4.85% at R = 100 and 1.62% at R = 300. Pass: the whole interval is below. Fail: the whole interval is above. Otherwise undecided. |

## What the predictions rest on

- **F1's committed results** (`results/F1/TABLES_F.json`).
- **A scratch sample of every G1 cell:** 40 runs at R = 10, 30 and 100, and 16 at R = 300, on scratch seeds that no G run uses. It is called "the scratch sample" below. Its numbers are not results.

The scratch sample means that most items are expected to hold. That is stated openly. Their value is that they can still fail with ten times the runs, and that the rules were fixed first.

## 1. The new scorer agrees with F1

**Prediction.** `G1_none_w0_decoys` is F1's `F1_off_w0`, and `G1_fmech_mixed_decoys` is F1's `F1_main`, on new seeds and with new scoring code. For the seven attackers that both have, at R = 100 and 300, the G1 interval overlaps the F1 interval.

**Basis.** Tests show that the new scorer makes the old scorer's decisions on the same run. In the scratch sample, `G1_none_w0_decoys` gave 2.49% and 1.34% for the passive observer, against F1's 2.54% and 1.33%.

**Failure.** More than 2 of the 28 comparisons do not overlap. Two are allowed because 28 comparisons are read at once.

**Can fail.** Yes. If it does, no other item can be read.

## 2. The bundle passes the pass bar

**Prediction.** In the mixed population without system decoys (`G1_bundle_mixed`), all eight attackers pass at R = 100 and at R = 300.

**Basis.** In the scratch sample no attacker failed. Seven of eight passed at R = 100. The validator was undecided there, at 3.87% [0.00, 10.41]. At R = 300 all eight were undecided, because 16 runs are too few.

**Failure.** Any attacker fails the bar. If none fails but one or more stay undecided, the item is undecided and more runs are needed.

**Can fail.** Yes. The validator is the one to watch.

## 3. The control fails the pass bar

**Prediction.** When everyone recognizes filler (`G1_control`), all eight attackers fail the bar at R = 100 and at R = 300.

**Basis.** Scratch sample: 32% to 52% at R = 100 and 24% to 37% at R = 300.

**Failure.** Any attacker passes or stays undecided.

**Can fail.** Yes. If it does, the test cannot detect a failure, and item 2 counts for nothing.

## 4. Over all devices, every attacker is near a plain guess

**Prediction.** Under the bundle without system decoys, in both populations, at R = 30, 100 and 300, every attacker's rate over all records is at most 1.5 times a plain guess.

**Basis.** Scratch sample: 0.69 to 1.39 times a guess in 48 comparisons.

**Failure.** Any rate above 1.5 times a guess.

**Can fail.** Yes. The highest in the scratch sample was the validator at R = 100, at 1.39.

## 5. No insider does better than the passive observer

**Prediction.** In `G1_bundle_mixed` at R = 100 and 300, no insider's interval over all records lies wholly above the passive observer's.

**Basis.** Scratch sample: none did.

**Failure.** Any insider's interval lies wholly above.

**Can fail.** Yes. This is the paper's claim that one compromised component does no better than an outside observer.

## 6. The bundle beats the F mechanism

**Prediction.** In the mixed population without system decoys, at R = 100 and 300, the passive observer's rate under the bundle is below its rate under the F mechanism with the intervals apart, over all records and for the top 1%.

**Basis.** Scratch sample at R = 100: 0.95% against 8.92% over all records, and 0.00% against 61.51% for the top 1%.

**Failure.** Any of the four pairs of intervals overlaps.

**Can fail.** Yes, but it is not expected to.

## 7. The hourly mark closes both leaks

**Prediction.**

- **Content server.** At every R its rate over all records is lower with the mark than without it, with the intervals apart. Without the mark it is 2 to 5 times a plain guess.
- **Observer of every link.** At R = 10 and 30 its rate over all records is lower with the mark than without it, with the intervals apart.

**Basis.** Scratch sample: without the mark the content server is at 3.0, 3.1, 3.4 and 3.7 times a guess. The observer of every link falls from 22.3% to 14.3% at R = 10. At R = 30 it falls from 4.29% to 3.16%, and the intervals overlap at 40 runs.

**Failure.** Any part fails.

**Can fail.** Yes. The observer of every link at R = 30 is the least certain part.

## 8. Ten devices: a leak without launch decoys, none with them

**Prediction.** At R = 10 under the bundle, the observer of every link stays above a plain guess without system decoys: the lower end of its interval is above 10%. With 103 system decoys its rate is at most twice a guess (1.82%).

**Basis.** Scratch sample: 14.3% [11.5, 17.4] without decoys, and 0.42% [0.00, 1.15] with them.

**Failure.** Either part fails. If the first part fails because the leak is gone, that is good news for the design and still a failed prediction.

**Can fail.** Yes.

## 9. The cost

**Prediction.** For `G1_bundle_mixed`, at R = 100 and 300:

- the mean time from capture to publication is 82 to 95 minutes, and it is longer for the top 1%;
- each device sends 1.25 to 1.40 MB a day;
- the validator checks 920 to 1,000 credentials per device a day.

At every R, at most 1 record in 1,000 is still not published when its run ends.

**Basis.** Scratch sample: 86.9 and 88.6 minutes, 1.33 MB, 960 checks, and no unpublished record.

**Failure.** Any number outside its range.

**Can fail.** Yes. A device with a very long queue could break the last part.

## Reported without a prediction

- The F mechanism and no mechanism at R = 10 and 30.
- What system decoys add at R = 30, 100 and 300.
- The "right" rates: of the records attributed to a device, the share that are its own.
- The top 5% and the other 95% of devices.

## Runs and time

Measured on this container, 2 runs of every cell, seconds for one run of all 14 cells together: 47 at R = 10, 40 at R = 30, 53 at R = 100 and 181 at R = 300. No run used more than 1.1 GB.

| Runs per cell | Hours on 4 workers |
|---|---|
| 200 | about 4.5 to 5 |
| 400 | about 9 to 10 |

F1 took 26.3 hours on Sam's laptop against an estimate of 26.8 from this container, so the two run at about the same speed.

**Why 400.** An attacker that is truly at a plain guess gets a clear pass in 96% to 99% of experiments with 200 runs, and in nearly all with 400. Item 2 reads 16 verdicts at once, so with 200 runs one of them would often stay undecided by chance.

## Decisions taken

These were not fixed by Sam.

- **1.5 times a guess** as "near" in item 4, and **2 misses of 28** in item 1.
- **The observer of every link** is left out of the cells without the bundle. There the passive observer already does as well (8.7% against 8.5%, and 10.3% against 10.3%, in 40 scratch runs at R = 100), and it would take most of the run time.
- **The pass bar applies at R = 100 and 300 only.** At R = 10 and 30 the tables print a verdict too, but no item rests on it.


## Addendum: the dry run

This section was appended after the dry run and before any run on evaluation seeds. The items above stand as written. The full run judges them.

**The run.** 40 runs per cell on the dry-run seeds, all 14 cells, R = 10, 30, 100 and 300. It took 6 minutes for the models and 62 minutes for the runs on 4 workers. The tables are in `results/G1_dry_run/tables/`. The output of `judge_g1.py` is in `results/G1_dry_run/judge_g1.txt`.

| Item | Dry run | Note |
|---|---|---|
| 1. Agrees with F1 | Fails | 5 of 28 comparisons miss, 2 are allowed. Traced to chance, see below |
| 2. Bundle passes the bar | Undecided | No attacker fails. 40 runs are too few for all 16 verdicts |
| 3. Control fails the bar | Holds | 46% to 53% at R = 100, 27% to 29% at R = 300 |
| 4. Near a plain guess | Holds | 0.59 to 1.48 times a guess. The highest is the passive observer at R = 100 |
| 5. No insider does better | Holds | |
| 6. Beats the F mechanism | Holds | Top 1%, R = 100: 2.14% against 56.92%. R = 300: 0.00% against 35.15% |
| 7. The mark closes both leaks | Holds | |
| 8. Ten devices | Fails | 12.89% [9.84, 16.06]. The lower end had to be above 10%. With system decoys 0.74%, as predicted |
| 9. The cost | Holds | 88.8 and 87.8 minutes, 1.33 MB a day, 960 checks a day |

### Item 1: the scorer is right, the 40 runs were unusual

The five misses are the passive observer, the first hop, the credential processor, the gatekeeper and the combined attacker, all in `G1_none_w0_decoys` at R = 300. They use nearly the same evidence, so they count as about one miss.

Three things could cause it: the new scorer, the longer warm-up and cool-down that G1 uses, or chance. Each was tested for the passive observer.

| Runs | Scorer | Rate |
|---|---|---|
| The dry run's own 40 | New | 1.575% [1.47, 1.67] |
| The same 40 | F1's | 1.575% [1.48, 1.67] |
| 300 fresh runs, G1's warm-up | New | 1.370% [1.33, 1.41] |
| 300 fresh runs, F1's warm-up | New | 1.386% [1.34, 1.43] |
| F1's full run, 100 runs | F1's | 1.334% [1.27, 1.41] |

The two scorers give the same rate on the same runs. The warm-up makes no difference. On fresh runs the rate agrees with F1. Nothing in the code was changed. The fresh runs use scratch seeds that no G run uses.

### Item 8: too few runs

The observer of every link is above a guess here too, but the interval is 6 points wide with 40 runs. With 400 runs it will be about 2 points wide. A true rate near 13% then clears the rule.

### Item 2: how many runs it needs

A scratch sample of `G1_bundle_mixed` at R = 100 with 400 runs was scored in the same way. It is not a result. All eight attackers passed. Seven upper ends were at or below 3.50%. The credential processor's was 4.17%, against a limit of 4.85%.

Resampling those runs shows how often at least one attacker would stay undecided:

| Runs of this cell | At least one undecided | Any false fail |
|---|---|---|
| 400 | about 25% to 29% | none in 400 trials |
| 700 | about 12% | not counted |
| 1,000 | about 4% | not counted |

R = 300 has three times the devices in each run, so 400 runs there hold about as many devices of the top 1% as 1,000 to 1,200 runs at R = 100.

**Proposed, for Sam to decide before the full run:** 1,000 runs for `G1_bundle_mixed` at R = 100, and 400 for every other cell. It adds about 13 minutes. The number is fixed before the run starts, so it does not depend on the outcome.

### Decision: 1,000 runs for the deciding cell

Sam decided this after the dry run and before any result of the full run was seen. `G1_bundle_mixed` at R = 100 gets 1,000 runs. Every other cell gets 400. The full run is judged once, after all of these runs are finished. The items and the rules of `judge_g1.py` do not change.
