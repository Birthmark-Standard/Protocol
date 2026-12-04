# Results for C3

C3 ran at commit `fe7d698` on the evaluation seed set, with 100 runs per cell. Cells are R = 1 and 100, and R = 300 for decoy knowledge and the coalitions. The tables are in `results/C3/`; `PREDICTIONS_C3.md` states each prediction, its basis and its failure rule.

Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable. An unstable row is marked unstable and is not judged, as the stability rule states. Unstable rows that lie outside their range are listed under the misses all the same.

## Misses

1. **Validator with a gatekeeper (item 3), R = 1.** Predicted 6.0% to 10.5%, lead +1.2 to +5.7 points. Measured 5.11% [4.72%, 5.48%], lead +0.44 [+0.04, +0.84].
2. **Validator with a gatekeeper (item 3), R = 100.** Predicted 3.0% to 5.3%, lead +0.7 to +3.0 points. Measured 2.91% [2.76%, 3.08%], lead +0.46 [+0.24, +0.70].
3. **Validator with C (item 3), every cell.** Predicted 25% to 65%, 15% to 45% and 8% to 35%. Measured 7.51% [6.25%, 8.94%], 4.71% [3.78%, 5.66%] and 2.85% [2.32%, 3.41%].
4. **F with I (item 7).** Predicted 6.5% to 12.5% at R = 1 and 3.3% to 6.5% at R = 100. Measured 5.68% [5.20%, 6.19%] and 3.00% [2.76%, 3.24%].
5. **Destination only (item 8), R = 1.** Predicted 5.0% to 12.5%. Measured 4.73% [4.03%, 5.47%] at k = 3 and 4.91% [4.25%, 5.62%] at k = 5. The other four values of k lie inside.
6. **Leads keep their sign (item 2).** Stated without a failure rule. Nine point estimates change sign between "none known" and one or both operators known. Every one of them has an interval containing zero in both variants. They are listed under item 2.
7. **Unstable rows outside their range.** Not judged under the stability rule.
   - Item 4, observer without the discount: 0.00% in all four cells (no right decision in 20,147 or 30,881). Predicted 3% to 15% (factor 5, R = 1), 0.5% to 10% (factor 25, R = 1), 1.5% to 2.6% (factor 5, R = 100) and 1.2% to 2.6% (factor 25, R = 100).
   - Item 7, first relays: +0.64 (two nodes, two held, R = 1), −0.33 (three nodes, two held, R = 1), −1.09 (six nodes, three held, R = 1) and −0.22 (three nodes, two held, R = 100).
   - Item 7, second relays: −1.05 (three nodes, three held, R = 100).

## Not testable from this run

- **Equal to C2, decision by decision** (items 2, 4, 5 and 6). The full run uses the fresh evaluation seed set, not C2's traffic, so no decision can be paired with C2's. The C2 reproduction test needs C2's raw files, which were not on the machine that ran C3; it was skipped there.

For reference, the "none known" observer measures 4.67% [4.18%, 5.18%], 2.45% [2.24%, 2.68%] and 1.33% [1.25%, 1.42%] at R = 1, 100 and 300. C2 measured 4.77% [4.28%, 5.29%], 2.33% [2.12%, 2.55%] and 1.39% [1.31%, 1.46%].

## Predicted against measured

### 1. Decoy knowledge: chance

Fails if a chance differs from its value by more than 10% of that value.

| Variant | Predicted (R = 1, 100, 300) | Measured | Result |
|---|---|---|---|
| None known | 1.11%, 0.55%, 0.28% | 1.11%, 0.55%, 0.28% | Met |
| One operator known | 2.20%, 0.73%, 0.32% | 2.23%, 0.74%, 0.32% | Met |
| Both known | 100%, 1.10%, 0.37% | 100%, 1.11%, 0.37% | Met |
| Validator with a record-keeping manufacturer | 100%, 1.10%, 0.37% | 100%, 1.19%, 0.39% | Met |

### 2. Decoy knowledge: device-named accuracy

