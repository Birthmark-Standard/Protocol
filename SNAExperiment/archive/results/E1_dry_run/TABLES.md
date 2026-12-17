# Tables

Main run: D = 1168.2 s; rates are R / D and 100 / D. Intervals are 95% and resample whole runs. Device named: the vantage names the device behind a registry record. Chance, feasible set: a uniform guess among the devices whose packets could have produced the record. A row with fewer than 50 right or 50 wrong device-level decisions is unstable and shows no estimate.

## In flight

| Configuration | Cell | Real in flight (target) | Decoys in flight (target) | Runs |
|---|---|---|---|---|
| Main run | R1_D100 | 0.97 (1) | 100.61 (100) | 6 |
| Main run | R100_D100 | 101.04 (100) | 99.02 (100) | 6 |
| Main run | R300_D100 | 302.79 (300) | 99.69 (100) | 6 |
| Every hold off | R1_D100 | 0.90 (1) | 93.73 (100) | 6 |
| Every hold off | R100_D100 | 106.91 (100) | 104.51 (100) | 6 |
| Every hold off | R300_D100 | 296.86 (300) | 98.55 (100) | 6 |
| Credential path sets the record time | R1_D100 | 0.95 (1) | 99.76 (100) | 6 |
| Credential path sets the record time | R100_D100 | 100.28 (100) | 99.92 (100) | 6 |
| Credential path sets the record time | R300_D100 | 301.29 (300) | 99.78 (100) | 6 |
| Content paths set the record time | R1_D100 | 0.97 (1) | 99.85 (100) | 6 |
| Content paths set the record time | R100_D100 | 101.44 (100) | 101.36 (100) | 6 |
| Content paths set the record time | R300_D100 | 298.74 (300) | 102.03 (100) | 6 |
| F content path sets the record time | R1_D100 | 0.93 (1) | 99.47 (100) | 6 |
| F content path sets the record time | R100_D100 | 99.97 (100) | 99.46 (100) | 6 |
| F content path sets the record time | R300_D100 | 303.51 (300) | 101.76 (100) | 6 |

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
| R1_D100 | 1,152 | 3.12% [1.80%, 4.44%] | 1.32 points |
| R100_D100 | 1,893 | 2.91% [2.02%, 3.42%] | 0.70 points |
| R300_D100 | 5,589 | 1.83% [1.66%, 2.01%] | 0.18 points |

## Timing (main run, R = 300, the largest cell)

| Stage | Mean | Std dev | Maximum |
|---|---|---|---|
| device, credential channel | 117.2 s | 101.5 s | 360.0 s |
| device, content channels | 238.8 s | 205.3 s | 720.0 s |
| first relay hops (A, D, G) | 59.9 s | 51.2 s | 180.0 s |
| second relay hops (B, E, H) | 303.4 s | 260.5 s | 900.0 s |
| C before CV-1 | 30.0 s | 25.1 s | 90.0 s |
| V before CV-2 | 30.1 s | 25.3 s | 90.0 s |
| C fan-out, per leg | 45.2 s | 30.9 s | 180.0 s |
| gatekeeper hold | 29.9 s | 25.2 s | 90.0 s |
| departure bundling wait | 102.5 s | 91.0 s | 360.0 s |
| F/I pre-match hold | 119.5 s | 102.1 s | 360.0 s |
| post-match lottery | 29.9 s | 25.2 s | 90.0 s |
| registry bundle wait | 60.3 s | 34.8 s | 120.0 s |
| registry posting wait | 63.8 s | 25.8 s | 99.9 s |
| capture to finalization | 1169.9 s | 292.4 s | 2180.3 s |

| Cell | Mean capture to finalization [95% CI] |
|---|---|
| R1_D100 | 1178.6 s [1142.3, 1211.8] |
| R100_D100 | 1169.9 s [1145.6, 1190.9] |
| R300_D100 | 1169.9 s [1147.3, 1194.4] |

## R1_D100: every vantage on all its records

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | unstable | 1.11% | | | 1,152 | | | unstable (9 runs needed) |
| First hop, credential | 3.16% [1.74%, 4.55%] | 1.11% | ×2.84 [1.56, 4.08] | +0.04 [-0.02, +0.11] | 23,040 | 38.0% | 0.000% | pass |
| First hop, content | 3.16% [1.81%, 4.45%] | 1.11% | ×2.84 [1.62, 3.99] | +0.04 [-0.02, +0.11] | 23,040 | 38.0% | 0.000% | pass |
| Credential processor | 3.16% [1.74%, 4.50%] | 1.11% | ×2.84 [1.56, 4.04] | +0.04 [+0.00, +0.09] | 19,584 | 37.9% | 0.000% | pass |
| Validator | 4.77% [3.51%, 6.33%] | 1.19% | ×4.01 [2.95, 5.31] | +1.65 [+0.70, +2.66] | 1,152 | 24.2% | 0.000% | pass |
| Gatekeeper | 3.27% [1.82%, 4.66%] | 1.11% | ×2.93 [1.64, 4.18] | +0.14 [-0.03, +0.32] | 3,456 | 50.8% | 0.000% | fail |
| Content server | 4.82% [2.86%, 6.52%] | 1.14% | ×4.23 [2.51, 5.73] | +1.69 [+1.17, +2.29] | 2,304 | 26.8% | 0.000% | pass |
| Combined | 3.36% [1.86%, 4.79%] | 1.12% | ×3.01 [1.67, 4.29] | +0.23 [+0.13, +0.33] | 23,040 | 15.6% | 0.000% | pass |

### R1_D100: each node vantage on the records in which the node held no coincident role

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| First hop, credential | 3.17% [1.84%, 4.47%] | 1.11% | ×2.84 [1.65, 4.01] | +0.04 [-0.01, +0.12] | 20,874 | 38.7% | 0.000% | pass |
| First hop, content | 3.17% [1.88%, 4.44%] | 1.11% | ×2.84 [1.68, 3.99] | +0.04 [-0.01, +0.11] | 20,874 | 38.7% | 0.000% | pass |
| Credential processor | 3.14% [1.76%, 4.41%] | 1.11% | ×2.82 [1.58, 3.96] | +0.03 [+0.00, +0.08] | 18,447 | 37.4% | 0.000% | pass |
| Gatekeeper | 3.34% [1.87%, 4.76%] | 1.11% | ×3.00 [1.68, 4.27] | +0.08 [-0.08, +0.21] | 2,427 | 49.2% | 0.000% | pass |
| Content server | 4.75% [2.81%, 6.49%] | 1.14% | ×4.17 [2.46, 5.70] | +1.68 [+0.99, +2.32] | 1,791 | 32.8% | 0.000% | pass |

### R1_D100: the combined view by the roles the node held

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.92% | 3.19% [1.70%, 4.51%] | 1.11% | ×2.86 | +0.03 [+0.02, +0.05] | 11,502 | 41.2% | 0.000% | pass |
| one relay or gatekeeper role | no | 28.91% | 3.20% [1.87%, 4.55%] | 1.11% | ×2.87 | +0.12 [-0.03, +0.27] | 6,662 | 41.7% | 0.000% | pass |
| destination only | yes | 11.76% | 4.24% [2.52%, 5.91%] | 1.13% | ×3.75 | +1.14 [+0.66, +1.66] | 2,710 | 23.4% | 0.000% | pass |
| credential first relay + content destination | yes | 0.49% | unstable | 1.14% | | | 112 | | | unstable (60 runs needed) |
| content first relay + content destination | yes | 0.63% | unstable | 1.14% | | | 145 | | | unstable (28 runs needed) |
| content first relay + credential destination | yes | 0.54% | unstable | 1.12% | | | 125 | | | unstable (75 runs needed) |
| second relay + destination | yes | 1.44% | unstable | 1.13% | | | 332 | | | unstable (22 runs needed) |
| three or more roles, with a destination | yes | 0.14% | unstable | 1.13% | | | 32 | | | unstable (inf runs needed) |
| second relay + first relay | no | 1.17% | unstable | 1.11% | | | 270 | | | unstable (28 runs needed) |
| second relay + second relay | no | 0.50% | unstable | 1.12% | | | 116 | | | unstable (100 runs needed) |
| gatekeeper + first relay | no | 2.11% | unstable | 1.12% | | | 486 | | | unstable (24 runs needed) |
| gatekeeper + second relay | no | 2.01% | unstable | 1.11% | | | 463 | | | unstable (25 runs needed) |
| three or more roles, no destination | no | 0.37% | unstable | 1.11% | | | 85 | | | unstable (50 runs needed) |
| every record the node can select |  | 15.00% | 4.31% [2.53%, 5.85%] | 1.13% | ×3.81 | +1.19 [+0.78, +1.61] | 3,456 | 18.6% | 0.000% | pass |
| first relay held |  | 4.94% | unstable | 1.12% | | | 1,138 | | | unstable (7 runs needed) |
| no first relay held |  | 95.06% | 3.33% [1.86%, 4.68%] | 1.12% | ×2.99 | +0.21 [+0.09, +0.31] | 21,902 | 17.3% | 0.000% | pass |

## R100_D100: every vantage on all its records

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 2.91% [2.02%, 3.42%] | 0.55% | ×5.29 [3.67, 6.22] | reference | 1,893 | 16.8% | 0.000% | pass |
| First hop, credential | 2.90% [1.98%, 3.45%] | 0.55% | ×5.28 [3.61, 6.28] | -0.00 [-0.05, +0.04] | 37,860 | 1.0% | 0.000% | pass |
| First hop, content | 2.90% [1.98%, 3.45%] | 0.55% | ×5.28 [3.61, 6.28] | -0.00 [-0.05, +0.04] | 37,860 | 1.0% | 0.000% | pass |
| Credential processor | 2.89% [1.97%, 3.42%] | 0.55% | ×5.26 [3.59, 6.22] | -0.02 [-0.07, +0.02] | 32,181 | 1.2% | 0.000% | pass |
| Validator | unstable | 0.59% | | | 1,893 | | | unstable (7 runs needed) |
| Gatekeeper | 2.78% [1.88%, 3.31%] | 0.55% | ×5.06 [3.43, 6.03] | -0.12 [-0.26, -0.03] | 5,679 | 6.3% | 0.000% | pass |
| Content server | 2.98% [2.25%, 3.49%] | 0.56% | ×5.31 [4.00, 6.21] | +0.08 [-0.20, +0.33] | 3,786 | 13.5% | 0.000% | pass |
| Combined | 2.91% [2.03%, 3.48%] | 0.55% | ×5.29 [3.68, 6.31] | +0.01 [-0.07, +0.08] | 37,860 | 3.1% | 0.000% | pass |

