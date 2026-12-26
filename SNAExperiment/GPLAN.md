# G series plan

The G series tests a new device mechanism: the fixed bundle. Every phone sends the same number of packets on the same schedule, with or without pictures.

**Status.** Sam has locked the design, and it is built (`sna/g.py`, `sna/gscore.py`). Checks on the build found two leaks. Sam added the hourly mark, which closes them for crowds of 30 phones and more. It is now part of the locked design. G1 is done: the bundle passes the pass bar for all eight attackers at R = 100 and 300, and eight of nine predictions hold (`RESULTS_G1.md`). G3 is done: no party can tell filler from real packets, and all eleven predictions hold (`RESULTS_G3.md`). G2 is done: with the delay setting on, linked photos stay under the limit of 1 in 10, and all twelve predictions hold (`RESULTS_G2.md`). G5 is done: unlinked filler does as well as filler that C can read, and closes the leak at ten phones (`RESULTS_G5.md`). G6 is done: 24 hours for everyone who uses the delay setting beats 12 hours, and beats a second step for some (`RESULTS_G6.md`). G4 is done: 30 packets every 15 minutes, with marks and batches every 15 minutes, are as safe for single photos and publish in 51 minutes in place of 88, for the same data (`RESULTS_G4.md`). Sam changed the schedule to that. G7 is done: the final design holds as a whole, and all eight predictions hold (`RESULTS_G7.md`). `ANALYSIS_G.md` pulls G1 to G7 together. **G8 is closed.** It was two screening runs and changed nothing in the design. The first is the G8 screen. It asked whether the second relays can release by their own clock, in place of the publication mark. Every arm it ran fails the pass rule, so no full G8 run is planned (`RESULTS_G8_SCREEN.md`). A second screen kept the mark and cut the lead time from 15 to 5 minutes. It publishes 10 minutes sooner, but fails the pass rule by 1 to 2 points on linked photos and in the crowd of 10 (`RESULTS_G8_LEAD.md`). Sam decided to keep the lead time of 15 minutes. See "G8: relay release". G7T is done: part of G7 again, with attackers trained on 80 model runs. The G7 numbers hold, and all five predictions hold (`RESULTS_G7T.md`). The phone test is set aside until an app is built (`PHONE_TEST.md`). The paper states the assumption about offline phones. `PAPER_DRAFT_G.md` is a draft of the paper's Appendix B, and `PAPER_CHANGES_G.md` lists what else changes in the paper.

This file holds the plan. It holds no predictions. `PREDICTIONS_G1.md` holds those of G1. Each G experiment gets its own `PREDICTIONS_G<n>.md`, committed before its run.

## Why a new series

F1 measured the F mechanism (partials, rule 1 and the hourly batch). In the mixed population at R = 100, the passive observer named the top 1% of devices on 48.78% of their records and the other 95% on 0.73% (`archive/RESULTS_F1.md`, `archive/ANALYSIS_F1.md`). The cause is volume. The observer names the busiest sender in the hour before a batch.

The bundle removes that signal at the phone. It replaces partials and rule 1, so F2 to F12 as planned would measure a mechanism that is no longer proposed.

## The bundle

Set by Sam:

- **Size.** 30 packets: 10 submissions of 3 packets each.
- **Schedule.** One bundle every 15 minutes. Changed by Sam after G4, from 60 packets every 30 minutes. If the phone test shows that phones cannot send every 15 minutes in the background, the design goes back to that.
- **Filler.** Empty places are filled with filler packets. With no pictures, the bundle is all filler.
- **Queue.** Up to 40 submissions an hour go out without queuing. The rest wait for the next bundle, first in, first out.
- **Addresses.** Nothing forces a change of IP address.

Locked with it:

- **Start offset.** Each phone has its own random start offset within the 15 minutes.
- **Submissions.** The three packets of a submission go in the same bundle, to three different first relays. The device's own holds are removed, because the wait for the bundle replaces them.
- **Filler credentials.** Every bundle carries 10 credentials that the validator checks. Filler takes the full path.
- **Unlinked filler.** Added by Sam after G5. The three packets of a filler submission carry hashes that do not match. Nobody marks filler and nobody knows it in advance, C included. C sends it on, the gatekeepers check and post it, and the content servers drop its content after 30 minutes without a match. No record can form. G1, G2 and G3 were run with filler that C could read and drop. G5 shows that this changes nothing for the attackers they test, except for the better.
- **The mark, every 15 minutes.** Hourly until G4, and called the hourly mark in G1 to G6. The second relays hold content packets, and C holds after the verdict, until the next mark: 5, 20, 35 and 50 minutes past the hour. The phone writes the mark into the layers that the second relay and C read, and picks the first mark at least 15 minutes ahead. Added after the checks on the build.
- **Old mechanism.** Partials and rule 1 are off. The registry batch stays, every 15 minutes in place of every hour.
- **Delay setting.** A setting for a whole phone or project, off by default. Its photos publish at the next 24-hour mark. The second relay holds the content packets and C holds the verdict. There is one length for everyone who uses it. Set by Sam after G6. Before that the marks were 12 hours apart, and G2 was run that way.
- **System decoys.** None by default. They stay as an option for launch, while fewer than about 30 phones are active.

## Checks on the build

These checks used scratch seeds and the full build. They are exploratory, like the scratch tests below. No number here may be reported as a result.

**The question.** Does the bundle hold against every vantage, including an observer that sees every link and a compromised content server? No system decoys. Records of all devices, as the share named ("caught"):

*All devices*

| Vantage | R = 10 | R = 30 | R = 100 | R = 300 |
|---|---|---|---|---|
| A plain guess | 10.0% | 3.2% | 0.97% | 0.32% |
| Passive observer, without the mark | 9.8% [7.8, 12.0] | 3.9% [2.8, 5.1] | 0.9% [0.7, 1.2] | 0.4% [0.2, 0.6] |
| Observer of every link, without the mark | 25.1% [22.3, 28.4] | 6.8% [5.0, 9.3] | 1.4% [1.0, 1.7] | 0.5% [0.3, 0.8] |
| Content server, without the mark | 29.0% [27.6, 30.4] | 10.6% [9.8, 11.6] | 3.6% [3.3, 3.9] | 1.3% [1.1, 1.6] |
| Validator, without the mark | 10.5% [9.6, 11.4] | 3.7% [3.1, 4.4] | 1.1% [0.9, 1.3] | 0.5% [0.2, 1.2] |
| Passive observer, with the hourly mark | 10.6% [8.9, 12.5] | 3.3% [2.7, 4.1] | 0.8% [0.6, 1.0] | 0.4% [0.2, 0.5] |
| Observer of every link, with the hourly mark | 15.0% [12.4, 17.6] | 3.1% [2.5, 3.8] | 0.8% [0.7, 1.0] | 0.2% [0.1, 0.4] |
| Content server, with the hourly mark | 11.0% [9.6, 12.5] | 3.1% [2.7, 3.5] | 0.8% [0.7, 1.0] | 0.4% [0.3, 0.5] |
| Validator, with the hourly mark | 10.9% [9.9, 12.0] | 3.6% [3.1, 4.2] | 1.1% [0.9, 1.3] | 0.3% [0.1, 0.4] |