| Variant | Vantage | Cell | Predicted | Measured | Result |
|---|---|---|---|---|---|
| One known | Observer | R = 1 | 9.1% (7.3% to 10.9%) | 8.54% [7.92%, 9.18%] | Met |
| One known | Observer | R = 100 | 3.1% (2.5% to 3.7%) | 3.13% [2.89%, 3.37%] | Met |
| One known | Observer | R = 300 | 1.6% (1.3% to 1.9%) | 1.53% [1.45%, 1.61%] | Met |
| One known | Validator | R = 1 | 10.0% (8.0% to 12.0%) | 9.30% [8.75%, 9.85%] | Met |
| One known | Validator | R = 100 | 3.5% (2.8% to 4.2%) | 3.81% [3.63%, 4.01%] | Met |
| One known | Validator | R = 300 | 1.7% (1.4% to 2.1%) | 1.69% [1.61%, 1.78%] | Met |
| One known | Content server | R = 1 | 10.5% (8.4% to 12.6%) | 10.02% [9.44%, 10.63%] | Met |
| One known | Content server | R = 100 | 3.7% (2.9% to 4.4%) | 3.88% [3.68%, 4.08%] | Met |
| One known | Content server | R = 300 | 1.9% (1.5% to 2.2%) | 1.85% [1.78%, 1.92%] | Met |
| Both known | Observer | R = 1 | 100% | 100.00% | Unstable (no wrong decision) |
| Both known | Observer | R = 100 | 4.6% (3.7% to 5.5%) | 4.47% [4.30%, 4.64%] | Met |
| Both known | Observer | R = 300 | 1.85% (1.5% to 2.2%) | 1.76% [1.69%, 1.83%] | Met |
| Both known | Validator | R = 1 | 100% | 100.00% | Unstable (no wrong decision) |
| Both known | Validator | R = 100 | 5.2% (4.2% to 6.3%) | 5.04% [4.84%, 5.26%] | Met |
| Both known | Validator | R = 300 | 2.0% (1.6% to 2.4%) | 1.97% [1.88%, 2.06%] | Met |
| Record-keeping manufacturer | Validator | R = 1 | 100% | 100.00% | Unstable (no wrong decision) |
| Record-keeping manufacturer | Validator | R = 100 | 5.2% (4.2% to 6.3%) | 5.04% [4.84%, 5.25%] | Met |
| Record-keeping manufacturer | Validator | R = 300 | 2.0% (1.6% to 2.4%) | 1.97% [1.88%, 2.06%] | Met |
| None known | Every vantage | All | Equal to C2, decision by decision | See "Not testable" | Not testable |

The multiples of the observer's rate over "none known" were stated as ×1.91, ×1.33 and ×1.14 (one known) and ×1.96 and ×1.33 (both known, R = 100 and 300). Measured: ×1.83, ×1.28 and ×1.15; ×1.83 and ×1.32. They carry no range of their own.

**Every other vantage moves by the observer's multiple within ±20%.** Met in every variant and cell.

**Leads keep their sign.** Stated without a failure rule. Missed on point estimates. The leads that change sign, none known against the variant:

| Variant, cell | Vantage | None known | Variant |
|---|---|---|---|
| One known, R = 1 | Observer told the type | −0.03 [−0.16, +0.09] | +0.02 [−0.15, +0.22] |
| One known, R = 1 | Gatekeeper | −0.03 [−0.11, +0.04] | +0.06 [−0.05, +0.18] |
| One known, R = 100 | Observer told the type | −0.02 [−0.09, +0.05] | +0.04 [−0.03, +0.12] |
| One known, R = 100 | First hop | +0.01 [−0.01, +0.03] | −0.00 [−0.02, +0.02] |
| One known, R = 100 | Gatekeeper | +0.01 [−0.04, +0.05] | −0.01 [−0.06, +0.03] |
| One known, R = 300 | First hop | +0.00 [−0.01, +0.01] | −0.00 [−0.01, +0.01] |
| Both known, R = 100 | Observer told the type | −0.02 [−0.09, +0.05] | +0.05 [−0.02, +0.12] |
| Both known, R = 100 | Credential processor, all records | −0.01 [−0.03, +0.00] | +0.00 [−0.01, +0.02] |
| Both known, R = 100 | Gatekeeper | +0.01 [−0.04, +0.05] | −0.01 [−0.06, +0.04] |

The leads of the content server, the validator and the combined view keep their sign in every variant and cell.

### 3. Coalition vantages

