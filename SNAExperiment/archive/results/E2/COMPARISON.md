# E2: measured against the predictions

Full run: `results/E2/`, 400 runs per cell. Measured: rate [95% interval].

Verdict per item: failed if any judged cell or claim fails; unstable if every cell of the item misses the stability rule (at least 50 right and 50 wrong decisions); held otherwise. A cell that misses the stability rule is reported and not judged. Ranges are as printed in the predictions file.

| Item | Verdict | Failed cells (distance outside the range) |
|---|---|---|
| 1. Regression guard | held | - |
| 2. The naive attacker's rates | failed | `addr_share` 5, unmatched, R = 1, K = 5: 98.36% [97.09%, 99.45%], 1.14 points outside 99.5% to 100.0%; `addr_share` 5, unmatched, R = 1, K = 10: 98.99% [98.24%, 99.64%], 0.61 points outside 99.6% to 100.0%; `addr_pool` 2, unmatched, R = 1, K = 20: 1.47% [1.08%, 1.83%], 0.68 points outside 0.00% to 0.79%; `addr_share` 5, unmatched, R = 1, K = 3: 95.99% [94.67%, 97.02%], 0.41 points outside 96.4% to 98.2%; User level: `addr_share` 5, unmatched, R = 1, K = 5: 19.67%, 0.23 points outside 19.9% to 20.0%; User level: `addr_share` 5, unmatched, R = 1, K = 10: 19.80%, 0.10 points outside 19.9% to 20.0% |
| 3. Churn against the control at K = 5 and K = 10 (R = 1) | held | - |
| 4. Sharing against the control at K = 5 and K = 10 (R = 1) | held | - |
| 5. Unmatched decoys under sharing | held | - |
| 6. The pair-aware attacker (churn settings, R = 1, K = 2 to 20) | held | - |
| 7. Cells expected to miss the stability rule | failed | share5u, K = 5: 15569 right, 260 wrong; stable, predicted unstable; share5u, K = 10: 7737 right, 79 wrong; stable, predicted unstable; pool2u, K = 20: 56 right, 3754 wrong; stable, predicted unstable; share5pool2, K = 2, both: 161 right, 39687 wrong; stable, predicted unstable; share5pool2, K = 3, both: 113 right, 26386 wrong; stable, predicted unstable; share5pool2, K = 5, both: 80 right, 15749 wrong; stable, predicted unstable; share5pool2, K = 10, both: 86 right, 7730 wrong; stable, predicted unstable; Volume-only, share5u, K = 5: 15551 right, 278 wrong; stable, predicted unstable; Volume-only, share5u, K = 10: 7687 right, 129 wrong; stable, predicted unstable |
| 8. The volume-only attacker (R = 1) | failed | `addr_share` 5, unmatched, K = 1, rate: 92.56% [91.29%, 93.62%], 0.04 points outside 92.6% to 94.6%; `addr_share` 5, unmatched, K = 1, strict: 92.56% [91.33%, 93.68%], 0.14 points outside 92.7% to 94.6%; `addr_share` 5, unmatched, K = 5, rate: 98.24% [96.88%, 99.46%], 1.56 points outside 99.8% to 100.0%; `addr_share` 5, unmatched, K = 5, strict: 98.24% [96.88%, 99.43%], 1.56 points outside 99.8% to 100.0%; `addr_share` 5, unmatched, K = 5, lead: -0.11 [-0.29, +0.03], 0.01 points outside +0.19 (−0.1 to +0.5); `addr_share` 5, unmatched, K = 10, rate: 98.35% [97.06%, 99.51%], 1.25 points outside 99.6% to 100.0%; `addr_share` 5, unmatched, K = 10, strict: 98.35% [97.04%, 99.46%], 1.25 points outside 99.6% to 100.0%; `addr_share` 5, unmatched, K = 10, lead: -0.64 [-1.20, -0.20], 0.64 points outside +0.00 (+0.0 to +0.0) |

## 1. Regression guard: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Bit-for-bit test (tests/test_e.py, at the run's commit) | passed | passes | held |
| Control, K = 1 | 4.67% [4.44%, 4.90%] | overlaps [4.21%, 5.18%] | held |
| Control, K = 5 | 13.15% [12.68%, 13.63%] | overlaps [11.92%, 14.21%] | held |
| Control, K = 10 | 51.32% [50.19%, 52.44%] | overlaps [49.54%, 53.42%] | held |

