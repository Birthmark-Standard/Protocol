# Tables

Main run: D = 1168.2 s; rates are R / D and 100 / D. Intervals are 95% and resample whole runs. Device named: the vantage names the device behind a registry record. Chance, feasible set: a uniform guess among the devices whose packets could have produced the record. A row with fewer than 50 right or 50 wrong device-level decisions is unstable and shows no estimate.

## In flight

| Configuration | Cell | Real in flight (target) | Decoys in flight (target) | Runs |
|---|---|---|---|---|
| Main run | R1_D100 | 0.99 (1) | 99.79 (100) | 100 |
| Main run | R100_D100 | 99.82 (100) | 99.49 (100) | 100 |
| Main run | R300_D100 | 300.18 (300) | 99.85 (100) | 100 |
| Every hold off | R1_D100 | 1.01 (1) | 101.45 (100) | 100 |
| Every hold off | R100_D100 | 99.55 (100) | 99.01 (100) | 100 |
| Every hold off | R300_D100 | 299.25 (300) | 100.29 (100) | 100 |
| Credential path sets the record time | R1_D100 | 1.00 (1) | 100.24 (100) | 100 |
| Credential path sets the record time | R100_D100 | 100.57 (100) | 99.95 (100) | 100 |
| Credential path sets the record time | R300_D100 | 301.67 (300) | 100.55 (100) | 100 |
| Content paths set the record time | R1_D100 | 0.99 (1) | 100.12 (100) | 100 |
| Content paths set the record time | R100_D100 | 100.22 (100) | 99.91 (100) | 100 |
| Content paths set the record time | R300_D100 | 300.54 (300) | 100.61 (100) | 100 |
| F content path sets the record time | R1_D100 | 0.99 (1) | 100.13 (100) | 100 |
| F content path sets the record time | R100_D100 | 99.91 (100) | 99.73 (100) | 100 |
| F content path sets the record time | R300_D100 | 300.72 (300) | 101.41 (100) | 100 |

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
| R1_D100 | 19,876 | 4.30% [3.86%, 4.74%] | 0.44 points |
| R100_D100 | 30,822 | 2.49% [2.29%, 2.69%] | 0.20 points |
| R300_D100 | 92,737 | 1.41% [1.32%, 1.50%] | 0.09 points |

## Timing (main run, R = 300, the largest cell)

| Stage | Mean | Std dev | Maximum |
|---|---|---|---|
| device, credential channel | 120.2 s | 103.3 s | 360.0 s |
| device, content channels | 239.2 s | 206.7 s | 720.0 s |
| first relay hops (A, D, G) | 60.0 s | 51.1 s | 180.0 s |
| second relay hops (B, E, H) | 300.0 s | 259.3 s | 900.0 s |
| C before CV-1 | 30.0 s | 25.2 s | 90.0 s |
| V before CV-2 | 29.9 s | 25.2 s | 90.0 s |
| C fan-out, per leg | 45.1 s | 30.9 s | 179.7 s |
| gatekeeper hold | 29.9 s | 25.2 s | 90.0 s |
| departure bundling wait | 101.2 s | 90.6 s | 359.9 s |
| F/I pre-match hold | 119.8 s | 103.0 s | 360.0 s |
| post-match lottery | 30.0 s | 25.3 s | 90.0 s |
| registry bundle wait | 60.0 s | 34.7 s | 120.0 s |
| registry posting wait | 61.1 s | 32.6 s | 115.9 s |
| capture to finalization | 1163.8 s | 299.7 s | 2393.7 s |

| Cell | Mean capture to finalization [95% CI] |
|---|---|
| R1_D100 | 1165.4 s [1157.6, 1173.9] |
| R100_D100 | 1165.1 s [1157.2, 1172.3] |
| R300_D100 | 1163.8 s [1157.0, 1170.2] |

## R1_D100: every vantage on all its records

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 4.30% [3.86%, 4.74%] | 1.11% | ×3.86 [3.47, 4.26] | reference | 19,876 | 7.7% | 0.000% | pass |
| First hop, credential | 4.32% [3.89%, 4.77%] | 1.11% | ×3.88 [3.49, 4.29] | +0.02 [-0.01, +0.05] | 397,520 | 4.7% | 0.000% | pass |
| First hop, content | 4.32% [3.89%, 4.78%] | 1.11% | ×3.88 [3.50, 4.29] | +0.02 [-0.01, +0.05] | 397,520 | 4.7% | 0.000% | pass |
| Credential processor | 4.29% [3.87%, 4.73%] | 1.11% | ×3.86 [3.48, 4.25] | -0.01 [-0.03, +0.02] | 337,892 | 4.7% | 0.000% | pass |
| Validator | 4.72% [4.32%, 5.12%] | 1.19% | ×3.97 [3.63, 4.30] | +0.42 [+0.06, +0.80] | 19,876 | 7.1% | 0.000% | pass |
| Gatekeeper | 4.30% [3.85%, 4.73%] | 1.11% | ×3.86 [3.46, 4.25] | +0.00 [-0.08, +0.08] | 59,628 | 5.5% | 0.000% | pass |
| Content server | 5.05% [4.66%, 5.47%] | 1.14% | ×4.43 [4.10, 4.80] | +0.75 [+0.49, +1.02] | 39,752 | 10.6% | 0.000% | pass |
| Combined | 4.38% [3.94%, 4.84%] | 1.12% | ×3.92 [3.53, 4.33] | +0.07 [+0.02, +0.13] | 397,520 | 5.6% | 0.000% | pass |

### R1_D100: each node vantage on the records in which the node held no coincident role

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| First hop, credential | 4.32% [3.88%, 4.74%] | 1.11% | ×3.88 [3.49, 4.26] | +0.02 [-0.01, +0.04] | 361,070 | 4.6% | 0.000% | pass |
| First hop, content | 4.32% [3.85%, 4.79%] | 1.11% | ×3.88 [3.45, 4.30] | +0.02 [-0.01, +0.04] | 361,070 | 4.6% | 0.000% | pass |
| Credential processor | 4.30% [3.86%, 4.73%] | 1.11% | ×3.86 [3.47, 4.25] | -0.01 [-0.03, +0.02] | 318,660 | 4.7% | 0.000% | pass |
| Gatekeeper | 4.28% [3.84%, 4.73%] | 1.11% | ×3.84 [3.45, 4.25] | +0.00 [-0.08, +0.09] | 42,410 | 6.3% | 0.000% | pass |
| Content server | 5.05% [4.62%, 5.45%] | 1.14% | ×4.44 [4.06, 4.79] | +0.70 [+0.38, +1.02] | 31,628 | 11.4% | 0.000% | pass |

### R1_D100: the combined view by the roles the node held

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.71% | 4.30% [3.86%, 4.76%] | 1.11% | ×3.86 | +0.00 [-0.04, +0.04] | 197,610 | 4.9% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.21% | 4.28% [3.87%, 4.75%] | 1.11% | ×3.84 | -0.01 [-0.06, +0.05] | 116,131 | 4.8% | 0.000% | pass |
| destination only | yes | 11.91% | 4.81% [4.42%, 5.20%] | 1.13% | ×4.26 | +0.44 [+0.23, +0.65] | 47,329 | 8.7% | 0.000% | pass |
| credential first relay + content destination | yes | 0.53% | 4.69% [3.86%, 5.49%] | 1.14% | ×4.12 | +0.67 [-0.10, +1.43] | 2,089 | 22.7% | 0.000% | pass |
| content first relay + content destination | yes | 0.48% | 5.64% [4.52%, 6.85%] | 1.14% | ×4.95 | +1.36 [+0.46, +2.21] | 1,915 | 24.6% | 0.000% | pass |
| content first relay + credential destination | yes | 0.55% | 3.96% [3.17%, 4.79%] | 1.11% | ×3.56 | +0.09 [-0.18, +0.36] | 2,171 | 33.3% | 0.000% | pass |
| second relay + destination | yes | 1.41% | 4.56% [3.98%, 5.17%] | 1.13% | ×4.03 | +0.55 [+0.05, +1.02] | 5,591 | 19.3% | 0.054% | pass |
| three or more roles, with a destination | yes | 0.13% | unstable | 1.13% | | | 533 | | | unstable (193 runs needed) |
| second relay + first relay | no | 1.16% | 4.57% [3.87%, 5.30%] | 1.11% | ×4.11 | +0.00 [-0.17, +0.17] | 4,614 | 11.3% | 0.000% | pass |
| second relay + second relay | no | 0.54% | 4.59% [3.71%, 5.49%] | 1.11% | ×4.13 | -0.05 [-0.29, +0.19] | 2,134 | 28.9% | 0.000% | pass |
| gatekeeper + first relay | no | 2.13% | 4.51% [3.91%, 5.12%] | 1.11% | ×4.05 | +0.01 [-0.20, +0.20] | 8,450 | 6.4% | 0.000% | pass |
| gatekeeper + second relay | no | 1.86% | 4.50% [3.88%, 5.19%] | 1.11% | ×4.04 | +0.11 [-0.09, +0.32] | 7,378 | 11.3% | 0.000% | pass |
| three or more roles, no destination | no | 0.40% | 3.81% [2.90%, 4.84%] | 1.11% | ×3.42 | +0.19 [-0.13, +0.52] | 1,575 | 19.4% | 0.000% | pass |
| every record the node can select |  | 15.00% | 4.78% [4.38%, 5.19%] | 1.13% | ×4.23 | +0.48 [+0.30, +0.66] | 59,628 | 9.2% | 0.000% | pass |
| first relay held |  | 4.84% | 4.59% [4.10%, 5.07%] | 1.12% | ×4.11 | +0.22 [+0.05, +0.39] | 19,239 | 10.0% | 0.000% | pass |
| no first relay held |  | 95.16% | 4.36% [3.94%, 4.79%] | 1.12% | ×3.91 | +0.07 [+0.02, +0.12] | 378,281 | 5.6% | 0.000% | pass |

## R100_D100: every vantage on all its records

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 2.49% [2.29%, 2.69%] | 0.55% | ×4.53 [4.16, 4.89] | reference | 30,822 | 4.2% | 0.000% | pass |
| First hop, credential | 2.50% [2.30%, 2.69%] | 0.55% | ×4.54 [4.19, 4.89] | +0.01 [-0.02, +0.03] | 616,440 | 2.4% | 0.000% | pass |
| First hop, content | 2.50% [2.29%, 2.69%] | 0.55% | ×4.54 [4.17, 4.89] | +0.01 [-0.02, +0.03] | 616,440 | 2.4% | 0.000% | pass |
| Credential processor | 2.49% [2.29%, 2.68%] | 0.55% | ×4.52 [4.16, 4.88] | -0.01 [-0.02, +0.01] | 523,974 | 2.4% | 0.000% | pass |
| Validator | 2.72% [2.52%, 2.91%] | 0.59% | ×4.61 [4.27, 4.93] | +0.23 [+0.00, +0.45] | 30,822 | 6.7% | 0.000% | pass |
| Gatekeeper | 2.47% [2.27%, 2.65%] | 0.55% | ×4.48 [4.12, 4.82] | -0.02 [-0.07, +0.03] | 92,466 | 3.4% | 0.000% | pass |
| Content server | 2.90% [2.73%, 3.06%] | 0.56% | ×5.14 [4.84, 5.44] | +0.41 [+0.27, +0.56] | 61,644 | 6.1% | 0.000% | pass |
| Combined | 2.53% [2.34%, 2.72%] | 0.55% | ×4.58 [4.25, 4.93] | +0.04 [+0.00, +0.07] | 616,440 | 4.6% | 0.000% | pass |

### R100_D100: each node vantage on the records in which the node held no coincident role

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| First hop, credential | 2.49% [2.29%, 2.69%] | 0.55% | ×4.52 [4.15, 4.88] | +0.00 [-0.02, +0.03] | 560,082 | 2.3% | 0.000% | pass |
| First hop, content | 2.49% [2.29%, 2.69%] | 0.55% | ×4.52 [4.15, 4.88] | +0.00 [-0.02, +0.03] | 560,082 | 2.3% | 0.000% | pass |
| Credential processor | 2.48% [2.27%, 2.68%] | 0.55% | ×4.51 [4.13, 4.88] | -0.00 [-0.02, +0.01] | 494,438 | 2.4% | 0.000% | pass |
| Gatekeeper | 2.45% [2.26%, 2.65%] | 0.55% | ×4.45 [4.11, 4.82] | -0.03 [-0.09, +0.02] | 65,644 | 3.4% | 0.000% | pass |
| Content server | 2.92% [2.75%, 3.08%] | 0.56% | ×5.19 [4.89, 5.47] | +0.47 [+0.32, +0.63] | 49,013 | 5.7% | 0.000% | pass |

