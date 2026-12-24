# Predictions for G6: how to offer the 24-hour step

Written before any G6 run on evaluation or dry-run seeds. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

G2 found that the delay setting keeps linked photos under the limit, but phones that miss over 10% of their bundles stay at risk with 12-hour marks. 24-hour marks help. G6 compares two ways to offer them:

- **All.** Everyone who turns the setting on gets 24-hour marks. There is one setting.
- **Split.** Phones that miss over 10% of their bundles get 24-hour marks, and the others 12-hour marks.

The attackers see who misses bundles, so in the split they know who is on 24 hours.

**The rules are also code.** `python judge_g6.py results/G6` reads the finished tables, with those of G2, and prints HOLDS, FAILS or UNDECIDED for each item. Where this text and the code differ, the code decides.

## Parameters

| Parameter | Value |
|---|---|
| Design | The locked bundle, mixed population, no system decoys, the delay setting on for every phone |
| R | 30, 100 and 300: 31, 103 and 308 phones |
| Watching time | 7 days |
| K | 1, 2, 5, 10, 20 and 50 photos known to share a phone |
| Offline | 5% or 20% of the time on average, each phone with its own share, outages of 2 hours on average |
| Attackers | The passive observer and the validator, each with and without knowledge of which bundles each phone missed |
| The limit | At most 1 in 10, as in G2 |
| Cells | `all24_off5`, `all24_off20`, `split_off5`, `split_off20`, all over 7 days |
| Runs | 100 per cell at R = 30 and 100, and 30 at R = 300. 920 in total |
| Comparison | G2's `off5_delay_7d` and `off20_delay_7d`, the same with 12-hour marks |

The filler in this simulation is the linked kind of G2, to save memory. G5 showed that it changes nothing for these attackers.

## What the predictions rest on

**G2's full run**, for the 12-hour marks. **A scratch sample** of G6, on scratch seeds that no G run uses: 40 runs of every cell at R = 30 and 100. Its numbers are not results. There is no sample at R = 300, because those runs do not fit in the memory of the cloud machine. The predictions there rest on G2, where every rate fell from 103 to 308 phones.

50 linked photos, the passive observer that knows the gaps:

| Phones | Offline | Group | 12 hours (G2) | Split | 24 hours for all |
|---|---|---|---|---|---|
| 31 | 5% | All | 5.8% | 8.7% [7.8, 9.8] | 3.9% [3.4, 4.4] |
| 31 | 5% | Missed over 10% | 20.4% | 24.7% [20.8, 28.8] | 12.2% [9.5, 15.1] |
| 31 | 20% | All | 12.1% | 9.5% [8.4, 10.6] | 5.0% [4.1, 5.9] |
| 31 | 20% | Missed over 10% | 19.8% | 8.9% [7.4, 10.6] | 7.7% [6.2, 9.3] |
| 103 | 5% | All | 3.0% | 3.1% [2.7, 3.5] | 1.3% [1.1, 1.5] |
| 103 | 5% | Missed over 10% | 10.9% | 8.0% [6.4, 9.7] | 4.9% [3.6, 6.2] |
| 103 | 20% | All | 5.9% | 3.8% [3.4, 4.2] | 2.2% [1.9, 2.5] |
| 103 | 20% | Missed over 10% | 9.8% | 3.7% [3.2, 4.2] | 3.6% [3.1, 4.2] |

**Why the split does worse.** It cuts the crowd in two, and each part hides only among its own. The smaller part loses the most. When phones are offline 5% of the time that is the 24-hour group. At 20% it is the 12-hour group: phones that missed 2% to 10% go from 1.5% with 12-hour marks for all to 15.0% in the split, with 31 phones.

## 1. The limit holds with 24-hour marks for everyone

**Prediction.** In both `all24` cells, all four attackers pass the limit for every K, at R = 30, 100 and 300.

**Basis.** Scratch sample: every verdict at R = 30 and 100 passes. The highest rate is 6.4% [5.5, 7.3], with 31 phones offline 20% of the time. With 12-hour marks that case was over the limit in G2.

**Failure.** Any attacker fails the limit. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes, at R = 30.

## 2. With 103 phones and more it also holds for the phones that miss the most

**Prediction.** In both `all24` cells at K = 50, the group that missed over 10% of its bundles passes the limit at R = 100 and 300, for both attackers that know the gaps.

**Basis.** Scratch sample at R = 100: 3.6% to 4.9%.

**Failure.** As in item 1.

**Can fail.** Yes. With 31 phones it is open: 12.2% and 12.6% when phones are offline 5% of the time. That is reported without a prediction.

## 3. 24 hours beat 12 hours

**Prediction.** At K = 50, for both attackers that know the gaps, at every R and for both offline shares, the rate over all phones is lower in `all24` than in G2's 12-hour cells, with the intervals apart.

**Basis.** Scratch sample against G2: by 1.4 to 2.7 times.

**Failure.** Any pair of intervals overlaps.

**Can fail.** Yes. The validator with 31 phones offline 5% of the time is the closest: 4.4% [3.9, 5.1] against 6.3% [5.4, 7.3].

## 4. One setting for all beats a second step for some

**Prediction.** At K = 50, for both attackers that know the gaps, at every R and for both offline shares, the rate over all phones is higher in the split than in `all24`, with the intervals apart. With 31 phones offline 5% of the time the same holds for the phones that missed over 10%.

**Basis.** Scratch sample: by 1.4 to 2.4 times over all phones, and 24.7% against 12.2% for that group.

**Failure.** Any pair of intervals overlaps.

**Can fail.** Yes. If it holds, the setting should have one length for everyone who uses it.

## 5. The price in time

**Prediction.** In both `all24` cells the mean time from photo to publication is 12 to 16 hours at every R.

**Basis.** Scratch sample: 13.3 to 14.7 hours. G2 has 7.1 to 8.5 hours with 12-hour marks.

**Failure.** Any number outside the range.

**Can fail.** Yes.

## Reported without a prediction

- Phones that missed over 10% with 31 phones.
- Every group in the split cells.
- The two attackers that do not know the gaps.

## What G6 cannot show

- **How phones really miss bundles.** The offline pattern is an assumption until the phone test.
- **Few users of the setting.** The crowd is the phones that use the setting, if the attacker learns which. 31 phones stand for that case.
- **A phone that changes over time.** Here each phone belongs to one group for the whole week. An app that switches a phone between 12 and 24 hours could give more away. The split is at its best here.

## Runs and time

About 5 hours of work for one cloud worker, and about 2 hours on Sam's machine. The time at R = 300 is estimated from G2. The runs at R = 300 need up to 17 GB each. The program lowers the number of workers for them by itself.

**No dry run is proposed,** as for G2 and G5. Sam decides.

## Decisions taken

These were not fixed by Sam.

- **10% of bundles missed** as the border in the split.
- **The attackers know who is on 24 hours** in the split. They can work it out from the missed bundles.
- **The number of runs.**


## Addendum: approved, without a dry run

Sam approved the predictions and the run numbers, and decided to skip the dry run, before any G6 run on evaluation seeds. The items and the rules of `judge_g6.py` stand as written.