## 2. The naive attacker's rates: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Control, R = 1, K = 1 | 4.67% [4.44%, 4.90%] | 3.8% to 5.1% | held |
| Control, R = 1, K = 5 | 13.15% [12.68%, 13.63%] | 10.3% to 13.9% | held |
| Control, R = 1, K = 10 | 51.32% [50.19%, 52.44%] | 49.8% to 58.2% | held |
| Control, R = 1, K = 20 | 95.96% [95.33%, 96.56%] | 95.2% to 99.6% | held |
| `addr_share` 2, matched, R = 1, K = 1 | 6.21% [5.95%, 6.45%] | 5.0% to 7.1% | held |
| `addr_share` 2, matched, R = 1, K = 5 | 12.71% [12.17%, 13.24%] | 10.2% to 14.3% | held |
| `addr_share` 2, matched, R = 1, K = 10 | 27.66% [26.62%, 28.72%] | 22.8% to 31.5% | held |
| `addr_share` 2, matched, R = 1, K = 20 | 62.89% [61.09%, 64.66%] | 59.0% to 71.2% | held |
| `addr_share` 5, matched, R = 1, K = 1 | 9.81% [9.50%, 10.12%] | 8.6% to 11.3% | held |
| `addr_share` 5, matched, R = 1, K = 5 | 14.95% [14.37%, 15.56%] | 14.0% to 19.6% | held |
| `addr_share` 5, matched, R = 1, K = 10 | 22.38% [21.43%, 23.37%] | 19.2% to 26.6% | held |
| `addr_share` 5, matched, R = 1, K = 20 | 37.06% [35.50%, 38.60%] | 31.6% to 44.1% | held |
| `addr_share` 20, matched, R = 1, K = 1 | 25.10% [24.57%, 25.61%] | 22.8% to 26.8% | held |
| `addr_share` 20, matched, R = 1, K = 5 | 29.21% [28.37%, 30.04%] | 25.5% to 32.2% | held |
| `addr_share` 20, matched, R = 1, K = 10 | 32.93% [31.76%, 34.05%] | 29.8% to 40.6% | held |
| `addr_share` 20, matched, R = 1, K = 20 | 40.26% [38.63%, 41.99%] | 35.0% to 48.6% | held |
| `addr_share` 5, unmatched, R = 1, K = 1 | 76.48% [75.40%, 77.42%] | 75.2% to 78.6% | held |
| `addr_share` 5, unmatched, R = 1, K = 5 | 98.36% [97.09%, 99.45%] | 99.5% to 100.0% | failed |
| `addr_share` 5, unmatched, R = 1, K = 10 | 98.99% [98.24%, 99.64%] | 99.6% to 100.0% | failed |
| `addr_share` 5, unmatched, R = 1, K = 20 | 99.66% [99.32%, 99.92%] | 99.2% to 100.0% | unstable |
| `addr_pool` 2, matched, R = 1, K = 1 | 4.13% [3.92%, 4.34%] | 3.3% to 5.3% | held |
| `addr_pool` 2, matched, R = 1, K = 5 | 11.16% [10.68%, 11.65%] | 9.1% to 13.6% | held |
| `addr_pool` 2, matched, R = 1, K = 10 | 19.91% [19.02%, 20.77%] | 13.4% to 22.4% | held |
| `addr_pool` 2, matched, R = 1, K = 20 | 37.19% [35.76%, 38.74%] | 30.7% to 42.9% | held |
| `addr_pool` 3, matched, R = 1, K = 1 | 4.01% [3.81%, 4.20%] | 3.1% to 4.9% | held |
| `addr_pool` 3, matched, R = 1, K = 5 | 9.03% [8.59%, 9.47%] | 6.8% to 12.3% | held |
| `addr_pool` 3, matched, R = 1, K = 10 | 12.56% [11.84%, 13.31%] | 9.3% to 16.2% | held |
| `addr_pool` 3, matched, R = 1, K = 20 | 25.51% [24.21%, 26.83%] | 19.7% to 31.1% | held |
| `addr_pool` 2, unmatched, R = 1, K = 1 | 1.00% [0.90%, 1.10%] | 0.64% to 1.39% | held |
| `addr_pool` 2, unmatched, R = 1, K = 5 | 0.99% [0.84%, 1.13%] | 0.56% to 2.2% | held |
| `addr_pool` 2, unmatched, R = 1, K = 10 | 1.29% [1.06%, 1.54%] | 0.13% to 1.93% | held |
| `addr_pool` 2, unmatched, R = 1, K = 20 | 1.47% [1.08%, 1.83%] | 0.00% to 0.79% | failed |
| `addr_pool` 3, unmatched, R = 1, K = 1 | 0.38% [0.32%, 0.45%] | 0.27% to 0.94% | held |
| `addr_pool` 3, unmatched, R = 1, K = 5 | 0.20% [0.13%, 0.28%] | 0.00% to 0.86% | unstable |
| `addr_pool` 3, unmatched, R = 1, K = 10 | 0.17% [0.09%, 0.26%] | 0.00% to 0.70% | unstable |
| `addr_pool` 3, unmatched, R = 1, K = 20 | 0.03% [0.00%, 0.08%] | 0.00% to 0.79% | unstable |
| `addr_pool` 3, sticky, stay 10, R = 1, K = 1 | 4.59% [4.36%, 4.81%] | 3.5% to 5.1% | held |
| `addr_pool` 3, sticky, stay 10, R = 1, K = 5 | 15.69% [15.06%, 16.31%] | 13.4% to 17.5% | held |
| `addr_pool` 3, sticky, stay 10, R = 1, K = 10 | 36.49% [35.45%, 37.60%] | 31.3% to 39.4% | held |
| `addr_pool` 3, sticky, stay 10, R = 1, K = 20 | 26.17% [24.79%, 27.54%] | 18.7% to 28.9% | held |
| `addr_share` 5 and `addr_pool` 2, R = 1, K = 1 | 9.28% [9.00%, 9.56%] | 7.9% to 10.5% | held |
| `addr_share` 5 and `addr_pool` 2, R = 1, K = 5 | 13.03% [12.50%, 13.60%] | 12.0% to 17.0% | held |
| `addr_share` 5 and `addr_pool` 2, R = 1, K = 10 | 17.54% [16.67%, 18.46%] | 16.3% to 23.8% | held |
| `addr_share` 5 and `addr_pool` 2, R = 1, K = 20 | 27.48% [25.93%, 29.04%] | 23.5% to 35.3% | held |
| Control, R = 100, K = 1 | 2.49% [2.41%, 2.57%] | 2.1% to 2.8% | held |
| Control, R = 100, K = 5 | 7.72% [7.44%, 8.03%] | 6.3% to 9.3% | held |
| `addr_share` 5, matched, R = 100, K = 1 | 5.40% [5.29%, 5.51%] | 4.7% to 5.5% | held |
| `addr_share` 5, matched, R = 100, K = 5 | 9.16% [8.85%, 9.47%] | 7.5% to 9.8% | held |
| `addr_pool` 2, matched, R = 100, K = 1 | 2.25% [2.18%, 2.32%] | 1.86% to 2.5% | held |
| `addr_pool` 2, matched, R = 100, K = 5 | 7.25% [7.00%, 7.53%] | 5.7% to 8.2% | held |
| Control, R = 1, K = 2 | 5.29% [5.04%, 5.54%] | 4.2% to 5.7% | held |
| Control, R = 1, K = 3 | 6.43% [6.11%, 6.76%] | 5.7% to 7.9% | held |
| `addr_share` 2, R = 1, K = 2 | 7.28% [6.98%, 7.58%] | 5.3% to 7.5% | held |
| `addr_share` 2, R = 1, K = 3 | 8.34% [7.97%, 8.71%] | 6.8% to 9.7% | held |
| `addr_share` 5, R = 1, K = 2 | 11.01% [10.65%, 11.37%] | 10.2% to 12.8% | held |
| `addr_share` 5, R = 1, K = 3 | 12.07% [11.63%, 12.50%] | 10.8% to 14.3% | held |
| `addr_share` 20, R = 1, K = 2 | 25.92% [25.27%, 26.53%] | 23.1% to 28.0% | held |
| `addr_share` 20, R = 1, K = 3 | 27.18% [26.44%, 27.89%] | 24.4% to 29.6% | held |
| `addr_share` 5, unmatched, R = 1, K = 2 | 90.49% [89.26%, 91.54%] | 89.4% to 92.0% | held |
| `addr_share` 5, unmatched, R = 1, K = 3 | 95.99% [94.67%, 97.02%] | 96.4% to 98.2% | failed |
| `addr_pool` 2, R = 1, K = 2 | 4.94% [4.72%, 5.17%] | 4.1% to 6.6% | held |
| `addr_pool` 2, R = 1, K = 3 | 6.57% [6.25%, 6.89%] | 5.4% to 8.0% | held |
| `addr_pool` 3, R = 1, K = 2 | 4.86% [4.62%, 5.10%] | 3.6% to 5.6% | held |
| `addr_pool` 3, R = 1, K = 3 | 6.48% [6.17%, 6.77%] | 5.6% to 8.5% | held |
| `addr_pool` 2, unmatched, R = 1, K = 2 | 0.95% [0.85%, 1.05%] | 0.45% to 1.26% | held |
| `addr_pool` 2, unmatched, R = 1, K = 3 | 1.01% [0.88%, 1.13%] | 0.49% to 1.56% | held |
| `addr_pool` 3, unmatched, R = 1, K = 2 | 0.34% [0.28%, 0.41%] | 0.16% to 0.70% | held |
| `addr_pool` 3, unmatched, R = 1, K = 3 | 0.30% [0.24%, 0.37%] | 0.24% to 1.04% | held |
| Sticky, R = 1, K = 2 | 5.32% [5.06%, 5.57%] | 4.3% to 6.4% | held |
| Sticky, R = 1, K = 3 | 7.08% [6.74%, 7.43%] | 6.3% to 8.9% | held |
| `addr_share` 5 and `addr_pool` 2, R = 1, K = 2 | 10.02% [9.67%, 10.36%] | 8.5% to 11.4% | held |
| `addr_share` 5 and `addr_pool` 2, R = 1, K = 3 | 11.15% [10.77%, 11.57%] | 10.2% to 14.0% | held |
| Strict: `addr_pool` 3, K = 1 | 3.35% [3.18%, 3.52%] | 2.5% to 4.1% | held |
| Strict: `addr_pool` 3, K = 5 | 8.74% [8.33%, 9.17%] | 6.7% to 11.6% | held |
| Strict: `addr_pool` 3, K = 10 | 12.14% [11.44%, 12.85%] | 8.9% to 16.1% | held |
| Strict: `addr_pool` 3, K = 20 | 23.18% [21.98%, 24.46%] | 18.5% to 30.2% | held |
| Strict: `addr_share` 5 and `addr_pool` 2, K = 1 | 6.96% [6.75%, 7.18%] | 5.6% to 7.6% | held |
| Strict: `addr_share` 5 and `addr_pool` 2, K = 5 | 10.06% [9.55%, 10.56%] | 9.0% to 14.2% | held |
| Strict: `addr_share` 5 and `addr_pool` 2, K = 10 | 13.33% [12.64%, 14.09%] | 12.8% to 19.6% | held |
| Strict: `addr_share` 5 and `addr_pool` 2, K = 20 | 21.29% [19.97%, 22.58%] | 15.4% to 26.9% | held |
| Strict: `addr_pool` 2, K = 1 | 3.67% [3.49%, 3.86%] | 3.0% to 4.8% | held |
| Strict: `addr_pool` 2, K = 5 | 10.89% [10.42%, 11.34%] | 8.7% to 13.3% | held |
| Strict: `addr_pool` 2, K = 10 | 19.08% [18.26%, 19.91%] | 13.2% to 21.8% | held |
| Strict: `addr_pool` 2, K = 20 | 35.43% [33.91%, 36.97%] | 28.7% to 40.1% | held |
| User level: `addr_share` 2, R = 1, K = 1 | 3.10% | 2.5% to 3.5% | held |
| User level: `addr_share` 2, R = 1, K = 5 | 6.36% | 5.1% to 7.2% | held |
| User level: `addr_share` 2, R = 1, K = 10 | 13.83% | 11.4% to 15.7% | held |
| User level: `addr_share` 2, R = 1, K = 20 | 31.44% | 29.5% to 35.6% | held |
| User level: `addr_share` 5, R = 1, K = 1 | 1.96% | 1.72% to 2.3% | held |
| User level: `addr_share` 5, R = 1, K = 5 | 2.99% | 2.8% to 3.9% | held |
| User level: `addr_share` 5, R = 1, K = 10 | 4.48% | 3.8% to 5.3% | held |
| User level: `addr_share` 5, R = 1, K = 20 | 7.41% | 6.3% to 8.8% | held |
| User level: `addr_share` 20, R = 1, K = 1 | 1.25% | 1.14% to 1.34% | held |
| User level: `addr_share` 20, R = 1, K = 5 | 1.46% | 1.28% to 1.61% | held |
| User level: `addr_share` 20, R = 1, K = 10 | 1.65% | 1.49% to 2.0% | held |
| User level: `addr_share` 20, R = 1, K = 20 | 2.01% | 1.75% to 2.4% | held |
| User level: `addr_share` 5, unmatched, R = 1, K = 1 | 15.30% | 15.0% to 15.7% | held |
| User level: `addr_share` 5, unmatched, R = 1, K = 5 | 19.67% | 19.9% to 20.0% | failed |
| User level: `addr_share` 5, unmatched, R = 1, K = 10 | 19.80% | 19.9% to 20.0% | failed |
| User level: `addr_share` 5, unmatched, R = 1, K = 20 | 19.93% | 19.8% to 20.0% | unstable |
| User level: `addr_share` 5 and `addr_pool` 2, R = 1, K = 1 | 1.86% | 1.58% to 2.1% | held |
| User level: `addr_share` 5 and `addr_pool` 2, R = 1, K = 5 | 2.61% | 2.4% to 3.4% | held |
| User level: `addr_share` 5 and `addr_pool` 2, R = 1, K = 10 | 3.51% | 3.3% to 4.8% | held |
| User level: `addr_share` 5 and `addr_pool` 2, R = 1, K = 20 | 5.50% | 4.7% to 7.1% | held |
| User level: `addr_share` 5, R = 100, K = 1 | 1.08% | 0.94% to 1.09% | held |
| User level: `addr_share` 5, R = 100, K = 5 | 1.83% | 1.51% to 1.97% | held |

