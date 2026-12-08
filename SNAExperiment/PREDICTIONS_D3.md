# Predictions for D3: grouping

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

D3 asks how fast the K-record rate falls as the grouping the attacker is given gets worse: records spaced further apart in time, and groups that hold other identities' records. It also asks whether C6's comparison holds when the records are spaced.

Every K > 1 rate in D3 is given a grouping: the attacker is told that the K records come from one device. Purity is the share of the group's records that are that device's. Stride s means the group is every s-th record of the device.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration, decoys, models, calibration, evaluation seeds | As `PREDICTIONS_D1.md`, W0, no address layer | The same base |
| Attacker | The naive observer and the naive K-record attacker | As decided |
| Stride | s = 1 (consecutive), 2, 5, 10: a device's records in time order are split into s interleaved sequences (every s-th record), each cut into consecutive groups of K. Records stay in time order | As decided |
| Purity | p = 1.0, 0.8, 0.5, at s = 1 and 5. In each group, round((1 − p) K) records, at random positions, are replaced by records drawn at random from 400 records of other identities introduced in the same window (decoys at R = 1). The realized purity is 0.67 at K = 3 and p = 0.8, 0.33 at K = 3 and p = 0.5, and 0.6 at K = 5 and p = 0.5; at the other K it equals p | As decided; the rounding is stated |
| K | 3, 5, 10, 20 at R = 1 | As decided |
| R = 100 | K = 5, s = 1 and 5, p = 1.0 and 0.8, with a 10-hour window | A device has about 6 records in C4's 2-hour window, too few for K = 5 at s = 5 (25 records); 10 hours gives about 30 |
| C6 arm | The credential path and blind-issued one-time certificates (natural variant), W0, R = 1, C6's configuration (`stronger.c6_config`, three validators or issuers split 50/30/20); K = 5 and 10, s = 1 and 5, p = 1.0. One-time certificate models on model seeds from 1,800,400,000 | As decided |
| Runs per cell | 400 | From the dry run |

## Sources of numbers

- **Dry run:** `results/D3_dry_run/`, 40 runs per cell on dry-run seeds, with the full run's code, models and attackers.

## Arithmetic used throughout

Ranges as `PREDICTIONS_D1.md`. Mean spacing between successive records of a group in the dry run: 19 minutes at s = 1, 39 at s = 2, 96 at s = 5, and 186 to 194 at s = 10.

## 1. Stride at purity 1.0 (R = 1)

**Prediction.**

| K | s = 1 | s = 2 | s = 5 | s = 10 |
|---|---|---|---|---|
| 3 | 7.1% (5.7% to 8.5%) | 12.0% (10.1% to 13.9%) | 19.3% (16.6% to 22.0%) | 19.2% (16.8% to 21.6%) |
| 5 | 13.7% (11.7% to 15.7%) | 33.3% (29.7% to 36.8%) | 42.3% (38.1% to 46.4%) | 43.4% (39.5% to 47.3%) |
| 10 | 54.0% (49.6% to 58.3%) | 81.9% (77.5% to 86.2%) | 90.7% (87.7% to 93.6%) | 91.2% (88.3% to 94.1%) |
| 20 | 95.3% (92.2% to 98.4%) | 99.7% (99.1% to 100.0%) | 99.0% to 100.0% | 98.75% to 100.0% |

The K = 5 and K = 10 rates at s = 5 are above their s = 1 rates (intervals apart).

**Basis.** The dry run. Records close in time share candidate packets and posting schedules, so their errors are correlated and each adds less than an independent look. At 96 minutes apart, a record's candidate packets no longer overlap the next record's, and s = 10 adds little over s = 5.

**Fails if** a measured rate lies outside its range, or a K = 5 or K = 10 rate at s = 5 is not above its s = 1 rate.

**Can fail.** Yes. Rows at K = 20 with s = 2, 5 and 10 are expected to miss the stability rule (almost no wrong decisions).

## 2. Purity (R = 1)

**Prediction.**

| K | p = 0.8, s = 1 | p = 0.8, s = 5 | p = 0.5, s = 1 | p = 0.5, s = 5 |
|---|---|---|---|---|
| 3 | 5.5% (4.2% to 6.8%) | 7.3% (5.8% to 8.8%) | 2.8% (1.94% to 3.6%) | 2.5% (1.56% to 3.5%) |
| 5 | 9.4% (7.4% to 11.5%) | 20.8% (17.5% to 24.2%) | 7.9% (5.7% to 10.0%) | 10.2% (7.9% to 12.4%) |
| 10 | 27.5% (22.7% to 32.3%) | 43.6% (37.9% to 49.4%) | 10.9% (7.1% to 14.6%) | 12.0% (7.7% to 16.4%) |
| 20 | 52.4% (44.9% to 59.8%) | 71.9% (64.5% to 79.3%) | 13.9% (8.4% to 19.5%) | 27.5% (19.7% to 35.2%) |

At K = 5 and K = 10, each p = 0.8 rate is below its p = 1.0 rate at the same stride, and each p = 0.5 rate below its p = 0.8 rate (intervals apart), except K = 5 at s = 1, where p = 0.5 lies within p = 0.8.

**Basis.** The dry run. A replaced record adds its own device's evidence, which works against the true device; at p = 0.5 half the group points elsewhere.

**Fails if** a measured rate lies outside its range, or an order stated above does not hold.

**Can fail.** Yes.

## 3. R = 100 (10-hour window, K = 5)

**Prediction.**

| | s = 1 | s = 5 |
|---|---|---|
| p = 1.0 | 7.3% (6.9% to 7.7%) | 30.8% (29.8% to 31.7%) |
| p = 0.8 | 5.3% (4.9% to 5.7%) | 12.9% (12.3% to 13.6%) |

K = 1 (no grouping given) at R = 100 in this window: 2.5% (2.3% to 2.6%).

**Basis.** The dry run.

**Fails if** a measured rate lies outside its range.

**Can fail.** Yes.

## 4. The C6 comparison when records are spaced

**Prediction.**

| Candidate | K = 5, s = 1 | K = 5, s = 5 | K = 10, s = 1 | K = 10, s = 5 |
|---|---|---|---|---|
| Credential path | 13.7% (11.7% to 15.8%) | 42.2% (38.1% to 46.3%) | 53.8% (49.4% to 58.3%) | 90.7% (87.7% to 93.6%) |
| Blind-issued one-time certificates, natural | 30.4% (27.1% to 33.7%) | 53.9% (49.7% to 58.1%) | 81.8% (78.1% to 85.6%) | 95.8% (93.8% to 97.7%) |

The one-time certificates' rate is above the credential path's in all four columns: the C6 order holds at s = 5. The difference narrows from s = 1 to s = 5 at both K.

**Basis.** The dry run. `RESULTS_C6.md` measured consecutive records at R = 1: 29.46% against 13.05% at K = 5 and 81.25% against 51.50% at K = 10 (natural variant against the credential path). Spacing raises both candidates, and the credential path, further from its ceiling, gains more.

**Fails if** a measured rate lies outside its range, the order differs in any column, or the difference at s = 5 is not smaller than at s = 1 for either K.

**Can fail.** Yes. At K = 10 and s = 5 both are near their ceilings, and the one-time certificates' chance is high (46% in the dry run: few addresses are feasible in all ten records).
