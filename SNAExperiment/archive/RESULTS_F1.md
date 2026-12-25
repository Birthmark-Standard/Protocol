# Results of F1: the baseline

## The run

- **Code and predictions.** Commit 9bf908b on `main`, the merge of `sna-f`. `PREDICTIONS_F1.md` last changed at 49bc77e, before the run, and is unchanged since.
- **Cells and runs.** 8 cells at R = 1 and 100, 6 at R = 300. 100 runs per cell, except the two content-hold controls at R = 100, which ran 10 (the schedule in `FPLAN.md`). 2,020 runs.
- **Seeds and models.** Evaluation seeds: SHA-256 of `sna-f|R=<R>|run=<run id>`. Models fitted on each cell's configuration on the F model seeds, as the predictions state.
- **Machine.** Sam's Windows 11 machine, 22 workers, Python 3.15.2, numpy 2.5.5, scipy 1.18.1.
- **Time.** The runs took 26.3 hours:
  - R = 1: 8.0 hours;
  - R = 100: 1.4 hours for the six normal cells, and 3.9 hours for the two content-hold controls;
  - R = 300: 13.0 hours.

  The models took 4.5 minutes. The tables took 22 minutes, and the tables with the permutation check took 19 minutes.
- **Tables.**
  - `results/F1/TABLES_F.md` and `results/F1/TABLES_F.json`: the judged tables.
  - `results/F1/TABLES_F_shuffle_permutation.md` and `.json`: the same tables with `--shuffle-check permutation`.
- **Checks.** `tests/test_f.py` passed on the run machine before the run (34 tests). Every job has its runs (`run_info.json`). The run log has no errors.

Two notes on the files:

- **Encoding.** `run_log.txt` and `versions_before_run.txt` are UTF-16, the default of Windows PowerShell 5.1. They read correctly. Git treats them as binary, so it shows no line diffs for them.
- **Peak memory.** Peak memory reads NaN in `costs.json` and in both table build logs. The cause is a ctypes bug in the Windows path of `peak_rss_gb()`: the process handle was passed as a 32-bit integer. It was fixed after the run in `sna/f.py`. The fix touches cost reporting only.

## Reported first: at R = 1 the mechanism does not lower the match in the mixed population

The passive observer at R = 1:

| Cell | Rate |
|---|---|
| `F1_main` (mechanism on) | 18.39% [5.53%, 30.99%] |
| `F1_off_mixed` (mechanism off) | 18.39% [6.42%, 29.72%] |
| `F1_w0_bridge` (W0, mechanism on) | 2.23% [1.74%, 2.75%] |
| `F1_off_w0` (W0, mechanism off) | 4.36% [3.84%, 4.85%] |

In W0 the mechanism halves the rate, as in E6. In the mixed population it changes nothing at R = 1: 3,693 of 20,082 against 3,651 of 19,855 (18.390% against 18.388%).

**The matches come from the busiest devices.** The F1 tables split R = 1 by the real device's realized rate (tertiles over the cell's runs):

| Group, passive observer | `F1_main` | `F1_off_mixed` |
|---|---|---|
| Tertile 1 (low) | 0 of 1,339 | 0 of 1,386 |
| Tertile 2 | 39 of 3,885 (1.00%) | 72 of 4,052 (1.78%) |
| Tertile 3 (high) | 24.59% [8.13%, 40.15%] | 24.82% [10.06%, 38.47%] |

The high tertile holds 74% of `F1_main`'s records and 99% of its matches. A run has one real device, so these are 33 runs. That is why the interval spans 25 points at 100 runs.

**Busy devices get almost no decoys.** Rule 1 skips the hour's decoy when the device's last real submission left less than 40 minutes earlier. A busy device almost always has one. `F1_main` at R = 1, real devices by activity group:

| Activity group | Records an hour | Decoy records an hour | Decoy share |
|---|---|---|---|
| Low | 0.81 | 0.63 | 78% |
| Middle | 2.05 | 0.32 | 15% |
| High | 6.73 | 0.12 | 2% |

The mechanism covers the devices that were already hidden. The devices the passive observer names get 2% cover.

At R = 100 the mechanism lowers the rate a little (7.23% against 8.15%, intervals overlap). At R = 300 it lowers it with the intervals apart (3.13% against 5.35%).

## Summary of the comparison

| Item | Word |
|---|---|
| 1. Regression guard | partly |
| 2. The mechanism lowers the match | partly |
| 5. Vantages stay close | partly |
| 6. Confidence does not separate right from wrong | partly |
| 8. Controls | partly |
| 3. Still above chance at R = 1 | agrees |
| 4. The mixed population is easier than W0 without the mechanism | agrees |
| 7. W0 bridge | agrees |
| 9. Cost | not judged |

No item contradicts.

Word rule, as in the addendum to `PREDICTIONS_F1.md`:

