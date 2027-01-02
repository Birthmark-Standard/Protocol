# Plan and draft predictions for H5: every photo waits for a 6-hour mark

**Draft.** Nothing is built and nothing has run. The ranges below are fixed when Sam approves this file, after a trial on dry-run seeds.

**When H5 was designed.** H5 was designed after the results of H1 to H4 were known. The 6-hour segment was chosen after scratch tests of 3, 6, 12 and 24 hours. Those tests are the basis of the draft ranges.

**What this file sets.** Predictions only. There are no pass marks and no limits.

## The questions

- **H5a.** How much does a mandatory 6-hour segment lower the rate at which photos that share a device are traced to it?
- **H5b.** How much of that is lost when outages are long, such as a device that is off overnight?
- **H5c.** Does the change open anything new for an attacker with one photo?
- **H5d.** How long do photos take to publish, and how high is the peak load at the servers?

## The change to the design

| Part | Now | H5 |
|---|---|---|
| Mark of an ordinary place | Every 15 minutes | Every 6 hours: 0:05, 6:05, 12:05 and 18:05 |
| Release at the second relays | At the mark | In small batches over 60 minutes, in random order, as in the daily release |
| Mark of a 24-hour place | 12:05 | The same |
| Places in a bundle | 8 ordinary and 2 with a 24-hour mark | The same |

Everything else stays as it is:

- A device sends 30 packets every 15 minutes, with filler in every empty place.
- The mark is on all three packets. The three second relays hold to it, then apply their own hold.
- The validator checks every submission before it publishes.
- The registry publishes every 15 minutes, and the match window is 2 hours.

**The 24-hour setting stays as an option.** Its mark falls together with the 12:05 segment, so the time of a record does not show which of the two it used. The price is a higher peak at 12:05.

**Why it should help.** A device that is offline for 2 hours and returns before the segment ends still sends its photos for the same mark as everybody else. Its gap shows in the time of its records only when the device is offline as the segment closes.

## The cells

| Cell | Devices | Runs | What it is |
|---|---|---|---|
| `H5_now_off5_7d` | 30, 100, 300 | 100, 100, 30 | The current design. Outages of 2 hours on average |
| `H5_seg6_off5_7d` | 30, 100, 300 | 100, 100, 30 | 6-hour segments. Outages of 2 hours on average |
| `H5_now_long_7d` | 30, 100, 300 | 100, 100, 30 | The current design. Outages of 8 hours on average |
| `H5_seg6_long_7d` | 30, 100, 300 | 100, 100, 30 | 6-hour segments. Outages of 8 hours on average |
| `H5_seg6_single` | 10, 30, 100, 300 | 100, 100, 100, 30 | 6-hour segments, one photo at a time, devices always online, 2 days |

- **Offline share.** 5% of the time on average in the four 7-day cells. Each device has a share of its own.
- **Delay setting.** Off. K is 1, 2, 5, 10, 20 and 50. The main case is K = 10, and K = 50 is the stress test.
- **Seeds.** The evaluation seeds of the H series, with the longer run of `H2_delay_off5_7d` around the same 7 days. The captures are then the same in the four 7-day cells and in `H2_delay_off5_7d`. The outages of 2 hours are also the same in its two cells and there.
- **Why the current design runs again.** A 6-hour segment needs more time before and after the scored week than `H2_off5_7d` has. A longer run has other captures on the same seed. So the comparison needs the current design on the longer run.
- **The 24-hour setting** is not run again. Its rates come from `H2_delay_off5_7d`, run by run.

## The attackers

**7-day cells.** The seven of H2: the passive observer, the observer of every link, the validator, the content channel server, the second relay, and the versions of the observer and the validator that know which bundles each device missed.

**One photo.** All nine attackers of H1.

They know the 6-hour marks and the release over an hour, and their timing models are built for them. Their method does not change.

**The validator is made stronger than it is.** A second relay releases the packets of a segment in random order. So the validator sees how many submissions each device had in a segment, but not which bundles were missing. The simulation still tells the attacker that knows the gaps exactly which ones. Its rate is an upper estimate.

**The observer is made stronger too.** The simulation lets it follow a device through every outage. In practice a new IP address after an outage can break the trail.

## What the draft predictions rest on

**Scratch tests** on seeds that no series uses. The attacker knew every gap. It was simpler than those of the H series, and it reads 9 places with a 6-hour mark where H5 has 8. Its scripts are not in the repository, and its numbers are not results.

How often that attacker was right, in percent, with 95% intervals:

| Devices, runs | Outages | Design | K = 10 | K = 50 |
|---|---|---|---|---|
| 30, 24 runs | 2 h | Now | 24.9 ± 1.5 | 55.3 ± 2.7 |
| 30, 24 runs | 2 h | 6 h | 7.6 ± 1.0 | 15.3 ± 1.9 |
| 100, 10 runs | 2 h | Now | 15.5 ± 1.3 | 45.8 ± 2.6 |
| 100, 10 runs | 2 h | 6 h | 3.4 ± 0.7 | 8.9 ± 1.2 |
| 300, 4 runs | 2 h | Now | 10.6 ± 1.0 | 38.6 ± 1.3 |
| 300, 4 runs | 2 h | 6 h | 1.4 ± 0.4 | 5.0 ± 1.2 |
| 30, 24 runs | 8 h | Now | 25.5 ± 2.5 | 44.4 ± 3.0 |
| 30, 24 runs | 8 h | 6 h | 16.4 ± 1.5 | 30.0 ± 2.8 |

**How it compares with H2.** For the current design, the observer and the validator that know the gaps are right on 21.6% to 22.5%, 13.8% to 15.1% and 9.4% to 9.7% at K = 10 in H2. The scratch attacker is a little above them. So the ranges below reach further down than up.

