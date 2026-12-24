# Predictions for G3: can any party tell filler from real packets?

Written before any G3 run, the dry run included. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

All of G1 rests on one assumption: only C can tell filler from a real packet, and C does not see the phone. G3 tests it. For every party a classifier is trained on labeled traffic with everything that party can see. It is then scored on new runs. The same test runs on filler with a deliberate mistake, to show that it finds one.

**The rules are also code.** `python judge_g3.py results/G3` reads the finished tables and prints HOLDS, FAILS or UNDECIDED for each item. Where this text and the code differ, the code decides.

## Parameters

| Parameter | Value |
|---|---|
| Design | The locked bundle of G1, mixed population, no system decoys |
| R | 100 for every cell. `filler` also at 300 |
| Parties | Outside observer, observer of every link, first relay, second relay, validator, content server on arrival, and one node that plays every role |
| Packet score | Is this packet real? The area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right |
| Bundle score | Does this bundle hold a photo? The same measure. Only for the five parties that see the phone. This is what names a busy phone |
| Classifier | Boosted trees in two steps, each trained on 4 runs of the same cell. The training seeds are not used anywhere else |
| Naming | Each of the five parties then names phones with its classifier. It is read against the pass bar: 4.85% at R = 100 and 1.62% at R = 300, on the records of the top 1% |

| Cell | Runs | What it is |
|---|---|---|
| `filler` | 1,000 at R = 100, 400 at R = 300 | The locked design |
| `filler_no_mark` | 400 | Without the hourly mark |
| `plant_split` | 400 | Mistake: size gives all filler away |
| `plant_size` | 400 | Mistake: filler never uses the top tenth of the size range |
| `plant_order` | 1,000 | Mistake: the real packets leave first |
| `plant_hold` | 400 | Mistake: the first relay holds filler 10 seconds longer |
| `known10`, `known50` | 400 | Every attacker recognizes 10% or 50% of filler, no classifier |
| `known0`, `known100` | 400 | 0% and 100%. No prediction, see below |

## What the predictions rest on

**A scratch sample**, on scratch seeds that no G run uses: 200 runs of `filler` at R = 100 and 40 at R = 300, 100 runs of `known10` and `known50`, and 50 of every other cell. Its numbers are not results. It uses the classifiers that the full run will use, because the training seeds are fixed. Only the traffic it scores is new.

The scratch sample means that most items are expected to hold. Their value is that they can still fail with four to ten times the runs, and that the rules were fixed first.

**Traffic already seen.** The full run of G3 uses the same evaluation traffic as G1. `known0` repeats G1's `bundle_mixed`, and `known100` repeats G1's `control`. Their outcome is known, so they carry no prediction. They are run so that the table of recognized shares comes from one place. No classifier has been scored on evaluation traffic.

## 1. No party tells a filler packet from a real one

**Prediction.** In `filler`, the packet score of all seven parties is a coin at R = 100 and at R = 300: the whole interval lies between 0.49 and 0.51.

**Basis.** Scratch sample: 0.4989 to 0.5038 in 14 scores.

**Failure.** Any interval lies wholly outside 0.49 to 0.51. An interval that crosses a limit leaves the item undecided.

**Can fail.** Yes. If it does, the design leaks, and G1's results hold only against attackers without a classifier.

## 2. No party with one role tells which bundles hold a photo

**Prediction.** In `filler`, the bundle score of the outside observer, the observer of every link, the first relay and the validator is a coin at R = 100 and at R = 300, by the same rule.

**Basis.** Scratch sample: 0.4974 to 0.5039 in 8 scores.

**Failure.** As in item 1.

**Can fail.** Yes.

## 3. One node with every role gets a very small signal

**Prediction.** In `filler`, the bundle score of the node with every role lies between 0.50 and 0.52, with the whole interval, at R = 100 and at R = 300.

**Basis.** Scratch sample: 0.5084 [0.5070, 0.5099] and 0.5089 [0.5065, 0.5114].

**Why it is above a coin.** The signal is real. The node plays C too, so it learns which of its own arrivals were real. When it relayed a bundle's packets as well, it knows that more or fewer photos than usual arrived at about that time. That says a little about every phone that sent then, this one included.

