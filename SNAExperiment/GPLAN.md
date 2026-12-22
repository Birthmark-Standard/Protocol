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
- First relays forward filler as they forward any packet. Filler is dropped after the first relay.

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

## Two problems to solve first

### 1. The validator still sees volume

The validator learns the device behind every credential it checks. Filler never reaches it, so it counts each phone's real submissions. The bundle changes nothing for it.

This matters more than it did in F1. There, no insider vantage was apart from the passive observer in the mixed population. With the bundle, the passive observer falls to chance and the validator stays at about 43% for the top 1%. The claim that one compromised component does no better than a passive observer would fail.

**Proposed fix: filler credentials.** Every bundle carries 20 credential packets that the validator checks, real or filler. The validator sees 20 from every phone in every bundle. The credential processor C drops the filler ones after the validator's reply.

- C learns which credentials are filler. C does not learn the device.
- Nothing is published for filler, so the registry does not grow.
- The validator's load becomes 960 checks per phone per day.

This fix is untested. It also has to be checked against the protocol paper: how filler credentials use device tokens, and how C recognizes filler without anyone else learning it.

### 2. The passive observer in the simulator is narrower than the paper's

The simulated passive observer sees packets leaving phones and the registry's records. It does not follow packets from relay to relay. The paper's privacy adversary monitors the whole network (Protocol paper, Section 4.1).

Under the bundle this gap matters more, for two reasons:

- the three packets of a submission leave together, not minutes apart;
- filler stops at the second relay, while a real packet goes on.

G needs an observer that sees every link.

## The experiments

| ID | Question | R | Main cells |
|---|---|---|---|
| G1 | Does the bundle hold for every vantage? | 1, 100, 300 | Bundle, F mechanism and no mechanism, in the mixed population and in W0. All of F1's vantages, plus the observer that sees every link. Positive control: filler recognizable to all |
| G2 | Can an attacker that collects a phone's records over days find it? | 1, 100 | K = 1, 2, 5, 10, 20, 50 records known to share a device, over 1 and 7 days. Phones always on, and phones with offline gaps. Observers with and without knowledge of each phone's gaps |
| G3 | Can any party tell filler from real packets? | 100 | A classifier per vantage, trained on labeled traffic. First relay, second relay, C, the validator and the observer that sees every link. The match rate when 0, 10, 50 and 100% of filler is recognized |
| G4 | Which size and schedule, at what cost? | 1, 100 | 30, 60 and 90 packets. Every 15, 30 and 60 minutes. 0, 20, 50 and 100% of all-filler bundles skipped. Data per phone, validator load, time to publication and queue length |

G2 and G3 are the most likely to break the design.

- **G2.** A phone that is off sends nothing. An attacker can compare those gaps with the gaps in a set of linked records. The scratch tests covered hours, not days.
- **G3.** The whole mechanism rests on filler being unrecognizable.

### Where the F questions go

| F experiment | In G |
|---|---|
| F1 | Kept as the measured baseline. The F mechanism is also run in G1 on G seeds, so the comparison is paired |
| F2 Forensic Attacker | G2 |
| F3 parts of the mechanism, F10 cost | G4 |
| F4 Decoy-Classifier | G3 |
| F6 set size, F12 activity law | Partly in G1: three values of R, and W0 beside the mixed population |
| F5, F7, F9, F11 | Not planned. Added only if G1 to G4 give a reason |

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

1. The passive observer's caught rate for the top 1% is at most 2%.
2. No insider vantage is more than 2 points above the passive observer for the top 1%.
3. The positive control (filler recognizable to all) is above both, with intervals apart. If it is not, the test cannot detect a failure.

## Build items

Every new option is off by default. With every option off, the code reproduces the C, E and F decisions bit for bit, and the existing tests keep passing.

| Item | What |
|---|---|
| H1 | Bundle in the simulator: size, interval, start offset, queue. Filler as real events, so every vantage sees it |
| H2 | Filler forwarding and drop point, as `partial_drop` "later" does for partials |
| H3 | Filler credentials: checked by the validator, dropped by C |
| H4 | Skipped all-filler bundles, and offline gaps per phone |
| H5 | An observer that sees every link |
| H6 | Attackers that learn each phone's skipped bundles and gaps |
| H7 | The caught and right rates, and the activity groups, in the tables at every R |
| H8 | Stored with each scored record: its true device and its publication time. F1's raw files held the device only in relabeled form, and not the time |
| H9 | G seeds: evaluation from SHA-256 of `sna-g|R=<R>|run=<run id>`. Models from 2,200,000,000. Dry runs from 2,250,000,000 + 1000 R + run id |

## Order of work

1. **Sam's decisions** on the open points below.
2. **Build** H1 to H3, H5 and H7.
3. **Design checks on scratch seeds.** Each one can change the design:
   - filler credentials against the validator;
   - the observer that sees every link;
   - offline gaps over 7 days;
   - recognizing filler at the second relay and at C.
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
| Filler credentials | Test them. Without them or another fix, the validator keeps its view of volume |
| Partials and rule 1 under the bundle | Off |
| Pass bar | The three points above |
| Offline gaps | A stated assumption until the phone test gives data |
