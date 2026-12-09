# Predictions for E2: address sharing and churn

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

E2 asks whether address sharing or address churn stops the K-record attacker from finding the device's address, and whether it matters that decoys copy the address structure. The wire shows an address; the truth stays with the identity. Only the passive observer is scored.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration | The main configuration: 20 Registry Nodes, one validator, three active gatekeepers, the holds of the hold-timing table, D = 1,168.2 s | The main configuration |
| Cells | R = 1: one real device, 100 decoys in flight, a 64.9-hour window holding about 200 real records per run. R = 100 (2-hour window) for the control, `addr_share` 5 and `addr_pool` 2 | As decided |
| Address layer | The wire shows an address; truth stays with the identity. `addr_share`: identities per address, placed at random in groups, so a real device shares an address with decoys. `addr_pool`: addresses per identity; each capture's three packets leave from one of them, drawn per capture (`per_record`) or kept for a geometric stay with mean `addr_stay` captures (`sticky`). Matched decoys copy the structure. Unmatched: a group without a real device is split into single-decoy addresses (`addr_share_decoy` 1), or decoys keep one address (`addr_pool_decoy` 1). An address's packet rate is the sum of its identities' rates | As decided |
| Settings | Sharing: `addr_share` 1 (control), 2, 5, 20, matched; 5 unmatched. Churn: `addr_pool` 2 and 3, `per_record`, matched and unmatched; `addr_pool` 3, sticky, mean stay 10 captures, matched. Combined: `addr_share` 5 with `addr_pool` 2, matched | As decided |
| Attackers | The naive observer, and the naive K-record attacker given a grouping of K consecutive records of one device. On the churn settings, also the pair-aware attacker: for each pair of the 20 addresses with the highest naive K-sum, each record is scored by the better of the pair's two addresses, and the best pair is named | As decided |
| K | 1, 2, 3, 5, 10, 20 at R = 1; 1 and 5 at R = 100 | As decided |
| Rates | Rate: the named address belongs to the device's addresses (address level). Strict: it is the address the group's records used most (for K = 1, the record's own capture's address). Chance: a uniform guess among the addresses feasible in every record of the group. User level: the address-level rate divided by `addr_share`, which assumes a uniform guess among the users on the named address. Pair-aware: "both" when both named addresses are the device's, "either" when at least one is, each with its own chance | As decided |
| Calibration | The posterior's temperature is fitted on the K = 1 decisions of the runs of one parity and applied to the other | |
| Models | The observer's density from 94 model runs (302,434 records, 907,302 record-after-send samples) on model seeds from 1,900,000,000 | Fresh model seeds |
| Evaluation seeds | The first 8 bytes of SHA-256 of `sna-e-eval|R=<R>|run=<run id>`, shifted right one bit | No earlier run used this string |
| Runs per cell | 400 | As decided |

## Sources of numbers

- **Dry run:** `results/E2_dry_run/`, 40 runs per cell on dry-run seeds (1,950,000,000 + 1,000 R + run id), at commit `641b83f`, with the full run's models and attackers.

## Arithmetic used throughout

**Ranges.** Each range is the dry run's rate ± 2.58 times the combined standard error of the dry estimate and of a 400-run estimate. Each standard error comes from the dry run's cluster-bootstrap interval: its width / 3.92 for the dry run, and that × √(40 / 400) for the full run. Ranges are clipped to 0% and 100%. Where the dry run had no right decision (or no wrong one), the range is 0% to 3 / n (or 1 − 3 / n to 100%), with n the dry run's decisions.

**Below, within, above.** A setting's rate is below the control's when its 95% interval lies wholly below the control's interval, above when wholly above, and within otherwise.

## 1. Regression guard

**Prediction.** With every option at its default, the simulator gives the same run, bit for bit, as before the options existed (`tests/test_e.py`). The control's K-record rates at R = 1 have 95% intervals that overlap these reference intervals: K = 1 4.67% [4.21%, 5.18%]; K = 5 13.05% [11.92%, 14.21%]; K = 10 51.44% [49.54%, 53.42%].

