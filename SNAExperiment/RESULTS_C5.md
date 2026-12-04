# Results for C5

C5 ran at commit `fe7d698` on the evaluation seed set, with 100 runs per cell, at R = 1 and 100, with a 67-hour window. The tables are in `results/C5/`; `PREDICTIONS_C5.md` states each prediction, its basis and its failure rule.

Record-finding accuracy is the share of the target's marked transactions whose record the actor picks. Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable. An unstable row is marked unstable and is not judged, as the stability rule states.

The tables give record-finding only. The drop shares, the share a fixed first relay recognises and the share of drops not resubmitted come from the raw files on the machine that made the run, read by `c5_marks_extra.py` into `results/C5/c5_marks_extra.json`. A drop share is the share of the target's marked transactions with no posted record. For a drop with resubmission it is the share with no posted resubmission.

## Misses

1. **Validator withholding at a share of 100%, windows of 60 and 120 minutes (item 11).**

   | Mode | Cell | Window | Predicted | Measured |
   |---|---|---|---|---|
   | Withhold | R = 1 | 60 min | 50% to 75% | 49.12% [47.93%, 50.25%] |
   | Withhold | R = 1 | 120 min | 70% to 90% | 60.66% [59.64%, 61.63%] |
   | Withhold | R = 100 | 60 min | 48% to 72% | 46.41% [45.30%, 47.54%] |
   | Withhold | R = 100 | 120 min | 68% to 88% | 59.55% [58.61%, 60.50%] |
   | Delay | R = 1 | 60 min | 47% to 72% | 46.18% [45.02%, 47.32%] |
   | Delay | R = 1 | 120 min | 66% to 88% | 59.23% [58.35%, 60.13%] |
   | Delay | R = 100 | 120 min | 64% to 86% | 58.17% [57.24%, 59.09%] |

2. **Access-network adversary, all three packets, equal to the baseline (item 6).** Fails if a row differs from the baseline beyond its interval. Four rows' intervals exclude the unmarked rate (1.55% at R = 1, 0.72% at R = 100):

   | Cell | Δ | Measured |
   |---|---|---|
   | R = 1 | 300 s | 1.75% [1.57%, 1.93%] |
   | R = 100 | 60 s | 0.86% [0.74%, 0.99%] |
   | R = 100 | 600 s | 0.90% [0.79%, 1.02%], and 0.90% [0.78%, 1.03%] with the match board window |

3. **Access-network adversary, drop with resubmission, mean 1 hour, R = 1 (item 8).** Predicted 0.3% to 1.8%. Measured 0.27% [0.20%, 0.34%].
4. **First-relay marks, 1.0 to 1.6 times the baseline (item 5).** Stated without a failure rule. At R = 100 the peak is 1.16% against a baseline of 0.60%: 1.93 times. At R = 1 it is 1.38 times.
5. **Validator drop share at Δ = 1,200 s, R = 1 (item 4).** Predicted 25% ± 3 points. Measured 20.21%. The other 15 drop shares lie inside.
6. **Natural drops at a 1,200-second timeout, R = 100 (item 7).** Predicted 0.6% to 1.0%. Measured 1.13%. At R = 1 it is 0.94%.
7. **Dropped transactions not resubmitted within the window (item 8), every mean and cell.** Predicted 1.7%, 2.5%, 4.0% and 10.0%, ±1 point, for means of 30 minutes, 1, 2 and 6 hours. Measured 0.08%, 0.62%, 1.91% and 7.90% at R = 1, and 0.08%, 0.49%, 1.75% and 7.43% at R = 100. The first relay's and the access-network adversary's settings give the same shares.
8. **Unstable rows outside their range** (item 8, access-network adversary, R = 1): 0.14% at a mean of 2 hours and 0.06% at 6 hours, against 0.3% to 1.8%. Not judged under the stability rule.

## Not testable from this run

- **C2's R = 1 decisions** (item 10). The full run uses the fresh evaluation seed set, not C2's traffic. The C2 reproduction test needs C2's raw files, which were not on the machine that ran C5; it was skipped there.
- **Δ = 0 reproduces the unmarked run, transaction by transaction** (item 10). The run records only marked settings. The test suite's check of this (`test_mark_of_zero_is_the_unmarked_run`) passed on the machine that made the run, before the run.
- **The access-network rows under shorter quorum timeouts** (item 7). The access-network adversary ran only at the 1,800-second timeout.

## Predicted against measured

### 1. Shares recognised

| Prediction | Measured | Result |
|---|---|---|
| A fixed first relay recognises 14% to 16% of the target's transactions | 15.29% (R = 1), 14.82% (R = 100) | Met |
| The access-network adversary and the validator recognise 100% | By construction: every target transaction is marked | Met |

### 2. Bound

Fails if any marking actor's row has its interval wholly above 9.64% (R = 1) or 4.87% (R = 100).

