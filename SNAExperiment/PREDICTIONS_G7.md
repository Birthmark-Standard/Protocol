# Predictions for G7: the final design as a whole

Written before any G7 run on evaluation or dry-run seeds. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

The design changed on the way: unlinked filler after G5, 24 hours for the delay setting after G6, and 30 packets every 15 minutes after G4. Each change was tested, but most of G1, G2, G3, G5 and G6 ran on the schedule before it. G7 runs all parts together, where no full run has done so.

**The rules are also code.** `python judge_g7.py results/G7` reads the finished tables, with those of G6, and prints HOLDS, FAILS or UNDECIDED for each item. Where this text and the code differ, the code decides.

## The final design

30 packets every 15 minutes: 10 submissions of 3 packets, from a random offset per phone. Unlinked filler in every empty place. Second relays hold content, and C holds the verdict, to marks at 5, 20, 35 and 50 minutes past the hour. The registry publishes every 15 minutes. The delay setting publishes every 24 hours, for everyone who uses it. No system decoys by default.

## Parameters

| Cell | R | Runs | What it asks |
|---|---|---|---|
| `small` | 10, 30 | 400 | One photo at a time in small crowds, all eight attackers |
| `small_decoys` | 10, 30 | 200 | The same with the 103 system decoys |
| `control` | 100, 300 | 200 | Everyone recognizes filler. The attackers must fail the pass bar |
| `filler` | 100, 300 | 400 and 100 | The filler test of G3 |
| `linked_off5` | 30, 100, 300 | 100, 100 and 30 | Linked photos without the delay setting, 7 days, offline 5% of the time |
| `delay_off5`, `delay_off20` | 30, 100, 300 | 100, 100 and 30 | Linked photos with the delay setting, 7 days, offline 5% and 20% of the time |

2,790 runs in total. The population is mixed, as before.

**One photo at a time with 103 and 308 phones is not run again.** `G4_all15_p30` is the final design, on evaluation seeds. All eight attackers passed the pass bar there (`RESULTS_G4.md`).

**The limits.** The pass bar for one photo: five times a plain guess on the records of the top 1%. For linked photos with the delay setting: at most 1 in 10.

## What the predictions rest on

**The full runs of G1 to G6. The checks of `check_g4.py`** on this schedule. **A scratch sample** on scratch seeds that no G run uses: 60 runs of `small`, 40 of `small_decoys`, 20 and 3 of `control`, and 20 runs at R = 30 and 12 at R = 100 of the cells over 7 days. No 7-day cell was sampled at R = 300. The numbers of the checks and the sample are not results. Most items are expected to hold. This is a confirmation, and its value is that it can still fail.

## 1. Small crowds: every attacker is near a plain guess

**Prediction.** In `small`, at R = 10 and 30, every attacker's rate over all records is at most 1.5 times a plain guess. In `small_decoys` no attacker's interval lies wholly above a guess.

**Basis.** Checks and sample: at most 1.21 times (the observer of every link with 10 phones). With system decoys at most 1.14 times, with intervals that include a guess.

**Failure.** Any of the 32 checks fails.

**Can fail.** Yes. The observer of every link with 10 phones is the one to watch.

## 2. The control fails the pass bar

**Prediction.** In `control` all eight attackers fail the bar at R = 100 and 300.

**Basis.** The sample: 22% to 57% at R = 100, and G1's control at 46% to 56%.

**Failure.** Any attacker passes or stays undecided. A pass is a failure, and an undecided verdict leaves the item undecided.

**Can fail.** Yes. If it does, the pass of `G4_all15_p30` counts for less.

## 3. No party tells filler from real packets

**Prediction.** At R = 100 and 300, the packet scores of all seven parties, and the bundle scores of the four parties with one role that see the phone, lie between 0.49 and 0.51 with the whole interval.

**Basis.** The check at R = 100: 0.497 to 0.503.

**Failure.** Any interval lies wholly outside. An interval that crosses a limit leaves the item undecided.

**Can fail.** Yes.

## 4. The delay setting keeps linked photos under the limit

**Prediction.** In both `delay` cells all five attackers pass the limit for every K up to 50, at R = 30, 100 and 300.

**Basis.** The sample: every verdict passes. The highest rates are 4.6% [3.5, 6.0] at R = 30 and 2.2% [1.7, 2.7] at R = 100. G6 on the old schedule: at most 5.9%.

**Failure.** Any attacker fails. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes.

## 5. With 103 phones and more, also for the phones that miss the most

**Prediction.** At K = 50, phones that missed over 10% of their bundles pass the limit at R = 100 and 300, in both `delay` cells, for both attackers that know the gaps.

**Basis.** The sample at R = 100: 3.2% to 7.0%, the highest with an interval up to 9.1%. G6: 1.8% to 6.4%.

**Failure.** As in item 4.

**Can fail.** Yes. With 31 phones this group is above 10%, at 15% to 17% in the sample and 13.0% in G6. That is reported without a prediction.

## 6. It protects as well as on the old schedule

**Prediction.** At K = 50, for both attackers that know the gaps, at every R and for both offline shares, the rate over all phones is not wholly above G6's.

**Basis.** The sample: 4.1% against G6's 4.0% at R = 30, and 1.8% against 1.6% at R = 100, with overlapping intervals.

**Failure.** Any interval lies wholly above.

**Can fail.** Yes. It asks whether the faster schedule costs anything when the setting is on.

## 7. Without the setting, linked photos are exposed

**Prediction.** In `linked_off5` at K = 50, the whole interval of the passive observer that knows the gaps is above 10% at every R.

**Basis.** The sample: 53% at R = 30 and 46% at R = 100, for the same attacker. On the old schedule G2 had 49%, 39% and 31%.

**Failure.** Any interval reaches down to 10%.

**Can fail.** Yes. It is the control for items 4 and 5.

## 8. The waiting times

**Prediction.** With 10 and 30 phones, 46 to 55 minutes from photo to publication on average. With the delay setting, 11.5 to 16 hours at every R.

**Basis.** The sample: 49 and 50 minutes, and 12.4 to 13.4 hours. A wait for a daily mark alone is 12 hours on average.

**Failure.** Any number outside its range.

**Can fail.** Yes.

## Reported without a prediction

- Phones that missed over 10% of their bundles with 31 phones.
- `linked_off5` for every attacker and K, beside G2.
- The node with every role in the filler test, and the attackers that use the classifier.

## What G7 cannot show

- **How phones really miss bundles,** and whether they can send every 15 minutes in the background. The phone test has to show both.
- **That an app and the servers get it right.** The filler test has to run on captured traffic.
- **The load on the gatekeepers.**

## Runs and time

About 15 hours of work for one cloud worker, and about 3 hours on Sam's machine. Up to 17 GB a run. The program lowers the number of workers for the large cells by itself.

**No dry run is proposed,** as for the last four experiments. Sam decides.

## Decisions taken

These were not fixed by Sam.

- **The cells,** and that `G4_all15_p30` stands for one photo with 103 and 308 phones.
- **The number of runs.**
- **The rules are those of G1 to G6** wherever the same question was asked.


## Addendum: approved, without a dry run

Sam approved the predictions and the run numbers, and decided to skip the dry run, before any G7 run on evaluation seeds. The items and the rules of `judge_g7.py` stand as written.