## 3. Churn against the control at K = 5 and K = 10 (R = 1): held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| `addr_pool` 2, matched, K = 5 | below (11.16% [10.68%, 11.65%] against control [12.68%, 13.63%]) | within or below | held |
| `addr_pool` 2, matched, K = 10 | below (19.91% [19.02%, 20.77%] against control [50.19%, 52.44%]) | below | held |
| `addr_pool` 3, matched, K = 5 | below (9.03% [8.59%, 9.47%] against control [12.68%, 13.63%]) | below | held |
| `addr_pool` 3, matched, K = 10 | below (12.56% [11.84%, 13.31%] against control [50.19%, 52.44%]) | below | held |
| `addr_pool` 3, sticky, K = 5 | above (15.69% [15.06%, 16.31%] against control [12.68%, 13.63%]) | above | held |
| `addr_pool` 3, sticky, K = 10 | below (36.49% [35.45%, 37.60%] against control [50.19%, 52.44%]) | below | held |
| `addr_pool` 2, unmatched, K = 5 | below (0.99% [0.84%, 1.13%] against control [12.68%, 13.63%]) | below | held |
| `addr_pool` 2, unmatched, K = 10 | below (1.29% [1.06%, 1.54%] against control [50.19%, 52.44%]) | below | held |
| `addr_pool` 3, unmatched, K = 5 | below (0.20% [0.13%, 0.28%] against control [12.68%, 13.63%]) | below | unstable |
| `addr_pool` 3, unmatched, K = 10 | below (0.17% [0.09%, 0.26%] against control [50.19%, 52.44%]) | below | unstable |
| pool2u below pool2, K = 5 | 0.99% against 11.16% | below | held |
| pool2u below pool2, K = 10 | 1.29% against 19.91% | below | held |
| pool2u below its chance, K = 1 | 1.00% against 1.84% | below chance | held |
| pool2u below its chance, K = 2 | 0.95% against 1.76% | below chance | held |
| pool2u below its chance, K = 3 | 1.01% against 1.67% | below chance | held |
| pool3u below pool3, K = 5 | 0.20% against 9.03% | below | held |
| pool3u below pool3, K = 10 | 0.17% against 12.56% | below | held |
| pool3u below its chance, K = 1 | 0.38% against 2.25% | below chance | held |
| pool3u below its chance, K = 2 | 0.34% against 2.00% | below chance | held |
| pool3u below its chance, K = 3 | 0.30% against 1.75% | below chance | held |