| Cell | Highest marking row | Result |
|---|---|---|
| R = 1 | Validator, Δ = 900 s: 4.73% [4.44%, 5.06%] | Met |
| R = 100 | Validator, Δ = 900 s: 2.42% [2.17%, 2.66%] | Met |

### 3. Unmarked baseline (Δ = 0) and chance

| Actor | Predicted R = 1 | Measured R = 1 | Predicted R = 100 | Measured R = 100 | Result |
|---|---|---|---|---|---|
| First relay | 1.1% to 2.3% | 1.37% [1.24%, 1.51%] | 0.45% to 1.0% | 0.60% [0.50%, 0.70%] | Met |
| Access-network adversary | 1.2% to 2.6% | 1.55% [1.36%, 1.76%] | 0.5% to 1.2% | 0.72% [0.61%, 0.83%] | Met |
| Validator | 1.5% to 3.0% | 2.25% [2.04%, 2.46%] | 0.7% to 1.4% | 1.10% [0.94%, 1.25%] | Met |

Chance was stated as about 0.6% at R = 1 and 0.3% at R = 100, with no range. Measured: 0.54%, 0.73% and 0.61% at R = 1; 0.27%, 0.37% and 0.31% at R = 100 (first relay, access-network adversary, validator).

### 4. Validator marks

| Prediction | Measured | Result |
|---|---|---|
| Drop shares by Δ, within ±3 points (±1 under 2%) | See the table below | Missed at Δ = 1,200 s, R = 1; met at the other 15 |
| Peak at Δ of 600 to 900 s: 3.5% to 6.5% at R = 1 | Δ = 900 s: 4.73% [4.44%, 5.06%] | Met |
| Peak at Δ of 600 to 900 s: 1.6% to 3.2% at R = 100 | Δ = 900 s: 2.42% [2.17%, 2.66%] | Met |
| Peak 1.6 to 3.0 times the validator's baseline | 2.10 (R = 1), 2.20 (R = 100) | Met |
| Above 1,200 s it falls as drops rise | R = 1: 4.13%, 2.92%, 1.14%, 0.04%, 0.00%; R = 100: 2.01%, 1.40%, 0.50%, 0.02%, 0.00% (Δ = 1,200 to 3,600 s) | Met |
| It does not rise past Δ = 1,800 s | See the line above | Met |

Drop shares by Δ at the 1,800-second timeout:

| Δ (s) | 300 | 600 | 900 | 1,200 | 1,500 | 1,800 | 2,400 | 3,600 |
|---|---|---|---|---|---|---|---|---|
| Predicted, R = 1 | 0% | 0.6% | 8% | 25% | 50% | 81% | 100% | 100% |
| Measured, R = 1 | 0.03% | 0.94% | 6.43% | 20.21% | 48.27% | 79.56% | 99.28% | 100.00% |
| Predicted, R = 100 | 0% | 0.9% | 6% | 20% | 49% | 80% | 100% | 100% |
| Measured, R = 100 | 0.04% | 1.13% | 6.81% | 20.76% | 48.20% | 79.91% | 99.24% | 100.00% |

Record-finding by Δ at the 1,800-second timeout:

| Δ (s) | 0 | 60 | 300 | 600 | 900 | 1,200 | 1,500 | 1,800 | 2,400 | 3,600 |
|---|---|---|---|---|---|---|---|---|---|---|
| R = 1 | 2.25% | 2.36% | 3.17% | 4.27% | 4.73% | 4.13% | 2.92% | 1.14% | 0.04% | 0.00% |
| R = 100 | 1.10% | 1.29% | 1.89% | 2.06% | 2.42% | 2.01% | 1.40% | 0.50% | 0.02% | 0.00% |

The rows at 2,400 and 3,600 s are unstable.

### 5. First-relay marks

| Prediction | Measured | Result |
|---|---|---|
| Rises to 1.4% to 2.8% at R = 1, by Δ = 1,500 s | Peak 1.89% [1.73%, 2.05%] at Δ = 900 s | Met |
| Rises to 0.6% to 1.3% at R = 100, by Δ = 1,500 s | Peak 1.16% [1.01%, 1.30%] at Δ = 900 s | Met |
| 1.0 to 1.6 times the first relay's baseline | 1.38 (R = 1), 1.93 (R = 100) | Missed at R = 100 (no failure rule) |
| Content marks never drop without the match board window | 0.00% at every Δ, both cells | Met |
| With the window, content marks drop 0.5%, 2.8%, 11%, 25%, 47% and 90% at Δ = 600 to 2,400 s | R = 1: 0.62%, 2.90%, 10.25%, 25.78%, 49.62%, 90.81%. R = 100: 0.50%, 2.91%, 10.53%, 25.79%, 49.55%, 90.69% | No range given; not judged |
| Credential marks drop as in item 4 | R = 1: 0.93%, 6.09%, 19.33%, 47.66%, 79.17%, 99.31% at Δ = 600 to 2,400 s, each within 0.9 points of the validator's measured share at the same Δ. R = 100: 1.26%, 6.98%, 20.82%, 48.68%, 80.14%, 99.33%, each within 0.5 points | No range given; not judged |