*Top 5% of devices*

| Vantage | R = 10 | R = 30 | R = 100 | R = 300 |
|---|---|---|---|---|
| A plain guess | 10.0% | 3.2% | 0.97% | 0.32% |
| Passive observer, without the mark | 14.6% [3.3, 29.4] | 7.9% [2.3, 14.0] | 0.8% [0.1, 1.7] | 0.0% [0.0, 0.0] |
| Observer of every link, without the mark | 76.1% [61.1, 88.8] | 18.5% [9.1, 31.6] | 2.9% [1.4, 4.5] | 0.0% [0.0, 0.0] |
| Content server, without the mark | 31.6% [23.4, 40.5] | 11.8% [8.2, 15.9] | 4.3% [3.2, 5.6] | 1.3% [0.5, 2.7] |
| Validator, without the mark | 11.6% [7.8, 15.0] | 5.8% [2.5, 9.5] | 1.3% [0.7, 2.2] | 1.2% [0.0, 3.9] |
| Passive observer, with the hourly mark | 5.8% [0.0, 16.4] | 2.7% [0.0, 6.3] | 0.3% [0.0, 0.9] | 0.0% [0.0, 0.0] |
| Observer of every link, with the hourly mark | 35.5% [18.1, 54.6] | 1.2% [0.0, 3.1] | 0.2% [0.0, 0.6] | 0.0% [0.0, 0.0] |
| Content server, with the hourly mark | 12.1% [5.5, 19.6] | 3.0% [1.4, 4.9] | 0.5% [0.1, 0.9] | 0.0% [0.0, 0.0] |
| Validator, with the hourly mark | 13.4% [8.2, 18.2] | 4.6% [1.9, 7.8] | 0.8% [0.3, 1.6] | 0.0% [0.0, 0.1] |

100 runs per cell, 16 at R = 300. The first hop, the credential processor, the gatekeeper and the combined view stay near the passive observer in every cell.

**What it shows**

- **The bundle does its job.** At R = 100 the passive observer names the top 1% on 1.0% [0.0, 3.1] of their records, against 61.5% [48.2, 74.4] under the F mechanism. A plain guess is 0.97%.
- **The test can detect a failure.** With filler recognizable to all, the same observer reaches 51.5% [40.1, 62.0]. The F mechanism figure comes from 40 runs, the others from 100.
- **Leak 1: a compromised content server.** It names about three to four times as many records as a guess, at every R. For the top 1% at R = 100 it reaches 5.5% [3.2, 8.5], which is above the pass bar of five times a guess. This is without the mark.
- **Leak 2: an observer of every link, in small crowds.** C contacts the gatekeepers only for real submissions, so the number of real submissions in a bundle can be partly traced back. For the top 5% this gives 76.1% at R = 10 and 18.5% at R = 30. At R = 100 it is 2.9% [1.4, 4.5].

**The fix for both: one mark an hour.** The second relays hold content packets, and C holds after the verdict, until 35 minutes past the hour. Everything sent in the hour before then leaves together, so neither arrival times nor C's sends point back to a bundle. The phone writes the mark into the layers that the second relay and C read. It picks the first mark at least 15 minutes ahead. The mechanism is the one of the delay setting, with an hourly mark for everyone.

- **Effect.** Every vantage is at a plain guess at R = 30, 100 and 300. At R = 10 one leak is left: the observer of every link names the top 5% on 35.5% [18.1, 54.6] of their records, and all devices on 15.0% [12.4, 17.6]. The likely reason: with 10 phones, the number of records in a batch says a lot about who was busy. Launch decoys close it: with 103 system decoys and the mark, the same observer names the top 5% on 0.0% [0.0, 0.0] and all devices on 0.4% [0.1, 1.0], against a guess of 0.91% (60 runs).
- **Cost.** Mean time from capture to publication goes from 61 to about 87 minutes. No extra packets. No records lost.
- **The control still works with the mark.** With filler recognizable to all, the passive observer names the top 1% on 52.0% [38.0, 63.7] at R = 100 (60 runs).
- **Checked timings.** A later mark misses the next batch: at :40, 3.6% of records miss it, and at :45, 26%.

**System decoys alone do not replace the mark.** With 103 system decoys and no mark, the observer of every link falls to 1.2% [0.2, 2.5] at R = 10 and 0.7% [0.3, 1.2] at R = 30, near a guess. The content server is still at about three to four times a guess.

## The interval and scale: a first look

Sam asked for bundles every 15, 30 and 60 minutes at R = 100 and R = 300 (103 and 308 phones), to see how the latency can change as the system grows. G4 now holds these cells. The numbers below come from scratch seeds. They are exploratory. No number here may be reported as a result.

Three clocks set the latency: the bundle, the mark and the registry batch. Each interval is run in two forms: only the bundles change, or the marks and batches follow the bundles. At 60 minutes the two are the same. A bundle has 60 packets unless the row says otherwise.

**Minutes from capture to publication** (40 runs at R = 100, 16 at R = 300)

| Schedule | MB a day per phone | R = 100: mean / 95% | R = 300: mean / 95% | Top 1% of devices, mean: R = 100 / R = 300 |
|---|---|---|---|---|
| 15 min | 2.66 | 48 / 64 | 49 / 65 | 50 / 56 |
| 15 min, 30 packets | 1.33 | 50 / 66 | 53 / 70 | 69 / 103 |
| 30 min | 1.33 | 71 / 93 | 74 / 97 | 88 / 126 |
| 15 min, marks and batches hourly | 2.66 | 77 / 106 | 78 / 107 | 80 / 85 |
| 30 min, marks and batches hourly (locked) | 1.33 | 87 / 119 | 89 / 124 | 104 / 140 |
| 60 min | 0.67 | 108 / 165 | 111 / 179 | 192 / 230 |

