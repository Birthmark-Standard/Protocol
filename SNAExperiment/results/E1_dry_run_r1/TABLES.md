# Tables

Main run: D = 1168.2 s; rates are R / D and 100 / D. Intervals are 95% and resample whole runs. Device named: the vantage names the device behind a registry record. Chance, feasible set: a uniform guess among the devices whose packets could have produced the record. A row with fewer than 50 right or 50 wrong device-level decisions is unstable and shows no estimate.

## In flight

| Configuration | Cell | Real in flight (target) | Decoys in flight (target) | Runs |
|---|---|---|---|---|
| Main run | R1_D100 | 1.00 (1) | 99.58 (100) | 30 |
| Every hold off | R1_D100 | 0.98 (1) | 97.70 (100) | 30 |
| Credential path sets the record time | R1_D100 | 1.00 (1) | 100.27 (100) | 30 |
| Content paths set the record time | R1_D100 | 1.01 (1) | 100.18 (100) | 30 |
| F content path sets the record time | R1_D100 | 1.01 (1) | 100.11 (100) | 30 |

## Calibration against e_params.json

Calibrated D = 1168.23 s; e_params.json D = 1168.23 s; difference +0.00 s: within 0.1 s.

## Windows

| Configuration | Longest capture to finalization in the calibration | Warm-up | Scored window | Cool-down |
|---|---|---|---|---|
| Main run | 2316.8 s | 2616.8 s | 3600.0 s | 2616.8 s |
| Every hold off | 37.6 s | 42.4 s | 58.4 s | 42.4 s |
| Credential path sets the record time | 2406.0 s | 2717.5 s | 3738.7 s | 2717.5 s |
| Content paths set the record time | 22673.7 s | 25609.8 s | 35232.7 s | 25609.8 s |
| F content path sets the record time | 22673.7 s | 25609.8 s | 35232.7 s | 25609.8 s |

The scored window at R = 1 is extended until it holds 200 real transactions per run on average.

| Cell | Records scored | Passive observer, device named [95% CI] | Half-width of the interval |
|---|---|---|---|
| R1_D100 | 6,031 | 4.33% [3.33%, 5.37%] | 1.02 points |

## Timing (main run, R = 300, the largest cell)

| Stage | Mean | Std dev | Maximum |
|---|---|---|---|

| Cell | Mean capture to finalization [95% CI] |
|---|---|
| R1_D100 | 1163.4 s [1149.4, 1176.6] |

## R1_D100: every vantage on all its records

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 4.33% [3.33%, 5.37%] | 1.11% | ×3.89 [2.99, 4.83] | reference | 6,031 | 28.0% | 0.116% | fail |
| First hop, credential | 4.36% [3.39%, 5.43%] | 1.11% | ×3.92 [3.05, 4.88] | +0.03 [-0.02, +0.08] | 120,620 | 18.8% | 0.132% | fail |
| First hop, content | 4.36% [3.37%, 5.44%] | 1.11% | ×3.92 [3.03, 4.89] | +0.03 [-0.02, +0.09] | 120,620 | 18.8% | 0.132% | fail |
| Credential processor | 4.33% [3.33%, 5.43%] | 1.11% | ×3.90 [2.99, 4.88] | +0.01 [-0.02, +0.04] | 102,527 | 19.0% | 0.132% | fail |
| Validator | 5.90% [5.04%, 6.76%] | 1.19% | ×4.96 [4.24, 5.68] | +1.58 [+0.78, +2.38] | 6,031 | 26.1% | 0.017% | pass |
| Gatekeeper | 4.39% [3.44%, 5.46%] | 1.11% | ×3.95 [3.09, 4.91] | +0.07 [-0.03, +0.17] | 18,093 | 23.3% | 0.260% | fail |
| Content server | 5.57% [4.50%, 6.72%] | 1.14% | ×4.90 [3.96, 5.91] | +1.24 [+0.69, +1.77] | 12,062 | 19.4% | 0.000% | pass |
| Combined | 4.46% [3.43%, 5.53%] | 1.12% | ×4.00 [3.08, 4.96] | +0.14 [+0.06, +0.22] | 120,620 | 21.9% | 0.000% | pass |