| Coalition (class) | Cell | Predicted | Measured | Result |
|---|---|---|---|---|
| Validator with a gatekeeper | R = 1 | 6.0% to 10.5%, lead +1.2 to +5.7 | 5.11% [4.72%, 5.48%], lead +0.44 [+0.04, +0.84] | Missed |
| Validator with a gatekeeper | R = 100 | 3.0% to 5.3%, lead +0.7 to +3.0 | 2.91% [2.76%, 3.08%], lead +0.46 [+0.24, +0.70] | Missed |
| Validator with a gatekeeper | R = 300 | 1.5% to 2.67% | 1.51% [1.45%, 1.57%] | Met |
| Validator with C | R = 1 | 25% to 65% | 7.51% [6.25%, 8.94%] | Missed |
| Validator with C | R = 100 | 15% to 45% | 4.71% [3.78%, 5.66%] | Missed |
| Validator with C | R = 300 | 8% to 35% | 2.85% [2.32%, 3.41%] | Missed |
| First relay with C on its path | R = 1 | 88% to 100% | 90.37% [90.00%, 90.76%] | Met |
| First relay with C on its path | R = 100 | 80% to 99% | 82.15% [81.71%, 82.57%] | Met |
| First relay with C on its path | R = 300 | 65% to 97% | 69.18% [68.74%, 69.62%] | Met |
| First relay with F or I on its path | Every cell | 100% | 100.00% | Met as stated; unstable (no wrong decision) |

**Every coalition at least the larger of its two parties, within its interval.** Met. The validator alone measures 4.92%, 2.95% and 1.48% in the same run; the validator with a gatekeeper at R = 100 is 2.91% [2.76%, 3.08%], which contains 2.95%.

### 4. Decoy concentration

| Factor | Quantity | Predicted (R = 1; R = 100) | Measured | Result |
|---|---|---|---|---|
| 5 | Decoy identities | 20; 21 | 20; 21 | Met |
| 25 | Decoy identities | 4; 4 | 4; 4 | Met |
| 5 | Chance | 4.76%; 0.89% | 4.76%; 0.90% | Met |
| 25 | Chance | 20.0%; 1.05% | 20.00%; 1.06% | Met |
| 1 | Observer | Equal to C2 | | Not testable |
| 5 | Observer, no discount | 3% to 15%; 1.5% to 2.6% | 0.00%; 0.00% | Unstable (no right decision); outside range |
| 25 | Observer, no discount | 0.5% to 10%, below chance; 1.2% to 2.6% | 0.00%; 0.00% | Unstable (no right decision); outside range |
| 5 | Observer, discount | At least 99%; 3.7% to 5.5% | 100.00%; 4.46% [4.27%, 4.64%] | R = 1 unstable (no wrong decision), inside; R = 100 met |
| 25 | Observer, discount | At least 99%; 3.7% to 5.5% | 100.00%; 4.47% [4.29%, 4.65%] | R = 1 unstable (no wrong decision), inside; R = 100 met |

The identities are the devices in each cell's tables less the real devices: 1 at R = 1 and 103 at R = 100.

### 5. Decoy volume

| Volume | Chance, R = 1 | Observer, R = 1 | Chance, R = 100 | Observer, R = 100 | Result |
|---|---|---|---|---|---|
| 100 | 1.11% → 1.11% | Equal to C2 | 0.55% → 0.55% | Equal to C2 | Chance met; observer not testable |
| 50 | 2.20% → 2.21% | 7.3% to 10.9% → 8.60% [8.02%, 9.21%] | 0.73% → 0.73% | 2.5% to 3.7% → 3.22% [2.99%, 3.45%] | Met |
| 10 | 10.2% → 10.24% | 25% to 42% → 27.65% [26.81%, 28.49%] | 1.00% → 1.01% | 3.3% to 5.0% → 4.08% [3.86%, 4.28%] | Met |
| 0 | 100% → 100% | 100% → 100.00% | 1.10% → 1.11% | 3.7% to 5.5% → 4.47% [4.29%, 4.65%] | Met; R = 1 unstable (no wrong decision) |

Each cell reads predicted → measured.

**Every component vantage moves by the observer's multiple within ±20%.** Met.