At 60 minutes, about 1% of captures were still queued when the run ended and are left out, so its true times are slightly longer.

**One photo at a time: records named, all devices** (35 runs at R = 100, 14 or 15 at R = 300)

| Schedule | R = 100, passive | R = 100, content server | R = 300, passive | R = 300, content server |
|---|---|---|---|---|
| A plain guess | 0.97% | 0.97% | 0.32% | 0.32% |
| 15 min | 1.2% [0.5, 2.6] | 0.9% [0.7, 1.3] | 0.4% [0.2, 0.6] | 0.3% [0.3, 0.4] |
| 15 min, 30 packets | 1.4% [0.6, 2.8] | 0.9% [0.7, 1.4] | 0.4% [0.2, 0.6] | 0.4% [0.3, 0.6] |
| 30 min | 0.9% [0.6, 1.2] | 0.9% [0.7, 1.1] | 0.3% [0.2, 0.5] | 0.3% [0.2, 0.5] |
| 15 min, marks and batches hourly | 0.9% [0.6, 1.4] | 0.9% [0.6, 1.2] | 0.3% [0.2, 0.5] | 0.2% [0.1, 0.4] |
| 30 min, marks and batches hourly (locked) | 0.8% [0.6, 1.0] | 0.8% [0.7, 1.0] | 0.5% [0.2, 0.7] | 0.4% [0.2, 0.5] |
| 60 min | 1.2% [0.8, 1.6] | 1.1% [0.8, 1.4] | 0.4% [0.2, 0.5] | 0.4% [0.2, 0.5] |

**Photos known to share a phone, one day, phones offline 5% of the time, an outside observer that knows each phone's gaps** (24 runs)

| Marks and batches | R = 100, K = 20 | R = 300, K = 20 | R = 100, K = 50 | R = 300, K = 50 |
|---|---|---|---|---|
| Every hour (locked) | 17.3% [15.8, 18.8] | 10.8% [9.9, 11.7] | 22.7% [20.1, 25.3] | 14.2% [12.9, 15.4] |
| Every 30 min | 22.9% [21.2, 24.5] | 16.6% [15.5, 17.6] | 29.6% [26.5, 32.9] | 21.7% [19.8, 23.4] |
| Every 15 min | 22.4% [20.8, 24.1] | 16.8% [15.7, 17.9] | 29.1% [26.5, 31.8] | 22.5% [20.8, 24.3] |

**What it shows**

- **The schedule sets the latency. The number of phones does not.** The mean is within 3 minutes between R = 100 and R = 300 in every row.
- **Changing the bundles alone saves little.** From 30 to 15 minutes it saves about 10 minutes. When the marks and batches follow, 15 minutes brings the mean from about 87 to about 48.
- **For one photo, every schedule is near a plain guess at both scales.** One figure is open: the top 1% at R = 100 with 15-minute batches is 6.1% [0.0, 22.5]. It rests on 28 devices and needs the full run.
- **For linked photos, faster publication costs protection, and a larger crowd pays for it.** At K = 20, 308 phones on the 15-minute schedule are named about as often as 103 phones on the hourly one.
- **30 packets every 15 minutes costs the same data as the locked bundle** and publishes in about 50 minutes. The busiest devices queue longer than with 60 packets.
- **60 minutes halves the data**, and the top 1% of devices wait more than three hours at R = 300.

**Reading for the design.** Start with the locked schedule. Shorten the marks and batches as the number of active phones grows. The delay setting stays the stronger protection for linked photos. It is not yet tested together with the faster schedules. G4 and G2 measure this in full, and more values of R would show where each step is safe.

## The filler test: a first look

The whole mechanism rests on one thing: nobody but C can tell filler from real packets, and C does not see the phone. `sna/gclass.py` tests it. These checks used scratch seeds. They are exploratory. No number here may be reported as a result.

**How it works.** For each party, a classifier is trained on labeled traffic with everything that party can see: sizes, timing, holds, order, load, and for the observer of every link its trace. It answers two questions.

- *Packet:* is this packet real?
- *Bundle:* does this phone's bundle hold any real submission? This is the question that matters, because it is what names a busy phone.

The score is the area under the ROC curve within a clock hour. 0.5 is a coin. 1.0 is always right.

**The locked design**

| Party | Packet, R = 100 | Bundle, R = 100 | Packet, R = 300 | Bundle, R = 300 |
|---|---|---|---|---|
| Outside observer | 0.500 [0.498, 0.502] | 0.494 [0.486, 0.502] | 0.501 [0.499, 0.503] | 0.501 [0.496, 0.508] |
| Observer of every link | 0.500 [0.498, 0.502] | 0.497 [0.487, 0.506] | 0.501 [0.499, 0.503] | 0.506 [0.498, 0.513] |
| First relay | 0.499 [0.493, 0.505] | 0.504 [0.498, 0.510] | 0.501 [0.496, 0.506] | 0.492 [0.486, 0.497] |
| Second relay | 0.501 [0.494, 0.509] | - | 0.502 [0.496, 0.507] | - |
| Validator | 0.501 [0.498, 0.504] | 0.495 [0.489, 0.502] | 0.498 [0.495, 0.501] | 0.497 [0.491, 0.504] |
| Content server, on arrival | 0.500 [0.498, 0.502] | - | 0.500 [0.498, 0.502] | - |
| One node, every role | 0.499 [0.493, 0.505] | 0.506 [0.503, 0.509] | 0.501 [0.497, 0.505] | 0.502 [0.498, 0.506] |

40 runs at R = 100, 16 at R = 300. Every party is within 0.01 of a coin. A few intervals miss 0.5 by a hair, on both sides, as expected among this many.

- **Against the pass bar.** At R = 100 every attacker with its classifier passes. At R = 300 no record of the top 1% was named, but 16 runs are too few for the bar, so the verdict is undecided.
- **Without the hourly mark** the observer of every link reaches 0.536 [0.526, 0.546] for bundles, and one node with every role 0.519 [0.516, 0.522]. The mark removes both.

**Planted mistakes.** The same test on filler with a deliberate flaw (R = 100, 16 runs each). They show that the test finds a difference, and what an app must not do.

