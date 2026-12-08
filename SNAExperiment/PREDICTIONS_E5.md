# Predictions for E5: attacker specification

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

E5 asks how much of the K-record result needs a perfectly specified attacker, and how fast it falls with one that could be built. The naive observer and the naive K-record attacker are scored with models fitted on fewer model runs, and with models fitted on configurations that differ from the one evaluated.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration, calibration, evaluation seeds, runs per cell | As `PREDICTIONS_E2.md`, no address layer | The same base |
| Cells | R = 1 (64.9-hour window), W0 and W1 | As decided |
| K | 1, 5, 10 | As decided |
| Learning curve | The observer's density fitted on the first n model runs of the full set, n = 1, 3, 10, 30 (`attacks.build_models(..., runs=n)`): 3,213, 9,664, 32,146 and 96,495 records (9,639 to 289,485 record-after-send samples). The full set: 94 runs, 302,434 records, 907,302 samples | As decided |
| Rung 0 | The full set: the model of the evaluated configuration | As decided |
| Rung 1 | Fitted on the main configuration with every hold's mean × 0.75 or × 1.25: first relay 0.75, second relay 1.25, device credential channel 1.25, device content channels 0.75, C 0.75, validator 0.75, fan-out draw 1.25, gatekeeper 0.75, F and I pre-match 0.75, post-match 0.75. The direction of each hold is drawn once from seed 19,200,000. 91 model runs, 301,312 records | As decided |
| Rung 2 | The same directions, × 0.5 or × 2. 87 model runs, 302,753 records | As decided |
| Rung 3 | One gamma density fitted by its mean (961.7 s) and standard deviation (314.5 s) to the full set's pooled record-after-send times, with no per-hop structure | As decided |
| Model seeds | Learning curve and rung 0 from 1,900,000,000; rung 1 from 1,900,200,000; rung 2 from 1,900,300,000 | Fresh model seeds |

## Sources of numbers

- **Dry run:** `results/E5_dry_run/`, 40 runs per cell on dry-run seeds, at commit `641b83f`, with every model above.

## Arithmetic used throughout

Ranges as `PREDICTIONS_E2.md`.

## Cells shared with earlier experiments

Rung 0 (the full set) under W0 at K = 1, 5 and 10 repeats E2 (control). Rung 0 under W1 at K = 1, 5 and 10 repeats E3 (W1, naive observer). Not predicted again.

## 1. The learning curve (W0)

**Prediction.** K = 1 has no grouping given. Every K > 1 rate is given a grouping of K records that you are told come from one device (purity 1, stride 1).

| Model | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| n = 1 | 4.3% (3.6% to 5.1%) | 12.9% (10.7% to 15.0%) | 50.8% (46.4% to 55.2%) |
| n = 3 | 4.4% (3.7% to 5.2%) | 11.7% (9.9% to 13.6%) | 52.1% (47.8% to 56.3%) |
| n = 10 | 4.5% (3.8% to 5.2%) | 11.9% (10.1% to 13.6%) | 53.9% (49.6% to 58.2%) |
| n = 30 | 4.7% (3.9% to 5.4%) | 11.7% (9.9% to 13.5%) | 53.5% (49.1% to 57.8%) |
| Full set (rung 0) | repeats E2 | repeats E2 | repeats E2 |

Every n is within 1.5 points of the full set's rate at K = 1 and K = 5, and within 5 points at K = 10.

**Basis.** The dry run.

**Fails if** a measured rate lies outside its range, or an n differs from the full set by more than stated.

**Can fail.** Yes.

## 2. The misspecification ladder (W0)

**Prediction.**

| Rung | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| 0: exact | repeats E2 | repeats E2 | repeats E2 |
| 1: × 0.75 or 1.25 | 4.5% (3.7% to 5.3%) | 10.5% (8.5% to 12.5%) | 45.4% (40.4% to 50.3%) |
| 2: × 0.5 or 2 | 4.0% (3.0% to 5.0%) | 5.6% (4.3% to 6.9%) | 16.6% (13.1% to 20.1%) |
| 3: one gamma density | 4.6% (3.9% to 5.4%) | 13.2% (11.2% to 15.2%) | 54.4% (49.8% to 58.9%) |

At K = 10, rung 1 is below rung 0 and rung 2 below rung 1, intervals apart. At K = 1 every rung is within 1 point of rung 0. Rung 3 is within 2 points of rung 0 at every K.

**Basis.** The dry run: rung 0 is 4.46%, 12.06% and 53.98%.

**Fails if** a measured rate lies outside its range, or an order stated above does not hold.

**Can fail.** Yes.

## 3. W1

**Prediction.** Under W1 every identity, real or decoy, draws its rate multiplier alike. K = 1 has no grouping given. Every K > 1 rate is given a grouping of K records that you are told come from one device (purity 1, stride 1). Rung 0 repeats E3 (W1, naive observer).

| Model | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| n = 1 | 1.87% (0.17% to 3.6%) | 1.76% (0.00% to 3.8%) | 0.86% (0.00% to 2.2%) |
| n = 3 | 1.86% (0.05% to 3.7%) | 1.76% (0.00% to 3.7%) | 0.86% (0.00% to 2.2%) |
| n = 10 | 1.80% (0.14% to 3.5%) | 1.83% (0.00% to 4.0%) | 0.86% (0.00% to 2.2%) |
| n = 30 | 1.77% (0.16% to 3.4%) | 1.76% (0.00% to 3.8%) | 1.00% (0.00% to 2.5%) |
| Rung 0 | repeats E3 | repeats E3 | repeats E3 |
| Rung 1 | 1.62% (0.09% to 3.2%) | 1.69% (0.00% to 3.5%) | 0.86% (0.00% to 2.2%) |
| Rung 2 | 1.15% (0.01% to 2.3%) | 0.98% (0.00% to 2.1%) | 0.57% (0.00% to 1.55%) |
| Rung 3 | 1.75% (0.17% to 3.3%) | 1.90% (0.00% to 4.1%) | 1.00% (0.00% to 2.5%) |

Whether a rate lies above or below its chance rate is not predicted: chance is 1.22% to 1.42% at K = 1, 1.48% to 2.11% at K = 5 and 1.77% to 2.91% at K = 10, and every range spans it.

**Basis.** The dry run, by the arithmetic above.

**Fails if** a measured rate lies outside its range.

**Can fail.** Yes.

## 4. Cells expected to miss the stability rule

From the dry run's rates, at 400 runs per cell: W1 at K = 10 under rung 2 (about 40 right decisions). Every other W1 row at K = 10 is near the limit (about 60 to 70 right decisions).