## 4. Sharing against the control at K = 5 and K = 10 (R = 1): held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| `addr_share` 2, K = 5 | within (12.71% [12.17%, 13.24%] against control [12.68%, 13.63%]) | within | held |
| `addr_share` 2, K = 10 | below (27.66% [26.62%, 28.72%] against control [50.19%, 52.44%]) | below | held |
| `addr_share` 5, K = 5 | above (14.95% [14.37%, 15.56%] against control [12.68%, 13.63%]) | above | held |
| `addr_share` 5, K = 10 | below (22.38% [21.43%, 23.37%] against control [50.19%, 52.44%]) | below | held |
| `addr_share` 20, K = 5 | above (29.21% [28.37%, 30.04%] against control [12.68%, 13.63%]) | above | held |
| `addr_share` 20, K = 10 | below (32.93% [31.76%, 34.05%] against control [50.19%, 52.44%]) | below | held |
| `addr_share` 5 and `addr_pool` 2, K = 5 | within (13.03% [12.50%, 13.60%] against control [12.68%, 13.63%]) | within or above | held |
| `addr_share` 5 and `addr_pool` 2, K = 10 | below (17.54% [16.67%, 18.46%] against control [50.19%, 52.44%]) | below | held |
| User level share5 below the control, K = 5 | 2.99% against 13.15% | below | held |
| User level share5 below the control, K = 10 | 4.48% against 51.32% | below | held |
| User level share20 below the control, K = 5 | 1.46% against 13.15% | below | held |
| User level share20 below the control, K = 10 | 1.65% against 51.32% | below | held |
| User level share5pool2 below the control, K = 5 | 2.61% against 13.15% | below | held |
| User level share5pool2 below the control, K = 10 | 3.51% against 51.32% | below | held |

