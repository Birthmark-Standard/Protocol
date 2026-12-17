# Results for E2

E2 tests the K-record attacker against an address layer: identities share addresses (`addr_share`) or move between addresses (`addr_pool`), with decoys that copy the structure (matched) or do not (unmatched). It uses the main configuration at R = 1 (and R = 100 for the control, `addr_share` 5 and `addr_pool` 2), the evaluation seed set and 400 runs per cell. It ran at commit `e181ccd` on 4 worker processes (Linux, Python 3.11.18, numpy 2.4.6, scipy 1.17.1) in 33.4 minutes. The tables are in `results/E2/`, the comparison with `PREDICTIONS_E2.md` in `results/E2/COMPARISON.md`. The causes below come from `examine_e.py`; its output is `results/examine_e.txt`.

Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable. Rates are at the address level unless a row says user level.

Of the 8 items, 5 held and 3 failed.

## Misses

1. **`addr_share` 5, unmatched (item 2).** K = 3: 95.99% [94.67%, 97.02%] against 96.4% to 98.2%. K = 5: 98.36% [97.09%, 99.45%] against 99.5% to 100.0%. K = 10: 98.99% [98.24%, 99.64%] against 99.6% to 100.0%. User level: 19.67% (K = 5) and 19.80% (K = 10) against 19.9% to 20.0%.
2. **`addr_pool` 2, unmatched, K = 20 (item 2).** 1.47% [1.08%, 1.83%] against 0.00% to 0.79%.
3. **Cells expected to be unstable (item 7).** Nine came out stable: `addr_share` 5 unmatched at K = 5 and 10, naive (260 and 79 wrong) and volume-only (278 and 129 wrong); `addr_pool` 2 unmatched at K = 20 (56 right); `addr_share` 5 with `addr_pool` 2, "both", at K = 2, 3, 5 and 10 (161, 113, 80 and 86 right).
4. **The volume-only attacker, `addr_share` 5 unmatched (item 8).** K = 1: 92.56% [91.29%, 93.62%] against 92.6% to 94.6% (strict 92.7% to 94.6%). K = 5: 98.24% against 99.8% to 100.0%; lead −0.11 [−0.29, +0.03] against −0.1 to +0.5. K = 10: 98.35% against 99.6% to 100.0%; lead −0.64 [−1.20, −0.20] against +0.0 to +0.0.

## Causes of the misses

1. **`addr_share` 5, unmatched: the device alone on its address (misses 1, 3 and 4).** The code builds the groups that share an address by placing the 101 identities (1 device, 100 decoys) in a random order and cutting the order into groups of 5. That leaves one group of 1. When the device lands in it, the device has its own address, as every unmatched decoy does. This happens with probability 1/101 per run. The README's description, "a real device shares an address with decoys", does not hold in those runs.
   - Runs 37, 145, 176, 182, 196, 333 and 389 of the 400 have the device alone (expected 3.96; at least 7 has probability 0.107). The dry run's 40 runs had none (probability 0.67).
   - In those 7 runs the naive observer names the device's address in 5.12% (K = 1) to 43.17% (K = 10) of decisions, and the volume-only attacker in 3.53% to 7.19%.
   - Without them, every miss of this setting lies in its range: naive 77.78% (K = 1), 97.62% (K = 3), 99.90% (K = 5), 100.00% (K = 10); user level 19.98% and 20.00%; volume-only 94.16% (K = 1), 99.97% (K = 5), 100.00% (K = 10), leads +0.07 and 0.00. The cells predicted unstable keep 15 or fewer wrong decisions.
2. **`addr_pool` 2, unmatched, K = 20 (misses 2 and 3).** The dry run had no right decision in 378, so the range had no spread to draw on. On more seeds the rate is about 1%: 38 right of 3,424 on dry-run seeds (runs 40 to 399, 1.11%) and 22 of 1,897 on new evaluation seeds (runs 400 to 599, 1.16%). A right decision appears in 10% to 13% of runs. Zero in 40 runs has a probability near 1.5% at that rate. The fitted temperature is the same on both runs (2.5119), so the scoring does not differ.
3. **`addr_share` 5 with `addr_pool` 2, "both" (miss 3).** The prediction's text did not match its own dry run. Scaled to 400 runs, the dry run gave 100, 80, 90 and 50 right decisions at K = 2, 3, 5 and 10, at or above the stability rule's 50. Item 7 listed "the pair-aware both rate at K = 2 to 10 in every churn setting", which fits the other churn settings and not this one.

## The naive observer at K = 1