**Basis.** The control is the main configuration at R = 1 with every address option at its default. The dry run's intervals overlap all three: 4.46% [3.97%, 4.95%], 12.06% [10.78%, 13.39%], 53.98% [50.91%, 56.96%].

**Fails if** the bit-for-bit test fails, or any of the three intervals does not overlap its reference.

**Can fail.** Yes. If it fails, the run's numbers are not used until the cause is found.

## 2. The naive attacker's rates

**Prediction.** Address-level rate. K = 1 has no grouping given. Every K > 1 rate is given a grouping of K records that you are told come from one device (purity 1, stride 1).

| Setting | Cell | K = 1 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|---|
| Control | R = 1 | 4.5% (3.8% to 5.1%) | 12.1% (10.3% to 13.9%) | 54.0% (49.8% to 58.2%) | 97.4% (95.2% to 99.6%) |
| `addr_share` 2, matched | R = 1 | 6.1% (5.0% to 7.1%) | 12.2% (10.2% to 14.3%) | 27.1% (22.8% to 31.5%) | 65.1% (59.0% to 71.2%) |
| `addr_share` 5, matched | R = 1 | 10.0% (8.6% to 11.3%) | 16.8% (14.0% to 19.6%) | 22.9% (19.2% to 26.6%) | 37.8% (31.6% to 44.1%) |
| `addr_share` 20, matched | R = 1 | 24.8% (22.8% to 26.8%) | 28.9% (25.5% to 32.2%) | 35.2% (29.8% to 40.6%) | 41.8% (35.0% to 48.6%) |
| `addr_share` 5, unmatched | R = 1 | 76.9% (75.2% to 78.6%) | 99.8% (99.5% to 100.0%) | 99.6% to 100.0% | 99.2% to 100.0% |
| `addr_pool` 2, matched | R = 1 | 4.3% (3.3% to 5.3%) | 11.4% (9.1% to 13.6%) | 17.9% (13.4% to 22.4%) | 36.8% (30.7% to 42.9%) |
| `addr_pool` 3, matched | R = 1 | 4.0% (3.1% to 4.9%) | 9.5% (6.8% to 12.3%) | 12.7% (9.3% to 16.2%) | 25.4% (19.7% to 31.1%) |
| `addr_pool` 2, unmatched | R = 1 | 1.02% (0.64% to 1.39%) | 1.40% (0.56% to 2.2%) | 1.03% (0.13% to 1.93%) | 0.00% to 0.79% |
| `addr_pool` 3, unmatched | R = 1 | 0.60% (0.27% to 0.94%) | 0.38% (0.00% to 0.86%) | 0.26% (0.00% to 0.70%) | 0.00% to 0.79% |
| `addr_pool` 3, sticky, stay 10 | R = 1 | 4.3% (3.5% to 5.1%) | 15.5% (13.4% to 17.5%) | 35.3% (31.3% to 39.4%) | 23.8% (18.7% to 28.9%) |
| `addr_share` 5 and `addr_pool` 2 | R = 1 | 9.2% (7.9% to 10.5%) | 14.5% (12.0% to 17.0%) | 20.1% (16.3% to 23.8%) | 29.4% (23.5% to 35.3%) |
| Control | R = 100 | 2.4% (2.1% to 2.8%) | 7.8% (6.3% to 9.3%) | | |
| `addr_share` 5, matched | R = 100 | 5.1% (4.7% to 5.5%) | 8.7% (7.5% to 9.8%) | | |
| `addr_pool` 2, matched | R = 100 | 2.2% (1.86% to 2.5%) | 7.0% (5.7% to 8.2%) | | |

K = 2 and 3 at R = 1:

