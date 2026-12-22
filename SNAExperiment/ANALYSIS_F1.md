# F1 analysis: what the baseline shows

This document pulls the F1 results together. It adds new read-only analyses of the committed tables. It has two parts:

- **Part 1, findings.** Numbers and what they show, with no claims about the paper.
- **Part 2, interpretation.** It is marked as such. Each point names the evidence it rests on.

**Sources.**

- `RESULTS_F1.md`: the item verdicts, the skip-window check, and the groups at R = 100 and 300.
- `results/F1/TABLES_F.json` and `results/F1/TABLES_F_groups_R100_R300.json`.
- `results/F1/analysis_f1.json`: every derived table below. `python analyze_f1.py` rebuilds it from the two table files, with no simulation and no raw files.
- A page with the charts: https://claude.ai/artifact/R8STy2YXSTrTMHxtwG6hy8. It is private until Sam shares it.

**Terms.**

- **Rate:** the share of registry records whose device is named, with a 95% interval that resamples whole runs.
- **Chance:** a uniform guess among the feasible identities.
- **Lift:** rate over chance.
- **Mixed population:** the F population (the joint W2 law with the daily factor).
- **Mechanism:** the device decoy mechanism with the F defaults (rule 1 with the 40-minute skip, six partials, the hourly batch).

## Part 1: findings

### 1. The headline rates

Passive observer, all records:

| Cell | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| Mixed, mechanism on (`F1_main`) | 18.39% [5.53, 30.99], lift 18.5 | 7.23% [5.45, 9.03], lift 14.9 | 3.13% [2.49, 3.84], lift 12.8 |
| Mixed, mechanism off (`F1_off_mixed`) | 18.39% [6.42, 29.72], lift 13.1 | 8.15% [5.92, 11.07], lift 11.9 | 5.35% [4.46, 6.54], lift 16.0 |
| W0, mechanism on (`F1_w0_bridge`) | 2.23% [1.74, 2.75], lift 2.3 | 1.21% [0.96, 1.48], lift 2.5 | 0.69% [0.60, 0.78], lift 2.8 |
| W0, mechanism off (`F1_off_w0`) | 4.36% [3.84, 4.85], lift 3.9 | 2.54% [2.33, 2.76], lift 4.6 | 1.33% [1.26, 1.40], lift 4.9 |

- **The mixed population leaks far more than W0.** At every R, with the mechanism on or off, its lift is 12 to 19, against 2 to 5 in W0.
- **`F1_off_w0` reproduces E1.** 23 of 24 vantage rates lie inside E1's intervals, and the one outside misses by 0.004 points.

### 2. The mechanism's effect on the whole cell

On minus off, paired by run id (both cells use the same evaluation seed for a run id):

| Population | R | Passive observer | Relative | Content server | Relative |
|---|---|---|---|---|---|
| Mixed | 1 | +0.00 [−3.04, +2.77] points | 0% | +1.15 [−0.97, +3.91] | +6% |
| Mixed | 100 | −0.92 [−3.74, +1.65] | −11% | +0.20 [−2.75, +2.78] | +2% |
| Mixed | 300 | −2.22 [−3.41, −1.09] | −41% | −1.32 [−2.59, −0.19] | −24% |
| W0 | 1 | −2.12 [−2.76, −1.50] | −49% | −0.77 [−1.14, −0.37] | −15% |
| W0 | 100 | −1.32 [−1.65, −1.01] | −52% | −0.55 [−0.82, −0.27] | −18% |
| W0 | 300 | −0.64 [−0.76, −0.53] | −48% | −0.26 [−0.36, −0.16] | −16% |

- **In W0** the mechanism halves the passive observer's rate at every R.
- **In the mixed population** it has no measurable effect at R = 1 or 100. At R = 300 it lowers the rate by 41%.
- **At the content server** the mechanism lowers the rate less than at the passive observer, in every cell.

### 3. Who is named: the busiest devices

All groups are by realized rate. The pool is the cell's real devices, all runs pooled. At R = 1 a run has one real device, so a group there is a set of runs.

**Mechanism on (`F1_main`), passive observer:**

