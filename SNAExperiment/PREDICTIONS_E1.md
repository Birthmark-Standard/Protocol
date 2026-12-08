# Predictions for E1: the vantage test on new seeds

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

E1 runs the main experiment and its controls: the passive observer, the six server vantages and the combined view of a node, at R = 1, 100 and 300, with the controls (label shuffle, every hold off, timing evidence off, the three path controls, packet type revealed). It runs on new traffic seeds.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration | The main configuration and the four control configurations of `sna/experiment.py` (`CONFIGS`): 20 Registry Nodes, one validator, three active gatekeepers, the holds of the hold-timing table | The main experiment |
| Cells | R = 1, 100 and 300 real transactions in flight, 100 decoys in flight in every cell | The main experiment |
| Runs per cell | 100 in the main configuration and in each control (`EX.RUNS`, `EX.CONTROL_RUNS`) | The main experiment |
| Windows | Warm-up and cool-down of the calibration's longest capture-to-finalization time plus 5 minutes (2,616.8 s in the main configuration); a 1-hour scored window, extended at R = 1 to 200 real records per run; each control's windows scaled by its own longest time | The main experiment |
| Traffic seeds | The first 8 bytes of SHA-256 of `sna-e1|R=<R>|run=<run id>`, shifted right one bit (`--seeds e1`) | New seeds: no earlier run used them |
| Calibration, models, tie order | Calibration seeds from 2,000,000,000, model seeds from 1,000,000,000, tie and shuffle seed 14,000,000, as the main experiment | Same configuration |
| Tables | `TABLES.md`, `PAPER_TABLE.md`, `summary.json`, `summary.csv`, `controls/`, `timing.json`, `run_info.json` and the figures: every quantity the Protocol paper's Appendix B (B.1 to B.5, Tables B.1 and B.2) uses | The main experiment |

## Sources of numbers

- **Dry run:** `results/E1_dry_run/`, 6 runs per cell of every configuration, on dry-run seeds (1,970,000,000 + 1,000 R + run id), at commit `bf9085a`: `python -m sna run --seeds e1_dry --runs 6`. Its figures step stopped on the machine that ran it (a broken image library); every table was written.
- **R = 1 dry run:** `results/E1_dry_run_r1/`, 30 runs of every R = 1 cell of every configuration, on dry-run seeds no earlier run used (1,980,000,000 + 1,000 R + run id), at commit `fe463ca`: `python -m sna run --seeds e1_dry_r1 --runs 30 --r 1`. Its calibration gives the same D for every configuration. Its figures step stopped on the same machine; every table was written. Item 2's R = 1 counts come from it; every other item keeps the 6-run dry run.

## Arithmetic used throughout

**Ranges.** Each range is the dry run's value ± 2.58 times the combined standard error of the dry estimate and of a 100-run estimate. Each standard error comes from the dry run's cluster-bootstrap interval: its width / 3.92 for the dry run, and that × √(6 / 100) for the full run. Rate ranges are clipped at 0%.

## 1. D and capture to finalization

**Prediction.** D is 1,168.2 s, within 0.1 s, under the main configuration. The mean capture-to-finalization time of real transactions lies in 1,132 to 1,226 s at R = 1, 1,139 to 1,201 s at R = 100 and 1,138 to 1,202 s at R = 300.

**Basis.** The calibration uses the same seeds as the dry run and gives D = 1,168.2 s. Dry run means: 1,178.6 s [1,142.3, 1,211.8], 1,169.9 s [1,145.6, 1,190.9] and 1,169.9 s [1,147.3, 1,194.4].

**Fails if** D differs from 1,168.2 s by more than 0.1 s, or a cell's mean lies outside its range.

**Can fail.** Yes.

## 2. Counts in flight

**Prediction.** The mean number of real transactions in flight and the mean number of decoys in flight, per cell of every configuration. Two counts, whose 6-run dry-run value is more than 3% from its target, have their own range:

| Configuration | Cell | Count | Range |
|---|---|---|---|
| Every hold off | R = 100 | Real | 98.4 to 115.4 |
| Every hold off | R = 100 | Decoys | 96.7 to 112.4 |

Every other count is within 3% of its target: R for the real count, 100 for the decoy count.

