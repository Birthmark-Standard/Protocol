# Results for C6

C6 compares two candidates on the same relay layer: the credential path (C2's main configuration, here with three validators split 50/30/20) and blind-issued one-time certificates, in a natural variant and a lengthened-hold variant, each under the threshold refill rule and the random refill schedule. The first run (items 1 to 15) ran at commit `42509f0` (tag `sna-c6-run1`): `fe7d698` plus the fix logged below. The second run (items 16 to 19) ran at commit `d3d9fc4` (tag `sna-c6-run2`). Both use the evaluation seed set, with 100 runs per cell, at R = 1 and 100. The tables are in `results/C6/` and `results/C6_second/`; `PREDICTIONS_C6.md` states each prediction, its basis and its failure rule.

Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable. An unstable row is marked unstable and is not judged, as the stability rule states. Unstable rows that lie outside their range are listed under the misses all the same.

"Natural" and "lengthened" below mean the threshold rule unless a row says "random schedule".

## Code change after the freeze

The first attempt at this run, at `fe7d698`, stopped at task 550 of 8,400 on an `IndexError` in `sna/onetime.py`. Under the random refill schedule an identity can request certificates in the run without making a capture. The list of identities was built from captures only, so the relabelling of the issuer's identities ran past its end, or, when the identity was not the highest, gave it another identity's label; such an identity's requests were also counted under issuer 0. Commit `42509f0` adds every identity that requested certificates to the list and keeps each one's own issuer. It reaches only `otcR` and `otcLR` under W1, W2 and W-mismatch at R = 100; every task without such an identity gives the same output as at `fe7d698`. The whole of C6 was rerun from `42509f0` into a fresh folder. The partial output of the first attempt is not used.

## Misses, first run

1. **Passive observer (item 1).** Natural, R = 100: 3.16% [3.01%, 3.32%] against 1.5% to 2.9%. Lengthened, R = 1: 5.39% [4.97%, 5.82%] against 1.7% to 2.4%. Lengthened, R = 100: 2.99% [2.84%, 3.13%] against 0.85% to 1.15%.
2. **Destination (item 3).** Natural, R = 1: 5.41% [4.97%, 5.84%] against 5.6% to 10.4%. Lengthened: 5.40% [5.02%, 5.82%] against 1.9% to 3.5% (R = 1), and 2.95% [2.80%, 3.10%] against 0.9% to 1.7% (R = 100).
3. **Destination told each address's issuer (item 3), lengthened.** All six shares and cells above their ranges: 9.61%, 14.31% and 19.04% at R = 1 against 4.8%, 7.2% and 10.0% (±30%); 5.41%, 7.95% and 11.99% at R = 100 against 2.4%, 3.8% and 5.3%.
4. **Issuer alone (item 5), lengthened, R = 1.** Share 30%: 5.77% [4.53%, 7.32%] against 1.3% to 5.1%. Share 20%: 7.26% [5.48%, 9.69%] against 1.5% to 5.9%.
5. **Issuer alone under W1 and W2 (item 5).** Predicted: above its W0 rate, at most three times it. At R = 1 it falls below its W0 rate in every share and variant. At R = 100 it is above, but more than three times it in 7 of 12 share-and-variant pairs (up to 4.38 times).
6. **Issuer with the observer at W0 (item 6), natural.** Predicted within ±0.3 points of the observer (R = 1) and ±0.2 (R = 100). R = 1: −0.65, −0.64 and −0.42. R = 100: −0.44 and −0.31 (issuers at 50% and 30%); −0.19 at 20% is inside.
7. **Issuer with a first relay (item 7), natural.** Predicted lead over the observer −0.3 to +0.5 (R = 1) and −0.2 to +0.3 (R = 100). R = 1: −0.62, −0.57 and −0.35. R = 100: −0.45, −0.30 and −0.22.
8. **Issuer with the destination Registry Node (item 7).** Natural, below its range in five of six cells: 8.23%, 12.82% and 16.69% at R = 1 against 10% to 19%, 13% to 25% and 17% to 32%; 4.89% and 7.54% at R = 100 against 5% to 10% and 8% to 15%. Lengthened: 1.05 to 1.14 times the natural row, against 0.4 to 1.0 times.
9. **K records (item 9).** Credential path, R = 1, K = 3: 6.51% against 6.7% to 17.9%. Natural: R = 1, K = 5 (29.46% against 8.9% to 25.2%) and K = 10 (81.25% against 16.8% to 49.9%); R = 100, K = 5 (21.02% against 4.4% to 13.7%). Lengthened: every K from 2 to 10 in both cells is above its range, by 2.4 to 8.8 times its upper end.
10. **Edit chains (item 10).** At a 100% same-source share the chain is 1.6 to 2.5 times the K-record rate at K = L, in every candidate, not equal to it.
11. **Chance the same in both candidates within 10% (item 11).** The one-time certificates' chance is 32% to 46% above the credential path's in every workload and cell (1.47% against 1.11% at R = 1, W0).
12. **Random schedule equal to the threshold rule, decision by decision (item 15).** Five rows differ, all at R = 100: the observer under W1 (3,314 against 3,313 right) and W-mismatch (6,560 against 6,561), and the first relay under W1 (66,240 against 66,232, natural; 64,302 against 64,303, lengthened) and W-mismatch (131,151 against 131,163, natural).
13. **Unstable rows outside their range.**
    - Item 8, every mode: R = 1, 60-minute window, 0.83% against 1.0% to 4.0%; R = 100, 10-minute window, 0.00%, and 60-minute window, 0.27%, against 0.5% to 2.5%.
    - Item 9, K = 20, R = 1: natural 99.69% against 33.8% to 82.2%, lengthened 99.79% against 6.6% to 17.3%.
    - Item 15, issuer alone under the random schedule, R = 1, share 30%: 0.00% against 2.2% to 4.2%.
14. **The order W0 ≤ W-mismatch at R = 1 (item 11), K = 20.** Reversed on the point estimates for the credential path (95.22% against 94.70%) and the lengthened variant (99.79% against 99.79%, W0 higher in the third decimal). Every K = 20 row involved is unstable except the credential path's W-mismatch row.

## Misses, second run

15. **Issuer alone at a batch of 1 (item 16), R = 100.** 5.58%, 8.28% and 12.09% (shares 50%, 30%, 20%) against 0.9% to 5.2%, 1.5% to 8.0% and 2.2% to 11.2%.
16. **Issuer alone at a batch of 100 (item 16).** R = 1: 4.16% [1.40%, 8.32%] (50%) against 0.7% to 2.1%, and 6.06% [1.15%, 15.59%] (20%) against 0.7% to 2.3%. R = 100: 1.81%, 2.41% and 3.54% against 0.65% to 1.8%, 0.7% to 2.0% and 0.7% to 2.2%.
17. **A dropping destination (item 17), lengthened.** 12.12% to 13.09% at R = 1 against 2.0% to 4.4%, and 7.76% to 7.97% at R = 100 against 1.0% to 2.2%, at every mean delay.
18. **A dropping destination (item 17), credential path, R = 100.** At a mean of 6 hours, 5.81% [5.71%, 5.90%] against 3.1% to 5.7%. Across the mean delays it changes beyond its interval: 5.43% [5.33%, 5.52%] at 30 minutes against 5.81% at 6 hours.
19. **A delaying destination equal to the destination of item 3, within its interval (item 18).** Outside the first run's destination interval in four of six candidate-and-cell pairs: credential path at R = 100 (2.82% and 2.78% against [2.85%, 3.14%]); natural at R = 1 (6.15% against [4.97%, 5.84%]) and R = 100 (2.92% against [2.98%, 3.26%]); lengthened at R = 1 (4.74% against [5.02%, 5.82%]).

## What would favor each candidate

Applied as written in `PREDICTIONS_C6.md` before the run, at equal latency: the lengthened-hold variant (1,175 to 1,184 s) against the credential path (1,162 to 1,170 s).

**Favors blind-issued one-time certificates** if, on every shared vantage (observer, first relay, destination, first relay with the destination, K records, edit chains), its rate is at or below the credential path's within their intervals, and the issuer, alone and with a destination, names devices no more often than C2's validator (5.26% and 2.66%).
- Shared vantages: 130 pairs of rows were compared (every cell and workload). In 54 the lengthened variant's interval lies wholly above the credential path's; in 36 more its rate is above on the point estimate with overlapping intervals; in 5 its interval lies wholly below. Not met.
- Issuer alone, W0, on its own devices' records: threshold rule 3.38%, 5.77% and 7.26% at R = 1 and 1.88%, 2.97% and 4.19% at R = 100 (shares 50%, 30%, 20%), above 5.26% and 2.66% at shares 30% and 20%. Random schedule: 2.02%, 0.00% (unstable) and 4.86%; 1.07%, 1.43% and 2.19%, none above. Over every record, as C2's validator is measured: threshold rule 1.72%, 1.73% and 1.38% (R = 1) and 0.95%, 0.89% and 0.81% (R = 100), none above.
- Issuer with the destination, W0: threshold rule 9.07%, 13.50% and 18.96% at R = 1 and 5.46%, 7.96% and 11.81% at R = 100; random schedule 9.61%, 14.31% and 19.04%; 5.41%, 7.95% and 11.99%. All above.
- Result: **not met**, under both refill rules: the shared vantages and the issuer with the destination each fail it.

**Favors the credential path** if the one-time certificate candidate's rate is above the credential path's on a shared vantage at equal latency, or the issuer with one other party (a destination Registry Node) names devices more often than any single party or pair of the credential path does outside the exact first-relay-with-destination link.
- First clause. Examples at W0, where the intervals lie wholly apart: observer at R = 100, 2.99% [2.84%, 3.13%] against 2.47% [2.32%, 2.61%]; first relay at R = 100, 2.98% against 2.46%; K records at K = 5, 30.06% against 13.05% (R = 1) and 20.89% against 8.36% (R = 100). The 54 such pairs are listed in the section below. **Met.** The random schedule gives the same rates on these vantages (item 15), so this does not depend on the refill rule.
- Second clause. The rule does not say on which records the rates are taken. The numbers: issuer with the destination as above. Credential path, single parties: validator on its own devices' records at shares 50%, 30% and 20%, 8.99%, 13.55% and 17.47% (R = 1) and 5.25%, 8.54% and 11.13% (R = 100), and the content server 5.56% and 2.99% (C3 item 9 and this run). Pairs: validator with C 7.51% and 4.71%, F with I 5.68% and 3.00%, and two nodes holding a destination and its second relay 54.96% and 38.25% (C3 items 3, 7 and 8). Not judged here.
- Result: **met**, by the first clause.

**Not settled by these rates**, reported beside them:
- Latency, capture to posted record: credential path 1,162 to 1,170 s; natural 481 to 485 s; lengthened 1,175 to 1,184 s.
- Revocation delay at a batch of 20 (threshold rule): 15.5 certificates held before a capture, used up in 5.0 h (R = 1) or 5.2 h (R = 100) at the normal rate, and usable for 336 h (two weeks) by a device that keeps them. Under the random schedule about 1,250 to 1,270 are held at W0 and the delay is 336 h both ways.
- Every Registry Node learns each packet's issuer in the one-time certificate candidate; no destination learns the validator in the credential path.

**The tracer** did not meet its entry condition (`PREDICTIONS_C4.md`) and was not run in either candidate, so it does not enter the comparison.

## Not testable from the first run

- **C2's R = 1 decisions** (item 14). The run uses the fresh evaluation seed set. The C2 reproduction test needs C2's raw files, which were not on the run machine.
- **Both candidates have the same capture times and sources for one seed** (item 14). The run records no capture times. The test suite's check (`test_onetime_shares_captures_with_the_credential_path`) passed on the run machine at `fe7d698`. Every W0 cell has the same number of records in both candidates (20,147 at R = 1, 61,672 at R = 100).
- **K = 1 equal to the observer, decision by decision** (item 9). The tables give rates; the rates are equal in every candidate and cell.
- **Issuer with a first relay equal to the first relay, decision by decision, under the random schedule** (item 15). The issuer pairs with one first relay drawn per run, which has no row of its own. Its three issuers' rows are identical to each other in every cell.
- **The destination told each address's issuer, per share** (item 3). The tables give it over all records. Under the random schedule the issuer adds nothing to its scores, and the issuer with the destination equals it in pooled counts in every cell without edit chains (item 15), so the issuer-with-destination rows under the random schedule are used as its per-share rows.

## Side by side at W0

Each candidate's rate on the same vantage, with its mean latency. The full tables, every workload, are in `results/C6/TABLES_C6.md`.

| Cell | Vantage | Credential path | Natural | Lengthened |
|---|---|---|---|---|
| | Latency | 1,168 s | 481 s | 1,179 s |
| R = 1 | Observer | 4.67% [4.21%, 5.18%] | 5.25% [4.79%, 5.72%] | 5.39% [4.97%, 5.82%] |
| R = 1 | First relay | 4.64% [4.16%, 5.15%] | 5.27% [4.81%, 5.71%] | 5.41% [4.99%, 5.87%] |
| R = 1 | Destination | 5.56% [5.14%, 6.01%] | 5.41% [4.97%, 5.84%] | 5.40% [5.02%, 5.82%] |
| R = 1 | First relay with the destination | 100% | 100% | 100% |
| R = 1 | K records, K = 2 | 5.23% [4.72%, 5.78%] | 7.30% [6.74%, 7.88%] | 7.61% [7.03%, 8.21%] |
| R = 1 | K records, K = 5 | 13.05% [11.92%, 14.21%] | 29.46% [27.87%, 31.17%] | 30.06% [28.58%, 31.59%] |
| R = 1 | K records, K = 10 | 51.50% [49.62%, 53.49%] | 81.25% [79.35%, 83.07%] | 79.73% [77.69%, 81.74%] |
| | Latency | 1,170 s | 484 s | 1,177 s |
| R = 100 | Observer | 2.47% [2.32%, 2.61%] | 3.16% [3.01%, 3.32%] | 2.99% [2.84%, 3.13%] |
| R = 100 | First relay | 2.46% [2.32%, 2.60%] | 3.16% [3.01%, 3.31%] | 2.98% [2.85%, 3.11%] |
| R = 100 | Destination | 2.99% [2.85%, 3.14%] | 3.12% [2.98%, 3.26%] | 2.95% [2.80%, 3.10%] |
| R = 100 | First relay with the destination | 100% | 100% | 100% |
| R = 100 | K records, K = 2 | 2.80% [2.61%, 2.99%] | 4.39% [4.15%, 4.63%] | 4.23% [4.01%, 4.45%] |
| R = 100 | K records, K = 5 | 8.36% [7.77%, 9.00%] | 21.02% [20.02%, 22.04%] | 20.89% [19.84%, 21.90%] |

The destination is F or I in the credential path and the destination Registry Node in the other, on the records naming it. Chance is 1.11% (R = 1) and 0.55% (R = 100) in the credential path, and 1.47% and 0.73% in the one-time certificate candidate.

## Predicted against measured

### 1. Passive observer (W0)

| Candidate | Predicted R = 1 | Measured R = 1 | Predicted R = 100 | Measured R = 100 | Result |
|---|---|---|---|---|---|
| Credential path | 4.0% to 5.6% | 4.67% [4.21%, 5.18%] | 1.9% to 2.8% | 2.47% [2.32%, 2.61%] | Met |
| Natural | 3.1% to 5.9% | 5.25% [4.79%, 5.72%] | 1.5% to 2.9% | 3.16% [3.01%, 3.32%] | Missed at R = 100 |
| Lengthened | 1.7% to 2.4% | 5.39% [4.97%, 5.82%] | 0.85% to 1.15% | 2.99% [2.84%, 3.13%] | Missed |

### 2. First relay

Lead over the observer on the same records: −0.3 to +0.3 points (R = 1) and −0.2 to +0.2 (R = 100). Measured in every candidate, variant and workload: −0.08 to +0.03 (R = 1) and −0.03 to +0.01 (R = 100). **Met.**

### 3. Destination

| Candidate | Predicted R = 1 | Measured R = 1 | Predicted R = 100 | Measured R = 100 | Result |
|---|---|---|---|---|---|
| Credential path (F or I) | 4.6% to 6.5% | 5.56% [5.14%, 6.01%] | 2.3% to 3.3% | 2.99% [2.85%, 3.14%] | Met |
| Natural | 5.6% to 10.4% | 5.41% [4.97%, 5.84%] | 2.9% to 5.3% | 3.12% [2.98%, 3.26%] | Missed at R = 1 |
| Lengthened | 1.9% to 3.5% | 5.40% [5.02%, 5.82%] | 0.9% to 1.7% | 2.95% [2.80%, 3.10%] | Missed |

The destination told each source address's issuer, each within ±30% (see "Not testable" for how the per-share rows are read):

| Issuer's share | Natural R = 1 | Natural R = 100 | Lengthened R = 1 | Lengthened R = 100 |
|---|---|---|---|---|
| 50% | 12.7% → 9.59% | 6.7% → 5.62% | 4.8% → 9.61% | 2.4% → 5.41% |
| 30% | 17.2% → 14.18% | 9.5% → 8.21% | 7.2% → 14.31% | 3.8% → 7.95% |
| 20% | 21.9% → 18.36% | 12.5% → 12.30% | 10.0% → 19.04% | 5.3% → 11.99% |
| Result | Met | Met | Missed | Missed |

Each cell reads predicted → measured. Over all records it measures 12.63% and 7.69% (natural) and 12.82% and 7.44% (lengthened).

### 4. First relay with the destination on its path

100% on every record, in every candidate, variant, workload and cell. **Met** (unstable: no wrong decision).

### 5. Issuer alone (W0, its own devices' records)

| Share | Natural R = 1 | Natural R = 100 | Lengthened R = 1 | Lengthened R = 100 |
|---|---|---|---|---|
| 50% | 2.0% to 6.3% → 4.78% | 1.2% to 3.7% → 2.71% | 1.0% to 3.9% → 3.38% | 0.6% to 2.3% → 1.88% |
| 30% | 2.6% to 8.2% → 7.50% | 1.7% to 5.5% → 4.26% | 1.3% to 5.1% → 5.77% | 0.9% to 3.5% → 2.97% |
| 20% | 3.0% to 9.4% → 9.04% | 2.2% to 7.1% → 5.43% | 1.5% to 5.9% → 7.26% | 1.1% to 4.4% → 4.19% |
| Result | Met | Met | Missed at 30% and 20% | Met |

| Statement | Measured | Result |
|---|---|---|
| 0% on other issuers' devices' records | 0.00% in every W0 cell | Met |
| Under W1 and W2, above its W0 rate, at most three times it | R = 1: below its W0 rate in every share and variant (for example natural, W1: 0.22%, 1.09%, 1.10%). R = 100: 2.34 to 3.07 times (natural) and 3.05 to 4.38 times (lengthened) | Missed |

The prediction is stated for W0. Under the edit-chain settings the rows for other issuers' devices are 0.06% to 0.82%. Those records include edits, whose certificates come from the developer's issuer.

### 6. Issuer with the passive observer

Lead over the observer on every record, per issuer (shares 50%, 30%, 20%):

| Variant | R = 1 (±0.3) | R = 100 (±0.2) | Result |
|---|---|---|---|
| Natural | −0.65, −0.64, −0.42 | −0.44, −0.31, −0.19 | Missed |
| Lengthened | −0.15, +0.00, −0.07 | −0.05, −0.05, −0.03 | Met |

**Under W1 and W2, above the observer.** Stated without a failure rule. Above, with the interval at or above zero, at R = 1 under W1 (both variants) and W2 (lengthened). Not above at R = 1 under W2 (natural, −0.44 to −0.14) or at R = 100 under W1 and W2 (−0.32 to +0.06).

### 7. Coalitions

| Coalition | Cell | Predicted | Measured (shares 50%, 30%, 20%) | Result |
|---|---|---|---|---|
| Issuer with a first relay, natural | R = 1 | Lead −0.3 to +0.5 | −0.62, −0.57, −0.35 | Missed |
| Issuer with a first relay, natural | R = 100 | Lead −0.2 to +0.3 | −0.45, −0.30, −0.22 | Missed |
| Issuer with the destination, natural | R = 1 | 10% to 19%; 13% to 25%; 17% to 32% | 8.23%, 12.82%, 16.69% | Missed |
| Issuer with the destination, natural | R = 100 | 5% to 10%; 8% to 15%; 10% to 19% | 4.89%, 7.54%, 11.29% | Missed at 50% and 30% |
| Issuer with the destination, lengthened | Both | 0.4 to 1.0 times the natural row | 1.10, 1.05, 1.14 (R = 1); 1.12, 1.06, 1.05 (R = 100) | Missed |
| First relay with the destination | Both | Item 4 | 100% | Met |

### 8. Issuer withholding or delaying refills

Natural variant, record-finding from the target's refills. Every row is unstable (68 to 518 decisions).

| Window | R = 1, nothing withheld | Withhold | Delay | R = 100, nothing withheld | Withhold | Delay |
|---|---|---|---|---|---|---|
| 10 min | 1.47% | 1.47% | 1.47% | 0.00% | 0.00% | 0.00% |
| 30 min | 1.49% | 1.49% | 1.49% | 1.50% | 1.50% | 1.50% |
| 60 min | 0.83% | 0.83% | 0.83% | 0.27% | 0.27% | 0.27% |
| 120 min | 1.35% | 1.35% | 1.35% | 0.79% | 0.79% | 0.79% |

Predicted: the same as nothing withheld within ±1 point, and 1.0% to 4.0% (R = 1) and 0.5% to 2.5% (R = 100). Withholding and delaying equal nothing withheld in every window and cell. The 60-minute row at R = 1 and the 10- and 60-minute rows at R = 100 lie below their ranges. Unstable; not judged.

### 9. K records (W0)

| K | Credential path R = 1 | Natural R = 1 | Lengthened R = 1 |
|---|---|---|---|
| 1 | 4.67% (equal to the observer) | 5.25% (equal) | 5.39% (equal) |
| 2 | 4.7% to 12.6% → 5.23% | 4.5% to 10.4% → 7.30% | 2.1% to 3.1% → 7.61% (missed) |
| 3 | 6.7% to 17.9% → 6.51% (missed) | 5.9% to 15.2% → 11.31% | 2.4% to 3.9% → 12.23% (missed) |
| 5 | 10.9% to 29.1% → 13.05% | 8.9% to 25.2% → 29.46% (missed) | 2.9% to 5.3% → 30.06% (missed) |
| 10 | 22% to 59% → 51.50% | 16.8% to 49.9% → 81.25% (missed) | 4.1% to 9.1% → 79.73% (missed) |
| 20 | 40% to 100% → 95.22% (unstable) | 33.8% to 82.2% → 99.69% (unstable) | 6.6% to 17.3% → 99.79% (unstable) |

| K | Credential path R = 100 | Natural R = 100 | Lengthened R = 100 |
|---|---|---|---|
| 2 | 2.3% to 6.2% → 2.80% | 2.2% to 5.2% → 4.39% | 1.0% to 1.5% → 4.23% (missed) |
| 3 | 3.4% to 9.0% → 3.60% | 2.9% to 7.8% → 7.01% | 1.1% to 1.9% → 7.51% (missed) |
| 5 | 5.7% to 15.2% → 8.36% | 4.4% to 13.7% → 21.02% (missed) | 1.4% to 2.6% → 20.89% (missed) |

**Accuracy rises with K in every row.** Met.

### 10. Edit chains

| Statement | Measured | Result |
|---|---|---|
| At 100%, a chain of L records equals the K-record rate at K = L, within its interval | R = 1, L = 2 and 3: 9.78% and 14.76% against 5.30% and 6.17% (credential path); 12.10% and 20.13% against 6.99% and 9.72% (natural); 12.97% and 21.62% against 7.83% and 11.01% (lengthened). R = 100, L = 2: 4.83%, 6.69% and 7.41% against 2.93%, 3.93% and 4.29% | Missed |
| At 50%, lower than at 100% for every L of 2 or more | Every stable pair, in every candidate and cell | Met |

### 11. Workloads

| Statement | Measured | Result |
|---|---|---|
| The observer keeps W0 ≤ W-mismatch at R = 1 | 4.67% ≤ 28.97% (credential path), 5.25% ≤ 25.99% (natural), 5.39% ≤ 22.53% (lengthened) | Met |
| The K-record attacker keeps W0 ≤ W-mismatch at R = 1, for every K | Met at K = 1 to 10 in every candidate. At K = 20 reversed on the point estimates for the credential path and the lengthened variant (unstable rows) | Missed at K = 20 |
| Chance in each workload the same in both candidates within 10% | One-time certificates 32% to 46% above the credential path in every workload and cell | Missed |

### 12. End-to-end latency

| Candidate | Predicted | Measured (every workload and cell) | Result |
|---|---|---|---|
| Credential path | 1,150 to 1,185 s | 1,162 to 1,170 s | Met |
| Natural | 470 to 500 s | 481 to 485 s | Met |
| Lengthened | 1,150 to 1,185 s | 1,175 to 1,184 s | Met |

### 13. Revocation delay at a batch of 20

| Quantity | Predicted | Measured | Result |
|---|---|---|---|
| Stock just before a capture | 15.5, within 5% | 15.5 in every threshold-rule setting | Met |
| Time to use it at the normal rate | 5.2 h | 5.0 h (R = 1), 5.2 h (R = 100) at W0 | Met |
| A device that keeps them | Two weeks | 336 h | Met |

### 14. Sanity

See "Not testable from this run".

### 15. Random refill schedule

| Statement | Measured | Result |
|---|---|---|
| Every vantage that does not use refills equals the threshold rule, decision by decision | Equal counts of right decisions in every row except five at R = 100 (see the misses) | Missed in five rows |
| Issuer alone, W0, at chance within ±30%: 2.0%, 3.2%, 4.8% (R = 1); 0.97%, 1.6%, 2.4% (R = 100) | 2.02%, 0.00% (unstable), 4.86%; 1.07%, 1.43%, 2.19% (both variants) | Met; R = 1 at 30% unstable |
| Under W1 and W2, the issuer alone is above chance | R = 100: 3.67% to 10.93% against chance 1.47% to 4.03%. R = 1: 0.00% in every share (unstable) | Met at R = 100; R = 1 unstable |
| Issuer with the observer equals the observer, decision by decision | Lead 0.00 [0.00, 0.00] in every cell | Met |
| Issuer with a first relay equals that first relay | | Not testable |
| Issuer with the destination equals the destination told each address's issuer, on the same records | Equal pooled counts of right decisions in every cell without edit chains (for example 2,545 of 20,147 both, R = 1, W0, natural) | Met |
| Stock 1,200 to 1,320 per W0 device | 1,272.2 (R = 1), 1,253.8 (R = 100) | Met |
| Revocation delay two weeks both ways | 336 h and 336 h | Met |
| The issuer's withholding attack is not run under this schedule | Run only for the threshold rule | Met |

## Rows of the shared-vantage comparison

The 54 pairs, every workload and cell, in which the lengthened variant's interval lies wholly above the credential path's:

| Vantage | Cells and workloads |
|---|---|
| Observer | R = 1: W1, chains at 50%. R = 100: W0, chains at 100% and 50% |
| First relay | R = 1: W1, chains at 50%. R = 100: W0, chains at 100% and 50% |
| Destination | R = 1: W1 |
| K records, K = 1 | R = 1: W1, chains at 50%. R = 100: W0, chains at 100% and 50% |
| K records, K = 2 and 3 | R = 1 and 100: W0, chains at 100% and 50% |
| K records, K = 5 | R = 1: W0, W1 (unstable), W-mismatch, chains at 100% and 50%. R = 100: W0, chains at 100% and 50% |
| K records, K = 10 | R = 1: W0, W-mismatch, chains at 100% and 50% |
| K records, K = 20 | R = 1: W0, W1, W-mismatch, chains at 100% and 50% (some rows unstable) |
| Edit chains | L = 1: R = 1 at 50%, R = 100 at 100% and 50%. L = 2: R = 1 at 100%, R = 100 at 100% and 50%. L = 3: R = 1 and 100 at 100%. L = 4: R = 100 at 100% (unstable) |

The 5 pairs in which its interval lies wholly below: the observer, the first relay, the destination and K = 1 at R = 1 under W-mismatch, and the destination at R = 1 under W2.

## Second C6 run (items 16 to 19)

### 16. Batch sweep

Issuer alone on its own devices' records, natural variant, threshold rule, W0. Each cell reads predicted → measured, for shares 50%, 30% and 20%.

| Batch | R = 1 | R = 100 | Result |
|---|---|---|---|
| 1 | 1.8–10.2% → 9.54%; 2.9–14.9% → 14.09%; 4.3–20.3% → 18.54% | 0.9–5.2% → 5.58%; 1.5–8.0% → 8.28%; 2.2–11.2% → 12.09% | Met at R = 1; missed at R = 100 |
| 5 | 2.7–9.0% → 6.20%; 4.4–13.4% → 9.50%; 6.2–16.7% → 13.24% | 1.3–4.9% → 3.37%; 2.2–7.7% → 5.37%; 3.3–10.8% → 7.62% | Met |
| 20 | As item 5 → 4.78%, 7.50%, 9.04% | As item 5 → 2.71%, 4.26%, 5.43% | Met |
| 100 | 0.7–2.1% → 4.16%; 0.7–2.3% → 1.65%; 0.7–2.3% → 6.06% | 0.65–1.8% → 1.81%; 0.7–2.0% → 2.41%; 0.7–2.2% → 3.54% | Missed except 30% at R = 1 |

The batch of 20 reproduces the first run's natural W0 issuer rows exactly.

| Batch | Stock: predicted → measured (R = 1, R = 100) | At normal use: predicted → measured | Kept | Result |
|---|---|---|---|---|
| 1 | 1.0 → 1.00, 1.00 | 0.33 h → 0.32 h, 0.33 h | Two weeks → 336 h | Met |
| 5 | 4.0 → 4.00, 4.00 | 1.33 h → 1.30 h, 1.34 h | Two weeks → 336 h | Met |
| 20 | 15.5 → 15.50, 15.51 | 5.2 h → 5.03 h, 5.18 h | Two weeks → 336 h | Met |
| 100 | 75.5 → 75.53, 75.66 | 25.2 h → 24.51 h, 25.29 h | Two weeks → 336 h | Met |

Each stock is within 5%.

### 17. A destination that drops packets

The dropping node's accuracy on the transactions it dropped, once the resubmission posts, by the resubmission's mean delay (30 minutes, 1 hour, 2 hours, 6 hours):

| Candidate | Predicted R = 1 | Measured R = 1 | Predicted R = 100 | Measured R = 100 | Result |
|---|---|---|---|---|---|
| Credential path | 6.1% to 11.3% | 9.17%, 9.77%, 9.72%, 9.55% | 3.1% to 5.7% | 5.43%, 5.55%, 5.64%, 5.81% | Missed at 6 hours, R = 100 |
| Natural | 6.7% to 16.4% | 12.82%, 12.86%, 13.20%, 13.04% | 3.4% to 8.5% | 7.74%, 7.66%, 7.89%, 7.80% | Met |
| Lengthened | 2.0% to 4.4% | 12.18%, 12.12%, 13.09%, 12.94% | 1.0% to 2.2% | 7.79%, 7.76%, 7.97%, 7.82% | Missed |

| Statement | Measured | Result |
|---|---|---|
| Above the destination alone on its normal records (item 3: 5.56%, 5.41%, 5.40% at R = 1; 2.99%, 3.12%, 2.95% at R = 100) | Every row is above, in every candidate and cell | Met |
| Does not change with the mean delay beyond its interval | Natural and lengthened: every interval overlaps in both cells. Credential path at R = 1: overlap. At R = 100: 5.43% [5.33%, 5.52%] at 30 minutes and 5.81% [5.71%, 5.90%] at 6 hours | Missed for the credential path at R = 100 |
| The dropping node causes a resubmission of 11.8% of transactions (credential path) and 5% (one-time certificates) | Its scored transactions over every record: 10.9% to 11.5% at R = 1 and 10.6% to 11.6% at R = 100 (credential path); 4.8% to 5.1% and 4.5% to 5.0% (one-time certificates) | No range given; not judged |

### 18. A destination that delays its submissions

| Candidate | Cell | Delaying node, Δ = 600 s and 1,800 s | Destination, item 3 (first run) | Result |
|---|---|---|---|---|
| Credential path | R = 1 | 5.53%, 5.41% | 5.56% [5.14%, 6.01%] | Met |
| Credential path | R = 100 | 2.82%, 2.78% | 2.99% [2.85%, 3.14%] | Missed |
| Natural | R = 1 | 6.15%, 6.15% | 5.41% [4.97%, 5.84%] | Missed |
| Natural | R = 100 | 2.92%, 2.92% | 3.12% [2.98%, 3.26%] | Missed |
| Lengthened | R = 1 | 4.74%, 4.74% | 5.40% [5.02%, 5.82%] | Missed |
| Lengthened | R = 100 | 2.92%, 2.92% | 2.95% [2.80%, 3.10%] | Met |

The delaying node is scored on the records naming it; item 3 is over every node's records. Against item 3's predicted ranges instead, the credential path and natural rows lie inside and the lengthened rows above (1.9% to 3.5% and 0.9% to 1.7%).

**The observer on the delayed records is below its rate on the others.** Met in every stable pair: for example 1.38% against 2.55% (credential path, Δ = 600 s, R = 100) and 0.49% against 2.96% (lengthened, Δ = 1,800 s, R = 100). At R = 1 the delayed records' rows are unstable except the credential path at Δ = 600 s (2.58% against 4.72%).

### 19. The issuer's long withholding windows

Natural variant, record-finding from the target's refills, pooled over the target's issuer. Every row is unstable (764 to 973 decisions).

| Window | R = 1: none, withhold, delay | R = 100: none, withhold, delay |
|---|---|---|
| 6 h | 1.93%, 1.93%, 1.93% | 0.65%, 0.65%, 0.65% |
| 12 h | 2.30%, 2.30%, 2.30% | 0.79%, 0.91%, 0.91% |
| 24 h | 2.47%, 2.47%, 2.47% | 1.17%, 1.48%, 1.48% |

Every value lies inside every range of its window and cell (1.0% to 4.0% and up at R = 1; 0.5% to 2.5% and up at R = 100). Unstable; not judged. The tables do not split the rows by the target's issuer's share.

**The share of the issuer's other identities' captures that wait for a certificate.** Not testable. The tables do not carry it, and the raw files count waiting captures without the count of captures the share is taken over.

### The second run

| | |
|---|---|
| Code | commit `d3d9fc4`, tag `sna-c6-run2` (`run_info.json`) |
| Seeds | the evaluation seed set |
| Jobs | `c6_batch`, `c6_dest`, `c6_issuer_long`, 100 runs each |
| Machine | Windows 11, Python 3.14.10, numpy 2.4.4, scipy 1.18.1, 20 worker processes, Python's UTF-8 mode on |
| Wall time | 188.9 minutes |

The batch of 1 logs "divide by zero encountered in log" at `sna/onetime.py:452`. That log of zero marks an identity that made no refill near the record, which the batch-of-1 model rules out; the scoring drops it as infeasible before any decision, and no reported number changes because of it. The console output is `results/C6_second/run_log.txt`.

## The first run

| | |
|---|---|
| Code | commit `42509f0`, tag `sna-c6-run1` (`run_info.json`) |
| Seeds | the evaluation seed set (`eval_seed` in `sna/stronger.py`) |
| Jobs | `c6` and `c6_issuer`, 100 runs each |
| Machine | Windows 11, Python 3.14.10, numpy 2.4.4, scipy 1.18.1, 22 worker processes, Python's UTF-8 mode on |
| Wall time | 73.3 minutes |

The console output is `results/C6/run_log.txt` and the installed packages are `results/C6/versions_before_run.txt`. The raw files are on the machine that made the run.