| Setting | K = 2 | K = 3 |
|---|---|---|
| Control | 4.9% (4.2% to 5.7%) | 6.8% (5.7% to 7.9%) |
| `addr_share` 2 | 6.4% (5.3% to 7.5%) | 8.2% (6.8% to 9.7%) |
| `addr_share` 5 | 11.5% (10.2% to 12.8%) | 12.6% (10.8% to 14.3%) |
| `addr_share` 20 | 25.6% (23.1% to 28.0%) | 27.0% (24.4% to 29.6%) |
| `addr_share` 5, unmatched | 90.7% (89.4% to 92.0%) | 97.3% (96.4% to 98.2%) |
| `addr_pool` 2 | 5.3% (4.1% to 6.6%) | 6.7% (5.4% to 8.0%) |
| `addr_pool` 3 | 4.6% (3.6% to 5.6%) | 7.1% (5.6% to 8.5%) |
| `addr_pool` 2, unmatched | 0.86% (0.45% to 1.26%) | 1.02% (0.49% to 1.56%) |
| `addr_pool` 3, unmatched | 0.43% (0.16% to 0.70%) | 0.64% (0.24% to 1.04%) |
| Sticky | 5.3% (4.3% to 6.4%) | 7.6% (6.3% to 8.9%) |
| `addr_share` 5 and `addr_pool` 2 | 9.9% (8.5% to 11.4%) | 12.1% (10.2% to 14.0%) |

Strict rate where it differs from the address-level rate by more than 0.5 points in the dry run (R = 1):

| Setting | K = 1 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|
| `addr_pool` 3 | 3.3% (2.5% to 4.1%) | 9.1% (6.7% to 11.6%) | 12.5% (8.9% to 16.1%) | 24.3% (18.5% to 30.2%) |
| `addr_share` 5 and `addr_pool` 2 | 6.6% (5.6% to 7.6%) | 11.6% (9.0% to 14.2%) | 16.2% (12.8% to 19.6%) | 21.2% (15.4% to 26.9%) |
| `addr_pool` 2 | 3.9% (3.0% to 4.8%) | 11.0% (8.7% to 13.3%) | 17.5% (13.2% to 21.8%) | 34.4% (28.7% to 40.1%) |

User level (address level / `addr_share`; it assumes a uniform guess among the users on the named address):

| Setting | Cell | K = 1 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|---|
| `addr_share` 2 | R = 1 | 3.0% (2.5% to 3.5%) | 6.1% (5.1% to 7.2%) | 13.6% (11.4% to 15.7%) | 32.5% (29.5% to 35.6%) |
| `addr_share` 5 | R = 1 | 1.99% (1.72% to 2.3%) | 3.4% (2.8% to 3.9%) | 4.6% (3.8% to 5.3%) | 7.6% (6.3% to 8.8%) |
| `addr_share` 20 | R = 1 | 1.24% (1.14% to 1.34%) | 1.44% (1.28% to 1.61%) | 1.76% (1.49% to 2.0%) | 2.1% (1.75% to 2.4%) |
| `addr_share` 5, unmatched | R = 1 | 15.4% (15.0% to 15.7%) | 20.0% (19.9% to 20.0%) | 19.9% to 20.0% | 19.8% to 20.0% |
| `addr_share` 5 and `addr_pool` 2 | R = 1 | 1.84% (1.58% to 2.1%) | 2.9% (2.4% to 3.4%) | 4.0% (3.3% to 4.8%) | 5.9% (4.7% to 7.1%) |
| `addr_share` 5 | R = 100 | 1.01% (0.94% to 1.09%) | 1.74% (1.51% to 1.97%) | | |

**Basis.** The dry run, by the arithmetic above.

**Fails if** a measured rate lies outside its range. A row that misses the stability rule is reported and not judged.

**Can fail.** Yes, every row.

## 3. Churn against the control at K = 5 and K = 10 (R = 1)

**Prediction.**

| Setting | K = 5 | K = 10 |
|---|---|---|
| `addr_pool` 2, matched | within or below | below |
| `addr_pool` 3, matched | below | below |
| `addr_pool` 3, sticky | above | below |
| `addr_pool` 2, unmatched | below | below |
| `addr_pool` 3, unmatched | below | below |

Each unmatched setting is also below its matched setting at K = 5 and K = 10, and below its own chance rate at K = 1 to 3.

