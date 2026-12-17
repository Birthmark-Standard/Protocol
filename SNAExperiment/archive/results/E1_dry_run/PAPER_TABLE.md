# Paper table

How often each single compromised component names the device behind a registry record, with 100 decoy transactions in flight and every node compromised in turn. Intervals are 95% and resample whole runs.

## R1_D100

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

## R100_D100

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

## R300_D100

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