**Basis.** The calibration brings both counts within 3% at R = 150. R = 1, the 30-run dry run, mean [cluster-bootstrap interval]: main real 1.002 [0.975, 1.028] and decoys 99.58 [98.57, 100.51]; every hold off real 0.975 [0.942, 1.010] and decoys 97.70 [95.20, 100.12]; credential path real 1.005 [0.981, 1.028] and decoys 100.27 [99.99, 100.57]; content paths real 1.014 [0.986, 1.042] and decoys 100.18 [99.86, 100.52]; F content path real 1.010 [0.985, 1.037] and decoys 100.11 [99.74, 100.43]. Every R = 1 count lies within 3% of its target (the largest gap is every hold off: real −2.45%, decoys −2.30%), so no R = 1 count has its own range; the six R = 1 rows of the earlier table (main real; every hold off real and decoys; credential path, content paths and F content path real) are dropped. R = 100 and 300, the 6-run dry run: every hold off at R = 100, real 106.91 [101.08, 113.58] and decoys 104.51 [99.21, 110.81], has its own range by the arithmetic above. Every other R = 100 and 300 count lies within 2.1% of its target, the largest being every hold off at R = 300 (real 296.86, −1.05%; decoys 98.55, −1.45%) and the content paths at R = 300 (decoys 102.03, +2.03%).

**Fails if** a count with its own range lies outside it, or any other count is more than 3% from its target.

**Can fail.** Yes.

## 3. Confirmations set by the match board

**Prediction.** The match board sets between 47% and 53% of F's and I's confirmations in every main cell. In every cell of every path control, the intended path sets at least 95%.

**Basis.** Dry run: 49.6%, 51.2% and 49.9% in the main cells. Intended-path shares: 95.4% to 96.1% (credential path), 98.0% to 98.3% (content paths), 96.8% to 97.4% (F content path).

**Fails if** a main cell is outside 47% to 53%, or a control cell is below 95%.

**Can fail.** Yes. The credential-path control at R = 1 (95.4%) is near its limit.

## 4. Departure to arrival at C, F or I

**Prediction.** For credential packets (at C) and for F and I content packets (at F or I), in every main cell, the delay from the packet's departure to its arrival has a mean between 350 s and 372 s and a standard deviation between 250 s and 275 s.

**Basis.** Dry run: means 357.4 to 365.7 s, standard deviations 257.2 to 266.7 s, over nine packet-type and cell pairs. The two relay holds have means of 60 s and 300 s.

**Fails if** any packet type in any main cell has a mean or a standard deviation outside its range.

**Can fail.** Yes.

## 5. The shuffle test

**Prediction.** In every main cell: shuffle mismatches below 0.1% of records; no feasible-count change; over the permutations, the mean shuffled accuracy and the mean chance rate each within 3% of their exact expectation; the estimator's 95% interval covers the exact expectation in 90% to 99% of permutation draws.

**Basis.** Dry run: no mismatches and no feasible-count change in any cell. Mean accuracy within 1.6%, 3.1% and 3.7% of exact and mean chance within 0.5%, on 6 runs. Coverage 85.0%, 90.0% and 83.0%: an interval that resamples 6 runs covers less than its stated level, and 100 runs give the bootstrap many more clusters.

**Fails if** mismatches reach 0.1% of records in a cell, any feasible count changes, a mean over permutations is more than 3% from exact, or coverage lies outside 90% to 99% in a cell.

**Can fail.** Yes. Coverage is a count over 200 draws: at a true 95%, a cell lies outside 90% to 99% with probability about 0.16%.

## 6. Window halves

**Prediction.** The observer's accuracy in the first and the second half of the window agrees in every cell: the 95% interval on the difference contains zero.

**Basis.** Dry run: +1.49 [−1.46, +4.75] at R = 1, +0.09 [−0.83, +1.06] at R = 100, +0.16 [−0.62, +0.93] at R = 300.

**Fails if** any cell's interval excludes zero.

**Can fail.** Yes. With three cells and no real difference, the chance that at least one interval excludes zero is about 14%.

## 7. Device-named accuracy and the correlation-rate product

**Prediction.** Accuracy of the passive observer and the content server, and the product of accuracy in percent and (100 + R):

| Vantage | Cell | Accuracy | Product |
|---|---|---|---|
| Passive observer | R = 1 | 1.33% to 4.92% | 135 to 497 |
| Passive observer | R = 100 | 1.95% to 3.86% | 391 to 771 |
| Passive observer | R = 300 | 1.58% to 2.07% | 632 to 828 |
| Content server | R = 1 | 2.34% to 7.30% | 236 to 737 |
| Content server | R = 100 | 2.14% to 3.83% | 429 to 765 |
| Content server | R = 300 | 1.40% to 2.16% | 560 to 864 |