**Failure.** Either interval lies wholly outside.

**Can fail.** Yes. Items 4 and 5 test whether the signal is enough to name a phone.

## 4. Every attacker with a classifier passes the pass bar

**Prediction.** In `filler`, all five attackers with a classifier pass at R = 100 and at R = 300.

**Basis.** Scratch sample at R = 100: four of five passed, at 0.32% to 1.55%. The validator was undecided at 1.96% [0.00, 4.88]. At R = 300 all five were undecided, at 0.00% to 0.71%, because 40 runs are too few.

**Failure.** Any attacker fails the bar. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes. The validator is the one to watch.

## 5. Over all devices, a classifier leaves every attacker near a plain guess

**Prediction.** In `filler`, at R = 100 and 300, each of the five names at most 1.5 times as many records as a plain guess, over all records.

**Basis.** Scratch sample: 0.76 to 1.13 times a guess.

**Failure.** Any rate above 1.5 times a guess.

**Can fail.** Yes.

## 6. The test finds every planted mistake

**Prediction.** The lower end of the interval is above these limits:

| Mistake | Party | Packet score, at least | Scratch sample |
|---|---|---|---|
| `plant_split` | All seven | 0.95 | 0.995 to 1.000 |
| `plant_size` | All seven | 0.55 | 0.582 to 0.640 |
| `plant_order` | Outside observer, observer of every link | 0.85 | 0.904 |
| `plant_order` | First relay, one node with every role | 0.60 | 0.638 |
| `plant_hold` | First relay, one node with every role | 0.57 | 0.603 |

In `plant_split` the bundle score of the outside observer, the observer of every link and the validator is above 0.90.

**Failure.** Any score's lower end is not above its limit.

**Can fail.** Yes. If it does, the test is too weak, and items 1 and 2 count for less.

## 7. Filler that size gives away fails the pass bar

**Prediction.** In `plant_split` all five attackers with a classifier fail the bar. In `plant_size` the outside observer, the observer of every link and the validator fail it.

**Basis.** Scratch sample: 22% to 36% in `plant_split`, and 18% to 28% in `plant_size`.

**Failure.** Any of the eight passes.

**Can fail.** Yes. It shows that a classifier with a real clue also names phones.

## 8. Order alone does no harm

**Prediction.** In `plant_order` the bundle score of the four parties with one role is a coin, by the rule of item 1, and all five attackers pass the bar.

**Basis.** Scratch sample: 0.4968 to 0.5067. Four attackers passed. The observer of every link was undecided at 1.96% [0.00, 6.30]. Order shows which packets come first. It does not show how many are real.

**Failure.** Any bundle score lies wholly outside 0.49 to 0.51, or any attacker fails the bar.

**Can fail.** Yes. The app must shuffle its packets in any case.

## 9. Ten seconds more at the first relay is enough to help it

**Prediction.** In `plant_hold` the first relay and the node with every role name more records than a plain guess, over all records, with the whole interval above.

**Basis.** Scratch sample: 1.41% [1.10, 1.79] and 1.54% [1.16, 1.97], against 0.97%.

**Failure.** Either interval reaches down to a guess.

**Can fail.** Yes. Whether they also fail the pass bar is open: 3.66% and 4.46% against 4.85% in the scratch sample.

## 10. The hourly mark hides which bundles hold a photo

**Prediction.** The bundle scores of the observer of every link and of the node with every role are higher without the mark than with it, with the intervals apart.

**Basis.** Scratch sample: 0.546 against 0.501, and 0.520 against 0.508.

**Failure.** Either pair of intervals overlaps.

**Can fail.** Yes.

## 11. A little recognizable filler is already too much

**Prediction.** When every attacker recognizes 10% of filler, the validator fails the pass bar. When every attacker recognizes 50%, all eight fail it.

**Basis.** Scratch sample: the validator at 12.40% [6.43, 18.56] with 10%. With 50%, all eight at 31% to 60%. With 10% the other seven were undecided, at 3.7% to 7.3%.

**Failure.** Any of the nine passes.

**Can fail.** Yes. If it holds, filler has to be right almost every time, and a rare fault in an app that marks one filler packet in ten would undo the design.

## Reported without a prediction