### R100_D100: the combined view by the roles the node held

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.70% | 2.50% [2.29%, 2.69%] | 0.55% | ×4.54 | -0.00 [-0.03, +0.02] | 306,358 | 2.7% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.25% | 2.46% [2.26%, 2.66%] | 0.55% | ×4.47 | -0.01 [-0.05, +0.03] | 180,306 | 2.7% | 0.000% | pass |
| destination only | yes | 11.91% | 2.77% [2.59%, 2.94%] | 0.56% | ×4.96 | +0.31 [+0.21, +0.43] | 73,418 | 5.0% | 0.000% | pass |
| credential first relay + content destination | yes | 0.49% | 3.28% [2.69%, 3.87%] | 0.56% | ×5.83 | +0.50 [+0.00, +1.02] | 3,019 | 21.3% | 0.000% | pass |
| content first relay + content destination | yes | 0.52% | 2.82% [2.22%, 3.43%] | 0.56% | ×5.00 | +0.03 [-0.47, +0.53] | 3,196 | 24.2% | 0.000% | pass |
| content first relay + credential destination | yes | 0.53% | 2.80% [2.28%, 3.37%] | 0.55% | ×5.09 | +0.03 [-0.18, +0.24] | 3,286 | 10.4% | 0.000% | pass |
| second relay + destination | yes | 1.42% | 2.55% [2.22%, 2.91%] | 0.56% | ×4.57 | +0.07 [-0.22, +0.36] | 8,741 | 14.2% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | unstable | 0.56% | | | 806 | | | unstable (278 runs needed) |
| second relay + first relay | no | 1.15% | 2.51% [2.14%, 2.89%] | 0.55% | ×4.56 | +0.01 [-0.10, +0.11] | 7,092 | 7.6% | 0.000% | pass |
| second relay + second relay | no | 0.51% | 2.64% [2.11%, 3.22%] | 0.55% | ×4.80 | -0.03 [-0.10, +0.00] | 3,143 | 11.0% | 0.000% | pass |
| gatekeeper + first relay | no | 2.08% | 2.55% [2.22%, 2.87%] | 0.55% | ×4.63 | +0.01 [-0.09, +0.11] | 12,805 | 7.8% | 0.000% | pass |
| gatekeeper + second relay | no | 1.90% | 2.48% [2.16%, 2.81%] | 0.55% | ×4.50 | -0.04 [-0.16, +0.06] | 11,706 | 8.5% | 0.000% | pass |
| three or more roles, no destination | no | 0.42% | 2.15% [1.56%, 2.75%] | 0.55% | ×3.90 | -0.16 [-0.43, +0.08] | 2,564 | 12.9% | 0.000% | pass |
| every record the node can select |  | 15.00% | 2.76% [2.60%, 2.93%] | 0.56% | ×4.95 | +0.27 [+0.18, +0.37] | 92,466 | 7.5% | 0.000% | pass |
| first relay held |  | 4.77% | 2.67% [2.42%, 2.93%] | 0.55% | ×4.83 | +0.06 [-0.02, +0.16] | 29,398 | 7.4% | 0.000% | pass |
| no first relay held |  | 95.23% | 2.52% [2.32%, 2.69%] | 0.55% | ×4.57 | +0.03 [+0.00, +0.07] | 587,042 | 4.6% | 0.000% | pass |

## R300_D100: every vantage on all its records

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 1.41% [1.32%, 1.50%] | 0.28% | ×5.09 [4.79, 5.42] | reference | 92,737 | 4.1% | 0.000% | pass |
| First hop, credential | 1.40% [1.31%, 1.49%] | 0.28% | ×5.07 [4.75, 5.39] | -0.01 [-0.01, +0.00] | 1,854,740 | 3.0% | 0.000% | pass |
| First hop, content | 1.40% [1.31%, 1.49%] | 0.28% | ×5.07 [4.75, 5.38] | -0.01 [-0.01, +0.00] | 1,854,740 | 3.0% | 0.000% | pass |
| Credential processor | 1.41% [1.32%, 1.49%] | 0.28% | ×5.09 [4.77, 5.41] | +0.00 [-0.00, +0.00] | 1,576,529 | 3.0% | 0.000% | pass |
| Validator | 1.56% [1.47%, 1.65%] | 0.30% | ×5.27 [4.97, 5.57] | +0.15 [+0.05, +0.25] | 92,737 | 3.3% | 0.000% | pass |
| Gatekeeper | 1.41% [1.33%, 1.50%] | 0.28% | ×5.11 [4.81, 5.43] | +0.01 [-0.01, +0.02] | 278,211 | 3.4% | 0.000% | pass |
| Content server | 1.66% [1.58%, 1.73%] | 0.28% | ×5.88 [5.61, 6.14] | +0.25 [+0.18, +0.32] | 185,474 | 3.3% | 0.000% | pass |
| Combined | 1.42% [1.34%, 1.51%] | 0.28% | ×5.15 [4.85, 5.45] | +0.02 [+0.01, +0.03] | 1,854,740 | 2.8% | 0.000% | pass |

### R300_D100: each node vantage on the records in which the node held no coincident role

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| First hop, credential | 1.40% [1.30%, 1.48%] | 0.28% | ×5.06 [4.72, 5.36] | -0.01 [-0.02, +0.00] | 1,685,089 | 3.0% | 0.000% | pass |
| First hop, content | 1.40% [1.32%, 1.49%] | 0.28% | ×5.06 [4.78, 5.39] | -0.01 [-0.02, +0.00] | 1,685,089 | 3.0% | 0.000% | pass |
| Credential processor | 1.40% [1.31%, 1.49%] | 0.28% | ×5.09 [4.76, 5.39] | -0.00 [-0.00, +0.00] | 1,487,716 | 3.0% | 0.000% | pass |
| Gatekeeper | 1.40% [1.31%, 1.50%] | 0.28% | ×5.08 [4.76, 5.43] | +0.00 [-0.02, +0.02] | 197,373 | 3.6% | 0.000% | pass |
| Content server | 1.68% [1.60%, 1.76%] | 0.28% | ×5.95 [5.66, 6.25] | +0.27 [+0.19, +0.35] | 147,673 | 2.9% | 0.000% | pass |

### R300_D100: the combined view by the roles the node held

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.71% | 1.40% [1.31%, 1.49%] | 0.28% | ×5.08 | -0.01 [-0.02, -0.00] | 921,948 | 3.2% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.21% | 1.38% [1.30%, 1.47%] | 0.28% | ×5.01 | -0.01 [-0.02, +0.00] | 541,859 | 3.2% | 0.000% | pass |
| destination only | yes | 11.93% | 1.58% [1.51%, 1.66%] | 0.28% | ×5.66 | +0.18 [+0.13, +0.24] | 221,282 | 2.7% | 0.000% | pass |
| credential first relay + content destination | yes | 0.50% | 1.61% [1.34%, 1.90%] | 0.28% | ×5.72 | +0.19 [-0.04, +0.42] | 9,290 | 13.4% | 0.000% | pass |
| content first relay + content destination | yes | 0.52% | 1.55% [1.30%, 1.80%] | 0.28% | ×5.49 | +0.15 [-0.08, +0.39] | 9,563 | 10.2% | 0.000% | pass |
| content first relay + credential destination | yes | 0.52% | 1.38% [1.13%, 1.60%] | 0.28% | ×4.99 | +0.06 [+0.01, +0.13] | 9,591 | 10.2% | 0.000% | pass |
| second relay + destination | yes | 1.40% | 1.60% [1.44%, 1.77%] | 0.28% | ×5.71 | +0.16 [+0.03, +0.30] | 26,013 | 4.9% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | unstable | 0.28% | | | 2,472 | | | unstable (109 runs needed) |
| second relay + first relay | no | 1.16% | 1.45% [1.26%, 1.64%] | 0.28% | ×5.26 | -0.03 [-0.08, +0.02] | 21,503 | 4.0% | 0.000% | pass |
| second relay + second relay | no | 0.51% | 1.45% [1.19%, 1.70%] | 0.28% | ×5.25 | -0.01 [-0.07, +0.05] | 9,529 | 11.7% | 0.000% | pass |
| gatekeeper + first relay | no | 2.11% | 1.46% [1.32%, 1.59%] | 0.28% | ×5.29 | -0.01 [-0.05, +0.03] | 39,078 | 5.3% | 0.000% | pass |
| gatekeeper + second relay | no | 1.88% | 1.36% [1.21%, 1.51%] | 0.28% | ×4.92 | +0.00 [-0.04, +0.04] | 34,858 | 3.7% | 0.000% | pass |
| three or more roles, no destination | no | 0.42% | 1.35% [1.09%, 1.63%] | 0.28% | ×4.91 | -0.03 [-0.10, +0.05] | 7,754 | 8.9% | 0.000% | pass |
| every record the node can select |  | 15.00% | 1.58% [1.51%, 1.66%] | 0.28% | ×5.65 | +0.18 [+0.13, +0.23] | 278,211 | 3.0% | 0.000% | pass |
| first relay held |  | 4.80% | 1.47% [1.37%, 1.58%] | 0.28% | ×5.32 | +0.03 [-0.02, +0.08] | 89,025 | 4.1% | 0.000% | pass |
| no first relay held |  | 95.20% | 1.42% [1.34%, 1.51%] | 0.28% | ×5.14 | +0.02 [+0.01, +0.03] | 1,765,715 | 2.8% | 0.000% | pass |

## Diagnostics

| Cell | Variant | Device named [95% CI] | Chance | Multiple of chance | Posted-time number [95% CI] | Change [95% CI] |
|---|---|---|---|---|---|---|
| R1_D100 | observer, timing evidence off | 2.92% [2.50%, 3.37%] | 1.11% | ×2.62 | 4.30% [3.88%, 4.75%] | n/a |
| R1_D100 | observer, record time at the midpoint | 4.71% [4.28%, 5.17%] | 1.13% | ×4.16 | 4.30% [3.85%, 4.76%] | +0.41 [+0.17, +0.66] |
| R1_D100 | content server, record time at the midpoint | 5.38% [5.00%, 5.77%] | 1.15% | ×4.67 | 5.05% [4.63%, 5.47%] | +0.33 [+0.11, +0.56] |
| R100_D100 | observer, timing evidence off | 1.71% [1.51%, 1.91%] | 0.55% | ×3.10 | 2.49% [2.29%, 2.69%] | n/a |
| R100_D100 | observer, record time at the midpoint | 2.71% [2.48%, 2.94%] | 0.56% | ×4.83 | 2.49% [2.29%, 2.70%] | +0.22 [+0.08, +0.35] |
| R100_D100 | content server, record time at the midpoint | 3.16% [2.97%, 3.36%] | 0.57% | ×5.55 | 2.90% [2.73%, 3.06%] | +0.27 [+0.15, +0.38] |
| R300_D100 | observer, timing evidence off | 0.97% [0.89%, 1.04%] | 0.28% | ×3.51 | 1.41% [1.32%, 1.49%] | n/a |
| R300_D100 | observer, record time at the midpoint | 1.51% [1.42%, 1.59%] | 0.28% | ×5.36 | 1.41% [1.32%, 1.49%] | +0.10 [+0.04, +0.16] |
| R300_D100 | content server, record time at the midpoint | 1.81% [1.74%, 1.89%] | 0.29% | ×6.34 | 1.66% [1.58%, 1.74%] | +0.15 [+0.10, +0.21] |

| Cell | Packet type | Observer submission hit [95% CI] | Random rate | Delay to record time, mean | Std dev |
|---|---|---|---|---|---|
| R1_D100 | credential | 0.46% [0.37%, 0.56%] | 0.17% | 1045.7 s | 305.6 s |
| R1_D100 | F content | 0.36% [0.27%, 0.44%] | 0.17% | 926.7 s | 312.3 s |
| R1_D100 | I content | 0.44% [0.34%, 0.55%] | 0.17% | 924.5 s | 311.0 s |
| R100_D100 | credential | 0.22% [0.17%, 0.27%] | 0.09% | 1045.4 s | 305.5 s |
| R100_D100 | F content | 0.27% [0.21%, 0.33%] | 0.09% | 924.9 s | 311.9 s |
| R100_D100 | I content | 0.23% [0.18%, 0.29%] | 0.09% | 928.8 s | 312.5 s |
| R300_D100 | credential | 0.12% [0.09%, 0.14%] | 0.04% | 1043.6 s | 304.5 s |
| R300_D100 | F content | 0.12% [0.10%, 0.14%] | 0.04% | 924.8 s | 312.6 s |
| R300_D100 | I content | 0.12% [0.09%, 0.14%] | 0.04% | 924.6 s | 310.7 s |