The product rises with R from R = 100 to R = 300 for both vantages (point estimates).

**Basis.** Dry run: observer 3.13% [1.80%, 4.44%], 2.91% [2.02%, 3.42%], 1.83% [1.66%, 2.02%]; content server 4.82% [2.86%, 6.52%], 2.98% [2.25%, 3.49%], 1.78% [1.47%, 2.03%]. Products 316, 581 and 730 (observer) and 487, 597 and 712 (content server).

**Fails if** an accuracy lies outside its range, or a product at R = 300 is not above the same vantage's product at R = 100.

**Can fail.** Yes. The ranges are wide because the dry run has 6 runs per cell.

## 8. Cost

**Prediction.** On a 24-core workstation with 22 worker processes, the run phase, from the first run to the last, takes between 0.8 and 2.5 hours, and the whole command between 1.0 and 3.0 hours.

**Basis.** Dry run, on 2 worker processes sharing a 4-core machine with other jobs: the sum over every configuration and cell of the seconds one run takes (simulation, scoring and shuffle test) is 826 s, so 100 runs take about 82,600 worker-seconds, or 1.0 hour on 22 workers at the same speed per worker. R = 300 cells take 81% of it. Calibration (single process) took about 15 minutes, and the models about 1.5 minutes.

**Fails if** the run phase on 22 workers lies outside 0.8 to 2.5 hours, or the whole command outside 1.0 to 3.0 hours.

**Can fail.** Yes. Speed per worker on another machine and operating system is not measured.

## 9. Packet type revealed, main configuration

**Prediction.** The lead of the observer told the packet type over the pooled observer, in points: R = 1 −0.05 to +0.92; R = 100 −0.17 to +0.49; R = 300 −0.09 to +0.16.

**Basis.** Dry run: +0.43 [+0.09, +0.80], +0.16 [−0.11, +0.38], +0.04 [−0.07, +0.11].

**Fails if** a lead's point estimate lies outside its range.

**Can fail.** Yes.

## 10. Packet type revealed, credential path sets the record time

**Prediction.** Lead: R = 1 −0.98 to +0.45; R = 100 −0.28 to +0.28; R = 300 −0.16 to +0.16 points.

**Basis.** Dry run: −0.27 [−0.78, +0.27], +0.00 [−0.20, +0.22], +0.00 [−0.14, +0.09].

**Fails if** a lead's point estimate lies outside its range.

**Can fail.** Yes.

## 11. Packet type revealed, every hold off

**Prediction.** The typed and the pooled observer agree: in every cell the lead is 0.00 points and its interval is [0.00, 0.00].

**Basis.** Dry run: a lead of 0.000 with an interval of [0.000, 0.000] in all three cells. With every hold off, a capture's three packets leave together, so every packet type gives the same likelihood.

**Fails if** any cell's lead or interval differs from zero.

**Can fail.** Yes.

## 12. Packet type revealed, content paths set the record time

**Prediction.** The typed observer names the device more often than the pooled one in every cell: the lead's interval lies above zero. Leads: R = 1 +1.91 to +6.62; R = 100 +1.49 to +3.39; R = 300 +0.16 to +1.96 points.

**Basis.** Dry run: +4.27 [+2.68, +6.16], +2.44 [+1.80, +3.20], +1.06 [+0.37, +1.70]; ratios 1.51, 1.22 and 1.15.

**Fails if** a lead's interval includes zero or lies below it, or a lead's point estimate lies outside its range.

**Can fail.** Yes.

## 13. Packet type revealed, F content path sets the record time

**Prediction.** The lead's interval lies above zero in every cell. Leads: R = 1 +9.00 to +13.72; R = 100 +5.87 to +7.69; R = 300 +3.14 to +4.86 points.

**Basis.** Dry run: +11.36 [+9.75, +13.23], +6.78 [+6.10, +7.44], +4.00 [+3.42, +4.68]; ratios 3.34, 1.92 and 2.03.

**Fails if** a lead's interval includes zero or lies below it, or a lead's point estimate lies outside its range.

**Can fail.** Yes.

## Dropped

No reproduction item: E1's seeds are new, so no earlier cell is repeated decision by decision.