**At volume 0 and R = 1 every vantage names the device on every record and fails the claim criterion.** Met: all nine vantages at 100.00%, and none passes the claim criterion.

### 6. Sanity

| Prediction | Predicted | Measured | Result |
|---|---|---|---|
| C2's R = 1 decisions with default options | Reproduced exactly | | Not testable |
| Counts in flight | Within 3% of their targets in every cell and variant | Largest gaps: real +0.59% (R = 1), decoys +0.86% (volume 10, R = 100) | Met |

### 7. Same-role coalitions

Leads are over the passive observer on the same records, in points.

| Coalition | Records | Predicted R = 1 | Predicted R = 100 | Measured | Result |
|---|---|---|---|---|---|
| First relays, 2, 3 or 6 | Every class | −0.3 to +0.5 | −0.2 to +0.3 | Stable rows: −0.08 to +0.09 (R = 1), −0.10 to +0.08 (R = 100) | Met; four unstable rows outside (see the misses) |
| Second relays, 2, 3 or 6 | At least one held | −0.3 to +1.0 | −0.2 to +0.6 | Stable rows: −0.26 to +0.10 (R = 1), −0.01 to +0.24 (R = 100) | Met; one unstable row outside |
| Second relays, 2, 3 or 6 | None held | −0.3 to +0.3 | −0.2 to +0.2 | −0.12 to +0.01 (R = 1), +0.02 to +0.09 (R = 100) | Met |
| Gatekeepers, two | Every record | −0.3 to +1.5 | −0.2 to +0.8 | −0.05 [−0.23, +0.13]; +0.01 [−0.08, +0.10] | Met |
| Gatekeepers, three | Every record | −0.3 to +1.5 | −0.2 to +0.8 | −0.10 [−0.27, +0.07]; +0.00 [−0.08, +0.09] | Met |
| F with I | Every record | 6.5% to 12.5% | 3.3% to 6.5% | 5.68% [5.20%, 6.19%]; 3.00% [2.76%, 3.24%] | Missed |

**Relay and gatekeeper rows at or below the bound (10.5% and 5.3%).** Met. The highest stable rows are 5.02% at R = 1 and 2.91% at R = 100.

### 8. Compromised nodes

Rates by class, k = 1 to 6. Each list runs over the values of k at which the class has records.

| Class | Cell | Predicted | Measured | Result |
|---|---|---|---|---|
| Content path held at both ends | R = 1 and 100 | 100% | 100.00% at every k | Met (unstable: no wrong decision) |
| Credential path held at both ends | R = 1 | 88% to 100% | k = 4 to 6: 88.93%, 89.77%, 90.31% | Met; k = 2 (88.17%) and 3 (94.00%) unstable |
| Credential path held at both ends | R = 100 | 80% to 99% | k = 3 to 6: 81.60%, 83.13%, 82.59%, 81.37% | Met; k = 2 (81.01%) unstable |
| Destination and second relay | R = 1 | 45% to 90% | k = 2 to 6: 54.96%, 54.34%, 58.17%, 58.05%, 59.00% | Met |
| Destination and second relay | R = 100 | 30% to 75% | k = 2 to 6: 38.25%, 40.75%, 38.37%, 38.74%, 38.94% | Met |
| Destination only | R = 1 | 5.0% to 12.5% | k = 1 to 6: 5.24%, 5.06%, 4.73%, 5.06%, 4.91%, 5.30% | Missed at k = 3 and 5 |
| Destination only | R = 100 | 2.4% to 6.5% | k = 1 to 6: 2.76%, 2.75%, 2.61%, 2.78%, 2.72%, 2.63% | Met |
| Timing roles only | R = 1 | Lead −0.3 to +1.5 | −0.07 to +0.13 | Met |
| Timing roles only | R = 100 | Lead −0.2 to +0.8 | −0.01 to +0.09 | Met |
| No role | R = 1 | Lead −0.3 to +0.3 | k = 1 to 3: −0.04, −0.15, −0.24 | Met; k = 4 to 6 unstable |
| No role | R = 100 | Lead −0.2 to +0.2 | k = 1 to 3: −0.05, −0.06, −0.08 | Met; k = 4 to 6 unstable |
| Every record, k = 6 | R = 1 | 29% to 37% | 31.27% [30.42%, 32.13%] | Met |
| Every record, k = 6 | R = 100 | 25% to 33% | 26.82% [26.02%, 27.60%] | Met |
| Every record, rises with k | R = 1 | Rises | 4.65%, 6.76%, 10.24%, 16.03%, 23.18%, 31.27% | Met |
| Every record, rises with k | R = 100 | Rises | 2.46%, 4.29%, 8.06%, 13.00%, 19.45%, 26.82% | Met |