| Cell | Packet | Departure to arrival at its destination, mean | Std dev |
|---|---|---|---|
| R1_D100 | credential (at C) | 360.2 s | 262.7 s |
| R1_D100 | F content (at F) | 362.4 s | 263.9 s |
| R1_D100 | I content (at I) | 360.9 s | 263.0 s |
| R100_D100 | credential (at C) | 361.8 s | 264.6 s |
| R100_D100 | F content (at F) | 360.1 s | 263.8 s |
| R100_D100 | I content (at I) | 358.9 s | 262.8 s |
| R300_D100 | credential (at C) | 361.7 s | 265.0 s |
| R300_D100 | F content (at F) | 359.3 s | 263.7 s |
| R300_D100 | I content (at I) | 359.3 s | 263.5 s |

| Cell | Observer, first half of the window [95% CI] | Second half [95% CI] | Second minus first [95% CI] | Agree |
|---|---|---|---|---|
| R1_D100 | 3.73% [3.09%, 4.38%] | 4.88% [4.23%, 5.54%] | +1.15 [+0.18, +2.11] | no |
| R100_D100 | 2.60% [2.30%, 2.90%] | 2.39% [2.11%, 2.68%] | -0.21 [-0.65, +0.24] | yes |
| R300_D100 | 1.47% [1.35%, 1.59%] | 1.34% [1.22%, 1.46%] | -0.13 [-0.29, +0.04] | yes |

| Configuration | Cell | Real transactions introduced in the window | Never finalized (quorum timeout) |
|---|---|---|---|
| Main run | R1_D100 | 19,876 | 0 |
| Main run | R100_D100 | 30,822 | 0 |
| Main run | R300_D100 | 92,737 | 0 |
| Every hold off | R1_D100 | 19,878 | 0 |
| Every hold off | R100_D100 | 28,466 | 0 |
| Every hold off | R300_D100 | 85,710 | 0 |
| Credential path sets the record time | R1_D100 | 19,945 | 467 |
| Credential path sets the record time | R100_D100 | 31,923 | 767 |
| Credential path sets the record time | R300_D100 | 95,819 | 2,318 |
| Content paths set the record time | R1_D100 | 19,962 | 0 |
| Content paths set the record time | R100_D100 | 32,267 | 0 |
| Content paths set the record time | R300_D100 | 96,841 | 0 |
| F content path sets the record time | R1_D100 | 19,890 | 0 |
| F content path sets the record time | R100_D100 | 46,598 | 0 |
| F content path sets the record time | R300_D100 | 139,658 | 0 |

| Cell | F and I confirmations set by the match board |
|---|---|
| R1_D100 | 50.3% |
| R100_D100 | 50.6% |
| R300_D100 | 50.2% |

## Packet type revealed

The observer scored as if told each packet's true type, one density per type, on the same records as the pooled observer. It covers the first hop only: no likelihood follows packets across later links. The typed observer can have fewer feasible devices, so both chance rates and both multiples are shown.

| Configuration | Cell | Pooled observer [95% CI] | Chance | Multiple | Told the type [95% CI] | Chance | Multiple | Lead over pooled [95% CI] | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Main run | R1_D100 | 4.30% [3.85%, 4.76%] | 1.11% | ×3.86 | 4.20% [3.79%, 4.65%] | 1.13% | ×3.73 | -0.10 [-0.22, +0.02] | 7.1% | 0.000% | pass |
| Main run | R100_D100 | 2.49% [2.29%, 2.70%] | 0.55% | ×4.53 | 2.49% [2.29%, 2.70%] | 0.56% | ×4.46 | -0.01 [-0.09, +0.07] | 4.2% | 0.000% | pass |
| Main run | R300_D100 | 1.41% [1.32%, 1.50%] | 0.28% | ×5.09 | 1.38% [1.30%, 1.47%] | 0.28% | ×4.95 | -0.02 [-0.05, +0.01] | 4.1% | 0.000% | pass |
| Every hold off | R1_D100 | 1.34% [1.11%, 1.57%] | 0.55% | ×2.44 | 1.34% [1.12%, 1.57%] | 0.55% | ×2.44 | +0.00 [+0.00, +0.00] | 7.1% | 0.000% | pass |
| Every hold off | R100_D100 | 0.94% [0.83%, 1.04%] | 0.28% | ×3.37 | 0.94% [0.83%, 1.05%] | 0.28% | ×3.37 | +0.00 [+0.00, +0.00] | 3.0% | 0.000% | pass |
| Every hold off | R300_D100 | 0.46% [0.42%, 0.50%] | 0.14% | ×3.35 | 0.46% [0.42%, 0.50%] | 0.14% | ×3.36 | +0.00 [+0.00, +0.00] | 2.0% | 0.000% | pass |
| Credential path sets the record time | R1_D100 | 4.26% [3.76%, 4.76%] | 1.10% | ×3.86 | 4.22% [3.76%, 4.71%] | 1.13% | ×3.75 | -0.04 [-0.18, +0.09] | 14.1% | 0.000% | pass |
| Credential path sets the record time | R100_D100 | 2.49% [2.27%, 2.70%] | 0.55% | ×4.53 | 2.51% [2.32%, 2.71%] | 0.56% | ×4.48 | +0.02 [-0.05, +0.09] | 9.3% | 0.000% | pass |
| Credential path sets the record time | R300_D100 | 1.35% [1.27%, 1.43%] | 0.27% | ×4.94 | 1.35% [1.27%, 1.42%] | 0.28% | ×4.83 | -0.00 [-0.04, +0.03] | 4.2% | 0.000% | pass |
| Content paths set the record time | R1_D100 | 11.09% [10.62%, 11.59%] | 1.04% | ×10.67 | 14.85% [14.31%, 15.42%] | 1.04% | ×14.26 | +3.76 [+3.35, +4.17] | 36.2% | 0.065% | pass |
| Content paths set the record time | R100_D100 | 12.33% [11.85%, 12.83%] | 4.55% | ×2.71 | 14.51% [13.98%, 15.05%] | 4.55% | ×3.19 | +2.18 [+1.83, +2.53] | 26.8% | 0.000% | pass |
| Content paths set the record time | R300_D100 | 6.76% [6.59%, 6.93%] | 2.27% | ×2.98 | 8.08% [7.89%, 8.26%] | 2.27% | ×3.56 | +1.32 [+1.17, +1.48] | 15.3% | 0.000% | pass |
| F content path sets the record time | R1_D100 | 5.61% [5.26%, 5.97%] | 1.01% | ×5.56 | 16.39% [15.93%, 16.84%] | 1.04% | ×15.71 | +10.77 [+10.27, +11.27] | 44.1% | 0.005% | pass |
| F content path sets the record time | R100_D100 | 7.40% [7.06%, 7.73%] | 3.12% | ×2.37 | 13.93% [13.59%, 14.29%] | 3.12% | ×4.46 | +6.54 [+6.18, +6.90] | 29.7% | 0.002% | pass |
| F content path sets the record time | R300_D100 | 4.05% [3.93%, 4.17%] | 1.56% | ×2.59 | 7.97% [7.82%, 8.12%] | 1.56% | ×5.10 | +3.91 [+3.78, +4.06] | 16.6% | 0.001% | pass |

| Configuration | Cell | Packet type | Pooled observer submission hit [95% CI] | Told the type [95% CI] | Random rate, pooled | Random rate, told the type |
|---|---|---|---|---|---|---|
| Main run | R1_D100 | credential | 0.46% [0.37%, 0.56%] | 0.49% [0.41%, 0.59%] | 0.17% | 0.18% |
| Main run | R1_D100 | F content | 0.36% [0.27%, 0.44%] | 0.37% [0.29%, 0.46%] | 0.17% | 0.18% |
| Main run | R1_D100 | I content | 0.44% [0.34%, 0.55%] | 0.41% [0.32%, 0.49%] | 0.17% | 0.18% |
| Main run | R100_D100 | credential | 0.22% [0.17%, 0.27%] | 0.23% [0.18%, 0.29%] | 0.09% | 0.09% |
| Main run | R100_D100 | F content | 0.27% [0.21%, 0.33%] | 0.17% [0.13%, 0.21%] | 0.09% | 0.09% |
| Main run | R100_D100 | I content | 0.23% [0.18%, 0.29%] | 0.34% [0.29%, 0.39%] | 0.09% | 0.09% |
| Main run | R300_D100 | credential | 0.12% [0.09%, 0.14%] | 0.09% [0.07%, 0.11%] | 0.04% | 0.04% |
| Main run | R300_D100 | F content | 0.12% [0.10%, 0.14%] | 0.07% [0.05%, 0.09%] | 0.04% | 0.04% |
| Main run | R300_D100 | I content | 0.12% [0.09%, 0.14%] | 0.21% [0.18%, 0.24%] | 0.04% | 0.04% |
| Every hold off | R1_D100 | credential | 0.27% [0.20%, 0.34%] | 0.49% [0.39%, 0.59%] | 0.18% | 0.18% |
| Every hold off | R1_D100 | F content | 0.34% [0.26%, 0.42%] | 0.49% [0.40%, 0.59%] | 0.18% | 0.18% |
| Every hold off | R1_D100 | I content | 0.37% [0.29%, 0.45%] | 0.02% [0.00%, 0.04%] | 0.18% | 0.18% |
| Every hold off | R100_D100 | credential | 0.18% [0.13%, 0.22%] | 0.25% [0.20%, 0.31%] | 0.09% | 0.09% |
| Every hold off | R100_D100 | F content | 0.15% [0.11%, 0.19%] | 0.23% [0.18%, 0.28%] | 0.09% | 0.09% |
| Every hold off | R100_D100 | I content | 0.15% [0.10%, 0.19%] | 0.00% [0.00%, 0.00%] | 0.09% | 0.09% |
| Every hold off | R300_D100 | credential | 0.07% [0.05%, 0.09%] | 0.10% [0.08%, 0.13%] | 0.05% | 0.05% |
| Every hold off | R300_D100 | F content | 0.07% [0.05%, 0.09%] | 0.11% [0.09%, 0.14%] | 0.05% | 0.05% |
| Every hold off | R300_D100 | I content | 0.07% [0.06%, 0.09%] | 0.00% [0.00%, 0.00%] | 0.05% | 0.05% |
| Credential path sets the record time | R1_D100 | credential | 0.92% [0.79%, 1.05%] | 0.72% [0.61%, 0.83%] | 0.15% | 0.16% |
| Credential path sets the record time | R1_D100 | F content | 0.40% [0.32%, 0.48%] | 0.43% [0.33%, 0.52%] | 0.15% | 0.16% |
| Credential path sets the record time | R1_D100 | I content | 0.44% [0.35%, 0.53%] | 0.55% [0.45%, 0.67%] | 0.15% | 0.16% |
| Credential path sets the record time | R100_D100 | credential | 0.37% [0.30%, 0.43%] | 0.18% [0.13%, 0.23%] | 0.08% | 0.08% |
| Credential path sets the record time | R100_D100 | F content | 0.15% [0.10%, 0.20%] | 0.26% [0.21%, 0.33%] | 0.08% | 0.08% |
| Credential path sets the record time | R100_D100 | I content | 0.19% [0.14%, 0.24%] | 0.46% [0.39%, 0.54%] | 0.08% | 0.08% |
| Credential path sets the record time | R300_D100 | credential | 0.19% [0.16%, 0.22%] | 0.02% [0.01%, 0.03%] | 0.04% | 0.04% |
| Credential path sets the record time | R300_D100 | F content | 0.10% [0.08%, 0.12%] | 0.16% [0.13%, 0.18%] | 0.04% | 0.04% |
| Credential path sets the record time | R300_D100 | I content | 0.09% [0.07%, 0.11%] | 0.21% [0.18%, 0.24%] | 0.04% | 0.04% |
| Content paths set the record time | R1_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.16% | 0.16% |
| Content paths set the record time | R1_D100 | F content | 3.80% [3.53%, 4.06%] | 5.34% [5.01%, 5.65%] | 0.16% | 0.16% |
| Content paths set the record time | R1_D100 | I content | 3.68% [3.40%, 3.97%] | 5.55% [5.20%, 5.90%] | 0.16% | 0.16% |
| Content paths set the record time | R100_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.08% | 0.08% |
| Content paths set the record time | R100_D100 | F content | 1.93% [1.80%, 2.08%] | 2.92% [2.74%, 3.10%] | 0.08% | 0.08% |
| Content paths set the record time | R100_D100 | I content | 1.86% [1.72%, 2.02%] | 2.59% [2.42%, 2.78%] | 0.08% | 0.08% |
| Content paths set the record time | R300_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.04% | 0.04% |
| Content paths set the record time | R300_D100 | F content | 0.88% [0.82%, 0.94%] | 1.82% [1.73%, 1.91%] | 0.04% | 0.04% |
| Content paths set the record time | R300_D100 | I content | 0.97% [0.90%, 1.04%] | 0.91% [0.85%, 0.98%] | 0.04% | 0.04% |
| F content path sets the record time | R1_D100 | credential | 0.01% [0.00%, 0.03%] | 0.00% [0.00%, 0.00%] | 0.11% | 0.16% |
| F content path sets the record time | R1_D100 | F content | 7.51% [7.12%, 7.89%] | 14.38% [13.92%, 14.88%] | 0.11% | 0.16% |
| F content path sets the record time | R1_D100 | I content | 0.02% [0.00%, 0.04%] | 0.00% [0.00%, 0.00%] | 0.11% | 0.16% |
| F content path sets the record time | R100_D100 | credential | 0.00% [0.00%, 0.01%] | 0.00% [0.00%, 0.00%] | 0.06% | 0.08% |
| F content path sets the record time | R100_D100 | F content | 4.05% [3.87%, 4.24%] | 7.77% [7.51%, 8.03%] | 0.06% | 0.08% |
| F content path sets the record time | R100_D100 | I content | 0.00% [0.00%, 0.01%] | 0.00% [0.00%, 0.00%] | 0.06% | 0.08% |
| F content path sets the record time | R300_D100 | credential | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.03% | 0.04% |
| F content path sets the record time | R300_D100 | F content | 1.96% [1.89%, 2.04%] | 3.94% [3.84%, 4.05%] | 0.03% | 0.04% |
| F content path sets the record time | R300_D100 | I content | 0.00% [0.00%, 0.01%] | 0.00% [0.00%, 0.00%] | 0.03% | 0.04% |