### 6. Access-network marks

| Prediction | Measured | Result |
|---|---|---|
| All three packets: equal to the baseline at every Δ, within its interval | Four rows' intervals exclude the baseline (see the misses); the other 26 contain it | Missed |
| All three packets: no marked transaction drops, at any Δ, timeout or window | 0.00% in all 30 settings | Met |
| One packet: about 2.0% at R = 1 and 0.9% at R = 100 | Peak 1.82% [1.65%, 2.00%] (R = 1) and 1.20% [1.06%, 1.33%] (R = 100), both at Δ = 900 s | No range given; not judged |

The test used here: the baseline's rate lies outside the row's interval.

### 7. Shorter quorum timeouts

| Prediction | Measured | Result |
|---|---|---|
| Natural drops: 0.0% to 0.1% at 1,500 s | 0.03% (R = 1), 0.04% (R = 100) | Met |
| Natural drops: 0.6% to 1.0% at 1,200 s | 0.94% (R = 1), 1.13% (R = 100) | Missed at R = 100 |
| Validator drop shares move to Δ smaller by 300 and 600 s | Wherever both settings were run, in both cells, the share at 1,500 s and Δ equals the share at 1,800 s and Δ + 300 s, and the share at 1,200 s and Δ equals it at Δ + 600 s, to the second decimal | Met |
| Validator peak at R = 1: 3.0% to 5.5% at 1,500 s | 4.06% [3.78%, 4.33%] at Δ = 600 s | Met |
| Validator peak at R = 1: 2.5% to 5.0% at 1,200 s | 3.44% [3.18%, 3.70%] at Δ = 600 s | Met |
| Access-network adversary, all three packets: unchanged | | Not testable (not run at shorter timeouts) |

At R = 100 the validator's peak is 2.12% at 1,500 s and 1.65% at 1,200 s, against 2.42% at 1,800 s. No range was given at R = 100.

### 8. Drop with resubmission

| Actor | Mean | Predicted R = 1 | Measured R = 1 | Measured R = 100 | Result |
|---|---|---|---|---|---|
| First relay | 30 min | 0.2% to 1.0% | 0.47% [0.37%, 0.57%] | 0.22% (unstable) | Met |
| First relay | 1 hour | 0.1% to 0.6% | 0.23% (unstable) | 0.12% (unstable) | Unstable; inside |
| First relay | 2 hours | 0.05% to 0.4% | 0.14% (unstable) | 0.07% (unstable) | Unstable; inside |
| First relay | 6 hours | Under 0.2% | 0.04% (unstable) | 0.02% (unstable) | Unstable; inside |
| Access-network adversary | 30 min | 0.3% to 1.8% | 0.37% [0.29%, 0.46%] | 0.23% (unstable) | Met |
| Access-network adversary | 1 hour | 0.3% to 1.8% | 0.27% [0.20%, 0.34%] | 0.08% (unstable) | Missed |
| Access-network adversary | 2 hours | 0.3% to 1.8% | 0.14% (unstable) | 0.07% (unstable) | Unstable; outside |
| Access-network adversary | 6 hours | 0.3% to 1.8% | 0.06% (unstable) | 0.02% (unstable) | Unstable; outside |

| Prediction | Measured | Result |
|---|---|---|
| At R = 100 each value is about half of its R = 1 value | Ratios 0.47, 0.52, 0.50 and 0.50 (first relay); 0.62, 0.30, 0.49 and 0.40 (access-network adversary) | No range given; not judged |
| Every value at or below the actor's unmarked baseline | Every row is below its actor's baseline in both cells | Met |
| Dropped transactions not resubmitted within the window: 1.7%, 2.5%, 4.0% and 10.0%, ±1 point | R = 1: 0.08%, 0.62%, 1.91%, 7.90%. R = 100: 0.08%, 0.49%, 1.75%, 7.43% | Missed |

### 11. Validator withholding