| Setting | R = 1 | R = 100 | Chance (R = 1) |
|---|---|---|---|
| Control | 4.67% [4.44%, 4.90%] | 2.49% [2.41%, 2.57%] | 1.11% |
| `addr_share` 2 | 6.21% [5.95%, 6.45%] | | 1.99% |
| `addr_share` 5 | 9.81% [9.50%, 10.12%] | 5.40% [5.29%, 5.51%] | 4.79% |
| `addr_share` 20 | 25.10% [24.57%, 25.61%] | | 17.01% |
| `addr_share` 5, unmatched | 76.48% [75.40%, 77.42%] | | 1.15% |
| `addr_pool` 2 | 4.13% [3.92%, 4.34%] | 2.25% [2.18%, 2.32%] | 1.23% |
| `addr_pool` 3 | 4.01% [3.81%, 4.20%] | | 1.28% |
| `addr_pool` 2, unmatched | 1.00% [0.90%, 1.10%] | | 1.84% |
| `addr_pool` 3, unmatched | 0.38% [0.32%, 0.45%] | | 2.25% |
| `addr_pool` 3, sticky | 4.59% [4.36%, 4.81%] | | 1.17% |
| `addr_share` 5 and `addr_pool` 2 | 9.28% [9.00%, 9.56%] | | 4.83% |

User level at K = 1: `addr_share` 2 3.10%, `addr_share` 5 1.96%, `addr_share` 20 1.25%, `addr_share` 5 unmatched 15.30%.

## The K-record attacker at R = 1

| Setting | K = 2 | K = 5 | K = 10 | K = 20 |
|---|---|---|---|---|
| Control | 5.29% | 13.15% | 51.32% | 95.96% |
| `addr_share` 2 | 7.28% | 12.71% | 27.66% | 62.89% |
| `addr_share` 5 | 11.01% | 14.95% | 22.38% | 37.06% |
| `addr_share` 20 | 25.92% | 29.21% | 32.93% | 40.26% |
| `addr_share` 5, unmatched | 90.49% | 98.36% | 98.99% | 99.66% (unstable) |
| `addr_pool` 2 | 4.94% | 11.16% | 19.91% | 37.19% |
| `addr_pool` 3 | 4.86% | 9.03% | 12.56% | 25.51% |
| `addr_pool` 2, unmatched | 0.95% | 0.99% | 1.29% | 1.47% |
| `addr_pool` 3, unmatched | 0.34% | 0.20% (unstable) | 0.17% (unstable) | 0.03% (unstable) |
| `addr_pool` 3, sticky | 5.32% | 15.69% | 36.49% | 26.17% |
| `addr_share` 5 and `addr_pool` 2 | 10.02% | 13.03% | 17.54% | 27.48% |

Intervals are in `results/E2/TABLES_E2.md`.

- **Churn (item 3, held).** Moving between addresses lowers the attacker's rate at K = 10 in every churn setting: 19.91% (`addr_pool` 2), 12.56% (`addr_pool` 3) and 36.49% (sticky) against the control's 51.32%. With unmatched decoys the rate is below chance at K = 1 to 3 (`addr_pool` 2: 1.00%, 0.95% and 1.01% against 1.84%, 1.76% and 1.67%).
- **Sharing (item 4, held).** At K = 5, sharing an address with 5 or 20 identities raises the address-level rate above the control (14.95% and 29.21% against 13.15%). At K = 10 every sharing setting is below the control. At the user level, sharing is below the control at K = 5 and 10.
- **Unmatched decoys under sharing (item 5, held).** 76.48% at K = 1, 66.67 points above the matched setting's 9.81%. When decoys do not share addresses as the device does, the shared address stands out.
- **The pair-aware attacker (item 6, held).** Naming both of a device's addresses stays below the naive rate at K = 2 to 10 in every churn setting (largest: 1.10% at K = 10, `addr_share` 5 with `addr_pool` 2, against 17.54%). Naming either one stays within 10 points of the naive rate at K = 2, 3 and 5.

## The volume-only attacker

The volume-only attacker scores each candidate address by its first-hop packet count in the naive observer's windows, with no timing likelihood.

| Setting | K = 1 | K = 5 | K = 10 |
|---|---|---|---|
| Control | 3.40% (naive 4.67%) | 3.89% (13.15%) | 7.14% (51.32%) |
| `addr_share` 5, matched | 8.13% (9.81%) | 9.12% (14.95%) | 12.06% (22.38%) |
| `addr_share` 5, unmatched | 92.56% (76.48%) | 98.24% (98.36%) | 98.35% (98.99%) |

On `addr_share` 5 unmatched the volume-only rate is at or above the naive rate minus 5 points at K = 1 and at K = 5, so by the rule in item 8: a volume-only attacker names the device's address as often as the naive observer. The volume-only count includes the packets of the record's own capture, so it is partly a timing proxy (control, K = 1: 3.40% against chance of 1.11%).

## Regression guard

The control cell against the reference values of the K-record attacker at R = 1: K = 1 4.67% [4.44%, 4.90%], K = 5 13.15% [12.68%, 13.63%], K = 10 51.32% [50.19%, 52.44%]. Each interval overlaps its reference (item 1, held). The bit-for-bit test (`tests/test_e.py`) passed at the run's commit.