### R1_D100: each node vantage on the records in which the node held no coincident role

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| First hop, credential | 4.36% [3.40%, 5.49%] | 1.11% | ×3.92 [3.06, 4.93] | +0.03 [-0.02, +0.08] | 109,607 | 18.5% | 0.129% | fail |
| First hop, content | 4.36% [3.33%, 5.43%] | 1.11% | ×3.92 [2.99, 4.88] | +0.03 [-0.02, +0.08] | 109,607 | 18.5% | 0.129% | fail |
| Credential processor | 4.34% [3.34%, 5.46%] | 1.11% | ×3.90 [3.00, 4.91] | +0.01 [-0.02, +0.04] | 96,729 | 18.5% | 0.125% | fail |
| Gatekeeper | 4.43% [3.43%, 5.52%] | 1.11% | ×3.99 [3.08, 4.97] | +0.09 [-0.03, +0.21] | 12,878 | 25.3% | 0.303% | fail |
| Content server | 5.53% [4.38%, 6.63%] | 1.14% | ×4.86 [3.85, 5.83] | +1.19 [+0.63, +1.80] | 9,585 | 19.4% | 0.000% | pass |

### R1_D100: the combined view by the roles the node held

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.67% | 4.33% [3.35%, 5.43%] | 1.11% | ×3.89 | +0.03 [-0.02, +0.08] | 59,907 | 20.2% | 0.135% | fail |
| one relay or gatekeeper role | no | 29.30% | 4.37% [3.34%, 5.39%] | 1.11% | ×3.93 | +0.01 [-0.05, +0.09] | 35,344 | 20.7% | 0.127% | fail |
| destination only | yes | 11.90% | 5.16% [4.16%, 6.28%] | 1.13% | ×4.57 | +0.79 [+0.44, +1.16] | 14,356 | 21.3% | 0.000% | pass |
| credential first relay + content destination | yes | 0.49% | unstable | 1.14% | | | 593 | | | unstable (54 runs needed) |
| content first relay + content destination | yes | 0.53% | unstable | 1.14% | | | 636 | | | unstable (46 runs needed) |
| content first relay + credential destination | yes | 0.54% | unstable | 1.11% | | | 652 | | | unstable (56 runs needed) |
| second relay + destination | yes | 1.42% | 5.27% [3.90%, 6.74%] | 1.13% | ×4.67 | +1.29 [+0.37, +2.28] | 1,708 | 53.1% | 0.000% | fail |
| three or more roles, with a destination | yes | 0.12% | unstable | 1.13% | | | 148 | | | unstable (188 runs needed) |
| second relay + first relay | no | 1.12% | 5.27% [3.87%, 6.77%] | 1.11% | ×4.75 | +0.22 [+0.00, +0.47] | 1,346 | 50.3% | 0.000% | fail |
| second relay + second relay | no | 0.54% | unstable | 1.11% | | | 657 | | | unstable (72 runs needed) |
| gatekeeper + first relay | no | 2.11% | 3.93% [3.03%, 4.85%] | 1.11% | ×3.53 | -0.08 [-0.31, +0.12] | 2,544 | 30.0% | 0.039% | pass |
| gatekeeper + second relay | no | 1.86% | 4.82% [3.48%, 6.20%] | 1.11% | ×4.33 | +0.04 [-0.23, +0.36] | 2,242 | 38.5% | 0.045% | pass |
| three or more roles, no destination | no | 0.40% | unstable | 1.11% | | | 487 | | | unstable (94 runs needed) |
| every record the node can select |  | 15.00% | 5.12% [4.12%, 6.22%] | 1.13% | ×4.54 | +0.80 [+0.44, +1.14] | 18,093 | 20.2% | 0.000% | pass |
| first relay held |  | 4.78% | 4.49% [3.44%, 5.63%] | 1.12% | ×4.01 | +0.12 [-0.10, +0.34] | 5,771 | 30.9% | 0.017% | pass |
| no first relay held |  | 95.22% | 4.46% [3.53%, 5.45%] | 1.11% | ×4.00 | +0.14 [+0.06, +0.22] | 114,849 | 21.7% | 0.000% | pass |

## Diagnostics

