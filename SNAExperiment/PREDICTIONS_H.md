# Predictions for the H series: the current design

Written before any H run on evaluation or dry-run seeds. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

The design changed after G7. All three second relays now hold to the mark, C no longer waits, every bundle holds a fixed split of ordinary and 24-hour marks, and delayed records leave in batches. The H series tests this design. It replaces G1, G2, G3, G7 and G8.

**The rules are also code.** `python judge_h.py results/H` reads the finished tables and prints HOLDS, FAILS or UNDECIDED for each item. Where this text and the code differ, the code decides.

## The current design

| Part | Value | Final? |
|---|---|---|
| Bundle | 30 packets, 10 submissions, every 15 minutes. Unlinked filler in every empty place | Yes |
| Mark | On all three packets. 5, 20, 35 and 50 minutes past the hour. A device takes the first one at least 15 minutes ahead | Yes |
| Second relays | B, E and H hold to the mark, then 300 s on average by themselves. They remove the mark | Yes |
| C, F and I | Never see the mark. C fans out when the verdict arrives | Yes |
| Split | In every bundle of every device 8 submissions with an ordinary mark and 2 with a 24-hour mark | Yes |
| Capacity | 32 captures an hour with the delay setting off, 192 a day with it on | Yes |
| Match window | 2 hours | Yes |
| Daily mark | 12:05 | No |
| Daily release | One batch a minute, in random order, sized so that the queue at the mark is empty after 60 minutes. Then the 300 s hold | No |
| Devices | 10, 30, 100 and 300, set directly, 3 captures an hour each on average | No |

The values that are not final are named at the top of `sna/h.py`.

## Cells

| Cell | Devices | Runs | What it asks | Replaces |
|---|---|---|---|---|
| `H1_single` | 10, 30, 100, 300 | 400, 400, 1,000, 400 | One record at a time, all nine attackers | `G7_small`, `G4_all15_p30` |
| `H1_decoys` | 10, 30 | 200 | The same with the 103 system decoys | `G7_small_decoys` |
| `H1_delay` | 10, 30, 100, 300 | 100, 100, 100, 30 | The time to publication with the delay setting on, 2 days | None |
| `H2_off5_7d` | 30, 100, 300 | 100, 100, 30 | Linked records, delay setting off, offline 5% of the time, 7 days | `G7_linked_off5_7d` |
| `H2_delay_off5_7d` | 30, 100, 300 | 100, 100, 30 | Linked records, delay setting on, offline 5% | `G7_delay_off5_7d` |
| `H2_delay_off20_7d` | 30, 100, 300 | 100, 100, 30 | The same, offline 20% | `G7_delay_off20_7d` |
| `H3_filler` | 100, 300 | 1,000, 400 | Can any party tell filler from real packets? | `G3_filler`, `G7_filler` |
| `H3_control` | 100, 300 | 200 | Everyone recognizes filler | `G7_control` |
| `H3_plant_split`, `_size`, `_order`, `_hold` | 100 | 400, 400, 1,000, 400 | The planted mistakes of G3 | `G3_plant_*` |
| `H3_none` | 10, 30, 100, 300 | 400 | No filler schedule: no bundles, no filler, no marks | `G1_none_mixed` |
| `H3_no_mark` | 10, 30, 100, 300 | 400 | The current design without the mark | `G5_unlinked_no_mark` |

10,820 runs in total. The population is mixed, as in G. The timing models of every attacker rest on 80 model runs.

## The attackers

The eight of the G series, and a ninth: **one compromised second relay.** It sees what the passive observer sees. For each packet it held it also knows the first relay it came from, the mark, and when it sent the packet on.

The linked cells have the five attackers of G7, the observer of every link and the second relay.

**The attackers are stronger than those of G.** This matters when H is compared with G:

- **Time is counted from the mark.** G's attackers learned how long a record takes from its bundle. That estimate had random bumps, because each model device sends at one fixed offset and a few busy ones dominate. The bumps favored some devices over others and hid weak evidence. Everybody can work out the marks, so the H attackers count from them, and the bumps are gone.
- **What this is worth.** In 60 scratch runs of `G7_small` with 10 devices, the observer of every link was right 10.4% of the time with G's estimate and 23.6% with a clean one. In a second check with separately built models, G7's design gave 18% and the H design 15%, 100 runs each. So a higher rate in H than in G7 does not show that the new design leaks more.
- **They read the marks they are shown.** The first and the second relay know which packets carry a 24-hour mark.
- **They follow the backlog.** With fewer places a bundle, an outage shows in several bundles after it. The attackers that know the gaps use that.

