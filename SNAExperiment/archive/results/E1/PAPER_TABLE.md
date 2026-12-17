# Paper table

How often each single compromised component names the device behind a registry record, with 100 decoy transactions in flight and every node compromised in turn. Intervals are 95% and resample whole runs.

## R1_D100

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

## R100_D100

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

## R300_D100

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