### R100_D100: each node vantage on the records in which the node held no coincident role

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| First hop, credential | 2.90% [1.99%, 3.44%] | 0.55% | ×5.28 [3.61, 6.25] | -0.00 [-0.06, +0.05] | 34,432 | 1.1% | 0.000% | pass |
| First hop, content | 2.90% [1.98%, 3.45%] | 0.55% | ×5.28 [3.61, 6.28] | -0.00 [-0.06, +0.05] | 34,432 | 1.1% | 0.000% | pass |
| Credential processor | 2.89% [1.94%, 3.43%] | 0.55% | ×5.25 [3.53, 6.24] | -0.02 [-0.07, +0.03] | 30,318 | 1.3% | 0.000% | pass |
| Gatekeeper | 2.75% [1.89%, 3.28%] | 0.55% | ×5.00 [3.44, 5.96] | -0.17 [-0.35, -0.05] | 4,114 | 8.6% | 0.000% | pass |
| Content server | 3.04% [2.40%, 3.41%] | 0.56% | ×5.40 [4.27, 6.06] | +0.13 [-0.30, +0.58] | 2,994 | 16.7% | 0.000% | pass |

### R100_D100: the combined view by the roles the node held

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.64% | 2.96% [2.02%, 3.59%] | 0.55% | ×5.39 | +0.05 [-0.04, +0.14] | 18,792 | 2.0% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.45% | 2.78% [1.87%, 3.34%] | 0.55% | ×5.06 | -0.09 [-0.23, +0.03] | 11,149 | 3.3% | 0.000% | pass |
| destination only | yes | 11.86% | 3.03% [2.28%, 3.45%] | 0.56% | ×5.42 | +0.09 [-0.16, +0.39] | 4,491 | 14.8% | 0.000% | pass |
| credential first relay + content destination | yes | 0.50% | unstable | 0.56% | | | 188 | | | unstable (50 runs needed) |
| content first relay + content destination | yes | 0.54% | unstable | 0.56% | | | 206 | | | unstable (50 runs needed) |
| content first relay + credential destination | yes | 0.51% | unstable | 0.55% | | | 194 | | | unstable (100 runs needed) |
| second relay + destination | yes | 1.42% | unstable | 0.56% | | | 536 | | | unstable (19 runs needed) |
| three or more roles, with a destination | yes | 0.17% | unstable | 0.56% | | | 64 | | | unstable (100 runs needed) |
| second relay + first relay | no | 1.20% | unstable | 0.55% | | | 455 | | | unstable (22 runs needed) |
| second relay + second relay | no | 0.54% | unstable | 0.55% | | | 203 | | | unstable (43 runs needed) |
| gatekeeper + first relay | no | 1.95% | unstable | 0.55% | | | 737 | | | unstable (19 runs needed) |
| gatekeeper + second relay | no | 1.83% | unstable | 0.55% | | | 692 | | | unstable (13 runs needed) |
| three or more roles, no destination | no | 0.40% | unstable | 0.55% | | | 153 | | | unstable (60 runs needed) |
| every record the node can select |  | 15.00% | 2.99% [2.20%, 3.49%] | 0.56% | ×5.36 | +0.09 [-0.07, +0.25] | 5,679 | 14.4% | 0.000% | pass |
| first relay held |  | 4.70% | unstable | 0.55% | | | 1,780 | | | unstable (7 runs needed) |
| no first relay held |  | 95.30% | 2.93% [2.02%, 3.49%] | 0.55% | ×5.32 | +0.00 [-0.08, +0.07] | 36,080 | 3.2% | 0.000% | pass |

## R300_D100: every vantage on all its records

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 1.83% [1.66%, 2.01%] | 0.27% | ×6.68 [6.06, 7.37] | reference | 5,589 | 9.4% | 0.000% | pass |
| First hop, credential | 1.84% [1.66%, 2.02%] | 0.27% | ×6.72 [6.07, 7.38] | +0.01 [-0.00, +0.02] | 111,780 | 2.2% | 0.000% | pass |
| First hop, content | 1.84% [1.66%, 2.02%] | 0.27% | ×6.72 [6.09, 7.38] | +0.01 [-0.00, +0.02] | 111,780 | 2.2% | 0.000% | pass |
| Credential processor | 1.83% [1.65%, 2.02%] | 0.27% | ×6.70 [6.03, 7.38] | +0.01 [+0.00, +0.01] | 95,013 | 2.3% | 0.000% | pass |
| Validator | 1.43% [1.09%, 1.83%] | 0.29% | ×4.89 [3.72, 6.24] | -0.39 [-0.80, +0.07] | 5,589 | 6.4% | 0.000% | pass |
| Gatekeeper | 1.83% [1.64%, 2.00%] | 0.27% | ×6.68 [6.01, 7.33] | +0.00 [-0.04, +0.05] | 16,767 | 3.3% | 0.000% | pass |
| Content server | 1.78% [1.47%, 2.03%] | 0.28% | ×6.37 [5.28, 7.28] | -0.04 [-0.21, +0.10] | 11,178 | 7.6% | 0.000% | pass |
| Combined | 1.84% [1.66%, 2.02%] | 0.27% | ×6.72 [6.08, 7.39] | +0.02 [-0.01, +0.04] | 111,780 | 4.4% | 0.000% | pass |

### R300_D100: each node vantage on the records in which the node held no coincident role

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| First hop, credential | 1.83% [1.66%, 2.00%] | 0.27% | ×6.69 [6.08, 7.32] | +0.01 [+0.00, +0.03] | 101,548 | 2.3% | 0.000% | pass |
| First hop, content | 1.83% [1.66%, 2.00%] | 0.27% | ×6.69 [6.08, 7.31] | +0.01 [-0.00, +0.03] | 101,548 | 2.3% | 0.000% | pass |
| Credential processor | 1.84% [1.65%, 2.03%] | 0.27% | ×6.71 [6.05, 7.41] | +0.00 [+0.00, +0.01] | 89,639 | 2.3% | 0.000% | pass |
| Gatekeeper | 1.71% [1.63%, 1.79%] | 0.27% | ×6.27 [5.95, 6.56] | +0.03 [-0.03, +0.08] | 11,909 | 4.6% | 0.000% | pass |
| Content server | 1.76% [1.50%, 1.95%] | 0.28% | ×6.31 [5.36, 6.98] | -0.08 [-0.25, +0.09] | 8,847 | 15.5% | 0.000% | pass |

### R300_D100: the combined view by the roles the node held

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.72% | 1.86% [1.68%, 2.06%] | 0.27% | ×6.80 | +0.01 [-0.01, +0.03] | 55,582 | 2.6% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.21% | 1.77% [1.62%, 1.91%] | 0.27% | ×6.46 | +0.03 [-0.01, +0.08] | 32,653 | 3.5% | 0.000% | pass |
| destination only | yes | 11.91% | 1.85% [1.58%, 2.07%] | 0.28% | ×6.66 | -0.01 [-0.14, +0.13] | 13,313 | 8.5% | 0.000% | pass |
| credential first relay + content destination | yes | 0.48% | unstable | 0.28% | | | 540 | | | unstable (38 runs needed) |
| content first relay + content destination | yes | 0.48% | unstable | 0.28% | | | 533 | | | unstable (19 runs needed) |
| content first relay + credential destination | yes | 0.51% | unstable | 0.27% | | | 572 | | | unstable (25 runs needed) |
| second relay + destination | yes | 1.46% | unstable | 0.28% | | | 1,633 | | | unstable (13 runs needed) |
| three or more roles, with a destination | yes | 0.16% | unstable | 0.28% | | | 176 | | | unstable (150 runs needed) |
| second relay + first relay | no | 1.16% | unstable | 0.27% | | | 1,298 | | | unstable (13 runs needed) |
| second relay + second relay | no | 0.52% | unstable | 0.27% | | | 581 | | | unstable (28 runs needed) |
| gatekeeper + first relay | no | 2.10% | 2.13% [1.62%, 2.57%] | 0.27% | ×7.81 | -0.09 [-0.18, +0.00] | 2,344 | 14.3% | 0.000% | pass |
| gatekeeper + second relay | no | 1.89% | unstable | 0.27% | | | 2,109 | | | unstable (7 runs needed) |
| three or more roles, no destination | no | 0.40% | unstable | 0.27% | | | 446 | | | unstable (28 runs needed) |
| every record the node can select |  | 15.00% | 1.84% [1.54%, 2.10%] | 0.28% | ×6.62 | +0.01 [-0.15, +0.14] | 16,767 | 6.8% | 0.000% | pass |
| first relay held |  | 4.73% | 2.08% [1.85%, 2.36%] | 0.27% | ×7.58 | +0.04 [-0.11, +0.22] | 5,287 | 12.8% | 0.000% | pass |
| no first relay held |  | 95.27% | 1.83% [1.65%, 2.00%] | 0.27% | ×6.68 | +0.02 [-0.01, +0.05] | 106,493 | 4.4% | 0.000% | pass |

## Diagnostics

| Cell | Variant | Device named [95% CI] | Chance | Multiple of chance | Posted-time number [95% CI] | Change [95% CI] |
|---|---|---|---|---|---|---|
| R1_D100 | observer, timing evidence off | 2.69% [1.67%, 3.73%] | 1.11% | ×2.41 | 3.12% [1.71%, 4.45%] | n/a |
| R1_D100 | observer, record time at the midpoint | 4.86% [3.04%, 6.83%] | 1.13% | ×4.28 | 3.12% [1.71%, 4.45%] | +1.74 [+0.43, +3.04] |
| R1_D100 | content server, record time at the midpoint | 5.77% [3.87%, 7.84%] | 1.15% | ×5.01 | 4.82% [2.86%, 6.52%] | +0.95 [+0.13, +1.87] |
| R100_D100 | observer, timing evidence off | 1.74% [1.11%, 2.43%] | 0.55% | ×3.17 | 2.91% [2.02%, 3.43%] | n/a |
| R100_D100 | observer, record time at the midpoint | 3.12% [2.20%, 3.87%] | 0.56% | ×5.57 | 2.91% [2.00%, 3.42%] | +0.21 [-0.10, +0.55] |
| R100_D100 | content server, record time at the midpoint | 3.20% [2.40%, 3.80%] | 0.57% | ×5.61 | 2.98% [2.24%, 3.49%] | +0.21 [-0.21, +0.66] |
| R300_D100 | observer, timing evidence off | 1.04% [0.79%, 1.34%] | 0.27% | ×3.80 | 1.83% [1.64%, 2.01%] | n/a |
| R300_D100 | observer, record time at the midpoint | 1.84% [1.62%, 2.09%] | 0.28% | ×6.63 | 1.83% [1.64%, 2.02%] | +0.02 [-0.29, +0.25] |
| R300_D100 | content server, record time at the midpoint | 2.01% [1.70%, 2.30%] | 0.28% | ×7.12 | 1.78% [1.45%, 2.02%] | +0.23 [+0.04, +0.40] |