| Share served | Mode | Cell | Predicted (10, 30, 60, 120 min) | Measured (10, 30, 60, 120 min) | Result |
|---|---|---|---|---|---|
| 10% | Withhold | R = 1 | each 0.8% to 3.5% | 2.01% (unstable), 2.30%, 2.30%, 2.28% | Met |
| 25% | Withhold | R = 1 | each 0.8% to 3.5% | 2.19% (unstable), 2.81%, 2.88%, 2.64% | Met |
| 10% | Delay | R = 1 | each 0.8% to 3.5% | 2.01% (unstable), 2.21%, 2.26%, 2.25% | Met |
| 25% | Delay | R = 1 | each 0.8% to 3.5% | 2.13% (unstable), 2.73%, 2.82%, 2.58% | Met |
| 50% | Withhold | R = 1 | each 1.5% to 5% | 2.44% (unstable), 3.96%, 4.09%, 4.46% | Met |
| 50% | Delay | R = 1 | each 1.5% to 5% | 2.19% (unstable), 3.74%, 3.92%, 4.34% | Met |
| 100% | Withhold | R = 1 | 2% to 7%; 18% to 37%; 50% to 75%; 70% to 90% | 5.14%, 26.64%, 49.12%, 60.66% | Missed at 60 and 120 min |
| 100% | Delay | R = 1 | 1% to 5%; 14% to 30%; 47% to 72%; 66% to 88% | 3.63%, 22.01%, 46.18%, 59.23% | Missed at 60 and 120 min |
| 10% | Withhold | R = 100 | each 0.4% to 2.0% | 1.12% (unstable), 1.36%, 1.46%, 1.28% | Met |
| 25% | Withhold | R = 100 | each 0.4% to 2.0% | 1.38% (unstable), 1.68%, 1.53%, 1.60% | Met |
| 10% | Delay | R = 100 | each 0.4% to 2.0% | 1.25% (unstable), 1.38%, 1.43%, 1.26% | Met |
| 25% | Delay | R = 100 | each 0.4% to 2.0% | 1.31% (unstable), 1.58%, 1.51%, 1.56% | Met |
| 50% | Withhold | R = 100 | each 0.6% to 2.5% | 1.97% (unstable), 2.17%, 2.44%, 2.25% | Met |
| 50% | Delay | R = 100 | each 0.6% to 2.5% | 2.04% (unstable), 2.00%, 2.40%, 2.19% | Met |
| 100% | Withhold | R = 100 | 1% to 4%; 16% to 33%; 48% to 72%; 68% to 88% | 3.02% (unstable), 21.07%, 46.41%, 59.55% | Missed at 60 and 120 min |
| 100% | Delay | R = 100 | 0.8% to 3%; 12% to 26%; 42% to 66%; 64% to 86% | 1.77% (unstable), 16.39%, 44.01%, 58.17% | Missed at 120 min |

| Prediction | Measured | Result |
|---|---|---|
| Under delay, the delayed transactions that drop: 0.2%, 19%, 59% and 79%, ±8 points | Share 100%: 0.16%, 18.94%, 58.30%, 79.64% (R = 1); 0.16%, 18.90%, 58.34%, 79.67% (R = 100). Every other share and item 12 lie within 0.5 points of these | Met |
| Under withhold, every withheld transaction fails | 100% in every setting | Met |

### 12. Validator withholding under several validators

| Target's validator's share | Cell | Predicted, each window and mode | Measured, withhold (10, 30, 60, 120 min) | Measured, delay (10, 30, 60, 120 min) | Result |
|---|---|---|---|---|---|
| 50% | R = 1 | 1.5% to 5% | 3.12% (unstable), 4.07%, 4.54%, 4.50% | 2.75% (unstable), 3.80%, 4.43%, 4.44% | Met |
| 30% or 20% | R = 1 | 0.8% to 3.5% | 2.13% (unstable), 1.86% (unstable), 2.87%, 2.79% | 2.00% (unstable), 1.81% (unstable), 2.76%, 2.74% | Met |
| 50% | R = 100 | 0.6% to 2.5% | 1.55% (unstable), 1.91% (unstable), 2.28%, 2.37% | 1.10% (unstable), 1.87% (unstable), 2.18%, 2.28% | Met |
| 30% or 20% | R = 100 | 0.4% to 2.0% | 0.81% (unstable), 1.50% (unstable), 1.52% (unstable), 1.73% | 0.81% (unstable), 1.44% (unstable), 1.55% (unstable), 1.71% | Met |

Every unstable row lies inside its range.

## The run

| | |
|---|---|
| Code | commit `fe7d698` (`run_info.json`) |
| Seeds | the evaluation seed set (`eval_seed` in `sna/stronger.py`) |
| Jobs | `c5_marks`, `c5_drops`, `c5_withhold`, `c5_withhold3`, 100 runs each |
| Machine | Windows 11, Python 3.14.10, numpy 2.4.4, scipy 1.18.1, 22 worker processes, Python's UTF-8 mode on |
| Wall time | 54.9 minutes for the four jobs, after 0.2 minutes for the attackers' models |

The console output is `results/C5/run_log.txt` and the installed packages are `results/C5/versions_before_run.txt`. The raw files are on the machine that made the run; `results/C5/c5_marks_extra.json` holds what `c5_marks_extra.py` read from them.