## The limits

- **The pass bar,** for one record: five times a plain guess on the records of the busiest 1%. The whole interval must be below it.
- **Linked records with the delay setting:** at most 1 in 10, for up to 50 records. The whole interval must be below it.

Both are those of the G series.

## What the predictions rest on

**A scratch sample** on scratch seeds that no H run uses: 300 runs of `H1_single` with 10, 30 and 100 devices and 80 with 300, 80 of each `H1_decoys` cell, 24, 12 and 2 of the 7-day cells, 120 and 24 of `H3_filler`, and 20 to 120 of the others. Its numbers are not results. Its attackers have the same training as those of the full run, because the training seeds are fixed. The 7-day cells with 300 devices have two runs each, so their basis is thin.

Most items are expected to hold. Their value is that they can still fail with more runs, and that the rules were fixed first.

# H1: one record

## 1. With 100 and 300 devices every attacker passes the pass bar

**Prediction.** In `H1_single` all nine attackers pass at 100 and at 300 devices.

**Basis.** Sample: 17 of 18 pass, at 0.3% to 1.1%. With 300 devices the observer of every link is undecided, at 0.9% [0.0, 3.1] against 1.67%.

**Failure.** Any attacker fails the bar. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes. The observer of every link with 300 devices is the one to watch.

## 2. Over all records every attacker is near a plain guess

**Prediction.** With 30, 100 and 300 devices all nine attackers, and with 10 devices all but the observer of every link, name at most 1.5 times as many records as a plain guess.

**Basis.** Sample: 0.94 to 1.22 times.

**Failure.** Any rate above 1.5 times a guess.

**Can fail.** Yes.

## 3. Among 10 devices the observer of every link does better than a guess, at most twice as well

**Prediction.** Its interval lies wholly above 10%, and its rate is at most 20%.

**Basis.** Sample: 16.7% [15.4, 18.2]. G7 reported 11.8% and G7T 12.1%, with the weaker estimate.

**Failure.** The interval reaches down to 10%, or the rate is above 20%.

**Can fail.** Yes. This is a known weakness of very small crowds. Item 4 tests the remedy.

## 4. System decoys bring every attacker in a small crowd near a plain guess

**Prediction.** In `H1_decoys` with 10 and 30 devices all nine attackers name at most 1.5 times as many records as a plain guess.

**Basis.** Sample: 0.67 to 1.27 times. The observer of every link with 10 devices goes from 16.7% to 1.1%.

**Failure.** Any rate above 1.5 times a guess.

**Can fail.** Yes.

## 5. No attacker has a group of guesses that is right more than half the time

**Prediction.** Rank an attacker's guesses from the most confident down. In `H1_single` the largest group from the top that is right more than half the time holds at most 1 in 2,000 of the guesses. This holds for all nine attackers at every crowd size, but for the observer of every link with 10 devices.

**Basis.** Sample: none in 34 of 35 cases, and 0.008% in the other, which is 5 guesses.

**Failure.** Any group is larger.

**Can fail.** Yes. The observer of every link with 10 devices had such a group in the sample, 0.6% of its guesses. That is reported without a prediction. The paper says that no attacker has one with bundles, at any crowd size.

## 6. The time from capture to publication

**Prediction.** With the setting off: 50 to 58 minutes on average and 95% within 75 minutes, at every crowd size. With the setting on, devices always online: 15 to 22 hours on average.

**Basis.** Sample: 52.7 to 54.9 minutes, 95% within 66 to 69. 17.4 to 18.9 hours.

**Failure.** Any number outside its range.

**Can fail.** Yes. The paper says 49 to 52 minutes and 12.8 to 14.5 hours. The credential now starts its hold at the mark, which costs a few minutes. The hours are longer because of item 13.

## 7. Every capture that leaves a device publishes