| Cell | Packet type | Observer submission hit [95% CI] | Random rate | Delay to record time, mean | Std dev |
|---|---|---|---|---|---|
| R1_D100 | credential | 0.35% [0.00%, 0.87%] | 0.17% | 1059.5 s | 309.1 s |
| R1_D100 | F content | 0.43% [0.17%, 0.70%] | 0.17% | 936.6 s | 314.9 s |
| R1_D100 | I content | 0.43% [0.17%, 0.71%] | 0.17% | 937.0 s | 316.3 s |
| R100_D100 | credential | 0.16% [0.05%, 0.27%] | 0.09% | 1046.8 s | 301.9 s |
| R100_D100 | F content | 0.16% [0.05%, 0.27%] | 0.09% | 933.2 s | 308.9 s |
| R100_D100 | I content | 0.11% [0.00%, 0.22%] | 0.09% | 934.4 s | 310.5 s |
| R300_D100 | credential | 0.13% [0.07%, 0.18%] | 0.04% | 1052.6 s | 300.0 s |
| R300_D100 | F content | 0.11% [0.04%, 0.18%] | 0.04% | 938.7 s | 303.7 s |
| R300_D100 | I content | 0.09% [0.04%, 0.14%] | 0.04% | 923.5 s | 305.5 s |

| Cell | Packet | Departure to arrival at its destination, mean | Std dev |
|---|---|---|---|
| R1_D100 | credential (at C) | 357.4 s | 260.9 s |
| R1_D100 | F content (at F) | 362.4 s | 262.9 s |
| R1_D100 | I content (at I) | 358.7 s | 262.1 s |
| R100_D100 | credential (at C) | 365.7 s | 262.6 s |
| R100_D100 | F content (at F) | 364.2 s | 266.7 s |
| R100_D100 | I content (at I) | 359.5 s | 257.2 s |
| R300_D100 | credential (at C) | 362.2 s | 265.1 s |
| R300_D100 | F content (at F) | 362.9 s | 266.0 s |
| R300_D100 | I content (at I) | 365.4 s | 264.1 s |

| Cell | Observer, first half of the window [95% CI] | Second half [95% CI] | Second minus first [95% CI] | Agree |
|---|---|---|---|---|
| R1_D100 | 2.39% [1.36%, 3.57%] | 3.88% [1.42%, 6.61%] | +1.49 [-1.46, +4.75] | yes |
| R100_D100 | 2.86% [1.91%, 3.52%] | 2.95% [1.89%, 3.84%] | +0.09 [-0.83, +1.06] | yes |
| R300_D100 | 1.74% [1.34%, 2.12%] | 1.91% [1.41%, 2.33%] | +0.16 [-0.62, +0.93] | yes |

| Configuration | Cell | Real transactions introduced in the window | Never finalized (quorum timeout) |
|---|---|---|---|
| Main run | R1_D100 | 1,152 | 0 |
| Main run | R100_D100 | 1,893 | 0 |
| Main run | R300_D100 | 5,589 | 0 |
| Every hold off | R1_D100 | 1,155 | 0 |
| Every hold off | R100_D100 | 1,763 | 0 |
| Every hold off | R300_D100 | 5,180 | 0 |
| Credential path sets the record time | R1_D100 | 1,150 | 25 |
| Credential path sets the record time | R100_D100 | 1,951 | 38 |
| Credential path sets the record time | R300_D100 | 5,767 | 142 |
| Content paths set the record time | R1_D100 | 1,149 | 0 |
| Content paths set the record time | R100_D100 | 1,968 | 0 |
| Content paths set the record time | R300_D100 | 5,832 | 0 |
| F content path sets the record time | R1_D100 | 1,153 | 0 |
| F content path sets the record time | R100_D100 | 2,787 | 0 |
| F content path sets the record time | R300_D100 | 8,429 | 0 |

| Cell | F and I confirmations set by the match board |
|---|---|
| R1_D100 | 49.6% |
| R100_D100 | 51.2% |
| R300_D100 | 49.9% |

## Packet type revealed

The observer scored as if told each packet's true type, one density per type, on the same records as the pooled observer. It covers the first hop only: no likelihood follows packets across later links. The typed observer can have fewer feasible devices, so both chance rates and both multiples are shown.

| Configuration | Cell | Pooled observer [95% CI] | Chance | Multiple | Told the type [95% CI] | Chance | Multiple | Lead over pooled [95% CI] | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Main run | R1_D100 | 3.12% | 1.11% | | unstable | 1.13% | | | | | unstable (8 runs needed) |
| Main run | R100_D100 | 2.91% [2.02%, 3.42%] | 0.55% | ×5.29 | 3.06% [1.92%, 3.80%] | 0.56% | ×5.51 | +0.16 [-0.10, +0.38] | 16.8% | 0.000% | pass |
| Main run | R300_D100 | 1.83% [1.64%, 2.01%] | 0.27% | ×6.68 | 1.86% [1.63%, 2.07%] | 0.28% | ×6.73 | +0.04 [-0.07, +0.11] | 9.4% | 0.000% | pass |
| Every hold off | R1_D100 | 1.39% | 0.55% | | unstable | 0.55% | | | | | unstable (19 runs needed) |
| Every hold off | R100_D100 | 0.45% | 0.27% | | unstable | 0.27% | | | | | unstable (38 runs needed) |
| Every hold off | R300_D100 | 0.39% | 0.14% | | unstable | 0.14% | | | | | unstable (15 runs needed) |
| Credential path sets the record time | R1_D100 | 4.44% | 1.10% | | unstable | 1.13% | | | | | unstable (7 runs needed) |
| Credential path sets the record time | R100_D100 | 3.03% [1.91%, 4.00%] | 0.54% | ×5.57 | 3.03% [2.15%, 4.05%] | 0.55% | ×5.47 | +0.00 [-0.20, +0.22] | 31.4% | 0.000% | pass |
| Credential path sets the record time | R300_D100 | 1.14% [0.90%, 1.36%] | 0.27% | ×4.17 | 1.14% [0.87%, 1.42%] | 0.28% | ×4.09 | +0.00 [-0.14, +0.09] | 12.1% | 0.000% | pass |
| Content paths set the record time | R1_D100 | 8.44% [7.03%, 9.66%] | 1.04% | ×8.12 | 12.71% [10.50%, 14.57%] | 1.04% | ×12.20 | +4.26 [+2.68, +6.16] | 72.0% | 0.783% | fail |
| Content paths set the record time | R100_D100 | 11.13% [9.24%, 12.88%] | 4.55% | ×2.45 | 13.57% [11.54%, 15.51%] | 4.55% | ×2.98 | +2.44 [+1.80, +3.20] | 23.6% | 0.000% | pass |
| Content paths set the record time | R300_D100 | 7.27% [6.24%, 8.46%] | 2.27% | ×3.20 | 8.33% [7.34%, 9.31%] | 2.27% | ×3.67 | +1.06 [+0.37, +1.70] | 28.9% | 0.000% | pass |
| F content path sets the record time | R1_D100 | 4.86% [3.46%, 6.38%] | 1.01% | ×4.81 | 16.22% [14.90%, 17.44%] | 1.04% | ×15.55 | +11.36 [+9.75, +13.23] | 44.8% | 0.000% | pass |
| F content path sets the record time | R100_D100 | 7.36% [6.28%, 8.38%] | 3.12% | ×2.35 | 14.14% [13.17%, 15.44%] | 3.12% | ×4.52 | +6.78 [+6.10, +7.44] | 47.1% | 0.108% | fail |
| F content path sets the record time | R300_D100 | 3.89% [3.46%, 4.26%] | 1.56% | ×2.49 | 7.89% [7.15%, 8.81%] | 1.56% | ×5.05 | +4.00 [+3.41, +4.68] | 28.7% | 0.000% | pass |

