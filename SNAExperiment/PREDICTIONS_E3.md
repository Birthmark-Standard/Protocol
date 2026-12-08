# Predictions for E3: observer strength and decoy realism

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

E3 asks how much a stronger passive observer gains over the naive one, and how much decoys that do not copy real traffic give away. The K-record attacker runs on each observer's scores.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration, models, calibration, evaluation seeds, runs per cell | As `PREDICTIONS_E2.md` | The same base |
| Cells | R = 1 (64.9-hour window) and R = 100 (2-hour window) for every workload; R = 1 for the cross cell | As decided |
| K | 1, 5, 10 at R = 1; 1 at R = 100 | As decided |
| Workloads | W0: one rate. W1: each identity a Poisson process at a lognormal multiple of the device rate (spread 0.9), scaled to mean 1 over the population; the one real device at R = 1 keeps the device rate. W2: W1 with sessions for 20% of identities (one per 12 hours, 10 to 60 minutes, 10 times the rate); the one real device at R = 1 has sessions. W3: every identity's rate is its base rate × (1 + 0.6 cos(2π (t − 14 h) / 24 h)), mean 1, time zero at 00:00. W3mis: real devices W3, decoys W0 | As decided; the R = 1 rules for W1 and W2 are the simulator's |
| Cross cell | `addr_share` 5 with decoys unmatched (`PREDICTIONS_E2.md`) | As decided |
| Naive observer | Each address's summed likelihood over its packets of the record time after each packet's departure (`attacks.compute`) | |
| Rate-aware observer, Poisson counts (misspecified) | The naive scores plus the log probability that an address holds a real device, given its captures over the run's span (its first-hop packets / 3), under Poisson counts with the mean count of addresses that hold a real device and of decoy-only addresses, and the share of addresses that hold a real device, from 3 simulations of the same cell on model seeds (`sna/decoys.py`). The same model under every workload | As decided |
| Rate-aware observer, counts fitted per workload | The same, with each class's count distribution fitted on model seeds of the same cell and workload: the pooled counts of real-device addresses and of decoy-only addresses (200 model runs at R = 1, 20 at R = 100, from seed 1,900,600,000), each smoothed with a Gaussian kernel (Scott's bandwidth). Under W3 the fits come from W3 simulations | As decided |
| Capture-aware observer | From the wire only (each first-hop packet's address and departure time): an address's packets in time order are grouped into captures, a new capture begun when the current one holds three packets or the next packet leaves more than 720 s after the current capture's first (the longest spread of a capture's three packets on the model seeds). Each capture scores the record once: log p(u − last | last − first), the record time after its last packet given its spread, from 600,000 true captures on model seeds (bins of 10 s and 30 s); a capture of one or two packets scores the mean of the per-packet density. An address's score for one record sums its captures' likelihoods. A group of K records is decided over distinct captures: for each of the 50 addresses with the highest summed posterior, the best assignment of the K records to K distinct captures of that address | As decided; what it uses is stated here |
| Capture-distinct oracle | The same scoring, told the true captures. An upper bound, not an attacker | As decided |
| Lead | An observer's rate minus the naive observer's on the same records and groups, in points | |
| Record mix | No arm. See item 6 | As decided |

## Sources of numbers

- **Dry run:** `results/E3_dry_run/`, 40 runs per cell on dry-run seeds, at commit `bf9085a`, with the full run's models and observers.

## Arithmetic used throughout

Ranges as `PREDICTIONS_E2.md`: the dry rate (or lead) ± 2.58 times the combined standard error of the dry estimate and of a 400-run estimate. Rate ranges are clipped to 0% and 100%; lead ranges are not.

## Cells shared with E2

The naive observer in these cells repeats E2: W0 at R = 1, K = 1, 5 and 10 (repeats E2, control); W0 at R = 100, K = 1 (repeats E2, control at R = 100); the cross cell at K = 1, 5 and 10 (repeats E2, `addr_share` 5 unmatched). They are not predicted again.

## 1. Each observer at K = 1 (no grouping given)

**Prediction.**