## 5. Unmatched decoys under sharing: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| `addr_share` 5 unmatched, K = 1 | 76.48% [75.40%, 77.42%] | 75.2% to 78.6% | held |
| Difference from matched, K = 1 | 66.67 points | at least 60 points | held |

## 6. The pair-aware attacker (churn settings, R = 1, K = 2 to 20): held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Both below naive: pool2, K = 2 | 0.04% against 4.94% | below | unstable |
| Both below naive: pool2, K = 3 | 0.04% against 6.57% | below | unstable |
| Both below naive: pool2, K = 5 | 0.09% against 11.16% | below | unstable |
| Both below naive: pool2, K = 10 | 0.47% against 19.91% | below | unstable |
| Both below naive: pool2, K = 20 | 13.41% against 37.19% | below | held |
| Either within 10 points of naive: pool2, K = 2 | 3.60 points | within 10 points | held |
| Either within 10 points of naive: pool2, K = 3 | 2.48 points | within 10 points | held |
| Either within 10 points of naive: pool2, K = 5 | 0.31 points | within 10 points | held |
| Both below naive: pool3, K = 2 | 0.04% against 4.86% | below | unstable |
| Both below naive: pool3, K = 3 | 0.04% against 6.48% | below | unstable |
| Both below naive: pool3, K = 5 | 0.08% against 9.03% | below | unstable |
| Both below naive: pool3, K = 10 | 0.58% against 12.56% | below | unstable |
| Both below naive: pool3, K = 20 | 5.43% against 25.51% | below | held |
| Either within 10 points of naive: pool3, K = 2 | 3.34 points | within 10 points | held |
| Either within 10 points of naive: pool3, K = 3 | 2.07 points | within 10 points | held |
| Either within 10 points of naive: pool3, K = 5 | 2.52 points | within 10 points | held |
| Both below naive: pool2u, K = 2 | 0.00% against 0.95% | below | unstable |
| Both below naive: pool2u, K = 3 | 0.00% against 1.01% | below | unstable |
| Both below naive: pool2u, K = 5 | 0.00% against 0.99% | below | unstable |
| Both below naive: pool2u, K = 10 | 0.00% against 1.29% | below | unstable |
| Both below naive: pool2u, K = 20 | 0.00% against 1.47% | below | held |
| Either within 10 points of naive: pool2u, K = 2 | 1.28 points | within 10 points | held |
| Either within 10 points of naive: pool2u, K = 3 | 0.93 points | within 10 points | held |
| Either within 10 points of naive: pool2u, K = 5 | 0.68 points | within 10 points | held |
| Both below naive: pool3u, K = 2 | 0.00% against 0.34% | below | unstable |
| Both below naive: pool3u, K = 3 | 0.00% against 0.30% | below | unstable |
| Both below naive: pool3u, K = 5 | 0.00% against 0.20% | below | unstable |
| Both below naive: pool3u, K = 10 | 0.00% against 0.17% | below | unstable |
| Either within 10 points of naive: pool3u, K = 2 | 0.54 points | within 10 points | held |
| Either within 10 points of naive: pool3u, K = 3 | 0.44 points | within 10 points | held |
| Either within 10 points of naive: pool3u, K = 5 | 0.30 points | within 10 points | unstable |
| Both below naive: sticky3, K = 2 | 0.00% against 5.32% | below | unstable |
| Both below naive: sticky3, K = 3 | 0.01% against 7.08% | below | unstable |
| Both below naive: sticky3, K = 5 | 0.00% against 15.69% | below | unstable |
| Both below naive: sticky3, K = 10 | 0.00% against 36.49% | below | unstable |
| Both below naive: sticky3, K = 20 | 0.00% against 26.17% | below | held |
| Either within 10 points of naive: sticky3, K = 2 | 4.09 points | within 10 points | held |
| Either within 10 points of naive: sticky3, K = 3 | 2.91 points | within 10 points | held |
| Either within 10 points of naive: sticky3, K = 5 | 2.78 points | within 10 points | held |
| Both below naive: share5pool2, K = 2 | 0.40% against 10.02% | below | held |
| Both below naive: share5pool2, K = 3 | 0.43% against 11.15% | below | held |
| Both below naive: share5pool2, K = 5 | 0.51% against 13.03% | below | held |
| Both below naive: share5pool2, K = 10 | 1.10% against 17.54% | below | held |
| Both below naive: share5pool2, K = 20 | 2.60% against 27.48% | below | held |
| Either within 10 points of naive: share5pool2, K = 2 | 7.81 points | within 10 points | held |
| Either within 10 points of naive: share5pool2, K = 3 | 6.75 points | within 10 points | held |
| Either within 10 points of naive: share5pool2, K = 5 | 6.72 points | within 10 points | held |
| `addr_pool` 2, both, K = 10 | 0.47% [0.32%, 0.64%] | 0.00% to 1.56% | unstable |
| `addr_pool` 2, either, K = 10 | 24.41% [23.47%, 25.30%] | 19.0% to 28.0% | held |
| `addr_pool` 2, both, K = 20 | 13.41% [12.40%, 14.49%] | 4.5% to 14.0% | held |
| `addr_pool` 2, either, K = 20 | 54.99% [53.42%, 56.60%] | 43.8% to 59.4% | held |
| `addr_pool` 3, both, K = 10 | 0.58% [0.40%, 0.77%] | 0.00% to 1.42% | unstable |
| `addr_pool` 3, either, K = 10 | 21.38% [20.42%, 22.33%] | 17.7% to 27.3% | held |
| `addr_pool` 3, both, K = 20 | 5.43% [4.78%, 6.15%] | 2.7% to 10.0% | held |
| `addr_pool` 3, either, K = 20 | 38.24% [36.54%, 39.82%] | 34.8% to 49.3% | held |
| Sticky, both, K = 10 | 0.00% [0.00%, 0.00%] | 0.00% to 0.39% | unstable |
| Sticky, either, K = 10 | 23.43% [22.39%, 24.37%] | 19.5% to 29.6% | held |
| Sticky, both, K = 20 | 0.00% [0.00%, 0.00%] | 0.00% to 0.79% | unstable |
| Sticky, either, K = 20 | 38.27% [36.74%, 39.79%] | 26.9% to 40.3% | held |
| `addr_share` 5 and `addr_pool` 2, both, K = 10 | 1.10% [0.86%, 1.34%] | 0.00% to 1.36% | held |
| `addr_share` 5 and `addr_pool` 2, either, K = 10 | 25.19% [24.25%, 26.20%] | 21.1% to 28.8% | held |
| `addr_share` 5 and `addr_pool` 2, both, K = 20 | 2.60% [2.07%, 3.14%] | 0.91% to 5.4% | held |
| `addr_share` 5 and `addr_pool` 2, either, K = 20 | 35.28% [33.75%, 36.88%] | 29.0% to 42.4% | held |