| Mistake | Best packet score | Best bundle score | Top 1% named by the best attacker |
|---|---|---|---|
| Filler fully recognizable by size | 1.000 [1.000, 1.000] | 0.994 [0.993, 0.995] | 34.0% [19.0, 53.1] |
| Filler sizes from the lower 90% of the range | 0.643 [0.638, 0.647] | 0.616 [0.598, 0.632] | 26.9% [6.0, 43.6] |
| The first relay holds filler 10 seconds longer | 0.600 [0.592, 0.607] | 0.529 [0.523, 0.535] | 5.1% [0.0, 14.5] |
| Real packets always leave first in the bundle | 0.898 [0.891, 0.907] | 0.502 [0.493, 0.511] | 2.0% [0.0, 7.8] |

- **A small size difference is enough to break the design.** Filler that never uses the top tenth of the size range fails the pass bar.
- **Order alone does no harm here.** It shows which packets come first, not how many are real. Combined with another flaw it could.

**What this test cannot show.** In the simulator, filler and real packets come from the same code, so the test shows that the design does not give filler away. It cannot show that an app gets it right. Requirements for the app and the servers:

1. Filler and real packets draw their size from the same range with the same law.
2. The packets of a bundle are shuffled, and all are built before the first one leaves. The time to build a real packet must not show.
3. Relays, the validator and the content servers run the same code on both, with the same holds.
4. Errors, retries and logs treat both alike until C's verdict. Target from G3: under 3% of the filler recognizable to anyone. The design passes at 7% and fails at 10% (`RESULTS_G3.md`).
5. The same test runs on captured traffic from the phone test.

## What the scratch tests showed

These tests are exploratory. They used scratch seeds, had no written predictions, and ran a shortcut version of the bundle at R = 100 only. Their code is not in the repository. No number in this section may be reported as a result.

**Outside observer** (300 runs, 302 devices in the top 1%). Chance is about 0.5%.

| Case | Top 1% named | All devices named |
|---|---|---|
| F mechanism | 42.14% [35.67, 48.59] | 6.36% |
| Bundle, every bundle sent | 0.06% [0.00, 0.20] | 0.46% |
| Half of the all-filler bundles skipped, observer has learned who skips | 1.44% [0.32, 2.82] | 1.04% |
| No all-filler bundles, observer has learned who skips | 2.97% [1.23, 5.01] | 1.43% |
| One relay can recognize filler | 16.50% [12.31, 20.91] | 3.16% |
| Everyone can recognize filler | 27.86% [23.22, 32.70] | 4.29% |

**Validator** (100 runs, 91 devices in the top 1%).

| Case | Top 1% named | All devices named |
|---|---|---|
| F mechanism | 45.63% [34.89, 56.67] | 6.45% |
| Bundle | 43.46% [34.42, 52.94] | 5.33% |

**Cost.**

| | F mechanism | Bundle |
|---|---|---|
| Data per phone | about 0.35 MB a day | about 1.3 MB a day |
| Mean time from capture to publication, all devices | 48 minutes | 61 minutes |
| The same, top 1% | 49 minutes | 72 minutes |

Under the bundle, 32% of the top 1%'s submissions queue past their first bundle. For the other 95% it is 0.02%.

## Three problems to solve first

### 1. The validator still sees volume: fix found in a scratch test

The validator learns the device behind every credential it checks. If filler never reaches it, it counts each phone's real submissions, and the bundle changes nothing for it. The passive observer would fall to chance and the validator would stay at about 43% for the top 1%. The claim that one compromised component does no better than a passive observer would fail.

**The fix: filler credentials.** Every bundle carries 20 credentials that the validator checks, real or filler. Filler takes the same path as a real submission:

- its three packets go through both relays to C and to the two content servers;
- C sends the credential to the validator and gets a verdict;
- C then drops it. It sends nothing to the gatekeepers, so nothing is published;
- the content servers drop it on their own, because no board quorum arrives within 30 minutes.

The mark that says "filler" sits in the part of the credential packet that only C can read. C learns which credentials are filler and does not learn the device.

**Scratch result, validator** (R = 100, 200 runs, 204 devices in the top 1%, filler simulated as real events):

| Credentials per bundle | Top 1% named | All devices named |
|---|---|---|
| Real ones only | 40.77% [35.26, 46.66] | 5.55% |
| Topped up to 5, validator knows the rule | 40.77% [35.26, 46.66] | 5.51% |
| Topped up to 10, validator knows the rule | 40.46% [35.00, 46.33] | 5.36% |
| **Always 20** | **0.26% [0.00, 0.86]** | **0.55%** |
| 20, half of the all-filler bundles skipped, validator has learned who skips | 2.49% [0.80, 4.65] | 1.06% |
| 20, no all-filler bundles, validator has learned who skips | 5.20% [2.45, 8.40] | 1.70% |

A smaller top-up does not work, because the busiest devices go above it.

**Scratch result, every vantage** (60 runs, records of the top 5% of devices only, bundle with 20 credentials):

| Vantage | Top 1% named | Top 5% named |
|---|---|---|
| Passive observer | 0.0% [0.0, 0.0] | 0.8% [0.0, 2.2] |
| First hop | 0.0% [0.0, 0.0] | 0.6% [0.0, 1.6] |
| Credential processor | 0.0% [0.0, 0.0] | 0.5% [0.0, 1.4] |
| Validator | 1.2% [0.0, 4.0] | 0.9% [0.0, 2.1] |
| Gatekeeper | 0.0% [0.0, 0.0] | 0.5% [0.0, 1.4] |
| Content server | 1.4% [0.4, 2.5] | 1.7% [1.1, 2.5] |
| Combined | 0.1% [0.0, 0.2] | 0.6% [0.1, 1.4] |

**Effects on the protocol:**

- **Tokens.** No pool runs out. The device computes each token itself, from the date and a daily count.
- **Validator load.** 960 checks per phone per day, against about 75 real submissions for an average phone in the simulated population. The daily header window has to cover all 960.
- **Transaction log.** The log keeps an entry per accepted transaction for up to three years. It grows about 13 times. In return it no longer shows how many pictures a phone took on a date: every phone has the same count.
- **Claims.** A filler token must carry a claim that looks real to the validator.

These four points still need a check against the protocol papers.

### 2. The passive observer in the simulator is narrower than the paper's

The simulated passive observer sees packets leaving phones and the registry's records. It does not follow packets from relay to relay. The paper's privacy adversary monitors the whole network (Protocol paper, Section 4.1).

