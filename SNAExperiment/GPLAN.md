# G series plan

The G series tests a new device mechanism: the fixed bundle. Every phone sends the same number of packets on the same schedule, with or without pictures.

This file holds the plan. It holds no predictions. Each G experiment gets its own `PREDICTIONS_G<n>.md`, committed before its run.

## Why a new series

F1 measured the F mechanism (partials, rule 1 and the hourly batch). In the mixed population at R = 100, the passive observer named the top 1% of devices on 48.78% of their records and the other 95% on 0.73% (`RESULTS_F1.md`, `ANALYSIS_F1.md`). The cause is volume. The observer names the busiest sender in the hour before a batch.

The bundle removes that signal at the phone. It replaces partials and rule 1, so F2 to F12 as planned would measure a mechanism that is no longer proposed.

## The bundle

Set by Sam:

- **Size.** 60 packets: 20 submissions of 3 packets each.
- **Schedule.** One bundle every 30 minutes.
- **Filler.** Empty places are filled with filler packets. With no pictures, the bundle is all filler.
- **Queue.** Up to 40 submissions an hour go out without queuing. The rest wait for the next bundle, first in, first out.
- **Addresses.** Nothing forces a change of IP address.

Assumed in the scratch test. Sam confirms or changes each one:

- Each phone has its own random start offset within the 30 minutes.
- The three packets of a submission go in the same bundle, to three different first relays. The device's own holds are removed, because the wait for the bundle replaces them.
- Partials and rule 1 are off. The hourly registry batch stays.
- Relays forward filler as they forward any packet. In the first scratch test filler stopped after the first relay. With filler credentials it goes all the way to its destination.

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

These four points need a check against the protocol papers before the build.

### 2. The passive observer in the simulator is narrower than the paper's

The simulated passive observer sees packets leaving phones and the registry's records. It does not follow packets from relay to relay. The paper's privacy adversary monitors the whole network (Protocol paper, Section 4.1).

Under the bundle this gap matters more, because the three packets of a submission leave together, not minutes apart. Filler credentials help here: filler now takes the full path, so it no longer stops earlier than a real packet. The first visible difference is after C, which contacts the gatekeepers only for real submissions.

G needs an observer that sees every link.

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

Not tested: whether C or a relay can work out who uses the setting, and how the content servers' 30-minute quorum limit behaves at a 12-hour mark.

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
| G1 | Does the bundle hold for every vantage, with and without system decoys? | 10, 30, 100, 300 | Bundle, F mechanism and no mechanism, in the mixed population and in W0. Each with system decoys and with none. All of F1's vantages, plus the observer that sees every link. Positive control: filler recognizable to all |
| G2 | Can an attacker that collects a phone's records over days find it? | 30, 100, 300, no system decoys | K = 1, 2, 5, 10, 20, 50 records known to share a device, over 1 and 7 days. Phones always on, and phones with offline gaps. Observers with and without knowledge of each phone's gaps |
| G3 | Can any party tell filler from real packets? | 100 | A classifier per vantage, trained on labeled traffic. First relay, second relay, C, the validator and the observer that sees every link. The match rate when 0, 10, 50 and 100% of filler is recognized |
| G4 | Which size and schedule, at what cost? | 100 | 30, 60 and 90 packets. Every 15, 30 and 60 minutes. 0, 20, 50 and 100% of all-filler bundles skipped. Data per phone, validator load, time to publication and queue length |

G2 and G3 are the most likely to break the design.

- **G2.** The scratch test shows that gaps identify a phone under the hourly batch. G2 repeats it in the full simulator, with the delay setting on and off, a compromised content server, and the offline pattern from the phone test.
- **G3.** The whole mechanism rests on filler being unrecognizable.

### Where the F questions go

| F experiment | In G |
|---|---|
| F1 | Kept as the measured baseline. The F mechanism is also run in G1 on G seeds, so the comparison is paired |
| F2 Forensic Attacker | G2 |
| F3 parts of the mechanism, F10 cost | G4 |
| F4 Decoy-Classifier | G3 |
| F6 set size, F12 activity law | Partly in G1: four values of R, no system decoys, and W0 beside the mixed population |
| F5, F7, F9, F11 | Not planned. Added only if G1 to G4 give a reason |

**R = 1 is dropped.** With no system decoys a crowd of one phone is always named. Small crowds of 10 and 30 replace it.

