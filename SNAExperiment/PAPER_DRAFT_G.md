# APPENDIX B: SIMULATION

## B.1 Overview

The ProVerif models of Appendix A have no notion of timing, packet size or volume. This appendix measures what those reveal. The claim under test is that timing and traffic analysis do not let an attacker link a device to its content reliably enough to act on. The claim covers the attackers tested here, which are passive.

An attacker starts from a registry record and names one device. The share of right decisions is the device-named accuracy. Chance is a uniform guess among the devices in the run.

Eight vantages are tested. The passive observer sees the packets that leave each device and the public registry. The observer of every link also sees every packet between servers, and is told which hop each packet is on. Five are single servers with their own keys and exact event timing: a first relay, C, the validator, a gatekeeper and a content channel server. The last is one node with the keys and timing of every role it holds in a transaction. None is a coalition of several nodes.

## B.2 Setup

**Bundles.** Every device sends 30 packets every 15 minutes, from a random start of its own. The 30 packets are 10 submissions of three packets each. Empty places hold filler. A device with more than 10 waiting captures sends the rest in the next bundles, in order. Filler takes the full path of a real submission. The hashes in its three packets do not match, so no content is confirmed and no record forms. No server is told which submissions are filler.

**Marks.** The second relays hold content packets, and C holds its verdict, until 5, 20, 35 or 50 minutes past the hour. The device names the first of these marks that is at least 15 minutes away. The registry publishes every 15 minutes. The other holds are those of Table 2.

**The delay setting.** A user can turn on a delay for all captures of a device. Its records then publish once every 24 hours. The length is the same for everyone who uses it. The setting is off unless this appendix says otherwise.

**Devices.** Every device captures at a rate of its own, drawn from a lognormal law, and some devices capture in sessions. A daily rhythm is added. The mean is 3 captures an hour. The busiest 1% of devices capture more than 20 an hour. There are no decoy identities.

**Runs.** Twenty Registry Nodes, one validator and three active gatekeepers operate per run, and every node is compromised in turn. Crowds of 10, 31, 103 and 308 devices are tested, with 400, 400, 1,000 and 400 runs. In all, 80,918, 79,574, 311,026 and 383,259 records are scored. Each attacker works with timing distributions built on seeds that no evaluation run uses, so it has a correct model of the system’s delays. Intervals are 95%, resampling whole runs.

**Predictions.** The design was tested in seven experiments. The predictions of each, and the rules that judge them, were fixed before its run. Of 61 predictions, 59 held. The two that failed concern the waiting time of a few very busy devices, and a software check whose margin did not allow for ties. Neither concerns how often a device is named. The companion repository has the predictions, the results and both failures (SNAExperiment/ANALYSIS_G.md).

## B.3 Results for Single Records

No vantage names the device measurably better than chance, with 103 or with 308 devices (Table B.1). The same holds for the busiest 1% of devices. The limit fixed before the run was five times chance for that group, or 4.85% and 1.62%, with the whole interval below it. All sixteen results pass.

Table B.1. Device-named accuracy (percent) for single records. All devices are online. Brackets are 95% intervals.

| Vantage | 103 devices, all | 103 devices, busiest 1% | 308 devices, all | 308 devices, busiest 1% |
|---|---|---|---|---|
| Passive observer | 0.93 [0.84, 1.04] | 0.86 [0.11, 2.03] | 0.31 [0.27, 0.36] | 0.14 [0.00, 0.43] |
| Observer of every link | 0.96 [0.87, 1.06] | 1.00 [0.20, 2.25] | 0.33 [0.28, 0.37] | 0.14 [0.00, 0.44] |
| First relay | 0.94 [0.85, 1.04] | 0.87 [0.11, 2.05] | 0.32 [0.28, 0.36] | 0.14 [0.00, 0.43] |
| C | 0.94 [0.87, 1.02] | 0.73 [0.25, 1.31] | 0.31 [0.27, 0.35] | 0.16 [0.00, 0.47] |
| Validator | 0.96 [0.91, 1.02] | 1.00 [0.65, 1.40] | 0.32 [0.30, 0.35] | 0.23 [0.10, 0.38] |
| Gatekeeper | 0.94 [0.87, 1.00] | 0.84 [0.39, 1.42] | 0.32 [0.28, 0.36] | 0.19 [0.01, 0.55] |
| Content channel server | 0.98 [0.94, 1.02] | 0.87 [0.63, 1.16] | 0.32 [0.29, 0.34] | 0.35 [0.24, 0.48] |
| One node, every role | 0.95 [0.89, 1.02] | 0.76 [0.34, 1.27] | 0.31 [0.28, 0.35] | 0.21 [0.04, 0.53] |
| Chance | 0.97 | 0.97 | 0.32 | 0.32 |