Under the bundle this gap matters more, because the three packets of a submission leave together, not minutes apart. Filler credentials help here: filler now takes the full path, so it no longer stops earlier than a real packet. The first visible difference is after C, which contacts the gatekeepers only for real submissions.

G needs an observer that sees every link. It is now built (H5). See "Checks on the build".

### 3. Offline gaps add up over days: fix found in a scratch test

A phone that is offline sends no bundle. An attacker that knows K records share a device can rule out phones whose gaps do not fit. Records also cluster just after a phone reconnects.

**The attacker.** It sees which bundles every phone sent, for a week, and names the phone that best explains all K publication times.

- The validator can do this if it is compromised for that week. Its stored log is not enough, because the log holds dates only.
- An outside observer can do it only while it can follow the phone. A change of IP address breaks the trail.

**The test.** A direct model of bundles and publication times, not the full simulator. It uses the F population's activity law and publication delays measured in the simulator. The offline pattern is an assumption: outages of 2 hours on average, with a different offline share for each phone. 206 phones, 7 days, 2,400 decisions per cell. Chance is 0.5%.

| Case | K = 1 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|
| No mechanism, real sends visible | 2.6% | 37.3% | 61.3% | 85.1% |
| Bundle, phones always on | 0.3% | 0.5% | 0.4% | 0.6% |
| Bundle, offline 1% of the time | 0.8% | 2.6% | 4.2% | 9.5% |
| Bundle, offline 5% | 1.8% | 7.9% | 15.8% | 30.7% |
| Bundle, offline 20% | 2.8% | 25.7% | 43.7% | 67.0% |
| Bundle, half of the all-filler bundles skipped | 1.0% | 5.4% | 12.1% | 33.1% |

A larger crowd helps, but not enough alone. With 5,000 phones offline 5% of the time, K = 50 still gives 16.7%.

**The fix: publish less often.** When the registry batch covers more hours, most phones have sent something in every batch, so gaps rule out few of them.

| Registry batch | Offline 5%, K = 20 | Offline 5%, K = 50 | Offline 20%, K = 20 | Offline 20%, K = 50 |
|---|---|---|---|---|
| Every hour (now) | 15.8% | 30.7% | 43.7% | 67.0% |
| Every 6 hours | 4.1% | 6.9% | 10.6% | 21.2% |
| Every 12 hours | 1.8% | 2.8% | 3.4% | 7.5% |
| Every 24 hours | 1.1% | 1.1% | 1.6% | 2.6% |

With 5,000 phones offline 20% of the time and a 12-hour batch, K = 50 gives 1.2%.

The cost is time to publication: about 6 more hours on average for a 12-hour batch, and about 12 for a 24-hour batch.

**Letting users choose the delay.** Tested in the same model: 206 phones, 2,400 decisions per cell, and an attacker that knows which photos were delayed. "Delayed" means published at the next 12-hour mark. All other photos publish hourly.

| K linked photos | Offline 5%, K = 1 | Offline 5%, K = 50 | Offline 20%, K = 1 | Offline 20%, K = 50 |
|---|---|---|---|---|
| All hourly | 1.6% | 29.9% | 2.3% | 66.0% |
| **All delayed** | **0.8%** | **2.7%** | **0.6%** | **6.6%** |
| 9 in 10 delayed | - | 5.5% | - | 20.1% |
| Half delayed | - | 17.3% | - | 50.7% |
| All delayed, a random wait of 0 to 12 hours | 0.9% | 3.0% | 0.8% | 7.8% |
| All delayed, a random wait of 0 to 24 hours | 0.4% | 1.4% | 0.7% | 2.5% |

- **The delay works as well for one user as for everyone,** if that user delays every photo that can be linked to them.
- **It should be a setting, not a choice per photo.** The hourly photos set the exposure. Forgetting 1 photo in 10 gives back part of the protection.
- **A single photo needs it least.** One photo with no known link to others is close to chance under the hourly batch.

**Who holds the photo matters.** If the content servers hold it, a compromised content server still sees when it arrived. A content server handles about 1 photo in 10.

| All delayed 12 hours, compromised content server | Offline 5%, K = 50 | Offline 20%, K = 50 |
|---|---|---|
| The content servers hold the photo | 20.8% | 47.2% |
| **The relays hold it to the 12-hour mark** | **2.8%** | **6.9%** |

The same applies to the hourly batch: a compromised content server raises K = 50 from 29.9% to 45.9% with phones offline 5% of the time, and relays that hold to the hour take it back to 30.1%.

**Proposed form:**

- a setting on the phone, for the whole phone or for one project. Off by default;
- the second relay holds the content packets to the 12-hour mark. The instruction sits in the layer that only the second relay reads. That relay sees neither the phone's address nor the content;
- credentials still go to the validator at once, so it sees no difference between phones. C holds the submission after the verdict and contacts the gatekeepers at the mark.

The build confirms that the 30-minute quorum limit loses no records at a 12-hour mark. Not tested: whether C or a relay can work out who uses the setting.

## Are system decoys still needed? Tested in scratch

"System decoys" here means the simulator's filler identities: phones that do not exist, run by the system (103 beside 103 real phones at R = 100). They are not the filler packets inside a real phone's bundle.

With them removed, only real phones send. Bundle with 20 credentials, filler as real events. Rates over all records, and for the top 1% of devices:

| Real phones | System decoys | A plain guess | F mechanism, passive, top 1% | Bundle, passive, top 1% | Bundle, passive, all | Bundle, validator, all |
|---|---|---|---|---|---|---|
| 10 | none | 10.0% | 97.5% | 15.9% [3.3, 32.8] | 10.9% | 9.5% |
| 31 | none | 3.2% | 87.0% | 2.5% [0.0, 8.4] | 3.2% | 3.2% |
| 103 | none | 0.97% | 61.9% | 0.0% [0.0, 0.0] | 0.8% | 1.0% |
| 103 | 103 | 0.49% | 46.6% | 0.0% [0.0, 0.0] | 0.4% | 0.5% |
| 308 | none | 0.32% | 40.6% | 0.0% [0.0, 0.0] | 0.3% | 0.4% |
| 308 | 103 | 0.24% | 27.8% | 0.0% [0.0, 0.0] | 0.1% | 0.4% |

- **With the bundle, the rate is a plain guess among the phones present,** with or without system decoys. Their only effect is a larger crowd.
- **Under the F mechanism they mattered more,** because they competed for the place of busiest sender.
- **Without them the registry is half the size at R = 100:** 276 records an hour against 554.