| Cell | Variant | Device named [95% CI] | Chance | Multiple of chance | Posted-time number [95% CI] | Change [95% CI] |
|---|---|---|---|---|---|---|
| R1_D100 | observer, timing evidence off | 3.23% [2.39%, 4.25%] | 1.11% | ×2.91 | 4.33% [3.35%, 5.38%] | n/a |
| R1_D100 | observer, record time at the midpoint | 4.79% [3.72%, 5.90%] | 1.13% | ×4.23 | 4.33% [3.32%, 5.39%] | +0.46 [+0.03, +0.92] |
| R1_D100 | content server, record time at the midpoint | 5.88% [4.74%, 7.06%] | 1.15% | ×5.10 | 5.57% [4.53%, 6.80%] | +0.31 [-0.02, +0.63] |

| Cell | Packet type | Observer submission hit [95% CI] | Random rate | Delay to record time, mean | Std dev |
|---|---|---|---|---|---|
| R1_D100 | credential | 0.50% [0.30%, 0.70%] | 0.17% | 1044.3 s | 305.7 s |
| R1_D100 | F content | 0.36% [0.23%, 0.51%] | 0.17% | 918.9 s | 313.3 s |
| R1_D100 | I content | 0.45% [0.30%, 0.64%] | 0.17% | 922.0 s | 312.5 s |

| Cell | Packet | Departure to arrival at its destination, mean | Std dev |
|---|---|---|---|
| R1_D100 | credential (at C) | 361.8 s | 265.9 s |
| R1_D100 | F content (at F) | 356.4 s | 262.5 s |
| R1_D100 | I content (at I) | 362.6 s | 264.5 s |

| Cell | Observer, first half of the window [95% CI] | Second half [95% CI] | Second minus first [95% CI] | Agree |
|---|---|---|---|---|
| R1_D100 | 4.26% [3.07%, 5.62%] | 4.40% [3.22%, 5.66%] | +0.14 [-1.18, +1.42] | yes |

| Configuration | Cell | Real transactions introduced in the window | Never finalized (quorum timeout) |
|---|---|---|---|
| Main run | R1_D100 | 6,031 | 0 |
| Every hold off | R1_D100 | 6,027 | 0 |
| Credential path sets the record time | R1_D100 | 6,031 | 126 |
| Content paths set the record time | R1_D100 | 6,032 | 0 |
| F content path sets the record time | R1_D100 | 6,033 | 0 |

| Cell | F and I confirmations set by the match board |
|---|---|
| R1_D100 | 50.3% |

## Packet type revealed

The observer scored as if told each packet's true type, one density per type, on the same records as the pooled observer. It covers the first hop only: no likelihood follows packets across later links. The typed observer can have fewer feasible devices, so both chance rates and both multiples are shown.

| Configuration | Cell | Pooled observer [95% CI] | Chance | Multiple | Told the type [95% CI] | Chance | Multiple | Lead over pooled [95% CI] | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Main run | R1_D100 | 4.33% [3.34%, 5.41%] | 1.11% | ×3.89 | 4.43% [3.46%, 5.51%] | 1.13% | ×3.93 | +0.10 [-0.12, +0.31] | 28.0% | 0.216% | fail |
| Every hold off | R1_D100 | 1.54% [1.15%, 1.94%] | 0.55% | ×2.82 | 1.54% [1.16%, 1.94%] | 0.55% | ×2.82 | +0.00 [+0.00, +0.00] | 6.0% | 0.000% | pass |
| Credential path sets the record time | R1_D100 | 4.52% [3.72%, 5.31%] | 1.10% | ×4.10 | 4.57% [3.77%, 5.41%] | 1.12% | ×4.07 | +0.05 [-0.17, +0.28] | 30.4% | 0.119% | fail |
| Content paths set the record time | R1_D100 | 11.09% [10.30%, 11.90%] | 1.04% | ×10.67 | 15.72% [14.81%, 16.74%] | 1.04% | ×15.10 | +4.63 [+3.97, +5.27] | 35.4% | 0.000% | pass |
| F content path sets the record time | R1_D100 | 5.57% [4.84%, 6.36%] | 1.01% | ×5.52 | 16.92% [15.81%, 18.19%] | 1.04% | ×16.23 | +11.35 [+10.20, +12.48] | 37.2% | 0.000% | pass |

