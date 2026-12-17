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