**Every vantage, 103 real phones, no system decoys** (60 runs, top 5% of devices only): every vantage is at or below 1.2% for the top 5%, except the content server at 3.8% [2.8, 4.9]. For the top 1% the content server is at 3.3% [1.4, 6.0]. With system decoys it was 1.7% and 1.4%. That is about three to four times a plain guess in both cases. Relays that hold content to the hour are the likely fix, not yet tested here.

**Linked records over a week** (offline 5% of the time, K = 50):

| Real phones | Hourly | All delayed to 12 hours |
|---|---|---|
| 31 | 45.7% | 9.5% |
| 103 | 35.6% | 5.2% |
| 206 | 28.9% | 2.0% |
| 308 | 27.3% | 2.6% |

**Conclusion.** System decoys are not needed once a few hundred phones are active. Below that they still add crowd, so they stay as an option for launch. A system decoy that is never offline would stand out over days, so it has to copy real gaps.

## The experiments

| ID | Question | R | Main cells |
|---|---|---|---|
| G1 | Does the bundle hold for every vantage, with and without system decoys? | 10, 30, 100, 300 | Bundle, bundle without the hourly mark, F mechanism and no mechanism, in the mixed population and in W0. Each with system decoys and with none. All of F1's vantages. The bundle cells also have the observer that sees every link. Positive control: filler recognizable to all |
| G2 | Can an attacker that collects a phone's records over days find it? | 30, 100, 300, no system decoys | K = 1, 2, 5, 10, 20, 50 records known to share a device, over 1 and 7 days. Phones always on, and phones with offline gaps. Observers with and without knowledge of each phone's gaps |
| G3 | Can any party tell filler from real packets? | 100, and the locked design at 300 | A classifier per vantage, trained on labeled traffic. First relay, second relay, C, the validator and the observer that sees every link. The match rate when 0, 10, 50 and 100% of filler is recognized |
| G6 | Which way of offering the 24-hour step protects phones that are often offline? | 30, 100, 300 | 24 hours for all, or only for phones that miss over 10% of their bundles. 7 days, offline 5% and 20% of the time |
| G7 | Does the final design hold as a whole? | 10 to 300 | Small crowds, with and without system decoys. The control, the filler test, and linked photos with and without the 24-hour delay setting, on 30 packets every 15 minutes with unlinked filler |
| G4 | Which interval, at which scale? What does it cost? | 100, 300 | Bundles every 15, 30 and 60 minutes at both R, in two forms: only the bundles change, or the marks and registry batches follow them. Every vantage. Time to publication (mean, median, 95%), data per phone, validator load and queue. At R = 100 only: 30, 60 and 90 packets, and 20, 50 and 100% of all-filler bundles skipped |

| G5 | Does unlinked filler do as well as the filler that C can read? | 10, 30, 100, 300 | The locked bundle with unlinked filler, with system decoys. Beside it, without system decoys, and without the hourly mark. Every vantage. The filler test at R = 100 and 300. Each cell runs on G1's traffic, so it pairs with a G1 cell |

G2 and G3 are the most likely to break the design.

- **G2.** The scratch test shows that gaps identify a phone under the hourly batch. G2 repeats it in the full simulator, with the delay setting on and off, a compromised content server, and the offline pattern from the phone test.
- **G3.** The whole mechanism rests on filler being unrecognizable.

### G5: unlinked filler

Asked for by Sam. A filler packet does everything that a real packet does, but the three packets of a filler submission carry hashes that do not match. The architecture joins a credential to its content only by that hash. So no filler can form a record.

| Step | Filler now | Unlinked filler |
|---|---|---|
| Phone, both relays, validator | Same as real | Same as real |
| C | Reads a "filler" mark and drops it after the verdict | Cannot tell it. Signs it and sends it to the three gatekeepers |
| Gatekeepers and match boards | Never see it | Check and post it, as any other |
| Content servers | No quorum, dropped after 30 minutes | No matching hash, dropped after 30 minutes |
| Registry | No record | No record |

System decoys stay as they are: their submissions are linked and do make records.

**What cannot change.** What leaves the phones, what the validator sees, and which records publish when are the same, packet for packet. So the outside observer, the first hop, the validator and the content servers do as in G1.

**What can change.**

- **C learns nothing.** A compromised C no longer sees which submissions are real. The mark that says "filler" is gone, and with it the need to trust C with it.
- **C's sends to the gatekeepers are constant.** The observer of every link used them to trace photos. At R = 10 that is the one leak G1 found.
- **The gatekeepers carry the filler too.** Each phone adds 960 checks a day at each gatekeeper, in place of one per photo.

The option is `filler_linked = False`. It is off by default. The cells are `G5_unlinked*`. Done: `RESULTS_G5.md`.

### G6: the 24-hour step of the delay setting

G2 found that phones that miss over 10% of their bundles stay at risk with 12-hour marks. 24-hour marks help. There are two ways to offer them:

- **All.** Everyone who turns the setting on gets 24-hour marks. There is one setting.
- **Split.** Only phones that miss over 10% of their bundles get 24 hours, and the others 12.

**The split has a weakness.** An attacker that follows the phones sees who misses bundles, so it knows who is on 24 hours. Those phones publish at every second mark only. Their crowd is then each other, about one phone in six, and not everybody.

**Outcome:** one setting of 24 hours for all (`RESULTS_G6.md`). Sam adopted it.

G6 runs both ways over 7 days, at R = 30, 100 and 300, with phones offline 5% and 20% of the time. The attackers are the passive observer and the validator, with and without knowledge of the gaps, and all of them know which phones are on 24 hours. It compares with G2's cells for 12 hours.

The filler in G6's simulation is linked, as in G2, to save memory. By G5's item 1 and its check, that changes nothing for these attackers.

### Where the F questions go

| F experiment | In G |
|---|---|
| F1 | Kept as the measured baseline. The F mechanism is also run in G1 on G seeds, so the comparison is paired |
| F2 Forensic Attacker | G2 |
| F3 parts of the mechanism, F10 cost | G4 |
| F4 Decoy-Classifier | G3 |
| F6 set size, F12 activity law | Partly in G1: four values of R, no system decoys, and W0 beside the mixed population |
| F5, F7, F9, F11 | Not run. `ANALYSIS_G.md` lists them under what the series does not cover |

**R = 1 is dropped.** With no system decoys a crowd of one phone is always named. Small crowds of 10 and 30 replace it.