| Configuration | Cell | Packet type | Pooled observer submission hit [95% CI] | Told the type [95% CI] | Random rate, pooled | Random rate, told the type |
|---|---|---|---|---|---|---|
| Main run | R1_D100 | credential | 0.50% [0.30%, 0.70%] | 0.40% [0.26%, 0.53%] | 0.17% | 0.18% |
| Main run | R1_D100 | F content | 0.36% [0.23%, 0.51%] | 0.28% [0.13%, 0.45%] | 0.17% | 0.18% |
| Main run | R1_D100 | I content | 0.45% [0.30%, 0.64%] | 0.46% [0.31%, 0.63%] | 0.17% | 0.18% |
| Every hold off | R1_D100 | credential | 0.27% [0.13%, 0.42%] | 0.38% [0.23%, 0.55%] | 0.18% | 0.18% |
| Every hold off | R1_D100 | F content | 0.35% [0.21%, 0.49%] | 0.56% [0.39%, 0.73%] | 0.18% | 0.18% |
| Every hold off | R1_D100 | I content | 0.33% [0.21%, 0.46%] | 0.00% [0.00%, 0.00%] | 0.18% | 0.18% |
| Credential path sets the record time | R1_D100 | credential | 0.90% [0.63%, 1.20%] | 0.85% [0.64%, 1.08%] | 0.15% | 0.16% |
| Credential path sets the record time | R1_D100 | F content | 0.42% [0.32%, 0.54%] | 0.39% [0.26%, 0.51%] | 0.15% | 0.16% |
| Credential path sets the record time | R1_D100 | I content | 0.37% [0.23%, 0.52%] | 0.56% [0.42%, 0.72%] | 0.15% | 0.16% |
| Content paths set the record time | R1_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.16% | 0.16% |
| Content paths set the record time | R1_D100 | F content | 3.68% [3.29%, 4.08%] | 5.12% [4.55%, 5.71%] | 0.16% | 0.16% |
| Content paths set the record time | R1_D100 | I content | 3.38% [2.99%, 3.83%] | 5.24% [4.82%, 5.70%] | 0.16% | 0.16% |
| F content path sets the record time | R1_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.11% | 0.16% |
| F content path sets the record time | R1_D100 | F content | 7.51% [6.82%, 8.20%] | 14.75% [13.94%, 15.53%] | 0.11% | 0.16% |
| F content path sets the record time | R1_D100 | I content | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.11% | 0.16% |

## Label shuffle