| Configuration | Cell | Packet type | Pooled observer submission hit [95% CI] | Told the type [95% CI] | Random rate, pooled | Random rate, told the type |
|---|---|---|---|---|---|---|
| Main run | R1_D100 | credential | 0.35% [0.00%, 0.87%] | 0.61% [0.51%, 0.78%] | 0.17% | 0.18% |
| Main run | R1_D100 | F content | 0.43% [0.17%, 0.70%] | 0.17% [0.00%, 0.35%] | 0.17% | 0.18% |
| Main run | R1_D100 | I content | 0.43% [0.17%, 0.71%] | 0.35% [0.09%, 0.70%] | 0.17% | 0.18% |
| Main run | R100_D100 | credential | 0.16% [0.05%, 0.27%] | 0.11% [0.00%, 0.22%] | 0.09% | 0.09% |
| Main run | R100_D100 | F content | 0.16% [0.05%, 0.27%] | 0.32% [0.11%, 0.56%] | 0.09% | 0.09% |
| Main run | R100_D100 | I content | 0.11% [0.00%, 0.22%] | 0.32% [0.16%, 0.48%] | 0.09% | 0.09% |
| Main run | R300_D100 | credential | 0.13% [0.07%, 0.18%] | 0.05% [0.02%, 0.09%] | 0.04% | 0.04% |
| Main run | R300_D100 | F content | 0.11% [0.04%, 0.18%] | 0.04% [0.00%, 0.07%] | 0.04% | 0.04% |
| Main run | R300_D100 | I content | 0.09% [0.04%, 0.14%] | 0.16% [0.07%, 0.29%] | 0.04% | 0.04% |
| Every hold off | R1_D100 | credential | 0.26% [0.00%, 0.62%] | 0.35% [0.09%, 0.69%] | 0.18% | 0.18% |
| Every hold off | R1_D100 | F content | 0.35% [0.17%, 0.53%] | 0.69% [0.51%, 0.88%] | 0.18% | 0.18% |
| Every hold off | R1_D100 | I content | 0.43% [0.17%, 0.69%] | 0.00% [0.00%, 0.00%] | 0.18% | 0.18% |
| Every hold off | R100_D100 | credential | 0.00% [0.00%, 0.00%] | 0.06% [0.00%, 0.18%] | 0.09% | 0.09% |
| Every hold off | R100_D100 | F content | 0.06% [0.00%, 0.18%] | 0.06% [0.00%, 0.17%] | 0.09% | 0.09% |
| Every hold off | R100_D100 | I content | 0.06% [0.00%, 0.18%] | 0.00% [0.00%, 0.00%] | 0.09% | 0.09% |
| Every hold off | R300_D100 | credential | 0.10% [0.02%, 0.17%] | 0.14% [0.04%, 0.23%] | 0.05% | 0.05% |
| Every hold off | R300_D100 | F content | 0.02% [0.00%, 0.06%] | 0.12% [0.04%, 0.19%] | 0.05% | 0.05% |
| Every hold off | R300_D100 | I content | 0.14% [0.08%, 0.19%] | 0.00% [0.00%, 0.00%] | 0.05% | 0.05% |
| Credential path sets the record time | R1_D100 | credential | 1.24% [0.82%, 1.86%] | 0.71% [0.35%, 1.16%] | 0.15% | 0.16% |
| Credential path sets the record time | R1_D100 | F content | 0.71% [0.27%, 1.20%] | 0.53% [0.00%, 1.09%] | 0.15% | 0.16% |
| Credential path sets the record time | R1_D100 | I content | 0.27% [0.09%, 0.45%] | 1.16% [0.54%, 1.83%] | 0.15% | 0.16% |
| Credential path sets the record time | R100_D100 | credential | 0.58% [0.31%, 0.88%] | 0.31% [0.11%, 0.55%] | 0.08% | 0.08% |
| Credential path sets the record time | R100_D100 | F content | 0.31% [0.16%, 0.47%] | 0.21% [0.11%, 0.31%] | 0.08% | 0.08% |
| Credential path sets the record time | R100_D100 | I content | 0.10% [0.00%, 0.22%] | 0.63% [0.21%, 1.06%] | 0.08% | 0.08% |
| Credential path sets the record time | R300_D100 | credential | 0.20% [0.14%, 0.25%] | 0.02% [0.00%, 0.05%] | 0.04% | 0.04% |
| Credential path sets the record time | R300_D100 | F content | 0.07% [0.03%, 0.11%] | 0.20% [0.13%, 0.26%] | 0.04% | 0.04% |
| Credential path sets the record time | R300_D100 | I content | 0.20% [0.11%, 0.29%] | 0.09% [0.02%, 0.16%] | 0.04% | 0.04% |
| Content paths set the record time | R1_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.16% | 0.16% |
| Content paths set the record time | R1_D100 | F content | 3.74% [3.05%, 4.47%] | 6.44% [5.07%, 7.75%] | 0.16% | 0.16% |
| Content paths set the record time | R1_D100 | I content | 3.31% [2.36%, 4.28%] | 4.96% [3.92%, 6.21%] | 0.16% | 0.16% |
| Content paths set the record time | R100_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.08% | 0.08% |
| Content paths set the record time | R100_D100 | F content | 1.83% [1.32%, 2.36%] | 3.05% [2.26%, 3.94%] | 0.08% | 0.08% |
| Content paths set the record time | R100_D100 | I content | 2.74% [1.82%, 3.68%] | 3.15% [2.80%, 3.44%] | 0.08% | 0.08% |
| Content paths set the record time | R300_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.04% | 0.04% |
| Content paths set the record time | R300_D100 | F content | 1.01% [0.81%, 1.26%] | 1.92% [1.67%, 2.16%] | 0.04% | 0.04% |
| Content paths set the record time | R300_D100 | I content | 1.23% [1.04%, 1.44%] | 1.05% [0.88%, 1.20%] | 0.04% | 0.04% |
| F content path sets the record time | R1_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.11% | 0.16% |
| F content path sets the record time | R1_D100 | F content | 8.07% [7.10%, 8.97%] | 14.40% [13.57%, 15.27%] | 0.11% | 0.16% |
| F content path sets the record time | R1_D100 | I content | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.11% | 0.16% |
| F content path sets the record time | R100_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.06% | 0.08% |
| F content path sets the record time | R100_D100 | F content | 3.95% [3.01%, 4.92%] | 7.18% [6.13%, 8.19%] | 0.06% | 0.08% |
| F content path sets the record time | R100_D100 | I content | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.06% | 0.08% |
| F content path sets the record time | R300_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.03% | 0.04% |
| F content path sets the record time | R300_D100 | F content | 2.08% [1.78%, 2.37%] | 4.02% [3.72%, 4.32%] | 0.03% | 0.04% |
| F content path sets the record time | R300_D100 | I content | 0.02% [0.00%, 0.05%] | 0.00% [0.00%, 0.00%] | 0.03% | 0.04% |

## Label shuffle

