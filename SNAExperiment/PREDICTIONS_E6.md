# Predictions for E6: the device decoy mechanism

Written before the run. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

Stage 1 (this version) is committed before any E6 run, the dry run included. Its expectations are directional, recorded as given, and the dry run may contradict them. Stage 2 adds numeric ranges from the dry run; where the dry run contradicts a stage 1 expectation, the stage 1 text stays and the dry result is written beside it.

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
- **Stage 2:** the dry run, `results/E6_dry_run/`, 40 runs per cell on the dry-run seeds.

## Arithmetic used throughout

Stage 2 ranges as `PREDICTIONS_E2.md` and `PREDICTIONS_E3.md`: the dry rate (or lead) ± 2.58 times the combined standard error of the dry estimate and of a 400-run estimate. Rate ranges are clipped to 0% and 100%; lead ranges are not.

**Directions.** "Above" and "below" mean the two 95% intervals lie wholly apart in that order. "Equal within the intervals" means the two intervals overlap. Every arm of a law uses the same traffic seeds, run by run.

## 1. Regression guard

**Stage 1 expectation.** The control at W0 reproduces `REFERENCE_R1` in `sna/reporte.py` (K = 1 4.67% [4.21, 5.18], K = 5 13.05% [11.92, 14.21], K = 10 51.44% [49.54, 53.42]), and the bit-for-bit tests pass. Can fail.

**Basis.** The W0 control is E2's control on new seeds and new models: the same configuration and observer.

**Fails if** the naive observer's interval at W0, control, does not overlap the reference interval at K = 1, 5 or 10, or a bit-for-bit test (`tests/test_e.py::test_defaults_give_the_run_bit_for_bit`, `tests/test_e6.py::test_written_out_defaults_give_the_run_bit_for_bit`) fails at the run's commit.

**Can fail.** Yes.

## 2. Hourly batch removes the silence cue

**Stage 1 expectation.** At the low law, the rule 1 arm at exact times has higher naive K = 5 and K = 10 rates than the rule 1 arm with the hourly batch. Basis: with one decoy an hour, a 38-minute window holds a given decoy identity's packets only about 63% of the time, and the hourly batch widens the window to about 98 minutes. Can fail.

**Basis.** As stated in the expectation.

**Fails if** at the low law the naive rate of r1exact is not above r1's at K = 5 or at K = 10.

**Can fail.** Yes.

## 3. The mechanism lowers the naive observer's K = 5 and K = 10

**Stage 1 expectation.** At W0 and low, the rule 1 arm with the batch is below the control. A rough hand estimate puts K = 10 near 10% at W0 from the batch alone. Treat that number as a guess; the dry run replaces it. Can fail.

**Basis.** As stated in the expectation. The 10% figure is a guess and is not judged.

**Fails if** at W0 or at low the naive rate of r1 is not below the control's at K = 5 or at K = 10.

**Can fail.** Yes.

## 4. The skip

**Stage 1 expectation.** At the low law, the arm with the skip has a naive K = 1 rate no higher than the arm without it. Basis: the skip removes the extra submission in about half of single captures. Caveat: a regular schedule has less background variance, so the net effect could be nil. Can fail.

**Basis.** As stated in the expectation. By the arithmetic in the parameters, the skip removes 22% of the hourly decoys at the low law (0.78 an hour kept, against 1.00).

**Fails if** at the low law the naive K = 1 rate of r1 (with the skip) is above r1noskip's.

**Can fail.** Yes.

## 5. Rule 2

**Stage 1 expectation.** The naive and rate-aware observers' rates with rules 1 and 2 equal the rule 1 arm's within the intervals, because partials on every submission scale the clue and the background together. The capture-aware observer's K rates fall below the rule 1 arm's, because partials break its grouping of three packets into captures. The oracle, told the true captures, falls less or not at all. Can fail.

**Basis.** As stated in the expectation.

**Fails if**, at any law (W0, low, sess):
- the naive or the fitted rate-aware observer's interval in r12 does not overlap r1's, at K = 1, 5 or 10; or
- the capture-aware observer's rate in r12 is not below r1's at K = 5 or at K = 10; or
- the oracle's fall from r1 to r12 (r1 minus r12, in points) is larger than the capture-aware observer's, at K = 5 or at K = 10.

**Can fail.** Yes.

## 6. Sessions stay exposed

**Stage 1 expectation.** At the sess law, every arm's K = 1 rate is above chance, and no arm brings it to chance. Can fail.

**Basis.** As stated in the expectation. Under W2mis the real device always has sessions and most decoy identities have none (E3: 11.25% against 1.40% chance for the naive observer).

**Fails if** at the sess law, in any arm, the naive observer's K = 1 interval does not lie wholly above its chance rate. The other observers are reported and not judged.

**Can fail.** Yes.

## 7. Baseline observer (open)

**Stage 1 expectation.** At W0 and low it equals the naive observer within the intervals, because every identity has the same rate. At sess it is open. If it beats the naive observer in the mechanism arms, report that first: the mechanism's protection came from heterogeneity and not from cancellation.

**Basis.** As stated in the expectation. The formula is given above, under "The baseline observer".

**Fails if** at W0 or low, in any arm, the baseline observer's interval does not overlap the naive observer's at K = 1, 5 or 10. At sess: not judged.

**Reporting rule.** If in any mechanism arm (r1, r1exact, r1noskip, r12) at any law the baseline observer's rate lies above the naive observer's (intervals wholly apart) at K = 1, 5 or 10, the E6 results state that first.

**Can fail.** Yes, at W0 and low.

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
