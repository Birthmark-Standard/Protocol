# Predictions for D2: observer strength and decoy realism

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

D2 asks how much a stronger passive observer gains over the naive one, and how much decoys whose rates or address structure differ from real devices' give away. The K-record attacker of C4 runs on each observer's scores.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration, decoys, models, calibration, evaluation seeds | As `PREDICTIONS_D1.md` | The same base |
| Cells | R = 1 (C2's window, 64.9 hours) and R = 100 (2 hours) for the workloads; R = 1 for the cross cell | As decided |
| K | 1, 5, 10 at R = 1; 1 at R = 100 | As decided |
| Workloads | W0, W1 and W2 (C4's); W3: every identity's rate is its base rate × (1 + 0.6 cos(2π (t − 14 h) / 24 h)), mean 1, simulation time zero at 00:00; W3mis: real devices W3, decoys W0 | As decided |
| Cross cell | `addr_share` 5 with decoys unmatched (`PREDICTIONS_D1.md`) | As decided |
| Naive observer | `attacks.compute`'s observer: each address's summed likelihood over its packets of the record time after each packet's departure | The repo's |
| Rate-aware observer | C3's discounting attacker (`decoys.discounted`), at the address level: the naive scores plus the log probability that an address holds a real device, given its captures over the run's span (its first-hop packets / 3), under Poisson counts with the mean counts of addresses that hold a real device and of decoy-only addresses, and the share of addresses that hold a real device, from 3 simulations of the same cell on model seeds. Under W3 the count model is the same flat Poisson | `decoys.py` already does this; reused |
| Capture-aware observer | From the wire only (source address and departure time of each first-hop packet): an address's packets in time order are grouped into captures, a new capture begun when the current one holds three packets or the next packet leaves more than 720 s after the current capture's first (the longest spread of a capture's three packets on the model seeds). Each capture is one look: a capture of three packets scores log p(u − last | last − first), the record time after its last packet given its spread, from 600,000 true captures on model seeds (bins of 10 s and 30 s); a capture of one or two packets scores the mean of the per-packet density over its packets. An address's score sums its captures' likelihoods | As decided; what it uses is stated here |
| Capture-distinct oracle | The same scoring, told the true captures. An upper bound, not an attacker | As decided |
| Lead | An observer's rate minus the naive observer's on the same records and groups, in points | As C2 |
| Record mix | No arm. See item 6 | |
| Runs per cell | 400 | From the dry run |

## Sources of numbers

- **Dry run:** `results/D2_dry_run/`, 40 runs per cell on dry-run seeds, with the full run's code, models and attackers.

## Arithmetic used throughout

Ranges as `PREDICTIONS_D1.md`: the dry rate (or lead) ± 2.58 times the combined standard error of the dry estimate and of a 400-run estimate. Rate ranges are clipped to 0% and 100%; lead ranges are not.

## 1. Each observer at K = 1 (no grouping given)

**Prediction.**

| Workload | Cell | Naive | Rate-aware | Capture-aware | Capture-distinct oracle (upper bound) |
|---|---|---|---|---|---|
| W0 | R = 1 | 5.2% (4.1% to 6.2%) | 5.2% (4.3% to 6.2%) | 5.1% (4.2% to 6.0%) | 5.0% (4.1% to 5.9%) |
| W0 | R = 100 | 2.6% (2.2% to 3.0%) | 2.6% (2.2% to 3.0%) | 2.5% (2.2% to 2.9%) | 2.6% (2.2% to 2.9%) |
| W1 | R = 1 | 0.18% (0.01% to 0.34%) | 0.00% to 0.04% | 0.25% (0.05% to 0.46%) | 0.29% (0.11% to 0.47%) |
| W1 | R = 100 | 6.6% (4.8% to 8.5%) | 6.5% (4.7% to 8.3%) | 6.6% (4.8% to 8.5%) | 6.5% (4.7% to 8.2%) |
| W2 | R = 1 | 12.6% (9.2% to 16.0%) | 0.21% (0.00% to 0.64%) | 12.6% (9.1% to 16.1%) | 12.7% (9.4% to 15.9%) |
| W2 | R = 100 | 8.0% (4.7% to 11.2%) | 7.5% (5.3% to 9.7%) | 8.0% (4.7% to 11.3%) | 8.0% (4.9% to 11.1%) |
| W3 | R = 1 | 4.8% (3.6% to 6.0%) | 1.92% (0.00% to 4.2%) | 5.0% (3.8% to 6.1%) | 5.2% (4.0% to 6.4%) |
| W3 | R = 100 | 3.9% (3.3% to 4.5%) | 3.8% (3.2% to 4.5%) | 4.0% (3.4% to 4.7%) | 4.1% (3.5% to 4.6%) |
| W3mis | R = 1 | 9.1% (7.4% to 10.7%) | 2.7% (0.00% to 5.5%) | 8.6% (7.1% to 10.1%) | 8.6% (6.9% to 10.3%) |
| W3mis | R = 100 | 0.34% (0.11% to 0.57%) | 5.6% (5.0% to 6.2%) | 0.40% (0.16% to 0.64%) | 0.52% (0.29% to 0.75%) |
| `addr_share` 5, unmatched (address level) | R = 1 | 76.8% (75.2% to 78.5%) | 99.96% to 100.0% | 72.9% (71.1% to 74.7%) | 68.3% (66.7% to 69.9%) |

**Basis.** The dry run.

**Fails if** a measured rate lies outside its range. A row that misses the stability rule is reported and not judged.

**Can fail.** Yes. Rows expected to miss the stability rule at 400 runs: every W1 row at R = 1 (about 0.2%, under 50 right decisions), and the rate-aware observer under W2 at R = 1.

## 2. Leads over the naive observer at R = 1

**Prediction.** Lead in points. Every K > 1 lead is given a grouping of K consecutive records that the attacker is told come from one device (purity 1, stride 1).

| Workload | Observer | K = 1 | K = 5 | K = 10 |
|---|---|---|---|---|
| W0 | Rate-aware | +0.06 (−0.6 to +0.7) | +1.14 (−1.5 to +3.8) | +1.41 (−5.2 to +8.0) |
| W0 | Capture-aware | −0.09 (−0.6 to +0.5) | +3.17 (+1.8 to +4.6) | +13.43 (+9.3 to +17.6) |
| W0 | Oracle (upper bound) | −0.16 (−0.7 to +0.4) | +5.00 (+3.2 to +6.8) | +16.50 (+12.8 to +20.2) |
| W2 | Rate-aware | −12.40 (−15.7 to −9.1) | −12.00 (−15.6 to −8.4) | −12.03 (−15.9 to −8.2) |
| W2 | Capture-aware | +0.00 (−0.4 to +0.4) | +0.25 (−0.4 to +0.9) | +0.25 (−0.6 to +1.1) |
| W2 | Oracle (upper bound) | +0.07 (−0.6 to +0.7) | +0.43 (−0.3 to +1.2) | +1.25 (+0.1 to +2.4) |
| W3 | Rate-aware | −2.87 (−5.4 to −0.3) | −11.86 (−19.1 to −4.6) | −27.53 (−37.9 to −17.2) |
| W3 | Capture-aware | +0.17 (−0.4 to +0.7) | +2.01 (+0.5 to +3.5) | +5.68 (+2.3 to +9.0) |
| W3 | Oracle (upper bound) | +0.45 (−0.1 to +1.0) | +3.35 (+1.8 to +4.9) | +8.15 (+5.0 to +11.3) |
| W3mis | Rate-aware | −6.37 (−10.1 to −2.6) | −15.15 (−24.1 to −6.2) | −47.90 (−61.1 to −34.7) |
| W3mis | Capture-aware | −0.48 (−1.0 to +0.0) | +2.25 (+0.4 to +4.1) | +10.99 (+7.7 to +14.3) |
| W3mis | Oracle (upper bound) | −0.43 (−1.1 to +0.2) | +4.68 (+2.6 to +6.7) | +13.46 (+9.8 to +17.1) |

At R = 100 (K = 1) every lead lies between −2.3 and +1.3 points, except the rate-aware observer under W3mis (item 3).

**Basis.** The dry run. The capture-aware observer gains little on one record, where the pooled per-packet density already holds most of the evidence, and more on K records, where counting a capture once stops one capture's three packets from adding three looks to one address. The rate-aware observer's Poisson count model is fitted on one real device at R = 1, so its rate for a real address is noisy; under W1, W2 and W3 the counts are not Poisson.

**Fails if** a measured lead lies outside its range.

**Can fail.** Yes.

## 3. Unrealistic decoys and the rate-aware observer

**Prediction.**

| Cell | Rate-aware above the naive observer |
|---|---|
| W3mis, R = 1, K = 1, 5, 10 | No: lead below zero |
| W3mis, R = 100, K = 1 | Yes: lead +4.7 to +5.8 points |
| `addr_share` 5 unmatched, R = 1, K = 1 | Yes: lead +21.6 to +24.8 points |

**Basis.** Dry run: W3mis leads −6.37, −15.15 and −47.90 at R = 1, +5.23 at R = 100; the unmatched cross cell +23.17. At R = 100, with about 100 real devices, the rate model learns the diurnal devices' counts in a 2-hour window at night (00:43 to 02:43), when real devices capture at about 0.4 times the decoys' rate. At R = 1 one real device over 64.9 hours averages the cycle, and the noisy single-device rate model hurts. In the cross cell the device's address holds five identities and every decoy-only address one, so its count stands out.

**Fails if** a lead's sign differs from the table, or a positive lead lies outside its range.

**Can fail.** Yes.

## 4. The order of the observers

**Prediction.** At R = 1 under W0, W3 and W3mis, at K = 5 and K = 10: oracle ≥ capture-aware > naive by the point estimates.

**Basis.** Dry run, item 2.

**Fails if** the order differs at any of these six points.

**Can fail.** Yes.

## 5. Capture inference

**Prediction.** Under W0 at R = 1, the capture-aware observer infers within 0.1% of the true number of captures, and 55% to 66% of its inferred captures are exactly one true capture.

**Basis.** Dry run: 826,275 inferred against 826,274 true; 497,870 (60.3%) exact. An address's captures arrive about every 20 minutes and a capture's packets spread up to 720 s, so a capture's packets sometimes interleave with the next capture's.

**Fails if** either share lies outside its range.

**Can fail.** Yes.

## 6. No record-mix arm

A passive observer can see two things that may differ between real and decoy records: the public record's optional fields (the flags byte, h(metadata) and the parent ContentHash, 42 to 106 bytes), and the size of the unpadded registry submission frames (Reg-F and Reg-I, 32 bytes more per optional field). The verdict cannot differ: a decoy's claim follows the mix of real claims. Every first-hop packet, the only evidence any observer here scores, is padded to the 420 to 460 byte class, and the simulator carries no optional fields (the submission frame is a constant 284 bytes).

A difference in the record's fields multiplies every candidate of that record by the same factor, so it cannot change any observer's choice of address for that record. It could help only an attacker that links other records to addresses and uses their fields to weigh the addresses, and none of the observers in D2 does. The arm is dropped, and no option is added.