### G8: relay release

**Question.** Can the second relays release by their own clock, and can some random holds then be removed, so that records publish sooner with no real loss of privacy?

**This run is a screen.** It is exploratory and has no predictions. It uses the dry-run seeds. No number from it goes in a paper. A full G8 run comes later, with `PREDICTIONS_G8.md` committed first.

**The mechanism.** `relay_release`, off by default.

- There is no publication mark. The device writes none, and C does not wait for one.
- Every second relay (B, E and H) follows the same rule. Without a mark, B cannot tell that it is on the credential path.
- A second relay holds each packet until the next release time at or after its arrival: 5, 20, 35 and 50 minutes past the hour. There is no lead time.
- Then it applies its second-relay hold. With that hold at 0, it forwards everything at the release time, in random order.
- First relays do not change. The registry batches stay every 15 minutes, at 0, 15, 30 and 45 minutes past the hour.

**The arms.** All start from the final design, with the delay setting off.

| Arm | Change |
|---|---|
| A | None. Publication marks as they are now |
| B | Relay release. The second-relay hold stays at 300 s |
| C | B with the second-relay hold at 0 |
| D | C with the pre-match hold of F and I at 0 (`cs_mean`) |
| E | C without the gatekeepers' departure bundle (`gk_depart=False`). A posting leaves when the gatekeeper's own hold ends |
| F | C with both removals. It runs only if D and E both pass |

F and I keep their hold after the match in every arm.

**The attackers.** Each attacker knows the rules of the arm it attacks. Its timing model is built from runs of that arm. The observer of every link computes the release times, the split of a bundle over two release times, and the holds that are left. The content server also uses the time at which it learned of the quorum, because the credential packet can now have another release time than the content packet. In arm A that time says nothing more, so arm A's attackers are unchanged. The models of arms B to F use 80 model runs in place of 26. `tests/test_g8.py` checks all of this.

**The cells.** `G8_<arm>_<cell>` in `sna/g.py`. All arms run on the same photos.

| Cell | R | Runs | Attackers |
|---|---|---|---|
| `one`: one photo at a time | 10, 30, 100 | 100 | All eight |
| `one` | 300 | 16 | All eight |
| `off5_7d`, `off20_7d`: linked photos, 7 days, offline 5% and 20% | 30, 100 | 20 | As in G7's linked cells |
| `off5_7d`, `off20_7d` | 300 | 8 | As in G7's linked cells |
| `control`: every party recognizes filler, arms A and C | 100 | 40 | All eight |

**The pass rule.** Set by Sam.

- **One photo, 30 users and up.** The busiest 1% stay within five times a plain guess. This is the pass bar below.
- **Linked photos, and 10 users.** No worse than arm A, beyond the intervals.
- **Records.** No more lost than in arm A.
- **Control.** The attackers must catch the recognizable filler. If they do not, the screen is not valid.
- **Undecided.** The interval crosses the limit.

**How the rule is read.** Fixed before the run.

- **No worse than arm A.** The score is the arm's rate minus arm A's rate, on the same photos, over all phones. The arm fails where the whole interval is above 0. It is undecided where the interval includes 0 and also reaches more than one fifth of arm A's rate. Otherwise it passes. An interval around "no difference" always includes 0, so without a margin like this no cell could pass.
- **Linked photos** are judged at K = 20 and 50 linked photos, for every attacker in the cell. The tables show the other K.
- **Several comparisons.** One cell makes 8 or 10 comparisons. The intervals of the differences are widened for that, so that a cell without any real difference fails by chance at most 1 time in 20.
- **Records.** The arm passes where it loses no more records than arm A. It fails where it loses more and chance does not explain it (5% level). Otherwise it is undecided.
- **An arm** fails if any of its cells fails. It passes if all of them pass. Otherwise it is undecided.

**Outcome.** Arms B, C, D and E fail, and arm F did not run (`RESULTS_G8_SCREEN.md`). Relay release publishes 11 to 21 minutes sooner. Linked photos and the crowd of 10 give away more than in arm A, and arm B loses records. A full G8 run is not planned. The next screen, below, tried the mark with a lead time of 5 minutes in place of 15.

#### The second screen: a lead time of 5 minutes (G8L)

**Question.** Can the publication mark stay, and come 10 minutes sooner after the bundle, with no loss of privacy or records? Approved by Sam after the first screen. The plan is written before the run. The run is a screen like the first: no predictions, dry-run seeds, and no number in a paper.

| Arm | Change |
|---|---|
| A | None. The lead time is 15 minutes (`release_lead_s` = 900) |
| L | The lead time is 5 minutes (`release_lead_s` = 300) |

- **What the lead time does.** A photo waits for the first mark that is at least this long after its bundle left. The content packets wait at their second relays. The credential passes its second relay and the validator first, and then waits at C. Its hold at the second relay is 5 minutes on average. So with a 5-minute lead about 1 credential in 5 reaches C after its mark, and C sends it on without waiting. With 15 minutes it is 1 in 100.
- **What was seen before this plan.** Twelve runs per setting on scratch seeds, R = 100, 2,967 photos. The mean time to publication fell from 53.7 to 44.3 minutes. No record was lost. The attackers were not run.
- **The attackers** know the lead time. A late credential makes the quorum late, so the content server uses the time of the quorum in arm L, as in arms B to E.
- **Equal training.** The attackers of both arms have 80 model runs, so arm A runs again here. This closes the gap found in the first screen.
- **The cells** are those of the first screen, with the control for both arms: `G8L_<arm>_<cell>` in `sna/g.py`, on the same photos.
- **The pass rule** and how it is read are those of the first screen, with this arm A as the reference. The report adds how often a credential misses its mark.

**Outcome.** Arm L fails in 4 of 68 comparisons, by 1.3 to 1.6 points (`RESULTS_G8_LEAD.md`). It publishes about 10 minutes sooner and loses no records. A late credential is a clue for the content server. **Decision by Sam:** the lead time stays at 15 minutes, and G8 is closed. No full G8 run follows.

### G7T: part of G7 again, with better-trained attackers

**Question.** Do the G7 numbers in the paper hold if the attackers' timing models rest on 80 model runs? Asked by Sam after the G8 screen, where some attackers did better with 80.