## Label shuffle

| Configuration | Cell | Vantage | Shuffled accuracy [95% CI] | Chance | Pass |
|---|---|---|---|---|---|
| Main run | R1_D100 | Passive observer | 0.94% [0.76%, 1.13%] | 0.98% | pass |
| Main run | R1_D100 | First hop | 0.93% [0.76%, 1.11%] | 0.98% | pass |
| Main run | R1_D100 | Credential processor | 0.94% [0.76%, 1.12%] | 0.98% | pass |
| Main run | R1_D100 | Validator | 0.90% [0.73%, 1.06%] | 0.98% | pass |
| Main run | R1_D100 | Gatekeeper | 0.92% [0.75%, 1.10%] | 0.98% | pass |
| Main run | R1_D100 | Content server | 0.99% [0.85%, 1.15%] | 0.98% | pass |
| Main run | R1_D100 | Combined | 0.94% [0.77%, 1.11%] | 0.98% | pass |
| Main run | R100_D100 | Passive observer | 0.45% [0.37%, 0.53%] | 0.49% | pass |
| Main run | R100_D100 | First hop | 0.45% [0.38%, 0.53%] | 0.49% | pass |
| Main run | R100_D100 | Credential processor | 0.45% [0.37%, 0.53%] | 0.49% | pass |
| Main run | R100_D100 | Validator | 0.54% [0.46%, 0.63%] | 0.48% | pass |
| Main run | R100_D100 | Gatekeeper | 0.44% [0.36%, 0.52%] | 0.49% | pass |
| Main run | R100_D100 | Content server | 0.50% [0.42%, 0.57%] | 0.48% | pass |
| Main run | R100_D100 | Combined | 0.46% [0.38%, 0.53%] | 0.49% | pass |
| Main run | R300_D100 | Passive observer | 0.26% [0.23%, 0.30%] | 0.24% | pass |
| Main run | R300_D100 | First hop | 0.26% [0.22%, 0.30%] | 0.24% | pass |
| Main run | R300_D100 | Credential processor | 0.26% [0.23%, 0.30%] | 0.24% | pass |
| Main run | R300_D100 | Validator | 0.24% [0.21%, 0.28%] | 0.24% | pass |
| Main run | R300_D100 | Gatekeeper | 0.26% [0.22%, 0.29%] | 0.24% | pass |
| Main run | R300_D100 | Content server | 0.23% [0.21%, 0.26%] | 0.24% | pass |
| Main run | R300_D100 | Combined | 0.26% [0.22%, 0.29%] | 0.24% | pass |
| Every hold off | R1_D100 | Passive observer | 0.01% [0.00%, 0.02%] | 0.02% | fail |
| Every hold off | R1_D100 | First hop | 0.01% [0.00%, 0.02%] | 0.02% | fail |
| Every hold off | R1_D100 | Credential processor | 0.01% [0.00%, 0.02%] | 0.02% | fail |
| Every hold off | R1_D100 | Validator | 0.01% [0.00%, 0.02%] | 0.02% | fail |
| Every hold off | R1_D100 | Gatekeeper | 0.02% [0.01%, 0.03%] | 0.02% | pass |
| Every hold off | R1_D100 | Content server | 0.02% [0.00%, 0.04%] | 0.02% | pass |
| Every hold off | R1_D100 | Combined | 0.01% [0.00%, 0.02%] | 0.02% | fail |
| Every hold off | R100_D100 | Passive observer | 0.07% [0.04%, 0.10%] | 0.08% | pass |
| Every hold off | R100_D100 | First hop | 0.07% [0.04%, 0.10%] | 0.08% | pass |
| Every hold off | R100_D100 | Credential processor | 0.07% [0.04%, 0.10%] | 0.08% | pass |
| Every hold off | R100_D100 | Validator | 0.07% [0.04%, 0.11%] | 0.08% | pass |
| Every hold off | R100_D100 | Gatekeeper | 0.07% [0.04%, 0.11%] | 0.08% | pass |
| Every hold off | R100_D100 | Content server | 0.06% [0.03%, 0.08%] | 0.07% | pass |
| Every hold off | R100_D100 | Combined | 0.07% [0.04%, 0.10%] | 0.08% | pass |
| Every hold off | R300_D100 | Passive observer | 0.04% [0.03%, 0.05%] | 0.04% | pass |
| Every hold off | R300_D100 | First hop | 0.04% [0.03%, 0.05%] | 0.04% | pass |
| Every hold off | R300_D100 | Credential processor | 0.04% [0.03%, 0.05%] | 0.04% | pass |
| Every hold off | R300_D100 | Validator | 0.04% [0.03%, 0.05%] | 0.04% | pass |
| Every hold off | R300_D100 | Gatekeeper | 0.04% [0.03%, 0.05%] | 0.04% | pass |
| Every hold off | R300_D100 | Content server | 0.04% [0.02%, 0.05%] | 0.04% | pass |
| Every hold off | R300_D100 | Combined | 0.04% [0.03%, 0.05%] | 0.04% | pass |
| Credential path sets the record time | R1_D100 | Passive observer | 1.03% [0.84%, 1.22%] | 0.99% | pass |
| Credential path sets the record time | R1_D100 | First hop | 1.03% [0.84%, 1.22%] | 0.99% | pass |
| Credential path sets the record time | R1_D100 | Credential processor | 1.01% [0.83%, 1.21%] | 0.99% | pass |
| Credential path sets the record time | R1_D100 | Validator | 1.01% [0.83%, 1.20%] | 0.98% | pass |
| Credential path sets the record time | R1_D100 | Gatekeeper | 1.03% [0.86%, 1.21%] | 0.99% | pass |
| Credential path sets the record time | R1_D100 | Content server | 1.11% [0.93%, 1.31%] | 0.99% | pass |
| Credential path sets the record time | R1_D100 | Combined | 1.03% [0.87%, 1.21%] | 0.99% | pass |
| Credential path sets the record time | R100_D100 | Passive observer | 0.55% [0.47%, 0.63%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | First hop | 0.54% [0.46%, 0.62%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | Credential processor | 0.54% [0.46%, 0.63%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | Validator | 0.42% [0.35%, 0.51%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | Gatekeeper | 0.54% [0.47%, 0.63%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | Content server | 0.50% [0.44%, 0.56%] | 0.49% | pass |
| Credential path sets the record time | R100_D100 | Combined | 0.54% [0.46%, 0.62%] | 0.49% | pass |
| Credential path sets the record time | R300_D100 | Passive observer | 0.24% [0.20%, 0.27%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | First hop | 0.24% [0.21%, 0.27%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | Credential processor | 0.24% [0.21%, 0.27%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | Validator | 0.22% [0.19%, 0.25%] | 0.25% | pass |
| Credential path sets the record time | R300_D100 | Gatekeeper | 0.24% [0.21%, 0.27%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | Content server | 0.24% [0.22%, 0.26%] | 0.24% | pass |
| Credential path sets the record time | R300_D100 | Combined | 0.24% [0.21%, 0.27%] | 0.24% | pass |
| Content paths set the record time | R1_D100 | Passive observer | 0.80% [0.69%, 0.90%] | 0.99% | fail |
| Content paths set the record time | R1_D100 | First hop | 0.79% [0.69%, 0.91%] | 0.99% | fail |
| Content paths set the record time | R1_D100 | Credential processor | 0.79% [0.67%, 0.90%] | 0.99% | fail |
| Content paths set the record time | R1_D100 | Validator | 0.94% [0.81%, 1.08%] | 0.99% | pass |
| Content paths set the record time | R1_D100 | Gatekeeper | 0.76% [0.65%, 0.87%] | 0.99% | fail |
| Content paths set the record time | R1_D100 | Content server | 0.78% [0.68%, 0.88%] | 0.99% | fail |
| Content paths set the record time | R1_D100 | Combined | 0.78% [0.69%, 0.88%] | 0.99% | fail |
| Content paths set the record time | R100_D100 | Passive observer | 4.37% [4.04%, 4.70%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | First hop | 4.36% [4.04%, 4.68%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Credential processor | 4.34% [4.03%, 4.65%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Validator | 4.58% [4.16%, 5.01%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Gatekeeper | 4.27% [3.96%, 4.59%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Content server | 4.38% [4.10%, 4.68%] | 4.55% | pass |
| Content paths set the record time | R100_D100 | Combined | 4.34% [4.05%, 4.66%] | 4.55% | pass |
| Content paths set the record time | R300_D100 | Passive observer | 2.21% [2.11%, 2.32%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | First hop | 2.22% [2.12%, 2.33%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Credential processor | 2.23% [2.12%, 2.33%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Validator | 2.23% [2.11%, 2.36%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Gatekeeper | 2.22% [2.12%, 2.33%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Content server | 2.23% [2.13%, 2.33%] | 2.27% | pass |
| Content paths set the record time | R300_D100 | Combined | 2.23% [2.13%, 2.33%] | 2.27% | pass |
| F content path sets the record time | R1_D100 | Passive observer | 1.03% [0.85%, 1.24%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | First hop | 1.04% [0.87%, 1.23%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Credential processor | 1.05% [0.87%, 1.26%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Validator | 0.92% [0.76%, 1.09%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Gatekeeper | 1.09% [0.91%, 1.31%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Content server | 1.29% [0.88%, 1.81%] | 0.99% | pass |
| F content path sets the record time | R1_D100 | Combined | 1.08% [0.89%, 1.30%] | 0.99% | pass |
| F content path sets the record time | R100_D100 | Passive observer | 3.23% [3.03%, 3.41%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | First hop | 3.23% [3.06%, 3.40%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Credential processor | 3.22% [3.05%, 3.40%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Validator | 3.23% [3.03%, 3.44%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Gatekeeper | 3.19% [3.03%, 3.36%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Content server | 3.22% [3.08%, 3.37%] | 3.12% | pass |
| F content path sets the record time | R100_D100 | Combined | 3.22% [3.05%, 3.38%] | 3.12% | pass |
| F content path sets the record time | R300_D100 | Passive observer | 1.58% [1.52%, 1.64%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | First hop | 1.57% [1.51%, 1.63%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | Credential processor | 1.57% [1.52%, 1.63%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | Validator | 1.55% [1.48%, 1.62%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | Gatekeeper | 1.58% [1.52%, 1.64%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | Content server | 1.58% [1.53%, 1.63%] | 1.56% | pass |
| F content path sets the record time | R300_D100 | Combined | 1.57% [1.52%, 1.63%] | 1.56% | pass |

### Shuffle test (observer)

| Cell | Shuffle mismatches | Feasible-count mismatches | Exact expected accuracy | Exact expected chance | Mean accuracy over permutations (sd) | Mean chance over permutations | Interval coverage | Scored accuracy | Scored percentile |
|---|---|---|---|---|---|---|---|---|---|
| R1_D100 | 0 | 0 | 0.990% | 0.990% | 0.982% (0.092%) | 0.990% | 92.0% | 0.906% | 15.5% |
| R100_D100 | 0 | 0 | 0.486% | 0.486% | 0.488% (0.046%) | 0.486% | 92.0% | 0.509% | 64.5% |
| R300_D100 | 0 | 0 | 0.244% | 0.244% | 0.244% (0.016%) | 0.244% | 94.0% | 0.232% | 24.5% |

## Controls

### Every hold off

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 1.34% [1.12%, 1.57%] | 0.55% | ×2.44 [2.04, 2.87] | reference | 19,878 | 7.1% | 0.000% | pass |
| First hop, credential | 1.34% [1.12%, 1.56%] | 0.55% | ×2.44 [2.04, 2.85] | +0.00 [+0.00, +0.00] | 397,560 | 4.1% | 0.000% | pass |
| Combined | 2.59% [2.37%, 2.81%] | 0.70% | ×3.68 [3.38, 4.00] | +1.25 [+1.16, +1.34] | 397,560 | 41.6% | 0.134% | fail |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.66% | 1.33% [1.11%, 1.56%] | 0.55% | ×2.42 | +0.00 [+0.00, +0.00] | 197,423 | 4.2% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.29% | 1.38% [1.18%, 1.59%] | 0.55% | ×2.52 | +0.01 [-0.04, +0.07] | 116,455 | 5.2% | 0.000% | pass |
| destination only | yes | 11.95% | 9.61% [8.98%, 10.21%] | 1.58% | ×6.06 | +8.23 [+7.65, +8.81] | 47,491 | 55.2% | 1.131% | fail |
| credential first relay + content destination | yes | 0.49% | 14.18% [12.57%, 15.84%] | 2.09% | ×6.79 | +12.99 [+11.41, +14.59] | 1,940 | 76.9% | 1.598% | fail |
| content first relay + content destination | yes | 0.50% | 13.43% [11.98%, 14.98%] | 2.10% | ×6.40 | +11.52 [+9.90, +13.14] | 1,980 | 61.3% | 0.051% | fail |
| content first relay + credential destination | yes | 0.52% | unstable | 0.55% | | | 2,074 | | | unstable (167 runs needed) |
| second relay + destination | yes | 1.41% | 10.05% [9.08%, 11.07%] | 1.60% | ×6.27 | +9.21 [+8.20, +10.11] | 5,592 | 66.0% | 1.377% | fail |
| three or more roles, with a destination | yes | 0.14% | unstable | 1.62% | | | 557 | | | unstable (112 runs needed) |
| second relay + first relay | no | 1.15% | 1.45% [1.08%, 1.81%] | 0.55% | ×2.64 | +0.00 [+0.00, +0.00] | 4,562 | 7.7% | 0.000% | pass |
| second relay + second relay | no | 0.53% | unstable | 0.55% | | | 2,097 | | | unstable (179 runs needed) |
| gatekeeper + first relay | no | 2.12% | 1.29% [1.02%, 1.56%] | 0.55% | ×2.36 | +0.05 [-0.19, +0.27] | 8,435 | 14.7% | 0.000% | pass |
| gatekeeper + second relay | no | 1.85% | 1.21% [0.93%, 1.50%] | 0.55% | ×2.21 | +0.04 [-0.22, +0.28] | 7,348 | 7.4% | 0.000% | pass |
| three or more roles, no destination | no | 0.40% | unstable | 0.55% | | | 1,606 | | | unstable (239 runs needed) |
| every record the node can select |  | 15.00% | 9.63% [9.06%, 10.17%] | 1.58% | ×6.08 | +8.29 [+7.78, +8.83] | 59,634 | 54.8% | 1.129% | fail |
| first relay held |  | 4.78% | 3.93% [3.62%, 4.27%] | 0.87% | ×4.53 | +2.55 [+2.28, +2.81] | 18,991 | 47.1% | 0.216% | fail |
| no first relay held |  | 95.22% | 2.52% [2.29%, 2.75%] | 0.69% | ×3.62 | +1.18 [+1.10, +1.27] | 378,569 | 41.5% | 0.129% | fail |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.00 [+0.00, +0.00] | 19,878 |
| D or G | +0.00 [+0.00, +0.00] | 39,756 |

#### R100_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 0.94% [0.82%, 1.04%] | 0.28% | ×3.37 [2.96, 3.76] | reference | 28,466 | 3.0% | 0.000% | pass |
| First hop, credential | 0.94% [0.83%, 1.05%] | 0.28% | ×3.37 [2.98, 3.76] | +0.00 [+0.00, +0.00] | 569,320 | 1.4% | 0.000% | pass |
| Combined | 1.57% [1.48%, 1.67%] | 0.36% | ×4.42 [4.16, 4.70] | +0.63 [+0.58, +0.69] | 569,320 | 22.4% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.65% | 0.94% [0.83%, 1.05%] | 0.28% | ×3.37 | +0.00 [+0.00, +0.00] | 282,661 | 1.4% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.29% | 0.94% [0.83%, 1.05%] | 0.28% | ×3.37 | -0.00 [-0.03, +0.02] | 166,755 | 2.3% | 0.000% | pass |
| destination only | yes | 11.96% | 5.24% [4.92%, 5.58%] | 0.79% | ×6.62 | +4.28 [+3.93, +4.63] | 68,081 | 33.0% | 0.001% | pass |
| credential first relay + content destination | yes | 0.48% | 6.97% [6.11%, 7.82%] | 1.05% | ×6.64 | +6.20 [+5.21, +7.17] | 2,711 | 44.7% | 0.000% | pass |
| content first relay + content destination | yes | 0.52% | 6.73% [5.74%, 7.78%] | 1.05% | ×6.42 | +6.26 [+5.20, +7.32] | 2,973 | 57.7% | 0.505% | fail |
| content first relay + credential destination | yes | 0.52% | unstable | 0.28% | | | 2,936 | | | unstable (239 runs needed) |
| second relay + destination | yes | 1.41% | 5.03% [4.59%, 5.53%] | 0.79% | ×6.36 | +4.12 [+3.63, +4.59] | 8,011 | 31.4% | 0.012% | pass |
| three or more roles, with a destination | yes | 0.12% | unstable | 0.80% | | | 686 | | | unstable (148 runs needed) |
| second relay + first relay | no | 1.16% | 0.97% [0.73%, 1.24%] | 0.28% | ×3.47 | +0.00 [+0.00, +0.00] | 6,626 | 8.1% | 0.000% | pass |
| second relay + second relay | no | 0.52% | unstable | 0.28% | | | 2,935 | | | unstable (162 runs needed) |
| gatekeeper + first relay | no | 2.11% | 0.82% [0.64%, 1.01%] | 0.28% | ×2.97 | -0.10 [-0.25, +0.04] | 12,001 | 5.9% | 0.000% | pass |
| gatekeeper + second relay | no | 1.86% | 0.99% [0.81%, 1.19%] | 0.28% | ×3.57 | +0.08 [-0.08, +0.25] | 10,599 | 6.6% | 0.000% | pass |
| three or more roles, no destination | no | 0.41% | unstable | 0.28% | | | 2,345 | | | unstable (313 runs needed) |
| every record the node can select |  | 15.00% | 5.17% [4.85%, 5.51%] | 0.79% | ×6.53 | +4.23 [+3.89, +4.58] | 85,398 | 31.8% | 0.001% | pass |
| first relay held |  | 4.79% | 2.10% [1.92%, 2.29%] | 0.44% | ×4.79 | +1.26 [+1.08, +1.43] | 27,247 | 31.6% | 0.000% | pass |
| no first relay held |  | 95.21% | 1.54% [1.45%, 1.64%] | 0.35% | ×4.40 | +0.60 [+0.55, +0.65] | 542,073 | 22.2% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.00 [+0.00, +0.00] | 28,466 |
| D or G | +0.00 [+0.00, +0.00] | 56,932 |

#### R300_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 0.46% [0.43%, 0.50%] | 0.14% | ×3.35 [3.10, 3.62] | reference | 85,710 | 2.0% | 0.000% | pass |
| First hop, credential | 0.46% [0.43%, 0.50%] | 0.14% | ×3.35 [3.09, 3.62] | -0.00 [-0.00, +0.00] | 1,714,200 | 1.2% | 0.000% | pass |
| Combined | 0.79% [0.76%, 0.83%] | 0.18% | ×4.49 [4.29, 4.68] | +0.33 [+0.30, +0.35] | 1,714,200 | 11.0% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.68% | 0.46% [0.43%, 0.50%] | 0.14% | ×3.36 | -0.00 [-0.00, +0.00] | 851,573 | 1.3% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.26% | 0.46% [0.42%, 0.49%] | 0.14% | ×3.31 | -0.00 [-0.01, +0.01] | 501,589 | 1.3% | 0.000% | pass |
| destination only | yes | 11.94% | 2.67% [2.52%, 2.82%] | 0.39% | ×6.76 | +2.20 [+2.04, +2.37] | 204,641 | 13.4% | 0.000% | pass |
| credential first relay + content destination | yes | 0.49% | 3.51% [3.06%, 3.94%] | 0.52% | ×6.71 | +3.00 [+2.54, +3.46] | 8,442 | 19.1% | 0.000% | pass |
| content first relay + content destination | yes | 0.51% | 3.67% [3.21%, 4.12%] | 0.52% | ×7.05 | +3.29 [+2.86, +3.74] | 8,825 | 12.6% | 0.000% | pass |
| content first relay + credential destination | yes | 0.52% | 0.56% [0.41%, 0.71%] | 0.14% | ×4.03 | +0.00 [+0.00, +0.00] | 8,978 | 7.7% | 0.000% | pass |
| second relay + destination | yes | 1.40% | 2.66% [2.41%, 2.93%] | 0.40% | ×6.72 | +2.23 [+1.98, +2.50] | 23,938 | 19.2% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | 2.65% [2.07%, 3.26%] | 0.39% | ×6.82 | +1.99 [+1.39, +2.65] | 2,306 | 37.1% | 0.000% | pass |
| second relay + first relay | no | 1.15% | 0.48% [0.39%, 0.57%] | 0.14% | ×3.49 | +0.00 [+0.00, +0.00] | 19,746 | 2.8% | 0.000% | pass |
| second relay + second relay | no | 0.53% | unstable | 0.14% | | | 9,018 | | | unstable (162 runs needed) |
| gatekeeper + first relay | no | 2.10% | 0.51% [0.44%, 0.59%] | 0.14% | ×3.70 | +0.07 [-0.00, +0.14] | 35,990 | 3.2% | 0.000% | pass |
| gatekeeper + second relay | no | 1.87% | 0.51% [0.42%, 0.60%] | 0.14% | ×3.70 | +0.02 [-0.05, +0.09] | 32,138 | 1.7% | 0.000% | pass |
| three or more roles, no destination | no | 0.41% | unstable | 0.14% | | | 7,016 | | | unstable (136 runs needed) |
| every record the node can select |  | 15.00% | 2.65% [2.50%, 2.80%] | 0.39% | ×6.73 | +2.19 [+2.04, +2.35] | 257,130 | 13.2% | 0.000% | pass |
| first relay held |  | 4.78% | 1.16% [1.06%, 1.25%] | 0.22% | ×5.29 | +0.69 [+0.61, +0.78] | 81,981 | 12.2% | 0.000% | pass |
| no first relay held |  | 95.22% | 0.77% [0.74%, 0.81%] | 0.17% | ×4.44 | +0.31 [+0.29, +0.33] | 1,632,219 | 10.9% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.00 [-0.00, +0.00] | 85,710 |
| D or G | +0.00 [+0.00, +0.00] | 171,420 |

### Credential path sets the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 96.0% |
| R100_D100 | 96.1% |
| R300_D100 | 96.0% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 4.26% [3.80%, 4.76%] | 1.10% | ×3.86 [3.45, 4.32] | reference | 19,478 | 13.5% | 0.000% | pass |
| First hop, credential | 4.29% [3.81%, 4.78%] | 1.10% | ×3.89 [3.46, 4.33] | +0.03 [-0.00, +0.06] | 389,560 | 9.0% | 0.000% | pass |
| Combined | 4.47% [4.03%, 4.93%] | 1.13% | ×3.97 [3.58, 4.37] | +0.21 [+0.15, +0.27] | 389,560 | 8.0% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.70% | 4.25% [3.78%, 4.74%] | 1.10% | ×3.86 | +0.00 [-0.04, +0.04] | 193,608 | 9.3% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.21% | 4.34% [3.87%, 4.83%] | 1.10% | ×3.93 | +0.08 [+0.01, +0.16] | 113,790 | 8.4% | 0.000% | pass |
| destination only | yes | 11.93% | 5.55% [5.12%, 5.98%] | 1.26% | ×4.39 | +1.22 [+1.00, +1.44] | 46,470 | 12.0% | 0.000% | pass |
| credential first relay + content destination | yes | 0.53% | 5.06% [4.21%, 5.91%] | 1.34% | ×3.76 | +1.75 [+0.64, +2.83] | 2,056 | 22.7% | 0.000% | pass |
| content first relay + content destination | yes | 0.48% | 6.86% [5.79%, 7.99%] | 1.35% | ×5.08 | +2.14 [+0.91, +3.36] | 1,866 | 31.4% | 0.000% | pass |
| content first relay + credential destination | yes | 0.55% | 4.59% [3.78%, 5.46%] | 1.10% | ×4.16 | +0.19 [-0.14, +0.50] | 2,137 | 28.9% | 0.000% | pass |
| second relay + destination | yes | 1.38% | 4.66% [3.95%, 5.35%] | 1.27% | ×3.68 | +0.87 [+0.36, +1.38] | 5,383 | 12.5% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | unstable | 1.26% | | | 522 | | | unstable (218 runs needed) |
| second relay + first relay | no | 1.15% | 4.56% [3.84%, 5.28%] | 1.10% | ×4.14 | +0.04 [-0.11, +0.20] | 4,471 | 14.8% | 0.000% | pass |
| second relay + second relay | no | 0.54% | 4.21% [3.34%, 5.07%] | 1.10% | ×3.82 | +0.24 [+0.05, +0.46] | 2,115 | 28.9% | 0.000% | pass |
| gatekeeper + first relay | no | 2.14% | 4.52% [3.94%, 5.08%] | 1.10% | ×4.10 | +0.18 [-0.18, +0.52] | 8,339 | 10.1% | 0.000% | pass |
| gatekeeper + second relay | no | 1.87% | 4.48% [3.85%, 5.11%] | 1.10% | ×4.07 | -0.01 [-0.33, +0.33] | 7,271 | 15.1% | 0.000% | pass |
| three or more roles, no destination | no | 0.39% | 4.24% [3.20%, 5.39%] | 1.10% | ×3.84 | +0.46 [-0.07, +1.00] | 1,532 | 20.4% | 0.000% | pass |
| every record the node can select |  | 15.00% | 5.45% [5.05%, 5.85%] | 1.26% | ×4.31 | +1.19 [+0.98, +1.40] | 58,434 | 10.9% | 0.000% | pass |
| first relay held |  | 4.84% | 4.83% [4.34%, 5.34%] | 1.15% | ×4.18 | +0.51 [+0.21, +0.78] | 18,869 | 13.3% | 0.000% | pass |
| no first relay held |  | 95.16% | 4.45% [3.99%, 4.90%] | 1.13% | ×3.96 | +0.20 [+0.14, +0.26] | 370,691 | 7.9% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.03 [-0.05, +0.10] | 19,478 |
| D or G | +0.14 [+0.07, +0.21] | 38,956 |

#### R100_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 2.49% [2.28%, 2.70%] | 0.55% | ×4.53 [4.15, 4.91] | reference | 31,156 | 9.7% | 0.000% | pass |
| First hop, credential | 2.49% [2.28%, 2.71%] | 0.55% | ×4.53 [4.15, 4.94] | -0.00 [-0.02, +0.02] | 623,120 | 6.8% | 0.000% | pass |
| Combined | 2.60% [2.39%, 2.79%] | 0.56% | ×4.63 [4.26, 4.97] | +0.11 [+0.07, +0.15] | 623,120 | 6.1% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.67% | 2.50% [2.29%, 2.71%] | 0.55% | ×4.55 | +0.01 [-0.02, +0.03] | 309,527 | 7.0% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.25% | 2.44% [2.24%, 2.64%] | 0.55% | ×4.45 | -0.02 [-0.07, +0.02] | 182,254 | 8.2% | 0.000% | pass |
| destination only | yes | 11.95% | 3.25% [3.06%, 3.44%] | 0.63% | ×5.14 | +0.77 [+0.62, +0.92] | 74,468 | 10.5% | 0.000% | pass |
| credential first relay + content destination | yes | 0.50% | 3.57% [3.01%, 4.13%] | 0.67% | ×5.31 | +1.09 [+0.35, +1.81] | 3,109 | 28.9% | 0.000% | pass |
| content first relay + content destination | yes | 0.51% | 3.31% [2.72%, 3.97%] | 0.67% | ×4.93 | +0.82 [+0.10, +1.50] | 3,171 | 24.2% | 0.000% | pass |
| content first relay + credential destination | yes | 0.53% | 2.57% [2.00%, 3.15%] | 0.55% | ×4.68 | +0.00 [-0.24, +0.24] | 3,311 | 23.6% | 0.000% | pass |
| second relay + destination | yes | 1.38% | 3.13% [2.79%, 3.49%] | 0.63% | ×4.95 | +0.56 [+0.24, +0.87] | 8,629 | 20.1% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | unstable | 0.63% | | | 780 | | | unstable (167 runs needed) |
| second relay + first relay | no | 1.15% | 2.69% [2.28%, 3.12%] | 0.55% | ×4.89 | +0.01 [-0.08, +0.11] | 7,182 | 17.0% | 0.000% | pass |
| second relay + second relay | no | 0.52% | 2.64% [2.10%, 3.24%] | 0.55% | ×4.81 | +0.06 [-0.03, +0.19] | 3,256 | 19.6% | 0.000% | pass |
| gatekeeper + first relay | no | 2.09% | 2.56% [2.25%, 2.88%] | 0.55% | ×4.66 | +0.05 [-0.15, +0.26] | 13,007 | 7.6% | 0.000% | pass |
| gatekeeper + second relay | no | 1.90% | 2.68% [2.32%, 3.05%] | 0.55% | ×4.89 | +0.10 [-0.09, +0.27] | 11,853 | 14.8% | 0.000% | pass |
| three or more roles, no destination | no | 0.41% | 2.29% [1.66%, 2.97%] | 0.55% | ×4.17 | +0.12 [-0.27, +0.47] | 2,573 | 18.9% | 0.000% | pass |
| every record the node can select |  | 15.00% | 3.23% [3.06%, 3.41%] | 0.63% | ×5.12 | +0.74 [+0.61, +0.87] | 93,468 | 10.6% | 0.000% | pass |
| first relay held |  | 4.78% | 2.78% [2.57%, 3.01%] | 0.57% | ×4.83 | +0.23 [+0.10, +0.36] | 29,780 | 8.9% | 0.000% | pass |
| no first relay held |  | 95.22% | 2.59% [2.39%, 2.80%] | 0.56% | ×4.62 | +0.11 [+0.07, +0.14] | 593,340 | 6.2% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.02 [-0.07, +0.03] | 31,156 |
| D or G | +0.02 [-0.02, +0.05] | 62,312 |

#### R300_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 1.35% [1.27%, 1.43%] | 0.27% | ×4.94 [4.66, 5.22] | reference | 93,501 | 3.9% | 0.000% | pass |
| First hop, credential | 1.36% [1.28%, 1.44%] | 0.27% | ×4.97 [4.68, 5.26] | +0.01 [+0.00, +0.02] | 1,870,020 | 2.9% | 0.000% | pass |
| Combined | 1.41% [1.34%, 1.48%] | 0.28% | ×5.04 [4.79, 5.30] | +0.06 [+0.04, +0.07] | 1,870,020 | 3.0% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.69% | 1.36% [1.28%, 1.44%] | 0.27% | ×4.95 | +0.00 [-0.00, +0.01] | 929,199 | 2.9% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.23% | 1.36% [1.29%, 1.44%] | 0.27% | ×4.97 | +0.01 [-0.01, +0.03] | 546,685 | 3.0% | 0.000% | pass |
| destination only | yes | 11.94% | 1.70% [1.64%, 1.76%] | 0.31% | ×5.40 | +0.35 [+0.29, +0.41] | 223,217 | 4.6% | 0.000% | pass |
| credential first relay + content destination | yes | 0.50% | 1.85% [1.57%, 2.14%] | 0.34% | ×5.53 | +0.62 [+0.34, +0.90] | 9,335 | 7.5% | 0.000% | pass |
| content first relay + content destination | yes | 0.51% | 2.03% [1.72%, 2.34%] | 0.33% | ×6.06 | +0.62 [+0.31, +0.92] | 9,612 | 11.6% | 0.000% | pass |
| content first relay + credential destination | yes | 0.53% | 1.37% [1.15%, 1.61%] | 0.27% | ×5.02 | +0.05 [-0.01, +0.11] | 9,827 | 7.1% | 0.000% | pass |
| second relay + destination | yes | 1.40% | 1.60% [1.46%, 1.76%] | 0.31% | ×5.10 | +0.24 [+0.10, +0.39] | 26,100 | 8.8% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | unstable | 0.31% | | | 2,412 | | | unstable (129 runs needed) |
| second relay + first relay | no | 1.16% | 1.42% [1.25%, 1.61%] | 0.27% | ×5.19 | +0.07 [+0.03, +0.12] | 21,670 | 5.9% | 0.000% | pass |
| second relay + second relay | no | 0.51% | 1.17% [0.95%, 1.39%] | 0.27% | ×4.27 | +0.02 [-0.04, +0.08] | 9,501 | 5.7% | 0.000% | pass |
| gatekeeper + first relay | no | 2.11% | 1.44% [1.33%, 1.55%] | 0.27% | ×5.27 | -0.04 [-0.12, +0.04] | 39,446 | 5.2% | 0.000% | pass |
| gatekeeper + second relay | no | 1.89% | 1.34% [1.20%, 1.48%] | 0.27% | ×4.88 | +0.06 [-0.03, +0.14] | 35,330 | 4.0% | 0.000% | pass |
| three or more roles, no destination | no | 0.41% | 1.34% [1.08%, 1.60%] | 0.27% | ×4.90 | +0.00 [-0.18, +0.17] | 7,686 | 9.0% | 0.000% | pass |
| every record the node can select |  | 15.00% | 1.70% [1.64%, 1.76%] | 0.31% | ×5.39 | +0.35 [+0.29, +0.40] | 280,503 | 4.7% | 0.000% | pass |
| first relay held |  | 4.81% | 1.54% [1.45%, 1.62%] | 0.29% | ×5.36 | +0.13 [+0.07, +0.19] | 89,890 | 4.3% | 0.000% | pass |
| no first relay held |  | 95.19% | 1.40% [1.33%, 1.48%] | 0.28% | ×5.02 | +0.05 [+0.04, +0.07] | 1,780,130 | 3.0% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.01 [-0.01, +0.03] | 93,501 |
| D or G | +0.04 [+0.02, +0.06] | 187,002 |

### Content paths set the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 98.2% |
| R100_D100 | 98.0% |
| R300_D100 | 98.0% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 11.09% [10.62%, 11.59%] | 1.04% | ×10.67 [10.21, 11.14] | reference | 19,962 | 26.1% | 0.005% | pass |
| First hop, credential | 11.15% [10.70%, 11.62%] | 1.04% | ×10.72 [10.29, 11.17] | +0.06 [+0.03, +0.09] | 399,240 | 20.6% | 0.008% | pass |
| Combined | 11.89% [11.42%, 12.35%] | 1.04% | ×11.43 [10.98, 11.88] | +0.79 [+0.72, +0.87] | 399,240 | 23.6% | 0.016% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.68% | 11.04% [10.58%, 11.47%] | 1.04% | ×10.61 | -0.10 [-0.15, -0.04] | 198,323 | 20.9% | 0.006% | pass |
| one relay or gatekeeper role | no | 29.25% | 11.25% [10.76%, 11.77%] | 1.04% | ×10.82 | +0.30 [+0.19, +0.40] | 116,771 | 20.9% | 0.000% | pass |
| destination only | yes | 11.94% | 15.73% [15.22%, 16.27%] | 1.04% | ×15.13 | +4.65 [+4.38, +4.91] | 47,681 | 41.3% | 0.094% | pass |
| credential first relay + content destination | yes | 0.52% | 17.58% [16.00%, 19.23%] | 1.04% | ×16.89 | +6.90 [+5.44, +8.34] | 2,088 | 50.0% | 0.239% | fail |
| content first relay + content destination | yes | 0.48% | 21.09% [19.03%, 23.12%] | 1.04% | ×20.29 | +9.68 [+8.02, +11.30] | 1,901 | 54.0% | 0.158% | fail |
| content first relay + credential destination | yes | 0.55% | 12.80% [11.53%, 14.04%] | 1.04% | ×12.31 | +1.78 [+1.09, +2.49] | 2,188 | 48.2% | 0.000% | pass |
| second relay + destination | yes | 1.37% | 15.98% [15.13%, 16.87%] | 1.04% | ×15.36 | +4.73 [+4.05, +5.44] | 5,481 | 44.0% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.14% | 13.89% [11.05%, 16.76%] | 1.04% | ×13.37 | +3.47 [+1.48, +5.42] | 547 | 43.4% | 0.000% | pass |
| second relay + first relay | no | 1.15% | 12.46% [11.52%, 13.37%] | 1.04% | ×11.99 | +0.80 [+0.37, +1.25] | 4,598 | 44.8% | 0.000% | pass |
| second relay + second relay | no | 0.54% | 11.13% [9.84%, 12.46%] | 1.04% | ×10.71 | +0.33 [-0.05, +0.73] | 2,138 | 40.0% | 0.047% | pass |
| gatekeeper + first relay | no | 2.13% | 12.71% [11.93%, 13.49%] | 1.04% | ×12.22 | +1.31 [+0.92, +1.71] | 8,496 | 39.8% | 0.129% | fail |
| gatekeeper + second relay | no | 1.87% | 11.54% [10.79%, 12.25%] | 1.04% | ×11.10 | +0.00 [-0.29, +0.31] | 7,454 | 27.4% | 0.013% | pass |
| three or more roles, no destination | no | 0.39% | 11.12% [9.57%, 12.75%] | 1.04% | ×10.68 | -0.06 [-0.98, +0.85] | 1,574 | 36.0% | 0.064% | pass |
| every record the node can select |  | 15.00% | 15.87% [15.39%, 16.35%] | 1.04% | ×15.26 | +4.78 [+4.56, +5.01] | 59,886 | 40.0% | 0.082% | pass |
| first relay held |  | 4.83% | 14.02% [13.40%, 14.59%] | 1.04% | ×13.48 | +2.67 [+2.32, +3.02] | 19,271 | 37.4% | 0.088% | pass |
| no first relay held |  | 95.17% | 11.78% [11.32%, 12.25%] | 1.04% | ×11.33 | +0.70 [+0.62, +0.77] | 379,969 | 23.1% | 0.016% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.10 [-0.20, +0.01] | 19,962 |
| D or G | +1.48 [+1.31, +1.65] | 39,924 |

#### R100_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 12.33% [11.81%, 12.82%] | 4.55% | ×2.71 [2.60, 2.82] | reference | 32,267 | 27.1% | 0.003% | pass |
| First hop, credential | 12.38% [11.86%, 12.86%] | 4.55% | ×2.72 [2.61, 2.83] | +0.05 [+0.01, +0.09] | 645,340 | 23.1% | 0.004% | pass |
| Combined | 12.64% [12.15%, 13.12%] | 4.55% | ×2.78 [2.67, 2.89] | +0.30 [+0.24, +0.36] | 645,340 | 24.1% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.74% | 12.31% [11.82%, 12.80%] | 4.55% | ×2.71 | -0.01 [-0.06, +0.04] | 320,973 | 23.1% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.18% | 12.50% [11.99%, 13.01%] | 4.55% | ×2.75 | +0.10 [+0.02, +0.17] | 188,295 | 23.4% | 0.006% | pass |
| destination only | yes | 11.91% | 14.06% [13.57%, 14.56%] | 4.55% | ×3.09 | +1.77 [+1.55, +1.98] | 76,859 | 32.0% | 0.000% | pass |
| credential first relay + content destination | yes | 0.51% | 15.86% [14.47%, 17.27%] | 4.55% | ×3.49 | +2.81 [+1.88, +3.76] | 3,279 | 50.4% | 0.000% | fail |
| content first relay + content destination | yes | 0.51% | 15.40% [14.12%, 16.66%] | 4.55% | ×3.39 | +3.74 [+2.68, +4.83] | 3,292 | 59.2% | 0.516% | fail |
| content first relay + credential destination | yes | 0.52% | 12.74% [11.52%, 14.00%] | 4.55% | ×2.80 | +0.78 [+0.36, +1.19] | 3,328 | 37.8% | 0.000% | pass |
| second relay + destination | yes | 1.42% | 13.79% [12.97%, 14.63%] | 4.55% | ×3.03 | +1.21 [+0.69, +1.77] | 9,165 | 48.3% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.14% | 16.86% [14.30%, 19.42%] | 4.55% | ×3.71 | +2.28 [+0.35, +4.05] | 878 | 73.3% | 0.569% | fail |
| second relay + first relay | no | 1.17% | 12.63% [11.80%, 13.45%] | 4.55% | ×2.78 | +0.44 [+0.19, +0.69] | 7,522 | 40.4% | 0.040% | pass |
| second relay + second relay | no | 0.51% | 11.93% [10.75%, 13.20%] | 4.55% | ×2.62 | -0.06 [-0.34, +0.21] | 3,295 | 37.8% | 0.000% | pass |
| gatekeeper + first relay | no | 2.08% | 12.62% [11.95%, 13.25%] | 4.55% | ×2.78 | +0.34 [+0.12, +0.53] | 13,418 | 29.4% | 0.007% | pass |
| gatekeeper + second relay | no | 1.91% | 11.89% [11.10%, 12.64%] | 4.55% | ×2.62 | -0.08 [-0.34, +0.18] | 12,358 | 29.8% | 0.000% | pass |
| three or more roles, no destination | no | 0.41% | 11.91% [10.67%, 13.19%] | 4.55% | ×2.62 | +0.04 [-0.40, +0.49] | 2,678 | 40.8% | 0.336% | fail |
| every record the node can select |  | 15.00% | 14.12% [13.67%, 14.57%] | 4.55% | ×3.11 | +1.79 [+1.60, +1.97] | 96,801 | 33.4% | 0.000% | pass |
| first relay held |  | 4.78% | 13.28% [12.71%, 13.88%] | 4.55% | ×2.92 | +1.03 [+0.83, +1.25] | 30,839 | 30.1% | 0.003% | pass |
| no first relay held |  | 95.22% | 12.60% [12.09%, 13.09%] | 4.55% | ×2.77 | +0.26 [+0.20, +0.32] | 614,501 | 23.9% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.10 [-0.18, -0.02] | 32,267 |
| D or G | +0.57 [+0.48, +0.66] | 64,534 |

#### R300_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 6.76% [6.59%, 6.93%] | 2.27% | ×2.98 [2.90, 3.05] | reference | 96,841 | 11.4% | 0.001% | pass |
| First hop, credential | 6.78% [6.61%, 6.95%] | 2.27% | ×2.98 [2.91, 3.06] | +0.02 [+0.00, +0.04] | 1,936,820 | 10.1% | 0.002% | pass |
| Combined | 6.95% [6.78%, 7.12%] | 2.27% | ×3.06 [2.99, 3.13] | +0.19 [+0.16, +0.22] | 1,936,820 | 12.0% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.67% | 6.76% [6.59%, 6.93%] | 2.27% | ×2.97 | -0.01 [-0.04, +0.01] | 962,059 | 10.2% | 0.002% | pass |
| one relay or gatekeeper role | no | 29.27% | 6.80% [6.62%, 6.97%] | 2.27% | ×2.99 | +0.06 [+0.03, +0.09] | 566,910 | 10.2% | 0.001% | pass |
| destination only | yes | 11.94% | 7.87% [7.70%, 8.03%] | 2.27% | ×3.46 | +1.12 [+1.02, +1.22] | 231,242 | 16.9% | 0.000% | pass |
| credential first relay + content destination | yes | 0.51% | 8.55% [8.10%, 8.97%] | 2.27% | ×3.76 | +1.49 [+1.08, +1.90] | 9,804 | 26.0% | 0.000% | pass |
| content first relay + content destination | yes | 0.50% | 8.08% [7.53%, 8.70%] | 2.27% | ×3.56 | +1.46 [+1.00, +1.92] | 9,738 | 29.7% | 0.000% | pass |
| content first relay + credential destination | yes | 0.52% | 7.22% [6.67%, 7.76%] | 2.27% | ×3.18 | +0.58 [+0.37, +0.78] | 10,056 | 18.5% | 0.000% | pass |
| second relay + destination | yes | 1.40% | 7.93% [7.57%, 8.27%] | 2.27% | ×3.49 | +1.03 [+0.79, +1.28] | 27,189 | 22.2% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.13% | 7.26% [6.32%, 8.26%] | 2.27% | ×3.19 | +0.80 [-0.04, +1.70] | 2,494 | 30.0% | 0.000% | pass |
| second relay + first relay | no | 1.15% | 6.89% [6.54%, 7.26%] | 2.27% | ×3.03 | +0.23 [+0.10, +0.35] | 22,180 | 15.6% | 0.005% | pass |
| second relay + second relay | no | 0.50% | 6.75% [6.28%, 7.27%] | 2.27% | ×2.97 | -0.05 [-0.18, +0.07] | 9,780 | 19.0% | 0.000% | pass |
| gatekeeper + first relay | no | 2.10% | 7.09% [6.83%, 7.35%] | 2.27% | ×3.12 | +0.28 [+0.16, +0.40] | 40,615 | 12.0% | 0.002% | pass |
| gatekeeper + second relay | no | 1.90% | 6.81% [6.55%, 7.08%] | 2.27% | ×3.00 | +0.00 [-0.10, +0.10] | 36,723 | 14.2% | 0.014% | pass |
| three or more roles, no destination | no | 0.41% | 7.40% [6.83%, 7.99%] | 2.27% | ×3.25 | +0.22 [+0.01, +0.43] | 8,030 | 27.3% | 0.062% | pass |
| every record the node can select |  | 15.00% | 7.88% [7.72%, 8.03%] | 2.27% | ×3.47 | +1.11 [+1.02, +1.21] | 290,523 | 17.0% | 0.000% | pass |
| first relay held |  | 4.77% | 7.32% [7.12%, 7.54%] | 2.27% | ×3.22 | +0.55 [+0.47, +0.63] | 92,393 | 16.3% | 0.000% | pass |
| no first relay held |  | 95.23% | 6.93% [6.77%, 7.09%] | 2.27% | ×3.05 | +0.17 [+0.14, +0.20] | 1,844,427 | 11.9% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.02 [-0.02, +0.07] | 96,841 |
| D or G | +0.34 [+0.30, +0.38] | 193,682 |

### F content path sets the record time

| Cell | Intended path's share |
|---|---|
| R1_D100 | 96.8% |
| R100_D100 | 96.9% |
| R300_D100 | 96.9% |

#### R1_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 5.61% [5.25%, 6.00%] | 1.01% | ×5.56 [5.20, 5.95] | reference | 19,890 | 14.4% | 0.000% | pass |
| First hop, credential | 5.64% [5.30%, 5.98%] | 1.01% | ×5.58 [5.25, 5.92] | +0.03 [-0.00, +0.05] | 397,800 | 10.4% | 0.000% | pass |
| Combined | 6.48% [6.15%, 6.82%] | 1.01% | ×6.42 [6.09, 6.75] | +0.87 [+0.78, +0.96] | 397,800 | 26.6% | 0.060% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.64% | 5.53% [5.18%, 5.89%] | 1.01% | ×5.48 | -0.08 [-0.16, -0.01] | 197,456 | 10.2% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.34% | 5.61% [5.23%, 6.00%] | 1.01% | ×5.56 | -0.01 [-0.12, +0.11] | 116,713 | 11.1% | 0.000% | pass |
| destination only | yes | 11.95% | 11.60% [11.21%, 11.95%] | 1.01% | ×11.49 | +5.98 [+5.74, +6.23] | 47,534 | 45.7% | 0.402% | fail |
| credential first relay + content destination | yes | 0.50% | 14.73% [13.05%, 16.49%] | 1.01% | ×14.60 | +8.86 [+7.28, +10.40] | 1,975 | 85.5% | 4.405% | fail |
| content first relay + content destination | yes | 0.50% | 15.03% [13.79%, 16.27%] | 1.01% | ×14.89 | +9.52 [+8.28, +10.73] | 1,996 | 74.2% | 2.255% | fail |
| content first relay + credential destination | yes | 0.52% | 6.05% [4.98%, 7.14%] | 1.01% | ×5.99 | +0.39 [-0.05, +0.83] | 2,065 | 28.9% | 0.000% | pass |
| second relay + destination | yes | 1.40% | 11.81% [11.07%, 12.47%] | 1.01% | ×11.70 | +6.19 [+5.45, +6.91] | 5,589 | 52.4% | 0.089% | fail |
| three or more roles, with a destination | yes | 0.13% | 11.55% [8.87%, 14.38%] | 1.01% | ×11.43 | +7.24 [+4.83, +9.79] | 511 | 62.4% | 0.196% | fail |
| second relay + first relay | no | 1.13% | 5.68% [4.96%, 6.44%] | 1.01% | ×5.63 | +0.49 [+0.14, +0.88] | 4,504 | 20.7% | 0.000% | pass |
| second relay + second relay | no | 0.51% | 5.53% [4.48%, 6.61%] | 1.01% | ×5.47 | -0.10 [-0.45, +0.28] | 2,045 | 16.1% | 0.000% | pass |
| gatekeeper + first relay | no | 2.11% | 5.88% [5.41%, 6.39%] | 1.01% | ×5.83 | +0.23 [-0.08, +0.53] | 8,379 | 20.5% | 0.000% | pass |
| gatekeeper + second relay | no | 1.85% | 5.17% [4.68%, 5.72%] | 1.01% | ×5.12 | -0.16 [-0.44, +0.11] | 7,352 | 19.9% | 0.000% | pass |
| three or more roles, no destination | no | 0.42% | 7.20% [6.01%, 8.49%] | 1.01% | ×7.13 | +0.12 [-0.71, +0.90] | 1,681 | 27.0% | 0.000% | pass |
| every record the node can select |  | 15.00% | 11.64% [11.30%, 11.97%] | 1.01% | ×11.53 | +6.03 [+5.81, +6.26] | 59,670 | 46.0% | 0.427% | fail |
| first relay held |  | 4.76% | 7.74% [7.32%, 8.22%] | 1.01% | ×7.67 | +2.19 [+1.92, +2.46] | 18,919 | 47.9% | 0.534% | fail |
| no first relay held |  | 95.24% | 6.42% [6.08%, 6.76%] | 1.01% | ×6.36 | +0.80 [+0.71, +0.89] | 378,881 | 25.7% | 0.047% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.00 [-0.10, +0.10] | 19,890 |
| D or G | +0.45 [+0.35, +0.55] | 39,780 |

#### R100_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 7.40% [7.06%, 7.71%] | 3.12% | ×2.37 [2.26, 2.47] | reference | 46,598 | 15.3% | 0.000% | pass |
| First hop, credential | 7.40% [7.08%, 7.72%] | 3.12% | ×2.37 [2.27, 2.47] | +0.01 [-0.02, +0.03] | 931,960 | 12.8% | 0.000% | pass |
| Combined | 7.81% [7.50%, 8.10%] | 3.12% | ×2.50 [2.40, 2.59] | +0.42 [+0.36, +0.47] | 931,960 | 22.9% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.67% | 7.37% [7.05%, 7.71%] | 3.12% | ×2.36 | -0.04 [-0.09, +0.00] | 462,886 | 12.3% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.26% | 7.36% [7.05%, 7.66%] | 3.12% | ×2.36 | +0.02 [-0.04, +0.08] | 272,726 | 14.5% | 0.002% | pass |
| destination only | yes | 11.95% | 10.20% [9.88%, 10.50%] | 3.12% | ×3.26 | +2.81 [+2.66, +2.97] | 111,375 | 32.6% | 0.003% | pass |
| credential first relay + content destination | yes | 0.50% | 11.96% [10.98%, 12.86%] | 3.12% | ×3.83 | +4.65 [+3.90, +5.40] | 4,664 | 52.6% | 0.150% | fail |
| content first relay + content destination | yes | 0.50% | 11.66% [10.84%, 12.46%] | 3.12% | ×3.73 | +4.51 [+3.57, +5.43] | 4,682 | 46.2% | 0.000% | pass |
| content first relay + credential destination | yes | 0.51% | 8.13% [7.32%, 8.92%] | 3.12% | ×2.60 | +0.08 [-0.17, +0.34] | 4,787 | 22.2% | 0.000% | pass |
| second relay + destination | yes | 1.40% | 10.21% [9.68%, 10.76%] | 3.12% | ×3.27 | +2.93 [+2.45, +3.39] | 13,019 | 36.7% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.14% | 11.52% [9.81%, 13.43%] | 3.12% | ×3.69 | +3.08 [+1.61, +4.51] | 1,267 | 64.5% | 0.000% | fail |
| second relay + first relay | no | 1.16% | 7.51% [6.97%, 8.04%] | 3.12% | ×2.40 | +0.19 [+0.04, +0.35] | 10,833 | 13.9% | 0.009% | pass |
| second relay + second relay | no | 0.52% | 7.44% [6.74%, 8.14%] | 3.12% | ×2.38 | -0.25 [-0.47, -0.04] | 4,849 | 19.6% | 0.062% | pass |
| gatekeeper + first relay | no | 2.11% | 7.60% [7.13%, 8.08%] | 3.12% | ×2.43 | +0.20 [+0.07, +0.33] | 19,676 | 16.3% | 0.005% | pass |
| gatekeeper + second relay | no | 1.87% | 7.41% [7.01%, 7.81%] | 3.12% | ×2.37 | -0.14 [-0.37, +0.08] | 17,431 | 19.7% | 0.000% | pass |
| three or more roles, no destination | no | 0.40% | 7.81% [6.97%, 8.71%] | 3.12% | ×2.50 | +0.00 [-0.40, +0.40] | 3,765 | 17.3% | 0.000% | pass |
| every record the node can select |  | 15.00% | 10.25% [9.96%, 10.53%] | 3.12% | ×3.28 | +2.85 [+2.70, +3.00] | 139,794 | 32.4% | 0.002% | pass |
| first relay held |  | 4.79% | 8.52% [8.17%, 8.84%] | 3.12% | ×2.73 | +1.10 [+0.95, +1.25] | 44,642 | 31.9% | 0.029% | pass |
| no first relay held |  | 95.21% | 7.78% [7.48%, 8.08%] | 3.12% | ×2.49 | +0.38 [+0.32, +0.43] | 887,318 | 22.7% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | +0.00 [-0.06, +0.06] | 46,598 |
| D or G | +0.24 [+0.19, +0.30] | 93,196 |

#### R300_D100

| Vantage | Device named [95% CI] | Chance, feasible set | Multiple of chance [95% CI] | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|
| Passive observer | 4.05% [3.94%, 4.17%] | 1.56% | ×2.59 [2.52, 2.67] | reference | 139,658 | 7.5% | 0.000% | pass |
| First hop, credential | 4.06% [3.95%, 4.18%] | 1.56% | ×2.60 [2.53, 2.67] | +0.01 [-0.00, +0.02] | 2,793,160 | 6.3% | 0.000% | pass |
| Combined | 4.33% [4.22%, 4.43%] | 1.56% | ×2.77 [2.70, 2.83] | +0.27 [+0.25, +0.29] | 2,793,160 | 13.2% | 0.000% | pass |

| Roles the node held | Identifiable | Prevalence | Device named [95% CI] | Chance | Multiple of chance | Lead over observer [95% CI] | Decisions | Top 1% right, upper bound | Coverage above 50% | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| no role | no | 49.70% | 4.04% [3.93%, 4.15%] | 1.56% | ×2.58 | -0.01 [-0.03, +0.01] | 1,388,085 | 6.3% | 0.000% | pass |
| one relay or gatekeeper role | no | 29.24% | 4.08% [3.96%, 4.20%] | 1.56% | ×2.61 | +0.03 [+0.00, +0.05] | 816,716 | 6.9% | 0.000% | pass |
| destination only | yes | 11.93% | 5.85% [5.74%, 5.95%] | 1.56% | ×3.74 | +1.78 [+1.71, +1.86] | 333,120 | 17.4% | 0.001% | pass |
| credential first relay + content destination | yes | 0.50% | 6.70% [6.28%, 7.13%] | 1.56% | ×4.29 | +2.88 [+2.49, +3.27] | 13,900 | 22.8% | 0.000% | pass |
| content first relay + content destination | yes | 0.51% | 6.95% [6.50%, 7.35%] | 1.56% | ×4.45 | +2.49 [+2.10, +2.86] | 14,164 | 27.0% | 0.000% | pass |
| content first relay + credential destination | yes | 0.53% | 4.01% [3.69%, 4.35%] | 1.56% | ×2.57 | +0.07 [-0.04, +0.20] | 14,744 | 8.6% | 0.000% | pass |
| second relay + destination | yes | 1.41% | 5.75% [5.50%, 6.00%] | 1.56% | ×3.68 | +1.83 [+1.64, +2.02] | 39,251 | 23.5% | 0.000% | pass |
| three or more roles, with a destination | yes | 0.14% | 5.51% [4.74%, 6.34%] | 1.56% | ×3.52 | +1.61 [+0.88, +2.28] | 3,795 | 33.4% | 0.000% | pass |
| second relay + first relay | no | 1.16% | 4.05% [3.83%, 4.26%] | 1.56% | ×2.59 | +0.08 [+0.00, +0.16] | 32,514 | 10.0% | 0.000% | pass |
| second relay + second relay | no | 0.51% | 4.33% [4.01%, 4.66%] | 1.56% | ×2.77 | +0.04 [-0.07, +0.15] | 14,257 | 12.4% | 0.000% | pass |
| gatekeeper + first relay | no | 2.09% | 4.18% [3.99%, 4.38%] | 1.56% | ×2.68 | +0.10 [+0.03, +0.18] | 58,455 | 10.3% | 0.000% | pass |
| gatekeeper + second relay | no | 1.88% | 4.08% [3.90%, 4.26%] | 1.56% | ×2.61 | -0.04 [-0.12, +0.04] | 52,639 | 7.8% | 0.000% | pass |
| three or more roles, no destination | no | 0.41% | 3.88% [3.56%, 4.23%] | 1.56% | ×2.48 | +0.08 [-0.10, +0.24] | 11,520 | 8.6% | 0.000% | pass |
| every record the node can select |  | 15.00% | 5.84% [5.74%, 5.93%] | 1.56% | ×3.73 | +1.78 [+1.72, +1.85] | 418,974 | 17.7% | 0.001% | pass |
| first relay held |  | 4.79% | 4.68% [4.55%, 4.82%] | 1.56% | ×3.00 | +0.64 [+0.57, +0.71] | 133,777 | 16.6% | 0.000% | pass |
| no first relay held |  | 95.21% | 4.31% [4.20%, 4.42%] | 1.56% | ×2.76 | +0.25 [+0.23, +0.27] | 2,659,383 | 13.0% | 0.000% | pass |

| First relay as | Lead over observer [95% CI] | Decisions |
|---|---|---|
| A | -0.00 [-0.03, +0.03] | 139,658 |
| D or G | +0.14 [+0.11, +0.17] | 279,316 |

## Cost per run

| Configuration | Cell | Simulation | Scoring | Shuffle test |
|---|---|---|---|---|
| Main run | R1_D100 | 2.0 s | 22.4 s | 0.2 s |
| Main run | R100_D100 | 0.2 s | 45.8 s | 0.1 s |
| Main run | R300_D100 | 0.4 s | 348.3 s | 1.0 s |
| Every hold off | R1_D100 | 2.1 s | 18.8 s | 0.0 s |
| Every hold off | R100_D100 | 0.2 s | 21.7 s | 0.0 s |
| Every hold off | R300_D100 | 0.3 s | 126.9 s | 0.0 s |
| Credential path sets the record time | R1_D100 | 1.8 s | 22.2 s | 0.0 s |
| Credential path sets the record time | R100_D100 | 0.2 s | 53.1 s | 0.0 s |
| Credential path sets the record time | R300_D100 | 0.3 s | 401.5 s | 0.0 s |
| Content paths set the record time | R1_D100 | 1.8 s | 22.0 s | 0.0 s |
| Content paths set the record time | R100_D100 | 0.2 s | 51.9 s | 0.0 s |
| Content paths set the record time | R300_D100 | 0.3 s | 367.8 s | 0.0 s |
| F content path sets the record time | R1_D100 | 1.9 s | 30.9 s | 0.0 s |
| F content path sets the record time | R100_D100 | 0.2 s | 129.9 s | 0.0 s |
| F content path sets the record time | R300_D100 | 0.4 s | 856.9 s | 0.0 s |