| R | All | Top 1% | Top 5% | Top decile | High tertile | The other 95% |
|---|---|---|---|---|---|---|
| 1 | 18.39% | 77.01% | 50.07% | 38.83% | 24.59% | 5.00% |
| 100 | 7.23% | 48.78% [38.24, 58.61] | 23.55% [17.95, 28.84] | 16.94% | 9.90% | 0.73% [0.33, 1.23] |
| 300 | 3.13% | 26.80% [20.72, 32.79] | 11.81% [9.24, 14.50] | 8.01% | 4.27% | 0.16% [0.06, 0.29] |

**The same groups' share of the right decisions:**

| R | Top 1% | Top 5% | Top decile | High tertile | The other 95% |
|---|---|---|---|---|---|
| 1 | 43.62% | 80.88% | 89.44% | 98.94% | 19.12% |
| 100 | 79.47% | 92.75% | 97.78% | 99.66% | 7.25% |
| 300 | 75.09% | 96.17% | 98.50% | 100.00% | 3.83% |

- **The cut points.** The top 1% send more than about 20 captures an hour; at R = 1 the cut is 23.3. The top 5% send more than about 9 to 11 an hour.
- **At R = 100 and 300 the leak is a property of the busiest devices.**
  - The top 5% hold 93% to 96% of the right decisions.
  - The other 95% are named 0.73% and 0.16% of the time. That is 1.5 and 0.7 times chance (0.49% and 0.24%).

### 4. How many devices are ever named

Passive observer, all runs pooled:

| Cell | R | Real devices | Named at least once | Right decisions held by the top 1% of devices |
|---|---|---|---|---|
| `F1_main` | 100 | 10,300 | 80 (0.78%) | 100% |
| `F1_main` | 300 | 30,800 | 120 (0.39%) | 100% |
| `F1_off_mixed` | 100 | 10,300 | 185 (1.80%) | 93.50% |
| `F1_off_mixed` | 300 | 30,800 | 316 (1.03%) | 99.85% |

- **The mechanism halves or more the number of devices ever named:** 185 to 80 at R = 100, and 316 to 120 at R = 300.
- **Some devices are named on most of their records.** Among devices with at least 10 records in `F1_main`, the share named on half their records or more is:
  - 7.54% at R = 100 (of 650 devices);
  - 3.09% at R = 300 (of 2,073 devices).

### 5. The mechanism by group

Passive observer, on minus off, paired by run id:

| Group | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| All | +0.00 [−3.04, +2.77] | −0.92 [−3.74, +1.65] | −2.22 [−3.41, −1.09] |
| High tertile | −0.23 [−4.08, +3.28] | −1.23 [−5.16, +2.22] | −3.25 [−5.03, −1.78] |
| Top 5% | +1.39 [−11.62, +10.51] | −2.85 [−10.62, +4.70] | −6.93 [−10.97, −3.00] |
| Top 1% | not judged (one run) | −3.95 [−17.71, +10.10] | −13.46 [−21.90, −5.32] |
| Sessions | −1.26 [−7.99, +6.12] | −1.07 [−10.31, +7.06] | −7.19 [−11.41, −3.04] |
| No sessions | +0.57 [−2.21, +2.74] | −1.29 [−2.36, −0.21] | −0.30 [−0.65, +0.04] |
| The other 95% | −0.72 [−4.02, +2.92] | +0.04 [−0.45, +0.57] | −0.20 [−0.38, −0.04] |

- **At R = 300** the mechanism's whole-cell effect comes from the busiest devices. The top 1% fall from 40.26% to 26.80%.
- **At R = 100** no group except "no sessions" moves with its interval clear of zero.
- **In W0** the mechanism lowers every tertile at every R. See `analysis_f1.json`, `mechanism_by_group`.

### 6. What lowers the busiest devices' cover

Decoy records an hour per real device, `F1_main`:

| R | Low tertile | Middle tertile | High tertile |
|---|---|---|---|
| 1 | 0.68 of 1.29 records (53%) | 0.36 of 2.18 (17%) | 0.11 of 7.01 (2%) |
| 100 | 0.69 of 1.30 (53%) | 0.31 of 2.34 (13%) | 0.08 of 7.28 (1%) |
| 300 | 0.69 of 1.32 (52%) | 0.31 of 2.34 (13%) | 0.08 of 7.29 (1%) |