The class shares were stated without a failure rule. In the order content path at both ends, credential path at both ends, destination and second relay, destination only, timing roles only, no role:

| k | Predicted | Measured, R = 1 | Measured, R = 100 |
|---|---|---|---|
| 2 | 1.1, 0.5, 1.0, 17.4, 56.4, 23.6 | 1.1, 0.5, 1.2, 17.0, 57.4, 22.9 | 1.0, 0.5, 0.9, 16.8, 60.0, 20.8 |
| 4 | 6.2, 3.0, 5.2, 24.7, 56.3, 4.6 | 6.1, 3.0, 5.2, 24.2, 57.4, 4.2 | 6.3, 2.9, 5.2, 24.4, 56.0, 5.1 |
| 6 | 15.2, 6.9, 10.2, 23.8, 43.2, 0.7 | 15.7, 7.0, 10.3, 24.2, 42.2, 0.7 | 15.4, 7.0, 10.3, 23.9, 42.5, 0.9 |

### 9. Several validators

| Vantage | Records | Cell | Predicted | Measured | Result |
|---|---|---|---|---|---|
| Passive observer | Every record | R = 1 | Equal to the one-validator run within its interval | 4.67% [4.18%, 5.16%] against 4.67% | Met |
| Passive observer | Every record | R = 100 | Equal to the one-validator run within its interval | 2.45% [2.23%, 2.66%] against 2.45% | Met |
| Validator, share 50% | Its own devices | R = 1 | 10.0% (7.5% to 12.5%) | 8.99% [8.10%, 9.91%] | Met |
| Validator, share 50% | Its own devices | R = 100 | 5.2% (3.9% to 6.5%) | 5.25% [4.86%, 5.64%] | Met |
| Validator, share 30% | Its own devices | R = 1 | 15.6% (11.7% to 19.5%) | 13.55% [12.55%, 14.75%] | Met |
| Validator, share 30% | Its own devices | R = 100 | 8.4% (6.3% to 10.5%) | 8.54% [7.99%, 9.10%] | Met |
| Validator, share 20% | Its own devices | R = 1 | 21.7% (16.3% to 27.1%) | 17.47% [15.33%, 19.56%] | Met |
| Validator, share 20% | Its own devices | R = 100 | 12.0% (9.0% to 15.0%) | 11.13% [10.26%, 12.08%] | Met |
| Each validator | Other keys' devices | Both | 0% | 0.00% | Met |
| C reading key_ref | C's own transactions | R = 1 | Lead over C without key_ref −0.3 to +5.0 | +0.15 | Met |
| C reading key_ref | C's own transactions | R = 100 | Lead over C without key_ref −0.2 to +2.5 | +0.06 | Met |

The chance rates were stated without ranges: 2.2%, 3.6% and 5.3% at R = 1, and 1.09%, 1.81% and 2.70% at R = 100, for shares 50%, 30% and 20%. Measured: 2.36%, 4.00% and 5.70%; 1.16%, 1.98% and 3.05%.

### Reporting the bound

Every table shows the bound from the posting schedule beside each row it applies to, and marks the rows with a link from a record to its transaction as not applicable. Met.

## The run

| | |
|---|---|
| Code | commit `fe7d698` (`run_info.json`) |
| Seeds | the evaluation seed set (`eval_seed` in `sna/stronger.py`) |
| Jobs | `c3_kc`, `c3_conc`, `c3_vol`, `c3_kc_r300`, `c3_val`, 100 runs each |
| Machine | Windows 11, Python 3.14.10, numpy 2.4.4, scipy 1.18.1, 22 worker processes, Python's UTF-8 mode on |
| Wall time | 146.7 minutes for the five jobs together |

The console output is `results/C3/run_log.txt` and the installed packages are `results/C3/versions_before_run.txt`. The raw files are on the machine that made the run.