- **Cells.** `small`, `small_decoys`, `delay_off5_7d` and `delay_off20_7d` of G7, copied as `G7T_<cell>` in `sna/g.py`. Only `timing=RELAY_TIMING` differs. The traffic, the seeds and the random draws are those of G7.
- **Predictions.** `PREDICTIONS_G7T.md`: the items of G7 that rest on these cells, with no new limits.
- **Report.** `compare_g7t.py` and `judge_g7t.py`, then `RESULTS_G7T.md`.

**Outcome.** The G7 numbers hold, and all five predictions hold (`RESULTS_G7T.md`). The highest rate with 10 phones is 12.1%, and 1.3% with decoys. With the delay setting the highest linked rate is 4.8%, and all 180 results stay below 1 in 10. The report lists what changes in the paper draft, which is not edited yet.

## What every G table reports

- **Two rates, side by side.**
  - *Caught:* the share of a device's records that are named correctly. This is the match rate of F1.
  - *Right:* when the attacker names a device, the share of those records that are really its own. In the scratch tests this was about 6% for the top 1% under the F mechanism, where the caught rate was about 43%.
- **Activity groups.** The top 1%, the top 5% and the other 95% beside every whole-cell rate, at every R.
- **Chance** beside every rate.
- **The best insider against the passive observer**, with intervals, in every cell.

The cut points for the groups come from each device's captures, not from its sent packets. Under the bundle, sent packets no longer show activity.

## The pass bar

Agreed with Sam. The pass bar is the limit, written down before a full run, that says which results count as the design holding. It changes nothing in the design.

- **The score.** Of the records of the busiest 1% of devices, the share that an attacker attributes to the right device.
- **The limit.** One limit for every attacker: five times a plain guess. That is 4.9% with 103 devices and 1.6% with 308.
- **Pass.** The whole 95% interval is below the limit.
- **Fail.** The whole interval is above it.
- **Undecided.** The interval crosses it. More runs are needed.
- **The control.** With filler recognizable to all, the attackers must fail this bar. If they do not, the test cannot detect a failure and no pass counts.

It applies to the mixed population at R = 100 and 300, with one record at a time. The tables print the verdict for every attacker. With few right picks, the interval from resampling runs is too short, so its upper end is never taken below the exact one for zero right picks.

### The limit for linked records

Agreed with Sam. If an attacker knows that several photos come from one phone, its evidence adds up. This has its own limit.

- **The score.** The attacker knows that K photos share a phone, and names one phone for all of them. The share of such guesses that are right, over all phones with at least K photos.
- **The limit.** At most 1 in 10, for up to 50 linked photos, **with the delay setting on**. It holds for every attacker, for a day and for a week of watching.
- **The hourly default** is reported without a limit. The delay setting is the protection for linked photos.
- **Pass, fail and undecided** work as above, with the whole 95% interval.

## Build items

Every new option is off by default. With every option off, the code reproduces the C, E and F decisions bit for bit, and the existing tests keep passing.

| Item | What | State |
|---|---|---|
| H1 | Bundle in the simulator: size, interval, start offset, queue. Filler as real events, so every vantage sees it | Built |
| H2 | Filler on the full path: both relays, then C and the content servers | Built |
| H3 | Filler credentials: checked by the validator, dropped by C before the gatekeepers. Filler content dropped at the quorum timeout | Built |
| H4 | Skipped all-filler bundles, and offline gaps per phone | Built |
| H4a | Relays that hold content packets to a mark, C holding after the verdict, and the delay setting per phone | Built |
| H5 | An observer that sees every link | Built, except with the delay setting on |
| H6 | Attackers that learn each phone's skipped bundles and gaps | Built for the passive observer and the validator |
| H7 | The caught and right rates, and the activity groups, in the tables at every R | Built |
| H8 | Stored with each scored record: its true device and its publication time. F1's raw files held the device only in relabeled form, and not the time | Built |
| H9 | G seeds: evaluation from SHA-256 of `sna-g\|R=<R>\|run=<run id>`. Models from 2,200,000,000. Dry runs from 2,250,000,000 + 1000 R + run id | Built |

The G3 classifier is built too (`sna/gclass.py`). Not built: an attacker that works out who uses the delay setting.

**Memory.** The largest G2 cells (R = 300, 7 days) need 11 to 12 GB a run, and more with bundles every 15 minutes. `sna.g` estimates the need of every cell and lowers the number of workers so that they fit in 80% of the machine's memory (`--memory` sets another amount). In the G1 dry run no worker used more than 1.3 GB.

`python -m sna.g list` prints every cell. The checks are in `tests/test_g.py`.

## Order of work

1. **Design locked and built.** Done.
2. **Sam decides** the open points below.
3. **The G3 classifier, and the cost of G1.** Done. G1 takes about 10.5 hours on 4 workers at 400 runs per cell, and about half that at 200. `PREDICTIONS_G1.md` is written and approved, with 400 runs per cell. The dry run is done, and its outcome is in the addendum there. Sam set 1,000 runs for `G1_bundle_mixed` at R = 100. The full run is done (`RESULTS_G1.md`). It took 4.1 hours on 20 workers.
4. **Predictions, dry run, full run**, one experiment at a time: G1 (done), G3 (done), G2 (done), G5 (done), G6 (done), G4 (done), G7 (done). G7 confirms the final design as a whole. Its full run took 2.5 hours. G4 has the locked design with unlinked filler. The full run of G4 took 7 hours. Sam set the limit for linked records. The full run of G2 took 2.6 hours. No design change after the first predictions without a new set of predictions.

If a later check fails and cannot be fixed, stop there. The full series is not worth running on a design that is known to fail.

### Outside the simulator: a phone test

The simulator cannot show whether a phone's operating system lets an app send every 15 or every 30 minutes in the background. iPhones and Android phones both limit background work. A small test app on a few phones, logging how many bundles leave on time, gives the real rate of skipped and late bundles. The linked cells of G7 should run again with that rate. `PHONE_TEST.md` is the plan for it.

## Decided by Sam after G7

- **The paper reports the G series, with F1 as the baseline.** `ANALYSIS_G.md` lists what the paper can state, with the condition for each statement.
- **The F series stops after F1.** See "Where the F questions go" for what G covers and what it leaves open.

## Open decisions for Sam

| Decision | Recommendation |
|---|---|
| Offline gaps | A stated assumption in the paper. A phone test can replace it later (`PHONE_TEST.md`) |
| Load on gatekeepers and match boards | With unlinked filler each gatekeeper checks 960 submissions per phone a day. Sam confirms that this can be carried |