- **contradicts:** every judged check fails;
- **agrees:** every judged check holds;
- **partly:** anything else.

The checks are those of the dry-run comparison, run on the full-run tables. Every row they judge is stable (at least 50 right and 50 wrong decisions).

## Comparison with the predictions

### 1. Regression guard: partly

**Prediction.** With the mechanism off on W0 (`F1_off_w0`), each vantage's rate at each R lies inside E1's interval for that vantage and R. The passive observer at R = 1 lies in 4.21% to 5.18%.

- **E1 part.** 23 of 24 rates lie inside E1's interval.
  - The one outside: the content server at R = 300, 1.580% [1.50%, 1.66%], against E1's lower bound of 1.584%.
- **The 4.21% to 5.18% part.** It holds: the passive observer at R = 1 is 4.36% [3.84%, 4.85%].
  - It also lies inside E1's own interval, 3.86% to 4.74%.

24 checks hold, 1 fails.

The dry run had every mechanism-off W0 rate below E1's. At 100 runs that gap is gone:

| R | Passive observer, `F1_off_w0` | E1 |
|---|---|---|
| 1 | 4.36% [3.84%, 4.85%] | 4.30% [3.86%, 4.74%] |
| 100 | 2.54% [2.33%, 2.76%] | 2.49% [2.29%, 2.69%] |
| 300 | 1.33% [1.26%, 1.40%] | 1.41% [1.32%, 1.50%] |

### 2. The mechanism lowers the match: partly

**Prediction.** In the mixed population, at every R, the passive observer's rate with the mechanism on (`F1_main`) is below its rate with the mechanism off (`F1_off_mixed`). At R = 1 the two intervals do not overlap.

| R | On | Off | On below off | Apart |
|---|---|---|---|---|
| 1 | 18.39% [5.53%, 30.99%] | 18.39% [6.42%, 29.72%] | fails (18.390% against 18.388%) | fails |
| 100 | 7.23% [5.45%, 9.03%] | 8.15% [5.92%, 11.07%] | holds | not judged |
| 300 | 3.13% [2.49%, 3.84%] | 5.35% [4.46%, 6.54%] | holds | not judged |

2 checks hold, 2 fail. The section "Reported first" gives the cause at R = 1.

### 3. Still above chance at R = 1: agrees

**Prediction.** With the mechanism on (`F1_main`), the passive observer's lower interval bound at R = 1 is above chance (0.99%).

The passive observer at R = 1 is 18.39% [5.53%, 30.99%]. The lower bound, 5.53%, is above 0.99%. 1 check holds.

### 4. The mixed population is easier than W0 without the mechanism: agrees

**Prediction.** With the mechanism off at R = 1, the passive observer's rate in the mixed population (`F1_off_mixed`) exceeds the W0 rate (`F1_off_w0`), with the intervals apart.

Mixed 18.39% [6.42%, 29.72%] against W0 4.36% [3.84%, 4.85%]. The intervals are apart. 1 check holds.

### 5. Vantages stay close: partly

**Prediction.** At R = 1 with the mechanism on (`F1_main`), every vantage's rate is below the passive observer's rate with the mechanism off (`F1_off_mixed`), and the best vantage is less than 2 percentage points above the passive observer (`F1_main`).

- **First part.** The mechanism-off passive rate is 18.388%. Seven vantages are not below it:
  - the passive observer, both first hops and the gatekeeper are at 18.390%;
  - the combined vantage is at 18.506%;
  - the validator is at 18.763%;
  - the content server is at 19.590%.

  The credential processor, at 18.386%, is below it.
- **Second part.** It holds. The best vantage, the content server (19.59%), is 1.20 points above the passive observer (18.39%).

2 checks hold, 7 fail. Six of the seven fails are within 0.4 points. The first part fails because the mechanism does not move the R = 1 rate (item 2).

**Supplementary row, relative boost** (the best vantage's rate over the passive observer's; the content server is the best vantage in every cell):

| Cell | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| `F1_main` | 1.07 | 1.19 | 1.35 |
| `F1_off_mixed` | 1.00 | 1.03 | 1.04 |
| `F1_off_w0` | 1.18 | 1.20 | 1.18 |
| `F1_w0_bridge` | 1.95 | 2.06 | 1.91 |
| `F1_ctl_no_holds` | 3.23 | 4.83 | 5.58 |
| `F1_ctl_first_relay_cred` | 1.03 | 1.45 | 1.29 |
| `F1_ctl_first_relay_content` | 1.03 | 1.12 | not run |
| `F1_ctl_first_relay_f` | 1.08 | 1.31 | not run |

E1's main run gave about 1.17. `F1_off_w0` reproduces it. With the mechanism on in W0 (`F1_w0_bridge`), the content server names the device about twice as often as the passive observer, at every R. For example, at R = 1 it is 4.36% [3.94%, 4.77%] against 2.23%. The mechanism lowers the passive observer's rate more than the content server's. The tables do not show why.