The share is decoy records over all of a device's records.

**The skip-window check** (`check_f1_skip.py`, R = 1, 400 paired scratch runs) showed that the skip is not the cause:

- Without the skip, busy devices send 1.00 decoy an hour instead of 0.12. Their rate does not move: 11.65% against 11.62%.
- The observer names the device when it is the busiest sender in the hour before a batch. In those batches 76% of its records are named, and 97% of right picks fall in batches where the device has 10 or more records.
- The raw files cannot give this batch-level view at R = 100 and 300.

### 7. Insiders against the passive observer

The best vantage is the content server in every cell. Its gain over the passive observer:

| Cell | R = 1 | R = 100 | R = 300 | Intervals apart |
|---|---|---|---|---|
| `F1_main` | +1.20 points (×1.07) | +1.39 (×1.19) | +1.10 (×1.35) | at no R |
| `F1_off_mixed` | +0.05 (×1.00) | +0.27 (×1.03) | +0.19 (×1.04) | at no R |
| `F1_w0_bridge` | +2.13 (×1.95) | +1.29 (×2.06) | +0.63 (×1.91) | at every R |
| `F1_off_w0` | +0.77 (×1.18) | +0.52 (×1.20) | +0.25 (×1.18) | at R = 100 and 300 |

- **In the mixed population**, no insider is apart from the passive observer at any R.
- **In W0 with the mechanism**, the content server names the device about twice as often as the passive observer, at every R.

### 8. E1's controls under the F mechanism

- **No holds.** The content server jumps: 55.82%, 36.13% and 19.66%, against 19.59%, 8.62% and 4.22% in `F1_main`, apart at every R. The passive observer does not move.
- **The three first-relay controls.** No control is apart from `F1_main` at any vantage and R, except one flip (no holds, combined, R = 300; see `RESULTS_F1.md`, item 8). Their point estimates mostly go against E1's directions.

### 9. Confidence

The ROC area of the calibrated confidence, passive observer:

| Cell | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| `F1_main` | 0.499 | 0.640 | 0.639 |
| `F1_off_mixed` | 0.532 | 0.690 | 0.697 |
| `F1_w0_bridge` | 0.608 | 0.512 | 0.519 |
| `F1_off_w0` | 0.570 | 0.515 | 0.538 |

In the mixed population at R = 100 and 300, the attacker's confidence ranks right picks above wrong ones, weakly (0.64 to 0.70; 1.0 would separate them fully). In W0 it does not (0.51 to 0.54).

### 10. R = 1 in the mixed population is unstable

- **Three estimates of the same cell disagree.** `F1_main`'s passive rate at R = 1 was:
  - 6.83% in the dry run (30 runs);
  - 18.39% in the full run (100 runs);
  - 8.56% in the skip check's 40-minute arm (400 scratch runs).
- **A few runs carry the rate.** In the full run, one run holds 43.6% of `F1_main`'s right decisions, and five runs hold 84.3%. Only 16 of 100 runs have any right decision.
- **The interval is wide:** 5.53% to 30.99%.

### 11. Traffic cost

Per identity, an hour, mixed population:

| R | First-hop packets, on / off | Registry records, real / decoy |
|---|---|---|
| 1 | 31.2 / 9.2 | 3.08 / 0.39 |
| 100 | 31.4 / 9.3 | 3.11 / 0.38 |
| 300 | 32.8 / 9.8 | 3.28 / 0.36 |

- **First-hop traffic:** the mechanism multiplies it about 3.4 times. Six partials turn each submission's 3 packets into 9.
- **Registry records:** it adds about 12% more, all decoys.
- **Latency:** 69% of records publish in the first batch after capture and 31% in the second. The mean is 49 minutes, against 19 minutes with the mechanism off.

## Part 2: interpretation

These points go beyond the numbers. Each names its evidence.

**A. The average rate hides the exposure that matters.** A whole-cell rate is a rate over records. In the mixed population, the busiest few percent of devices make most of the records that get named, so the cell's rate mostly measures them. For most devices the rate overstates their exposure; for the busiest it understates it. In `F1_main` at R = 100 the cell rate is 7.23%, but:

- the other 95% are at 0.73%, near chance;
- the top 1% are at 48.78%.

