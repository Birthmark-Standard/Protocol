# Predictions for F1: the baseline

Written before any F1 run, the dry run included. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

F1 asks how often a single public registry record names its device, with no grouping (K = 1), from every vantage, with the device decoy mechanism on. It sets the F series' baseline.

## Parameters

| Parameter | Value |
|---|---|
| Mechanism (every cell unless it says off) | Rule 1: one decoy trigger per clock hour per identity, skipped when the identity's last real submission left less than 40 minutes (2,400 s) earlier. Six partial packets with every submission, real or decoy, dropped after the first relay (`later`). Records publish in a batch on the hour (`reg_post_s` 3600, phase 0). |
| Population | The mixed population: the joint W2 law (each identity's rate lognormal, 20% with sessions) with the W3 daily factor (amplitude 0.6), each run starting at a whole hour of the day drawn from its seed. Real devices and fillers follow it alike. |
| R | 1, 100 and 300. Real rate R / D and filler rate 100 / D, D = 1,168.23 s (`sna/e_params.json`): 1 real device and 100 fillers at R = 1, 103 and 103 at R = 100, 308 and 103 at R = 300. |
| Windows | R = 1: 233,645 s. R = 100 and 300: 3,600 s. Warm-up and cool-down: 6,096.75 s with the hourly batch on and E's holds, 2,616.75 s with it off; E1's control holds use the bound on capture to posting. |
| Cells | `F1_main` (the F defaults); `F1_w0_bridge` (W0 population, mechanism on); `F1_off_w0` (E1's main configuration: W0, mechanism off); `F1_off_mixed` (the mixed population, mechanism off); `F1_ctl_no_holds`, `F1_ctl_first_relay_cred`, `F1_ctl_first_relay_content`, `F1_ctl_first_relay_f` (E1's control holds, with the mechanism and the mixed population on). The two content-hold controls run at R = 1 and 100 only. |
| Vantages | E1's: passive observer (no keys), first hop (credential and content), credential processor, validator, gatekeeper, content server, combined. Every node is compromised in turn. Each row is built as E1's report builds it (`report.VANTAGES`, `analyze.metrics`), over all of the vantage's records. |
| Models | Every model is fitted on its cell's own configuration on the F model seeds (timing models from 2,100,000,000). |
| Seeds | Evaluation: SHA-256 of `sna-f|R=<R>|run=<run id>`. Dry run: 2,150,000,000 + 1,000 R + run id. Label shuffle and tie order: seed 21,100,000 with the cell, R and run id. |
| Chance | A uniform guess among the identities feasible for the record, as E1. About 1 / 101 = 0.99% at R = 1. |
| Runs per cell | Dry run: 30 at R = 1, 6 at R = 100 and 300. Full run: as the schedule in `FPLAN.md` (100 at R = 1 and 100; at R = 300 Sam picks 18, 30, 50 or 100). |
| Rates | Device-level: the share of records whose device is named, with a 95% interval that resamples whole runs. |

## Numbers read from the archive

E1, main configuration, all records, from `archive/results/E1/summary.json` (rate, 95% interval, chance):

| Vantage | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| Passive observer | 4.30% [3.86, 4.74], chance 1.11% | 2.49% [2.29, 2.69], 0.55% | 1.41% [1.32, 1.50], 0.28% |
| First hop, credential | 4.32% [3.89, 4.77] | 2.50% [2.30, 2.69] | 1.40% [1.31, 1.49] |
| First hop, content | 4.32% [3.89, 4.78] | 2.50% [2.29, 2.69] | 1.40% [1.31, 1.49] |
| Credential processor | 4.29% [3.87, 4.73] | 2.49% [2.29, 2.68] | 1.41% [1.32, 1.49] |
| Validator | 4.72% [4.32, 5.12] | 2.72% [2.52, 2.91] | 1.56% [1.47, 1.65] |
| Gatekeeper | 4.30% [3.85, 4.73] | 2.47% [2.27, 2.65] | 1.41% [1.33, 1.50] |
| Content server | 5.05% [4.66, 5.47] | 2.90% [2.73, 3.06] | 1.66% [1.58, 1.73] |
| Combined | 4.38% [3.94, 4.84] | 2.53% [2.34, 2.72] | 1.42% [1.34, 1.51] |

E1's ROC areas of the calibrated confidence, every vantage and R: 0.512 to 0.559.

E1's controls against E1's main configuration, by vantage, where the two intervals lie wholly apart (otherwise no direction):

| Control | Direction |
|---|---|
| No holds | Down at every R for every vantage except the content server, which is up at every R. |
| Credential path sets the record time | Validator and content server up at every R. Every other vantage: no direction (intervals overlap). |
| Content paths set the record time | Up at every R for every vantage, except the validator at R = 1, which is down. |
| F content path sets the record time | Up at every R for every vantage, except the validator at R = 1, which is down. |

E6, from `archive/results/E6/TABLES_E6.json` (naive observer, K = 1, R = 1): W0 control 4.71% [4.47, 4.93]; W0 rule 1 with the batch 2.30% [2.02, 2.59]; matched sessions (E3's joint W2) control 10.62% [6.96, 14.58], with rule 1 and the batch 8.24% [4.09, 12.91].

## 1. Regression guard

**Prediction.** With the mechanism off on W0 (`F1_off_w0`), each vantage's rate at each R lies inside E1's interval for that vantage and R. The passive observer at R = 1 lies in 4.21% to 5.18%.

**Basis.** `F1_off_w0` is E1's main configuration, on new seeds and new models. The code is tested to reproduce E1's decisions on E1's seeds (`tests/test_f.py`).

**Failure.** Any vantage's rate at any R outside E1's interval for it, or the passive observer at R = 1 outside 4.21% to 5.18%.

**Can fail.** Yes.

Two notes on this item:

- 4.21% to 5.18% is the interval of `REFERENCE_R1` (C2's passive observer at R = 1). E1's own interval for the passive observer at R = 1 is 3.86% to 4.74%. The two overlap only from 4.21% to 4.74%. Both parts are judged as written, and each is reported on its own.
- E1's intervals carry E1's own sampling error. With 24 vantage and R pairs, a few rates may fall outside by chance alone even when nothing has changed.

## 2. The mechanism lowers the match

**Prediction.** In the mixed population, at every R, the passive observer's rate with the mechanism on (`F1_main`) is below its rate with the mechanism off (`F1_off_mixed`). At R = 1 the two intervals do not overlap.

**Basis.** E6: at W0 the naive observer fell from 4.71% to about 2.3%; in the matched session cell from 10.62% to 8.24%.

**Failure.** The rate with the mechanism on is not below the rate with it off at any R, or at R = 1 the two intervals overlap.

**Can fail.** Yes.

## 3. Still above chance at R = 1

**Prediction.** With the mechanism on (`F1_main`), the passive observer's lower interval bound at R = 1 is above chance (0.99%).

**Basis.** E6's rates were 2.3% to 8.2% in every cell.

**Failure.** The lower bound at R = 1 reaches chance.

**Can fail.** Yes.

## 4. The mixed population is easier than W0 without the mechanism

**Prediction.** With the mechanism off at R = 1, the passive observer's rate in the mixed population (`F1_off_mixed`) exceeds the W0 rate (`F1_off_w0`), with the intervals apart.

**Basis.** E6: 10.62% (matched sessions) against 4.71% (W0).

**Failure.** The mixed rate is not above the W0 rate, or the intervals overlap.

**Can fail.** Yes.

## 5. Vantages stay close

**Prediction.** At R = 1 with the mechanism on (`F1_main`), every vantage's rate is below the passive observer's rate with the mechanism off (`F1_off_mixed`), and the best vantage is less than 2 percentage points above the passive observer (`F1_main`).

**Basis.** In the main experiment the best single server was 0.7 points above the passive observer (5.5% against 4.8%). The 2 points are Sam's pick.

**Failure.** Either part fails.

**Can fail.** Yes.

## 6. Confidence does not separate right from wrong

**Prediction.** The ROC area of the calibrated confidence is 0.60 or lower for every vantage in every mechanism-on cell where it is measurable.

**Basis.** 0.51 to 0.57 in the main experiment (E1: 0.512 to 0.559).

**Failure.** Any measurable ROC area above 0.60.

**Can fail.** Yes.

The mechanism-on cells are `F1_main`, `F1_w0_bridge` and the four controls. "Measurable" means the row has at least 50 right and 50 wrong decisions (the stability rule), so that both classes the ROC area compares are present in number.

## 7. W0 bridge

**Prediction.** The mechanism-on W0 passive rate at R = 1 (`F1_w0_bridge`) lies inside E6's W0 interval for rule 1 plus batch: 2.02% to 2.59% (2.30% in E6's tables).

**Basis.** E6 showed that partials do not move the naive observer.

**Failure.** The rate lies outside 2.02% to 2.59%.

**Can fail.** Yes.

The bridge differs from E6's W0 rule 1 arm in two ways: six partials (E6's rule 2 arm had three), and the 40-minute skip window in place of E6's skip within the hour.

## 8. Controls

**Prediction.** The label shuffle sits at chance, inside its interval. Each of E1's other controls moves in the same direction from its main cell as in E1.

**Basis.** E1 (the directions table above).

**Failure.** The label shuffle is outside chance for any vantage, cell or R, or any direction flips.

**Can fail.** Yes.

How this item is read:

- **Main cell.** Each F control cell is compared with `F1_main`, at the same R and vantage.
- **Which pairs are judged.** Only the vantage and R pairs where E1's two intervals lie wholly apart, so a direction exists. Where E1 has no direction, the F pair is reported and not judged.
- **What counts as a flip.** The F intervals lie wholly apart in the other direction.
- **Same direction but overlapping.** If the F intervals overlap, the pair is reported as "not apart", not as a flip.
- **The shuffle's interval.** The label shuffle's interval resamples whole runs, as E1's does.
- **R = 300.** The two content-hold controls have no R = 300 cell, so their R = 300 pairs are not judged.

## 9. Cost

**Prediction.** F1's total hours, at the runs per cell proposed in stage A (`FPLAN.md`, the run schedule), land within 30% of the stage A estimate.

**Basis.** The smoke run's per-run costs.

**Failure.** The total is more than 30% above or below the estimate.

**Can fail.** Yes.

The estimate is 7.7 hours at R = 1 and 5.9 hours at R = 100 (100 runs per cell). At R = 300 it is the hours of the count Sam picks: 2.0, 3.4, 5.7 or 11.3. All are on 4 workers of the cloud container.

## Decisions taken

These were not fixed by the prompt.

- **`F1_off_mixed` added.** Items 2, 4 and 5 compare mechanism on and off within the mixed population. F1 had no such cell, so `F1_off_mixed` (the F population, mechanism off) was added at R = 1, 100 and 300. It is costed as `F1_off_w0` in `FPLAN.md`.
- **Item 1** is judged in two parts, as written above: E1's intervals, and 4.21% to 5.18%.
- **Item 6:** "measurable" means stable.
- **Item 8:** directions are judged only where E1's intervals lie apart, against `F1_main`.
- **Item 9:** at R = 300 the estimate is for the count Sam picks.

## Addendum: the dry run and ranges

This addendum was written after the dry run. The text above it is unchanged.

### The dry run

- **Seeds and models.** Dry seeds (2,150,000,000 + 1,000 R + run id). Full models, each fitted on its cell's configuration on the F model seeds.
- **Runs.** 30 runs per cell at R = 1, and 6 per cell at R = 100 and 300. The exception is the two content-hold controls at R = 100.
  - Each of them had one run that passed an hour. Their 5 runs at R = 100 were done after 6 hours 26 minutes, and the sixth was stopped. They have 5 runs at R = 100.
- **Time.** 6 hours 26 minutes on 4 workers: 3.4 hours for R = 1 and 3.0 hours for R = 100 and 300. The tables took 2 minutes.
- **Files.** `results/F1_dry_run/` holds `TABLES_F.md` and `TABLES_F.json`, `costs.json`, `run_info.json` and `run_log.txt`.

### Comparison with items 1 to 9

Contradictions first. One word per item:

- **contradicts:** every judged check fails.
- **agrees:** every judged check holds.
- **partly:** anything else.

A dry run that contradicts an item is a finding. The items stand as written, and the full run judges them.

| Item | Word | What the dry run shows |
|---|---|---|
| 3. Still above chance at R = 1 | contradicts | The passive observer with the mechanism on at R = 1: 6.83% [0.51, 10.94]. The lower bound is below chance (0.99%). 0 checks hold, 1 fail. |
| 4. The mixed population is easier than W0 without the mechanism | contradicts | Mixed above W0 (10.76% against 3.69%), but the intervals overlap ([1.75, 16.94] against [2.96, 4.52]). 0 checks hold, 1 fail. |
| 7. W0 bridge | contradicts | The W0 bridge at R = 1: 1.58% [0.81, 2.40]. That is below E6's 2.02% to 2.59%. 0 checks hold, 1 fail. |
| 1. Regression guard | partly | The E1 part: 3 of 24 rates lie inside E1's interval. The 4.21% to 5.18% part fails: the passive observer at R = 1 is 3.69% [2.96, 4.52]. Every mechanism-off W0 rate lies below E1's, at every R. The dry intervals overlap E1's. 3 checks hold, 22 fail. |
| 2. The mechanism lowers the match | partly | The rate with the mechanism on is below the rate with it off at R = 1 (6.83% against 10.76%), at R = 100 and at R = 300. At R = 1 the intervals overlap: [0.51, 10.94] against [1.75, 16.94]. 3 checks hold, 1 fail. |
| 5. Vantages stay close | partly | Every vantage with the mechanism on is below 10.76%, the passive observer with it off. The best vantage, the content server (9.26%), is 2.4 points above the passive observer (6.83%). 8 checks hold, 1 fail. |
| 6. Confidence does not separate right from wrong | partly | 26 measurable ROC areas are above 0.60. 25 of them are in the no-holds and credential-path controls. One is the content server in `F1_main` at R = 300 (0.632). Eight rows are not measurable (fewer than 50 right or 50 wrong decisions), all at R = 100 and 300. 94 checks hold, 26 fail, 8 not judged. |
| 8. Controls | partly | The label shuffle lies outside chance in 34 rows. In 32 it is below chance, for example no holds at R = 1 at 0.02% against 0.99%. In 2 it is above: the W0 bridge at R = 100 for the validator (1.48% against 0.49%) and the content server (0.82%). Where E1 has a direction, no control's direction flips. 182 checks hold, 34 fail, 18 not judged. |
| 9. Cost | partly | This is judged on the full run. As a warning: per run, at R = 1 the dry run took 39% more worker time than the stage A estimate, and at R = 100 seven times more. At R = 100 the excess is the two content-hold controls. At R = 300 it was within 30%. 1 checks hold, 2 fail. |

Every check, item by item:

**3. Still above chance at R = 1: contradicts.**

- fails: R = 1: 6.83% [0.51%, 10.94%], lower bound above 0.99%

**4. The mixed population is easier than W0 without the mechanism: contradicts.**

- fails: R = 1: mixed 10.76% [1.75%, 16.94%] against W0 3.69% [2.96%, 4.52%], mixed above, apart

**7. W0 bridge: contradicts.**

- fails: R = 1: 1.58% [0.81%, 2.40%] against 2.02% to 2.59%

**1. Regression guard: partly.**

- fails: R = 1, Passive observer: 3.69% [2.96%, 4.52%] against E1 [3.86%, 4.74%]
- fails: R = 1, First hop, credential: 3.68% [2.99%, 4.43%] against E1 [3.89%, 4.77%]
- fails: R = 1, First hop, content: 3.68% [2.97%, 4.44%] against E1 [3.89%, 4.78%]
- fails: R = 1, Credential processor: 3.71% [2.99%, 4.51%] against E1 [3.87%, 4.73%]
- holds: R = 1, Validator: 4.41% [3.76%, 5.07%] against E1 [4.32%, 5.12%]
- fails: R = 1, Gatekeeper: 3.62% [2.93%, 4.40%] against E1 [3.85%, 4.73%]
- holds: R = 1, Content server: 4.94% [4.18%, 5.71%] against E1 [4.66%, 5.47%]
- fails: R = 1, Combined: 3.82% [3.12%, 4.54%] against E1 [3.94%, 4.84%]
- fails: R = 100, Passive observer: 1.96% [1.34%, 2.61%], unstable against E1 [2.29%, 2.69%]
- fails: R = 100, First hop, credential: 1.93% [1.33%, 2.59%] against E1 [2.30%, 2.69%]
- fails: R = 100, First hop, content: 1.93% [1.32%, 2.60%] against E1 [2.29%, 2.69%]
- fails: R = 100, Credential processor: 1.96% [1.36%, 2.62%] against E1 [2.29%, 2.68%]
- fails: R = 100, Validator: 2.39% [1.94%, 2.75%], unstable against E1 [2.52%, 2.91%]
- fails: R = 100, Gatekeeper: 1.91% [1.28%, 2.63%] against E1 [2.27%, 2.65%]
- holds: R = 100, Content server: 2.79% [2.30%, 3.23%] against E1 [2.73%, 3.06%]
- fails: R = 100, Combined: 1.99% [1.40%, 2.63%] against E1 [2.34%, 2.72%]
- fails: R = 300, Passive observer: 1.27% [0.84%, 1.72%] against E1 [1.32%, 1.50%]
- fails: R = 300, First hop, credential: 1.26% [0.83%, 1.71%] against E1 [1.31%, 1.49%]
- fails: R = 300, First hop, content: 1.26% [0.82%, 1.69%] against E1 [1.31%, 1.49%]
- fails: R = 300, Credential processor: 1.27% [0.83%, 1.71%] against E1 [1.32%, 1.49%]
- fails: R = 300, Validator: 1.47% [1.19%, 1.77%] against E1 [1.47%, 1.65%]
- fails: R = 300, Gatekeeper: 1.14% [0.64%, 1.66%] against E1 [1.33%, 1.50%]
- fails: R = 300, Content server: 1.41% [1.11%, 1.71%] against E1 [1.58%, 1.73%]
- fails: R = 300, Combined: 1.25% [0.83%, 1.68%] against E1 [1.34%, 1.51%]
- fails: passive observer, R = 1: 3.69% [2.96%, 4.52%] against 4.21% to 5.18%

**2. The mechanism lowers the match: partly.**

- holds: R = 1: on 6.83% [0.51%, 10.94%], off 10.76% [1.75%, 16.94%]: on below off
- fails: R = 1: intervals apart
- holds: R = 100: on 4.64% [0.68%, 8.96%], off 13.31% [7.67%, 18.87%]: on below off
- holds: R = 300: on 2.39% [1.18%, 3.66%], off 3.89% [2.38%, 4.80%]: on below off

**5. Vantages stay close: partly.**

- holds: Passive observer: 6.83% [0.51%, 10.94%] below off 10.76%
- holds: First hop, credential: 6.97% [0.50%, 11.15%] below off 10.76%
- holds: First hop, content: 6.97% [0.50%, 11.01%] below off 10.76%
- holds: Credential processor: 6.89% [0.48%, 10.95%] below off 10.76%
- holds: Validator: 8.15% [0.54%, 13.27%] below off 10.76%
- holds: Gatekeeper: 6.83% [0.80%, 11.00%] below off 10.76%
- holds: Content server: 9.26% [2.27%, 13.96%] below off 10.76%
- holds: Combined: 7.18% [0.63%, 11.27%] below off 10.76%
- fails: best vantage Content server 9.26% less than 2 points above the passive observer 6.83%

**6. Confidence does not separate right from wrong: partly.**

- holds: F1_ctl_first_relay_content R = 1 Combined: ROC area 0.057
- holds: F1_ctl_first_relay_content R = 1 Content server: ROC area 0.078
- holds: F1_ctl_first_relay_content R = 1 Credential processor: ROC area 0.055
- holds: F1_ctl_first_relay_content R = 1 First hop, content: ROC area 0.055
- holds: F1_ctl_first_relay_content R = 1 First hop, credential: ROC area 0.055
- holds: F1_ctl_first_relay_content R = 1 Gatekeeper: ROC area 0.055
- holds: F1_ctl_first_relay_content R = 1 Passive observer: ROC area 0.055
- holds: F1_ctl_first_relay_content R = 1 Validator: ROC area 0.060
- holds: F1_ctl_first_relay_content R = 100 Combined: ROC area 0.416
- holds: F1_ctl_first_relay_content R = 100 Content server: ROC area 0.414
- holds: F1_ctl_first_relay_content R = 100 Credential processor: ROC area 0.420
- holds: F1_ctl_first_relay_content R = 100 First hop, content: ROC area 0.420
- holds: F1_ctl_first_relay_content R = 100 First hop, credential: ROC area 0.420
- holds: F1_ctl_first_relay_content R = 100 Gatekeeper: ROC area 0.398
- not judged: F1_ctl_first_relay_content R = 100 Passive observer: not measurable
- not judged: F1_ctl_first_relay_content R = 100 Validator: not measurable
- holds: F1_ctl_first_relay_cred R = 1 Combined: ROC area 0.177
- holds: F1_ctl_first_relay_cred R = 1 Content server: ROC area 0.321
- holds: F1_ctl_first_relay_cred R = 1 Credential processor: ROC area 0.155
- holds: F1_ctl_first_relay_cred R = 1 First hop, content: ROC area 0.154
- holds: F1_ctl_first_relay_cred R = 1 First hop, credential: ROC area 0.154
- holds: F1_ctl_first_relay_cred R = 1 Gatekeeper: ROC area 0.151
- holds: F1_ctl_first_relay_cred R = 1 Passive observer: ROC area 0.156
- holds: F1_ctl_first_relay_cred R = 1 Validator: ROC area 0.156
- fails: F1_ctl_first_relay_cred R = 100 Combined: ROC area 0.610
- fails: F1_ctl_first_relay_cred R = 100 Content server: ROC area 0.621
- fails: F1_ctl_first_relay_cred R = 100 Credential processor: ROC area 0.608
- fails: F1_ctl_first_relay_cred R = 100 First hop, content: ROC area 0.608
- fails: F1_ctl_first_relay_cred R = 100 First hop, credential: ROC area 0.608
- fails: F1_ctl_first_relay_cred R = 100 Gatekeeper: ROC area 0.607
- fails: F1_ctl_first_relay_cred R = 100 Passive observer: ROC area 0.615
- holds: F1_ctl_first_relay_cred R = 100 Validator: ROC area 0.573
- fails: F1_ctl_first_relay_cred R = 300 Combined: ROC area 0.650
- fails: F1_ctl_first_relay_cred R = 300 Content server: ROC area 0.685
- fails: F1_ctl_first_relay_cred R = 300 Credential processor: ROC area 0.648
- fails: F1_ctl_first_relay_cred R = 300 First hop, content: ROC area 0.648
- fails: F1_ctl_first_relay_cred R = 300 First hop, credential: ROC area 0.648
- fails: F1_ctl_first_relay_cred R = 300 Gatekeeper: ROC area 0.648
- fails: F1_ctl_first_relay_cred R = 300 Passive observer: ROC area 0.648
- fails: F1_ctl_first_relay_cred R = 300 Validator: ROC area 0.648
- holds: F1_ctl_first_relay_f R = 1 Combined: ROC area 0.078
- holds: F1_ctl_first_relay_f R = 1 Content server: ROC area 0.167
- holds: F1_ctl_first_relay_f R = 1 Credential processor: ROC area 0.070
- holds: F1_ctl_first_relay_f R = 1 First hop, content: ROC area 0.070
- holds: F1_ctl_first_relay_f R = 1 First hop, credential: ROC area 0.070
- holds: F1_ctl_first_relay_f R = 1 Gatekeeper: ROC area 0.071
- holds: F1_ctl_first_relay_f R = 1 Passive observer: ROC area 0.070
- holds: F1_ctl_first_relay_f R = 1 Validator: ROC area 0.075
- holds: F1_ctl_first_relay_f R = 100 Combined: ROC area 0.437
- holds: F1_ctl_first_relay_f R = 100 Content server: ROC area 0.465
- holds: F1_ctl_first_relay_f R = 100 Credential processor: ROC area 0.429
- holds: F1_ctl_first_relay_f R = 100 First hop, content: ROC area 0.430
- holds: F1_ctl_first_relay_f R = 100 First hop, credential: ROC area 0.430
- holds: F1_ctl_first_relay_f R = 100 Gatekeeper: ROC area 0.418
- not judged: F1_ctl_first_relay_f R = 100 Passive observer: not measurable
- not judged: F1_ctl_first_relay_f R = 100 Validator: not measurable
- holds: F1_ctl_no_holds R = 1 Combined: ROC area 0.509
- fails: F1_ctl_no_holds R = 1 Content server: ROC area 0.805
- holds: F1_ctl_no_holds R = 1 Credential processor: ROC area 0.159
- holds: F1_ctl_no_holds R = 1 First hop, content: ROC area 0.159
- holds: F1_ctl_no_holds R = 1 First hop, credential: ROC area 0.159
- holds: F1_ctl_no_holds R = 1 Gatekeeper: ROC area 0.161
- holds: F1_ctl_no_holds R = 1 Passive observer: ROC area 0.159
- holds: F1_ctl_no_holds R = 1 Validator: ROC area 0.160
- fails: F1_ctl_no_holds R = 100 Combined: ROC area 0.666
- fails: F1_ctl_no_holds R = 100 Content server: ROC area 0.737
- holds: F1_ctl_no_holds R = 100 Credential processor: ROC area 0.476
- holds: F1_ctl_no_holds R = 100 First hop, content: ROC area 0.476
- holds: F1_ctl_no_holds R = 100 First hop, credential: ROC area 0.476
- holds: F1_ctl_no_holds R = 100 Gatekeeper: ROC area 0.448
- holds: F1_ctl_no_holds R = 100 Passive observer: ROC area 0.476
- holds: F1_ctl_no_holds R = 100 Validator: ROC area 0.476
- fails: F1_ctl_no_holds R = 300 Combined: ROC area 0.760
- fails: F1_ctl_no_holds R = 300 Content server: ROC area 0.695
- fails: F1_ctl_no_holds R = 300 Credential processor: ROC area 0.643
- fails: F1_ctl_no_holds R = 300 First hop, content: ROC area 0.643
- fails: F1_ctl_no_holds R = 300 First hop, credential: ROC area 0.643
- holds: F1_ctl_no_holds R = 300 Gatekeeper: ROC area 0.585
- fails: F1_ctl_no_holds R = 300 Passive observer: ROC area 0.643
- fails: F1_ctl_no_holds R = 300 Validator: ROC area 0.643
- holds: F1_main R = 1 Combined: ROC area 0.215
- holds: F1_main R = 1 Content server: ROC area 0.299
- holds: F1_main R = 1 Credential processor: ROC area 0.198
- holds: F1_main R = 1 First hop, content: ROC area 0.197
- holds: F1_main R = 1 First hop, credential: ROC area 0.197
- holds: F1_main R = 1 Gatekeeper: ROC area 0.198
- holds: F1_main R = 1 Passive observer: ROC area 0.198
- holds: F1_main R = 1 Validator: ROC area 0.169
- holds: F1_main R = 100 Combined: ROC area 0.580
- holds: F1_main R = 100 Content server: ROC area 0.334
- holds: F1_main R = 100 Credential processor: ROC area 0.590
- holds: F1_main R = 100 First hop, content: ROC area 0.590
- holds: F1_main R = 100 First hop, credential: ROC area 0.590
- holds: F1_main R = 100 Gatekeeper: ROC area 0.590
- holds: F1_main R = 100 Passive observer: ROC area 0.590
- holds: F1_main R = 100 Validator: ROC area 0.590
- holds: F1_main R = 300 Combined: ROC area 0.445
- fails: F1_main R = 300 Content server: ROC area 0.632
- holds: F1_main R = 300 Credential processor: ROC area 0.413
- holds: F1_main R = 300 First hop, content: ROC area 0.413
- holds: F1_main R = 300 First hop, credential: ROC area 0.413
- holds: F1_main R = 300 Gatekeeper: ROC area 0.413
- holds: F1_main R = 300 Passive observer: ROC area 0.413
- holds: F1_main R = 300 Validator: ROC area 0.424
- holds: F1_w0_bridge R = 1 Combined: ROC area 0.515
- holds: F1_w0_bridge R = 1 Content server: ROC area 0.506
- holds: F1_w0_bridge R = 1 Credential processor: ROC area 0.447
- holds: F1_w0_bridge R = 1 First hop, content: ROC area 0.449
- holds: F1_w0_bridge R = 1 First hop, credential: ROC area 0.449
- holds: F1_w0_bridge R = 1 Gatekeeper: ROC area 0.445
- holds: F1_w0_bridge R = 1 Passive observer: ROC area 0.447
- holds: F1_w0_bridge R = 1 Validator: ROC area 0.563
- holds: F1_w0_bridge R = 100 Combined: ROC area 0.553
- holds: F1_w0_bridge R = 100 Content server: ROC area 0.465
- holds: F1_w0_bridge R = 100 Credential processor: ROC area 0.515
- holds: F1_w0_bridge R = 100 First hop, content: ROC area 0.514
- holds: F1_w0_bridge R = 100 First hop, credential: ROC area 0.514
- holds: F1_w0_bridge R = 100 Gatekeeper: ROC area 0.515
- not judged: F1_w0_bridge R = 100 Passive observer: not measurable
- not judged: F1_w0_bridge R = 100 Validator: not measurable
- holds: F1_w0_bridge R = 300 Combined: ROC area 0.443
- holds: F1_w0_bridge R = 300 Content server: ROC area 0.530
- holds: F1_w0_bridge R = 300 Credential processor: ROC area 0.338
- holds: F1_w0_bridge R = 300 First hop, content: ROC area 0.338
- holds: F1_w0_bridge R = 300 First hop, credential: ROC area 0.338
- holds: F1_w0_bridge R = 300 Gatekeeper: ROC area 0.339
- not judged: F1_w0_bridge R = 300 Passive observer: not measurable
- not judged: F1_w0_bridge R = 300 Validator: not measurable

**8. Controls: partly.**

- holds: shuffle F1_ctl_first_relay_content R = 1 Passive observer: 2.05% [0.00%, 7.63%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_content R = 1 First hop: 2.05% [0.00%, 7.63%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_content R = 1 Credential processor: 2.04% [0.00%, 7.65%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_content R = 1 Validator: 1.80% [0.00%, 6.68%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_content R = 1 Gatekeeper: 2.14% [0.00%, 7.83%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_content R = 1 Content server: 1.97% [0.00%, 7.71%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_content R = 1 Combined: 2.06% [0.00%, 7.66%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_content R = 100 Passive observer: 0.40% [0.11%, 0.68%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_content R = 100 First hop: 0.40% [0.11%, 0.68%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_content R = 100 Credential processor: 0.40% [0.11%, 0.67%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_content R = 100 Validator: 0.60% [0.11%, 0.94%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_content R = 100 Gatekeeper: 0.40% [0.11%, 0.67%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_content R = 100 Content server: 0.43% [0.05%, 0.67%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_content R = 100 Combined: 0.40% [0.10%, 0.67%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_cred R = 1 Passive observer: 0.72% [0.02%, 2.32%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_cred R = 1 First hop: 0.72% [0.02%, 2.36%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_cred R = 1 Credential processor: 0.72% [0.02%, 2.21%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_cred R = 1 Validator: 0.74% [0.02%, 2.32%], chance 1.00%
- holds: shuffle F1_ctl_first_relay_cred R = 1 Gatekeeper: 0.72% [0.02%, 2.29%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_cred R = 1 Content server: 0.69% [0.11%, 1.96%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_cred R = 1 Combined: 0.72% [0.04%, 2.26%], chance 0.99%
- fails: shuffle F1_ctl_first_relay_cred R = 100 Passive observer: 0.11% [0.00%, 0.20%], chance 0.49%
- fails: shuffle F1_ctl_first_relay_cred R = 100 First hop: 0.11% [0.00%, 0.20%], chance 0.49%
- fails: shuffle F1_ctl_first_relay_cred R = 100 Credential processor: 0.11% [0.00%, 0.20%], chance 0.49%
- fails: shuffle F1_ctl_first_relay_cred R = 100 Validator: 0.11% [0.00%, 0.20%], chance 0.49%
- fails: shuffle F1_ctl_first_relay_cred R = 100 Gatekeeper: 0.11% [0.00%, 0.20%], chance 0.49%
- fails: shuffle F1_ctl_first_relay_cred R = 100 Content server: 0.03% [0.00%, 0.10%], chance 0.49%
- fails: shuffle F1_ctl_first_relay_cred R = 100 Combined: 0.10% [0.00%, 0.18%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_cred R = 300 Passive observer: 0.17% [0.00%, 0.37%], chance 0.24%
- holds: shuffle F1_ctl_first_relay_cred R = 300 First hop: 0.17% [0.00%, 0.37%], chance 0.24%
- holds: shuffle F1_ctl_first_relay_cred R = 300 Credential processor: 0.17% [0.00%, 0.37%], chance 0.24%
- holds: shuffle F1_ctl_first_relay_cred R = 300 Validator: 0.17% [0.00%, 0.36%], chance 0.24%
- holds: shuffle F1_ctl_first_relay_cred R = 300 Gatekeeper: 0.17% [0.00%, 0.37%], chance 0.24%
- holds: shuffle F1_ctl_first_relay_cred R = 300 Content server: 0.17% [0.06%, 0.28%], chance 0.24%
- holds: shuffle F1_ctl_first_relay_cred R = 300 Combined: 0.17% [0.01%, 0.36%], chance 0.24%
- holds: shuffle F1_ctl_first_relay_f R = 1 Passive observer: 2.48% [0.00%, 6.61%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_f R = 1 First hop: 2.48% [0.00%, 6.47%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_f R = 1 Credential processor: 2.48% [0.00%, 6.66%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_f R = 1 Validator: 2.34% [0.00%, 6.25%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_f R = 1 Gatekeeper: 2.48% [0.00%, 6.64%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_f R = 1 Content server: 2.42% [0.04%, 5.99%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_f R = 1 Combined: 2.47% [0.01%, 6.20%], chance 0.99%
- holds: shuffle F1_ctl_first_relay_f R = 100 Passive observer: 0.33% [0.09%, 0.67%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_f R = 100 First hop: 0.33% [0.09%, 0.67%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_f R = 100 Credential processor: 0.33% [0.10%, 0.66%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_f R = 100 Validator: 0.54% [0.09%, 1.05%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_f R = 100 Gatekeeper: 0.33% [0.09%, 0.67%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_f R = 100 Content server: 0.57% [0.14%, 1.24%], chance 0.49%
- holds: shuffle F1_ctl_first_relay_f R = 100 Combined: 0.36% [0.11%, 0.73%], chance 0.49%
- fails: shuffle F1_ctl_no_holds R = 1 Passive observer: 0.02% [0.00%, 0.07%], chance 0.99%
- fails: shuffle F1_ctl_no_holds R = 1 First hop: 0.02% [0.00%, 0.07%], chance 0.99%
- fails: shuffle F1_ctl_no_holds R = 1 Credential processor: 0.02% [0.00%, 0.07%], chance 0.99%
- fails: shuffle F1_ctl_no_holds R = 1 Validator: 0.02% [0.00%, 0.07%], chance 0.99%
- fails: shuffle F1_ctl_no_holds R = 1 Gatekeeper: 0.02% [0.00%, 0.07%], chance 0.99%
- holds: shuffle F1_ctl_no_holds R = 1 Content server: 0.24% [0.10%, 0.49%], chance 0.29%
- fails: shuffle F1_ctl_no_holds R = 1 Combined: 0.04% [0.01%, 0.10%], chance 0.92%
- holds: shuffle F1_ctl_no_holds R = 100 Passive observer: 0.80% [0.05%, 2.76%], chance 0.49%
- holds: shuffle F1_ctl_no_holds R = 100 First hop: 0.80% [0.05%, 2.67%], chance 0.49%
- holds: shuffle F1_ctl_no_holds R = 100 Credential processor: 0.80% [0.05%, 2.71%], chance 0.49%
- holds: shuffle F1_ctl_no_holds R = 100 Validator: 0.80% [0.05%, 2.71%], chance 0.49%
- holds: shuffle F1_ctl_no_holds R = 100 Gatekeeper: 0.80% [0.05%, 2.76%], chance 0.49%
- fails: shuffle F1_ctl_no_holds R = 100 Content server: 0.20% [0.05%, 0.40%], chance 0.41%
- holds: shuffle F1_ctl_no_holds R = 100 Combined: 0.74% [0.08%, 2.50%], chance 0.48%
- fails: shuffle F1_ctl_no_holds R = 300 Passive observer: 0.07% [0.00%, 0.14%], chance 0.24%
- fails: shuffle F1_ctl_no_holds R = 300 First hop: 0.07% [0.00%, 0.14%], chance 0.24%
- fails: shuffle F1_ctl_no_holds R = 300 Credential processor: 0.07% [0.00%, 0.14%], chance 0.24%
- fails: shuffle F1_ctl_no_holds R = 300 Validator: 0.07% [0.00%, 0.14%], chance 0.24%
- fails: shuffle F1_ctl_no_holds R = 300 Gatekeeper: 0.07% [0.00%, 0.14%], chance 0.24%
- holds: shuffle F1_ctl_no_holds R = 300 Content server: 0.33% [0.13%, 0.73%], chance 0.24%
- fails: shuffle F1_ctl_no_holds R = 300 Combined: 0.10% [0.02%, 0.19%], chance 0.24%
- holds: shuffle F1_main R = 1 Passive observer: 0.76% [0.00%, 3.04%], chance 0.99%
- holds: shuffle F1_main R = 1 First hop: 0.78% [0.00%, 2.90%], chance 0.99%
- holds: shuffle F1_main R = 1 Credential processor: 0.77% [0.00%, 2.75%], chance 0.99%
- holds: shuffle F1_main R = 1 Validator: 0.89% [0.00%, 3.38%], chance 0.99%
- holds: shuffle F1_main R = 1 Gatekeeper: 0.79% [0.00%, 2.95%], chance 0.99%
- holds: shuffle F1_main R = 1 Content server: 0.76% [0.00%, 2.94%], chance 0.95%
- holds: shuffle F1_main R = 1 Combined: 0.77% [0.00%, 2.93%], chance 0.99%
- holds: shuffle F1_main R = 100 Passive observer: 0.34% [0.05%, 0.65%], chance 0.48%
- holds: shuffle F1_main R = 100 First hop: 0.34% [0.06%, 0.64%], chance 0.48%
- holds: shuffle F1_main R = 100 Credential processor: 0.34% [0.06%, 0.65%], chance 0.48%
- holds: shuffle F1_main R = 100 Validator: 0.23% [0.00%, 0.56%], chance 0.49%
- holds: shuffle F1_main R = 100 Gatekeeper: 0.34% [0.05%, 0.64%], chance 0.48%
- holds: shuffle F1_main R = 100 Content server: 0.63% [0.22%, 1.03%], chance 0.49%
- holds: shuffle F1_main R = 100 Combined: 0.37% [0.09%, 0.65%], chance 0.48%
- holds: shuffle F1_main R = 300 Passive observer: 0.42% [0.03%, 0.74%], chance 0.24%
- holds: shuffle F1_main R = 300 First hop: 0.42% [0.03%, 0.74%], chance 0.24%
- holds: shuffle F1_main R = 300 Credential processor: 0.42% [0.03%, 0.74%], chance 0.24%
- holds: shuffle F1_main R = 300 Validator: 0.42% [0.03%, 0.74%], chance 0.24%
- holds: shuffle F1_main R = 300 Gatekeeper: 0.42% [0.03%, 0.74%], chance 0.24%
- holds: shuffle F1_main R = 300 Content server: 0.23% [0.07%, 0.37%], chance 0.24%
- holds: shuffle F1_main R = 300 Combined: 0.41% [0.04%, 0.69%], chance 0.24%
- fails: shuffle F1_off_mixed R = 1 Passive observer: 0.16% [0.04%, 0.37%], chance 0.82%
- fails: shuffle F1_off_mixed R = 1 First hop: 0.16% [0.04%, 0.35%], chance 0.82%
- fails: shuffle F1_off_mixed R = 1 Credential processor: 0.15% [0.03%, 0.34%], chance 0.82%
- fails: shuffle F1_off_mixed R = 1 Validator: 0.24% [0.08%, 0.51%], chance 0.80%
- fails: shuffle F1_off_mixed R = 1 Gatekeeper: 0.15% [0.04%, 0.33%], chance 0.82%
- fails: shuffle F1_off_mixed R = 1 Content server: 0.18% [0.04%, 0.42%], chance 0.81%
- fails: shuffle F1_off_mixed R = 1 Combined: 0.15% [0.04%, 0.34%], chance 0.82%
- holds: shuffle F1_off_mixed R = 100 Passive observer: 1.11% [0.22%, 2.10%], chance 0.49%
- holds: shuffle F1_off_mixed R = 100 First hop: 1.12% [0.20%, 2.09%], chance 0.49%
- holds: shuffle F1_off_mixed R = 100 Credential processor: 1.12% [0.21%, 2.10%], chance 0.49%
- holds: shuffle F1_off_mixed R = 100 Validator: 1.21% [0.23%, 2.28%], chance 0.49%
- holds: shuffle F1_off_mixed R = 100 Gatekeeper: 1.14% [0.24%, 2.11%], chance 0.49%
- holds: shuffle F1_off_mixed R = 100 Content server: 1.03% [0.28%, 1.97%], chance 0.49%
- holds: shuffle F1_off_mixed R = 100 Combined: 1.12% [0.22%, 2.07%], chance 0.49%
- holds: shuffle F1_off_mixed R = 300 Passive observer: 0.19% [0.09%, 0.41%], chance 0.27%
- holds: shuffle F1_off_mixed R = 300 First hop: 0.19% [0.08%, 0.40%], chance 0.27%
- holds: shuffle F1_off_mixed R = 300 Credential processor: 0.19% [0.08%, 0.41%], chance 0.27%
- holds: shuffle F1_off_mixed R = 300 Validator: 0.19% [0.12%, 0.32%], chance 0.28%
- holds: shuffle F1_off_mixed R = 300 Gatekeeper: 0.19% [0.08%, 0.41%], chance 0.27%
- holds: shuffle F1_off_mixed R = 300 Content server: 0.22% [0.10%, 0.44%], chance 0.27%
- holds: shuffle F1_off_mixed R = 300 Combined: 0.20% [0.08%, 0.41%], chance 0.27%
- holds: shuffle F1_off_w0 R = 1 Passive observer: 1.22% [0.90%, 1.57%], chance 0.99%
- holds: shuffle F1_off_w0 R = 1 First hop: 1.23% [0.91%, 1.57%], chance 0.99%
- holds: shuffle F1_off_w0 R = 1 Credential processor: 1.21% [0.90%, 1.52%], chance 0.99%
- holds: shuffle F1_off_w0 R = 1 Validator: 0.94% [0.67%, 1.22%], chance 1.00%
- holds: shuffle F1_off_w0 R = 1 Gatekeeper: 1.20% [0.91%, 1.50%], chance 0.99%
- holds: shuffle F1_off_w0 R = 1 Content server: 1.08% [0.82%, 1.37%], chance 0.99%
- holds: shuffle F1_off_w0 R = 1 Combined: 1.19% [0.90%, 1.51%], chance 0.99%
- holds: shuffle F1_off_w0 R = 100 Passive observer: 0.64% [0.37%, 0.94%], chance 0.48%
- holds: shuffle F1_off_w0 R = 100 First hop: 0.62% [0.38%, 0.89%], chance 0.48%
- holds: shuffle F1_off_w0 R = 100 Credential processor: 0.64% [0.38%, 0.92%], chance 0.48%
- holds: shuffle F1_off_w0 R = 100 Validator: 0.85% [0.41%, 1.39%], chance 0.49%
- holds: shuffle F1_off_w0 R = 100 Gatekeeper: 0.64% [0.40%, 0.90%], chance 0.48%
- holds: shuffle F1_off_w0 R = 100 Content server: 0.64% [0.48%, 0.78%], chance 0.48%
- holds: shuffle F1_off_w0 R = 100 Combined: 0.63% [0.42%, 0.88%], chance 0.48%
- fails: shuffle F1_off_w0 R = 300 Passive observer: 0.14% [0.11%, 0.18%], chance 0.24%
- fails: shuffle F1_off_w0 R = 300 First hop: 0.16% [0.11%, 0.21%], chance 0.24%
- fails: shuffle F1_off_w0 R = 300 Credential processor: 0.15% [0.11%, 0.19%], chance 0.24%
- holds: shuffle F1_off_w0 R = 300 Validator: 0.21% [0.07%, 0.38%], chance 0.24%
- fails: shuffle F1_off_w0 R = 300 Gatekeeper: 0.17% [0.12%, 0.21%], chance 0.24%
- holds: shuffle F1_off_w0 R = 300 Content server: 0.26% [0.15%, 0.40%], chance 0.24%
- fails: shuffle F1_off_w0 R = 300 Combined: 0.17% [0.12%, 0.23%], chance 0.24%
- holds: shuffle F1_w0_bridge R = 1 Passive observer: 0.96% [0.57%, 1.39%], chance 0.99%
- holds: shuffle F1_w0_bridge R = 1 First hop: 0.95% [0.56%, 1.39%], chance 0.99%
- holds: shuffle F1_w0_bridge R = 1 Credential processor: 0.95% [0.55%, 1.36%], chance 0.99%
- holds: shuffle F1_w0_bridge R = 1 Validator: 1.47% [0.93%, 2.02%], chance 0.99%
- holds: shuffle F1_w0_bridge R = 1 Gatekeeper: 0.96% [0.55%, 1.39%], chance 0.99%
- holds: shuffle F1_w0_bridge R = 1 Content server: 1.02% [0.75%, 1.32%], chance 0.99%
- holds: shuffle F1_w0_bridge R = 1 Combined: 0.95% [0.59%, 1.35%], chance 0.99%
- holds: shuffle F1_w0_bridge R = 100 Passive observer: 0.90% [0.31%, 1.50%], chance 0.49%
- holds: shuffle F1_w0_bridge R = 100 First hop: 0.90% [0.31%, 1.51%], chance 0.49%
- holds: shuffle F1_w0_bridge R = 100 Credential processor: 0.90% [0.31%, 1.50%], chance 0.49%
- fails: shuffle F1_w0_bridge R = 100 Validator: 1.48% [1.01%, 2.01%], chance 0.49%
- holds: shuffle F1_w0_bridge R = 100 Gatekeeper: 0.90% [0.31%, 1.51%], chance 0.49%
- fails: shuffle F1_w0_bridge R = 100 Content server: 0.82% [0.58%, 1.11%], chance 0.49%
- holds: shuffle F1_w0_bridge R = 100 Combined: 0.89% [0.38%, 1.45%], chance 0.49%
- holds: shuffle F1_w0_bridge R = 300 Passive observer: 0.23% [0.07%, 0.41%], chance 0.24%
- holds: shuffle F1_w0_bridge R = 300 First hop: 0.23% [0.07%, 0.41%], chance 0.24%
- holds: shuffle F1_w0_bridge R = 300 Credential processor: 0.23% [0.07%, 0.41%], chance 0.24%
- holds: shuffle F1_w0_bridge R = 300 Validator: 0.25% [0.09%, 0.43%], chance 0.24%
- holds: shuffle F1_w0_bridge R = 300 Gatekeeper: 0.22% [0.06%, 0.40%], chance 0.24%
- holds: shuffle F1_w0_bridge R = 300 Content server: 0.28% [0.16%, 0.44%], chance 0.24%
- holds: shuffle F1_w0_bridge R = 300 Combined: 0.23% [0.08%, 0.40%], chance 0.24%
- holds: no_holds R = 1 Passive observer: E1 down; F 7.42% [0.00%, 13.68%] against main 6.83% [0.51%, 10.94%]: not apart
- holds: no_holds R = 1 First hop, credential: E1 down; F 7.42% [0.00%, 13.90%] against main 6.97% [0.50%, 11.15%]: not apart
- holds: no_holds R = 1 First hop, content: E1 down; F 7.42% [0.00%, 13.59%] against main 6.97% [0.50%, 11.01%]: not apart
- holds: no_holds R = 1 Credential processor: E1 down; F 7.42% [0.00%, 13.58%] against main 6.89% [0.48%, 10.95%]: not apart
- holds: no_holds R = 1 Validator: E1 down; F 7.25% [0.00%, 13.40%] against main 8.15% [0.54%, 13.27%]: not apart
- holds: no_holds R = 1 Gatekeeper: E1 down; F 8.05% [0.00%, 14.20%] against main 6.83% [0.80%, 11.00%]: not apart
- holds: no_holds R = 1 Content server: E1 up; F 52.03% [50.44%, 53.67%] against main 9.26% [2.27%, 13.96%]: same, apart
- holds: no_holds R = 1 Combined: E1 down; F 11.98% [5.24%, 17.68%] against main 7.18% [0.63%, 11.27%]: not apart
- holds: no_holds R = 100 Passive observer: E1 down; F 5.79% [2.01%, 9.49%] against main 4.64% [0.68%, 8.96%]: not apart
- holds: no_holds R = 100 First hop, credential: E1 down; F 5.79% [1.81%, 9.80%] against main 4.64% [0.77%, 8.65%]: not apart
- holds: no_holds R = 100 First hop, content: E1 down; F 5.79% [1.90%, 9.41%] against main 4.64% [0.77%, 8.90%]: not apart
- holds: no_holds R = 100 Credential processor: E1 down; F 5.79% [1.95%, 9.82%] against main 4.64% [0.75%, 8.69%]: not apart
- holds: no_holds R = 100 Validator: E1 down; F 5.79% [1.69%, 9.49%] against main 4.64% [0.75%, 8.96%]: not apart
- holds: no_holds R = 100 Gatekeeper: E1 down; F 5.79% [1.81%, 9.49%] against main 4.64% [0.75%, 8.65%]: not apart
- holds: no_holds R = 100 Content server: E1 up; F 37.51% [32.91%, 45.23%] against main 5.07% [1.62%, 9.19%]: same, apart
- holds: no_holds R = 100 Combined: E1 down; F 8.96% [5.49%, 12.45%] against main 4.69% [0.84%, 8.84%]: not apart
- holds: no_holds R = 300 Passive observer: E1 down; F 3.13% [0.26%, 5.61%] against main 2.39% [1.18%, 3.66%]: not apart
- holds: no_holds R = 300 First hop, credential: E1 down; F 3.13% [0.27%, 5.61%] against main 2.39% [1.18%, 3.67%]: not apart
- holds: no_holds R = 300 First hop, content: E1 down; F 3.13% [0.27%, 5.61%] against main 2.39% [1.18%, 3.72%]: not apart
- holds: no_holds R = 300 Credential processor: E1 down; F 3.13% [0.27%, 5.61%] against main 2.39% [1.26%, 3.65%]: not apart
- holds: no_holds R = 300 Validator: E1 down; F 3.13% [0.27%, 5.61%] against main 2.37% [1.24%, 3.56%]: not apart
- holds: no_holds R = 300 Gatekeeper: E1 down; F 3.13% [0.24%, 5.47%] against main 2.39% [1.18%, 3.58%]: not apart
- holds: no_holds R = 300 Content server: E1 up; F 23.68% [19.33%, 31.24%] against main 3.51% [2.09%, 5.30%]: same, apart
- holds: no_holds R = 300 Combined: E1 down; F 5.19% [2.65%, 7.93%] against main 2.50% [1.50%, 3.69%]: not apart
- not judged: first_relay_cred R = 1 Passive observer: E1 no direction; F 9.27% [0.26%, 19.03%] against main 6.83% [0.51%, 10.94%]
- not judged: first_relay_cred R = 1 First hop, credential: E1 no direction; F 9.42% [0.28%, 19.79%] against main 6.97% [0.50%, 11.15%]
- not judged: first_relay_cred R = 1 First hop, content: E1 no direction; F 9.42% [0.29%, 19.35%] against main 6.97% [0.50%, 11.01%]
- not judged: first_relay_cred R = 1 Credential processor: E1 no direction; F 9.40% [0.31%, 19.29%] against main 6.89% [0.48%, 10.95%]
- holds: first_relay_cred R = 1 Validator: E1 up; F 9.33% [0.00%, 18.28%] against main 8.15% [0.54%, 13.27%]: not apart
- not judged: first_relay_cred R = 1 Gatekeeper: E1 no direction; F 9.59% [0.27%, 19.31%] against main 6.83% [0.80%, 11.00%]
- holds: first_relay_cred R = 1 Content server: E1 up; F 10.73% [2.18%, 16.72%] against main 9.26% [2.27%, 13.96%]: not apart
- not judged: first_relay_cred R = 1 Combined: E1 no direction; F 9.59% [0.48%, 20.08%] against main 7.18% [0.63%, 11.27%]
- not judged: first_relay_cred R = 100 Passive observer: E1 no direction; F 7.37% [2.79%, 12.64%] against main 4.64% [0.68%, 8.96%]
- not judged: first_relay_cred R = 100 First hop, credential: E1 no direction; F 7.45% [3.00%, 12.96%] against main 4.64% [0.77%, 8.65%]
- not judged: first_relay_cred R = 100 First hop, content: E1 no direction; F 7.45% [3.00%, 12.74%] against main 4.64% [0.77%, 8.90%]
- not judged: first_relay_cred R = 100 Credential processor: E1 no direction; F 7.45% [2.97%, 12.74%] against main 4.64% [0.75%, 8.69%]
- holds: first_relay_cred R = 100 Validator: E1 up; F 7.64% [3.28%, 12.89%] against main 4.64% [0.75%, 8.96%]: not apart
- not judged: first_relay_cred R = 100 Gatekeeper: E1 no direction; F 7.46% [3.27%, 12.71%] against main 4.64% [0.75%, 8.65%]
- holds: first_relay_cred R = 100 Content server: E1 up; F 9.00% [4.75%, 14.37%] against main 5.07% [1.62%, 9.19%]: not apart
- not judged: first_relay_cred R = 100 Combined: E1 no direction; F 7.62% [3.01%, 12.57%] against main 4.69% [0.84%, 8.84%]
- not judged: first_relay_cred R = 300 Passive observer: E1 no direction; F 5.49% [3.05%, 8.96%] against main 2.39% [1.18%, 3.66%]
- not judged: first_relay_cred R = 300 First hop, credential: E1 no direction; F 5.49% [3.05%, 8.78%] against main 2.39% [1.18%, 3.67%]
- not judged: first_relay_cred R = 300 First hop, content: E1 no direction; F 5.49% [3.05%, 8.87%] against main 2.39% [1.18%, 3.72%]
- not judged: first_relay_cred R = 300 Credential processor: E1 no direction; F 5.49% [3.05%, 8.87%] against main 2.39% [1.26%, 3.65%]
- holds: first_relay_cred R = 300 Validator: E1 up; F 5.49% [3.05%, 8.96%] against main 2.37% [1.24%, 3.56%]: not apart
- not judged: first_relay_cred R = 300 Gatekeeper: E1 no direction; F 5.49% [3.06%, 8.87%] against main 2.39% [1.18%, 3.58%]
- holds: first_relay_cred R = 300 Content server: E1 up; F 6.43% [4.17%, 10.74%] against main 3.51% [2.09%, 5.30%]: not apart
- not judged: first_relay_cred R = 300 Combined: E1 no direction; F 5.59% [3.20%, 9.06%] against main 2.50% [1.50%, 3.69%]
- holds: first_relay_content R = 1 Passive observer: E1 up; F 10.83% [0.00%, 22.46%] against main 6.83% [0.51%, 10.94%]: not apart
- holds: first_relay_content R = 1 First hop, credential: E1 up; F 10.84% [0.00%, 22.40%] against main 6.97% [0.50%, 11.15%]: not apart
- holds: first_relay_content R = 1 First hop, content: E1 up; F 10.84% [0.00%, 22.32%] against main 6.97% [0.50%, 11.01%]: not apart
- holds: first_relay_content R = 1 Credential processor: E1 up; F 10.89% [0.00%, 22.20%] against main 6.89% [0.48%, 10.95%]: not apart
- holds: first_relay_content R = 1 Validator: E1 down; F 11.63% [0.00%, 23.58%] against main 8.15% [0.54%, 13.27%]: not apart
- holds: first_relay_content R = 1 Gatekeeper: E1 up; F 11.36% [0.00%, 24.12%] against main 6.83% [0.80%, 11.00%]: not apart
- holds: first_relay_content R = 1 Content server: E1 up; F 10.09% [0.00%, 21.13%] against main 9.26% [2.27%, 13.96%]: not apart
- holds: first_relay_content R = 1 Combined: E1 up; F 10.91% [0.00%, 23.18%] against main 7.18% [0.63%, 11.27%]: not apart
- holds: first_relay_content R = 100 Passive observer: E1 up; F 2.68% [0.10%, 4.16%], unstable against main 4.64% [0.68%, 8.96%]: not apart
- holds: first_relay_content R = 100 First hop, credential: E1 up; F 2.68% [0.12%, 4.16%] against main 4.64% [0.77%, 8.65%]: not apart
- holds: first_relay_content R = 100 First hop, content: E1 up; F 2.68% [0.10%, 4.07%] against main 4.64% [0.77%, 8.90%]: not apart
- holds: first_relay_content R = 100 Credential processor: E1 up; F 2.68% [0.10%, 4.07%] against main 4.64% [0.75%, 8.69%]: not apart
- holds: first_relay_content R = 100 Validator: E1 up; F 2.68% [0.10%, 4.19%], unstable against main 4.64% [0.75%, 8.96%]: not apart
- holds: first_relay_content R = 100 Gatekeeper: E1 up; F 2.81% [0.10%, 4.28%] against main 4.64% [0.75%, 8.65%]: not apart
- holds: first_relay_content R = 100 Content server: E1 up; F 2.88% [0.10%, 4.64%] against main 5.07% [1.62%, 9.19%]: not apart
- holds: first_relay_content R = 100 Combined: E1 up; F 2.72% [0.10%, 4.23%] against main 4.69% [0.84%, 8.84%]: not apart
- holds: first_relay_f R = 1 Passive observer: E1 up; F 10.32% [0.00%, 20.48%] against main 6.83% [0.51%, 10.94%]: not apart
- holds: first_relay_f R = 1 First hop, credential: E1 up; F 10.32% [0.00%, 20.25%] against main 6.97% [0.50%, 11.15%]: not apart
- holds: first_relay_f R = 1 First hop, content: E1 up; F 10.32% [0.00%, 20.47%] against main 6.97% [0.50%, 11.01%]: not apart
- holds: first_relay_f R = 1 Credential processor: E1 up; F 10.32% [0.00%, 20.30%] against main 6.89% [0.48%, 10.95%]: not apart
- holds: first_relay_f R = 1 Validator: E1 down; F 9.75% [0.00%, 19.90%] against main 8.15% [0.54%, 13.27%]: not apart
- holds: first_relay_f R = 1 Gatekeeper: E1 up; F 10.32% [0.00%, 19.96%] against main 6.83% [0.80%, 11.00%]: not apart
- holds: first_relay_f R = 1 Content server: E1 up; F 8.35% [0.27%, 15.85%] against main 9.26% [2.27%, 13.96%]: not apart
- holds: first_relay_f R = 1 Combined: E1 up; F 10.12% [0.03%, 19.64%] against main 7.18% [0.63%, 11.27%]: not apart
- holds: first_relay_f R = 100 Passive observer: E1 up; F 2.34% [0.10%, 3.56%], unstable against main 4.64% [0.68%, 8.96%]: not apart
- holds: first_relay_f R = 100 First hop, credential: E1 up; F 2.34% [0.10%, 3.69%] against main 4.64% [0.77%, 8.65%]: not apart
- holds: first_relay_f R = 100 First hop, content: E1 up; F 2.34% [0.12%, 3.69%] against main 4.64% [0.77%, 8.90%]: not apart
- holds: first_relay_f R = 100 Credential processor: E1 up; F 2.34% [0.10%, 3.62%] against main 4.64% [0.75%, 8.69%]: not apart
- holds: first_relay_f R = 100 Validator: E1 up; F 2.74% [0.23%, 4.55%], unstable against main 4.64% [0.75%, 8.96%]: not apart
- holds: first_relay_f R = 100 Gatekeeper: E1 up; F 2.41% [0.31%, 3.62%] against main 4.64% [0.75%, 8.65%]: not apart
- holds: first_relay_f R = 100 Content server: E1 up; F 3.58% [0.48%, 6.02%] against main 5.07% [1.62%, 9.19%]: not apart
- holds: first_relay_f R = 100 Combined: E1 up; F 2.47% [0.15%, 3.78%] against main 4.69% [0.84%, 8.84%]: not apart

**9. Cost: partly.**

- fails: R = 1: worker seconds per run of every cell, dry 1494 against the stage A estimate 1074 (+39%)
- fails: R = 100: worker seconds per run of every cell, dry 5713 against the stage A estimate 818 (+599%)
- holds: R = 300: worker seconds per run of every cell, dry 1520 against the stage A estimate 1633 (-7%)

### Ranges

Each range uses E6's arithmetic: the dry value plus or minus 2.58 × √(SE_d² + (SE_d × √(n_dry / n_full))²). SE_d is the dry interval's width divided by 3.92.

Exceptions and limits:

- A row with no right decisions gets 0 to 3 / n.
- A row with no wrong decisions gets 1 − 3 / n to 1.
- Every range is clipped to 0% and 100%.

The full-run counts are those of the schedule:

- 100 runs per cell at R = 1 and at R = 100;
- 30 at R = 300, a middle choice between 18 and 100. Sam picks the count, and a different count changes the R = 300 ranges a little.

| Cell | R | Vantage | Dry run | Dry runs | Range for the full run | Chance | ROC area |
|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_content` | 1 | Passive observer | 10.83% [0.00%, 22.46%] | 30 | 0.00% to 27.68% | 0.99% | 0.055 |
| `F1_ctl_first_relay_content` | 1 | First hop, credential | 10.84% [0.00%, 22.40%] | 30 | 0.00% to 27.65% | 0.99% | 0.055 |
| `F1_ctl_first_relay_content` | 1 | First hop, content | 10.84% [0.00%, 22.32%] | 30 | 0.00% to 27.59% | 0.99% | 0.055 |
| `F1_ctl_first_relay_content` | 1 | Credential processor | 10.89% [0.00%, 22.20%] | 30 | 0.00% to 27.55% | 0.99% | 0.055 |
| `F1_ctl_first_relay_content` | 1 | Validator | 11.63% [0.00%, 23.58%] | 30 | 0.00% to 29.33% | 0.99% | 0.060 |
| `F1_ctl_first_relay_content` | 1 | Gatekeeper | 11.36% [0.00%, 24.12%] | 30 | 0.00% to 29.47% | 0.99% | 0.055 |
| `F1_ctl_first_relay_content` | 1 | Content server | 10.09% [0.00%, 21.13%] | 30 | 0.00% to 25.95% | 0.99% | 0.078 |
| `F1_ctl_first_relay_content` | 1 | Combined | 10.91% [0.00%, 23.18%] | 30 | 0.00% to 28.31% | 0.99% | 0.057 |
| `F1_ctl_first_relay_cred` | 1 | Passive observer | 9.27% [0.26%, 19.03%] | 30 | 0.00% to 23.35% | 0.99% | 0.156 |
| `F1_ctl_first_relay_cred` | 1 | First hop, credential | 9.42% [0.28%, 19.79%] | 30 | 0.00% to 24.06% | 0.99% | 0.154 |
| `F1_ctl_first_relay_cred` | 1 | First hop, content | 9.42% [0.29%, 19.35%] | 30 | 0.00% to 23.73% | 0.99% | 0.154 |
| `F1_ctl_first_relay_cred` | 1 | Credential processor | 9.40% [0.31%, 19.29%] | 30 | 0.00% to 23.64% | 0.99% | 0.155 |
| `F1_ctl_first_relay_cred` | 1 | Validator | 9.33% [0.00%, 18.28%] | 30 | 0.00% to 23.05% | 1.02% | 0.156 |
| `F1_ctl_first_relay_cred` | 1 | Gatekeeper | 9.59% [0.27%, 19.31%] | 30 | 0.00% to 23.88% | 0.99% | 0.151 |
| `F1_ctl_first_relay_cred` | 1 | Content server | 10.73% [2.18%, 16.72%] | 30 | 0.00% to 21.63% | 1.35% | 0.321 |
| `F1_ctl_first_relay_cred` | 1 | Combined | 9.59% [0.48%, 20.08%] | 30 | 0.00% to 24.29% | 1.03% | 0.177 |
| `F1_ctl_first_relay_f` | 1 | Passive observer | 10.32% [0.00%, 20.48%] | 30 | 0.00% to 25.69% | 0.99% | 0.070 |
| `F1_ctl_first_relay_f` | 1 | First hop, credential | 10.32% [0.00%, 20.25%] | 30 | 0.00% to 25.52% | 0.99% | 0.070 |
| `F1_ctl_first_relay_f` | 1 | First hop, content | 10.32% [0.00%, 20.47%] | 30 | 0.00% to 25.68% | 0.99% | 0.070 |
| `F1_ctl_first_relay_f` | 1 | Credential processor | 10.32% [0.00%, 20.30%] | 30 | 0.00% to 25.55% | 0.99% | 0.070 |
| `F1_ctl_first_relay_f` | 1 | Validator | 9.75% [0.00%, 19.90%] | 30 | 0.00% to 24.68% | 0.99% | 0.075 |
| `F1_ctl_first_relay_f` | 1 | Gatekeeper | 10.32% [0.00%, 19.96%] | 30 | 0.00% to 25.30% | 0.99% | 0.071 |
| `F1_ctl_first_relay_f` | 1 | Content server | 8.35% [0.27%, 15.85%] | 30 | 0.00% to 20.04% | 0.99% | 0.167 |
| `F1_ctl_first_relay_f` | 1 | Combined | 10.12% [0.03%, 19.64%] | 30 | 0.00% to 24.84% | 0.99% | 0.078 |
| `F1_ctl_no_holds` | 1 | Passive observer | 7.42% [0.00%, 13.68%] | 30 | 0.00% to 17.68% | 1.03% | 0.159 |
| `F1_ctl_no_holds` | 1 | First hop, credential | 7.42% [0.00%, 13.90%] | 30 | 0.00% to 17.85% | 1.03% | 0.159 |
| `F1_ctl_no_holds` | 1 | First hop, content | 7.42% [0.00%, 13.59%] | 30 | 0.00% to 17.62% | 1.03% | 0.159 |
| `F1_ctl_no_holds` | 1 | Credential processor | 7.42% [0.00%, 13.58%] | 30 | 0.00% to 17.61% | 1.03% | 0.159 |
| `F1_ctl_no_holds` | 1 | Validator | 7.25% [0.00%, 13.40%] | 30 | 0.00% to 17.31% | 1.03% | 0.160 |
| `F1_ctl_no_holds` | 1 | Gatekeeper | 8.05% [0.00%, 14.20%] | 30 | 0.00% to 18.71% | 1.03% | 0.161 |
| `F1_ctl_no_holds` | 1 | Content server | 52.03% [50.44%, 53.67%] | 30 | 49.61% to 54.45% | 51.94% | 0.805 |
| `F1_ctl_no_holds` | 1 | Combined | 11.98% [5.24%, 17.68%] | 30 | 2.64% to 21.31% | 6.12% | 0.509 |
| `F1_main` | 1 | Passive observer | 6.83% [0.51%, 10.94%] | 30 | 0.00% to 14.66% | 0.99% | 0.198 |
| `F1_main` | 1 | First hop, credential | 6.97% [0.50%, 11.15%] | 30 | 0.00% to 14.96% | 0.99% | 0.197 |
| `F1_main` | 1 | First hop, content | 6.97% [0.50%, 11.01%] | 30 | 0.00% to 14.86% | 0.99% | 0.197 |
| `F1_main` | 1 | Credential processor | 6.89% [0.48%, 10.95%] | 30 | 0.00% to 14.74% | 0.99% | 0.198 |
| `F1_main` | 1 | Validator | 8.15% [0.54%, 13.27%] | 30 | 0.00% to 17.70% | 1.00% | 0.169 |
| `F1_main` | 1 | Gatekeeper | 6.83% [0.80%, 11.00%] | 30 | 0.00% to 14.48% | 0.99% | 0.198 |
| `F1_main` | 1 | Content server | 9.26% [2.27%, 13.96%] | 30 | 0.49% to 18.03% | 1.11% | 0.299 |
| `F1_main` | 1 | Combined | 7.18% [0.63%, 11.27%] | 30 | 0.00% to 15.17% | 1.00% | 0.215 |
| `F1_off_mixed` | 1 | Passive observer | 10.76% [1.75%, 16.94%] | 30 | 0.00% to 22.16% | 1.41% | 0.283 |
| `F1_off_mixed` | 1 | First hop, credential | 10.79% [2.15%, 17.08%] | 30 | 0.00% to 22.00% | 1.41% | 0.283 |
| `F1_off_mixed` | 1 | First hop, content | 10.79% [1.76%, 17.00%] | 30 | 0.00% to 22.23% | 1.41% | 0.283 |
| `F1_off_mixed` | 1 | Credential processor | 10.80% [1.95%, 17.09%] | 30 | 0.00% to 22.17% | 1.41% | 0.283 |
| `F1_off_mixed` | 1 | Validator | 10.19% [2.10%, 15.95%] | 30 | 0.00% to 20.59% | 1.52% | 0.338 |
| `F1_off_mixed` | 1 | Gatekeeper | 10.92% [2.49%, 17.15%] | 30 | 0.00% to 21.92% | 1.41% | 0.286 |
| `F1_off_mixed` | 1 | Content server | 11.16% [2.39%, 17.37%] | 30 | 0.00% to 22.40% | 1.45% | 0.307 |
| `F1_off_mixed` | 1 | Combined | 10.86% [2.26%, 17.12%] | 30 | 0.00% to 22.00% | 1.41% | 0.286 |
| `F1_off_w0` | 1 | Passive observer | 3.69% [2.96%, 4.52%] | 30 | 2.52% to 4.86% | 1.11% | 0.509 |
| `F1_off_w0` | 1 | First hop, credential | 3.68% [2.99%, 4.43%] | 30 | 2.60% to 4.76% | 1.11% | 0.510 |
| `F1_off_w0` | 1 | First hop, content | 3.68% [2.97%, 4.44%] | 30 | 2.58% to 4.78% | 1.11% | 0.510 |
| `F1_off_w0` | 1 | Credential processor | 3.71% [2.99%, 4.51%] | 30 | 2.57% to 4.85% | 1.11% | 0.510 |
| `F1_off_w0` | 1 | Validator | 4.41% [3.76%, 5.07%] | 30 | 3.42% to 5.39% | 1.19% | 0.529 |
| `F1_off_w0` | 1 | Gatekeeper | 3.62% [2.93%, 4.40%] | 30 | 2.52% to 4.72% | 1.11% | 0.512 |
| `F1_off_w0` | 1 | Content server | 4.94% [4.18%, 5.71%] | 30 | 3.79% to 6.08% | 1.14% | 0.569 |
| `F1_off_w0` | 1 | Combined | 3.82% [3.12%, 4.54%] | 30 | 2.76% to 4.88% | 1.11% | 0.522 |
| `F1_w0_bridge` | 1 | Passive observer | 1.58% [0.81%, 2.40%] | 30 | 0.39% to 2.77% | 0.99% | 0.447 |
| `F1_w0_bridge` | 1 | First hop, credential | 1.58% [0.82%, 2.40%] | 30 | 0.40% to 2.77% | 0.99% | 0.449 |
| `F1_w0_bridge` | 1 | First hop, content | 1.58% [0.83%, 2.46%] | 30 | 0.36% to 2.81% | 0.99% | 0.449 |
| `F1_w0_bridge` | 1 | Credential processor | 1.58% [0.79%, 2.49%] | 30 | 0.31% to 2.86% | 0.99% | 0.447 |
| `F1_w0_bridge` | 1 | Validator | 1.67% [0.82%, 2.58%] | 30 | 0.35% to 2.98% | 0.99% | 0.563 |
| `F1_w0_bridge` | 1 | Gatekeeper | 1.58% [0.80%, 2.46%] | 30 | 0.34% to 2.83% | 0.99% | 0.445 |
| `F1_w0_bridge` | 1 | Content server | 3.62% [2.91%, 4.33%] | 30 | 2.55% to 4.69% | 1.04% | 0.506 |
| `F1_w0_bridge` | 1 | Combined | 1.79% [1.08%, 2.66%] | 30 | 0.61% to 2.98% | 0.99% | 0.515 |
| `F1_ctl_first_relay_content` | 100 | Passive observer | 2.68% [0.10%, 4.16%], unstable | 5 | 0.00% to 5.41% | 0.49% | 0.420 |
| `F1_ctl_first_relay_content` | 100 | First hop, credential | 2.68% [0.12%, 4.16%] | 5 | 0.00% to 5.40% | 0.49% | 0.420 |
| `F1_ctl_first_relay_content` | 100 | First hop, content | 2.68% [0.10%, 4.07%] | 5 | 0.00% to 5.36% | 0.49% | 0.420 |
| `F1_ctl_first_relay_content` | 100 | Credential processor | 2.68% [0.10%, 4.07%] | 5 | 0.00% to 5.36% | 0.49% | 0.420 |
| `F1_ctl_first_relay_content` | 100 | Validator | 2.68% [0.10%, 4.19%], unstable | 5 | 0.00% to 5.44% | 0.49% | 0.327 |
| `F1_ctl_first_relay_content` | 100 | Gatekeeper | 2.81% [0.10%, 4.28%] | 5 | 0.00% to 5.63% | 0.49% | 0.398 |
| `F1_ctl_first_relay_content` | 100 | Content server | 2.88% [0.10%, 4.64%] | 5 | 0.00% to 5.94% | 0.49% | 0.414 |
| `F1_ctl_first_relay_content` | 100 | Combined | 2.72% [0.10%, 4.23%] | 5 | 0.00% to 5.51% | 0.49% | 0.416 |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | 7.37% [2.79%, 12.64%] | 6 | 0.70% to 14.05% | 0.49% | 0.615 |
| `F1_ctl_first_relay_cred` | 100 | First hop, credential | 7.45% [3.00%, 12.96%] | 6 | 0.71% to 14.20% | 0.49% | 0.608 |
| `F1_ctl_first_relay_cred` | 100 | First hop, content | 7.45% [3.00%, 12.74%] | 6 | 0.86% to 14.05% | 0.49% | 0.608 |
| `F1_ctl_first_relay_cred` | 100 | Credential processor | 7.45% [2.97%, 12.74%] | 6 | 0.83% to 14.07% | 0.49% | 0.608 |
| `F1_ctl_first_relay_cred` | 100 | Validator | 7.64% [3.28%, 12.89%] | 6 | 1.12% to 14.15% | 0.50% | 0.573 |
| `F1_ctl_first_relay_cred` | 100 | Gatekeeper | 7.46% [3.27%, 12.71%] | 6 | 1.06% to 13.86% | 0.49% | 0.607 |
| `F1_ctl_first_relay_cred` | 100 | Content server | 9.00% [4.75%, 14.37%] | 6 | 2.49% to 15.52% | 0.66% | 0.621 |
| `F1_ctl_first_relay_cred` | 100 | Combined | 7.62% [3.01%, 12.57%] | 6 | 1.15% to 14.10% | 0.50% | 0.610 |
| `F1_ctl_first_relay_f` | 100 | Passive observer | 2.34% [0.10%, 3.56%], unstable | 5 | 0.01% to 4.68% | 0.49% | 0.429 |
| `F1_ctl_first_relay_f` | 100 | First hop, credential | 2.34% [0.10%, 3.69%] | 5 | 0.00% to 4.77% | 0.49% | 0.430 |
| `F1_ctl_first_relay_f` | 100 | First hop, content | 2.34% [0.12%, 3.69%] | 5 | 0.00% to 4.75% | 0.49% | 0.430 |
| `F1_ctl_first_relay_f` | 100 | Credential processor | 2.34% [0.10%, 3.62%] | 5 | 0.00% to 4.72% | 0.49% | 0.429 |
| `F1_ctl_first_relay_f` | 100 | Validator | 2.74% [0.23%, 4.55%], unstable | 5 | 0.00% to 5.65% | 0.49% | 0.447 |
| `F1_ctl_first_relay_f` | 100 | Gatekeeper | 2.41% [0.31%, 3.62%] | 5 | 0.18% to 4.64% | 0.49% | 0.418 |
| `F1_ctl_first_relay_f` | 100 | Content server | 3.58% [0.48%, 6.02%] | 5 | 0.00% to 7.32% | 0.49% | 0.465 |
| `F1_ctl_first_relay_f` | 100 | Combined | 2.47% [0.15%, 3.78%] | 5 | 0.03% to 4.92% | 0.49% | 0.437 |
| `F1_ctl_no_holds` | 100 | Passive observer | 5.79% [2.01%, 9.49%] | 6 | 0.71% to 10.86% | 0.50% | 0.476 |
| `F1_ctl_no_holds` | 100 | First hop, credential | 5.79% [1.81%, 9.80%] | 6 | 0.37% to 11.21% | 0.50% | 0.476 |
| `F1_ctl_no_holds` | 100 | First hop, content | 5.79% [1.90%, 9.41%] | 6 | 0.70% to 10.88% | 0.50% | 0.476 |
| `F1_ctl_no_holds` | 100 | Credential processor | 5.79% [1.95%, 9.82%] | 6 | 0.45% to 11.13% | 0.50% | 0.476 |
| `F1_ctl_no_holds` | 100 | Validator | 5.79% [1.69%, 9.49%] | 6 | 0.50% to 11.07% | 0.50% | 0.476 |
| `F1_ctl_no_holds` | 100 | Gatekeeper | 5.79% [1.81%, 9.49%] | 6 | 0.58% to 10.99% | 0.50% | 0.448 |
| `F1_ctl_no_holds` | 100 | Content server | 37.51% [32.91%, 45.23%] | 6 | 29.16% to 45.86% | 35.24% | 0.737 |
| `F1_ctl_no_holds` | 100 | Combined | 8.96% [5.49%, 12.45%] | 6 | 4.24% to 13.68% | 3.97% | 0.666 |
| `F1_main` | 100 | Passive observer | 4.64% [0.68%, 8.96%] | 6 | 0.00% to 10.25% | 0.49% | 0.590 |
| `F1_main` | 100 | First hop, credential | 4.64% [0.77%, 8.65%] | 6 | 0.00% to 9.98% | 0.49% | 0.590 |
| `F1_main` | 100 | First hop, content | 4.64% [0.77%, 8.90%] | 6 | 0.00% to 10.15% | 0.49% | 0.590 |
| `F1_main` | 100 | Credential processor | 4.64% [0.75%, 8.69%] | 6 | 0.00% to 10.02% | 0.49% | 0.590 |
| `F1_main` | 100 | Validator | 4.64% [0.75%, 8.96%] | 6 | 0.00% to 10.21% | 0.49% | 0.590 |
| `F1_main` | 100 | Gatekeeper | 4.64% [0.75%, 8.65%] | 6 | 0.00% to 10.00% | 0.49% | 0.590 |
| `F1_main` | 100 | Content server | 5.07% [1.62%, 9.19%] | 6 | 0.00% to 10.20% | 0.54% | 0.334 |
| `F1_main` | 100 | Combined | 4.69% [0.84%, 8.84%] | 6 | 0.00% to 10.11% | 0.49% | 0.580 |
| `F1_off_mixed` | 100 | Passive observer | 13.31% [7.67%, 18.87%] | 6 | 5.72% to 20.89% | 0.70% | 0.756 |
| `F1_off_mixed` | 100 | First hop, credential | 13.28% [7.69%, 18.97%] | 6 | 5.64% to 20.91% | 0.70% | 0.756 |
| `F1_off_mixed` | 100 | First hop, content | 13.28% [7.69%, 18.93%] | 6 | 5.67% to 20.89% | 0.70% | 0.756 |
| `F1_off_mixed` | 100 | Credential processor | 13.29% [7.67%, 19.02%] | 6 | 5.59% to 20.98% | 0.70% | 0.756 |
| `F1_off_mixed` | 100 | Validator | 12.35% [7.09%, 17.31%] | 6 | 5.42% to 19.28% | 0.76% | 0.767 |
| `F1_off_mixed` | 100 | Gatekeeper | 13.34% [7.82%, 18.80%] | 6 | 5.90% to 20.78% | 0.70% | 0.756 |
| `F1_off_mixed` | 100 | Content server | 13.58% [8.17%, 18.70%] | 6 | 6.45% to 20.72% | 0.72% | 0.745 |
| `F1_off_mixed` | 100 | Combined | 13.28% [7.73%, 18.84%] | 6 | 5.75% to 20.81% | 0.70% | 0.755 |
| `F1_off_w0` | 100 | Passive observer | 1.96% [1.34%, 2.61%], unstable | 6 | 1.10% to 2.82% | 0.54% | 0.541 |
| `F1_off_w0` | 100 | First hop, credential | 1.93% [1.33%, 2.59%] | 6 | 1.07% to 2.79% | 0.54% | 0.542 |
| `F1_off_w0` | 100 | First hop, content | 1.93% [1.32%, 2.60%] | 6 | 1.06% to 2.79% | 0.54% | 0.542 |
| `F1_off_w0` | 100 | Credential processor | 1.96% [1.36%, 2.62%] | 6 | 1.10% to 2.82% | 0.54% | 0.540 |
| `F1_off_w0` | 100 | Validator | 2.39% [1.94%, 2.75%], unstable | 6 | 1.84% to 2.93% | 0.59% | 0.519 |
| `F1_off_w0` | 100 | Gatekeeper | 1.91% [1.28%, 2.63%] | 6 | 1.00% to 2.82% | 0.54% | 0.551 |
| `F1_off_w0` | 100 | Content server | 2.79% [2.30%, 3.23%] | 6 | 2.16% to 3.42% | 0.56% | 0.529 |
| `F1_off_w0` | 100 | Combined | 1.99% [1.40%, 2.63%] | 6 | 1.16% to 2.83% | 0.54% | 0.553 |
| `F1_w0_bridge` | 100 | Passive observer | 1.21% [0.36%, 2.27%], unstable | 6 | 0.00% to 2.51% | 0.49% | 0.516 |
| `F1_w0_bridge` | 100 | First hop, credential | 1.21% [0.36%, 2.25%] | 6 | 0.00% to 2.50% | 0.49% | 0.514 |
| `F1_w0_bridge` | 100 | First hop, content | 1.21% [0.36%, 2.24%] | 6 | 0.00% to 2.49% | 0.49% | 0.514 |
| `F1_w0_bridge` | 100 | Credential processor | 1.21% [0.36%, 2.22%] | 6 | 0.00% to 2.48% | 0.49% | 0.515 |
| `F1_w0_bridge` | 100 | Validator | 1.27% [0.41%, 2.20%], unstable | 6 | 0.05% to 2.48% | 0.49% | 0.431 |
| `F1_w0_bridge` | 100 | Gatekeeper | 1.21% [0.35%, 2.22%] | 6 | 0.00% to 2.48% | 0.49% | 0.515 |
| `F1_w0_bridge` | 100 | Content server | 2.46% [2.11%, 2.73%] | 6 | 2.04% to 2.87% | 0.51% | 0.465 |
| `F1_w0_bridge` | 100 | Combined | 1.34% [0.58%, 2.23%] | 6 | 0.22% to 2.45% | 0.49% | 0.553 |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | 5.49% [3.05%, 8.96%] | 6 | 1.23% to 9.76% | 0.25% | 0.648 |
| `F1_ctl_first_relay_cred` | 300 | First hop, credential | 5.49% [3.05%, 8.78%] | 6 | 1.36% to 9.63% | 0.25% | 0.648 |
| `F1_ctl_first_relay_cred` | 300 | First hop, content | 5.49% [3.05%, 8.87%] | 6 | 1.29% to 9.69% | 0.25% | 0.648 |
| `F1_ctl_first_relay_cred` | 300 | Credential processor | 5.49% [3.05%, 8.87%] | 6 | 1.29% to 9.69% | 0.25% | 0.648 |
| `F1_ctl_first_relay_cred` | 300 | Validator | 5.49% [3.05%, 8.96%] | 6 | 1.23% to 9.76% | 0.25% | 0.648 |
| `F1_ctl_first_relay_cred` | 300 | Gatekeeper | 5.49% [3.06%, 8.87%] | 6 | 1.30% to 9.69% | 0.25% | 0.648 |
| `F1_ctl_first_relay_cred` | 300 | Content server | 6.43% [4.17%, 10.74%] | 6 | 1.69% to 11.17% | 0.34% | 0.685 |
| `F1_ctl_first_relay_cred` | 300 | Combined | 5.59% [3.20%, 9.06%] | 6 | 1.36% to 9.81% | 0.25% | 0.650 |
| `F1_ctl_no_holds` | 300 | Passive observer | 3.13% [0.26%, 5.61%] | 6 | 0.00% to 6.99% | 0.25% | 0.643 |
| `F1_ctl_no_holds` | 300 | First hop, credential | 3.13% [0.27%, 5.61%] | 6 | 0.00% to 6.98% | 0.25% | 0.643 |
| `F1_ctl_no_holds` | 300 | First hop, content | 3.13% [0.27%, 5.61%] | 6 | 0.00% to 6.99% | 0.25% | 0.643 |
| `F1_ctl_no_holds` | 300 | Credential processor | 3.13% [0.27%, 5.61%] | 6 | 0.00% to 6.98% | 0.25% | 0.643 |
| `F1_ctl_no_holds` | 300 | Validator | 3.13% [0.27%, 5.61%] | 6 | 0.00% to 6.98% | 0.25% | 0.643 |
| `F1_ctl_no_holds` | 300 | Gatekeeper | 3.13% [0.24%, 5.47%] | 6 | 0.00% to 6.90% | 0.25% | 0.585 |
| `F1_ctl_no_holds` | 300 | Content server | 23.68% [19.33%, 31.24%] | 6 | 15.10% to 32.27% | 21.00% | 0.695 |
| `F1_ctl_no_holds` | 300 | Combined | 5.19% [2.65%, 7.93%] | 6 | 1.38% to 9.00% | 2.33% | 0.760 |
| `F1_main` | 300 | Passive observer | 2.39% [1.18%, 3.66%] | 6 | 0.61% to 4.17% | 0.24% | 0.413 |
| `F1_main` | 300 | First hop, credential | 2.39% [1.18%, 3.67%] | 6 | 0.60% to 4.19% | 0.24% | 0.413 |
| `F1_main` | 300 | First hop, content | 2.39% [1.18%, 3.72%] | 6 | 0.56% to 4.22% | 0.24% | 0.413 |
| `F1_main` | 300 | Credential processor | 2.39% [1.26%, 3.65%] | 6 | 0.67% to 4.11% | 0.24% | 0.413 |
| `F1_main` | 300 | Validator | 2.37% [1.24%, 3.56%] | 6 | 0.70% to 4.04% | 0.25% | 0.424 |
| `F1_main` | 300 | Gatekeeper | 2.39% [1.18%, 3.58%] | 6 | 0.65% to 4.13% | 0.24% | 0.413 |
| `F1_main` | 300 | Content server | 3.51% [2.09%, 5.30%] | 6 | 1.19% to 5.82% | 0.28% | 0.632 |
| `F1_main` | 300 | Combined | 2.50% [1.50%, 3.69%] | 6 | 0.93% to 4.08% | 0.25% | 0.445 |
| `F1_off_mixed` | 300 | Passive observer | 3.89% [2.38%, 4.80%] | 6 | 2.15% to 5.64% | 0.38% | 0.619 |
| `F1_off_mixed` | 300 | First hop, credential | 3.89% [2.41%, 4.78%] | 6 | 2.18% to 5.60% | 0.38% | 0.620 |
| `F1_off_mixed` | 300 | First hop, content | 3.89% [2.36%, 4.78%] | 6 | 2.15% to 5.63% | 0.38% | 0.620 |
| `F1_off_mixed` | 300 | Credential processor | 3.90% [2.31%, 4.87%] | 6 | 2.05% to 5.74% | 0.38% | 0.619 |
| `F1_off_mixed` | 300 | Validator | 3.92% [2.32%, 4.86%] | 6 | 2.09% to 5.75% | 0.42% | 0.607 |
| `F1_off_mixed` | 300 | Gatekeeper | 3.89% [2.30%, 4.75%] | 6 | 2.13% to 5.66% | 0.38% | 0.619 |
| `F1_off_mixed` | 300 | Content server | 4.15% [2.71%, 4.94%] | 6 | 2.54% to 5.76% | 0.40% | 0.605 |
| `F1_off_mixed` | 300 | Combined | 3.91% [2.34%, 4.78%] | 6 | 2.15% to 5.67% | 0.38% | 0.618 |
| `F1_off_w0` | 300 | Passive observer | 1.27% [0.84%, 1.72%] | 6 | 0.64% to 1.90% | 0.28% | 0.517 |
| `F1_off_w0` | 300 | First hop, credential | 1.26% [0.83%, 1.71%] | 6 | 0.62% to 1.89% | 0.28% | 0.519 |
| `F1_off_w0` | 300 | First hop, content | 1.26% [0.82%, 1.69%] | 6 | 0.63% to 1.89% | 0.28% | 0.519 |
| `F1_off_w0` | 300 | Credential processor | 1.27% [0.83%, 1.71%] | 6 | 0.63% to 1.91% | 0.28% | 0.517 |
| `F1_off_w0` | 300 | Validator | 1.47% [1.19%, 1.77%] | 6 | 1.05% to 1.89% | 0.30% | 0.516 |
| `F1_off_w0` | 300 | Gatekeeper | 1.14% [0.64%, 1.66%] | 6 | 0.41% to 1.87% | 0.28% | 0.535 |
| `F1_off_w0` | 300 | Content server | 1.41% [1.11%, 1.71%] | 6 | 0.98% to 1.85% | 0.28% | 0.534 |
| `F1_off_w0` | 300 | Combined | 1.25% [0.83%, 1.68%] | 6 | 0.64% to 1.87% | 0.28% | 0.529 |
| `F1_w0_bridge` | 300 | Passive observer | 0.57% [0.28%, 0.85%], unstable | 6 | 0.16% to 0.98% | 0.24% | 0.338 |
| `F1_w0_bridge` | 300 | First hop, credential | 0.57% [0.26%, 0.86%] | 6 | 0.14% to 1.00% | 0.24% | 0.338 |
| `F1_w0_bridge` | 300 | First hop, content | 0.57% [0.26%, 0.86%] | 6 | 0.14% to 1.00% | 0.24% | 0.338 |
| `F1_w0_bridge` | 300 | Credential processor | 0.57% [0.26%, 0.86%] | 6 | 0.14% to 1.00% | 0.24% | 0.338 |
| `F1_w0_bridge` | 300 | Validator | 0.66% [0.37%, 0.89%], unstable | 6 | 0.28% to 1.03% | 0.24% | 0.416 |
| `F1_w0_bridge` | 300 | Gatekeeper | 0.57% [0.28%, 0.87%] | 6 | 0.15% to 1.00% | 0.24% | 0.339 |
| `F1_w0_bridge` | 300 | Content server | 1.38% [1.22%, 1.56%] | 6 | 1.14% to 1.63% | 0.26% | 0.530 |
| `F1_w0_bridge` | 300 | Combined | 0.65% [0.38%, 0.92%] | 6 | 0.26% to 1.04% | 0.24% | 0.443 |

### Findings from the dry run

- **R = 1 in the mixed population is noisy run to run.** Each run has one real device, which draws its own rate and may have sessions. So a run's records are mostly all right or all wrong. With 30 runs the intervals are several points wide: mechanism on 6.83% [0.51, 10.94], mechanism off 10.76% [1.75, 16.94]. At 100 runs they will still be about 4 to 5 points wide.
- **The label shuffle sits below chance under the hourly batch.** A likely reason, not tested: chance counts the identities with a packet in the record's band. The shuffled pick follows the permuted label of the strongest source, so it is right about 1 in L times, where L is every identity. That is below 1 / (feasible identities) when not every identity is in the band. E1 had no batch.
- **The two content-hold controls at R = 100** have single runs that pass an hour, so their cost is not predictable from the smoke run.


## Addendum: supplementary rows for items 5 and 6, and item 1's reference

This section was appended after the dry run. Items 5 and 6 were worded too broadly. Item 5 uses an absolute 2-point gap. Item 6 covers every cell, including controls that leak by design. The items stand as written and are judged as written.

The full-run tables add two kinds of supplementary rows. They do not replace the judged rows.

- **Item 5, relative boost.** For each cell and R, the best vantage's rate divided by the passive observer's. In E1's main run it was about 1.17: the content server, 5.05% against 4.30% at R = 1. In the dry run, `F1_main` at R = 1 gave 1.36: the content server, 9.26% against 6.83%.
- **Item 6, split.** For each R, the stable rows with an ROC area above 0.60, counted separately for `F1_main` and for the control cells. In the dry run:
  - `F1_main`: 0 of 8 at R = 1, 0 of 8 at R = 100, 1 of 8 at R = 300.
  - Controls: 1 of 32 at R = 1, 9 of 28 at R = 100, 15 of 16 at R = 300.

**Item 1's reference.** The passive observer's R = 1 clause uses `REFERENCE_R1`, 4.21% to 5.18% (C2's passive observer). E1's own interval at R = 1 is 3.86% to 4.74%. Both parts stay judged.