**Basis.** Dry run: control 12.06% and 53.98%; `addr_pool` 2 11.4% and 17.9%; `addr_pool` 3 9.5% and 12.7%; sticky 15.5% and 35.3%; unmatched 1.40% and 1.03% (`addr_pool` 2), 0.38% and 0.26% (`addr_pool` 3). At K = 1 to 3 the unmatched rates are 1.02%, 0.86% and 1.02% against chance of 1.84%, 1.75% and 1.65% (`addr_pool` 2), and 0.60%, 0.43% and 0.64% against 2.24%, 2.00% and 1.76% (`addr_pool` 3).

**Fails if** a cell's category differs from the table, an unmatched rate is not below its matched rate, or an unmatched rate at K = 1 to 3 is not below its chance rate.

**Can fail.** Yes. `addr_pool` 2 at K = 5 is close to the control and is predicted as one of two categories; it fails only if above.

## 4. Sharing against the control at K = 5 and K = 10 (R = 1)

**Prediction.** Address level:

| Setting | K = 5 | K = 10 |
|---|---|---|
| `addr_share` 2 | within | below |
| `addr_share` 5 | above | below |
| `addr_share` 20 | above | below |
| `addr_share` 5 and `addr_pool` 2 | within or above | below |

The user level is below the control's rate at K = 5 and K = 10 for `addr_share` 5 and 20, and for `addr_share` 5 with `addr_pool` 2.

**Basis.** Dry run: control 12.06% and 53.98%; `addr_share` 2 12.2% and 27.1%; `addr_share` 5 16.8% and 22.9%; `addr_share` 20 28.9% and 35.2%; combined 14.5% and 20.1%. The user level divides by 5 or 20.

**Fails if** a cell's category differs from the table, or a user-level value named above is not below the control's rate.

**Can fail.** Yes. The combined setting at K = 5 is predicted as one of two categories; it fails only if below.

## 5. Unmatched decoys under sharing

**Prediction.** With `addr_share` 5 and unmatched decoys, the address-level rate at K = 1 is 75.2% to 78.6%, at least 60 points above the matched setting's.

**Basis.** Dry run: 76.9% against 10.0%.

**Fails if** the rate lies outside its range, or the difference is below 60 points.

**Can fail.** Yes.

## 6. The pair-aware attacker (churn settings, R = 1, K = 2 to 20)

**Prediction.**

- **Both.** In every churn setting (`addr_pool` 2 and 3, matched and unmatched; sticky; `addr_share` 5 with `addr_pool` 2), the "both" rate is below the naive K-record attacker's rate at K = 2, 3, 5 and 10. At K = 20 it is below the naive rate in every setting where the naive rate is stable.
- **Either.** The "either" rate is within 10 points of the naive rate at K = 2, 3 and 5 in every churn setting.
- **Did not recover**, in this scope: at K = 2 to 10, no churn setting's "both" rate reaches the naive rate.

| Setting | Both, K = 10 | Either, K = 10 | Both, K = 20 | Either, K = 20 |
|---|---|---|---|---|
| `addr_pool` 2 | 0.77% (0.00% to 1.56%) | 23.5% (19.0% to 28.0%) | 9.3% (4.5% to 14.0%) | 51.6% (43.8% to 59.4%) |
| `addr_pool` 3 | 0.64% (0.00% to 1.42%) | 22.5% (17.7% to 27.3%) | 6.3% (2.7% to 10.0%) | 42.1% (34.8% to 49.3%) |
| Sticky | 0.00% to 0.39% | 24.6% (19.5% to 29.6%) | 0.00% to 0.79% | 33.6% (26.9% to 40.3%) |
| `addr_share` 5 and `addr_pool` 2 | 0.64% (0.00% to 1.36%) | 24.9% (21.1% to 28.8%) | 3.2% (0.91% to 5.4%) | 35.7% (29.0% to 42.4%) |

**Basis.** Dry run: "both" is 0.00% to 0.77% at K = 2 to 10 in every churn setting, against naive rates of 0.26% to 35.3%.

