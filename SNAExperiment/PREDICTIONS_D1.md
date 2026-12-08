# Predictions for D1: address sharing and churn

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

D1 tests the K-record attacker of C4 (`sna/krecord.py`) when the wire does not show one fixed address per device. Several identities may share an address, as phones on a shared cellular address do, and an identity may change address. The truth stays with the identity. Only the passive observer is scored.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration | C2's main configuration, with C2's D (1,168.2 s) and windows (`stronger.cell_config`) | As C4 |
| Cells | R = 1 with C2's window (64.9 hours, about 200 real records per run); R = 100 with C4's 2-hour window for the control, `addr_share` 5 and `addr_pool` 2 | As decided |
| Decoys | 100 in flight | As C4 |
| Address layer (`sna/sim.py`, `params.py`) | The wire shows an address; truth stays with the identity. `addr_share`: identities per address. For each of an identity's `addr_pool` slots, the identities are placed at random in groups of `addr_share`, each group one address, so a real device shares an address with decoys. Decoys matched (`addr_share_decoy` and `addr_pool_decoy` −1) copy the real devices' structure. Decoys unmatched: a group without a real device is split into single-decoy addresses (`addr_share_decoy` 1), or decoys keep one address (`addr_pool_decoy` 1). An address's packet rate is the sum of its identities' rates | As decided |
| Churn modes | `per_record`: each capture's three packets leave from one address, drawn uniformly from the identity's pool. `sticky`: the identity stays on one address for a geometric number of captures with mean `addr_stay`, then moves to another address of its pool | As decided |
| Settings | Sharing: `addr_share` 1 (control), 2, 5, 20, decoys matched; 5 with decoys unmatched. Churn: `addr_pool` 2 and 3, `per_record`, matched and unmatched; `addr_pool` 3, `sticky`, mean stay 10 captures, matched. Combined: `addr_share` 5 with `addr_pool` 2, matched | As decided |
| Attackers | The naive observer (`attacks.compute`) and the naive K-record attacker, told a grouping of K consecutive records of one device. On the churn settings, also the pair-aware attacker | As decided |
| K | 1, 2, 3, 5, 10, 20 at R = 1; 1 and 5 at R = 100 | As decided |
| Right | The named address belongs to the device's pool. Strict: it is the address the group's records used most (for K = 1, the record's own capture's address) | As decided |
| Chance | A uniform guess among the addresses feasible in every record of the group | As C4, per address |
| User level | Under sharing, the address-level rate divided by `addr_share`. Calculated, not measured | As decided |
| Pair-aware attacker | For each pair of the 20 addresses with the highest naive K-sum, each record is scored by the better of the pair's two addresses; it names the best pair. "Both": both addresses belong to the device. "Either": at least one does | As decided |
| Calibration | Temperature fitted on the K = 1 decisions of one run parity, applied to the other, as C4 | As C4 |
| Models | The observer's density from 93 model runs (300,169 records) on model seeds from 1,800,000,000 | Fresh model seeds |
| Evaluation seeds | The first 8 bytes of SHA-256 of `sna-d-fresh|R=<R>|run=<run id>`, shifted right one bit as the C3 to C6 seeds are | No code has run on them |
| Runs per cell | 400 | From the dry run: every row with a dry rate between 0.25% and 99.5% reaches 50 right and 50 wrong decisions |

## Sources of numbers

- **Dry run:** `results/D1_dry_run/`, 40 runs per cell on dry-run seeds (1,850,000,000 + 1,000 R + run id), with the full run's code, models and attackers.
- **C4:** `RESULTS_C4.md`, W0 at R = 1: 4.67% [4.21%, 5.18%] at K = 1, 13.05% [11.92%, 14.21%] at K = 5, 51.44% [49.54%, 53.42%] at K = 10.

## Arithmetic used throughout