| Workload | Cell | Naive | Rate-aware, Poisson | Rate-aware, fitted | Capture-aware | Oracle (upper bound) |
|---|---|---|---|---|---|---|
| W0 | R = 1 | repeats E2 | 4.3% (3.3% to 5.3%) | 3.5% (2.4% to 4.5%) | 4.6% (3.9% to 5.3%) | 4.6% (3.8% to 5.3%) |
| W0 | R = 100 | repeats E2 | 2.4% (2.1% to 2.8%) | 2.4% (2.0% to 2.7%) | 2.5% (2.2% to 2.8%) | 2.5% (2.2% to 2.8%) |
| W1 | R = 1 | 0.44% (0.07% to 0.81%) | 0.00% to 0.04% | 27.0% (19.8% to 34.2%) | 0.50% (0.07% to 0.92%) | 0.60% (0.19% to 1.01%) |
| W1 | R = 100 | 4.4% (3.1% to 5.7%) | 4.5% (3.8% to 5.2%) | 4.0% (3.1% to 5.0%) | 4.5% (3.1% to 5.8%) | 4.5% (3.2% to 5.8%) |
| W2 | R = 1 | 11.6% (8.6% to 14.5%) | 0.06% (0.00% to 0.15%) | 35.8% (31.0% to 40.6%) | 11.3% (8.4% to 14.2%) | 11.3% (8.5% to 14.1%) |
| W2 | R = 100 | 6.3% (4.6% to 8.1%) | 5.2% (4.0% to 6.3%) | 6.3% (4.5% to 8.2%) | 6.2% (4.5% to 8.0%) | 6.3% (4.7% to 7.9%) |
| W3 | R = 1 | 4.3% (3.5% to 5.1%) | 1.72% (0.19% to 3.2%) | 3.2% (1.75% to 4.6%) | 4.0% (3.2% to 4.8%) | 4.1% (3.2% to 5.0%) |
| W3 | R = 100 | 4.0% (3.6% to 4.5%) | 4.1% (3.6% to 4.6%) | 4.2% (3.6% to 4.7%) | 4.4% (3.8% to 4.9%) | 4.2% (3.6% to 4.9%) |
| W3mis | R = 1 | 7.3% (6.1% to 8.6%) | 2.5% (0.48% to 4.6%) | 4.3% (2.1% to 6.5%) | 7.5% (6.3% to 8.6%) | 7.4% (6.2% to 8.7%) |
| W3mis | R = 100 | 0.40% (0.18% to 0.63%) | 5.5% (5.0% to 6.1%) | 5.5% (4.9% to 6.1%) | 0.58% (0.30% to 0.85%) | 0.80% (0.51% to 1.09%) |
| `addr_share` 5 unmatched (address level) | R = 1 | repeats E2 | 99.96% to 100.0% | 99.96% to 100.0% | 72.7% (71.2% to 74.2%) | 68.2% (66.2% to 70.3%) |

**Basis.** The dry run, by the arithmetic above.

**Fails if** a measured rate lies outside its range. A row that misses the stability rule is reported and not judged.

**Can fail.** Yes.

## 2. Each observer at K = 5 and K = 10 (R = 1)

**Prediction.** Every K > 1 rate is given a grouping of K records that you are told come from one device (purity 1, stride 1).

| Workload | K | Naive | Rate-aware, Poisson | Rate-aware, fitted | Capture-aware | Oracle (upper bound) |
|---|---|---|---|---|---|---|
| W0 | 5 | repeats E2 | 11.7% (8.2% to 15.1%) | 10.3% (6.3% to 14.4%) | 29.9% (26.8% to 33.0%) | 33.1% (30.6% to 35.5%) |
| W0 | 10 | repeats E2 | 45.4% (38.2% to 52.6%) | 39.7% (31.4% to 48.0%) | 88.4% (85.9% to 91.0%) | 90.9% (88.7% to 93.0%) |
| W1 | 5 | 0.13% (0.00% to 0.34%) | 0.00% to 0.19% | 55.2% (42.5% to 67.9%) | 2.6% (1.28% to 4.0%) | 3.2% (1.56% to 4.7%) |
| W1 | 10 | 0.00% to 0.38% | 0.64% (0.00% to 1.52%) | 75.1% (62.3% to 88.0%) | 1.28% (0.00% to 2.7%) | 2.7% (0.68% to 4.7%) |
| W2 | 5 | 11.7% (8.5% to 14.9%) | 1.19% (0.16% to 2.2%) | 58.2% (50.5% to 65.9%) | 12.2% (8.9% to 15.5%) | 13.1% (10.1% to 16.1%) |
| W2 | 10 | 10.2% (6.2% to 14.1%) | 18.0% (10.7% to 25.3%) | 81.3% (72.8% to 89.9%) | 16.8% (12.3% to 21.2%) | 17.9% (12.5% to 23.3%) |
| W3 | 5 | 16.7% (14.5% to 18.8%) | 7.9% (3.5% to 12.2%) | 13.9% (9.3% to 18.6%) | 26.8% (24.7% to 28.8%) | 29.5% (27.0% to 31.9%) |
| W3 | 10 | 40.6% (37.9% to 43.4%) | 19.2% (13.1% to 25.4%) | 32.7% (26.5% to 38.9%) | 70.3% (66.4% to 74.1%) | 73.8% (69.8% to 77.8%) |
| W3mis | 5 | 19.8% (17.6% to 22.1%) | 4.7% (0.24% to 9.1%) | 10.1% (4.6% to 15.7%) | 35.0% (31.1% to 38.9%) | 36.4% (33.1% to 39.6%) |
| W3mis | 10 | 58.4% (54.4% to 62.3%) | 10.8% (2.7% to 18.9%) | 27.3% (18.0% to 36.7%) | 89.0% (86.0% to 92.0%) | 92.3% (89.7% to 94.8%) |
| `addr_share` 5 unmatched | 5 | repeats E2 | 99.8% to 100.0% | 99.8% to 100.0% | 86.4% (84.0% to 88.7%) | 85.2% (82.3% to 88.1%) |
| `addr_share` 5 unmatched | 10 | repeats E2 | 99.6% to 100.0% | 99.6% to 100.0% | 99.6% to 100.0% | 99.6% to 100.0% |