# Draft predictions

A prediction fails if the result of the full run lies outside its range. The interval is reported beside it, but does not decide.

## 1. 6-hour segments, outages of 2 hours

The rate of the observer that knows the gaps, and of the validator that knows the gaps. Each has to lie in the range.

| Devices | K = 10 | K = 50 | A plain guess | `H2_delay_off5_7d`, K = 10 and 50 |
|---|---|---|---|---|
| 30 | 5% to 9.5% | 11% to 19% | 3.3% | 4.2% to 4.8%, and 4.6% to 6.1% |
| 100 | 2% to 4.5% | 6% to 11% | 1.0% | 1.4% to 1.6%, and 1.8% to 2.2% |
| 300 | 0.8% to 2% | 3% to 7% | 0.33% | 0.6% to 0.7%, and 0.6% to 0.9% |

**Basis.** The scratch tests.

**What would prove it wrong.** A rate outside its range for either attacker at any of the three crowds. A rate above it means that the gaps still show more than the scratch tests found.

**Can fail.** Yes. The 300-device range rests on 4 runs.

## 2. 6-hour segments, outages of 8 hours

**Prediction.** With 30 devices both attackers are right on 12% to 20% at K = 10, and on 22% to 35% at K = 50.

**With 100 and 300 devices** there is no basis yet. Their ranges are set after the trial.

**Basis.** The scratch test. An outage of 8 hours can cover a whole segment. The device then has no records from it, and that shows.

**What would prove it wrong.** A rate outside its range.

**Can fail.** Yes.

## 3. One photo

**Prediction.** In `H5_seg6_single` with 30, 100 and 300 devices, all nine attackers name at most 1.5 times as many records as a plain guess.

With 10 devices there is no prediction. The observer of every link already does better than a guess there in H1.

**Basis.** In H1 the same attackers were at most 1.24 times a guess. A wider segment mixes more bundles for each record.

**What would prove it wrong.** Any rate above 1.5 times a guess.

**Can fail.** Yes. The release over an hour is new for ordinary photos.

## 4. Time to publication

**Prediction.** In `H5_seg6_off5_7d` with 30 and 100 devices, half of the photos publish within 4.2 to 4.9 hours, and 95% within 6.8 to 8 hours.

With 300 devices it is reported without a prediction. A few very busy devices with long queues moved it in the scratch test.

**Basis.** The scratch tests: 4.5 and 7.3 hours with 30 and with 100 devices.

**What would prove it wrong.** A time outside its range.

**Can fail.** Yes. H5 has 8 places with a 6-hour mark, and the scratch tests had 9.

## 5. No capture is lost

**Prediction.** Every capture of the scored window that leaves its device publishes, in all five cells.

**Basis.** None was lost in the scratch tests. It tests the 2-hour match window against the release over an hour.

**What would prove it wrong.** One or more lost. Captures still waiting for a place are counted apart.

**Can fail.** Yes.

## 6. The peak at the servers

**Prediction.** At the content channel servers, against the average over the whole day, the busiest 10 minutes are 8 to 12 times the average after 12:05, and 4 to 6.5 times after the other three marks.

**Basis.** Arithmetic. A device sends 40 submissions an hour. The release after 12:05 has 192 of the last segment and 192 with a 24-hour mark, in one hour. That is 9.6 times the average. The other three have 192, which is 4.8 times. In the scratch tests the busiest 10 minutes were 1.02 to 1.07 times the figure from the same arithmetic, for segments of 3 and 6 hours.

**What would prove it wrong.** A peak outside its range.

**Can fail.** Yes.

# What is reported without a prediction

- All seven attackers at every K, beside the current design and the 24-hour setting, with the difference and an interval that pairs the runs.
- The devices that missed more than 10% of their bundles. They are the most exposed.
- The ROC area of the confidence, and how often the most confident 1%, 5% and 10% of guesses are right.

# What H5 does not test

- Other lengths of segment. The scratch tests put 3 hours at 11.9% and 12 hours at 5.6%, with 30 devices and K = 10.
- Devices of which some have the 24-hour setting on. The attackers are built for cells in which all devices have the same setting.
- The filler test of H3 under the new marks. Real and filler packets take the same marks here, as they did there.
- Outages at a fixed time of day. Here outages come at any hour. If many devices are off every night, they share the gap. That could help them or not.

# The stages

**Stage 1, then stop.**

1. Build it with new options that are off by default. Every existing cell must give bit-identical runs, with a test. The new cells go at the end of the list, and `python -m sna.h all` still runs H1 to H3 only.
2. Run the tests, and a trial of 5 runs for each crowd on dry-run seeds.
3. Set the missing ranges, and change a draft range only where the trial gives a reason. Write down each change and its reason in this file.
4. Report the trial, the ranges and the run time. Wait for approval.

**Stage 2, after approval.**

5. Commit this file unchanged, run everything, and write `RESULTS_H5.md` with a JSON table.
6. Say which predictions held and which failed.

**Time.** About 4 to 6 hours for the full run on the cloud machine, from the speed of the H2 cells there. The trial measures it.

**Not changed.** `results/H`, `results/H4`, `PREDICTIONS_H.md`, `PREDICTIONS_H4.md`, the result files, `judge_h.py`, `EVIDENCE.md` and `Docs/`.

# To decide before stage 1

1. **The time of the marks.** This plan puts the 24-hour mark together with the 12:05 segment. That hides which setting a photo used. The other way is a 24-hour mark between two segments, such as 15:05. That halves the peak at 12:05, but the time of a record then shows its setting.
2. **The wait.** A photo publishes after 4.5 hours in the typical case, and after more than 7 hours in 1 of 20 cases. H5 measures this. It does not say whether people accept it.