**The busiest devices.** Without bundles, volume gives a device away. Among 103 devices, the passive observer names the busiest 1% on 60.5% of their records. Decoys sent at random times do not change that, because a busy device still sends more than the others (Table B.2). With bundles every device sends the same amount, and the rate falls to chance. An earlier experiment, with 103 decoy identities and the same decoys from each device, gave 48.8% [38.2, 58.6] among 103 real devices and 26.8% [20.7, 32.8] among 308.

Table B.2. Device-named accuracy of the passive observer (percent), without and with bundles. The first two rows run on the same captures.

| Design | 103 devices, all | 103 devices, busiest 1% | 308 devices, all | 308 devices, busiest 1% |
|---|---|---|---|---|
| No protection of volume | 11.59 [10.89, 12.34] | 60.50 [56.11, 64.85] | 5.91 [5.59, 6.25] | 36.08 [32.90, 39.36] |
| Decoys at random times | 9.87 [9.18, 10.65] | 61.12 [56.18, 65.66] | 4.87 [4.53, 5.23] | 37.18 [33.80, 40.60] |
| Bundles | 0.93 [0.84, 1.04] | 0.86 [0.11, 2.03] | 0.31 [0.27, 0.36] | 0.14 [0.00, 0.43] |
| Chance | 0.97 | 0.97 | 0.32 | 0.32 |

**Small crowds.** With 31 devices every vantage is at chance: 2.99% to 3.19% against 3.23%. With 10 devices two vantages are above chance by a small margin. The observer of every link is right 11.78% [10.60, 13.04] of the time and the content channel server 10.71% [10.11, 11.39], against 10%.

## B.4 Confidence Analysis

The claim criterion asks whether an attacker can tell which of its guesses are right. Rank a vantage’s guesses from the most confident to the least, and ask whether any group of them, counted from the most confident guess down, is right more than half the time. An attacker who acts only on such a group is right more often than wrong. A guess is one record at one compromised node. Its confidence is the share of the posterior that the named device holds.

**With bundles no vantage has such a group,** with 10, 31, 103 or 308 devices (Table B.3). Confidence does not separate right guesses from wrong ones either. The area under the ROC curve is 0.47 to 0.52 with 103 and 308 devices, where 0.5 is no separation. With 10 devices it is 0.50 to 0.57, the highest for the observer of every link. High confidence carries no information. With 10 devices the content channel server states a confidence of 0.2 or more on 33,162 guesses, up to 0.96, and is right on 10.7% of them. Chance is 10%.

**Without bundles confidence separates in part.** The ROC area is 0.63 to 0.67 in every design. Some vantages have a group that is right more than half the time, but it is small: at most 1.05% of the guesses without decoy identities, and at most 0.26% with them.

Table B.3. The claim criterion for single records, by design. Decoy identities are 103 further senders that behave like devices.

| Design | Devices | Vantages with a group right more than half the time | Largest group, share of guesses | ROC area |
|---|---|---|---|---|
| No protection of volume | 103 | 7 of 7 | 1.05% | 0.66 to 0.67 |
| | 308 | 1 of 7 | 3 guesses | 0.66 |
| The same, with decoy identities | 103 | 0 of 7 | none | 0.65 |
| | 308 | 2 of 7 | 0.04% | 0.65 |
| Decoys at random times | 103 | 5 of 7 | 0.90% | 0.66 |
| | 308 | 0 of 7 | none | 0.65 to 0.66 |
| The same, with decoy identities | 103 | 2 of 7 | 0.26% | 0.63 to 0.65 |
| | 308 | 2 of 7 | 5 guesses | 0.64 to 0.65 |
| Bundles | 103 | 0 of 8 | none | 0.47 to 0.51 |
| | 308 | 0 of 8 | none | 0.49 to 0.52 |

**The criterion does not replace the result for the busiest devices.** Without bundles an observer names the busiest 1% on up to 61% of their records, and most of its guesses are still wrong. It names a busy device far more often than that device is the source, so it catches most of the device’s records along with many that belong to others. The two measures belong together: Table B.2 shows how exposed a device is, and this section shows how sure an attacker can be.

## B.5 Linked Records

An attacker may know that several records come from one device, for example because one account published them. It then combines its evidence and names one device for all of them. This section tests K records from one device over a week of watching.

**The signal is absence.** A device that is offline sends no bundle, so it cannot be the source of a record that was in transit just then. Devices that never miss a bundle give nothing away. With 50 linked records and a week of watching, the passive observer is right 3.3%, 1.0% and 0.3% of the time with 31, 103 and 308 devices, which is chance (60 packets every 30 minutes, the same number of packets an hour).

**When devices miss bundles, linked records expose them.** In Table B.4 devices are offline 5% of the time on average, in outages with a mean of 2 hours, and the attacker knows which bundles each device missed. With 50 linked records it is right 54.0%, 43.9% and 35.6% of the time.

