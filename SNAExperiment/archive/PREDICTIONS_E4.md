# Predictions for E4: grouping

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

E4 asks how fast the K-record rate falls as the grouping the attacker is given gets worse: records spaced further apart in time, and groups that hold other identities' records.

Every K > 1 rate in E4 is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's. Stride s means the group is every s-th record of the device.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration, models, calibration, evaluation seeds, runs per cell | As `PREDICTIONS_E2.md`, W0, no address layer | The same base |
| Attacker | The naive observer and the naive K-record attacker | As decided |
| K | 3, 5, 10, 20 at R = 1 | As decided |
| Stride | s = 1, 2, 5, 10: a device's records in time order are split into s interleaved sequences (every s-th record), each cut into consecutive groups of K. Records stay in time order | As decided |
| Purity | p = 1.0, 0.8, 0.5, at s = 1 and 5. In each group, round((1 − p) K) records, at random positions, are replaced by records drawn at random from 400 records of other identities introduced in the same window (decoys at R = 1). Purity rounds to whole records: the actual purity is 0.67 at K = 3 and p = 0.8, 0.33 at K = 3 and p = 0.5, and 0.6 at K = 5 and p = 0.5; at the other K it equals p | As decided |
| R = 100 | K = 5, s = 1 and 5, p = 1.0 and 0.8, with a 10-hour window | In 2 hours a device has about 6 records |
| Other vantages | Not added. The K-record attacker (`sna/krecord.py`) sums, per record, a score for every address, and only the observer's pass produces those scores (`devscore.Collector` on the observer hook of `attacks.compute`). The content channel server's and the validator's tables hold one decision per record, not a score per address, so scoring them would need new machinery | As decided |

## Sources of numbers

- **Dry run:** `results/E4_dry_run/`, 40 runs per cell on dry-run seeds, at commit `bf9085a`.

## Arithmetic used throughout

Ranges as `PREDICTIONS_E2.md`. Mean spacing between successive records of a group in the dry run: 19 to 20 minutes at s = 1, 39 at s = 2, 96 to 98 at s = 5, and 185 to 195 at s = 10.

## Cells shared with E2

At R = 1, s = 1 and p = 1.0, every K, and K = 1: repeats E2, control. Not predicted again.

## 1. Stride at purity 1.0 (R = 1)

**Prediction.**

| K | s = 1 | s = 2 | s = 5 | s = 10 |
|---|---|---|---|---|
| 3 | repeats E2 | 11.8% (10.1% to 13.5%) | 19.4% (17.1% to 21.6%) | 18.3% (16.0% to 20.6%) |
| 5 | repeats E2 | 32.6% (29.2% to 35.9%) | 41.9% (38.2% to 45.5%) | 42.6% (37.9% to 47.3%) |
| 10 | repeats E2 | 85.5% (81.7% to 89.3%) | 88.5% (84.5% to 92.6%) | 87.3% (83.6% to 91.1%) |
| 20 | repeats E2 | 99.2% to 100.0% | 99.0% to 100.0% | 98.8% to 100.0% |

At K = 5 and K = 10, the s = 5 rate is above the s = 1 rate (E2's control), intervals apart.

**Basis.** The dry run.

**Fails if** a measured rate lies outside its range, or a K = 5 or K = 10 rate at s = 5 is not above the s = 1 rate.

**Can fail.** Yes.

## 2. Purity (R = 1)

**Prediction.**

| K | p = 0.8, s = 1 | p = 0.8, s = 5 | p = 0.5, s = 1 | p = 0.5, s = 5 |
|---|---|---|---|---|
| 3 | 4.8% (3.9% to 5.7%) | 7.2% (5.8% to 8.7%) | 2.8% (1.89% to 3.8%) | 2.3% (1.57% to 3.0%) |
| 5 | 10.4% (7.8% to 13.0%) | 19.7% (16.8% to 22.6%) | 6.8% (4.4% to 9.1%) | 9.0% (6.6% to 11.4%) |
| 10 | 26.0% (21.4% to 30.5%) | 46.5% (41.4% to 51.7%) | 9.8% (6.8% to 12.7%) | 12.6% (8.1% to 17.1%) |
| 20 | 47.4% (41.5% to 53.2%) | 76.5% (67.7% to 85.4%) | 14.0% (8.7% to 19.3%) | 25.7% (17.6% to 33.9%) |

At K = 10, each p = 0.8 rate is below its p = 1.0 rate at the same stride, and each p = 0.5 rate below its p = 0.8 rate, intervals apart. At K = 5 the same holds at s = 5; at s = 1, p = 0.8 lies within or below p = 1.0, and p = 0.5 within or below p = 0.8.

**Basis.** The dry run.

**Fails if** a measured rate lies outside its range, or an order stated above does not hold.

**Can fail.** Yes.

## 3. R = 100 (10-hour window, K = 5)

**Prediction.**

| | s = 1 | s = 5 |
|---|---|---|
| p = 1.0 | 7.3% (6.8% to 7.7%) | 31.2% (29.9% to 32.4%) |
| p = 0.8 | 5.5% (5.2% to 5.9%) | 13.5% (12.7% to 14.3%) |

K = 1 (no grouping given) at R = 100 in this window: 2.5% (2.4% to 2.7%).

**Basis.** The dry run.

**Fails if** a measured rate lies outside its range.

**Can fail.** Yes.

## 4. Cells expected to miss the stability rule

From the dry run's rates, at 400 runs per cell: K = 20 at s = 2, 5 and 10 (no wrong decisions in the dry run).