**Ranges.** Each range is the dry run's rate ± 2.58 times the combined standard error of the dry estimate and of a 400-run estimate. Each standard error comes from the dry run's cluster-bootstrap interval (its width / 3.92; a 400-run estimate's is that × √(40 / 400)). Ranges are clipped to 0% and 100%. Where the dry interval has zero width (no right or no wrong decision), the range is 0% to 3 / n, or 1 − 3 / n to 100%, with n the dry run's decisions.

**Below, within, above.** A setting's rate is below the control's when its 95% interval lies wholly below the control's interval, above when wholly above, and within otherwise.

## 1. The control reproduces C4

**Prediction.** C4's K = 1, K = 5 and K = 10 rates (4.67%, 13.05%, 51.44%) each lie inside the control's 95% interval at R = 1.

**Basis.** The control is C4's W0 configuration at R = 1 on fresh evaluation seeds and fresh models, with every D option at its default. The dry run measures 5.17% [4.36%, 5.92%], 13.74% [12.22%, 15.22%] and 53.96% [50.90%, 57.07%]; each holds C4's value. A 400-run interval is about a third as wide as the dry run's, so C4's K = 1 value (0.5 points below the dry point) is near the edge.

**Fails if** any of the three C4 values lies outside the control's interval.

**Can fail.** Yes. If it fails, the full run is not used until the cause is found.

## 2. Rates of the naive attacker in every setting

**Prediction.** Address level, with the user level for sharing. K = 1 has no grouping given. Every K > 1 rate is given a grouping of K consecutive records that the attacker is told come from one device (purity 1, stride 1).

| Setting | Cell | K = 1 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|---|
| Control | R = 1 | 5.2% (4.1% to 6.2%) | 13.7% (11.7% to 15.8%) | 54.0% (49.7% to 58.2%) | 95.3% (92.2% to 98.3%) |
| `addr_share` 2, matched | R = 1 | 6.4% (5.2% to 7.5%) | 12.7% (10.3% to 15.1%) | 28.6% (25.1% to 32.2%) | 62.1% (55.2% to 69.0%) |
| `addr_share` 5, matched | R = 1 | 10.7% (9.3% to 12.0%) | 15.5% (12.9% to 18.2%) | 23.7% (19.4% to 27.9%) | 36.3% (30.3% to 42.3%) |
| `addr_share` 20, matched | R = 1 | 26.2% (24.1% to 28.4%) | 30.7% (27.2% to 34.1%) | 37.0% (31.7% to 42.2%) | 43.7% (35.9% to 51.5%) |
| `addr_share` 5, unmatched | R = 1 | 76.8% (75.1% to 78.5%) | 99.9% (99.7% to 100.0%) | 99.6% to 100.0% | 99.2% to 100.0% |
| `addr_pool` 2, matched | R = 1 | 4.7% (3.6% to 5.7%) | 11.8% (9.5% to 14.1%) | 19.4% (15.6% to 23.2%) | 34.2% (27.7% to 40.7%) |
| `addr_pool` 3, matched | R = 1 | 3.9% (3.1% to 4.8%) | 9.1% (7.0% to 11.1%) | 14.1% (10.9% to 17.3%) | 26.3% (21.8% to 30.8%) |
| `addr_pool` 2, unmatched | R = 1 | 1.44% (0.86% to 2.0%) | 1.65% (0.87% to 2.4%) | 0.64% (0.00% to 1.36%) | 0.79% (0.00% to 2.0%) |
| `addr_pool` 3, unmatched | R = 1 | 0.70% (0.30% to 1.11%) | 0.25% (0.00% to 0.56%) | 0.13% (0.00% to 0.40%) | 0.00% to 0.79% |
| `addr_pool` 3, sticky, stay 10 | R = 1 | 5.2% (4.2% to 6.2%) | 16.3% (14.5% to 18.1%) | 36.4% (31.3% to 41.6%) | 25.3% (18.6% to 31.9%) |
| `addr_share` 5 and `addr_pool` 2 | R = 1 | 9.6% (8.3% to 10.9%) | 14.2% (11.9% to 16.6%) | 19.9% (16.1% to 23.8%) | 29.5% (24.4% to 34.5%) |
| Control | R = 100 | 2.6% (2.2% to 2.9%) | 7.5% (6.3% to 8.8%) | | |
| `addr_share` 5, matched | R = 100 | 5.4% (5.0% to 5.8%) | 9.3% (8.0% to 10.6%) | | |
| `addr_pool` 2, matched | R = 100 | 2.4% (2.1% to 2.7%) | 7.3% (6.0% to 8.6%) | | |

User level, calculated (address level / `addr_share`):

| Setting | Cell | K = 1 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|---|
| `addr_share` 2, matched | R = 1 | 3.2% (2.6% to 3.8%) | 6.3% (5.1% to 7.5%) | 14.3% (12.5% to 16.1%) | 31.1% (27.6% to 34.5%) |
| `addr_share` 5, matched | R = 1 | 2.1% (1.87% to 2.4%) | 3.1% (2.6% to 3.6%) | 4.7% (3.9% to 5.6%) | 7.3% (6.1% to 8.5%) |
| `addr_share` 20, matched | R = 1 | 1.31% (1.20% to 1.42%) | 1.53% (1.36% to 1.71%) | 1.85% (1.59% to 2.1%) | 2.2% (1.79% to 2.6%) |
| `addr_share` 5, unmatched | R = 1 | 15.4% (15.0% to 15.7%) | 20.0% (19.9% to 20.0%) | 19.9% to 20.0% | 19.8% to 20.0% |
| `addr_share` 5 and `addr_pool` 2 | R = 1 | 1.92% (1.65% to 2.2%) | 2.8% (2.4% to 3.3%) | 4.0% (3.2% to 4.8%) | 5.9% (4.9% to 6.9%) |
| `addr_share` 5, matched | R = 100 | 1.08% (1.00% to 1.15%) | 1.86% (1.61% to 2.1%) | | |

**Basis.** The dry run, by the arithmetic above.

**Fails if** a measured rate lies outside its range. A row that misses the stability rule is reported and not judged.

**Can fail.** Yes, every row. Rows expected to miss the stability rule at 400 runs: `addr_share` 5 unmatched at K = 5 to 20 (almost no wrong decisions); `addr_pool` 3 unmatched at K = 3 to 20 and `addr_pool` 2 unmatched at K = 20 (almost no right decisions).

## 3. Churn against the control at K = 5 and K = 10

**Prediction.** With matched decoys, the naive attacker's rate under `addr_pool` 2 and 3 against its `addr_pool` 1 (control) value:

| Setting | K = 5 | K = 10 |
|---|---|---|
| `addr_pool` 2, matched | within or below | below |
| `addr_pool` 3, matched | below | below |

With unmatched decoys, both are below the control and below the matched setting at K = 5 and K = 10, and below chance at K = 1 to 3 (`addr_pool` 2) and K = 1 to 5 (`addr_pool` 3).

**Basis.** Dry run: `addr_pool` 2 at 11.78% and 19.44% against the control's 13.74% and 53.96%; `addr_pool` 3 at 9.06% and 14.07%. Unmatched: 1.65% and 0.64% (`addr_pool` 2), 0.25% and 0.13% (`addr_pool` 3). At K = 1 to 3 they are 1.44%, 1.36% and 1.32% against chance of 1.84%, 1.74% and 1.65% (`addr_pool` 2), and 0.70%, 0.58% and 0.38% against 2.25%, 2.00% and 1.75% (`addr_pool` 3); at K = 5, 0.25% against 1.34% (`addr_pool` 3). Churn splits a device's packets over its addresses, so each of its addresses carries a share of the evidence. Matched decoys split theirs the same way. Unmatched decoys keep their whole rate on one address, which then draws the naive sum.

**Fails if** a cell's category differs from the table, an unmatched rate is not below the matched rate and the control, or an unmatched rate is not below its chance where predicted.

**Can fail.** Yes. `addr_pool` 2 at K = 5 is close to the control and is predicted as one of two categories; it fails only if above.

## 4. Sharing against the control at K = 5 and K = 10

**Prediction.** Address level against the control (matched decoys):

| Setting | K = 5 | K = 10 |
|---|---|---|
| `addr_share` 5 | within or above | below |
| `addr_share` 20 | above | below |

The calculated user level is below the control's rate at K = 5 and K = 10 for `addr_share` 5 and 20.

**Basis.** Dry run: `addr_share` 5 at 15.52% and 23.66%, `addr_share` 20 at 30.65% and 36.96%, against 13.74% and 53.96%. Sharing raises the address-level chance (4.8% and 17.0% at K = 1) because there are fewer addresses, and lowers the gain from K, because the decoys behind the device's address add timing evidence that does not follow the device's records. The user level divides by 5 and 20.

**Fails if** a cell's category differs from the table, or a user-level value is not below the control's rate.

**Can fail.** Yes. `addr_share` 5 at K = 5 is close to the control and is predicted as one of two categories; it fails only if below.

## 5. Unmatched decoys under sharing

**Prediction.** With `addr_share` 5 and unmatched decoys, the address-level rate at K = 1 is 75.1% to 78.5%, at least 60 points above the matched setting's.

**Basis.** Dry run: 76.83% against 10.68%. The device's address holds five identities and every decoy-only address one, so the device's address sends five times the packets of any other and draws the naive sum.

**Fails if** the rate lies outside the range, or the difference is below 60 points.

**Can fail.** Yes.

## 6. The pair-aware attacker

**Prediction.** The pair-aware attacker does not recover. In every churn setting (`addr_pool` 2 and 3 matched and unmatched, sticky, and `addr_share` 5 with `addr_pool` 2), its "both" rate is below the naive K-record attacker's rate at K = 2 to 10. Its "either" rate is within 10 points of the naive rate at K = 2 to 5.

**Basis.** Dry run: "both" at 0.00% to 1.28% for K = 2 to 10 in every churn setting, against naive rates of 0.13% to 36.45%; at K = 20 it reaches 11.05% (`addr_pool` 2) and 5.79% (`addr_pool` 3), still below the naive 34.21% and 26.32%. Taking the better of two addresses per record lets a pair of decoy addresses, each strong on different records, outscore the device's pair.

**Fails if** a "both" rate at K = 2 to 10 is at or above the naive rate, or an "either" rate at K = 2 to 5 differs from the naive rate by more than 10 points.

**Can fail.** Yes. Where both rates are near zero (unmatched settings), equality counts as a failure only for a stable row.