**Fails if** a "both" rate is at or above the naive rate where predicted below (when both rows are stable), an "either" rate at K = 2 to 5 differs from the naive rate by more than 10 points, or a K = 10 or K = 20 rate in the table lies outside its range.

**Can fail.** Yes.

## 7. Cells expected to miss the stability rule

At 400 runs per cell, these cells are expected to have fewer than 50 right or 50 wrong decisions, from the dry run's rates; they are reported as unstable:

- `addr_share` 5, unmatched, at K = 5, 10 and 20 (almost no wrong decisions).
- `addr_pool` 3, unmatched, at K = 10 and 20, and `addr_pool` 2, unmatched, at K = 20 (almost no right decisions). `addr_pool` 3, unmatched, at K = 5 is near the limit.
- The pair-aware "both" rate at K = 2 to 10 in every churn setting, and at K = 20 in the sticky and unmatched settings.
- The volume-only attacker on `addr_share` 5, unmatched, at K = 5 and 10 (no wrong decisions).

## 8. The volume-only attacker (R = 1)

**Prediction.** For each record the volume-only attacker takes the naive observer's candidate addresses and scores each by its first-hop packet count in the naive observer's windows, with no timing likelihood. Ties go to the lowest tied label, which carries the run's tie order. For K > 1 it sums the counts over the group's records. K = 1 has no grouping given. Every K > 1 rate is given a grouping of K records that you are told come from one device (purity 1, stride 1). Rates at the address level. Lead: the volume-only rate minus the naive rate on the same records and groups, in points.

| Setting | K | Rate | Strict | Chance | Lead over naive |
|---|---|---|---|---|---|
| Control | 1 | 3.4% (2.3% to 4.4%) | 3.4% (2.4% to 4.4%) | 1.11% | −1.07 (−2.1 to −0.1) |
| Control | 5 | 3.9% (2.8% to 5.0%) | 3.9% (2.8% to 5.1%) | 1.43% | −8.12 (−10.0 to −6.3) |
| Control | 10 | 7.8% (4.9% to 10.8%) | 7.8% (4.9% to 10.8%) | 1.97% | −46.14 (−50.7 to −41.6) |
| `addr_share` 5, matched | 1 | 8.9% (7.4% to 10.4%) | 8.9% (7.5% to 10.4%) | 4.79% | −1.04 (−2.3 to +0.2) |
| `addr_share` 5, matched | 5 | 11.0% (8.8% to 13.2%) | 11.0% (8.8% to 13.2%) | 4.83% | −5.84 (−8.2 to −3.5) |
| `addr_share` 5, matched | 10 | 12.0% (9.1% to 14.8%) | 12.0% (9.1% to 14.8%) | 4.88% | −10.93 (−14.6 to −7.3) |
| `addr_share` 5, unmatched | 1 | 93.6% (92.6% to 94.6%) | 93.6% (92.7% to 94.6%) | 1.15% | +16.74 (+15.3 to +18.1) |
| `addr_share` 5, unmatched | 5 | 99.8% to 100.0% | 99.8% to 100.0% | 1.49% | +0.19 (−0.1 to +0.5) |
| `addr_share` 5, unmatched | 10 | 99.6% to 100.0% | 99.6% to 100.0% | 2.06% | +0.00 (+0.0 to +0.0) |

**Basis.** The dry run, by the arithmetic above. The naive rates on the same records are 4.46%, 12.06% and 53.98% (control), 9.96%, 16.81% and 22.88% (matched) and 76.90%, 99.81% and 100.00% (unmatched).

**Rule for RESULTS.** RESULTS may say "a volume-only attacker names the device's address as often as the naive observer" only if, on `addr_share` 5 unmatched, the volume-only rate is at or above the naive rate minus 5 points at K = 1 and at K = 5. RESULTS does not say that volume is the cause: the volume-only count includes the packets of the record's own capture, so it is partly a timing proxy (control, K = 1: 3.4% against chance of 1.11%). Otherwise RESULTS says "cause not examined".

**Fails if** a measured rate or lead lies outside its range.

**Can fail.** Yes.
