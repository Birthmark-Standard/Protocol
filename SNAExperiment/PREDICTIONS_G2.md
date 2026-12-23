# Predictions for G2: can linked photos name a phone?

Written before any G2 run on evaluation or dry-run seeds. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

G1 and G3 looked at one photo at a time. In G2 the attacker knows that K photos come from the same phone, and names one phone for all of them. Its evidence adds up. The evidence is in the gaps: a phone that is offline sends no bundle, so it cannot be the source of a photo published just then.

**The rules are also code.** `python judge_g2.py results/G2` reads the finished tables and prints HOLDS, FAILS or UNDECIDED for each item. Where this text and the code differ, the code decides.

## Parameters

| Parameter | Value |
|---|---|
| Design | The locked bundle of G1, mixed population, no system decoys |
| R | 30, 100 and 300: 31, 103 and 308 phones |
| Watching time | 1 day and 7 days. The attacker follows every phone for all of it |
| K | 1, 2, 5, 10, 20 and 50 photos known to share a phone, drawn at random from the phone's photos in that time |
| Offline | Always on, 5% or 20% of the time on average. Each phone has its own share. An outage lasts 2 hours on average. This is an assumption until the phone test |
| Attackers | Passive observer, validator and content server. Also the passive observer and the validator that know which bundles each phone missed |
| Delay setting | On for every phone in the `delay` cells: photos publish at the next 12-hour mark |
| The limit | At most 1 in 10 for up to 50 linked photos, with the delay setting on. Set by Sam. The hourly default has no limit |

| Cell | What it is |
|---|---|
| `on` | Always on |
| `off5`, `off20` | Offline 5% or 20% of the time, the hourly default |
| `off5_delay`, `off20_delay` | The same with the delay setting on |
| `off5_all30`, `off5_all15` | Bundles, marks and registry batches every 30 or 15 minutes |
| `off5_no_mark` | Without the hourly mark |
| `off5_every_link` | One day at R = 100, with the observer of every link |

100 runs per cell for 1 day and 30 for 7 days. 40 for `off5_every_link`. 3,160 runs in total.

## What the predictions rest on

**A scratch sample**, on scratch seeds that no G run uses: 40 runs of every 1-day cell at R = 30 and 100 and 10 at R = 300, and 8 runs of every 7-day cell at R = 30 and 100. At R = 300 over 7 days it has two runs of `off5` and one of `off5_delay`, because those cells need up to 12 GB a run. Its numbers are not results. So most items are expected to hold. The 7-day cells at R = 300 are the least certain.

Unless stated otherwise, the figures below are for the passive observer that knows the gaps. It is the strongest attacker in nearly every cell.

## 1. Phones that never miss a bundle: linked photos add nothing

**Prediction.** In `on`, for K = 1, 20 and 50, every rate of the passive observer, the validator and the content server is at most twice a plain guess, at every R and for both watching times.

**Basis.** Scratch sample: at most 1.2 times a guess at K = 50.

**Failure.** Any rate above twice a guess.

**Can fail.** Yes. It shows that the bundle itself does not add up over a week.

## 2. The attack works on the hourly default

**Prediction.** In `off5` over 7 days at K = 50, the whole interval is above 10% at every R.

**Basis.** Scratch sample: 50.0%, 39.7% and about 32% at R = 30, 100 and 300.

**Failure.** Any interval reaches down to 10%.

**Can fail.** Yes. This is the control. If it fails, the attacker is too weak, and items 3 to 5 count for nothing.

## 3. The limit holds with the delay setting on

**Prediction.** In `off5_delay`, all five attackers pass the limit for every K, at R = 100 and 300, for both watching times.

**Basis.** Scratch sample: 90 of 90 verdicts pass. The highest rate is 3.1% [2.1, 4.1], at R = 100 over 7 days with K = 50. The one run at R = 300 gave 1.3%.

**Failure.** Any attacker fails the limit. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes. This is the main item.

## 4. It also holds in a crowd of 31 phones

**Prediction.** The same at R = 30.

**Basis.** Scratch sample: 60 of 60 pass. The highest rate is 7.4% [5.3, 9.3].

**Failure.** As in item 3.

**Can fail.** Yes. It is the closest to the limit. It also stands for a larger crowd in which only 31 phones use the setting and the attacker knows which.

## 5. It also holds when phones are offline 20% of the time

**Prediction.** In `off20_delay`, all five attackers pass for every K, at R = 100 and 300, for both watching times.

**Basis.** Scratch sample: 90 of 90 pass. The highest is 5.8% [4.8, 7.1].

**Failure.** As in item 3.

**Can fail.** Yes. At R = 30 it is open: 11.3% [8.6, 14.9] in the sample. That is reported without a prediction.

## 6. The delay setting beats the hourly default

**Prediction.** For both attackers that know the gaps, at K = 20 and 50, for 5% and 20% offline, at every R and for both watching times, the rate is higher without the setting, with the intervals apart.

**Basis.** Scratch sample: 40 of 40. At R = 100 over 7 days with K = 50 the setting takes 39.7% to 3.1%, and 76.0% to 5.7% with phones offline 20% of the time.