**Prediction.** No capture of the scored window that left in a bundle is without a record, in any cell of H1 and H2.

**Basis.** Sample: none lost of about 4.2 million. It tests the 2-hour match window. With 30 minutes, delayed records would be lost.

**Failure.** One or more lost.

**Can fail.** Yes. Captures that are still waiting for a place are counted apart, in item 13.

# H2: linked records

## 8. The delay setting keeps linked records under the limit

**Prediction.** In both delay cells all seven attackers pass the limit for every K up to 50, with 30, 100 and 300 devices.

**Basis.** Sample: 252 of 252. The highest is 8.3% [7.3, 9.7], the validator that knows the gaps, with 30 devices offline 20% of the time. G7T had 4.8%.

**Failure.** Any attacker fails. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes. 30 devices offline 20% of the time come closest. The observer of every link was never tested with the setting before.

## 9. With 100 devices and more, also for the devices that miss the most

**Prediction.** At K = 50, devices that missed over 10% of their bundles pass the limit with 100 and 300 devices, in both delay cells, for the three attackers that know the gaps.

**Basis.** Sample: 2.3% to 9.2%. Two of 12 are undecided, with 100 devices offline 5% of the time: 8.8% [7.3, 10.3] and 9.2% [7.0, 11.4]. G7T had 5.6%.

**Failure.** As in item 8.

**Can fail.** Yes. This is the least certain item. With 30 devices the group was at 11.7% to 19.4%. That is reported without a prediction.

## 10. Without the setting, missed bundles expose linked records

**Prediction.** In `H2_off5_7d` at K = 50 the whole interval of the three attackers that know the gaps is above 10%, at every crowd size.

**Basis.** Sample: 51% to 53% with 30 devices, 41% to 44% with 100, 32% to 35% with 300.

**Failure.** Any interval reaches down to 10%.

**Can fail.** Yes. It is the control for items 8 and 9.

## 11. Devices that never miss a bundle are not exposed

**Prediction.** In `H2_off5_7d`, without the delay setting, devices that sent every bundle pass the limit of 1 in 10 at K = 50, for all seven attackers with 100 and 300 devices.

**Basis.** Sample: 0.0% to 0.7%. With 30 devices the validator that knows the gaps was at 8.3% [5.5, 11.0]. That is reported without a prediction.

**Failure.** As in item 8.

**Can fail.** Yes.

## 12. The daily release is a peak of 7 to 11 times the normal rate

**Prediction.** At the credential servers and at the content servers, the busiest minute after the daily mark brings 7 to 11 times the packets of a normal minute, in every cell of H2. Normal is the average from 2 hours after the daily mark to the next one.

**Basis.** Sample: 8.3 to 8.9 times. Over the release hour the average is 6.3 to 6.7 times. An ordinary mark also makes a peak, of 2.6 times.

**Failure.** Any value outside.

**Can fail.** Yes. Every device sends 2 submissions with a 24-hour mark in every bundle, filler or not, so the peak does not depend on how many use the setting.

## 13. Two places a bundle are too few for the busiest devices with the delay setting

**Prediction.** In both delay cells, with 100 and 300 devices, 3% to 10% of the devices take more than the 192 captures a day that they can send, and some captures have not left by the end of the run.

**Basis.** Sample: 6.0% to 6.7% of the devices. 7% to 17% of the week's captures had not left more than a day after the week.

**Failure.** The share is outside the range, or no capture waits.

**Can fail.** Yes. It follows from the capture rates that the simulation assumes, which are not measured on real devices.

# H3: controls

## 14. No party tells a filler packet from a real one with the same kind of mark

**Prediction.** In `H3_filler` the packet score of all seven parties lies between 0.49 and 0.51 with the whole interval, at 100 and 300 devices.

**Basis.** Sample: 0.498 to 0.504. The score is the area under the ROC curve, and 0.5 is a coin.

**Why "of the same kind".** The first and the second relay read the marks. In a cell where all devices have the setting off, no place with a 24-hour mark holds a capture, so whoever reads the marks knows 2 places in 10 for filler. They are the same 2 in 10 in every bundle of every device, so this names nobody. Over all packets their score is 0.61. The tables give both.