| Configuration | Cell | Vantage | Shuffled accuracy [95% CI] | Chance | Pass |
|---|---|---|---|---|---|
| Main run | R1_D100 | Passive observer | 0.69% [0.17%, 1.24%] | 1.01% | pass |
| Main run | R1_D100 | First hop | 0.70% [0.26%, 1.21%] | 1.01% | pass |
| Main run | R1_D100 | Credential processor | 0.69% [0.17%, 1.24%] | 1.01% | pass |
| Main run | R1_D100 | Validator | 0.69% [0.34%, 1.06%] | 0.98% | pass |
| Main run | R1_D100 | Gatekeeper | 0.69% [0.28%, 1.18%] | 1.01% | pass |
| Main run | R1_D100 | Content server | 1.00% [0.48%, 1.54%] | 1.01% | pass |
| Main run | R1_D100 | Combined | 0.73% [0.29%, 1.21%] | 1.01% | pass |
| Main run | R100_D100 | Passive observer | 0.42% [0.22%, 0.59%] | 0.49% | pass |
| Main run | R100_D100 | First hop | 0.43% [0.26%, 0.60%] | 0.49% | pass |
| Main run | R100_D100 | Credential processor | 0.42% [0.22%, 0.59%] | 0.49% | pass |
| Main run | R100_D100 | Validator | 0.63% [0.35%, 0.96%] | 0.49% | pass |
| Main run | R100_D100 | Gatekeeper | 0.44% [0.22%, 0.63%] | 0.49% | pass |
| Main run | R100_D100 | Content server | 0.45% [0.23%, 0.70%] | 0.49% | pass |
| Main run | R100_D100 | Combined | 0.44% [0.24%, 0.61%] | 0.49% | pass |
| Main run | R300_D100 | Passive observer | 0.25% [0.13%, 0.38%] | 0.25% | pass |
| Main run | R300_D100 | First hop | 0.24% [0.13%, 0.35%] | 0.25% | pass |
| Main run | R300_D100 | Credential processor | 0.25% [0.13%, 0.38%] | 0.25% | pass |
| Main run | R300_D100 | Validator | 0.23% [0.11%, 0.34%] | 0.25% | pass |
| Main run | R300_D100 | Gatekeeper | 0.22% [0.13%, 0.32%] | 0.25% | pass |
| Main run | R300_D100 | Content server | 0.25% [0.19%, 0.30%] | 0.24% | pass |
| Main run | R300_D100 | Combined | 0.24% [0.13%, 0.35%] | 0.25% | pass |
| Every hold off | R1_D100 | Passive observer | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | First hop | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | Credential processor | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | Validator | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | Gatekeeper | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R1_D100 | Content server | 0.00% [0.00%, 0.00%] | 0.03% | fail |
| Every hold off | R1_D100 | Combined | 0.00% [0.00%, 0.00%] | 0.02% | fail |
| Every hold off | R100_D100 | Passive observer | 0.17% [0.06%, 0.29%] | 0.07% | pass |
| Every hold off | R100_D100 | First hop | 0.17% [0.06%, 0.28%] | 0.07% | pass |
| Every hold off | R100_D100 | Credential processor | 0.17% [0.06%, 0.29%] | 0.07% | pass |
| Every hold off | R100_D100 | Validator | 0.17% [0.06%, 0.29%] | 0.07% | pass |
| Every hold off | R100_D100 | Gatekeeper | 0.13% [0.06%, 0.20%] | 0.07% | pass |
| Every hold off | R100_D100 | Content server | 0.09% [0.00%, 0.20%] | 0.07% | pass |
| Every hold off | R100_D100 | Combined | 0.16% [0.05%, 0.26%] | 0.07% | pass |
| Every hold off | R300_D100 | Passive observer | 0.02% [0.00%, 0.06%] | 0.04% | pass |
| Every hold off | R300_D100 | First hop | 0.02% [0.00%, 0.06%] | 0.04% | pass |
| Every hold off | R300_D100 | Credential processor | 0.02% [0.00%, 0.06%] | 0.04% | pass |
| Every hold off | R300_D100 | Validator | 0.02% [0.00%, 0.06%] | 0.04% | pass |
| Every hold off | R300_D100 | Gatekeeper | 0.03% [0.01%, 0.05%] | 0.04% | pass |
| Every hold off | R300_D100 | Content server | 0.05% [0.00%, 0.11%] | 0.04% | pass |
| Every hold off | R300_D100 | Combined | 0.02% [0.00%, 0.06%] | 0.04% | pass |
| Credential path sets the record time | R1_D100 | Passive observer | 1.33% [0.77%, 2.01%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | First hop | 1.36% [0.69%, 2.14%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Credential processor | 1.38% [0.69%, 2.21%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Validator | 0.89% [0.26%, 1.53%] | 1.03% | pass |
| Credential path sets the record time | R1_D100 | Gatekeeper | 1.39% [0.77%, 2.18%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Content server | 1.20% [0.67%, 1.86%] | 1.00% | pass |
| Credential path sets the record time | R1_D100 | Combined | 1.35% [0.74%, 2.03%] | 1.00% | pass |
| Credential path sets the record time | R100_D100 | Passive observer | 0.52% [0.26%, 0.79%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | First hop | 0.51% [0.26%, 0.77%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | Credential processor | 0.52% [0.26%, 0.78%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | Validator | 0.26% [0.05%, 0.49%] | 0.47% | pass |
| Credential path sets the record time | R100_D100 | Gatekeeper | 0.45% [0.22%, 0.68%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | Content server | 0.60% [0.31%, 0.96%] | 0.48% | pass |
| Credential path sets the record time | R100_D100 | Combined | 0.51% [0.28%, 0.73%] | 0.48% | pass |
| Credential path sets the record time | R300_D100 | Passive observer | 0.23% [0.11%, 0.37%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | First hop | 0.23% [0.10%, 0.36%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | Credential processor | 0.22% [0.11%, 0.35%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | Validator | 0.20% [0.05%, 0.36%] | 0.25% | pass |
| Credential path sets the record time | R300_D100 | Gatekeeper | 0.20% [0.08%, 0.31%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | Content server | 0.24% [0.17%, 0.31%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | Combined | 0.23% [0.12%, 0.34%] | 0.24% | pass |
| Content paths set the record time | R1_D100 | Passive observer | 1.04% [0.53%, 1.48%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | First hop | 1.03% [0.52%, 1.47%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Credential processor | 1.03% [0.52%, 1.50%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Validator | 0.87% [0.18%, 1.57%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Gatekeeper | 1.04% [0.44%, 1.60%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Content server | 0.91% [0.47%, 1.36%] | 0.98% | pass |
| Content paths set the record time | R1_D100 | Combined | 1.01% [0.51%, 1.47%] | 0.98% | pass |
| Content paths set the record time | R100_D100 | Passive observer | 5.28% [3.84%, 6.85%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | First hop | 5.21% [3.96%, 6.61%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Credential processor | 5.24% [3.92%, 6.71%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Validator | 4.62% [3.92%, 5.38%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Gatekeeper | 5.13% [3.82%, 6.54%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Content server | 5.74% [4.60%, 7.10%] | 4.55% | fail |
| Content paths set the record time | R100_D100 | Combined | 5.28% [4.10%, 6.65%] | 4.55% | pass |
| Content paths set the record time | R300_D100 | Passive observer | 2.55% [2.25%, 2.91%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | First hop | 2.52% [2.22%, 2.83%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Credential processor | 2.55% [2.22%, 2.89%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Validator | 2.61% [1.88%, 3.31%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Gatekeeper | 2.48% [2.24%, 2.75%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Content server | 2.55% [2.25%, 2.76%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Combined | 2.50% [2.25%, 2.78%] | 2.27% | pass |
| F content path sets the record time | R1_D100 | Passive observer | 0.69% [0.26%, 1.11%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | First hop | 0.69% [0.25%, 1.14%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Credential processor | 0.67% [0.24%, 1.12%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Validator | 0.95% [0.44%, 1.55%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Gatekeeper | 0.75% [0.35%, 1.13%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Content server | 0.74% [0.31%, 1.30%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Combined | 0.70% [0.26%, 1.12%] | 0.99% | pass |
| F content path sets the record time | R100_D100 | Passive observer | 3.30% [3.03%, 3.57%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | First hop | 3.32% [3.08%, 3.54%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Credential processor | 3.32% [3.08%, 3.55%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Validator | 2.87% [2.47%, 3.22%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Gatekeeper | 3.38% [3.21%, 3.56%] | 3.12% | fail |
| F content path sets the record time | R100_D100 | Content server | 3.09% [2.56%, 3.84%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Combined | 3.30% [3.11%, 3.48%] | 3.12% | pass |
| F content path sets the record time | R300_D100 | Passive observer | 1.72% [1.61%, 1.88%] | 1.56% | fail |
| F content path sets the record time | R300_D100 | First hop | 1.71% [1.59%, 1.90%] | 1.56% | fail |
| F content path sets the record time | R300_D100 | Credential processor | 1.73% [1.60%, 1.91%] | 1.56% | fail |
| F content path sets the record time | R300_D100 | Validator | 1.74% [1.39%, 2.10%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | Gatekeeper | 1.61% [1.51%, 1.72%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | Content server | 1.77% [1.53%, 2.06%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | Combined | 1.70% [1.58%, 1.89%] | 1.56% | fail |

### Shuffle test (observer)

| Cell | Shuffle mismatches | Feasible-count mismatches | Exact expected accuracy | Exact expected chance | Mean accuracy over permutations (sd) | Mean chance over permutations | Interval coverage | Scored accuracy | Scored percentile |
|---|---|---|---|---|---|---|---|---|---|
| R1_D100 | 0 | 0 | 0.990% | 0.990% | 1.006% (0.358%) | 0.992% | 85.0% | 1.042% | 51.0% |
| R100_D100 | 0 | 0 | 0.486% | 0.486% | 0.501% (0.177%) | 0.485% | 90.0% | 0.423% | 34.0% |
| R300_D100 | 0 | 0 | 0.243% | 0.243% | 0.252% (0.073%) | 0.243% | 83.0% | 0.179% | 14.5% |

## Controls

### Every hold off

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | unstable | 0.55% | | | 1,155 | | | unstable (19 runs needed) |
| First hop, credential | 1.39% [0.85%, 2.04%] | 0.55% | ×2.51 [1.55, 3.71] | +0.00 [+0.00, +0.00] | 23,100 | 1.6% | 0.000% | pass |
| Combined | 2.42% [1.90%, 3.04%] | 0.75% | ×3.23 [2.53, 4.04] | +1.04 [+0.70, +1.58] | 23,100 | 39.2% | 0.342% | fail |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.84% | 1.35% [0.79%, 2.00%] | 0.55% | ×2.46 | +0.00 [+0.00, +0.00] | 11,513 | 3.2% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.13% | 1.53% [1.06%, 2.08%] | 0.55% | ×2.78 | +0.01 [-0.15, +0.18] | 6,728 | 5.4% | 0.000% | pass |
| destination only | yes | 11.78% | 8.27% [5.60%, 11.74%] | 1.88% | ×4.39 | +6.95 [+4.44, +10.59] | 2,721 | 84.1% | 2.315% | fail |
| credential first relay + content destination | yes | 0.56% | unstable | 3.47% | | | 130 | | | unstable (28 runs needed) |
| content first relay + content destination | yes | 0.48% | unstable | 2.36% | | | 112 | | | unstable (25 runs needed) |
| content first relay + credential destination | yes | 0.58% | unstable | 0.55% | | | 133 | | | unstable (inf runs needed) |
| second relay + destination | yes | 1.42% | unstable | 1.68% | | | 328 | | | unstable (9 runs needed) |
| three or more roles, with a destination | yes | 0.18% | unstable | 1.69% | | | 41 | | | unstable (150 runs needed) |
| second relay + first relay | no | 1.13% | unstable | 0.55% | | | 260 | | | unstable (100 runs needed) |
| second relay + second relay | no | 0.49% | unstable | 0.55% | | | 113 | | | unstable (inf runs needed) |
| gatekeeper + first relay | no | 2.06% | unstable | 0.55% | | | 477 | | | unstable (50 runs needed) |
| gatekeeper + second relay | no | 1.96% | unstable | 0.55% | | | 453 | | | unstable (43 runs needed) |
| three or more roles, no destination | no | 0.39% | unstable | 0.55% | | | 91 | | | unstable (300 runs needed) |
| every record the node can select |  | 15.00% | 8.20% [5.65%, 11.71%] | 1.89% | ×4.35 | +6.81 [+4.26, +10.50] | 3,465 | 79.2% | 2.280% | fail |
| first relay held |  | 4.81% | unstable | 1.08% | | | 1,112 | | | unstable (10 runs needed) |
| no first relay held |  | 95.19% | 2.40% [1.89%, 3.03%] | 0.73% | ×3.27 | +1.00 [+0.65, +1.54] | 21,988 | 39.6% | 0.314% | fail |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.00 [+0.00, +0.00] | 1,155 |
| D or G | +0.00 [+0.00, +0.00] | 2,310 |

#### R100_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | unstable | 0.27% | | | 1,763 | | | unstable (38 runs needed) |
| First hop, credential | 0.45% [0.12%, 0.83%] | 0.27% | ×1.65 [0.43, 3.03] | +0.00 [+0.00, +0.00] | 35,260 | 1.1% | 0.000% | pass |
| Combined | 1.19% [0.93%, 1.50%] | 0.35% | ×3.38 [2.66, 4.26] | +0.73 [+0.64, +0.84] | 35,260 | 25.2% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.54% | 0.44% [0.13%, 0.79%] | 0.27% | ×1.61 | +0.00 [+0.00, +0.00] | 17,469 | 2.1% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.49% | 0.58% [0.22%, 0.97%] | 0.27% | ×2.10 | +0.09 [-0.02, +0.24] | 10,397 | 6.7% | 0.000% | pass |
| destination only | yes | 11.95% | 5.15% [4.75%, 5.58%] | 0.79% | ×6.53 | +4.70 [+4.28, +5.23] | 4,213 | 50.8% | 0.071% | fail |
| credential first relay + content destination | yes | 0.46% | unstable | 1.05% | | | 161 | | | unstable (16 runs needed) |
| content first relay + content destination | yes | 0.58% | unstable | 1.04% | | | 203 | | | unstable (22 runs needed) |
| content first relay + credential destination | yes | 0.46% | unstable | 0.27% | | | 163 | | | unstable (150 runs needed) |
| second relay + destination | yes | 1.44% | unstable | 0.78% | | | 507 | | | unstable (20 runs needed) |
| three or more roles, with a destination | yes | 0.12% | unstable | 0.77% | | | 42 | | | unstable (150 runs needed) |
| second relay + first relay | no | 1.15% | unstable | 0.27% | | | 405 | | | unstable (150 runs needed) |
| second relay + second relay | no | 0.54% | unstable | 0.27% | | | 189 | | | unstable (300 runs needed) |
| gatekeeper + first relay | no | 2.01% | unstable | 0.27% | | | 707 | | | unstable (43 runs needed) |
| gatekeeper + second relay | no | 1.89% | unstable | 0.27% | | | 667 | | | unstable (100 runs needed) |
| three or more roles, no destination | no | 0.39% | unstable | 0.27% | | | 137 | | | unstable (inf runs needed) |
| every record the node can select |  | 15.00% | 5.09% [4.77%, 5.42%] | 0.79% | ×6.45 | +4.63 [+4.17, +5.18] | 5,289 | 51.2% | 0.095% | fail |
| first relay held |  | 4.65% | unstable | 0.44% | | | 1,639 | | | unstable (7 runs needed) |
| no first relay held |  | 95.35% | 1.12% [0.84%, 1.43%] | 0.35% | ×3.21 | +0.67 [+0.60, +0.73] | 33,621 | 23.9% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.00 [+0.00, +0.00] | 1,763 |
| D or G | +0.00 [+0.00, +0.00] | 3,526 |

#### R300_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | unstable | 0.14% | | | 5,180 | | | unstable (15 runs needed) |
| First hop, credential | 0.39% [0.24%, 0.53%] | 0.14% | ×2.82 [1.79, 3.87] | +0.00 [+0.00, +0.00] | 103,600 | 0.4% | 0.000% | pass |
| Combined | 0.68% [0.53%, 0.84%] | 0.17% | ×3.91 [3.03, 4.81] | +0.30 [+0.22, +0.38] | 103,600 | 12.4% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.66% | 0.39% [0.24%, 0.54%] | 0.14% | ×2.85 | +0.00 [+0.00, +0.00] | 51,444 | 0.7% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.30% | 0.42% [0.27%, 0.58%] | 0.14% | ×3.05 | +0.04 [-0.02, +0.11] | 30,359 | 1.2% | 0.000% | pass |
| destination only | yes | 11.94% | 2.21% [1.62%, 2.83%] | 0.39% | ×5.69 | +1.86 [+1.24, +2.47] | 12,374 | 19.0% | 0.000% | pass |
| credential first relay + content destination | yes | 0.47% | unstable | 0.52% | | | 487 | | | unstable (14 runs needed) |
| content first relay + content destination | yes | 0.51% | unstable | 0.52% | | | 529 | | | unstable (19 runs needed) |
| content first relay + credential destination | yes | 0.51% | unstable | 0.14% | | | 531 | | | unstable (150 runs needed) |
| second relay + destination | yes | 1.44% | unstable | 0.39% | | | 1,489 | | | unstable (7 runs needed) |
| three or more roles, with a destination | yes | 0.13% | unstable | 0.41% | | | 130 | | | unstable (300 runs needed) |
| second relay + first relay | no | 1.15% | unstable | 0.14% | | | 1,191 | | | unstable (inf runs needed) |
| second relay + second relay | no | 0.47% | unstable | 0.14% | | | 491 | | | unstable (inf runs needed) |
| gatekeeper + first relay | no | 2.12% | unstable | 0.14% | | | 2,199 | | | unstable (28 runs needed) |
| gatekeeper + second relay | no | 1.87% | unstable | 0.14% | | | 1,936 | | | unstable (75 runs needed) |
| three or more roles, no destination | no | 0.42% | unstable | 0.14% | | | 440 | | | unstable (300 runs needed) |
| every record the node can select |  | 15.00% | 2.34% [1.74%, 2.97%] | 0.39% | ×6.02 | +1.96 [+1.34, +2.55] | 15,540 | 17.6% | 0.000% | pass |
| first relay held |  | 4.77% | 1.05% [0.74%, 1.35%] | 0.22% | ×4.90 | +0.65 [+0.35, +0.95] | 4,937 | 24.2% | 0.000% | pass |
| no first relay held |  | 95.23% | 0.66% [0.51%, 0.82%] | 0.17% | ×3.85 | +0.28 [+0.21, +0.35] | 98,663 | 12.3% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.00 [+0.00, +0.00] | 5,180 |
| D or G | +0.00 [+0.00, +0.00] | 10,360 |

### Credential path sets the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 95.4% |
| R100_D100 | 96.1% |
| R300_D100 | 95.9% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 4.44% [2.98%, 5.92%] | 1.10% | ×4.03 [2.70, 5.36] | reference | 1,125 | 47.7% | 0.000% | pass |
| First hop, credential | 4.32% [2.90%, 5.86%] | 1.10% | ×3.91 [2.63, 5.31] | -0.13 [-0.22, -0.03] | 22,500 | 23.3% | 0.000% | pass |
| Combined | 4.50% [3.17%, 5.83%] | 1.13% | ×3.99 [2.81, 5.17] | +0.05 [-0.13, +0.25] | 22,500 | 11.8% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.92% | 4.26% [2.83%, 5.65%] | 1.10% | ×3.86 | -0.18 [-0.30, -0.05] | 11,233 | 28.0% | 0.000% | pass |
| one relay or gatekeeper role | no | 28.90% | 4.29% [3.07%, 5.51%] | 1.10% | ×3.89 | -0.15 [-0.53, +0.18] | 6,502 | 22.5% | 0.000% | pass |
| destination only | yes | 11.78% | 6.11% [4.80%, 7.29%] | 1.27% | ×4.83 | +1.58 [+0.80, +2.36] | 2,650 | 29.0% | 0.000% | pass |
| credential first relay + content destination | yes | 0.47% | unstable | 1.35% | | | 106 | | | unstable (50 runs needed) |
| content first relay + content destination | yes | 0.63% | unstable | 1.35% | | | 142 | | | unstable (50 runs needed) |
| content first relay + credential destination | yes | 0.55% | unstable | 1.11% | | | 124 | | | unstable (43 runs needed) |
| second relay + destination | yes | 1.44% | unstable | 1.27% | | | 323 | | | unstable (28 runs needed) |
| three or more roles, with a destination | yes | 0.13% | unstable | 1.28% | | | 30 | | | unstable (inf runs needed) |
| second relay + first relay | no | 1.16% | unstable | 1.10% | | | 262 | | | unstable (20 runs needed) |
| second relay + second relay | no | 0.49% | unstable | 1.11% | | | 111 | | | unstable (60 runs needed) |
| gatekeeper + first relay | no | 2.13% | unstable | 1.10% | | | 479 | | | unstable (20 runs needed) |
| gatekeeper + second relay | no | 2.01% | unstable | 1.10% | | | 453 | | | unstable (15 runs needed) |
| three or more roles, no destination | no | 0.38% | unstable | 1.11% | | | 85 | | | unstable (50 runs needed) |
| every record the node can select |  | 15.00% | 5.69% [4.25%, 7.06%] | 1.27% | ×4.49 | +1.24 [+0.72, +1.76] | 3,375 | 26.6% | 0.000% | pass |
| first relay held |  | 4.95% | unstable | 1.16% | | | 1,113 | | | unstable (7 runs needed) |
| no first relay held |  | 95.05% | 4.50% [3.18%, 5.83%] | 1.13% | ×4.00 | +0.07 [-0.12, +0.28] | 21,387 | 12.4% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.18 [-0.36, +0.00] | 1,125 |
| D or G | -0.13 [-0.49, +0.18] | 2,250 |

#### R100_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 3.03% [2.00%, 4.00%] | 0.54% | ×5.57 [3.68, 7.34] | reference | 1,913 | 31.4% | 0.000% | pass |
| First hop, credential | 3.04% [2.04%, 4.05%] | 0.54% | ×5.59 [3.76, 7.44] | +0.01 [-0.07, +0.11] | 38,260 | 13.9% | 0.000% | pass |
| Combined | 3.11% [2.15%, 4.05%] | 0.56% | ×5.59 [3.86, 7.28] | +0.08 [-0.03, +0.20] | 38,260 | 8.5% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.60% | 3.07% [2.01%, 4.03%] | 0.54% | ×5.63 | +0.04 [-0.04, +0.12] | 18,976 | 16.3% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.61% | 3.00% [1.90%, 4.20%] | 0.54% | ×5.51 | +0.01 [-0.19, +0.17] | 11,328 | 14.4% | 0.000% | pass |
| destination only | yes | 11.82% | 3.69% [2.74%, 4.66%] | 0.63% | ×5.89 | +0.49 [-0.18, +0.96] | 4,523 | 17.9% | 0.000% | pass |
| credential first relay + content destination | yes | 0.49% | unstable | 0.67% | | | 186 | | | unstable (60 runs needed) |
| content first relay + content destination | yes | 0.49% | unstable | 0.67% | | | 186 | | | unstable (50 runs needed) |
| content first relay + credential destination | yes | 0.50% | unstable | 0.54% | | | 192 | | | unstable (100 runs needed) |
| second relay + destination | yes | 1.53% | unstable | 0.62% | | | 584 | | | unstable (15 runs needed) |
| three or more roles, with a destination | yes | 0.18% | unstable | 0.61% | | | 68 | | | unstable (300 runs needed) |
| second relay + first relay | no | 1.15% | unstable | 0.54% | | | 441 | | | unstable (19 runs needed) |
| second relay + second relay | no | 0.49% | unstable | 0.54% | | | 187 | | | unstable (150 runs needed) |
| gatekeeper + first relay | no | 2.02% | unstable | 0.54% | | | 771 | | | unstable (17 runs needed) |
| gatekeeper + second relay | no | 1.70% | unstable | 0.54% | | | 651 | | | unstable (14 runs needed) |
| three or more roles, no destination | no | 0.44% | unstable | 0.54% | | | 167 | | | unstable (38 runs needed) |
| every record the node can select |  | 15.00% | 3.52% [2.85%, 4.21%] | 0.63% | ×5.62 | +0.49 [-0.02, +0.95] | 5,739 | 16.7% | 0.000% | pass |
| first relay held |  | 4.64% | unstable | 0.57% | | | 1,776 | | | unstable (7 runs needed) |
| no first relay held |  | 95.36% | 3.13% [2.13%, 4.15%] | 0.56% | ×5.64 | +0.08 [-0.02, +0.19] | 36,484 | 8.6% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.16 [-0.48, +0.00] | 1,913 |
| D or G | +0.05 [-0.10, +0.24] | 3,826 |

#### R300_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 1.14% [0.90%, 1.35%] | 0.27% | ×4.17 [3.30, 4.96] | reference | 5,625 | 14.6% | 0.000% | pass |
| First hop, credential | 1.15% [0.92%, 1.37%] | 0.27% | ×4.20 [3.35, 5.02] | +0.01 [-0.01, +0.02] | 112,500 | 6.8% | 0.000% | pass |
| Combined | 1.22% [1.02%, 1.42%] | 0.28% | ×4.37 [3.67, 5.08] | +0.08 [+0.02, +0.14] | 112,500 | 3.9% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.66% | 1.14% [0.92%, 1.36%] | 0.27% | ×4.18 | +0.00 [-0.02, +0.02] | 55,867 | 8.0% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.34% | 1.18% [0.98%, 1.40%] | 0.27% | ×4.33 | +0.04 [-0.03, +0.13] | 33,004 | 6.6% | 0.000% | pass |
| destination only | yes | 11.90% | 1.49% [1.23%, 1.72%] | 0.31% | ×4.75 | +0.39 [+0.18, +0.58] | 13,382 | 7.4% | 0.000% | pass |
| credential first relay + content destination | yes | 0.49% | unstable | 0.33% | | | 551 | | | unstable (38 runs needed) |
| content first relay + content destination | yes | 0.49% | unstable | 0.33% | | | 549 | | | unstable (24 runs needed) |
| content first relay + credential destination | yes | 0.53% | unstable | 0.27% | | | 595 | | | unstable (34 runs needed) |
| second relay + destination | yes | 1.46% | unstable | 0.31% | | | 1,638 | | | unstable (14 runs needed) |
| three or more roles, with a destination | yes | 0.14% | unstable | 0.32% | | | 160 | | | unstable (50 runs needed) |
| second relay + first relay | no | 1.07% | unstable | 0.27% | | | 1,208 | | | unstable (34 runs needed) |
| second relay + second relay | no | 0.50% | unstable | 0.27% | | | 562 | | | unstable (38 runs needed) |
| gatekeeper + first relay | no | 2.09% | unstable | 0.27% | | | 2,355 | | | unstable (10 runs needed) |
| gatekeeper + second relay | no | 1.94% | unstable | 0.27% | | | 2,180 | | | unstable (9 runs needed) |
| three or more roles, no destination | no | 0.40% | unstable | 0.27% | | | 449 | | | unstable (300 runs needed) |
| every record the node can select |  | 15.00% | 1.53% [1.29%, 1.76%] | 0.31% | ×4.88 | +0.39 [+0.16, +0.59] | 16,875 | 6.7% | 0.000% | pass |
| first relay held |  | 4.67% | 1.31% [0.97%, 1.60%] | 0.29% | ×4.60 | +0.15 [-0.11, +0.34] | 5,258 | 15.4% | 0.000% | pass |
| no first relay held |  | 95.33% | 1.21% [1.00%, 1.41%] | 0.28% | ×4.35 | +0.08 [+0.02, +0.13] | 107,242 | 3.4% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.04 [+0.00, +0.07] | 5,625 |
| D or G | +0.07 [+0.02, +0.13] | 11,250 |

### Content paths set the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 98.0% |
| R100_D100 | 98.3% |
| R300_D100 | 98.0% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 8.44% [7.06%, 9.69%] | 1.04% | ×8.12 [6.79, 9.32] | reference | 1,149 | 64.6% | 0.000% | fail |
| First hop, credential | 8.55% [7.22%, 9.76%] | 1.04% | ×8.22 [6.94, 9.38] | +0.10 [+0.00, +0.20] | 22,980 | 42.0% | 0.000% | pass |
| Combined | 9.32% [8.12%, 10.47%] | 1.04% | ×8.96 [7.80, 10.07] | +0.87 [+0.70, +1.05] | 22,980 | 46.4% | 0.431% | fail |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.92% | 8.50% [7.20%, 9.68%] | 1.04% | ×8.17 | +0.07 [-0.07, +0.21] | 11,471 | 43.9% | 0.218% | fail |
| one relay or gatekeeper role | no | 28.92% | 8.77% [7.43%, 9.95%] | 1.04% | ×8.44 | +0.26 [+0.10, +0.38] | 6,646 | 46.9% | 0.000% | pass |
| destination only | yes | 11.77% | 12.83% [11.55%, 14.20%] | 1.04% | ×12.34 | +4.36 [+3.66, +4.84] | 2,704 | 66.0% | 0.925% | fail |
| credential first relay + content destination | yes | 0.48% | unstable | 1.04% | | | 110 | | | unstable (15 runs needed) |
| content first relay + content destination | yes | 0.63% | unstable | 1.04% | | | 145 | | | unstable (11 runs needed) |
| content first relay + credential destination | yes | 0.54% | unstable | 1.04% | | | 125 | | | unstable (28 runs needed) |
| second relay + destination | yes | 1.44% | unstable | 1.04% | | | 331 | | | unstable (7 runs needed) |
| three or more roles, with a destination | yes | 0.14% | unstable | 1.04% | | | 32 | | | unstable (38 runs needed) |
| second relay + first relay | no | 1.17% | unstable | 1.04% | | | 269 | | | unstable (11 runs needed) |
| second relay + second relay | no | 0.50% | unstable | 1.04% | | | 115 | | | unstable (43 runs needed) |
| gatekeeper + first relay | no | 2.11% | unstable | 1.04% | | | 484 | | | unstable (8 runs needed) |
| gatekeeper + second relay | no | 2.01% | unstable | 1.04% | | | 463 | | | unstable (9 runs needed) |
| three or more roles, no destination | no | 0.37% | unstable | 1.04% | | | 85 | | | unstable (30 runs needed) |
| every record the node can select |  | 15.00% | 13.34% [11.96%, 14.77%] | 1.04% | ×12.83 | +4.90 [+4.28, +5.52] | 3,447 | 71.1% | 1.596% | fail |
| first relay held |  | 4.93% | 11.39% [9.25%, 13.82%] | 1.04% | ×10.94 | +2.47 [+1.44, +3.40] | 1,133 | 94.9% | 1.853% | fail |
| no first relay held |  | 95.07% | 9.21% [7.91%, 10.34%] | 1.04% | ×8.85 | +0.79 [+0.64, +0.97] | 21,847 | 44.7% | 0.298% | fail |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.26 [-0.44, -0.09] | 1,149 |
| D or G | +1.44 [+1.08, +1.80] | 2,298 |

#### R100_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 11.13% [9.16%, 12.69%] | 4.55% | ×2.45 [2.01, 2.79] | reference | 1,968 | 36.0% | 0.051% | pass |
| First hop, credential | 11.33% [9.51%, 12.92%] | 4.55% | ×2.49 [2.09, 2.84] | +0.20 [+0.10, +0.29] | 39,360 | 19.7% | 0.099% | pass |
| Combined | 11.58% [9.86%, 13.11%] | 4.55% | ×2.55 [2.17, 2.88] | +0.45 [+0.29, +0.64] | 39,360 | 22.9% | 0.023% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.56% | 11.29% [9.53%, 13.07%] | 4.55% | ×2.48 | +0.13 [+0.02, +0.24] | 19,507 | 20.5% | 0.108% | fail |
| one relay or gatekeeper role | no | 29.53% | 11.48% [9.85%, 12.97%] | 4.55% | ×2.52 | +0.45 [+0.15, +0.71] | 11,623 | 25.1% | 0.060% | pass |
| destination only | yes | 11.86% | 12.73% [11.51%, 13.98%] | 4.55% | ×2.80 | +1.65 [+0.89, +2.31] | 4,667 | 39.5% | 0.193% | fail |
| credential first relay + content destination | yes | 0.52% | unstable | 4.55% | | | 206 | | | unstable (11 runs needed) |
| content first relay + content destination | yes | 0.53% | unstable | 4.55% | | | 210 | | | unstable (11 runs needed) |
| content first relay + credential destination | yes | 0.52% | unstable | 4.55% | | | 206 | | | unstable (14 runs needed) |
| second relay + destination | yes | 1.44% | 13.93% [10.72%, 16.11%] | 4.55% | ×3.07 | +1.76 [+0.92, +2.50] | 567 | 70.0% | 0.176% | fail |
| three or more roles, with a destination | yes | 0.12% | unstable | 4.55% | | | 48 | | | unstable (34 runs needed) |
| second relay + first relay | no | 1.20% | unstable | 4.55% | | | 471 | | | unstable (7 runs needed) |
| second relay + second relay | no | 0.49% | unstable | 4.55% | | | 193 | | | unstable (20 runs needed) |
| gatekeeper + first relay | no | 1.97% | 10.94% [7.23%, 14.23%] | 4.55% | ×2.41 | +0.77 [+0.26, +1.39] | 777 | 32.4% | 0.000% | pass |
| gatekeeper + second relay | no | 1.87% | 13.47% [10.06%, 17.06%] | 4.55% | ×2.96 | -0.54 [-1.13, +0.00] | 735 | 75.0% | 0.408% | fail |
| three or more roles, no destination | no | 0.38% | unstable | 4.55% | | | 150 | | | unstable (20 runs needed) |
| every record the node can select |  | 15.00% | 12.91% [11.45%, 14.02%] | 4.55% | ×2.84 | +1.78 [+1.15, +2.27] | 5,904 | 46.6% | 0.220% | fail |
| first relay held |  | 4.75% | 11.28% [8.95%, 13.12%] | 4.55% | ×2.48 | +1.07 [+0.32, +1.86] | 1,870 | 37.6% | 0.000% | pass |
| no first relay held |  | 95.25% | 11.60% [9.95%, 13.11%] | 4.55% | ×2.55 | +0.42 [+0.25, +0.62] | 37,490 | 23.2% | 0.115% | fail |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.10 [-0.26, +0.10] | 1,968 |
| D or G | +0.76 [+0.41, +1.07] | 3,936 |

#### R300_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 7.27% [6.23%, 8.49%] | 2.27% | ×3.20 [2.74, 3.74] | reference | 5,832 | 26.9% | 0.051% | pass |
| First hop, credential | 7.29% [6.27%, 8.52%] | 2.27% | ×3.21 [2.76, 3.75] | +0.02 [-0.05, +0.09] | 116,640 | 17.8% | 0.073% | pass |
| Combined | 7.45% [6.45%, 8.63%] | 2.27% | ×3.28 [2.84, 3.80] | +0.18 [+0.11, +0.25] | 116,640 | 20.1% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.74% | 7.27% [6.22%, 8.58%] | 2.27% | ×3.20 | -0.01 [-0.09, +0.06] | 58,016 | 18.3% | 0.067% | pass |
| one relay or gatekeeper role | no | 29.16% | 7.42% [6.49%, 8.45%] | 2.27% | ×3.26 | +0.05 [-0.07, +0.15] | 34,017 | 20.8% | 0.079% | pass |
| destination only | yes | 11.89% | 8.11% [7.21%, 9.00%] | 2.27% | ×3.57 | +1.17 [+0.93, +1.35] | 13,873 | 31.5% | 0.000% | pass |
| credential first relay + content destination | yes | 0.50% | 8.65% [4.72%, 12.48%] | 2.27% | ×3.81 | +0.87 [-0.90, +2.69] | 578 | 56.4% | 0.000% | fail |
| content first relay + content destination | yes | 0.57% | 10.45% [8.60%, 11.90%] | 2.27% | ×4.60 | +1.52 [+0.29, +3.21] | 660 | 51.3% | 0.000% | fail |
| content first relay + credential destination | yes | 0.56% | 8.76% [6.53%, 10.98%] | 2.27% | ×3.85 | +0.46 [+0.00, +1.14] | 651 | 51.3% | 0.000% | fail |
| second relay + destination | yes | 1.36% | 9.55% [7.81%, 11.28%] | 2.27% | ×4.20 | +0.57 [+0.45, +0.70] | 1,581 | 28.3% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | unstable | 2.27% | | | 153 | | | unstable (25 runs needed) |
| second relay + first relay | no | 1.16% | 7.66% [5.83%, 9.75%] | 2.27% | ×3.37 | +0.07 [-0.29, +0.45] | 1,358 | 47.6% | 0.000% | pass |
| second relay + second relay | no | 0.52% | unstable | 2.27% | | | 605 | | | unstable (8 runs needed) |
| gatekeeper + first relay | no | 2.12% | 6.66% [5.23%, 8.08%] | 2.27% | ×2.93 | +0.24 [-0.17, +0.63] | 2,476 | 39.1% | 0.283% | fail |
| gatekeeper + second relay | no | 1.90% | 5.97% [4.45%, 7.50%] | 2.27% | ×2.63 | -0.09 [-0.19, +0.00] | 2,211 | 27.8% | 0.000% | pass |
| three or more roles, no destination | no | 0.40% | unstable | 2.27% | | | 461 | | | unstable (8 runs needed) |
| every record the node can select |  | 15.00% | 8.37% [7.39%, 9.34%] | 2.27% | ×3.68 | +1.10 [+0.90, +1.23] | 17,496 | 29.6% | 0.000% | pass |
| first relay held |  | 4.91% | 7.78% [6.53%, 9.28%] | 2.27% | ×3.42 | +0.44 [+0.22, +0.67] | 5,723 | 39.0% | 0.000% | pass |
| no first relay held |  | 95.09% | 7.43% [6.43%, 8.58%] | 2.27% | ×3.27 | +0.17 [+0.09, +0.24] | 110,917 | 19.7% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.07 [-0.23, +0.10] | 5,832 |
| D or G | +0.35 [+0.14, +0.55] | 11,664 |

### F content path sets the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 96.8% |
| R100_D100 | 97.4% |
| R300_D100 | 97.3% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 4.86% [3.48%, 6.36%] | 1.01% | ×4.81 [3.44, 6.29] | reference | 1,153 | 53.2% | 0.000% | fail |
| First hop, credential | 4.87% [3.46%, 6.35%] | 1.01% | ×4.82 [3.43, 6.29] | +0.01 [-0.07, +0.12] | 23,060 | 31.5% | 0.000% | pass |
| Combined | 5.88% [4.47%, 7.33%] | 1.01% | ×5.81 [4.42, 7.26] | +1.02 [+0.70, +1.38] | 23,060 | 37.0% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.85% | 4.87% [3.48%, 6.32%] | 1.01% | ×4.82 | +0.03 [-0.14, +0.16] | 11,495 | 32.0% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.04% | 5.14% [3.94%, 6.40%] | 1.01% | ×5.08 | +0.34 [+0.09, +0.67] | 6,697 | 36.9% | 0.000% | pass |
| destination only | yes | 11.85% | 10.61% [8.49%, 12.69%] | 1.01% | ×10.51 | +5.64 [+4.10, +7.36] | 2,732 | 36.7% | 0.000% | pass |
| credential first relay + content destination | yes | 0.57% | unstable | 1.01% | | | 131 | | | unstable (12 runs needed) |
| content first relay + content destination | yes | 0.56% | unstable | 1.01% | | | 130 | | | unstable (19 runs needed) |
| content first relay + credential destination | yes | 0.51% | unstable | 1.01% | | | 117 | | | unstable (100 runs needed) |
| second relay + destination | yes | 1.38% | unstable | 1.01% | | | 319 | | | unstable (9 runs needed) |
| three or more roles, with a destination | yes | 0.13% | unstable | 1.01% | | | 30 | | | unstable (150 runs needed) |
| second relay + first relay | no | 1.24% | unstable | 1.01% | | | 287 | | | unstable (22 runs needed) |
| second relay + second relay | no | 0.42% | unstable | 1.01% | | | 98 | | | unstable (100 runs needed) |
| gatekeeper + first relay | no | 2.09% | unstable | 1.01% | | | 482 | | | unstable (11 runs needed) |
| gatekeeper + second relay | no | 1.93% | unstable | 1.01% | | | 444 | | | unstable (10 runs needed) |
| three or more roles, no destination | no | 0.42% | unstable | 1.01% | | | 98 | | | unstable (300 runs needed) |
| every record the node can select |  | 15.00% | 10.81% [8.77%, 12.79%] | 1.01% | ×10.70 | +5.96 [+4.73, +7.43] | 3,459 | 45.1% | 0.000% | pass |
| first relay held |  | 4.97% | 7.67% [6.23%, 9.04%] | 1.01% | ×7.59 | +2.70 [+2.12, +3.46] | 1,147 | 72.0% | 1.133% | fail |
| no first relay held |  | 95.03% | 5.78% [4.33%, 7.24%] | 1.01% | ×5.72 | +0.93 [+0.60, +1.28] | 21,913 | 35.6% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.09 [-0.17, +0.35] | 1,153 |
| D or G | +0.22 [+0.04, +0.48] | 2,306 |

#### R100_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 7.36% [6.26%, 8.37%] | 3.12% | ×2.35 [2.00, 2.68] | reference | 2,787 | 39.5% | 0.000% | pass |
| First hop, credential | 7.40% [6.42%, 8.33%] | 3.12% | ×2.37 [2.05, 2.66] | +0.04 [-0.02, +0.10] | 55,740 | 25.0% | 0.000% | pass |
| Combined | 7.85% [6.91%, 8.65%] | 3.12% | ×2.51 [2.21, 2.77] | +0.49 [+0.25, +0.67] | 55,740 | 25.5% | 0.041% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.59% | 7.39% [6.38%, 8.28%] | 3.12% | ×2.37 | +0.03 [-0.14, +0.19] | 27,642 | 25.8% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.37% | 7.44% [6.42%, 8.28%] | 3.12% | ×2.38 | +0.09 [-0.13, +0.31] | 16,369 | 27.6% | 0.000% | pass |
| destination only | yes | 12.02% | 10.33% [9.68%, 10.89%] | 3.12% | ×3.31 | +3.06 [+2.55, +3.47] | 6,700 | 38.5% | 0.284% | fail |
| credential first relay + content destination | yes | 0.48% | unstable | 3.12% | | | 266 | | | unstable (9 runs needed) |
| content first relay + content destination | yes | 0.50% | unstable | 3.12% | | | 277 | | | unstable (8 runs needed) |
| content first relay + credential destination | yes | 0.52% | unstable | 3.12% | | | 288 | | | unstable (24 runs needed) |
| second relay + destination | yes | 1.36% | 9.13% [7.08%, 10.92%] | 3.12% | ×2.92 | +1.19 [-0.27, +2.41] | 756 | 78.5% | 0.661% | fail |
| three or more roles, with a destination | yes | 0.13% | unstable | 3.12% | | | 74 | | | unstable (34 runs needed) |
| second relay + first relay | no | 1.20% | unstable | 3.12% | | | 670 | | | unstable (8 runs needed) |
| second relay + second relay | no | 0.44% | unstable | 3.12% | | | 244 | | | unstable (18 runs needed) |
| gatekeeper + first relay | no | 2.12% | 7.62% [5.66%, 9.56%] | 3.12% | ×2.44 | +0.34 [-0.50, +1.04] | 1,181 | 53.2% | 0.000% | fail |
| gatekeeper + second relay | no | 1.87% | 8.08% [7.14%, 9.02%] | 3.12% | ×2.58 | +0.19 [-0.49, +0.96] | 1,040 | 40.4% | 0.000% | pass |
| three or more roles, no destination | no | 0.42% | unstable | 3.12% | | | 233 | | | unstable (15 runs needed) |
| every record the node can select |  | 15.00% | 10.26% [9.32%, 11.06%] | 3.12% | ×3.28 | +2.91 [+2.53, +3.22] | 8,361 | 40.2% | 0.275% | fail |
| first relay held |  | 4.81% | 8.20% [6.41%, 9.92%] | 3.12% | ×2.62 | +1.16 [+0.86, +1.43] | 2,682 | 52.2% | 0.000% | fail |
| no first relay held |  | 95.19% | 7.83% [6.93%, 8.62%] | 3.12% | ×2.50 | +0.46 [+0.21, +0.64] | 53,058 | 24.2% | 0.043% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.04 [-0.17, +0.25] | 2,787 |
| D or G | +0.23 [+0.02, +0.46] | 5,574 |

#### R300_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 3.89% [3.45%, 4.27%] | 1.56% | ×2.49 [2.21, 2.73] | reference | 8,429 | 13.2% | 0.012% | pass |
| First hop, credential | 3.89% [3.48%, 4.26%] | 1.56% | ×2.49 [2.23, 2.73] | -0.01 [-0.07, +0.04] | 168,580 | 6.8% | 0.023% | pass |
| Combined | 4.15% [3.75%, 4.53%] | 1.56% | ×2.66 [2.40, 2.90] | +0.26 [+0.18, +0.35] | 168,580 | 16.5% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.74% | 3.92% [3.48%, 4.34%] | 1.56% | ×2.51 | +0.00 [-0.05, +0.05] | 83,845 | 8.2% | 0.020% | pass |
| one relay or gatekeeper role | no | 29.24% | 3.78% [3.40%, 4.06%] | 1.56% | ×2.42 | -0.02 [-0.12, +0.06] | 49,285 | 8.6% | 0.034% | pass |
| destination only | yes | 11.87% | 5.57% [5.13%, 5.99%] | 1.56% | ×3.56 | +1.67 [+1.44, +1.86] | 20,016 | 21.7% | 0.000% | pass |
| credential first relay + content destination | yes | 0.51% | 6.99% [4.63%, 9.72%] | 1.56% | ×4.48 | +2.91 [+1.36, +4.52] | 858 | 43.5% | 0.000% | pass |
| content first relay + content destination | yes | 0.52% | 7.54% [6.39%, 8.77%] | 1.56% | ×4.83 | +3.77 [+2.63, +4.68] | 875 | 43.5% | 0.114% | fail |
| content first relay + credential destination | yes | 0.54% | unstable | 1.56% | | | 910 | | | unstable (8 runs needed) |
| second relay + destination | yes | 1.41% | 5.62% [5.20%, 6.13%] | 1.56% | ×3.60 | +1.93 [+1.31, +2.61] | 2,385 | 35.9% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.14% | unstable | 1.56% | | | 243 | | | unstable (19 runs needed) |
| second relay + first relay | no | 1.15% | 4.13% [3.69%, 4.68%] | 1.56% | ×2.65 | +0.26 [-0.05, +0.60] | 1,935 | 31.4% | 0.000% | pass |
| second relay + second relay | no | 0.52% | unstable | 1.56% | | | 870 | | | unstable (10 runs needed) |
| gatekeeper + first relay | no | 2.09% | 4.29% [3.89%, 4.72%] | 1.56% | ×2.75 | +0.14 [-0.06, +0.34] | 3,516 | 22.4% | 0.085% | pass |
| gatekeeper + second relay | no | 1.85% | 4.23% [3.27%, 5.27%] | 1.56% | ×2.71 | -0.13 [-0.35, +0.06] | 3,119 | 20.7% | 0.000% | pass |
| three or more roles, no destination | no | 0.43% | unstable | 1.56% | | | 723 | | | unstable (12 runs needed) |
| every record the node can select |  | 15.00% | 5.65% [5.18%, 6.13%] | 1.56% | ×3.61 | +1.76 [+1.47, +2.01] | 25,287 | 19.5% | 0.000% | pass |
| first relay held |  | 4.80% | 4.88% [4.35%, 5.45%] | 1.56% | ×3.12 | +0.86 [+0.56, +1.21] | 8,094 | 26.9% | 0.012% | pass |
| no first relay held |  | 95.20% | 4.12% [3.71%, 4.50%] | 1.56% | ×2.63 | +0.23 [+0.17, +0.30] | 160,486 | 16.1% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.12 [-0.19, -0.06] | 8,429 |
| D or G | +0.09 [-0.07, +0.22] | 16,858 |

## Cost per run

| Configuration | Cell | Simulation | Scoring | Shuffle test |
|---|---|---|---|---|
| Main run | R1_D100 | 1.2 s | 9.0 s | 0.1 s |
| Main run | R100_D100 | 0.1 s | 12.9 s | 0.0 s |
| Main run | R300_D100 | 0.2 s | 100.3 s | 0.3 s |
| Every hold off | R1_D100 | 1.1 s | 8.2 s | 0.0 s |
| Every hold off | R100_D100 | 0.1 s | 5.5 s | 0.0 s |
| Every hold off | R300_D100 | 0.2 s | 26.7 s | 0.0 s |
| Credential path sets the record time | R1_D100 | 1.1 s | 9.7 s | 0.0 s |
| Credential path sets the record time | R100_D100 | 0.1 s | 16.2 s | 0.0 s |
| Credential path sets the record time | R300_D100 | 0.3 s | 106.1 s | 0.0 s |
| Content paths set the record time | R1_D100 | 1.1 s | 11.3 s | 0.0 s |
| Content paths set the record time | R100_D100 | 0.2 s | 19.2 s | 0.0 s |
| Content paths set the record time | R300_D100 | 0.2 s | 146.9 s | 0.0 s |
| F content path sets the record time | R1_D100 | 1.0 s | 13.8 s | 0.0 s |
| F content path sets the record time | R100_D100 | 0.1 s | 45.9 s | 0.0 s |
| F content path sets the record time | R300_D100 | 0.3 s | 287.1 s | 0.0 s |
