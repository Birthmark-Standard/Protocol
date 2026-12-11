# Predictions for E6: the device decoy mechanism

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

Stage 1 was committed before any E6 run, the dry run included (commit `d2db74c`). Stage 2 (this version) adds, under each item, the dry run's result and numeric ranges. Its expectations are directional, recorded as given, and the dry run may contradict them. Stage 2 adds numeric ranges from the dry run; where the dry run contradicts a stage 1 expectation, the stage 1 text stays and the dry result is written beside it.

E6 asks whether a device-side decoy mechanism lowers the K-record attacker's rates at K = 5 and K = 10, and which part of the mechanism does it.

## The mechanism

1. Each device generates its own decoys under its own token. A decoy differs from a real submission only in that its content hash and metadata hash are random.
2. **Rule 1.** At least one decoy submission per clock hour, at a random time in that hour. If a real submission goes out first in that hour, the hour's decoy is skipped.
3. **Rule 2.** Partial decoy packets are mixed in with the device's traffic and queued at random with it, so decoy and real packets can come in any order. Three partial packets accompany each submission's three real packets. The hourly decoy carries its own partials the same way. A partial never creates a record.
4. Records publish in a batch on the hour. The registry stores a date only. The attacker sees the batch time and nothing finer.
5. Foundation decoy tokens stay as filler while few devices exist. That is the existing decoy population, so E6 keeps it.

## Parameters

| Parameter | Value | Reason |
|---|---|---|
| Configuration | The main configuration (`PREDICTIONS_E2.md`), D = 1,168.23 s from `sna/e_params.json`, not recalibrated. R = 1: real rate 1 / D and decoy rate 100 / D, times the law's scale. Address layer off (`addr_share` 1, `addr_pool` 1) | As decided |
| Identities | 1 real device and 100 decoy identities in every cell (`Config.real_devices`, `Config.decoy_sources`) | Rates kept, so the counts are unchanged |
| Capture laws | **W0**: the default rate, 3.08 captures an hour per identity. **low**: real and decoy rates × 1/6, 0.51 captures an hour per identity. **sess**: E3's W2mis (the real device always has sessions; decoy identities a lognormal multiple, sessions for 20%) | As decided |
| Rule 1 | `rule1`: for every identity, real and decoy alike, and every clock hour h of the horizon (time zero is 00:00; hour h is [3600 h, 3600 (h + 1)) s), a time u uniform in the hour. At u the identity sends a full decoy transaction under its own source id. With `rule1_skip` (default) the hour's decoy is skipped if the identity made a capture in [3600 h, u). A decoy identity's captures count as captures for the skip | As decided |
| Rule 2 | `partial_ratio` 1.0: 3 partial packets for every transaction an identity sends (captures and rule 1 decoys). Each is a first-hop packet on a leg drawn uniformly from Cred-1, ContA-1 and ContB-1, departing at the transaction's capture time plus the hold a real packet on that leg draws, with the real packets' size class and wire address. No later hop, no transaction, no record | As decided |
| Hourly batch | `reg_post_s` 3600 with `post_phase_zero`: records post at the hour's boundary after intake. Content servers still bundle on the 120 s registry-level schedule (`reg_bundle_s`), then the registry posts on the hour | As decided |
| Arms | **control**: no mechanism, posting every 120 s on a random phase, as E1 to E5. **r1**: rule 1 with skip, hourly batch. **r1exact**: rule 1 with skip, posting every 120 s. **r1noskip**: rule 1 without skip, hourly batch. **r12**: rules 1 and 2, hourly batch | As decided |
| Cells (11, R = 1) | W0: control, r1, r12. low: control, r1, r1exact, r1noskip, r12. sess: control, r1, r12 | As decided |
| Windows | W0 and sess: 233,645 s (64.9 h), 200 real records per run on average, as E2 to E5 at R = 1. low: 700,936 s (194.7 h), 100 real records per run on average (600 D) | At least 100 real records per run at the low law |
| Warm-up and cool-down | Control and r1exact: 2,616.75 s each (`e_params.json`). Hourly arms: 6,096.75 s each, the main configuration's plus 3,480 s, the most an hourly batch adds to a record's wait (3,600 − 120 s) | Computed, not measured: the hourly batch changes only the posting wait |
| Expected rule 1 decoys | With the skip, under Poisson captures at rate λ an hour, a share (1 − e^−λ) / λ of hours keeps its decoy: 0.31 decoys an hour per identity at W0 (the skip removes 69%), 0.78 at low (removes 22%). Without the skip, 1.00 | Arithmetic |
| Observers | All passive, at the address level (here an address is an identity) | |
| Naive observer | Each address's summed likelihood over its first-hop packets of the record time after each packet's departure (`attacks.compute`). Partial packets are first-hop packets on the wire and are scored like any other | As E2 to E5 |
| Rate-aware observer, counts fitted per cell | The naive scores plus the log probability that an address holds a real device given its count over the run's span (its first-hop packets / 3, partials included, rule 1 decoys included: what the wire shows), each class's count distribution fitted on 200 model runs of the same cell (its law and arm, the mechanism included), Gaussian kernel (Scott's bandwidth) | As E3, per cell |
| Capture-aware observer | As E3: an address's packets in time order grouped into captures of up to three packets within the longest spread on the model seeds; each capture scores the record once from the capture model; a K group decided over K distinct captures. It cannot tell partials from real packets | As E3 |
| Capture-distinct oracle | As E3, told the true captures: each capture's three real packets form one group. A partial belongs to no capture: each partial is a group of its own (`eexp.true_groups`). An upper bound, not an attacker | Stated here |
| Baseline observer | See "The baseline observer" below | New |
| Timing models | Built under each arm's posting schedule: the control and r1exact arms use the main configuration; the hourly arms use the main configuration with the hourly batch. Rules 1 and 2 are off in the model runs (they change no real packet's timing). Naive density from model seeds 1,990,000,000 (main) and 1,990,100,000 (hourly); capture models from 1,990,200,000 and 1,990,300,000; fitted counts from 1,990,400,000 (200 runs per cell) | An attacker knows the protocol |
| K | 1, 5, 10. Each K > 1 group: K consecutive real records of one device (stride 1, purity 1), as E3 | As decided |
| Truth, chance | As E2 and E3. Scored records: the real device's own captures that post in the window. A device's rule 1 decoys carry its source id but are never scored (`sim.real_capture`) | |
| Seeds | Evaluation: the first 8 bytes of SHA-256 of `sna-e6-eval|R=1|run=<run id>`, shifted right one bit. Dry run: 1,995,000,000 + 1,000 R + run id. Tie order: seed 19,600,000 with the run id. Every cell uses the same traffic seed for a given run id | New ranges (`tests/test_e6.py`) |
| Runs per cell | Dry run 40; full run 400, unless the dry run's cost is unreasonable | As decided |
| Lead | An observer's rate minus the naive observer's on the same records and groups, in points | |

### The baseline observer

For a record with public time u, the window is the naive observer's band of send times [u − y_max, u − y_min), where y_min and y_max are the ends of the support of the cell's naive density g. Its width is w = y_max − y_min. For each address a with a first-hop packet in the window:

- n_a: its first-hop packets in the window;
- N_a: its first-hop packets over the observed span [T0, T1], the first and last first-hop packets of the run;
- λ_a = max(N_a − n_a, 0.5) / max(T1 − T0 − w, w): its long-run packet rate, from its packets outside the window;
- μ_a = λ_a w: the packets it would put in the window by its own rate;
- m: the first-hop packets of one transaction, 3 plus its partial packets (3 in the control, r1, r1exact and r1noskip arms; 6 in the r12 arm).