### 6. Confidence does not separate right from wrong: partly

**Prediction.** The ROC area of the calibrated confidence is 0.60 or lower for every vantage in every mechanism-on cell where it is measurable.

All 128 rows are measurable. 58 are above 0.60. The count above 0.60 by cell and R, with the range of the eight rows:

| Cell | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| `F1_main` | 0 of 8 (0.499 to 0.551) | 8 of 8 (0.640 to 0.674) | 8 of 8 (0.633 to 0.641) |
| `F1_w0_bridge` | 6 of 8 (0.571 to 0.624) | 0 of 8 (0.509 to 0.553) | 0 of 8 (0.515 to 0.552) |
| `F1_ctl_no_holds` | 2 of 8 (0.540 to 0.805) | 8 of 8 (0.741 to 0.802) | 8 of 8 (0.615 to 0.719) |
| `F1_ctl_first_relay_cred` | 0 of 8 (0.501 to 0.568) | 8 of 8 (0.631 to 0.653) | 8 of 8 (0.643 to 0.656) |
| `F1_ctl_first_relay_content` | 0 of 8 (0.448 to 0.457) | 1 of 8 (0.478 to 0.642) | not run |
| `F1_ctl_first_relay_f` | 0 of 8 (0.433 to 0.482) | 1 of 8 (0.467 to 0.604) | not run |

70 checks hold, 58 fail.