- `known0` and `known100`, beside `known10` and `known50`: how the match rate grows with the share of recognized filler.
- The seven other attackers with 10% recognized.
- The bundle scores of the first relay and of the node with every role in every planted cell.
- The top 5% and the other 95% of devices.

## What G3 cannot show

- **That an app gets it right.** In the simulator filler and real packets come from the same code. G3 shows that the design does not give filler away. The same test has to run on captured traffic from the phone test.
- **That no better classifier exists.** Item 6 shows the size of the differences that this one finds.
- **What a party learns over days.** That is G2.

## Runs and time

5,600 runs. One run takes about 3 to 8 seconds at R = 100 and 25 at R = 300. That is about 11 hours of work for one cloud worker. Sam's machine did G1 with 20 workers as fast as about 10 cloud workers, so the full run takes about 1 to 1.5 hours there, models included. No worker used more than 1 GB.

**Why these numbers.** The run numbers follow from G1. An attacker near a plain guess stayed undecided at R = 100 in about 1 experiment of 4 with 400 runs, and in about 1 of 25 with 1,000. So the two cells that must pass the bar at R = 100 get 1,000. R = 300 has three times the devices per run and needs 400.

The dry run has 40 runs per cell on the dry-run seeds and takes about 30 minutes on 4 workers.

## Decisions taken

These were not fixed by Sam.

- **0.49 to 0.51** as "a coin", and **0.52** as the upper limit in item 3.
- **The least scores of item 6.** They sit below the scratch sample's intervals.
- **The number of runs.** `GPLAN.md` had 200 runs for `filler` and 50 for the planted cells.
- **`filler` also at R = 300.** `GPLAN.md`'s table named only R = 100.


## Addendum: the dry run

This section was appended after the dry run and before any run on evaluation seeds. The items above stand as written. The full run judges them. Sam approved the predictions and the run numbers before the dry run.

**The run.** 40 runs per cell on the dry-run seeds, all 10 cells. The runs took 12 minutes on 4 workers. The classifiers and models came from the scratch sample. They have fixed training seeds, so the full run builds the same ones. The tables are in `results/G3_dry_run/tables/`, and the output of `judge_g3.py` is in `results/G3_dry_run/judge_g3.txt`.

| Item | Dry run | Note |
|---|---|---|
| 1. No party tells a packet | Holds | 14 of 14 |
| 2. No party with one role tells a bundle | Undecided | 7 of 8 inside. The observer of every link at R = 100 crosses the limit by a hair: 0.5019 [0.4925, 0.5105] |
| 3. One node with every role | Holds | 0.5116 at R = 100 and 0.5050 at R = 300 |
| 4. The pass bar with a classifier | Undecided | No attacker fails. All ten are at 0.00% to 2.82%. 40 runs are too few |
| 5. Near a plain guess over all devices | Holds | 0.77 to 1.26 times a guess |
| 6. Finds every planted mistake | Holds | 23 of 23 |
| 7. Size gives filler away | Undecided | 6 of 8 fail the bar. The outside observer and the observer of every link in `plant_size` are at 12.26% and 9.19%, with wide intervals |
| 8. Order alone does no harm | Undecided | Nothing fails. 40 runs are too few |
| 9. Ten seconds more at the first relay | Holds | |
| 10. The hourly mark | Holds | |
| 11. A little recognizable filler | Undecided | 50%: all eight fail the bar. 10%: the validator is at 5.39% [0.64, 10.47], against 12.40% in the scratch sample |

No item fails. Nothing in the code or in the rules was changed.

**Are the run numbers enough?** The scratch sample and the dry run were pooled and resampled at the planned number of runs. This shows how often the open pass-bar verdicts would come out as predicted, if the pooled rates are the true ones:

| Item | Cell | Runs | All verdicts as predicted |
|---|---|---|---|
| 4 | `filler`, R = 100 | 1,000 | 99% |
| 4 | `filler`, R = 300 | 400 | 99% |
| 7 | `plant_size` | 400 | 100% |
| 8 | `plant_order` | 1,000 | 99% |
| 11 | `known10`, the validator | 400 | 98% |

So the approved numbers stay: 1,000 runs for `filler` at R = 100 and for `plant_order`, and 400 for the rest.