Under H0 (a did not send the record's transaction) n_a is Poisson with mean μ_a; under H1 it is Poisson with mean μ_a + m. The score is the log likelihood ratio

  log LR_a = n_a log(1 + m / μ_a) − m.

The scores are treated as each address's log likelihood, as the naive observer's are (temperature fitted per run parity; a K group sums the calibrated log posteriors). Implementation: `e6.baseline_scores`.

## Sources of numbers

- **Stage 1:** no run. The expectations below are directional.
- **Stage 2:** the dry run, `results/E6_dry_run/`, 40 runs per cell on the dry-run seeds, at commit `d2db74c` (stage 1 committed): `python -m sna.e6 --out results/E6_dry_run --dry --runs 40 --workers 4`.

## Arithmetic used throughout

Stage 2 ranges as `PREDICTIONS_E2.md` and `PREDICTIONS_E3.md`: the dry rate (or lead) ± 2.58 times the combined standard error of the dry estimate and of a 400-run estimate. Each standard error comes from the dry run's cluster-bootstrap interval: its width / 3.92 for the dry run, and that × √(40 / 400) for the full run. Rate ranges are clipped to 0% and 100%; lead ranges are not. Where the dry run had no right decision (or no wrong one), the range is 0% to 3 / n (or 1 − 3 / n to 100%), with n the dry run's decisions.

**Directions.** "Above" and "below" mean the two 95% intervals lie wholly apart in that order. "Equal within the intervals" means the two intervals overlap. Every arm of a law uses the same traffic seeds, run by run.

## 1. Regression guard

**Stage 1 expectation.** The control at W0 reproduces `REFERENCE_R1` in `sna/reporte.py` (K = 1 4.67% [4.21, 5.18], K = 5 13.05% [11.92, 14.21], K = 10 51.44% [49.54, 53.42]), and the bit-for-bit tests pass. Can fail.

**Basis.** The W0 control is E2's control on new seeds and new models: the same configuration and observer.

**Fails if** the naive observer's interval at W0, control, does not overlap the reference interval at K = 1, 5 or 10, or a bit-for-bit test (`tests/test_e.py::test_defaults_give_the_run_bit_for_bit`, `tests/test_e6.py::test_written_out_defaults_give_the_run_bit_for_bit`) fails at the run's commit.

**Stage 2: the dry run and ranges.** Against the stage 1 expectation: the dry run agrees. The W0 control's interval overlaps the reference at K = 1, 5 and 10.

Dry run: K = 1: dry 4.53% [3.92%, 5.24%] against the reference [4.21%, 5.18%], overlapping; K = 5: dry 13.38% [12.12%, 14.60%] against the reference [11.92%, 14.21%], overlapping; K = 10: dry 51.92% [49.02%, 54.94%] against the reference [49.54%, 53.42%], overlapping.

| Cell | Observer | K | Dry run | Predicted (range) |
|---|---|---|---|---|
| W0, control | Naive | 1 | 4.53% [3.92%, 5.24%] | 4.53% (3.62% to 5.44%) |
| W0, control | Naive | 5 | 13.38% [12.12%, 14.60%] | 13.38% (11.66% to 15.09%) |
| W0, control | Naive | 10 | 51.92% [49.02%, 54.94%] | 51.92% (47.84% to 56.01%) |

**Stage 2 also fails if** a measured W0 control rate lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

## 2. Hourly batch removes the silence cue

**Stage 1 expectation.** At the low law, the rule 1 arm at exact times has higher naive K = 5 and K = 10 rates than the rule 1 arm with the hourly batch. Basis: with one decoy an hour, a 38-minute window holds a given decoy identity's packets only about 63% of the time, and the hourly batch widens the window to about 98 minutes. Can fail.

**Basis.** As stated in the expectation.

**Fails if** at the low law the naive rate of r1exact is not above r1's at K = 5 or at K = 10.

**Stage 2: the dry run and ranges.** Against the stage 1 expectation: the dry run agrees. At the low law, rule 1 at exact times is above rule 1 with the batch at K = 5 and K = 10.

Dry run: K = 5: exact times 86.58% against the batch 18.99%, above; K = 10: exact times 100.00% against the batch 49.35%, above.

| Cell | Observer | K | Dry run | Predicted (range) |
|---|---|---|---|---|
| low, r1exact | Naive | 5 | 86.58% [84.12%, 88.92%] | 86.58% (83.27% to 89.89%) |
| low, r1 | Naive | 5 | 18.99% [15.82%, 22.36%] | 18.99% (14.47% to 23.50%) |
| low, r1exact | Naive | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% |
| low, r1 | Naive | 10 | 49.35% [43.93%, 54.69%] | 49.35% (41.93% to 56.78%) |

**Stage 2 also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

## 3. The mechanism lowers the naive observer's K = 5 and K = 10

**Stage 1 expectation.** At W0 and low, the rule 1 arm with the batch is below the control. A rough hand estimate puts K = 10 near 10% at W0 from the batch alone. Treat that number as a guess; the dry run replaces it. Can fail.

**Basis.** As stated in the expectation. The 10% figure is a guess and is not judged.

**Fails if** at W0 or at low the naive rate of r1 is not below the control's at K = 5 or at K = 10.

**Stage 2: the dry run and ranges.** Against the stage 1 expectation: the dry run agrees. Rule 1 with the batch is below the control at W0 and low, K = 5 and K = 10. At W0, K = 10, the dry rate is 3.07%, against the stage 1 guess of about 10%.

Dry run: W0, K = 5: rule 1 with the batch 2.84% against the control 13.38%, below; W0, K = 10: rule 1 with the batch 3.07% against the control 51.92%, below; low, K = 5: rule 1 with the batch 18.99% against the control 99.37%, below; low, K = 10: rule 1 with the batch 49.35% against the control 100.00%, below.

| Cell | Observer | K | Dry run | Predicted (range) |
|---|---|---|---|---|
| W0, control | Naive | 5 | 13.38% [12.12%, 14.60%] | 13.38% (11.66% to 15.09%) |
| W0, r1 | Naive | 5 | 2.84% [1.89%, 3.86%], unstable | 2.84% (1.49% to 4.20%) |
| W0, control | Naive | 10 | 51.92% [49.02%, 54.94%] | 51.92% (47.84% to 56.01%) |
| W0, r1 | Naive | 10 | 3.07% [1.93%, 4.29%], unstable | 3.07% (1.44% to 4.69%) |
| low, control | Naive | 5 | 99.37% [98.84%, 99.87%], unstable | 99.37% (98.65% to 100.00%) |
| low, r1 | Naive | 5 | 18.99% [15.82%, 22.36%] | 18.99% (14.47% to 23.50%) |
| low, control | Naive | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% |
| low, r1 | Naive | 10 | 49.35% [43.93%, 54.69%] | 49.35% (41.93% to 56.78%) |

**Stage 2 also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

## 4. The skip

**Stage 1 expectation.** At the low law, the arm with the skip has a naive K = 1 rate no higher than the arm without it. Basis: the skip removes the extra submission in about half of single captures. Caveat: a regular schedule has less background variance, so the net effect could be nil. Can fail.

**Basis.** As stated in the expectation. By the arithmetic in the parameters, the skip removes 22% of the hourly decoys at the low law (0.78 an hour kept, against 1.00).

**Fails if** at the low law the naive K = 1 rate of r1 (with the skip) is above r1noskip's.

**Stage 2: the dry run and ranges.** Against the stage 1 expectation: the dry run agrees. With the skip the naive K = 1 rate is not higher than without it; the two are within each other's intervals.

Dry run: with the skip 4.05%, without it 3.97%, within.

| Cell | Observer | K | Dry run | Predicted (range) |
|---|---|---|---|---|
| low, r1 | Naive | 1 | 4.05% [3.12%, 5.11%] | 4.05% (2.67% to 5.42%) |
| low, r1noskip | Naive | 1 | 3.97% [2.93%, 5.12%] | 3.97% (2.46% to 5.48%) |

**Stage 2 also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

## 5. Rule 2

**Stage 1 expectation.** The naive and rate-aware observers' rates with rules 1 and 2 equal the rule 1 arm's within the intervals, because partials on every submission scale the clue and the background together. The capture-aware observer's K rates fall below the rule 1 arm's, because partials break its grouping of three packets into captures. The oracle, told the true captures, falls less or not at all. Can fail.

**Basis.** As stated in the expectation.

**Fails if**, at any law (W0, low, sess):
- the naive or the fitted rate-aware observer's interval in r12 does not overlap r1's, at K = 1, 5 or 10; or
- the capture-aware observer's rate in r12 is not below r1's at K = 5 or at K = 10; or
- the oracle's fall from r1 to r12 (r1 minus r12, in points) is larger than the capture-aware observer's, at K = 5 or at K = 10.

**Stage 2: the dry run and ranges.** Against the stage 1 expectation: the dry run agrees in part. The naive and fitted rate-aware observers with rules 1 and 2 overlap rule 1 at every law and K, as expected. The capture-aware observer is below rule 1 at W0 (K = 10) and low (K = 5 and 10), but within at W0 (K = 5) and at sess (K = 5 and 10). The oracle falls more than the capture-aware observer at W0 (K = 5) and low (K = 10).

Dry run, rules 1 and 2 against rule 1:

- **W0**: naive overlaps at every K; rate-aware, fitted overlaps at every K; K = 5: capture-aware 2.27% against 2.40% (within; falls +0.13 points), oracle falls +0.76 points (more than the capture-aware); K = 10: capture-aware 2.17% against 7.16% (below; falls +4.99 points), oracle falls +4.09 points (less than or as much as the capture-aware).
- **low**: naive overlaps at every K; rate-aware, fitted overlaps at every K; K = 5: capture-aware 5.32% against 11.65% (below; falls +6.33 points), oracle falls +5.44 points (less than or as much as the capture-aware); K = 10: capture-aware 11.89% against 37.21% (below; falls +25.32 points), oracle falls +28.94 points (more than the capture-aware).
- **sess**: naive overlaps at every K; rate-aware, fitted overlaps at every K; K = 5: capture-aware 4.00% against 5.32% (within; falls +1.31 points), oracle falls +1.00 points (less than or as much as the capture-aware); K = 10: capture-aware 4.29% against 5.18% (within; falls +0.88 points), oracle falls +0.13 points (less than or as much as the capture-aware).

| Cell | Observer | K | Dry run | Predicted (range) |
|---|---|---|---|---|
| W0, r1 | Naive | 1 | 2.95% [1.99%, 3.94%] | 2.95% (1.60% to 4.30%) |
| W0, r12 | Naive | 1 | 2.69% [1.77%, 3.66%] | 2.69% (1.38% to 3.99%) |
| W0, r1 | Naive | 5 | 2.84% [1.89%, 3.86%], unstable | 2.84% (1.49% to 4.20%) |
| W0, r12 | Naive | 5 | 2.72% [1.77%, 3.73%], unstable | 2.72% (1.37% to 4.07%) |
| W0, r1 | Naive | 10 | 3.07% [1.93%, 4.29%], unstable | 3.07% (1.44% to 4.69%) |
| W0, r12 | Naive | 10 | 2.94% [1.68%, 4.30%], unstable | 2.94% (1.13% to 4.75%) |
| W0, r1 | Rate-aware, fitted | 1 | 2.29% [1.21%, 3.49%] | 2.29% (0.72% to 3.86%) |
| W0, r12 | Rate-aware, fitted | 1 | 2.10% [1.14%, 3.15%] | 2.10% (0.72% to 3.49%) |
| W0, r1 | Rate-aware, fitted | 5 | 2.34% [1.29%, 3.43%], unstable | 2.34% (0.86% to 3.81%) |
| W0, r12 | Rate-aware, fitted | 5 | 2.21% [1.27%, 3.28%], unstable | 2.21% (0.82% to 3.60%) |
| W0, r1 | Rate-aware, fitted | 10 | 2.56% [1.29%, 4.04%], unstable | 2.56% (0.66% to 4.46%) |
| W0, r12 | Rate-aware, fitted | 10 | 2.56% [1.30%, 3.94%], unstable | 2.56% (0.73% to 4.38%) |
| W0, r1 | Capture-aware | 1 | 2.74% [1.80%, 3.78%] | 2.74% (1.37% to 4.11%) |
| W0, r12 | Capture-aware | 1 | 2.69% [1.84%, 3.66%] | 2.69% (1.43% to 3.95%) |
| W0, r1 | Capture-aware | 5 | 2.40% [1.53%, 3.38%], unstable | 2.40% (1.12% to 3.68%) |
| W0, r12 | Capture-aware | 5 | 2.27% [1.53%, 2.98%], unstable | 2.27% (1.27% to 3.28%) |
| W0, r1 | Capture-aware | 10 | 7.16% [5.52%, 8.78%] | 7.16% (4.91% to 9.41%) |
| W0, r12 | Capture-aware | 10 | 2.17% [1.15%, 3.26%], unstable | 2.17% (0.72% to 3.63%) |
| W0, r1 | Oracle | 1 | 2.88% [1.80%, 4.02%] | 2.88% (1.35% to 4.41%) |
| W0, r12 | Oracle | 1 | 2.58% [1.72%, 3.53%] | 2.58% (1.33% to 3.83%) |
| W0, r1 | Oracle | 5 | 2.21% [1.39%, 3.02%], unstable | 2.21% (1.09% to 3.34%) |
| W0, r12 | Oracle | 5 | 1.45% [0.77%, 2.16%], unstable | 1.45% (0.49% to 2.41%) |
| W0, r1 | Oracle | 10 | 6.01% [4.47%, 7.61%], unstable | 6.01% (3.84% to 8.18%) |
| W0, r12 | Oracle | 10 | 1.92% [1.02%, 2.98%], unstable | 1.92% (0.57% to 3.27%) |
| low, r1 | Naive | 1 | 4.05% [3.12%, 5.11%] | 4.05% (2.67% to 5.42%) |
| low, r12 | Naive | 1 | 4.20% [3.22%, 5.22%] | 4.20% (2.81% to 5.58%) |
| low, r1 | Naive | 5 | 18.99% [15.82%, 22.36%] | 18.99% (14.47% to 23.50%) |
| low, r12 | Naive | 5 | 19.11% [15.94%, 22.67%] | 19.11% (14.47% to 23.76%) |
| low, r1 | Naive | 10 | 49.35% [43.93%, 54.69%] | 49.35% (41.93% to 56.78%) |
| low, r12 | Naive | 10 | 49.87% [44.58%, 54.81%] | 49.87% (42.82% to 56.93%) |
| low, r1 | Rate-aware, fitted | 1 | 3.10% [2.04%, 4.36%] | 3.10% (1.50% to 4.71%) |
| low, r12 | Rate-aware, fitted | 1 | 3.40% [2.13%, 4.91%] | 3.40% (1.48% to 5.32%) |
| low, r1 | Rate-aware, fitted | 5 | 8.35% [5.22%, 12.55%] | 8.35% (3.29% to 13.42%) |
| low, r12 | Rate-aware, fitted | 5 | 7.85% [4.80%, 11.95%] | 7.85% (2.91% to 12.78%) |
| low, r1 | Rate-aware, fitted | 10 | 14.21% [9.39%, 20.20%] | 14.21% (6.75% to 21.68%) |
| low, r12 | Rate-aware, fitted | 10 | 14.21% [9.32%, 20.10%] | 14.21% (6.77% to 21.66%) |
| low, r1 | Capture-aware | 1 | 5.14% [4.12%, 6.20%] | 5.14% (3.70% to 6.58%) |
| low, r12 | Capture-aware | 1 | 4.25% [3.24%, 5.37%] | 4.25% (2.78% to 5.71%) |
| low, r1 | Capture-aware | 5 | 11.65% [9.33%, 14.10%] | 11.65% (8.35% to 14.94%) |
| low, r12 | Capture-aware | 5 | 5.32% [3.70%, 7.04%], unstable | 5.32% (3.02% to 7.62%) |
| low, r1 | Capture-aware | 10 | 37.21% [32.11%, 42.07%] | 37.21% (30.34% to 44.08%) |
| low, r12 | Capture-aware | 10 | 11.89% [8.33%, 15.45%], unstable | 11.89% (6.98% to 16.80%) |
| low, r1 | Oracle | 1 | 4.72% [3.64%, 5.75%] | 4.72% (3.26% to 6.17%) |
| low, r12 | Oracle | 1 | 4.27% [3.34%, 5.26%] | 4.27% (2.95% to 5.60%) |
| low, r1 | Oracle | 5 | 11.01% [8.85%, 13.23%] | 11.01% (7.99% to 14.03%) |
| low, r12 | Oracle | 5 | 5.57% [3.90%, 7.41%], unstable | 5.57% (3.15% to 7.99%) |
| low, r1 | Oracle | 10 | 37.73% [32.64%, 42.75%] | 37.73% (30.75% to 44.71%) |
| low, r12 | Oracle | 10 | 8.79% [6.12%, 11.57%], unstable | 8.79% (5.03% to 12.55%) |
| sess, r1 | Naive | 1 | 4.95% [3.05%, 7.31%] | 4.95% (2.01% to 7.90%) |
| sess, r12 | Naive | 1 | 4.78% [2.74%, 7.03%] | 4.78% (1.82% to 7.74%) |
| sess, r1 | Naive | 5 | 4.32% [2.50%, 6.27%] | 4.32% (1.71% to 6.92%) |
| sess, r12 | Naive | 5 | 4.19% [2.24%, 6.45%] | 4.19% (1.28% to 7.10%) |
| sess, r1 | Naive | 10 | 3.54% [1.78%, 5.73%], unstable | 3.54% (0.81% to 6.26%) |
| sess, r12 | Naive | 10 | 3.54% [1.85%, 5.69%], unstable | 3.54% (0.89% to 6.18%) |
| sess, r1 | Rate-aware, fitted | 1 | 28.55% [25.25%, 31.86%] | 28.55% (23.99% to 33.11%) |
| sess, r12 | Rate-aware, fitted | 1 | 28.51% [25.03%, 31.83%] | 28.51% (23.82% to 33.20%) |
| sess, r1 | Rate-aware, fitted | 5 | 29.39% [25.51%, 33.01%] | 29.39% (24.22% to 34.57%) |
| sess, r12 | Rate-aware, fitted | 5 | 29.46% [25.71%, 32.94%] | 29.46% (24.47% to 34.44%) |
| sess, r1 | Rate-aware, fitted | 10 | 31.19% [26.44%, 35.94%] | 31.19% (24.63% to 37.74%) |
| sess, r12 | Rate-aware, fitted | 10 | 31.44% [26.72%, 35.71%] | 31.44% (25.23% to 37.64%) |
| sess, r1 | Capture-aware | 1 | 5.19% [2.93%, 7.95%] | 5.19% (1.73% to 8.65%) |
| sess, r12 | Capture-aware | 1 | 5.16% [2.85%, 7.74%] | 5.16% (1.79% to 8.54%) |
| sess, r1 | Capture-aware | 5 | 5.32% [3.60%, 7.29%] | 5.32% (2.77% to 7.86%) |
| sess, r12 | Capture-aware | 5 | 4.00% [2.23%, 6.03%] | 4.00% (1.37% to 6.63%) |
| sess, r1 | Capture-aware | 10 | 5.18% [3.18%, 7.45%], unstable | 5.18% (2.23% to 8.12%) |
| sess, r12 | Capture-aware | 10 | 4.29% [2.40%, 6.31%], unstable | 4.29% (1.59% to 6.99%) |
| sess, r1 | Oracle | 1 | 4.64% [2.61%, 7.10%] | 4.64% (1.54% to 7.74%) |
| sess, r12 | Oracle | 1 | 4.90% [2.86%, 7.14%] | 4.90% (1.95% to 7.86%) |
| sess, r1 | Oracle | 5 | 4.82% [3.04%, 6.84%] | 4.82% (2.19% to 7.44%) |
| sess, r12 | Oracle | 5 | 3.81% [2.11%, 5.84%] | 3.81% (1.24% to 6.39%) |
| sess, r1 | Oracle | 10 | 4.17% [2.52%, 6.13%], unstable | 4.17% (1.67% to 6.66%) |
| sess, r12 | Oracle | 10 | 4.04% [2.43%, 5.81%], unstable | 4.04% (1.71% to 6.37%) |

**Stage 2 also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

## 6. Sessions stay exposed

**Stage 1 expectation.** At the sess law, every arm's K = 1 rate is above chance, and no arm brings it to chance. Can fail.

**Basis.** As stated in the expectation. Under W2mis the real device always has sessions and most decoy identities have none (E3: 11.25% against 1.40% chance for the naive observer).

**Fails if** at the sess law, in any arm, the naive observer's K = 1 interval does not lie wholly above its chance rate. The other observers are reported and not judged.

**Stage 2: the dry run and ranges.** Against the stage 1 expectation: the dry run agrees. At sess, the naive K = 1 rate lies above chance in every arm.

Dry run: control 12.77% [10.49%, 15.03%] against chance 1.38%, above; r1 4.95% [3.05%, 7.31%] against chance 0.99%, above; r12 4.78% [2.74%, 7.03%] against chance 0.99%, above.

| Cell | Observer | K | Dry run | Chance | Predicted (range) |
|---|---|---|---|---|---|
| sess, control | Naive | 1 | 12.77% [10.49%, 15.03%] | 1.38% | 12.77% (9.64% to 15.90%) |
| sess, r1 | Naive | 1 | 4.95% [3.05%, 7.31%] | 0.99% | 4.95% (2.01% to 7.90%) |
| sess, r12 | Naive | 1 | 4.78% [2.74%, 7.03%] | 0.99% | 4.78% (1.82% to 7.74%) |

**Stage 2 also fails if** the measured rate lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

## 7. Baseline observer (open)

**Stage 1 expectation.** At W0 and low it equals the naive observer within the intervals, because every identity has the same rate. At sess it is open. If it beats the naive observer in the mechanism arms, report that first: the mechanism's protection came from heterogeneity and not from cancellation.

**Basis.** As stated in the expectation. The formula is given above, under "The baseline observer".

**Fails if** at W0 or low, in any arm, the baseline observer's interval does not overlap the naive observer's at K = 1, 5 or 10. At sess: not judged.

**Reporting rule.** If in any mechanism arm (r1, r1exact, r1noskip, r12) at any law the baseline observer's rate lies above the naive observer's (intervals wholly apart) at K = 1, 5 or 10, the E6 results state that first.

**Stage 2: the dry run and ranges.** Against the stage 1 expectation: the dry run contradicts it. At W0 and low the baseline observer is not equal to the naive observer: it is below it, intervals apart, in 13 of the 24 law, arm and K combinations. At sess, in both mechanism arms (r1 and r12) and at every K, the baseline observer is above the naive observer, intervals apart: about 20% against 3.5% to 5.0%. By the reporting rule this comes first in the results: in the dry run the mechanism's protection at sess comes from heterogeneity and not from cancellation.

Dry run, W0 and low: W0, control, K = 5: baseline 3.60% against naive 13.38%, not overlapping; W0, control, K = 10: baseline 7.18% against naive 51.92%, not overlapping; low, control, K = 1: baseline 7.88% against naive 11.60%, not overlapping; low, control, K = 5: baseline 87.72% against naive 99.37%, not overlapping; low, r1, K = 5: baseline 8.99% against naive 18.99%, not overlapping; low, r1, K = 10: baseline 22.48% against naive 49.35%, not overlapping; low, r1exact, K = 1: baseline 6.76% against naive 10.21%, not overlapping; low, r1exact, K = 5: baseline 40.76% against naive 86.58%, not overlapping; low, r1exact, K = 10: baseline 88.43% against naive 100.00%, not overlapping; low, r1noskip, K = 5: baseline 10.25% against naive 22.28%, not overlapping; low, r1noskip, K = 10: baseline 30.75% against naive 60.21%, not overlapping; low, r12, K = 5: baseline 9.49% against naive 19.11%, not overlapping; low, r12, K = 10: baseline 22.48% against naive 49.87%, not overlapping.

Dry run, baseline above the naive observer in a mechanism arm: sess, r1, K = 1: baseline 19.88% against naive 4.95%; sess, r1, K = 5: baseline 21.01% against naive 4.32%; sess, r1, K = 10: baseline 22.35% against naive 3.54%; sess, r12, K = 1: baseline 20.09% against naive 4.78%; sess, r12, K = 5: baseline 20.95% against naive 4.19%; sess, r12, K = 10: baseline 22.22% against naive 3.54%.

| Cell | K | Baseline, dry run | Baseline, predicted | Naive, dry run | Lead over naive, predicted |
|---|---|---|---|---|---|
| W0, control | 1 | 3.33% [2.65%, 4.05%] | 3.33% (2.37% to 4.30%) | 4.53% [3.92%, 5.24%] | -1.20 (-2.17 to -0.23) |
| W0, control | 5 | 3.60% [2.79%, 4.42%] | 3.60% (2.47% to 4.72%) | 13.38% [12.12%, 14.60%] | -9.78 (-11.51 to -8.05) |
| W0, control | 10 | 7.18% [5.73%, 8.63%] | 7.18% (5.17% to 9.19%) | 51.92% [49.02%, 54.94%] | -44.74 (-48.73 to -40.76) |
| W0, r1 | 1 | 2.30% [1.44%, 3.26%] | 2.30% (1.04% to 3.56%) | 2.95% [1.99%, 3.94%] | -0.65 (-1.79 to +0.49) |
| W0, r1 | 5 | 2.40% [1.46%, 3.50%], unstable | 2.40% (0.99% to 3.81%) | 2.84% [1.89%, 3.86%], unstable | -0.44 (-1.78 to +0.89) |
| W0, r1 | 10 | 2.17% [1.03%, 3.48%], unstable | 2.17% (0.48% to 3.87%) | 3.07% [1.93%, 4.29%], unstable | -0.90 (-2.85 to +1.06) |
| W0, r12 | 1 | 2.26% [1.40%, 3.16%] | 2.26% (1.05% to 3.48%) | 2.69% [1.77%, 3.66%] | -0.43 (-1.45 to +0.60) |
| W0, r12 | 5 | 2.40% [1.53%, 3.40%], unstable | 2.40% (1.11% to 3.69%) | 2.72% [1.77%, 3.73%], unstable | -0.32 (-1.62 to +0.98) |
| W0, r12 | 10 | 2.30% [1.16%, 3.67%], unstable | 2.30% (0.57% to 4.04%) | 2.94% [1.68%, 4.30%], unstable | -0.64 (-2.60 to +1.32) |
| low, control | 1 | 7.88% [6.47%, 9.44%] | 7.88% (5.83% to 9.92%) | 11.60% [10.42%, 12.76%] | -3.72 (-5.78 to -1.65) |
| low, control | 5 | 87.72% [85.38%, 90.09%] | 87.72% (84.47% to 90.97%) | 99.37% [98.84%, 99.87%], unstable | -11.65 (-14.69 to -8.60) |
| low, control | 10 | 99.74% [99.23%, 100.00%], unstable | 99.74% (99.21% to 100.00%) | 100.00% [100.00%, 100.00%], unstable | -0.26 (-0.79 to +0.28) |
| low, r1 | 1 | 4.15% [3.14%, 5.35%] | 4.15% (2.63% to 5.67%) | 4.05% [3.12%, 5.11%] | +0.10 (-1.81 to +2.01) |
| low, r1 | 5 | 8.99% [7.07%, 10.94%] | 8.99% (6.31% to 11.66%) | 18.99% [15.82%, 22.36%] | -10.00 (-13.96 to -6.04) |
| low, r1 | 10 | 22.48% [19.23%, 25.91%] | 22.48% (17.87% to 27.09%) | 49.35% [43.93%, 54.69%] | -26.87 (-35.43 to -18.32) |
| low, r1exact | 1 | 6.76% [5.77%, 7.74%] | 6.76% (5.40% to 8.13%) | 10.21% [9.17%, 11.30%] | -3.44 (-4.95 to -1.93) |
| low, r1exact | 5 | 40.76% [36.93%, 44.97%] | 40.76% (35.21% to 46.31%) | 86.58% [84.12%, 88.92%] | -45.82 (-51.85 to -39.79) |
| low, r1exact | 10 | 88.43% [85.50%, 91.26%], unstable | 88.43% (84.46% to 92.41%) | 100.00% [100.00%, 100.00%], unstable | -11.57 (-15.61 to -7.52) |
| low, r1noskip | 1 | 3.40% [2.32%, 4.66%] | 3.40% (1.79% to 5.02%) | 3.97% [2.93%, 5.12%] | -0.57 (-2.16 to +1.02) |
| low, r1noskip | 5 | 10.25% [8.34%, 12.42%] | 10.25% (7.44% to 13.07%) | 22.28% [19.16%, 25.44%] | -12.03 (-15.92 to -8.13) |
| low, r1noskip | 10 | 30.75% [25.78%, 35.49%] | 30.75% (24.04% to 37.45%) | 60.21% [54.17%, 66.15%] | -29.46 (-38.69 to -20.22) |
| low, r12 | 1 | 4.25% [3.20%, 5.42%] | 4.25% (2.72% to 5.78%) | 4.20% [3.22%, 5.22%] | +0.05 (-1.95 to +2.05) |
| low, r12 | 5 | 9.49% [7.40%, 11.77%] | 9.49% (6.47% to 12.51%) | 19.11% [15.94%, 22.67%] | -9.62 (-13.88 to -5.36) |
| low, r12 | 10 | 22.48% [18.96%, 25.92%] | 22.48% (17.68% to 27.28%) | 49.87% [44.58%, 54.81%] | -27.39 (-35.48 to -19.30) |
| sess, control | 1 | 21.65% [19.12%, 24.16%] | 21.65% (18.17% to 25.13%) | 12.77% [10.49%, 15.03%] | +8.88 (+6.51 to +11.24) |
| sess, control | 5 | 23.62% [21.08%, 26.12%] | 23.62% (20.14% to 27.11%) | 12.03% [9.73%, 14.23%] | +11.59 (+8.87 to +14.31) |
| sess, control | 10 | 31.20% [28.02%, 34.01%] | 31.20% (27.07% to 35.34%) | 11.65% [9.07%, 14.25%] | +19.55 (+15.83 to +23.27) |
| sess, r1 | 1 | 19.88% [17.17%, 22.40%] | 19.88% (16.27% to 23.49%) | 4.95% [3.05%, 7.31%] | +14.92 (+10.69 to +19.15) |
| sess, r1 | 5 | 21.01% [18.42%, 23.47%] | 21.01% (17.53% to 24.50%) | 4.32% [2.50%, 6.27%] | +16.70 (+12.83 to +20.56) |
| sess, r1 | 10 | 22.35% [19.34%, 25.18%] | 22.35% (18.32% to 26.38%) | 3.54% [1.78%, 5.73%], unstable | +18.81 (+14.71 to +22.91) |
| sess, r12 | 1 | 20.09% [17.42%, 22.62%] | 20.09% (16.50% to 23.67%) | 4.78% [2.74%, 7.03%] | +15.31 (+11.12 to +19.49) |
| sess, r12 | 5 | 20.95% [18.20%, 23.59%] | 20.95% (17.23% to 24.67%) | 4.19% [2.24%, 6.45%] | +16.76 (+12.80 to +20.72) |
| sess, r12 | 10 | 22.22% [19.48%, 25.15%] | 22.22% (18.31% to 26.14%) | 3.54% [1.85%, 5.69%], unstable | +18.69 (+14.10 to +23.27) |

**Stage 2 also fails if** a measured baseline rate lies outside its range (at every law, sess included; the stage 1 direction at sess stays open). A row unstable in the full run is reported and not judged.

**Can fail.** Yes, at W0 and low.

## Stage 2: in flight and traffic per cell (dry run)

Means per run over the dry run's 40 runs. In flight over the scored window. D is not recalibrated: under the hourly batch a record waits up to an hour longer, so more transactions are in flight at the same rates.

| Cell | Real in flight | Device's rule 1 decoys in flight | Decoy population in flight | Real captures per run | Rule 1 decoys per run | Partial packets per run | Scored records per run |
|---|---|---|---|---|---|---|---|
| W0, control | 0.990 | 0.000 | 99.59 | 204.9 | 0 | 0 | 200.2 |
| W0, r1 | 2.480 | 0.263 | 273.76 | 210.8 | 2151 | 0 | 199.8 |
| W0, r12 | 2.480 | 0.263 | 273.76 | 210.8 | 2151 | 70371 | 199.8 |
| low, control | 0.167 | 0.000 | 16.62 | 101.4 | 0 | 0 | 100.9 |
| low, r1 | 0.420 | 0.627 | 103.78 | 102.4 | 15635 | 0 | 100.7 |
| low, r1exact | 0.167 | 0.250 | 41.82 | 101.4 | 15479 | 0 | 100.9 |
| low, r1noskip | 0.420 | 0.806 | 122.04 | 102.4 | 20008 | 0 | 100.7 |
| low, r12 | 0.420 | 0.627 | 103.78 | 102.4 | 15635 | 77840 | 100.7 |
| sess, control | 1.012 | 0.000 | 99.18 | 210.4 | 0 | 0 | 204.2 |
| sess, r1 | 2.497 | 0.305 | 284.68 | 212.8 | 3116 | 0 | 201.8 |
| sess, r12 | 2.497 | 0.305 | 284.68 | 212.8 | 3116 | 73218 | 201.8 |

## Stage 2: cost

The dry run took 28.3 minutes on 4 worker processes (Linux): 15.7 minutes for the models (the timing and capture models, then the fitted count models, 200 runs per cell) and 8.3 minutes for the 440 runs. One run of every cell takes 32 worker-seconds.

| Cell | Simulation, s per run | Scoring, s per run |
|---|---|---|
| W0, control | 1.7 | 0.9 |
| W0, r1 | 2.1 | 0.8 |
| W0, r12 | 2.1 | 1.2 |
| low, control | 0.7 | 0.6 |
| low, r1 | 2.1 | 0.8 |
| low, r1exact | 2.1 | 0.8 |
| low, r1noskip | 2.5 | 1.0 |
| low, r12 | 2.3 | 1.3 |
| sess, control | 1.7 | 0.9 |
| sess, r1 | 2.3 | 0.8 |
| sess, r12 | 2.1 | 1.4 |

The full run, 400 runs per cell: about 54 minutes of runs on 4 workers, plus about 16 minutes for the models, about 70 minutes in all on this machine. 400 runs per cell stand.

## Stage 2: every cell, observer and K

The dry run and the predicted range of every rate, with the lead over the naive observer. The items above use these rows.

| Cell | Observer | K | Dry run | Predicted (range) | Lead over naive, predicted |
|---|---|---|---|---|---|
| W0, control | Naive | 1 | 4.53% [3.92%, 5.24%] | 4.53% (3.62% to 5.44%) | - |
| W0, control | Naive | 5 | 13.38% [12.12%, 14.60%] | 13.38% (11.66% to 15.09%) | - |
| W0, control | Naive | 10 | 51.92% [49.02%, 54.94%] | 51.92% (47.84% to 56.01%) | - |
| W0, control | Rate-aware, fitted | 1 | 3.66% [2.92%, 4.44%] | 3.66% (2.61% to 4.71%) | -0.87 (-1.69 to -0.06) |
| W0, control | Rate-aware, fitted | 5 | 10.16% [8.41%, 11.85%] | 10.16% (7.78% to 12.54%) | -3.22 (-5.74 to -0.69) |
| W0, control | Rate-aware, fitted | 10 | 40.64% [35.43%, 45.75%] | 40.64% (33.52% to 47.77%) | -11.28 (-17.81 to -4.75) |
| W0, control | Capture-aware | 1 | 4.73% [4.12%, 5.41%] | 4.73% (3.84% to 5.63%) | +0.20 (-0.37 to +0.77) |
| W0, control | Capture-aware | 5 | 29.40% [26.90%, 32.19%] | 29.40% (25.75% to 33.05%) | +16.03 (+12.75 to +19.30) |
| W0, control | Capture-aware | 10 | 89.23% [87.25%, 91.22%] | 89.23% (86.49% to 91.97%) | +37.31 (+32.78 to +41.84) |
| W0, control | Oracle | 1 | 4.91% [4.29%, 5.53%] | 4.91% (4.05% to 5.77%) | +0.37 (-0.23 to +0.98) |
| W0, control | Oracle | 5 | 33.19% [30.68%, 35.77%] | 33.19% (29.68% to 36.70%) | +19.81 (+16.26 to +23.36) |
| W0, control | Oracle | 10 | 90.64% [88.59%, 92.51%] | 90.64% (87.94% to 93.35%) | +38.72 (+34.12 to +43.32) |
| W0, control | Baseline | 1 | 3.33% [2.65%, 4.05%] | 3.33% (2.37% to 4.30%) | -1.20 (-2.17 to -0.23) |
| W0, control | Baseline | 5 | 3.60% [2.79%, 4.42%] | 3.60% (2.47% to 4.72%) | -9.78 (-11.51 to -8.05) |
| W0, control | Baseline | 10 | 7.18% [5.73%, 8.63%] | 7.18% (5.17% to 9.19%) | -44.74 (-48.73 to -40.76) |
| W0, r1 | Naive | 1 | 2.95% [1.99%, 3.94%] | 2.95% (1.60% to 4.30%) | - |
| W0, r1 | Naive | 5 | 2.84% [1.89%, 3.86%], unstable | 2.84% (1.49% to 4.20%) | - |
| W0, r1 | Naive | 10 | 3.07% [1.93%, 4.29%], unstable | 3.07% (1.44% to 4.69%) | - |
| W0, r1 | Rate-aware, fitted | 1 | 2.29% [1.21%, 3.49%] | 2.29% (0.72% to 3.86%) | -0.66 (-1.57 to +0.25) |
| W0, r1 | Rate-aware, fitted | 5 | 2.34% [1.29%, 3.43%], unstable | 2.34% (0.86% to 3.81%) | -0.51 (-1.48 to +0.47) |
| W0, r1 | Rate-aware, fitted | 10 | 2.56% [1.29%, 4.04%], unstable | 2.56% (0.66% to 4.46%) | -0.51 (-2.19 to +1.17) |
| W0, r1 | Capture-aware | 1 | 2.74% [1.80%, 3.78%] | 2.74% (1.37% to 4.11%) | -0.21 (-0.85 to +0.43) |
| W0, r1 | Capture-aware | 5 | 2.40% [1.53%, 3.38%], unstable | 2.40% (1.12% to 3.68%) | -0.44 (-1.97 to +1.09) |
| W0, r1 | Capture-aware | 10 | 7.16% [5.52%, 8.78%] | 7.16% (4.91% to 9.41%) | +4.09 (+2.20 to +5.99) |
| W0, r1 | Oracle | 1 | 2.88% [1.80%, 4.02%] | 2.88% (1.35% to 4.41%) | -0.08 (-0.90 to +0.75) |
| W0, r1 | Oracle | 5 | 2.21% [1.39%, 3.02%], unstable | 2.21% (1.09% to 3.34%) | -0.63 (-2.16 to +0.90) |
| W0, r1 | Oracle | 10 | 6.01% [4.47%, 7.61%], unstable | 6.01% (3.84% to 8.18%) | +2.94 (+0.54 to +5.34) |
| W0, r1 | Baseline | 1 | 2.30% [1.44%, 3.26%] | 2.30% (1.04% to 3.56%) | -0.65 (-1.79 to +0.49) |
| W0, r1 | Baseline | 5 | 2.40% [1.46%, 3.50%], unstable | 2.40% (0.99% to 3.81%) | -0.44 (-1.78 to +0.89) |
| W0, r1 | Baseline | 10 | 2.17% [1.03%, 3.48%], unstable | 2.17% (0.48% to 3.87%) | -0.90 (-2.85 to +1.06) |
| W0, r12 | Naive | 1 | 2.69% [1.77%, 3.66%] | 2.69% (1.38% to 3.99%) | - |
| W0, r12 | Naive | 5 | 2.72% [1.77%, 3.73%], unstable | 2.72% (1.37% to 4.07%) | - |
| W0, r12 | Naive | 10 | 2.94% [1.68%, 4.30%], unstable | 2.94% (1.13% to 4.75%) | - |
| W0, r12 | Rate-aware, fitted | 1 | 2.10% [1.14%, 3.15%] | 2.10% (0.72% to 3.49%) | -0.59 (-1.51 to +0.34) |
| W0, r12 | Rate-aware, fitted | 5 | 2.21% [1.27%, 3.28%], unstable | 2.21% (0.82% to 3.60%) | -0.51 (-1.56 to +0.55) |
| W0, r12 | Rate-aware, fitted | 10 | 2.56% [1.30%, 3.94%], unstable | 2.56% (0.73% to 4.38%) | -0.38 (-1.88 to +1.11) |
| W0, r12 | Capture-aware | 1 | 2.69% [1.84%, 3.66%] | 2.69% (1.43% to 3.95%) | +0.00 (-0.88 to +0.88) |
| W0, r12 | Capture-aware | 5 | 2.27% [1.53%, 2.98%], unstable | 2.27% (1.27% to 3.28%) | -0.44 (-1.96 to +1.07) |
| W0, r12 | Capture-aware | 10 | 2.17% [1.15%, 3.26%], unstable | 2.17% (0.72% to 3.63%) | -0.77 (-2.53 to +1.00) |
| W0, r12 | Oracle | 1 | 2.58% [1.72%, 3.53%] | 2.58% (1.33% to 3.83%) | -0.11 (-0.49 to +0.27) |
| W0, r12 | Oracle | 5 | 1.45% [0.77%, 2.16%], unstable | 1.45% (0.49% to 2.41%) | -1.26 (-2.71 to +0.18) |
| W0, r12 | Oracle | 10 | 1.92% [1.02%, 2.98%], unstable | 1.92% (0.57% to 3.27%) | -1.02 (-2.98 to +0.93) |
| W0, r12 | Baseline | 1 | 2.26% [1.40%, 3.16%] | 2.26% (1.05% to 3.48%) | -0.43 (-1.45 to +0.60) |
| W0, r12 | Baseline | 5 | 2.40% [1.53%, 3.40%], unstable | 2.40% (1.11% to 3.69%) | -0.32 (-1.62 to +0.98) |
| W0, r12 | Baseline | 10 | 2.30% [1.16%, 3.67%], unstable | 2.30% (0.57% to 4.04%) | -0.64 (-2.60 to +1.32) |
| low, control | Naive | 1 | 11.60% [10.42%, 12.76%] | 11.60% (9.98% to 13.21%) | - |
| low, control | Naive | 5 | 99.37% [98.84%, 99.87%], unstable | 99.37% (98.65% to 100.00%) | - |
| low, control | Naive | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% | - |
| low, control | Rate-aware, fitted | 1 | 11.50% [10.11%, 12.85%] | 11.50% (9.61% to 13.38%) | -0.10 (-1.44 to +1.24) |
| low, control | Rate-aware, fitted | 5 | 98.99% [98.21%, 99.62%], unstable | 98.99% (98.01% to 99.96%) | -0.38 (-0.98 to +0.22) |
| low, control | Rate-aware, fitted | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% | +0.00 (+0.00 to +0.00) |
| low, control | Capture-aware | 1 | 13.01% [11.97%, 14.07%] | 13.01% (11.56% to 14.46%) | +1.41 (+0.19 to +2.64) |
| low, control | Capture-aware | 5 | 99.87% [99.61%, 100.00%], unstable | 99.87% (99.61% to 100.00%) | +0.51 (-0.11 to +1.12) |
| low, control | Capture-aware | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% | +0.00 (+0.00 to +0.00) |
| low, control | Oracle | 1 | 12.74% [11.70%, 13.76%] | 12.74% (11.32% to 14.16%) | +1.14 (-0.02 to +2.29) |
| low, control | Oracle | 5 | 100.00% [100.00%, 100.00%], unstable | 99.62% to 100.00% | +0.63 (-0.07 to +1.34) |
| low, control | Oracle | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% | +0.00 (+0.00 to +0.00) |
| low, control | Baseline | 1 | 7.88% [6.47%, 9.44%] | 7.88% (5.83% to 9.92%) | -3.72 (-5.78 to -1.65) |
| low, control | Baseline | 5 | 87.72% [85.38%, 90.09%] | 87.72% (84.47% to 90.97%) | -11.65 (-14.69 to -8.60) |
| low, control | Baseline | 10 | 99.74% [99.23%, 100.00%], unstable | 99.74% (99.21% to 100.00%) | -0.26 (-0.79 to +0.28) |
| low, r1 | Naive | 1 | 4.05% [3.12%, 5.11%] | 4.05% (2.67% to 5.42%) | - |
| low, r1 | Naive | 5 | 18.99% [15.82%, 22.36%] | 18.99% (14.47% to 23.50%) | - |
| low, r1 | Naive | 10 | 49.35% [43.93%, 54.69%] | 49.35% (41.93% to 56.78%) | - |
| low, r1 | Rate-aware, fitted | 1 | 3.10% [2.04%, 4.36%] | 3.10% (1.50% to 4.71%) | -0.94 (-2.50 to +0.61) |
| low, r1 | Rate-aware, fitted | 5 | 8.35% [5.22%, 12.55%] | 8.35% (3.29% to 13.42%) | -10.63 (-15.66 to -5.61) |
| low, r1 | Rate-aware, fitted | 10 | 14.21% [9.39%, 20.20%] | 14.21% (6.75% to 21.68%) | -35.14 (-43.74 to -26.54) |
| low, r1 | Capture-aware | 1 | 5.14% [4.12%, 6.20%] | 5.14% (3.70% to 6.58%) | +1.09 (+0.16 to +2.02) |
| low, r1 | Capture-aware | 5 | 11.65% [9.33%, 14.10%] | 11.65% (8.35% to 14.94%) | -7.34 (-10.92 to -3.77) |
| low, r1 | Capture-aware | 10 | 37.21% [32.11%, 42.07%] | 37.21% (30.34% to 44.08%) | -12.14 (-19.55 to -4.74) |
| low, r1 | Oracle | 1 | 4.72% [3.64%, 5.75%] | 4.72% (3.26% to 6.17%) | +0.67 (-0.36 to +1.70) |
| low, r1 | Oracle | 5 | 11.01% [8.85%, 13.23%] | 11.01% (7.99% to 14.03%) | -7.97 (-12.26 to -3.69) |
| low, r1 | Oracle | 10 | 37.73% [32.64%, 42.75%] | 37.73% (30.75% to 44.71%) | -11.63 (-18.45 to -4.81) |
| low, r1 | Baseline | 1 | 4.15% [3.14%, 5.35%] | 4.15% (2.63% to 5.67%) | +0.10 (-1.81 to +2.01) |
| low, r1 | Baseline | 5 | 8.99% [7.07%, 10.94%] | 8.99% (6.31% to 11.66%) | -10.00 (-13.96 to -6.04) |
| low, r1 | Baseline | 10 | 22.48% [19.23%, 25.91%] | 22.48% (17.87% to 27.09%) | -26.87 (-35.43 to -18.32) |
| low, r1exact | Naive | 1 | 10.21% [9.17%, 11.30%] | 10.21% (8.74% to 11.68%) | - |
| low, r1exact | Naive | 5 | 86.58% [84.12%, 88.92%] | 86.58% (83.27% to 89.89%) | - |
| low, r1exact | Naive | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% | - |
| low, r1exact | Rate-aware, fitted | 1 | 9.02% [7.76%, 10.23%] | 9.02% (7.32% to 10.72%) | -1.19 (-2.42 to +0.04) |
| low, r1exact | Rate-aware, fitted | 5 | 78.48% [72.44%, 83.73%] | 78.48% (70.68% to 86.28%) | -8.10 (-14.88 to -1.32) |
| low, r1exact | Rate-aware, fitted | 10 | 99.23% [98.25%, 100.00%], unstable | 99.23% (98.02% to 100.00%) | -0.77 (-2.02 to +0.48) |
| low, r1exact | Capture-aware | 1 | 10.26% [9.36%, 11.14%] | 10.26% (9.03% to 11.48%) | +0.05 (-0.81 to +0.90) |
| low, r1exact | Capture-aware | 5 | 90.00% [88.10%, 91.90%] | 90.00% (87.38% to 92.62%) | +3.42 (-0.39 to +7.23) |
| low, r1exact | Capture-aware | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% | +0.00 (+0.00 to +0.00) |
| low, r1exact | Oracle | 1 | 10.31% [9.35%, 11.39%] | 10.31% (8.91% to 11.71%) | +0.10 (-0.91 to +1.11) |
| low, r1exact | Oracle | 5 | 90.38% [88.12%, 92.38%] | 90.38% (87.44% to 93.32%) | +3.80 (+0.03 to +7.56) |
| low, r1exact | Oracle | 10 | 100.00% [100.00%, 100.00%], unstable | 99.23% to 100.00% | +0.00 (+0.00 to +0.00) |
| low, r1exact | Baseline | 1 | 6.76% [5.77%, 7.74%] | 6.76% (5.40% to 8.13%) | -3.44 (-4.95 to -1.93) |
| low, r1exact | Baseline | 5 | 40.76% [36.93%, 44.97%] | 40.76% (35.21% to 46.31%) | -45.82 (-51.85 to -39.79) |
| low, r1exact | Baseline | 10 | 88.43% [85.50%, 91.26%], unstable | 88.43% (84.46% to 92.41%) | -11.57 (-15.61 to -7.52) |
| low, r1noskip | Naive | 1 | 3.97% [2.93%, 5.12%] | 3.97% (2.46% to 5.48%) | - |
| low, r1noskip | Naive | 5 | 22.28% [19.16%, 25.44%] | 22.28% (17.94% to 26.62%) | - |
| low, r1noskip | Naive | 10 | 60.21% [54.17%, 66.15%] | 60.21% (51.93% to 68.48%) | - |
| low, r1noskip | Rate-aware, fitted | 1 | 2.81% [2.01%, 3.74%] | 2.81% (1.61% to 4.00%) | -1.17 (-2.23 to -0.10) |
| low, r1noskip | Rate-aware, fitted | 5 | 10.63% [7.94%, 13.57%] | 10.63% (6.75% to 14.52%) | -11.65 (-16.42 to -6.87) |
| low, r1noskip | Rate-aware, fitted | 10 | 25.84% [19.01%, 32.99%] | 25.84% (16.19% to 35.49%) | -34.37 (-45.67 to -23.06) |
| low, r1noskip | Capture-aware | 1 | 4.30% [3.26%, 5.46%] | 4.30% (2.77% to 5.82%) | +0.32 (-0.76 to +1.40) |
| low, r1noskip | Capture-aware | 5 | 7.85% [5.93%, 9.85%] | 7.85% (5.14% to 10.56%) | -14.43 (-18.76 to -10.11) |
| low, r1noskip | Capture-aware | 10 | 30.23% [26.34%, 34.62%] | 30.23% (24.52% to 35.94%) | -29.97 (-37.63 to -22.32) |
| low, r1noskip | Oracle | 1 | 4.49% [3.43%, 5.59%] | 4.49% (3.00% to 5.98%) | +0.52 (-0.39 to +1.43) |
| low, r1noskip | Oracle | 5 | 7.97% [5.89%, 10.21%] | 7.97% (4.99% to 10.96%) | -14.30 (-19.30 to -9.31) |
| low, r1noskip | Oracle | 10 | 27.91% [23.64%, 32.80%] | 27.91% (21.58% to 34.24%) | -32.30 (-39.78 to -24.82) |
| low, r1noskip | Baseline | 1 | 3.40% [2.32%, 4.66%] | 3.40% (1.79% to 5.02%) | -0.57 (-2.16 to +1.02) |
| low, r1noskip | Baseline | 5 | 10.25% [8.34%, 12.42%] | 10.25% (7.44% to 13.07%) | -12.03 (-15.92 to -8.13) |
| low, r1noskip | Baseline | 10 | 30.75% [25.78%, 35.49%] | 30.75% (24.04% to 37.45%) | -29.46 (-38.69 to -20.22) |
| low, r12 | Naive | 1 | 4.20% [3.22%, 5.22%] | 4.20% (2.81% to 5.58%) | - |
| low, r12 | Naive | 5 | 19.11% [15.94%, 22.67%] | 19.11% (14.47% to 23.76%) | - |
| low, r12 | Naive | 10 | 49.87% [44.58%, 54.81%] | 49.87% (42.82% to 56.93%) | - |
| low, r12 | Rate-aware, fitted | 1 | 3.40% [2.13%, 4.91%] | 3.40% (1.48% to 5.32%) | -0.79 (-2.67 to +1.08) |
| low, r12 | Rate-aware, fitted | 5 | 7.85% [4.80%, 11.95%] | 7.85% (2.91% to 12.78%) | -11.27 (-15.95 to -6.58) |
| low, r12 | Rate-aware, fitted | 10 | 14.21% [9.32%, 20.10%] | 14.21% (6.77% to 21.66%) | -35.66 (-43.77 to -27.55) |
| low, r12 | Capture-aware | 1 | 4.25% [3.24%, 5.37%] | 4.25% (2.78% to 5.71%) | +0.05 (-0.81 to +0.91) |
| low, r12 | Capture-aware | 5 | 5.32% [3.70%, 7.04%], unstable | 5.32% (3.02% to 7.62%) | -13.80 (-18.81 to -8.79) |
| low, r12 | Capture-aware | 10 | 11.89% [8.33%, 15.45%], unstable | 11.89% (6.98% to 16.80%) | -37.98 (-46.17 to -29.80) |
| low, r12 | Oracle | 1 | 4.27% [3.34%, 5.26%] | 4.27% (2.95% to 5.60%) | +0.07 (-0.53 to +0.68) |
| low, r12 | Oracle | 5 | 5.57% [3.90%, 7.41%], unstable | 5.57% (3.15% to 7.99%) | -13.54 (-17.93 to -9.16) |
| low, r12 | Oracle | 10 | 8.79% [6.12%, 11.57%], unstable | 8.79% (5.03% to 12.55%) | -41.09 (-47.71 to -34.46) |
| low, r12 | Baseline | 1 | 4.25% [3.20%, 5.42%] | 4.25% (2.72% to 5.78%) | +0.05 (-1.95 to +2.05) |
| low, r12 | Baseline | 5 | 9.49% [7.40%, 11.77%] | 9.49% (6.47% to 12.51%) | -9.62 (-13.88 to -5.36) |
| low, r12 | Baseline | 10 | 22.48% [18.96%, 25.92%] | 22.48% (17.68% to 27.28%) | -27.39 (-35.48 to -19.30) |
| sess, control | Naive | 1 | 12.77% [10.49%, 15.03%] | 12.77% (9.64% to 15.90%) | - |
| sess, control | Naive | 5 | 12.03% [9.73%, 14.23%] | 12.03% (8.92% to 15.13%) | - |
| sess, control | Naive | 10 | 11.65% [9.07%, 14.25%] | 11.65% (8.08% to 15.23%) | - |
| sess, control | Rate-aware, fitted | 1 | 33.59% [29.96%, 36.77%] | 33.59% (28.89% to 38.30%) | +20.83 (+16.31 to +25.34) |
| sess, control | Rate-aware, fitted | 5 | 51.77% [45.68%, 57.46%] | 51.77% (43.63% to 59.90%) | +39.74 (+31.40 to +48.08) |
| sess, control | Rate-aware, fitted | 10 | 76.07% [68.56%, 82.68%] | 76.07% (66.32% to 85.81%) | +64.41 (+53.81 to +75.02) |
| sess, control | Capture-aware | 1 | 13.01% [10.70%, 15.32%] | 13.01% (9.82% to 16.20%) | +0.24 (-0.27 to +0.76) |
| sess, control | Capture-aware | 5 | 12.96% [10.42%, 15.59%] | 12.96% (9.39% to 16.53%) | +0.93 (-1.19 to +3.05) |
| sess, control | Capture-aware | 10 | 17.42% [13.67%, 21.11%] | 17.42% (12.28% to 22.55%) | +5.76 (+2.76 to +8.77) |
| sess, control | Oracle | 1 | 12.89% [10.81%, 15.02%] | 12.89% (9.99% to 15.80%) | +0.12 (-0.53 to +0.78) |
| sess, control | Oracle | 5 | 13.70% [11.27%, 16.09%] | 13.70% (10.37% to 17.03%) | +1.67 (-0.29 to +3.63) |
| sess, control | Oracle | 10 | 20.30% [16.34%, 23.99%] | 20.30% (15.02% to 25.58%) | +8.65 (+5.38 to +11.91) |
| sess, control | Baseline | 1 | 21.65% [19.12%, 24.16%] | 21.65% (18.17% to 25.13%) | +8.88 (+6.51 to +11.24) |
| sess, control | Baseline | 5 | 23.62% [21.08%, 26.12%] | 23.62% (20.14% to 27.11%) | +11.59 (+8.87 to +14.31) |
| sess, control | Baseline | 10 | 31.20% [28.02%, 34.01%] | 31.20% (27.07% to 35.34%) | +19.55 (+15.83 to +23.27) |
| sess, r1 | Naive | 1 | 4.95% [3.05%, 7.31%] | 4.95% (2.01% to 7.90%) | - |
| sess, r1 | Naive | 5 | 4.32% [2.50%, 6.27%] | 4.32% (1.71% to 6.92%) | - |
| sess, r1 | Naive | 10 | 3.54% [1.78%, 5.73%], unstable | 3.54% (0.81% to 6.26%) | - |
| sess, r1 | Rate-aware, fitted | 1 | 28.55% [25.25%, 31.86%] | 28.55% (23.99% to 33.11%) | +23.59 (+18.98 to +28.21) |
| sess, r1 | Rate-aware, fitted | 5 | 29.39% [25.51%, 33.01%] | 29.39% (24.22% to 34.57%) | +25.08 (+20.07 to +30.09) |
| sess, r1 | Rate-aware, fitted | 10 | 31.19% [26.44%, 35.94%] | 31.19% (24.63% to 37.74%) | +27.65 (+21.02 to +34.28) |
| sess, r1 | Capture-aware | 1 | 5.19% [2.93%, 7.95%] | 5.19% (1.73% to 8.65%) | +0.24 (-0.57 to +1.04) |
| sess, r1 | Capture-aware | 5 | 5.32% [3.60%, 7.29%] | 5.32% (2.77% to 7.86%) | +1.00 (-1.45 to +3.45) |
| sess, r1 | Capture-aware | 10 | 5.18% [3.18%, 7.45%], unstable | 5.18% (2.23% to 8.12%) | +1.64 (-0.56 to +3.84) |
| sess, r1 | Oracle | 1 | 4.64% [2.61%, 7.10%] | 4.64% (1.54% to 7.74%) | -0.31 (-1.23 to +0.61) |
| sess, r1 | Oracle | 5 | 4.82% [3.04%, 6.84%] | 4.82% (2.19% to 7.44%) | +0.50 (-1.65 to +2.65) |
| sess, r1 | Oracle | 10 | 4.17% [2.52%, 6.13%], unstable | 4.17% (1.67% to 6.66%) | +0.63 (-1.45 to +2.71) |
| sess, r1 | Baseline | 1 | 19.88% [17.17%, 22.40%] | 19.88% (16.27% to 23.49%) | +14.92 (+10.69 to +19.15) |
| sess, r1 | Baseline | 5 | 21.01% [18.42%, 23.47%] | 21.01% (17.53% to 24.50%) | +16.70 (+12.83 to +20.56) |
| sess, r1 | Baseline | 10 | 22.35% [19.34%, 25.18%] | 22.35% (18.32% to 26.38%) | +18.81 (+14.71 to +22.91) |
| sess, r12 | Naive | 1 | 4.78% [2.74%, 7.03%] | 4.78% (1.82% to 7.74%) | - |
| sess, r12 | Naive | 5 | 4.19% [2.24%, 6.45%] | 4.19% (1.28% to 7.10%) | - |
| sess, r12 | Naive | 10 | 3.54% [1.85%, 5.69%], unstable | 3.54% (0.89% to 6.18%) | - |
| sess, r12 | Rate-aware, fitted | 1 | 28.51% [25.03%, 31.83%] | 28.51% (23.82% to 33.20%) | +23.73 (+19.07 to +28.39) |
| sess, r12 | Rate-aware, fitted | 5 | 29.46% [25.71%, 32.94%] | 29.46% (24.47% to 34.44%) | +25.27 (+20.28 to +30.25) |
| sess, r12 | Rate-aware, fitted | 10 | 31.44% [26.72%, 35.71%] | 31.44% (25.23% to 37.64%) | +27.90 (+21.53 to +34.28) |
| sess, r12 | Capture-aware | 1 | 5.16% [2.85%, 7.74%] | 5.16% (1.79% to 8.54%) | +0.38 (-0.28 to +1.05) |
| sess, r12 | Capture-aware | 5 | 4.00% [2.23%, 6.03%] | 4.00% (1.37% to 6.63%) | -0.19 (-3.15 to +2.78) |
| sess, r12 | Capture-aware | 10 | 4.29% [2.40%, 6.31%], unstable | 4.29% (1.59% to 6.99%) | +0.76 (-0.78 to +2.29) |
| sess, r12 | Oracle | 1 | 4.90% [2.86%, 7.14%] | 4.90% (1.95% to 7.86%) | +0.12 (-0.14 to +0.39) |
| sess, r12 | Oracle | 5 | 3.81% [2.11%, 5.84%] | 3.81% (1.24% to 6.39%) | -0.38 (-2.57 to +1.82) |
| sess, r12 | Oracle | 10 | 4.04% [2.43%, 5.81%], unstable | 4.04% (1.71% to 6.37%) | +0.51 (-1.76 to +2.77) |
| sess, r12 | Baseline | 1 | 20.09% [17.42%, 22.62%] | 20.09% (16.50% to 23.67%) | +15.31 (+11.12 to +19.49) |
| sess, r12 | Baseline | 5 | 20.95% [18.20%, 23.59%] | 20.95% (17.23% to 24.67%) | +16.76 (+12.80 to +20.72) |
| sess, r12 | Baseline | 10 | 22.22% [19.48%, 25.15%] | 22.22% (18.31% to 26.14%) | +18.69 (+14.10 to +23.27) |

## Decisions taken

From the prompt, as stand-ins:
- The low law is 1/6 of the default rate. The partial ratio is 1.0. The sess law is E3's W2mis.
- Hourly batch through `reg_post_s` = 3600 with phase 0 (`post_phase_zero`).
- R = 1 only, K = 1, 5 and 10.
- Decoy identities are matched to the real device's capture law. Mismatched decoys are covered by E3 and are not repeated here.

Taken in implementing it:
- **Truth.** `subs["decoy"]` keeps its meaning: the transaction comes from the decoy population (source id 100,000 or above). A new column `subs["self_decoy"]` marks every rule 1 decoy, of a real device or of a decoy identity; it exists only when rule 1 is on, so earlier runs are unchanged. `sim.real_capture` (not decoy, not self_decoy) picks the scored records (`attacks.scored_mask`) and the real count in flight (`experiment.in_flight`). A device's rule 1 decoys count as decoys in flight.
- **Source-id checks.** `decoys.py` line 48 and `eexp.py` lines 242 and 265 classify addresses by the identity behind them, not transactions. A device's rule 1 decoys carry its source id, so its address still holds a real device: those lines stay correct as they are.
- **Rule 1 draws.** On their own random stream, every identity's times drawn before the skip and before any transaction, so the arms with and without the skip draw the same times. A rule 1 decoy uses its identity's latency row and wire address. The skip counts captures only, not other rule 1 decoys. Rule 1 decoys go to the decoy part of the registry's gossip stream, so the real captures' records are the same as without rule 1 at the same posting schedule (`tests/test_e6.py`).
- **Rule 2.** On its own random stream: the leg of each partial uniform over the three first-hop legs (not one of each), its node uniform over the 20 nodes, its hold on a fresh clock phase. Partials for every generation-0 transaction (E6 has no edits or resubmissions). Event kind `K_PARTIAL`. The candidates give a partial no capture (sub −1).
- **`captures_per_source`** counts first-hop packets / 3, partials and rule 1 decoys included, as the wire shows. The fitted count model is fitted on the same cell, so it sees the same counts.
- **Rate-aware observer.** Only the fitted one is run; E3's Poisson rate-aware observer is not.
- **Oracle and partials.** Each partial is a group of its own (`eexp.true_groups`); E2 to E5 have no packet without a capture, so they are unchanged.
- **Models.** New E6 model seeds. Timing and capture models under the arm's posting schedule (main or hourly), rules 1 and 2 off. Fitted counts per cell, 200 runs, with the cell's whole configuration.
- **Windows.** W0 and sess as E2 to E5 at R = 1; low at 600 D. Hourly warm-up and cool-down from the bound above, not measured. D not recalibrated.
- **In flight** is reported three ways: the real device's captures, its rule 1 decoys, and the decoy population.
- **Tie order** on a new seed, 19,600,000.
- **E6 code** is in `sna/e6.py`, beside `sna/eexp.py`, so E2 to E5's code paths stay as they ran. Command: `python -m sna.e6 --out results/E6 [--dry] [--runs N]`.

From the addendum:
- **`rule1_rate`** (default 1): the hour's triggers are drawn uniformly and sorted, all before the skip, on the same random stream as before (a draw of shape identities x hours x rate; at rate 1 the same numbers in the same order). With the skip, each capture in the hour cancels the next pending trigger after it, one trigger per capture, if one is pending. This rule for more than one trigger an hour is the prompt's stand-in. At rate 1 every earlier rule 1 run is reproduced bit for bit (`tests/test_e6.py`, fingerprints made before the change).
- **Cell names.** `W0_batch`, `low_batch`, `sess_batch`, `low_r1x3`, `sessm_control`, `sessm_r1`; the law `sessm` is W2, E3's joint law.
- **"Within the interval"** in A1, A4 and A5: the point estimate inside the other row's 95% interval (stated in the addendum).
- **The new cells' dry run** went into its own folder, `results/E6_dry_run_addendum/`, so the first dry run's folder is unchanged. The timing and capture models were copied from it (the same seeds give the same models). The full run builds every model itself.
- **Volume** is computed from each run's counts over the whole horizon: the real device's captures and rule 1 decoys, and the decoy identities' transactions, each times its first-hop packets per transaction.

## Addendum: six cells added after the first dry run

These cells were added after the first dry run (`results/E6_dry_run/`, stage 2 above), to close two gaps in E6's own design. Stage A of this addendum was committed before any run of a new cell (commit `0479e52`). Its expectations are directional, recorded as given, and the new dry run may contradict them. Stage C (this version) adds, under each item, the new dry run's result and numeric ranges, by the arithmetic used throughout.

**Source of stage C.** The dry run of the six new cells, `results/E6_dry_run_addendum/`, 40 runs per cell on the dry-run seeds (the first dry run's seeds), at commit `f04520b`, with the timing and capture models copied from `results/E6_dry_run/` (the same model seeds) and a fitted count model built for each new cell: `python -m sna.e6 --out results/E6_dry_run_addendum --dry --runs 40 --workers 4 --cells W0_batch low_batch sess_batch low_r1x3 sessm_control sessm_r1 --models-from results/E6_dry_run --with results/E6_dry_run`. Its tables (`TABLES_E6_dry_run.md`) include the eleven earlier cells from `results/E6_dry_run/`, so the 'which part does what' and volume tables are complete.

What the first dry run showed:
- No arm had the hourly batch alone. At W0 the batch with rule 1 took the naive K = 10 rate from 51.9% to 3.1%, and the run cannot say how much is the batch and how much is rule 1.
- At the low law the batch with rule 1 still left naive K = 5 at 19.0% and K = 10 at 49.4%. Rule 1 puts the background at only about one decoy an hour per identity.
- The sess law mixes a real device that is always bursty with decoys that are 20% bursty. The baseline observer (about 20%) and the fitted rate-aware observer (28.5%) find the device, with or without the mechanism.

### The new cells (R = 1)

| Cell | Law | Options |
|---|---|---|
| `W0_batch`: batch only | W0 | `rule1` off, `partial_ratio` 0, `reg_post_s` 3600, `post_phase_zero` on |
| `low_batch`: batch only | low | the same |
| `sess_batch`: batch only | sess (W2mis) | the same |
| `low_r1x3`: rule 1 at 3 an hour, batch | low | `rule1` on with `rule1_rate` 3, skip on, `reg_post_s` 3600, `post_phase_zero` on, `partial_ratio` 0 |
| `sessm_control`: control, sess matched | sessm: W2, E3's joint law (the real device is drawn like every decoy identity: a lognormal multiplier and sessions with probability 20%) | no mechanism, posting every 120 s |
| `sessm_r1`: rule 1 with skip, batch, sess matched | sessm: W2 | `rule1` on, `rule1_rate` 1, skip on, `reg_post_s` 3600, `post_phase_zero` on, `partial_ratio` 0 |

The eleven earlier cells stay as they are. The full run has 17 cells. Every new cell keeps the identity counts (1 real device, 100 decoy identities), the windows of its law (W0, sess and sessm: 64.9 hours; low: 194.7 hours) and the warm-up and cool-down of its posting schedule (hourly: 6,096.75 s).

**`rule1_rate`** (default 1): rule 1 decoy triggers per clock hour per identity. The hour's `rule1_rate` times are drawn uniformly and sorted. With the skip on, each capture in the hour cancels the next pending trigger after it, one trigger per capture, if one is pending. With `rule1_rate` 1 this is the rule of the eleven earlier cells.

**Within an interval.** In A1, A4 and A5 "X is within the interval of Y" means X's point estimate lies inside Y's 95% interval. This is stricter than the overlap of two intervals used in items 5 and 7.

### A1. The batch carries most of the W0 effect

**Stage A expectation.** At W0 the batch-only arm's naive K = 10 rate is within the interval of the rule 1 with batch arm. Basis: a busy device rarely lets the hourly decoy fire, so rule 1 adds little at W0. Can fail.

**Basis.** As stated in the expectation. By the arithmetic of the parameters, the skip removes 69% of the hourly decoys at W0.

**Fails if** the naive K = 10 rate of `W0_batch` lies outside the 95% interval of `W0_r1`'s.

**Stage C: the dry run and ranges.** Dry run: batch only 3.71% [2.37%, 5.12%], unstable; rule 1 with the batch 3.07% [1.93%, 4.29%], unstable. The batch-only rate is inside rule 1's interval. Against the stage A expectation: the dry run agrees. Both rows miss the stability rule in the dry run (fewer than 50 right decisions in 40 runs); at 400 runs they are expected to pass it.

| Cell | Observer | K | Dry run | Chance | Predicted (range) |
|---|---|---|---|---|---|
| `W0_batch` | Naive | 10 | 3.71% [2.37%, 5.12%], unstable | 1.01% | 3.71% (1.81% to 5.60%) |
| `W0_r1` | Naive | 10 | 3.07% [1.93%, 4.29%], unstable | 0.99% | 3.07% (1.44% to 4.69%) |
| `W0_control` | Naive | 10 | 51.92% [49.02%, 54.94%] | 1.93% | 51.92% (47.84% to 56.01%) |

**Stage C also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

### A2. Rule 1 helps sparse devices

**Stage A expectation.** At low, the batch-only arm's naive K = 5 and K = 10 rates are above those of rule 1 with batch, with the intervals wholly apart. Basis: rule 1 adds background where there was little. Can fail.

**Basis.** As stated in the expectation.

**Fails if** at K = 5 or at K = 10 the naive interval of `low_batch` does not lie wholly above `low_r1`'s.

**Stage C: the dry run and ranges.** Dry run: K = 5: batch only 48.73% against rule 1 with the batch 18.99%, wholly above; K = 10: batch only 95.35% against rule 1 with the batch 49.35%, wholly above. Against the stage A expectation: the dry run agrees.

| Cell | Observer | K | Dry run | Chance | Predicted (range) |
|---|---|---|---|---|---|
| `low_control` | Naive | 5 | 99.37% [98.84%, 99.87%], unstable | 69.04% | 99.37% (98.65% to 100.00%) |
| `low_batch` | Naive | 5 | 48.73% [44.69%, 52.40%] | 8.34% | 48.73% (43.42% to 54.05%) |
| `low_r1` | Naive | 5 | 18.99% [15.82%, 22.36%] | 1.02% | 18.99% (14.47% to 23.50%) |
| `low_control` | Naive | 10 | 100.00% [100.00%, 100.00%], unstable | 99.49% | 99.23% to 100.00% |
| `low_batch` | Naive | 10 | 95.35% [92.69%, 97.65%], unstable | 42.90% | 95.35% (91.92% to 98.77%) |
| `low_r1` | Naive | 10 | 49.35% [43.93%, 54.69%] | 1.06% | 49.35% (41.93% to 56.78%) |

**Stage C also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

### A3. A higher decoy rate helps further, but not to chance

**Stage A expectation.** At low, rule 1 at 3 an hour has naive K = 5 and K = 10 rates below rule 1 at 1 an hour, with the intervals wholly apart, and K = 10 stays above chance. Basis: protection against K grows in proportion to background volume, so about 2.5 times the background buys about 2.5 times the records. A rough hand estimate puts K = 10 near 15% to 25%. Treat that as a guess. Can fail.

**Basis.** As stated in the expectation. The 15% to 25% figure is a guess and is not judged.

**Fails if** at K = 5 or at K = 10 the naive interval of `low_r1x3` does not lie wholly below `low_r1`'s, or the naive K = 10 interval of `low_r1x3` does not lie wholly above its chance rate.

**Stage C: the dry run and ranges.** Dry run: K = 5: 3 an hour 6.84% against 1 an hour 18.99%, wholly below; K = 10: 3 an hour 11.89% against 1 an hour 49.35%, wholly below; K = 10 at 3 an hour 11.89% [8.90%, 14.96%], unstable against chance 0.99%, wholly above. The stage A guess for K = 10 was 15% to 25%. Against the stage A expectation: the dry run agrees. The K = 10 row at 3 an hour misses the stability rule in the dry run; at 400 runs it is expected to pass it.

| Cell | Observer | K | Dry run | Chance | Predicted (range) |
|---|---|---|---|---|---|
| `low_r1x3` | Naive | 5 | 6.84% [5.07%, 8.72%] | 0.99% | 6.84% (4.31% to 9.36%) |
| `low_r1` | Naive | 5 | 18.99% [15.82%, 22.36%] | 1.02% | 18.99% (14.47% to 23.50%) |
| `low_r1x3` | Naive | 10 | 11.89% [8.90%, 14.96%], unstable | 0.99% | 11.89% (7.70% to 16.07%) |
| `low_r1` | Naive | 10 | 49.35% [43.93%, 54.69%] | 1.06% | 49.35% (41.93% to 56.78%) |

**Stage C also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

### A4. Matching removes the profile leak

**Stage A expectation.** At sess matched, the baseline and fitted rate-aware observers' K = 1 rates are within the naive observer's interval, in both the control and the mechanism arm. Basis: E3's W2 law, where the fitted observer's K = 1 rate was about the naive observer's. Can fail.

**Basis.** As stated in the expectation. E3 at W2, R = 1: naive 11.61% [7.99%, 15.61%], fitted 11.80% (`RESULTS_E3.md`).

**Fails if** in `sessm_control` or `sessm_r1` the baseline or the fitted rate-aware observer's K = 1 rate lies outside the naive observer's K = 1 interval.

**Stage C: the dry run and ranges.** Dry run: `sessm_control`, baseline 9.63% against the naive interval [3.99%, 17.99%], inside; `sessm_control`, rate-aware, fitted 8.89% against the naive interval [3.99%, 17.99%], inside; `sessm_r1`, baseline 8.23% against the naive interval [0.88%, 20.74%], inside; `sessm_r1`, rate-aware, fitted 7.76% against the naive interval [0.88%, 20.74%], inside. Against the stage A expectation: the dry run agrees. The naive intervals at sess matched are wide (3.99% to 17.99% in the control, 0.88% to 20.74% with rule 1): under W2 the one real device draws its own rate multiplier per run, as under E3's W1 and W2 (`RESULTS_E3.md`), so a few runs carry the rate.

| Cell | Observer | K | Dry run | Chance | Predicted (range) |
|---|---|---|---|---|---|
| `sessm_control` | Naive | 1 | 11.65% [3.99%, 17.99%] | 1.40% | 11.65% (1.99% to 21.32%) |
| `sessm_control` | Baseline | 1 | 9.63% [3.77%, 15.20%] | 1.40% | 9.63% (1.74% to 17.52%) |
| `sessm_control` | Rate-aware, fitted | 1 | 8.89% [3.18%, 13.90%] | 1.40% | 8.89% (1.49% to 16.29%) |
| `sessm_r1` | Naive | 1 | 10.49% [0.88%, 20.74%] | 0.99% | 10.49% (0.00% to 24.20%) |
| `sessm_r1` | Baseline | 1 | 8.23% [1.65%, 14.98%] | 0.99% | 8.23% (0.00% to 17.43%) |
| `sessm_r1` | Rate-aware, fitted | 1 | 7.76% [0.00%, 17.66%] | 0.99% | 7.76% (0.00% to 19.95%) |

**Stage C also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

### A5. Batch alone does not touch the profile leak

**Stage A expectation.** At sess (W2mis), the baseline observer's K = 1 rate with batch only is within the interval of its rate with rule 1 and the batch. Can fail.

**Basis.** As stated in the expectation.

**Fails if** the baseline observer's K = 1 rate in `sess_batch` lies outside the 95% interval of its K = 1 rate in `sess_r1`.

**Stage C: the dry run and ranges.** Dry run: baseline with batch only 16.03% [13.45%, 18.57%]; with rule 1 and the batch 19.88% [17.17%, 22.40%]. The batch-only rate is outside the other's interval. Against the stage A expectation: the dry run contradicts it.

| Cell | Observer | K | Dry run | Chance | Predicted (range) |
|---|---|---|---|---|---|
| `sess_batch` | Baseline | 1 | 16.03% [13.45%, 18.57%] | 1.12% | 16.03% (12.49% to 19.56%) |
| `sess_r1` | Baseline | 1 | 19.88% [17.17%, 22.40%] | 0.99% | 19.88% (16.27% to 23.49%) |
| `sess_control` | Baseline | 1 | 21.65% [19.12%, 24.16%] | 1.38% | 21.65% (18.17% to 25.13%) |
| `sess_batch` | Naive | 1 | 4.53% [2.61%, 6.93%] | 1.12% | 4.53% (1.56% to 7.51%) |

**Stage C also fails if** a measured rate in the table lies outside its range. A row unstable in the full run is reported and not judged.

**Can fail.** Yes.

### Addendum stage C: volume and in flight, every cell (dry runs)

Mean first-hop packets an hour per identity over the run's horizon (3 per transaction plus its partial packets), beside the transactions in flight over the scored window. The eleven earlier cells come from the first dry run, the six new ones (marked) from this one.

| Cell | Real device, first-hop packets an hour | Decoy identity, first-hop packets an hour | Real in flight | Device's rule 1 decoys in flight | Decoy population in flight |
|---|---|---|---|---|---|
| `W0_control` | 9.26 | 9.27 | 0.990 | 0.000 | 99.59 |
| `W0_r1` | 10.25 | 10.20 | 2.480 | 0.263 | 273.76 |
| `W0_r12` | 20.50 | 20.40 | 2.480 | 0.263 | 273.76 |
| `low_control` | 1.55 | 1.55 | 0.167 | 0.000 | 16.62 |
| `low_r1` | 3.89 | 3.89 | 0.420 | 0.627 | 103.78 |
| `low_r1exact` | 3.88 | 3.89 | 0.167 | 0.250 | 41.82 |
| `low_r1noskip` | 4.55 | 4.55 | 0.420 | 0.806 | 122.04 |
| `low_r12` | 7.79 | 7.78 | 0.420 | 0.627 | 103.78 |
| `sess_control` | 9.51 | 9.23 | 1.012 | 0.000 | 99.18 |
| `sess_r1` | 10.50 | 10.62 | 2.497 | 0.305 | 284.68 |
| `sess_r12` | 20.99 | 21.23 | 2.497 | 0.305 | 284.68 |
| `W0_batch` (new) | 9.26 | 9.27 | 2.480 | 0.000 | 248.85 |
| `low_batch` (new) | 1.55 | 1.55 | 0.420 | 0.000 | 41.50 |
| `sess_batch` (new) | 9.35 | 9.26 | 2.497 | 0.000 | 248.58 |
| `low_r1x3` (new) | 9.44 | 9.43 | 0.420 | 2.123 | 253.21 |
| `sessm_control` (new) | 10.06 | 9.22 | 1.064 | 0.000 | 99.04 |
| `sessm_r1` (new) | 11.49 | 10.59 | 2.718 | 0.338 | 284.00 |

### Addendum stage C: cost

The dry run of the six new cells took 18.3 minutes on 4 worker processes (Linux): 9.3 minutes for the six fitted count models and 2.6 minutes for the 240 runs; the timing and capture models were copied. One run of each new cell takes 15 worker-seconds; one run of every one of the 17 cells takes 47.

| Cell | Simulation, s per run | Scoring, s per run |
|---|---|---|
| `W0_batch` | 1.4 | 0.7 |
| `low_batch` | 0.5 | 0.5 |
| `sess_batch` | 1.4 | 0.6 |
| `low_r1x3` | 4.4 | 1.2 |
| `sessm_control` | 1.3 | 0.6 |
| `sessm_r1` | 1.7 | 0.8 |

The full run, 17 cells at 400 runs: about 79 minutes of runs on 4 workers, plus about 25 minutes to build the models (timing and capture models, and 17 fitted count models), about 104 minutes in all on this machine. 400 runs per cell stand.

### Addendum stage C: every new cell, observer and K

| Cell | Observer | K | Dry run | Predicted (range) | Lead over naive, predicted |
|---|---|---|---|---|---|
| `W0_batch` | Naive | 1 | 3.43% [2.27%, 4.67%] | 3.43% (1.77% to 5.08%) | - |
| `W0_batch` | Naive | 5 | 3.28% [2.23%, 4.37%] | 3.28% (1.81% to 4.76%) | - |
| `W0_batch` | Naive | 10 | 3.71% [2.37%, 5.12%], unstable | 3.71% (1.81% to 5.60%) | - |
| `W0_batch` | Rate-aware, fitted | 1 | 1.54% [0.74%, 2.49%] | 1.54% (0.33% to 2.75%) | -1.89 (-3.14 to -0.64) |
| `W0_batch` | Rate-aware, fitted | 5 | 1.77% [1.01%, 2.64%], unstable | 1.77% (0.64% to 2.89%) | -1.52 (-2.42 to -0.61) |
| `W0_batch` | Rate-aware, fitted | 10 | 1.15% [0.39%, 2.03%], unstable | 1.15% (0.02% to 2.28%) | -2.56 (-4.05 to -1.06) |
| `W0_batch` | Capture-aware | 1 | 2.79% [1.87%, 3.81%] | 2.79% (1.45% to 4.13%) | -0.64 (-1.38 to +0.11) |
| `W0_batch` | Capture-aware | 5 | 2.21% [1.45%, 2.97%], unstable | 2.21% (1.16% to 3.27%) | -1.07 (-2.43 to +0.28) |
| `W0_batch` | Capture-aware | 10 | 7.16% [5.57%, 8.83%] | 7.16% (4.91% to 9.42%) | +3.45 (+1.24 to +5.67) |
| `W0_batch` | Oracle | 1 | 3.08% [1.95%, 4.26%] | 3.08% (1.48% to 4.67%) | -0.35 (-1.05 to +0.35) |
| `W0_batch` | Oracle | 5 | 2.21% [1.46%, 3.03%], unstable | 2.21% (1.13% to 3.30%) | -1.07 (-2.58 to +0.44) |
| `W0_batch` | Oracle | 10 | 6.39% [4.71%, 8.11%] | 6.39% (4.04% to 8.74%) | +2.69 (+0.30 to +5.08) |
| `W0_batch` | Baseline | 1 | 2.38% [1.46%, 3.35%] | 2.38% (1.07% to 3.69%) | -1.05 (-2.55 to +0.45) |
| `W0_batch` | Baseline | 5 | 2.78% [1.77%, 3.87%], unstable | 2.78% (1.33% to 4.23%) | -0.51 (-2.26 to +1.25) |
| `W0_batch` | Baseline | 10 | 2.30% [1.13%, 3.74%], unstable | 2.30% (0.51% to 4.10%) | -1.41 (-3.87 to +1.06) |
| `low_batch` | Naive | 1 | 5.17% [4.15%, 6.17%] | 5.17% (3.77% to 6.56%) | - |
| `low_batch` | Naive | 5 | 48.73% [44.69%, 52.40%] | 48.73% (43.42% to 54.05%) | - |
| `low_batch` | Naive | 10 | 95.35% [92.69%, 97.65%], unstable | 95.35% (91.92% to 98.77%) | - |
| `low_batch` | Rate-aware, fitted | 1 | 4.30% [3.37%, 5.15%] | 4.30% (3.07% to 5.53%) | -0.87 (-1.77 to +0.03) |
| `low_batch` | Rate-aware, fitted | 5 | 42.66% [37.77%, 47.50%] | 42.66% (35.94% to 49.37%) | -6.08 (-10.59 to -1.56) |
| `low_batch` | Rate-aware, fitted | 10 | 91.47% [88.20%, 94.60%], unstable | 91.47% (87.06% to 95.89%) | -3.88 (-7.13 to -0.62) |
| `low_batch` | Capture-aware | 1 | 5.09% [4.10%, 6.08%] | 5.09% (3.73% to 6.45%) | -0.07 (-0.70 to +0.55) |
| `low_batch` | Capture-aware | 5 | 66.46% [62.80%, 69.94%] | 66.46% (61.53% to 71.38%) | +17.72 (+13.75 to +21.69) |
| `low_batch` | Capture-aware | 10 | 99.48% [98.69%, 100.00%], unstable | 99.48% (98.58% to 100.00%) | +4.13 (+1.06 to +7.21) |
| `low_batch` | Oracle | 1 | 5.21% [4.21%, 6.24%] | 5.21% (3.81% to 6.62%) | +0.05 (-0.53 to +0.63) |
| `low_batch` | Oracle | 5 | 66.58% [62.85%, 70.25%] | 66.58% (61.48% to 71.69%) | +17.85 (+13.73 to +21.96) |
| `low_batch` | Oracle | 10 | 99.48% [98.69%, 100.00%], unstable | 99.48% (98.58% to 100.00%) | +4.13 (+1.09 to +7.18) |
| `low_batch` | Baseline | 1 | 4.10% [2.94%, 5.29%] | 4.10% (2.48% to 5.72%) | -1.07 (-2.64 to +0.50) |
| `low_batch` | Baseline | 5 | 16.46% [13.49%, 19.50%] | 16.46% (12.30% to 20.61%) | -32.28 (-38.04 to -26.51) |
| `low_batch` | Baseline | 10 | 70.54% [65.24%, 75.72%] | 70.54% (63.31% to 77.78%) | -24.81 (-33.06 to -16.55) |
| `sess_batch` | Naive | 1 | 4.53% [2.61%, 6.93%] | 4.53% (1.56% to 7.51%) | - |
| `sess_batch` | Naive | 5 | 4.00% [2.20%, 6.03%] | 4.00% (1.36% to 6.64%) | - |
| `sess_batch` | Naive | 10 | 3.16% [1.56%, 5.10%], unstable | 3.16% (0.71% to 5.60%) | - |
| `sess_batch` | Rate-aware, fitted | 1 | 29.04% [25.58%, 32.47%] | 29.04% (24.28% to 33.80%) | +24.51 (+19.56 to +29.46) |
| `sess_batch` | Rate-aware, fitted | 5 | 29.39% [25.84%, 32.66%] | 29.39% (24.68% to 34.10%) | +25.39 (+20.36 to +30.42) |
| `sess_batch` | Rate-aware, fitted | 10 | 32.32% [27.66%, 36.76%] | 32.32% (26.04% to 38.61%) | +29.17 (+22.92 to +35.42) |
| `sess_batch` | Capture-aware | 1 | 4.77% [2.59%, 7.38%] | 4.77% (1.46% to 8.07%) | +0.24 (-0.55 to +1.02) |
| `sess_batch` | Capture-aware | 5 | 5.38% [3.47%, 7.22%] | 5.38% (2.79% to 7.97%) | +1.38 (-1.13 to +3.89) |
| `sess_batch` | Capture-aware | 10 | 4.55% [2.76%, 6.52%], unstable | 4.55% (1.95% to 7.14%) | +1.39 (-0.51 to +3.28) |
| `sess_batch` | Oracle | 1 | 4.48% [2.42%, 6.95%] | 4.48% (1.36% to 7.61%) | -0.05 (-0.66 to +0.56) |
| `sess_batch` | Oracle | 5 | 4.69% [2.95%, 6.66%] | 4.69% (2.13% to 7.25%) | +0.69 (-1.21 to +2.59) |
| `sess_batch` | Oracle | 10 | 4.04% [2.18%, 6.30%], unstable | 4.04% (1.20% to 6.88%) | +0.88 (-1.18 to +2.95) |
| `sess_batch` | Baseline | 1 | 16.03% [13.45%, 18.57%] | 16.03% (12.49% to 19.56%) | +11.49 (+7.81 to +15.18) |
| `sess_batch` | Baseline | 5 | 16.76% [14.24%, 19.23%] | 16.76% (13.32% to 20.20%) | +12.76 (+8.94 to +16.57) |
| `sess_batch` | Baseline | 10 | 18.31% [15.51%, 21.13%] | 18.31% (14.43% to 22.19%) | +15.15 (+11.24 to +19.06) |
| `low_r1x3` | Naive | 1 | 3.08% [2.38%, 3.78%] | 3.08% (2.11% to 4.05%) | - |
| `low_r1x3` | Naive | 5 | 6.84% [5.07%, 8.72%] | 6.84% (4.31% to 9.36%) | - |
| `low_r1x3` | Naive | 10 | 11.89% [8.90%, 14.96%], unstable | 11.89% (7.70% to 16.07%) | - |
| `low_r1x3` | Rate-aware, fitted | 1 | 1.44% [0.63%, 2.46%] | 1.44% (0.18% to 2.70%) | -1.64 (-2.93 to -0.34) |
| `low_r1x3` | Rate-aware, fitted | 5 | 1.77% [0.38%, 3.86%], unstable | 1.77% (0.00% to 4.17%) | -5.06 (-7.82 to -2.31) |
| `low_r1x3` | Rate-aware, fitted | 10 | 2.33% [0.26%, 5.56%], unstable | 2.33% (0.00% to 5.98%) | -9.56 (-14.66 to -4.46) |
| `low_r1x3` | Capture-aware | 1 | 3.23% [2.56%, 3.96%] | 3.23% (2.26% to 4.20%) | +0.15 (-0.36 to +0.66) |
| `low_r1x3` | Capture-aware | 5 | 1.39% [0.64%, 2.24%], unstable | 1.39% (0.28% to 2.50%) | -5.44 (-7.97 to -2.92) |
| `low_r1x3` | Capture-aware | 10 | 3.10% [1.53%, 4.85%], unstable | 3.10% (0.81% to 5.39%) | -8.79 (-13.37 to -4.20) |
| `low_r1x3` | Oracle | 1 | 3.18% [2.39%, 3.99%] | 3.18% (2.07% to 4.29%) | +0.10 (-0.46 to +0.66) |
| `low_r1x3` | Oracle | 5 | 2.28% [1.37%, 3.25%], unstable | 2.28% (0.98% to 3.58%) | -4.56 (-7.35 to -1.76) |
| `low_r1x3` | Oracle | 10 | 3.10% [1.55%, 4.91%], unstable | 3.10% (0.78% to 5.42%) | -8.79 (-13.12 to -4.45) |
| `low_r1x3` | Baseline | 1 | 3.13% [2.33%, 4.08%] | 3.13% (1.92% to 4.33%) | +0.05 (-1.12 to +1.22) |
| `low_r1x3` | Baseline | 5 | 5.70% [4.44%, 7.05%], unstable | 5.70% (3.89% to 7.50%) | -1.14 (-3.63 to +1.35) |
| `low_r1x3` | Baseline | 10 | 8.01% [5.66%, 10.32%], unstable | 8.01% (4.79% to 11.23%) | -3.88 (-9.57 to +1.82) |
| `sessm_control` | Naive | 1 | 11.65% [3.99%, 17.99%] | 11.65% (1.99% to 21.32%) | - |
| `sessm_control` | Naive | 5 | 11.05% [3.69%, 17.34%] | 11.05% (1.62% to 20.47%) | - |
| `sessm_control` | Naive | 10 | 10.94% [2.99%, 18.31%] | 10.94% (0.37% to 21.52%) | - |
| `sessm_control` | Rate-aware, fitted | 1 | 8.89% [3.18%, 13.90%] | 8.89% (1.49% to 16.29%) | -2.76 (-5.12 to -0.40) |
| `sessm_control` | Rate-aware, fitted | 5 | 8.31% [2.75%, 13.22%] | 8.31% (1.09% to 15.54%) | -2.73 (-5.30 to -0.16) |
| `sessm_control` | Rate-aware, fitted | 10 | 7.65% [2.05%, 12.31%] | 7.65% (0.56% to 14.73%) | -3.29 (-7.23 to +0.64) |
| `sessm_control` | Capture-aware | 1 | 11.72% [4.40%, 18.24%] | 11.72% (2.17% to 21.28%) | +0.07 (-0.30 to +0.44) |
| `sessm_control` | Capture-aware | 5 | 13.26% [6.26%, 18.99%] | 13.26% (4.47% to 22.05%) | +2.21 (-0.60 to +5.02) |
| `sessm_control` | Capture-aware | 10 | 15.88% [7.24%, 23.85%] | 15.88% (4.42% to 27.35%) | +4.94 (+0.99 to +8.90) |
| `sessm_control` | Oracle | 1 | 11.88% [4.69%, 18.12%] | 11.88% (2.61% to 21.15%) | +0.23 (-0.12 to +0.58) |
| `sessm_control` | Oracle | 5 | 14.83% [7.29%, 21.06%] | 14.83% (5.32% to 24.34%) | +3.78 (+1.83 to +5.73) |
| `sessm_control` | Oracle | 10 | 17.65% [9.90%, 23.97%] | 17.65% (7.93% to 27.36%) | +6.71 (+2.50 to +10.91) |
| `sessm_control` | Baseline | 1 | 9.63% [3.77%, 15.20%] | 9.63% (1.74% to 17.52%) | -2.02 (-5.94 to +1.89) |
| `sessm_control` | Baseline | 5 | 10.64% [5.05%, 16.40%] | 10.64% (2.80% to 18.48%) | -0.41 (-4.61 to +3.80) |
| `sessm_control` | Baseline | 10 | 15.06% [9.00%, 20.83%] | 15.06% (6.89% to 23.23%) | +4.12 (-3.02 to +11.25) |
| `sessm_r1` | Naive | 1 | 10.49% [0.88%, 20.74%] | 10.49% (0.00% to 24.20%) | - |
| `sessm_r1` | Naive | 5 | 10.54% [0.80%, 21.95%] | 10.54% (0.00% to 25.14%) | - |
| `sessm_r1` | Naive | 10 | 10.14% [0.70%, 21.28%] | 10.14% (0.00% to 24.34%) | - |
| `sessm_r1` | Rate-aware, fitted | 1 | 7.76% [0.00%, 17.66%] | 7.76% (0.00% to 19.95%) | -2.73 (-5.98 to +0.52) |
| `sessm_r1` | Rate-aware, fitted | 5 | 7.83% [0.00%, 16.65%] | 7.83% (0.00% to 19.32%) | -2.71 (-6.37 to +0.95) |
| `sessm_r1` | Rate-aware, fitted | 10 | 7.81% [0.00%, 17.37%] | 7.81% (0.00% to 19.80%) | -2.33 (-5.96 to +1.30) |
| `sessm_r1` | Capture-aware | 1 | 10.49% [0.94%, 21.21%] | 10.49% (0.00% to 24.48%) | +0.00 (+0.00 to +0.00) |
| `sessm_r1` | Capture-aware | 5 | 10.25% [1.70%, 19.72%] | 10.25% (0.00% to 22.69%) | -0.29 (-3.86 to +3.29) |
| `sessm_r1` | Capture-aware | 10 | 10.02% [1.80%, 19.57%] | 10.02% (0.00% to 22.29%) | -0.12 (-2.93 to +2.69) |
| `sessm_r1` | Oracle | 1 | 10.09% [0.90%, 20.60%] | 10.09% (0.00% to 23.69%) | -0.40 (-1.02 to +0.22) |
| `sessm_r1` | Oracle | 5 | 9.22% [1.94%, 16.98%] | 9.22% (0.00% to 19.60%) | -1.32 (-6.38 to +3.73) |
| `sessm_r1` | Oracle | 10 | 9.56% [2.02%, 18.17%] | 9.56% (0.00% to 20.71%) | -0.58 (-4.58 to +3.41) |
| `sessm_r1` | Baseline | 1 | 8.23% [1.65%, 14.98%] | 8.23% (0.00% to 17.43%) | -2.26 (-8.11 to +3.59) |
| `sessm_r1` | Baseline | 5 | 8.24% [1.59%, 15.53%] | 8.24% (0.00% to 17.86%) | -2.30 (-8.60 to +3.99) |
| `sessm_r1` | Baseline | 10 | 8.62% [1.88%, 15.43%] | 8.62% (0.00% to 17.98%) | -1.52 (-7.45 to +4.42) |
