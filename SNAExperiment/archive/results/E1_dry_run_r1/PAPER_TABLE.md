# Paper table

How often each single compromised component names the device behind a registry record, with 100 decoy transactions in flight and every node compromised in turn. Intervals are 95% and resample whole runs.

## R1_D100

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

