# Predictions for D4: attacker specification

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

D4 asks how much of the K-record result needs a perfectly specified attacker. The naive observer and the naive K-record attacker are scored with models fitted on fewer model runs, and with models fitted on configurations that differ from the one evaluated.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration, decoys, calibration, evaluation seeds | As `PREDICTIONS_D1.md`, no address layer | The same base |
| Cells | R = 1 (C2's window, 64.9 hours), W0 and W1 | As decided |
| K | 1, 5, 10 | As decided |
| Learning curve | The observer's density fitted on the first n model runs of the full set, n = 1, 3, 10, 30 (`attacks.build_models(..., runs=n)`), and on the full set (93 runs, 300,169 records: `min_samples` 300,000) | As decided |
| Rung 0 | The full set: the model of the evaluated configuration | As decided |
| Rung 1 | Fitted on 91 model runs of the main configuration with every hold's mean × 0.75 or × 1.25: first relay 0.75, second relay 1.25, device credential channel 1.25, device content channels 0.75, C 0.75, V 0.75, fan-out draw 1.25, gatekeeper 0.75, F and I pre-match 0.75, post-match lottery 0.75. The direction of each hold is drawn once from seed 19,200,000 | As decided |
| Rung 2 | The same directions, × 0.5 or × 2 (87 model runs) | As decided |
| Rung 3 | One gamma density fitted by its mean (966 s) and standard deviation (314 s) to the full set's pooled record-after-send times, with no per-hop structure | As decided |
| Model seeds | Learning curve and rung 0 from 1,800,000,000; rung 1 from 1,800,200,000; rung 2 from 1,800,300,000 | Fresh model seeds |
| Runs per cell | 400 | From the dry run |

## Sources of numbers

- **Dry run:** `results/D4_dry_run/`, 40 runs per cell on dry-run seeds, with the full run's code and every model above.

## Arithmetic used throughout

Ranges as `PREDICTIONS_D1.md`. Where the dry interval has zero width with no right decision, the range is 0% to 3 / n, n the dry run's decisions: 0.04% at K = 1, 0.19% at K = 5, 0.39% at K = 10.

## 1. The learning curve (W0)

**Prediction.** K = 1 has no grouping given. Every K > 1 rate is given a grouping of K consecutive records that the attacker is told come from one device (purity 1, stride 1).

| Model | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| n = 1 | 5.1% (4.1% to 6.1%) | 13.9% (12.1% to 15.7%) | 51.5% (47.6% to 55.5%) |
| n = 3 | 5.1% (4.0% to 6.1%) | 13.7% (11.8% to 15.7%) | 52.3% (47.9% to 56.7%) |
| n = 10 | 5.1% (4.1% to 6.2%) | 13.6% (11.2% to 15.9%) | 53.3% (49.0% to 57.6%) |
| n = 30 | 5.2% (4.2% to 6.2%) | 13.9% (11.9% to 15.9%) | 54.1% (49.8% to 58.3%) |
| Full set (rung 0) | 5.2% (4.1% to 6.3%) | 13.7% (11.7% to 15.8%) | 54.0% (49.7% to 58.2%) |

Every n is within 1 point of the full set's rate at K = 1 and K = 5, and within 4 points at K = 10.

**Basis.** The dry run. One model run holds 3,240 records (9,720 record-after-send samples); the density has one dimension with 1-second bins, and the decision uses only where the record time falls in it.

**Fails if** a measured rate lies outside its range, or an n differs from the full set by more than stated.

**Can fail.** Yes.

## 2. The misspecification ladder (W0)

**Prediction.**

| Rung | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| 0: exact | 5.2% (4.1% to 6.3%) | 13.7% (11.7% to 15.8%) | 54.0% (49.7% to 58.2%) |
| 1: × 0.75 or 1.25 | 5.3% (4.1% to 6.4%) | 11.8% (9.8% to 13.7%) | 44.6% (40.2% to 49.0%) |
| 2: × 0.5 or 2 | 4.7% (3.5% to 5.9%) | 6.0% (4.3% to 7.7%) | 16.8% (13.6% to 19.9%) |
| 3: one gamma density | 5.0% (3.9% to 6.0%) | 14.6% (12.6% to 16.7%) | 54.5% (50.0% to 59.0%) |

At K = 10, rung 1 is below rung 0, and rung 2 below rung 1 (intervals apart). At K = 1 every rung is within 1 point of rung 0. Rung 3 is within 2 points of rung 0 at every K.

**Basis.** The dry run. At K = 1 every model gives about the same ranking of the few candidates near a record; summing K calibrated log posteriors multiplies a misplaced density's errors. The gamma density keeps the centre and spread of the exact one, which the sum mostly uses.

**Fails if** a measured rate lies outside its range, or an order stated above does not hold.

**Can fail.** Yes.

## 3. W1

**Prediction.** Under W1 at R = 1 every model's rate is below its chance rate at every K: 0.00% to 0.36% at K = 1, 0.00% to 0.20% at K = 5, and 0.00% to 0.39% at K = 10, against chance of about 1.2% to 3.0%.

**Basis.** The dry run: 0.00% to 0.19% at K = 1, 0.00% to 0.06% at K = 5, 0.00% at K = 10, for every model. Under W1 a few decoy identities capture several times the device's rate and draw the naive sum, as in C4 (0.43% at K = 1).

**Fails if** a measured rate lies outside its range, or is at or above its chance rate.

**Can fail.** Yes. Every W1 row is expected to miss the stability rule at 400 runs except K = 1 under the learning-curve models and rungs 0, 1 and 3 (about 80 to 150 right decisions).