## 7. Cells expected to miss the stability rule: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| share5u, K = 5 | 15569 right, 260 wrong; stable | unstable | failed |
| share5u, K = 10 | 7737 right, 79 wrong; stable | unstable | failed |
| share5u, K = 20 | 3797 right, 13 wrong; unstable | unstable | held |
| pool3u, K = 10 | 13 right, 7803 wrong; unstable | unstable | held |
| pool3u, K = 20 | 1 right, 3809 wrong; unstable | unstable | held |
| pool2u, K = 20 | 56 right, 3754 wrong; stable | unstable | failed |
| pool2, K = 2, both | 17 right, 39831 wrong; unstable | unstable | held |
| pool2, K = 3, both | 11 right, 26488 wrong; unstable | unstable | held |
| pool2, K = 5, both | 15 right, 15814 wrong; unstable | unstable | held |
| pool2, K = 10, both | 37 right, 7779 wrong; unstable | unstable | held |
| pool3, K = 2, both | 17 right, 39831 wrong; unstable | unstable | held |
| pool3, K = 3, both | 11 right, 26488 wrong; unstable | unstable | held |
| pool3, K = 5, both | 12 right, 15817 wrong; unstable | unstable | held |
| pool3, K = 10, both | 45 right, 7771 wrong; unstable | unstable | held |
| pool2u, K = 2, both | 1 right, 39847 wrong; unstable | unstable | held |
| pool2u, K = 3, both | 1 right, 26498 wrong; unstable | unstable | held |
| pool2u, K = 5, both | 0 right, 15829 wrong; unstable | unstable | held |
| pool2u, K = 10, both | 0 right, 7816 wrong; unstable | unstable | held |
| pool3u, K = 2, both | 1 right, 39847 wrong; unstable | unstable | held |
| pool3u, K = 3, both | 1 right, 26498 wrong; unstable | unstable | held |
| pool3u, K = 5, both | 0 right, 15829 wrong; unstable | unstable | held |
| pool3u, K = 10, both | 0 right, 7816 wrong; unstable | unstable | held |
| sticky3, K = 2, both | 0 right, 39848 wrong; unstable | unstable | held |
| sticky3, K = 3, both | 2 right, 26497 wrong; unstable | unstable | held |
| sticky3, K = 5, both | 0 right, 15829 wrong; unstable | unstable | held |
| sticky3, K = 10, both | 0 right, 7816 wrong; unstable | unstable | held |
| share5pool2, K = 2, both | 161 right, 39687 wrong; stable | unstable | failed |
| share5pool2, K = 3, both | 113 right, 26386 wrong; stable | unstable | failed |
| share5pool2, K = 5, both | 80 right, 15749 wrong; stable | unstable | failed |
| share5pool2, K = 10, both | 86 right, 7730 wrong; stable | unstable | failed |
| sticky3, K = 20, both | 0 right, 3810 wrong; unstable | unstable | held |
| pool2u, K = 20, both | 0 right, 3810 wrong; unstable | unstable | held |
| pool3u, K = 20, both | 0 right, 3810 wrong; unstable | unstable | held |
| Volume-only, share5u, K = 5 | 15551 right, 278 wrong; stable | unstable | failed |
| Volume-only, share5u, K = 10 | 7687 right, 129 wrong; stable | unstable | failed |

