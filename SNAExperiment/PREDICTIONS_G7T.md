# Predictions for G7T: part of G7 again, with better-trained attackers

Written before any G7T run. The predictions, limits and failure rules are those of `PREDICTIONS_G7.md` that rest on the four cells below. None is new and none is changed. The items keep their G7 numbers.

**The rules are also code.** `python judge_g7t.py results/G7T` applies `judge_g7.py` to the new tables. Where this text and the code differ, the code decides.

## Why

The attackers' timing models are built from simulated runs of the protocol. G1 to G7 stopped adding runs at 300,000 records. The G8 screen used 80 runs, and some attackers did better with them (`results/G8_screen/check_arm_a_training.txt`). The paper reports numbers of G7 for small crowds and for linked records with the delay setting. G7T checks that they hold.

## What changes

One thing: the number of model runs behind the timing models, `timing=RELAY_TIMING`.

| Cells | R | Model runs in G7 | Model runs in G7T |
|---|---|---|---|
| `small`, `small_decoys` | 10, 30 | 32 | 80 |
| `delay_off5_7d`, `delay_off20_7d` | 30, 100 | 4 | 80 |
| `delay_off5_7d`, `delay_off20_7d` | 300 | 3 | 80 |

The model runs of the delay cells cover 2 days each and hold about 9 to 11 times as many records as those of the small crowds.

**What stays.** The design, the run counts, the attackers, the values of K, the evaluation seeds, and the seeds of the random draws: which linked records are tested, how ties fall, and the resampling of the intervals. A difference between G7 and G7T therefore comes from the training alone.

**What the setting does not reach.** Two other inputs of the attackers are not timing models built this way, and stay as in G7:

- **The registry lag,** for the observer of every link. It is the time from a content packet's arrival to its registry submission. It rests on 3 model runs, or 59,472 samples. It is used in the small crowds only.
- **The captures behind missed bundles,** for the two attackers that know the gaps. They rest on 20 model runs of one day. This is a count, not a time.

## Cells

| Cell | R | Runs | Attackers |
|---|---|---|---|
| `G7T_small` | 10, 30 | 400 | All eight |
| `G7T_small_decoys` | 10, 30 | 200 | All eight |
| `G7T_delay_off5_7d` | 30, 100, 300 | 100, 100 and 30 | Five, K = 1, 2, 5, 10, 20 and 50 |
| `G7T_delay_off20_7d` | 30, 100, 300 | 100, 100 and 30 | The same |

1,660 runs in total.

## 1. Small crowds: every attacker is near a plain guess

**Prediction.** In `small`, at R = 10 and 30, every attacker's rate over all records is at most 1.5 times a plain guess. In `small_decoys` no attacker's interval lies wholly above a guess.

**Basis.** G7: 32 of 32, at most 1.18 times a guess.

**Failure.** Any of the 32 checks fails.

**Can fail.** Yes.

## 4. The delay setting keeps linked photos under the limit

**Prediction.** In both `delay` cells all five attackers pass the limit for every K up to 50, at R = 30, 100 and 300. The limit is 1 in 10.

**Basis.** G7: 180 of 180 verdicts pass. The highest rate is 4.9% [4.4, 5.5].

**Failure.** Any attacker fails. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes.

## 5. With 103 phones and more, also for the phones that miss the most

**Prediction.** At K = 50, phones that missed over 10% of their bundles pass the limit at R = 100 and 300, in both `delay` cells, for both attackers that know the gaps.

**Basis.** G7: 8 of 8, at 1.4% to 6.0%.

**Failure.** As in item 4.

**Can fail.** Yes. With 31 phones this group was at 14.1% in G7. It is reported without a prediction, as there.

## 6. It protects as well as on the old schedule

**Prediction.** At K = 50, for both attackers that know the gaps, at every R and for both offline shares, the rate over all phones is not wholly above G6's.

**Basis.** G7: 12 of 12. Every rate was below G6's.

**Failure.** Any interval lies wholly above.

**Can fail.** Yes. G6's attackers keep their old training, so a failure here can come from the training and not from the schedule.

## 8. The waiting times

**Prediction.** With 10 and 30 phones, 46 to 55 minutes from photo to publication on average. With the delay setting, 11.5 to 16 hours at every R.

**Basis.** G7: 49 and 50 minutes, and 12.8 to 14.5 hours.

**Failure.** Any number outside its range.

**Can fail.** No. The traffic is that of G7, and the attackers do not change it. It is kept as a check that the traffic is the same.

## Not judged again

Items 2, 3 and 7 of G7 rest on the control, the filler test and the cell without the delay setting. Those cells are not run again.

## The comparison with G7

`python compare_g7t.py results/G7T` sets every rate beside G7's, with the difference and a 95% interval. It stops if the two runs do not have the same records. The raw files of G7 are not in this repository, so the interval treats the two runs as independent, although they share their traffic. It is reported, and has no limit.

## What was seen before this file

- **The traffic is the same on this machine.** The records and waiting times of `small`, `small_decoys` and `delay_off20_7d` at R = 30 equal the committed tables of G7. No attacker was run on them.
- **A test on scratch seeds, for the observer of every link** with 10 phones, 240 runs. With 80 model runs in place of 32 its rate moved by -0.6 points [-2.4, +1.2]. With 80 runs behind the registry lag too, in place of 3, it moved by a further +0.04 points [+0.01, +0.07].
- **Arm A of the G8 screen,** on the dry-run seeds, in the file named above. It has one photo at a time with 10 phones and more, and linked photos without the delay setting. The delay setting was not tested with 80 runs.

## Addendum: approved as written

Sam was told before the run that the setting does not reach the registry lag and the captures behind missed bundles. Sam chose to run G7T as written, with both as in G7. The items and rules above stand. This note was added just after the run started, before any result was read.
