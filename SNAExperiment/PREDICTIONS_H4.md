# Predictions for H4: photos that an attacker already knows share a device

Written after a trial on dry-run seeds and before any H4 run on evaluation seeds. The predictions are fixed when this file is committed and approved.

**When H4 was designed.** H4 was designed after the results of H1 to H3 were known. K = 10 was chosen as the main case after the K = 50 results of H2 were seen. The H2 rates that H4 is compared with were also known.

**What this file sets.** Predictions only. There are no pass marks and no limits.

## The questions

- **H4a.** How much does the traffic schedule protect photos that an attacker already knows share a device?
- **H4b.** What does the validator's stored log reveal about such photos, to an attacker with no live access?

## The design

| Part | Value |
|---|---|
| Devices and runs | 30, 100 and 300 devices, with 100, 100 and 30 runs |
| Length | 7 days are scored |
| Offline | 5% of the time on average. An outage lasts 2 hours on average, and each device has a share of its own |
| Delay setting | Off |
| K, the number of photos known to share a device | 1, 2, 5, 10, 20, 50 |
| Main case | K = 10 |
| Stress test | K = 50 |
| Seeds | The evaluation seeds of `H2_off5_7d` |

The same seeds give the same captures and the same outages. So each run of H4a, H4b and H2 has a partner in the other two.

### H4a: `H4_none_off5_7d`

The arm "none" of `H3_none`: no bundles, no filler and no marks. It has two additions.

- **Outages.** Each device has exactly the outages it has in `H2_off5_7d`. A capture taken during an outage starts on its way when the outage ends. Any other capture starts at once.
- **Length.** 7 days, as in H2.

Everything else is as in `H3_none`:

- The device still holds each packet for a random time by itself, 2 minutes on average for the credential packet and 4 for the content packets.
- Records publish every 2 minutes. In H2 they publish every 15 minutes.
- A content channel server waits 30 minutes for a matching quorum. In H2 it waits 2 hours.

So the difference between H4a and H2 is that between the whole earlier way of sending and the whole current design. It is not the effect of the filler alone.

### H4b: `H4_log_off5_7d`

The traffic is that of `H2_off5_7d`, with the schedule on. Only the attacker differs.

## The attackers

| Attacker | Cell | What it has |
|---|---|---|
| Passive observer | H4a | The packets that leave each device, and the public registry |
| Validator | H4a | Its own replies with the device and the time of each, and the public registry |
| Stored log | H4b | The validator's transaction log and the public registry |

**H4a.** The evidence and the timing models are those of `H3_none`.

**H4b.** The log has one row for each accepted transaction, filler included: a random ID, the calendar date on which the validator received it, and the device. It has no time of day, and the order of its rows says nothing. The attacker does not have the order of entry, the live view or the list of missed bundles. This is how it works:

1. It counts the entries of each device on each date.
2. For each record it takes the publication time and works out the probability that the validator received it on each date. The time from receipt to publication is 2 to 26 minutes in model runs. So only a record published in the first 26 minutes after midnight has two possible dates. One published at 00:00 was received the day before.
3. The score of a device for a record is the logarithm of its entries on each date times the probability of that date.

**K records.** All three attackers join K records as in H2. The scores of the K records are added up. The score of a device is taken against its mean over all records. The attacker names the device with the highest sum. Each device with at least K records gives three guesses, and every guess counts the same.

## What the predictions rest on

**The trial.** 5 runs for each crowd on dry-run seeds, with the timing models of the full run. Its numbers are not results. They are in `results/H4_dry_run/tables/h4.md`.

**A check of the stored log.** With every device always online, the log must give a plain guess. In 60 runs with 30 devices and 12 with 100, on scratch seeds, it did at every K. The largest distance from a plain guess was 1.6 standard errors.

A prediction fails if the rate over all guesses in the full run lies outside its range. The interval of the rate is reported beside it, but does not decide.

# H4a: without the schedule

## 1. The passive observer at K = 10

| Devices | Prediction, right | Trial, right (lowest and highest run) | H2, the same attacker | H2, the attacker that knows the gaps |
|---|---|---|---|---|
| 30 | 95% to 99% | 97.1% (94.4 to 98.9) | 11.0% | 22.5% |
| 100 | 91% to 96% | 93.5% (91.0 to 96.0) | 5.3% | 15.1% |
| 300 | 88% to 92% | 89.9% (89.1 to 91.3) | 2.6% | 9.7% |

**Basis.** The trial. Without filler a packet leaves only when there is a capture. For one record, several devices sent something at a fitting time. For ten records, it is rare that a second device sent something at a fitting time for all of them. The rate falls with the crowd, because more devices fit by chance.

**What would prove it wrong.** A rate outside its range at any of the three crowds.

**Can fail.** Yes. The trial has 5 runs. With 30 devices, one device gives 3 of the 90 guesses of a run, so a few devices move the rate of a run by several points.

## 2. The validator at K = 10

| Devices | Prediction, right | Trial, right (lowest and highest run) | H2, the same attacker | H2, the attacker that knows the gaps |
|---|---|---|---|---|
| 30 | 95% to 99% | 98.0% (96.7 to 100.0) | 9.9% | 21.6% |
| 100 | 92% to 97% | 95.5% (94.0 to 97.3) | 4.6% | 13.8% |
| 300 | 88% to 92% | 90.3% (89.1 to 92.1) | 2.3% | 9.4% |

**Basis.** The trial. The validator sees one reply for each capture, and the observer sees three packets. Both times fit the record about equally well, so the two attackers are close.

**What would prove it wrong.** A rate outside its range at any of the three crowds.

**Can fail.** Yes, for the same reason.

The H2 rates are known. So items 1 and 2 also fix the difference between H4a and H2, and it gets no prediction of its own.

# H4b: the stored log

## 3. The stored log at K = 10

| Devices | Prediction, right | A plain guess | Trial, right (lowest and highest run) | H2, the validator with live access |
|---|---|---|---|---|
| 30 | 2.0% to 5.0% | 3.3% | 3.3% (0.0 to 5.6) | 9.9% |
| 100 | 0.7% to 1.6% | 1.0% | 1.1% (0.7 to 1.3) | 4.6% |
| 300 | 0.2% to 0.8% | 0.33% | 0.5% (0.2 to 0.8) | 2.3% |

**Basis.** The trial, and how the log is filled. A device that is online sends the same number of transactions every day, whether or not it takes photos. So the count of a date says how long the device was online on that date, and nothing about its photos. A record on a date can rule out a device that was offline on the whole date. That is rare, because an outage lasts 2 hours on average.

**What would prove it wrong.** A rate outside its range at any of the three crowds. A rate above the range means that the dates of a device's outages say more about its photos than the trial shows. A rate below it means that the trial was too small.

**Can fail.** Yes. The trial has 450 guesses with 30 devices, and 15 of them were right. In the trial the attacker mostly named devices that missed more than 10% of their bundles, at 66% to 84% of its guesses. A few devices with long outages can move the rate.

# What is not predicted

These are reported for every crowd, attacker and K without a prediction: the other values of K, the ROC area of the confidence, and how often the most confident 1%, 5% and 10% of guesses are right.