## 8. The volume-only attacker (R = 1): failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Control, K = 1, rate | 3.40% [3.16%, 3.65%] | 2.3% to 4.4% | held |
| Control, K = 1, strict | 3.40% [3.17%, 3.64%] | 2.4% to 4.4% | held |
| Control, K = 1, lead | -1.27 [-1.49, -1.06] | −1.07 (−2.1 to −0.1) | held |
| Control, K = 5, rate | 3.89% [3.58%, 4.19%] | 2.8% to 5.0% | held |
| Control, K = 5, strict | 3.89% [3.58%, 4.18%] | 2.8% to 5.1% | held |
| Control, K = 5, lead | -9.27 [-9.73, -8.79] | −8.12 (−10.0 to −6.3) | held |
| Control, K = 10, rate | 7.14% [6.54%, 7.76%] | 4.9% to 10.8% | held |
| Control, K = 10, strict | 7.14% [6.55%, 7.73%] | 4.9% to 10.8% | held |
| Control, K = 10, lead | -44.18 [-45.28, -43.09] | −46.14 (−50.7 to −41.6) | held |
| `addr_share` 5, matched, K = 1, rate | 8.13% [7.78%, 8.45%] | 7.4% to 10.4% | held |
| `addr_share` 5, matched, K = 1, strict | 8.13% [7.81%, 8.47%] | 7.5% to 10.4% | held |
| `addr_share` 5, matched, K = 1, lead | -1.68 [-1.94, -1.42] | −1.04 (−2.3 to +0.2) | held |
| `addr_share` 5, matched, K = 5, rate | 9.12% [8.62%, 9.59%] | 8.8% to 13.2% | held |
| `addr_share` 5, matched, K = 5, strict | 9.12% [8.63%, 9.60%] | 8.8% to 13.2% | held |
| `addr_share` 5, matched, K = 5, lead | -5.84 [-6.34, -5.33] | −5.84 (−8.2 to −3.5) | held |
| `addr_share` 5, matched, K = 10, rate | 12.06% [11.41%, 12.79%] | 9.1% to 14.8% | held |
| `addr_share` 5, matched, K = 10, strict | 12.06% [11.36%, 12.74%] | 9.1% to 14.8% | held |
| `addr_share` 5, matched, K = 10, lead | -10.31 [-11.15, -9.45] | −10.93 (−14.6 to −7.3) | held |
| `addr_share` 5, unmatched, K = 1, rate | 92.56% [91.29%, 93.62%] | 92.6% to 94.6% | failed |
| `addr_share` 5, unmatched, K = 1, strict | 92.56% [91.33%, 93.68%] | 92.7% to 94.6% | failed |
| `addr_share` 5, unmatched, K = 1, lead | +16.07 [+15.67, +16.46] | +16.74 (+15.3 to +18.1) | held |
| `addr_share` 5, unmatched, K = 5, rate | 98.24% [96.88%, 99.46%] | 99.8% to 100.0% | failed |
| `addr_share` 5, unmatched, K = 5, strict | 98.24% [96.88%, 99.43%] | 99.8% to 100.0% | failed |
| `addr_share` 5, unmatched, K = 5, lead | -0.11 [-0.29, +0.03] | +0.19 (−0.1 to +0.5) | failed |
| `addr_share` 5, unmatched, K = 10, rate | 98.35% [97.06%, 99.51%] | 99.6% to 100.0% | failed |
| `addr_share` 5, unmatched, K = 10, strict | 98.35% [97.04%, 99.46%] | 99.6% to 100.0% | failed |
| `addr_share` 5, unmatched, K = 10, lead | -0.64 [-1.20, -0.20] | +0.00 (+0.0 to +0.0) | failed |