Evidence: findings 3 and 4. The F tables should report the tail (the top 5% and top 1%) beside every whole-cell rate.

**B. The mechanism, as built, does not cover heavy use.** Rule 1 adds at most one decoy an hour per identity. A busy hour is 10 to 25 or more submissions. Decoys therefore cover quiet devices, which were already near chance, and leave heavy users' hourly volume exposed.

Evidence:

- findings 3, 5 and 6;
- the skip-window check, at R = 1;
- R = 100 is consistent with it: no group moves except "no sessions".

The batch-level mechanism has been measured at R = 1 only.

**C. A larger crowd helps the busiest devices with the mechanism on.** At R = 300 the mechanism cuts the top 1%'s rate by a third (40.26% to 26.80%); at R = 100 it does not move it. The tables do not show why. One candidate: with more identities, each batch holds more decoys and partials in absolute numbers, so the busiest sender stands out less. This is a hypothesis, untested.

Evidence: finding 5.

**D. The internal separation holds; the network-level leak dominates.** In the mixed population, no insider vantage does better than the passive observer with intervals apart. The content server's gain is 1.4 points at most. So compromising one component adds little to what the network already shows.

The exception is W0 with the mechanism on. There the content server doubles the passive observer's rate, because the mechanism lowers the passive observer's rate by about 50% and the content server's by about 16%. Whatever the content server sees is less affected by decoys.

Evidence: findings 2 and 7. F4 (the Decoy-Classifier) is the place to test whether the content server tells decoys apart.

**E. The holds at the content server matter, even under the hourly batch.** Without them the content server names the device 3 to 6 times as often as the passive observer.

Evidence: finding 8.

**F. Confidence helps the attacker a little. It does not let it single out its hits.** In the mixed population at R = 100 and 300, confidence ranks right picks above wrong ones (ROC area 0.64 to 0.70). That is a weak ranking.

Two rates must be kept apart:

- **Caught.** The share of a device's own records that are attributed to it. For the top 1% in `F1_main` at R = 100 this is 48.78%.
- **Right.** Of all records attributed to a device, the share that are really its own. The attacker names one device for a whole batch, and most records in the batch belong to others. In scratch runs outside F1, this was about 6% for the top 1% with system decoys, and about 9% without them.

So a record attributed to a busy device is usually not that device's. F1's tables do not report the second rate. The G series reports both.

*Corrected. An earlier version of this point said that an attacker can pick out the records it has probably attributed. The evidence does not support that.*

Evidence: finding 9, with finding 3, and the scratch runs named above. `PREDICTIONS_F1.md` item 6 predicted 0.60 or lower, and it failed in `F1_main` at R = 100 and 300.

**G. What this means for the paper's claims.**

- **Per-record rates near chance for most devices.** The mixed population at R = 100 and 300 supports this, with the mechanism on: 0.73% and 0.16% for 95% of devices.
- **Insider no better than the passive observer.** Supported in the mixed population. Not supported for the content server in W0 with the mechanism on.
- **Protection for every device.** Not supported. A device in the top 1% by activity has about half of its records named by a passive observer at R = 100, and about a quarter at R = 300.
- **Rates at R = 1 in the mixed population.** These cannot be stated with useful precision from 100 runs (finding 10). The paper should use R = 100 and 300, or report R = 1 by group.

**H. Directions to test.** All are hypotheses about the mechanism, and changing it is Sam's decision:

- **Volume-matched cover.** Decoy bursts sized like real busy hours, sent by other identities, so that "busiest sender in the hour" stops pointing at one device.
- **Smoothing real submissions.** Cap each identity's submissions per batch, and carry the excess to the next batch, at a cost in latency.
- **Longer batches.** These raise the number of submissions per batch from everyone. Whether that helps the busiest device is unknown.
- **Population size.** Finding 5 suggests the mechanism works better with more identities. F6 varies the set size at R = 1.

**I. For the rest of the F series.**

- **F3.** Its predictions should be written knowing the skip-window check and finding 5. Its decoy-rate arms (2 and 3 an hour) are far below a busy hour's volume.
- **F2 and F11** report their groups by realized rate. Their tail rows should be read first.
- **Every F experiment at R = 1** in the mixed population needs either far more runs, or rates reported by group.