| Configuration | Cell | Vantage | Shuffled accuracy [95% CI] | Chance | Pass |
|---|---|---|---|---|---|
| Main run | R1_D100 | Passive observer | 0.90% [0.66%, 1.13%] | 0.99% | pass |
| Main run | R1_D100 | First hop | 0.89% [0.68%, 1.11%] | 0.99% | pass |
| Main run | R1_D100 | Credential processor | 0.89% [0.66%, 1.10%] | 0.99% | pass |
| Main run | R1_D100 | Validator | 0.85% [0.62%, 1.10%] | 0.99% | pass |
| Main run | R1_D100 | Gatekeeper | 0.85% [0.66%, 1.06%] | 0.99% | pass |
| Main run | R1_D100 | Content server | 0.79% [0.57%, 1.02%] | 0.99% | pass |
| Main run | R1_D100 | Combined | 0.88% [0.68%, 1.07%] | 0.99% | pass |
| Every hold off | R1_D100 | Passive observer | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | First hop | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | Credential processor | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | Validator | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | Gatekeeper | 0.01% [0.00%, 0.02%] | 0.02% | pass |
| Every hold off | R1_D100 | Content server | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | Combined | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Credential path sets the record time | R1_D100 | Passive observer | 1.17% [0.86%, 1.57%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | First hop | 1.13% [0.84%, 1.50%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Credential processor | 1.12% [0.82%, 1.49%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Validator | 0.90% [0.58%, 1.33%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Gatekeeper | 1.09% [0.79%, 1.43%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Content server | 1.05% [0.78%, 1.38%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Combined | 1.11% [0.82%, 1.46%] | 1.00% | pass |
| Content paths set the record time | R1_D100 | Passive observer | 1.06% [0.81%, 1.35%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | First hop | 1.05% [0.80%, 1.33%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Credential processor | 1.04% [0.78%, 1.32%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Validator | 0.83% [0.65%, 1.01%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Gatekeeper | 0.98% [0.74%, 1.23%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Content server | 1.04% [0.80%, 1.29%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Combined | 1.01% [0.77%, 1.27%] | 0.98% | pass |
| F content path sets the record time | R1_D100 | Passive observer | 1.16% [0.79%, 1.66%] | 1.00% | pass |
| F content path sets the record time | R1_D100 | First hop | 1.15% [0.80%, 1.64%] | 1.00% | pass |
| F content path sets the record time | R1_D100 | Credential processor | 1.14% [0.79%, 1.61%] | 1.00% | pass |
| F content path sets the record time | R1_D100 | Validator | 1.19% [0.79%, 1.78%] | 1.00% | pass |
| F content path sets the record time | R1_D100 | Gatekeeper | 1.15% [0.81%, 1.59%] | 1.00% | pass |
| F content path sets the record time | R1_D100 | Content server | 1.37% [0.78%, 2.37%] | 1.00% | pass |
| F content path sets the record time | R1_D100 | Combined | 1.16% [0.81%, 1.67%] | 1.00% | pass |

### Shuffle test (observer)

| Cell | Shuffle mismatches | Feasible-count mismatches | Exact expected accuracy | Exact expected chance | Mean accuracy over permutations (sd) | Mean chance over permutations | Interval coverage | Scored accuracy | Scored percentile |
|---|---|---|---|---|---|---|---|---|---|
| R1_D100 | 1 | 0 | 0.990% | 0.990% | 0.983% (0.176%) | 0.989% | 92.0% | 0.730% | 5.0% |

## Controls

### Every hold off

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 1.54% [1.13%, 1.92%] | 0.55% | ×2.82 [2.07, 3.52] | reference | 6,027 | 6.0% | 0.000% | pass |
| First hop, credential | 1.54% [1.15%, 1.95%] | 0.55% | ×2.82 [2.10, 3.55] | +0.00 [+0.00, +0.00] | 120,540 | 0.3% | 0.000% | pass |
| Combined | 2.46% [2.10%, 2.84%] | 0.70% | ×3.53 [3.02, 4.09] | +0.92 [+0.78, +1.06] | 120,540 | 40.7% | 0.286% | fail |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.82% | 1.52% [1.13%, 1.91%] | 0.55% | ×2.78 | +0.00 [+0.00, +0.01] | 60,057 | 0.6% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.11% | 1.54% [1.19%, 1.91%] | 0.55% | ×2.81 | -0.05 [-0.14, +0.03] | 35,084 | 3.7% | 0.000% | pass |
| destination only | yes | 11.81% | 7.70% [6.75%, 8.65%] | 1.53% | ×5.02 | +6.09 [+5.21, +7.03] | 14,233 | 63.5% | 1.595% | fail |
| credential first relay + content destination | yes | 0.54% | 10.45% [7.97%, 12.79%] | 2.02% | ×5.17 | +9.68 [+7.37, +11.97] | 651 | 51.3% | 0.000% | fail |
| content first relay + content destination | yes | 0.53% | 12.34% [9.21%, 15.80%] | 2.04% | ×6.04 | +10.94 [+7.71, +14.24] | 640 | 97.0% | 2.344% | fail |
| content first relay + credential destination | yes | 0.54% | unstable | 0.55% | | | 648 | | | unstable (137 runs needed) |
| second relay + destination | yes | 1.43% | 6.66% [5.27%, 8.01%] | 1.55% | ×4.29 | +5.56 [+4.00, +7.09] | 1,728 | 73.8% | 0.984% | fail |
| three or more roles, with a destination | yes | 0.15% | unstable | 1.53% | | | 181 | | | unstable (89 runs needed) |
| second relay + first relay | no | 1.18% | unstable | 0.55% | | | 1,423 | | | unstable (100 runs needed) |
| second relay + second relay | no | 0.52% | unstable | 0.55% | | | 624 | | | unstable (150 runs needed) |
| gatekeeper + first relay | no | 2.11% | unstable | 0.55% | | | 2,540 | | | unstable (33 runs needed) |
| gatekeeper + second relay | no | 1.86% | unstable | 0.55% | | | 2,247 | | | unstable (33 runs needed) |
| three or more roles, no destination | no | 0.40% | unstable | 0.55% | | | 484 | | | unstable (250 runs needed) |
| every record the node can select |  | 15.00% | 7.67% [6.70%, 8.62%] | 1.54% | ×4.99 | +6.12 [+5.26, +7.04] | 18,081 | 61.2% | 1.344% | fail |
| first relay held |  | 4.90% | 3.71% [3.10%, 4.32%] | 0.87% | ×4.25 | +2.47 [+1.97, +2.97] | 5,902 | 64.7% | 1.203% | fail |
| no first relay held |  | 95.10% | 2.39% [2.03%, 2.75%] | 0.69% | ×3.49 | +0.83 [+0.70, +0.97] | 114,638 | 40.5% | 0.257% | fail |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.00 [+0.00, +0.00] | 6,027 |
| D or G | +0.00 [+0.00, +0.00] | 12,054 |

### Credential path sets the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 95.8% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 4.52% [3.68%, 5.38%] | 1.10% | ×4.10 [3.34, 4.88] | reference | 5,905 | 28.5% | 0.119% | fail |
| First hop, credential | 4.55% [3.75%, 5.36%] | 1.10% | ×4.13 [3.40, 4.86] | +0.03 [-0.01, +0.07] | 118,100 | 18.6% | 0.133% | fail |
| Combined | 4.70% [3.87%, 5.54%] | 1.13% | ×4.18 [3.44, 4.92] | +0.18 [+0.09, +0.29] | 118,100 | 19.1% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.67% | 4.52% [3.70%, 5.42%] | 1.10% | ×4.10 | +0.01 [-0.07, +0.07] | 58,664 | 19.2% | 0.141% | fail |
| one relay or gatekeeper role | no | 29.31% | 4.49% [3.76%, 5.25%] | 1.10% | ×4.08 | -0.05 [-0.18, +0.08] | 34,617 | 20.4% | 0.095% | pass |
| destination only | yes | 11.88% | 5.79% [4.98%, 6.63%] | 1.26% | ×4.59 | +1.32 [+0.98, +1.66] | 14,036 | 24.2% | 0.000% | pass |
| credential first relay + content destination | yes | 0.49% | unstable | 1.34% | | | 582 | | | unstable (49 runs needed) |
| content first relay + content destination | yes | 0.53% | unstable | 1.34% | | | 624 | | | unstable (43 runs needed) |
| content first relay + credential destination | yes | 0.53% | unstable | 1.10% | | | 630 | | | unstable (49 runs needed) |
| second relay + destination | yes | 1.43% | 6.44% [5.13%, 7.77%] | 1.27% | ×5.09 | +1.83 [+0.73, +3.12] | 1,692 | 47.3% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | unstable | 1.27% | | | 151 | | | unstable (250 runs needed) |
| second relay + first relay | no | 1.10% | 5.77% [4.08%, 7.42%] | 1.10% | ×5.24 | +0.00 [-0.56, +0.52] | 1,299 | 57.6% | 0.539% | fail |
| second relay + second relay | no | 0.55% | unstable | 1.10% | | | 648 | | | unstable (54 runs needed) |
| gatekeeper + first relay | no | 2.11% | 3.89% [2.96%, 4.90%] | 1.10% | ×3.53 | -0.16 [-0.65, +0.24] | 2,491 | 34.7% | 0.000% | pass |
| gatekeeper + second relay | no | 1.85% | 4.85% [3.75%, 5.99%] | 1.10% | ×4.40 | +0.18 [-0.32, +0.72] | 2,185 | 33.3% | 0.000% | pass |
| three or more roles, no destination | no | 0.41% | unstable | 1.10% | | | 481 | | | unstable (89 runs needed) |
| every record the node can select |  | 15.00% | 5.79% [4.99%, 6.59%] | 1.26% | ×4.58 | +1.26 [+0.93, +1.60] | 17,715 | 24.4% | 0.000% | pass |
| first relay held |  | 4.76% | 4.78% [3.85%, 5.80%] | 1.15% | ×4.15 | +0.07 [-0.31, +0.42] | 5,626 | 25.7% | 0.000% | pass |
| no first relay held |  | 95.24% | 4.70% [3.91%, 5.49%] | 1.12% | ×4.18 | +0.19 [+0.10, +0.28] | 112,474 | 19.4% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.20 [+0.05, +0.36] | 5,905 |
| D or G | +0.06 [-0.06, +0.18] | 11,810 |

### Content paths set the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 98.1% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 11.09% [10.32%, 11.89%] | 1.04% | ×10.67 [9.93, 11.44] | reference | 6,032 | 31.8% | 0.000% | pass |
| First hop, credential | 11.16% [10.42%, 11.97%] | 1.04% | ×10.74 [10.02, 11.52] | +0.07 [+0.01, +0.13] | 120,640 | 20.9% | 0.000% | pass |
| Combined | 11.91% [11.17%, 12.70%] | 1.04% | ×11.46 [10.74, 12.22] | +0.82 [+0.69, +0.96] | 120,640 | 24.9% | 0.001% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.70% | 11.02% [10.24%, 11.81%] | 1.04% | ×10.60 | -0.08 [-0.18, +0.03] | 59,954 | 22.3% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.26% | 11.38% [10.51%, 12.28%] | 1.04% | ×10.95 | +0.29 [+0.09, +0.49] | 35,305 | 19.7% | 0.000% | pass |
| destination only | yes | 11.89% | 15.84% [15.03%, 16.67%] | 1.04% | ×15.24 | +4.74 [+4.35, +5.12] | 14,345 | 46.6% | 0.523% | fail |
| credential first relay + content destination | yes | 0.50% | 17.36% [14.63%, 20.07%] | 1.04% | ×16.67 | +6.01 [+3.58, +8.62] | 599 | 56.4% | 0.167% | fail |
| content first relay + content destination | yes | 0.53% | 19.15% [16.58%, 21.60%] | 1.04% | ×18.42 | +9.58 [+6.86, +12.13] | 637 | 56.4% | 0.000% | fail |
| content first relay + credential destination | yes | 0.53% | 11.62% [9.42%, 13.83%] | 1.04% | ×11.18 | +1.10 [+0.00, +2.32] | 637 | 56.4% | 0.000% | fail |
| second relay + destination | yes | 1.42% | 17.52% [15.73%, 19.50%] | 1.04% | ×16.85 | +5.76 [+4.51, +7.02] | 1,718 | 58.7% | 0.000% | fail |
| three or more roles, with a destination | yes | 0.13% | unstable | 1.04% | | | 160 | | | unstable (56 runs needed) |
| second relay + first relay | no | 1.13% | 13.11% [11.23%, 15.01%] | 1.04% | ×12.62 | +1.25 [+0.61, +1.84] | 1,358 | 47.6% | 0.000% | pass |
| second relay + second relay | no | 0.54% | 10.09% [7.72%, 12.39%] | 1.04% | ×9.70 | -0.31 [-0.78, +0.00] | 654 | 51.3% | 0.000% | fail |
| gatekeeper + first relay | no | 2.11% | 12.31% [11.15%, 13.42%] | 1.04% | ×11.84 | +1.22 [+0.65, +1.77] | 2,543 | 51.6% | 0.000% | fail |
| gatekeeper + second relay | no | 1.86% | 10.14% [8.84%, 11.45%] | 1.04% | ×9.75 | -0.54 [-1.09, +0.00] | 2,239 | 43.4% | 0.000% | pass |
| three or more roles, no destination | no | 0.41% | 12.22% [9.32%, 15.40%] | 1.04% | ×11.76 | +0.41 [-1.16, +1.87] | 491 | 76.9% | 0.611% | fail |
| every record the node can select |  | 15.00% | 16.03% [15.25%, 16.84%] | 1.04% | ×15.42 | +4.93 [+4.54, +5.29] | 18,096 | 43.7% | 0.006% | pass |
| first relay held |  | 4.79% | 13.70% [12.76%, 14.68%] | 1.04% | ×13.17 | +2.63 [+2.11, +3.19] | 5,774 | 40.2% | 0.017% | pass |
| no first relay held |  | 95.21% | 11.82% [11.04%, 12.62%] | 1.04% | ×11.37 | +0.73 [+0.60, +0.84] | 114,866 | 24.5% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.25 [-0.43, -0.07] | 6,032 |
| D or G | +1.38 [+1.14, +1.64] | 12,064 |

### F content path sets the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 97.0% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 5.57% [4.85%, 6.35%] | 1.01% | ×5.52 [4.81, 6.29] | reference | 6,033 | 24.2% | 0.000% | pass |
| First hop, credential | 5.53% [4.78%, 6.34%] | 1.01% | ×5.48 [4.74, 6.28] | -0.04 [-0.10, +0.02] | 120,660 | 15.5% | 0.000% | pass |
| Combined | 6.16% [5.49%, 6.87%] | 1.01% | ×6.11 [5.43, 6.80] | +0.60 [+0.41, +0.77] | 120,660 | 29.2% | 0.014% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.68% | 5.25% [4.56%, 6.01%] | 1.01% | ×5.20 | -0.34 [-0.50, -0.20] | 59,943 | 16.1% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.26% | 5.33% [4.61%, 6.01%] | 1.01% | ×5.28 | -0.21 [-0.42, -0.01] | 35,300 | 14.4% | 0.000% | pass |
| destination only | yes | 11.92% | 11.18% [10.42%, 11.96%] | 1.01% | ×11.07 | +5.66 [+5.15, +6.15] | 14,381 | 47.7% | 0.090% | pass |
| credential first relay + content destination | yes | 0.49% | 12.07% [9.79%, 14.18%] | 1.01% | ×11.95 | +6.29 [+4.07, +8.61] | 588 | 70.0% | 0.000% | fail |
| content first relay + content destination | yes | 0.49% | 13.31% [10.39%, 16.25%] | 1.01% | ×13.19 | +6.83 [+3.89, +9.77] | 586 | 90.3% | 2.218% | fail |
| content first relay + credential destination | yes | 0.55% | unstable | 1.01% | | | 661 | | | unstable (40 runs needed) |
| second relay + destination | yes | 1.44% | 11.94% [10.21%, 13.66%] | 1.01% | ×11.84 | +6.17 [+5.04, +7.31] | 1,733 | 69.0% | 1.096% | fail |
| three or more roles, with a destination | yes | 0.12% | unstable | 1.01% | | | 150 | | | unstable (79 runs needed) |
| second relay + first relay | no | 1.16% | 5.27% [4.08%, 6.63%] | 1.01% | ×5.22 | +0.28 [-0.14, +0.73] | 1,404 | 39.9% | 0.000% | pass |
| second relay + second relay | no | 0.53% | unstable | 1.01% | | | 639 | | | unstable (42 runs needed) |
| gatekeeper + first relay | no | 2.07% | 5.07% [4.15%, 6.02%] | 1.01% | ×5.03 | -0.08 [-0.53, +0.37] | 2,503 | 30.0% | 0.000% | pass |
| gatekeeper + second relay | no | 1.90% | 4.85% [3.94%, 5.80%] | 1.01% | ×4.80 | -0.39 [-1.02, +0.21] | 2,289 | 26.8% | 0.000% | pass |
| three or more roles, no destination | no | 0.40% | unstable | 1.01% | | | 483 | | | unstable (40 runs needed) |
| every record the node can select |  | 15.00% | 11.17% [10.37%, 11.93%] | 1.01% | ×11.06 | +5.60 [+5.04, +6.15] | 18,099 | 46.5% | 0.094% | pass |
| first relay held |  | 4.76% | 6.76% [5.92%, 7.64%] | 1.01% | ×6.69 | +1.46 [+0.90, +2.09] | 5,742 | 46.3% | 0.000% | pass |
| no first relay held |  | 95.24% | 6.13% [5.46%, 6.81%] | 1.01% | ×6.08 | +0.55 [+0.37, +0.72] | 114,918 | 28.7% | 0.015% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.13 [-0.27, +0.00] | 6,033 |
| D or G | +0.32 [+0.10, +0.52] | 12,066 |

## Cost per run

| Configuration | Cell | Simulation | Scoring | Shuffle test |
|---|---|---|---|---|
| Main run | R1_D100 | 1.5 s | 12.6 s | 0.1 s |
| Every hold off | R1_D100 | 1.1 s | 8.5 s | 0.0 s |
| Credential path sets the record time | R1_D100 | 0.9 s | 8.6 s | 0.0 s |
| Content paths set the record time | R1_D100 | 0.9 s | 8.6 s | 0.0 s |
| F content path sets the record time | R1_D100 | 0.9 s | 11.3 s | 0.0 s |