**Basis.** The dry run.

**Fails if** a measured rate lies outside its range.

**Can fail.** Yes.

## 3. Leads over the naive observer (R = 1)

**Prediction.** Lead in points.

| Workload | Observer | K = 1 | K = 5 | K = 10 |
|---|---|---|---|---|
| W0 | Capture-aware | +0.16 (−0.3 to +0.6) | +17.83 (+15.2 to +20.5) | +34.45 (+30.0 to +38.9) |
| W0 | Oracle (upper bound) | +0.13 (−0.5 to +0.7) | +21.00 (+18.7 to +23.3) | +36.89 (+32.0 to +41.7) |
| W0 | Rate-aware, fitted | −0.99 (−1.9 to −0.0) | −1.71 (−5.4 to +2.0) | −14.27 (−23.2 to −5.3) |
| W1 | Rate-aware, fitted | +26.55 (+19.0 to +34.0) | +55.07 (+42.2 to +68.0) | +75.13 (+62.6 to +87.6) |
| W2 | Rate-aware, fitted | +24.21 (+18.8 to +29.6) | +46.49 (+37.2 to +55.8) | +71.19 (+60.2 to +82.1) |
| W3 | Capture-aware | −0.31 (−0.7 to +0.1) | +10.13 (+7.2 to +13.0) | +29.62 (+25.2 to +34.1) |
| W3 | Rate-aware, fitted | −1.15 (−2.7 to +0.4) | −2.73 (−7.5 to +2.0) | −7.97 (−13.6 to −2.3) |
| W3mis | Capture-aware | +0.14 (−0.3 to +0.6) | +15.16 (+11.3 to +19.0) | +30.63 (+26.5 to +34.8) |
| W3mis | Rate-aware, fitted | −3.05 (−5.5 to −0.6) | −9.70 (−15.2 to −4.2) | −31.01 (−40.4 to −21.6) |

At R = 100 (K = 1) every lead lies between −2.4 and +1.1 points, except both rate-aware observers under W3mis (item 4).

**Basis.** The dry run.

**Fails if** a measured lead lies outside its range.

**Can fail.** Yes.

## 4. Decoys that do not copy real traffic, and the rate-aware observers

**Prediction.**

| Cell | Rate-aware, Poisson, above naive | Rate-aware, fitted, above naive |
|---|---|---|
| W3mis, R = 1, K = 1, 5, 10 | No: lead below zero | No: lead below zero |
| W3mis, R = 100, K = 1 | Yes: lead +4.6 to +5.7 points | Yes: lead +4.5 to +5.7 points |
| `addr_share` 5 unmatched, R = 1, K = 1 | Yes: lead +21.3 to +24.9 points | Yes: lead +21.3 to +24.9 points |
| W1 and W2, R = 1, K = 1 and 5 | No: lead at or below zero | Yes: leads as item 3 |
| W1 and W2, R = 1, K = 10 | Not predicted: the dry leads are +0.64 (−0.2 to +1.4) and +7.87 (−1.5 to +17.3) | Yes: leads as item 3 |

**Basis.** Dry run, items 1 to 3. The fitted count model's real-address counts at R = 1 have a standard deviation of 13.9 under W1 and 32.5 under W2, against 222.9 and 225.8 for decoy-only addresses; under W0 and W3 the two classes have the same spread (14.5 and 14.2; 14.5 and 14.3).

**Fails if** a lead's sign differs from the table, or a positive lead lies outside its range.

**Can fail.** Yes.

## 5. Capture inference

**Prediction.** Under W0 at R = 1 the capture-aware observer infers the true number of captures within 0.1%, and 57% to 64% of its inferred captures are exactly one true capture.

**Basis.** Dry run: 825,222 inferred against 825,222 true; 497,946 (60.3%) exact.

**Fails if** either lies outside its range.

**Can fail.** Yes.

## 6. No record-mix arm

A passive observer can see two things that may differ between real and decoy records: the public record's optional fields, and the size of the unpadded registry submission frames. Every first-hop packet, the only evidence these observers score, is padded to one size class, so padding hides real and decoy record differences from them. A difference in a record's own fields multiplies every candidate of that record by the same factor and cannot change any observer's choice of address for it. The arm is dropped and no option is added.

## 7. Cells expected to miss the stability rule

From the dry run's rates, at 400 runs per cell:

- W1 at R = 1: the naive observer at K = 5 and 10; the Poisson rate-aware observer at K = 1, 5 and 10.
- W2 at R = 1: the Poisson rate-aware observer at K = 1 (near the limit).
- The cross cell: both rate-aware observers at K = 1, 5 and 10 (no wrong decisions); the capture-aware observer and the oracle at K = 10.