## What every G table reports

- **Two rates, side by side.**
  - *Caught:* the share of a device's records that are named correctly. This is the match rate of F1.
  - *Right:* when the attacker names a device, the share of those records that are really its own. In the scratch tests this was about 6% for the top 1% under the F mechanism, where the caught rate was about 43%.
- **Activity groups.** The top 1%, the top 5% and the other 95% beside every whole-cell rate, at every R.
- **Chance** beside every rate.
- **The best insider against the passive observer**, with intervals, in every cell.

The cut points for the groups come from each device's captures, not from its sent packets. Under the bundle, sent packets no longer show activity.

## Proposed pass bar

Sam sets the final bar before `PREDICTIONS_G1.md` is written. Proposed, for the bundle in the mixed population at R = 100 and 300:

1. The passive observer's caught rate for the top 1% is at most twice a plain guess, or its interval includes that value.
2. No insider vantage names the top 1% more than five times as often as a plain guess.
3. The positive control (filler recognizable to all) is above both, with intervals apart. If it is not, the test cannot detect a failure.

## Build items

Every new option is off by default. With every option off, the code reproduces the C, E and F decisions bit for bit, and the existing tests keep passing.

| Item | What |
|---|---|
| H1 | Bundle in the simulator: size, interval, start offset, queue. Filler as real events, so every vantage sees it |
| H2 | Filler on the full path: both relays, then C and the content servers |
| H3 | Filler credentials: checked by the validator, dropped by C before the gatekeepers. Filler content dropped at the quorum timeout |
| H4 | Skipped all-filler bundles, and offline gaps per phone |
| H4a | Relays that hold content packets to a mark (1 or 12 hours), C holding after the verdict, and the delay setting per phone |
| H5 | An observer that sees every link |
| H6 | Attackers that learn each phone's skipped bundles and gaps |
| H7 | The caught and right rates, and the activity groups, in the tables at every R |
| H8 | Stored with each scored record: its true device and its publication time. F1's raw files held the device only in relabeled form, and not the time |
| H9 | G seeds: evaluation from SHA-256 of `sna-g|R=<R>|run=<run id>`. Models from 2,200,000,000. Dry runs from 2,250,000,000 + 1000 R + run id |

## Order of work

1. **Sam's decisions** on the open points below.
2. **Build** H1 to H3, H5 and H7.
3. **Design checks on scratch seeds.** Each one can change the design:
   - filler credentials against the validator: done in scratch, repeat on the build;
   - the observer that sees every link, including what C sends on;
   - offline gaps over 7 days: done in scratch with an assumed offline pattern, repeat with data from the phone test;
   - recognizing filler at the relays and at the content servers.
4. **Lock the design.** Write down the final bundle and the pass bar. No design change after this point without a new series of predictions.
5. **Build the rest**, then a smoke run for the cost of each experiment. No run hours are given here, because nothing has been timed on the full build.
6. **Predictions, dry run, full run**, one experiment at a time: G1, G3, G2, G4.

If a check in step 3 fails and cannot be fixed, stop there. The full series is not worth running on a design that is known to fail.

### Outside the simulator: a phone test

The simulator cannot show whether a phone's operating system lets an app send every 30 minutes in the background. iPhones and Android phones both limit background work. A small test app on a few phones, logging how many bundles leave on time, gives the real rate of skipped and late bundles. G4 and G2 should use that rate. This test can start now and does not wait for the build.

## Open decisions for Sam

| Decision | Recommendation |
|---|---|
| Stop the F series after F1 | Yes |
| What the paper reports | G, with F1 as the baseline. `FPLAN.md` says the paper reports the F series only, so that line would need to change |
| Start offset | Random per phone. It spreads the load, and it did no worse than a shared schedule in the scratch test |
| Filler credentials | Adopt them, always 20 per bundle. Without them the validator keeps its view of volume |
| Partials and rule 1 under the bundle | Off |
| Pass bar | The three points above. They are set against a plain guess, because the guess rate changes when system decoys are removed |
| System decoys | None by default. An option for launch, while few phones are active |
| Offline gaps | A stated assumption until the phone test gives data |
| Registry batch | Hourly for everyone, plus a setting that delays a phone's or project's photos to a 12-hour mark. Held by the relays, not the content servers |