**Failure.** Any interval lies wholly outside. An interval that crosses a limit leaves the item undecided.

**Can fail.** Yes.

## 15. No party with one role tells which bundles hold a capture

**Prediction.** The bundle score of the outside observer, the observer of every link, the first relay and the validator lies between 0.49 and 0.51, and that of one node with every role between 0.50 and 0.52, with the whole interval, at 100 and 300 devices.

**Basis.** Sample: 0.495 to 0.507, and 0.503 to 0.505 for one node with every role. G3 had 0.509 for that node.

**Failure.** As in item 14.

**Can fail.** Yes.

## 16. Every attacker with a classifier passes the pass bar

**Prediction.** All five parties that see the device pass with their classifier, at 100 and 300 devices.

**Basis.** Sample: 9 of 10 pass. The validator with 300 devices is undecided, at 0.8% [0.0, 2.0] against 1.67%, with 24 runs.

**Failure.** As in item 1.

**Can fail.** Yes.

## 17. When everyone recognizes filler, every attacker fails the pass bar

**Prediction.** In `H3_control` all nine attackers fail at 100 and 300 devices.

**Basis.** Sample: 18 of 18, at 40% to 48% and 15% to 23%.

**Failure.** Any attacker passes. An undecided verdict leaves the item undecided.

**Can fail.** Yes. If it does, item 1 counts for less.

## 18. The filler test finds every planted mistake

**Prediction.** The lower end of the interval is above these limits, and the attackers in the last column fail the pass bar.

| Mistake | Party | Packet score, at least | Sample | Fails the pass bar |
|---|---|---|---|---|
| Filler fully recognizable by size | All seven | 0.95 | 0.988 to 1.000 | All five with a classifier |
| Filler sizes from the lower 90% of the range | All seven | 0.55 | 0.573 to 0.633 | Outside observer, observer of every link |
| Real packets first in every bundle | Outside observer, observer of every link | 0.85 | 0.886 | None |
| | First relay, one node with every role | 0.58 | 0.610 | |
| The first relay holds filler 10 s longer | First relay, one node with every role | 0.57 | 0.607 | None |

**Failure.** Any score is too low, or an attacker in the last column passes.

**Can fail.** Yes. If it does, the test is too weak, and items 14 to 16 count for less.

## 19. Without the marks a content channel server does better than a guess

**Prediction.** In `H3_no_mark` its interval lies wholly above 1.5 times a plain guess, at every crowd size.

**Basis.** Sample: 1.9 to 2.2 times. The paper says 2.9 to 3.7 times, on the earlier schedule.

**Failure.** Any interval reaches down to 1.5 times.

**Can fail.** Yes. It shows what the marks are for.

## 20. Without the filler schedule every attacker fails the pass bar

**Prediction.** In `H3_none` all eight attackers of that cell fail at 100 and 300 devices.

**Basis.** Sample: 16 of 16, at 43% to 46%.

**Failure.** Any attacker passes. An undecided verdict leaves the item undecided.

**Can fail.** Yes. It shows what the bundles are for.

## Reported without a prediction

- The largest group of right guesses, and the ROC area, for the observer of every link with 10 devices.
- Linked records in every cell for K from 1 to 20, and every group of devices by activity and by bundles missed.
- The group that misses over 10% of its bundles with 30 devices, and devices that never miss a bundle with 30 devices.
- The data per device and day, the longest time to publication, and the size of the queues at the second relays.
- `H3_none` and `H3_no_mark` for every attacker beside those of items 19 and 20.

## What the H series cannot show

- **How often real devices miss bundles, and how many captures they take.** Items 9 to 13 rest on assumptions.
- **What changed because of the design and what because of the attackers.** H differs from G in both.
- **A crowd in which some use the delay setting and some do not.** All devices of a cell have the same setting, and the attackers know it.
- **An attacker that delays or drops packets, or several nodes together.**
- **That an app and the servers get it right.**

## Addendum: approved as written

Sam approved the predictions, with 2 places a bundle for the 24-hour mark, before any H run on evaluation seeds. The dry run had been made by then, with one or two runs of every cell on dry-run seeds, to measure time, memory and disk. No item and no rule of `judge_h.py` was changed after it.