**The delay setting prevents this.** A device is then ruled out only if it sent nothing that could have reached the same daily mark. The limit fixed before the run was 1 in 10 for up to 50 linked records, averaged over the devices. Five attackers were tested at three crowd sizes and six values of K, with devices offline 5% and 20% of the time. All 180 results are below the limit. The highest is 4.9% [4.4, 5.5], with 31 devices offline 20% of the time.

Table B.4. Device-named accuracy (percent) for K linked records, a week of watching, for the passive observer that knows which bundles each device missed.

| K | 31 devices, no delay | 31 devices, delay | 103 devices, no delay | 103 devices, delay | 308 devices, no delay | 308 devices, delay |
|---|---|---|---|---|---|---|
| 1 | 6.4 | 3.4 | 3.5 | 1.0 | 2.0 | 0.4 |
| 5 | 15.2 | 3.5 | 8.6 | 1.2 | 4.8 | 0.3 |
| 10 | 22.9 | 3.8 | 14.2 | 1.2 | 9.3 | 0.4 |
| 20 | 34.7 | 3.7 | 24.4 | 1.4 | 17.7 | 0.5 |
| 50 | 54.0 [52.6, 55.4] | 3.9 [3.5, 4.3] | 43.9 [43.2, 44.7] | 1.4 [1.3, 1.6] | 35.6 [34.9, 36.3] | 0.4 [0.4, 0.5] |
| Chance | 3.2 | 3.2 | 1.0 | 1.0 | 0.3 | 0.3 |

**A single record is also affected.** Table B.1 has devices that are always online. In the first row of Table B.4 devices miss bundles, and the attacker does 2 to 6 times better than chance on one record. With the delay setting it is at chance.

**The risk is uneven.** Devices that missed over 10% of their bundles, 16% of all devices, carry most of it. With the delay setting and 50 linked records they are named 14.1% [12.2, 16.1] of the time among 31 devices, 5.9% [5.3, 6.6] among 103 and 2.1% [1.7, 2.6] among 308. Only the smallest crowd is above 1 in 10.

## B.6 Controls

**Recognizable filler.** When every party can recognize filler, the same attackers name the busiest 1% on 34% to 53% of their records with 103 devices, and on 20% to 24% with 308. All sixteen results fail the limit of Appendix B.3. With 103 devices all eight vantages also have a group that is right more than half the time, of up to 0.16% of the guesses. The tests can therefore detect a failure.

**Can any party recognize filler?** A classifier was trained for each party on everything that party can see. For single packets the area under the ROC curve is 0.499 to 0.502 for all seven parties. For whole bundles it is 0.499 to 0.504 for a party with one role, and 0.506 and 0.504 for one node with every role, with 103 and 308 devices. Using the classifier, that node still names devices at chance over all records. The classifiers found all four mistakes that were planted on purpose. The largest was filler that never uses the top tenth of the range of packet sizes: it raised the rate on the busiest 1% to 23.0% [19.0, 27.3].

**Marks removed.** Without the marks a content channel server names the device 2.9 to 3.7 times as often as chance, at all four crowd sizes. It knows when its content arrived, and the marks remove that knowledge.

**Bundles left out.** When devices do not send bundles that hold no capture, the validator names the busiest 1% on 8.2% [6.6, 10.1] of their records with 103 devices, and the limit is broken. Every bundle has to be sent.

The planted mistakes, the marks and the omitted bundles were tested with 60 packets every 30 minutes, which sends the same number of packets an hour.

## B.7 Cost

Table B.5. Time from capture to publication, and data, for three schedules. Marks and registry batches are as frequent as the bundles, 103 devices.

| Schedule | Mean time | 95% within | Mean time, busiest 1% | Data per device and day |
|---|---|---|---|---|
| 30 packets every 15 minutes | 51 min | 67 min | 83 min | 1.33 MB |
| 60 packets every 30 minutes | 73 min | 94 min | 103 min | 1.33 MB |
| 60 packets every 60 minutes | 110 min | 175 min | 215 min | 0.67 MB |

All three schedules pass the limit of Appendix B.3 for all eight vantages. The size of the crowd does not change the mean time: it is 49 minutes with 10 devices and 52 with 308. With the delay setting the mean time is 12.8 to 14.5 hours. Each gatekeeper checks 960 submissions per device and day, because filler cannot be told apart. A device sends up to 40 captures an hour without a queue.

## B.8 Limits of the Simulation

- **Offline devices are an assumption.** How often real devices miss a bundle has not been measured. Longer outages weaken the protection of linked records.
- **Capture rates are a model.** They are not measured on users of the system.
- **All attackers are passive.** None delays, drops or injects packets. Table A.2, row 7 argues those cases.
- **No coalitions.** Several nodes that work together were not simulated, beyond one node with every role.
- **At most 50 linked records and one week.** A longer watch gives an attacker more evidence.
- **The observer of every link was not tested with the delay setting.**
- **It is a simulation.** No implementation has been measured.