- **The supplementary split** (the addendum's rows):
  - `F1_main`: 0 of 8 at R = 1, 8 of 8 at R = 100, 8 of 8 at R = 300.
  - Controls: 2 of 32 at R = 1, 18 of 32 at R = 100, 16 of 16 at R = 300.
- **`F1_main` itself fails at R = 100 and 300.** There, confidence separates right from wrong more than in E1 (E1's areas: 0.512 to 0.559).
- **The dry run's ROC areas far below 0.5 at R = 1 do not hold at 100 runs.** `F1_main`'s passive observer moved from 0.198 to 0.499, and the content-hold control's from 0.055 to 0.456.

### 7. W0 bridge: agrees

**Prediction.** The mechanism-on W0 passive rate at R = 1 (`F1_w0_bridge`) lies inside E6's W0 interval for rule 1 plus batch: 2.02% to 2.59%.

The rate is 2.23% [1.74%, 2.75%], inside 2.02% to 2.59%. 1 check holds. E6's value was 2.30%.

### 8. Controls: partly

**Prediction.** The label shuffle sits at chance, inside its interval. Each of E1's other controls moves in the same direction from its main cell as in E1.

**Label shuffle, the judged table** (interval resampling whole runs): 140 of 154 rows hold. 14 lie below chance:

- `F1_ctl_first_relay_content` at R = 1, all 7 vantages: 0.17% to 0.29%, against 0.99%;
- `F1_ctl_no_holds` at R = 1, 6 vantages (every vantage except the content server): 0.33% to 0.34%, against 0.93% to 0.98%;
- `F1_ctl_no_holds` at R = 100, gatekeeper: 0.35% [0.22%, 0.47%], against 0.49%.

None lies above chance.

**Label shuffle, the permutation check** (`TABLES_F_shuffle_permutation.md`): every passive-observer row lies inside its permutation band, 22 of 22. The other vantages store no permutation draws, so the check gives them the comparator only, with no judgment. This option is off by default, and the item is judged on the bootstrap table above.

**Directions.** 62 pairs have an E1 direction. 18 pairs have none and are reported, not judged.

| Result | Pairs |
|---|---|
| Same direction, intervals apart | 3 |
| Not apart | 58 |
| Flip | 1 |

- **Same direction, apart:** the content server under no holds is up at every R, as in E1: 55.82% against 19.59% at R = 1, 36.13% against 8.62% at R = 100, and 19.66% against 4.22% at R = 300.
- **The flip:** no holds, combined, R = 300. E1 is down. F is up: 5.13% [4.57%, 5.72%] against main 3.24% [2.59%, 3.89%].
- **Not apart, but the point estimate goes against E1:** 49 of the 62 pairs. Two examples:
  - Under the content-hold controls, E1 is up at every vantage. In F the point estimates are down at R = 100: 4.30% [1.93%, 8.10%] against 7.23% [5.45%, 9.03%] for the passive observer. Those cells have 10 runs.
  - Under no holds, E1 is down. In F, the point estimates are up at R = 100 and 300 for every vantage except the content server.

201 checks hold, 15 fail, 18 not judged. The fails are 14 shuffle rows and 1 flip.

### 9. Cost: not judged

**Prediction.** F1's total hours, at the runs per cell proposed in stage A, land within 30% of the stage A estimate. The estimate is on 4 workers of the cloud container: 7.7 hours at R = 1, 5.9 at R = 100 and 11.3 at R = 300 (100 runs), 24.9 in all.

The run met neither condition of the item:

- It ran on another machine, with 22 workers.
- The two content-hold controls at R = 100 ran 10 runs, not 100.

So the item is not judged. The measured figures:

- **Wall time.** 26.3 hours of runs, against the stage A estimate of 24.9 hours and the revised schedule's 26.8 hours.
- **Worker time per run.** On this machine each run took more worker seconds than in the cloud dry run:

  | R | Worker hours, full run | The same runs at the dry run's per-run cost | Ratio |
  |---|---|---|---|
  | 1 | 152.0 | 41.5 | 3.7 |
  | 100 | 82.3 | 21.7 | 3.8 |
  | 300 | 272.3 | 42.2 | 6.5 |

  By cell the ratio runs from 1.9 (`F1_off_w0` at R = 1) to 8.2 (`F1_main` at R = 300).

22 workers on this machine did the work of about 6 cloud workers at R = 1, and about 3.4 at R = 300. A run at R = 300 used 3.8 GB in the dry run, so 22 workers need about 84 GB. Peak memory was not recorded (the NaN above), so the tables cannot tell whether R = 300 ran short of memory.

## Rows against the dry-run ranges

166 of 176 rows lie inside the ranges of the addendum to `PREDICTIONS_F1.md`. The R = 300 ranges assumed 30 runs, and the full run had 100. Outside:

| Cell | R | Vantage | Full run | Range |
|---|---|---|---|---|
| `F1_main` | 1 | Passive observer | 18.39% | 0.00% to 14.66% |
| `F1_main` | 1 | First hop, credential | 18.39% | 0.00% to 14.96% |
| `F1_main` | 1 | First hop, content | 18.39% | 0.00% to 14.86% |
| `F1_main` | 1 | Credential processor | 18.39% | 0.00% to 14.74% |
| `F1_main` | 1 | Validator | 18.76% | 0.00% to 17.70% |
| `F1_main` | 1 | Gatekeeper | 18.39% | 0.00% to 14.48% |
| `F1_main` | 1 | Content server | 19.59% | 0.49% to 18.03% |
| `F1_main` | 1 | Combined | 18.51% | 0.00% to 15.17% |
| `F1_ctl_no_holds` | 1 | Validator | 17.36% | 0.00% to 17.31% |
| `F1_ctl_no_holds` | 1 | Content server | 55.82% | 49.61% to 54.45% |

Every `F1_main` row at R = 1 is above its range. The dry run's 30 runs at R = 1 gave `F1_main` 6.83%. At R = 1 in the mixed population nearly every match comes from the third of runs whose device is busiest (the section "Reported first"). 30 runs hold about 10 such runs, so the dry value depended on which 10 they were.

## Notes for the next experiments

- **R = 1 in the mixed population.** A rate over all records is the busy third's rate, diluted. The tertile rows say more than the headline rate.
- **Rule 1's skip window.** It removes the decoys of exactly the devices the observer names. F3's skip window arm (none against 40 minutes) tests this directly.
- **Workers on this machine.** More workers did not mean proportionally more throughput, at R = 300 least of all. With the memory fix, the next run's costs will show peak memory per cell.
- **PowerShell.** PowerShell 7 (`pwsh`) writes UTF-8 by default, so its logs diff as text.

## Addendum: the skip window is not the cause

This section was appended after the results above. The text above it is unchanged. It supersedes the note "Rule 1's skip window" under "Notes for the next experiments".

**The question.** At R = 1 in the mixed population, busy devices get 2% decoy cover, because rule 1 skips the hour's decoy after a recent real submission. Does the skip window cause the busy devices to be named?

**The check.** `check_f1_skip.py` runs the passive observer on `F1_main` at R = 1 in two arms on the same 400 runs:

- **40-minute skip:** the F1 configuration.
- **No skip:** every identity sends one decoy each hour.

The details of the check:

- **Seeds.** Scratch seeds, 2,190,000,000 + run id. They are neither the F evaluation seeds nor the F dry seeds. Both arms use the same seed for a run, so a run has the same population in both.
- **Models.** Each arm has its own timing model on the F model seeds. The 40-minute arm's model is `F1_main`'s, hash `912455df9553b195`, as in the full run.
- **Output.** `results/F1_skip_check/output.txt`.

This is a diagnostic, not an F experiment. No predictions were written for it.

**Result: removing the skip changes nothing.**

| Group | Runs | Own decoys an hour (40-minute skip / no skip) | 40-minute skip | No skip | No skip minus 40-minute skip, paired |
|---|---|---|---|---|---|
| All | 400 | 0.34 / 1.00 | 8.56% [4.38%, 13.83%] | 8.54% [4.34%, 14.14%] | −0.02 [−0.19, +0.14] points |
| Tertile 1 (low) | 88 | 0.68 / 1.00 | 0 of 3,624 | 0 | 0 |
| Tertile 2 | 157 | 0.37 / 1.00 | 0.12% (21 of 17,901) | 0.12% (21) | 0 |
| Tertile 3 (high) | 155 | 0.12 / 1.00 | 11.65% [6.08%, 18.52%] | 11.62% [6.10%, 18.66%] | −0.03 [−0.25, +0.20] points |
| Sessions | 84 | 0.33 / 1.00 | 20.26% [8.54%, 34.20%] | 20.28% [8.68%, 33.88%] | +0.02 [−0.30, +0.34] points |
| No sessions | 316 | 0.34 / 1.00 | 4.46% [1.73%, 7.53%] | 4.43% [1.74%, 7.50%] | −0.03 [−0.23, +0.16] points |

Without the skip, busy devices send eight times as many decoys (1.00 an hour against 0.12). Their rate does not move. 383 of 400 runs have the same right count in both arms.

**What names the device: its own volume in the hour before a batch.** These figures cover the 50 runs with any right pick (40-minute skip arm), batch by batch:

| Device's rank by submissions sent in the hour before the batch | Device records | Right | Share of all right picks |
|---|---|---|---|
| 1 (the busiest identity) | 6,469 | 75.7% | 71.2% |
| 2 | 4,761 | 28.3% | 19.6% |
| 3 | 2,965 | 9.2% | 4.0% |
| 4 to 5 | 3,878 | 5.7% | 3.2% |
| 6 to 10 | 4,066 | 1.9% | 1.1% |
| 11 or lower | 6,396 | 1.0% | 0.9% |

| Device records in the batch | Device records | Right | Share of all right picks |
|---|---|---|---|
| 1 to 9 | 9,052 | 1.9% | 2.6% |
| 10 to 14 | 5,305 | 11.3% | 8.7% |
| 15 to 24 | 7,392 | 20.3% | 21.8% |
| 25 or more | 6,786 | 67.8% | 67.0% |

- When the device is the busiest sender among the 101 identities in the hour before a batch, the observer names it for 76% of that batch's records.
- 97% of right picks fall in batches where the device has 10 or more records.

**Why decoys at this rate cannot help.** A decoy is one more submission from the device itself. In an hour where the device sends 10 to 25 or more submissions, one decoy more or less does not change which identity sends the most. Each filler also gains at most one submission an hour. So the skip window only decides whether a busy device sends one extra submission. That cannot matter.

**What this means for F3.** F3's `skip_none` arm asks the same question with the Forensic Attacker. `F3_d2` and `F3_d3` add 2 and 3 decoys an hour, still far below the 10 or more submissions of a busy hour. `PREDICTIONS_F3.md` will be written knowing this check, and it should say so.

**The run-to-run spread, again.** On these 400 scratch runs the 40-minute arm gives 8.56%. The full run's 100 evaluation runs gave 18.39%. One scratch run alone, a device with sessions at 39.8 submissions an hour, holds 2,106 of the 6,874 right picks (31%). At R = 1 in the mixed population, the rate over all records depends on the few busiest devices drawn.

## Addendum: groups at R = 100 and R = 300

This section was appended after the results above. The text above it is unchanged.

**The build.** `python -m sna.fgroups` read the raw files of the F1 full run, on the machine that ran it. It ran no simulation and reran no cell. Its outputs are in `results/F1/`:

- `TABLES_F_groups_R100_R300.md` and `.json`;
- `tables_groups_build_log.txt`.

The definitions:

- **At R = 1** a run has one real device, so the F1 tables group whole runs.
- **At R = 100 and R = 300** a run has about 103 and 308 real devices. Each scored record goes to its own device's group.
- **Rate tertiles:** cut points over the cell's real devices, pooled over all 100 runs, by realized rate. They use `sna/f.py`'s own grouping code (`_group_sets`).
- **Realized rate:** a device's captures over its run's horizon, in an hour. At R = 100 and 300 the horizon is 4.39 hours (the 1-hour window with its warm-up and cool-down), so realized rates come in steps of 0.23 an hour, and many devices tie. The tertiles and deciles are therefore uneven in size. For example, `F1_main` at R = 100 has 3,820, 3,280 and 3,200 devices in its three tertiles, and one decile of `F1_off_mixed` is empty at each R.
- **Sessions:** the device's own flag.
- **Interval:** 95%, resampling whole runs. The bootstrap seeds are new, so the intervals of the whole-cell rows differ slightly from `TABLES_F.md`. The counts are the same.

**Stage A.** The raw files hold everything the groups need, for every cell at every R:

- each real device's captures, horizon and sessions flag (`identities`);
- the device behind every scored record (`vantages[...]['dev']`).

That device is stored relabeled through the run's tie-break permutation (`attacks.compute`, `_relabel`). The permutation is not stored. The build rebuilt it from its seed and the run's identities, and checked it on every run:

- every decoded record is a real device;
- no device has more scored records than it posted.

**Checks.** All passed:

- **Sum check, 112 of 112.** In every cell at R = 100 and 300, at every vantage, the three tertiles add up to the cell's right decisions and records. The cell's counts equal those of `TABLES_F.json`.
- **R = 1 check, 288 of 288.** At R = 1 the build gives exactly the counts of the F1 tables' own group rows.

| Cell | R | Passive observer: tertiles, record-weighted | `TABLES_F.json` |
|---|---|---|---|
| `F1_main` | 100 | 2,387 of 33,014 = 7.23% | 7.23% (2,387 of 33,014) |
| `F1_off_mixed` | 100 | 2,585 of 31,708 = 8.15% | 8.15% (2,585 of 31,708) |
| `F1_main` | 300 | 3,131 of 100,041 = 3.13% | 3.13% (3,131 of 100,041) |
| `F1_off_mixed` | 300 | 5,359 of 100,215 = 5.35% | 5.35% (5,359 of 100,215) |

### Passive observer

| Cell | R | Group | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | all | 10,300 | 33,014 | 2,387 | 7.23% [5.42%, 9.10%] | 0.49% | 100% | 100% |
| `F1_main` | 100 | tertile 1 (low) | 3,820 | 2,362 | 0 | 0.00%, unstable | 0.49% | 7.15% | 0.00% |
| `F1_main` | 100 | tertile 2 | 3,280 | 6,633 | 8 | 0.12% [0.00%, 0.37%], unstable | 0.49% | 20.09% | 0.34% |
| `F1_main` | 100 | tertile 3 (high) | 3,200 | 24,019 | 2,379 | 9.90% [7.55%, 12.37%] | 0.49% | 72.75% | 99.66% |
| `F1_main` | 100 | sessions | 2,057 | 9,703 | 1,917 | 19.76% [14.46%, 25.11%] | 0.49% | 29.39% | 80.31% |
| `F1_main` | 100 | no sessions | 8,243 | 23,311 | 470 | 2.02% [0.91%, 3.22%] | 0.49% | 70.61% | 19.69% |
| `F1_off_mixed` | 100 | all | 10,300 | 31,708 | 2,585 | 8.15% [5.91%, 11.17%] | 0.69% | 100% | 100% |
| `F1_off_mixed` | 100 | tertile 1 (low) | 4,429 | 2,798 | 0 | 0.00%, unstable | 0.78% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | tertile 2 | 2,702 | 5,710 | 2 | 0.04% [0.00%, 0.09%], unstable | 0.73% | 18.01% | 0.08% |
| `F1_off_mixed` | 100 | tertile 3 (high) | 3,169 | 23,200 | 2,583 | 11.13% [8.16%, 15.32%] | 0.67% | 73.17% | 99.92% |
| `F1_off_mixed` | 100 | sessions | 2,057 | 8,779 | 1,828 | 20.82% [14.12%, 29.35%] | 0.69% | 27.69% | 70.72% |
| `F1_off_mixed` | 100 | no sessions | 8,243 | 22,929 | 757 | 3.30% [2.21%, 4.46%] | 0.69% | 72.31% | 29.28% |
| `F1_main` | 300 | all | 30,800 | 100,041 | 3,131 | 3.13% [2.47%, 3.84%] | 0.24% | 100% | 100% |
| `F1_main` | 300 | tertile 1 (low) | 10,515 | 6,554 | 0 | 0.00%, unstable | 0.24% | 6.55% | 0.00% |
| `F1_main` | 300 | tertile 2 | 10,028 | 20,169 | 0 | 0.00%, unstable | 0.24% | 20.16% | 0.00% |
| `F1_main` | 300 | tertile 3 (high) | 10,257 | 73,318 | 3,131 | 4.27% [3.38%, 5.24%] | 0.24% | 73.29% | 100.00% |
| `F1_main` | 300 | sessions | 6,195 | 25,736 | 2,367 | 9.20% [6.73%, 11.65%] | 0.24% | 25.73% | 75.60% |
| `F1_main` | 300 | no sessions | 24,605 | 74,305 | 764 | 1.03% [0.61%, 1.49%] | 0.24% | 74.27% | 24.40% |
| `F1_off_mixed` | 300 | all | 30,800 | 100,215 | 5,359 | 5.35% [4.43%, 6.58%] | 0.33% | 100% | 100% |
| `F1_off_mixed` | 300 | tertile 1 (low) | 12,433 | 7,955 | 0 | 0.00%, unstable | 0.37% | 7.94% | 0.00% |
| `F1_off_mixed` | 300 | tertile 2 | 9,205 | 21,115 | 8 | 0.04% [0.00%, 0.08%], unstable | 0.35% | 21.07% | 0.15% |
| `F1_off_mixed` | 300 | tertile 3 (high) | 9,162 | 71,145 | 5,351 | 7.52% [6.21%, 9.27%] | 0.33% | 70.99% | 99.85% |
| `F1_off_mixed` | 300 | sessions | 6,195 | 26,733 | 4,380 | 16.38% [13.23%, 20.46%] | 0.34% | 26.68% | 81.73% |
| `F1_off_mixed` | 300 | no sessions | 24,605 | 73,482 | 979 | 1.33% [0.95%, 1.77%] | 0.33% | 73.32% | 18.27% |

### Content server

| Cell | R | Group | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | all | 66,028 | 5,693 | 8.62% [6.97%, 10.29%] | 0.54% | 100% | 100% |
| `F1_main` | 100 | tertile 1 (low) | 4,724 | 4 | 0.08% [0.00%, 0.26%], unstable | 0.56% | 7.15% | 0.07% |
| `F1_main` | 100 | tertile 2 | 13,266 | 28 | 0.21% [0.04%, 0.46%], unstable | 0.55% | 20.09% | 0.49% |
| `F1_main` | 100 | tertile 3 (high) | 48,038 | 5,661 | 11.78% [9.49%, 14.25%] | 0.54% | 72.75% | 99.44% |
| `F1_main` | 100 | sessions | 19,406 | 4,557 | 23.48% [18.57%, 28.25%] | 0.54% | 29.39% | 80.05% |
| `F1_main` | 100 | no sessions | 46,622 | 1,136 | 2.44% [1.49%, 3.55%] | 0.54% | 70.61% | 19.95% |
| `F1_off_mixed` | 100 | all | 63,416 | 5,340 | 8.42% [6.24%, 11.40%] | 0.71% | 100% | 100% |
| `F1_off_mixed` | 100 | tertile 1 (low) | 5,596 | 2 | 0.04% [0.00%, 0.09%], unstable | 0.81% | 8.82% | 0.04% |
| `F1_off_mixed` | 100 | tertile 2 | 11,420 | 16 | 0.14% [0.03%, 0.28%], unstable | 0.75% | 18.01% | 0.30% |
| `F1_off_mixed` | 100 | tertile 3 (high) | 46,400 | 5,322 | 11.47% [8.54%, 15.36%] | 0.69% | 73.17% | 99.66% |
| `F1_off_mixed` | 100 | sessions | 17,558 | 3,729 | 21.24% [14.45%, 29.84%] | 0.71% | 27.69% | 69.83% |
| `F1_off_mixed` | 100 | no sessions | 45,858 | 1,611 | 3.51% [2.42%, 4.67%] | 0.71% | 72.31% | 30.17% |
| `F1_main` | 300 | all | 200,082 | 8,453 | 4.22% [3.60%, 4.92%] | 0.27% | 100% | 100% |
| `F1_main` | 300 | tertile 1 (low) | 13,108 | 0 | 0.00%, unstable | 0.28% | 6.55% | 0.00% |
| `F1_main` | 300 | tertile 2 | 40,338 | 41 | 0.10% [0.04%, 0.18%], unstable | 0.27% | 20.16% | 0.49% |
| `F1_main` | 300 | tertile 3 (high) | 146,636 | 8,412 | 5.74% [4.89%, 6.70%] | 0.27% | 73.29% | 99.51% |
| `F1_main` | 300 | sessions | 51,472 | 6,630 | 12.88% [10.65%, 15.16%] | 0.27% | 25.73% | 78.43% |
| `F1_main` | 300 | no sessions | 148,610 | 1,823 | 1.23% [0.89%, 1.62%] | 0.27% | 74.27% | 21.57% |
| `F1_off_mixed` | 300 | all | 200,430 | 11,104 | 5.54% [4.63%, 6.71%] | 0.35% | 100% | 100% |
| `F1_off_mixed` | 300 | tertile 1 (low) | 15,910 | 7 | 0.04% [0.00%, 0.12%], unstable | 0.39% | 7.94% | 0.06% |
| `F1_off_mixed` | 300 | tertile 2 | 42,230 | 31 | 0.07% [0.03%, 0.13%], unstable | 0.36% | 21.07% | 0.28% |
| `F1_off_mixed` | 300 | tertile 3 (high) | 142,290 | 11,066 | 7.78% [6.54%, 9.60%] | 0.34% | 70.99% | 99.66% |
| `F1_off_mixed` | 300 | sessions | 53,466 | 8,943 | 16.73% [13.49%, 20.52%] | 0.35% | 26.68% | 80.54% |
| `F1_off_mixed` | 300 | no sessions | 146,964 | 2,161 | 1.47% [1.12%, 1.89%] | 0.35% | 73.32% | 19.46% |

### The high tertile's shares

| Cell | R | Share of records | Share of right, passive observer | Share of right, content server |
|---|---|---|---|---|
| `F1_main` | 100 | 72.75% | 99.66% | 99.44% |
| `F1_off_mixed` | 100 | 73.17% | 99.92% | 99.66% |
| `F1_main` | 300 | 73.29% | 100.00% | 99.51% |
| `F1_off_mixed` | 300 | 70.99% | 99.85% | 99.66% |

The high tertile holds about 73% of the records. Its rate is therefore close to the cell's: 9.90% against 7.23% and 4.27% against 3.13% in `F1_main`.

### Finer groups (passive observer)

| Cell | R | Top 1% by realized rate | Top 5% | The other 95% | Top decile | Share of right, top 5% |
|---|---|---|---|---|---|---|
| `F1_main` | 100 | 48.78% [38.24%, 58.61%] | 23.55% [17.95%, 28.84%] | 0.73% [0.33%, 1.23%] | 16.94% [12.97%, 20.96%] | 92.75% |
| `F1_off_mixed` | 100 | 52.73% [41.32%, 64.60%] | 26.41% [19.96%, 34.30%] | 0.69% [0.39%, 1.05%] | 19.20% [14.24%, 25.92%] | 93.97% |
| `F1_main` | 300 | 26.80% [20.72%, 32.79%] | 11.81% [9.24%, 14.50%] | 0.16% [0.06%, 0.29%] | 8.01% [6.32%, 9.76%] | 96.17% |
| `F1_off_mixed` | 300 | 40.26% [33.91%, 47.84%] | 18.75% [15.68%, 22.82%] | 0.36% [0.23%, 0.53%] | 13.07% [10.85%, 15.90%] | 95.04% |

The top 1% is above 20 captures an hour in the run's horizon (cut points 20.06 at R = 100 and 20.51 at R = 300 in `F1_main`). The top 5% is above about 10 an hour.

**Tertile by sessions** (passive observer, `F1_main`):

| R | High tertile, sessions | High tertile, no sessions | Every other group |
|---|---|---|---|
| 100 | 23.50% [17.20%, 29.72%], 79.97% of right | 2.96% [1.44%, 4.71%], 19.69% of right | 8 right of 8,995 records |
| 300 | 11.40% [8.37%, 14.37%], 75.60% of right | 1.45% [0.84%, 2.12%], 24.40% of right | 0 right of 26,723 records |

### Concentration over devices (passive observer)

| Cell | R | Real devices | Devices named at least once | Share of right held by the top 1% of devices |
|---|---|---|---|---|
| `F1_main` | 100 | 10,300 | 80 | 100% |
| `F1_off_mixed` | 100 | 10,300 | 185 | 93.50% |
| `F1_main` | 300 | 30,800 | 120 | 100% |
| `F1_off_mixed` | 300 | 30,800 | 316 | 99.85% |

The top 1% of devices is ranked by right decisions. In `F1_main`, every right decision at R = 100 falls on 80 of the 10,300 devices, and at R = 300 on 120 of 30,800.

### Mechanism on minus off, by group

This compares `F1_main` with `F1_off_mixed` for the passive observer. The difference is paired by run id: both cells use the same evaluation seed for a run id. Each cell keeps its own cut points.

| R | All | High tertile | Sessions | No sessions | Top 5% | Top 1% |
|---|---|---|---|---|---|---|
| 100 | −0.92 [−3.74, +1.65] | −1.23 [−5.16, +2.22] | −1.07 [−10.31, +7.06] | −1.29 [−2.36, −0.21] | −2.85 [−10.62, +4.70] | −3.95 [−17.71, +10.10] |
| 300 | −2.22 [−3.41, −1.09] | −3.25 [−5.03, −1.78] | −7.19 [−11.41, −3.04] | −0.30 [−0.65, +0.04] | −6.93 [−10.97, −3.00] | −13.46 [−21.90, −5.32] |

The values are points, mechanism on minus mechanism off.

### Decoy cover by tertile (`F1_main`)

| R | Tertile | Real records an hour | Decoy records an hour | Decoy share |
|---|---|---|---|---|
| 100 | low | 0.61 | 0.69 | 53.26% |
| 100 | middle | 2.04 | 0.31 | 13.11% |
| 100 | high | 7.20 | 0.08 | 1.16% |
| 300 | low | 0.63 | 0.69 | 52.05% |
| 300 | middle | 2.03 | 0.31 | 13.05% |
| 300 | high | 7.21 | 0.08 | 1.14% |

### What the raw files cannot give

The raw files keep each record's device and outcome. They do not keep its publish time, or the packets each identity sent each hour. So the batch-by-batch volume rank of `check_f1_skip.py` cannot be built at R = 100 and 300 from them.