**Failure.** Any pair of intervals overlaps.

**Can fail.** Yes.

## 7. Knowing which bundles a phone missed is what helps

**Prediction.** In `off5` at K = 20 and 50, R = 100 and 300, for both watching times, the passive observer that knows the gaps does better than the one that does not, with the intervals apart.

**Basis.** Scratch sample: 6 of 6, by 1.6 to 2.3 times.

**Failure.** Any pair of intervals overlaps.

**Can fail.** Yes.

## 8. A larger crowd helps

**Prediction.** In `off5` at K = 20, for both watching times, the rate falls from R = 30 to 100 and from 100 to 300, with the intervals apart.

**Basis.** Scratch sample: 23.5%, 17.2% and 11.0% for 1 day, and 31.9%, 19.3% and about 15% for 7 days.

**Failure.** Any pair of intervals overlaps.

**Can fail.** Yes. The last step over 7 days is the least certain.

## 9. Faster publication costs protection for linked photos

**Prediction.** At K = 20, R = 100 and 300, for both watching times, the rate is higher in `off5_all30` and in `off5_all15` than in `off5`, with the intervals apart.

**Basis.** Scratch sample: 6 of 6. At R = 100 over 7 days: 27.8% and 27.3% against 19.3%.

**Failure.** Any pair of intervals overlaps.

**Can fail.** Yes. This is one side of the question how latency can evolve with scale. The other side is the waiting time, in the cost tables.

## 10. The hourly mark helps against a content server

**Prediction.** At K = 20, R = 100 and 300, for both watching times, a compromised content server does better without the mark, with the intervals apart.

**Basis.** Scratch sample: 14.4% against 8.9% at R = 100, and 7.9% against 5.6% at R = 300, for 1 day.

**Failure.** Any pair of intervals overlaps.

**Can fail.** Yes.

## 11. The risk sits with phones that miss many bundles

**Prediction.** Over 7 days at K = 50, R = 100 and 300:

- on the hourly default, phones that missed under 2% of their bundles are named less than 10% of the time, and phones that missed over 10% more than half of the time;
- with the delay setting, phones that missed over 10% are named more often than those that missed under 2%, with the intervals apart.

**Basis.** Scratch sample at R = 100: 2.4%, 95.0%, and 12.2% [7.1, 17.5] against 0.1%.

**Failure.** Any part fails.

**Can fail.** Yes.

**What it means for the limit.** The limit is on the average over all phones. Phones that miss over 10% of their bundles are about one in six when phones are offline 5% of the time on average. In the sample they are above 10% even with the delay setting: 12.2% at R = 100 and 31.4% at R = 30. This is reported for each group, without a limit.

## 12. Seeing every link adds nothing here

**Prediction.** In `off5_every_link` at K = 20 and 50, the observer of every link does no better than the passive observer that knows the gaps: its interval is not wholly above.

**Basis.** Scratch sample: 8.2% against 17.2% at K = 20, and 12.9% against 21.6% at K = 50.

**Failure.** Its interval lies wholly above at either K.

**Can fail.** Yes.

## Reported without a prediction

- `off20_delay` at R = 30.
- The rates by how many bundles a phone missed, in every cell with outages.
- The top 1%, the top 5% and the other 95% of devices.
- The time from capture to publication in every cell. In the sample the delay setting took the mean from 1.6 to 7.1 hours.

## What G2 cannot show

- **How phones really miss bundles.** The offline pattern is an assumption. The phone test gives the real one.
- **Who uses the delay setting.** The attacker here has to pick among all phones. If only some phones use the setting and the attacker finds out which, the crowd is those phones only. R = 30 shows a crowd of 31. An attacker that works out who uses the setting is not built.
- **The observer of every link with the delay setting.** It is not built. With a 12-hour mark, everything of half a day leaves together, so its traces say less than on the hourly default.

## Runs and time

About 22 hours of work for one cloud worker, and about 5 hours on Sam's machine. The runs over 7 days at R = 300 need 12 GB or more each. The program works out how many runs fit in memory and lowers the number of workers for the large cells by itself.

**Why these numbers.** With 30 runs over 7 days the sample's rates near 3% get an interval about 1 point wide on each side, far from the 10% limit.

**No dry run is proposed.** The scratch sample has as many runs as a dry run would, with the same code. A dry run would repeat it, and the largest cells do not fit in the cloud machine's memory. Sam decides.

## Decisions taken

These were not fixed by Sam.

- **Twice a plain guess** as "adds nothing" in item 1.
- **The limit applies to `off5_delay`** as the main case (item 3). R = 30 and 20% offline are separate items.
- **The groups by missed bundles:** under 2%, 2% to 10%, over 10%.
- **The observer of every link** runs in one cell only. It takes ten times as long as the others.


## Addendum: approved, without a dry run

Sam approved the predictions and the run numbers, and decided to skip the dry run, before any G2 run on evaluation seeds. The items and the rules of `judge_g2.py` stand as written.
