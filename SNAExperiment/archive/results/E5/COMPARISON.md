# E5: measured against the predictions

Full run: `results/E5/`, 400 runs per cell. Measured: rate [95% interval].

Verdict per item: failed if any judged cell or claim fails; unstable if every cell of the item misses the stability rule (at least 50 right and 50 wrong decisions); held otherwise. A cell that misses the stability rule is reported and not judged. Ranges are as printed in the predictions file.

| Item | Verdict | Failed cells (distance outside the range) |
|---|---|---|
| 1. The learning curve (W0) | held | - |
| 2. The misspecification ladder (W0) | held | - |
| 3. W1 | failed | W1, n = 1, K = 1: 7.92% [4.77%, 11.02%], 4.32 points outside 0.17% to 3.6%; W1, n = 1, K = 5: 8.26% [5.00%, 11.94%], 4.46 points outside 0.00% to 3.8%; W1, n = 1, K = 10: 9.30% [5.38%, 13.50%], 7.10 points outside 0.00% to 2.2%; W1, n = 3, K = 1: 7.92% [4.77%, 11.06%], 4.22 points outside 0.05% to 3.7%; W1, n = 3, K = 5: 8.26% [4.88%, 11.75%], 4.56 points outside 0.00% to 3.7%; W1, n = 3, K = 10: 9.31% [5.38%, 13.43%], 7.11 points outside 0.00% to 2.2%; W1, n = 10, K = 1: 7.90% [4.75%, 11.11%], 4.40 points outside 0.14% to 3.5%; W1, n = 10, K = 5: 8.29% [4.80%, 11.85%], 4.29 points outside 0.00% to 4.0%; W1, n = 10, K = 10: 9.38% [5.49%, 13.48%], 7.18 points outside 0.00% to 2.2%; W1, n = 30, K = 1: 7.93% [4.90%, 11.03%], 4.53 points outside 0.16% to 3.4%; W1, n = 30, K = 5: 8.33% [5.09%, 11.91%], 4.53 points outside 0.00% to 3.8%; W1, n = 30, K = 10: 9.58% [5.61%, 13.99%], 7.08 points outside 0.00% to 2.5%; W1, Rung 1, K = 1: 7.90% [4.70%, 11.14%], 4.70 points outside 0.09% to 3.2%; W1, Rung 1, K = 5: 8.10% [4.54%, 11.54%], 4.60 points outside 0.00% to 3.5%; W1, Rung 1, K = 10: 9.01% [5.01%, 13.26%], 6.81 points outside 0.00% to 2.2%; W1, Rung 2, K = 1: 7.44% [4.11%, 10.99%], 5.14 points outside 0.01% to 2.3%; W1, Rung 2, K = 5: 7.41% [3.96%, 11.09%], 5.31 points outside 0.00% to 2.1%; W1, Rung 2, K = 10: 7.68% [4.05%, 11.61%], 6.13 points outside 0.00% to 1.55%; W1, Rung 3, K = 1: 7.94% [4.80%, 11.30%], 4.64 points outside 0.17% to 3.3%; W1, Rung 3, K = 5: 8.37% [4.91%, 11.83%], 4.27 points outside 0.00% to 4.1%; W1, Rung 3, K = 10: 9.63% [5.63%, 13.76%], 7.13 points outside 0.00% to 2.5% |
| 4. Cells expected to miss the stability rule | failed | W1, K = 10, rung 2: 615 right, 7395 wrong, predicted unstable |

## 1. The learning curve (W0): held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W0, n = 1, K = 1 | 4.66% [4.45%, 4.86%] | 3.6% to 5.1% | held |
| W0, n = 1, K = 5 | 13.09% [12.58%, 13.57%] | 10.7% to 15.0% | held |
| W0, n = 1, K = 10 | 49.53% [48.40%, 50.57%] | 46.4% to 55.2% | held |
| W0, n = 3, K = 1 | 4.68% [4.48%, 4.90%] | 3.7% to 5.2% | held |
| W0, n = 3, K = 5 | 13.24% [12.77%, 13.75%] | 9.9% to 13.6% | held |
| W0, n = 3, K = 10 | 51.29% [50.17%, 52.40%] | 47.8% to 56.3% | held |
| W0, n = 10, K = 1 | 4.70% [4.49%, 4.92%] | 3.8% to 5.2% | held |
| W0, n = 10, K = 5 | 13.32% [12.87%, 13.84%] | 10.1% to 13.6% | held |
| W0, n = 10, K = 10 | 51.91% [50.79%, 53.08%] | 49.6% to 58.2% | held |
| W0, n = 30, K = 1 | 4.70% [4.48%, 4.93%] | 3.9% to 5.4% | held |
| W0, n = 30, K = 5 | 13.18% [12.71%, 13.64%] | 9.9% to 13.5% | held |
| W0, n = 30, K = 10 | 51.61% [50.49%, 52.74%] | 49.1% to 57.8% | held |
| W0, lc1 against the full set, K = 1 | 0.02 points (4.66% against 4.67%) | within 1.5 points | held |
| W0, lc1 against the full set, K = 5 | 0.06 points (13.09% against 13.15%) | within 1.5 points | held |
| W0, lc1 against the full set, K = 10 | 1.79 points (49.53% against 51.32%) | within 5 points | held |
| W0, lc3 against the full set, K = 1 | 0.00 points (4.68% against 4.67%) | within 1.5 points | held |
| W0, lc3 against the full set, K = 5 | 0.09 points (13.24% against 13.15%) | within 1.5 points | held |
| W0, lc3 against the full set, K = 10 | 0.03 points (51.29% against 51.32%) | within 5 points | held |
| W0, lc10 against the full set, K = 1 | 0.02 points (4.70% against 4.67%) | within 1.5 points | held |
| W0, lc10 against the full set, K = 5 | 0.17 points (13.32% against 13.15%) | within 1.5 points | held |
| W0, lc10 against the full set, K = 10 | 0.59 points (51.91% against 51.32%) | within 5 points | held |
| W0, lc30 against the full set, K = 1 | 0.03 points (4.70% against 4.67%) | within 1.5 points | held |
| W0, lc30 against the full set, K = 5 | 0.03 points (13.18% against 13.15%) | within 1.5 points | held |
| W0, lc30 against the full set, K = 10 | 0.29 points (51.61% against 51.32%) | within 5 points | held |

## 2. The misspecification ladder (W0): held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W0, 1: × 0.75 or 1.25, K = 1 | 4.55% [4.33%, 4.79%] | 3.7% to 5.3% | held |
| W0, 1: × 0.75 or 1.25, K = 5 | 11.31% [10.86%, 11.78%] | 8.5% to 12.5% | held |
| W0, 1: × 0.75 or 1.25, K = 10 | 44.08% [43.04%, 45.17%] | 40.4% to 50.3% | held |
| W0, 2: × 0.5 or 2, K = 1 | 3.99% [3.75%, 4.23%] | 3.0% to 5.0% | held |
| W0, 2: × 0.5 or 2, K = 5 | 5.41% [5.05%, 5.76%] | 4.3% to 6.9% | held |
| W0, 2: × 0.5 or 2, K = 10 | 16.10% [15.35%, 16.96%] | 13.1% to 20.1% | held |
| W0, 3: one gamma density, K = 1 | 4.69% [4.47%, 4.91%] | 3.9% to 5.4% | held |
| W0, 3: one gamma density, K = 5 | 13.96% [13.46%, 14.45%] | 11.2% to 15.2% | held |
| W0, 3: one gamma density, K = 10 | 52.89% [51.80%, 53.99%] | 49.8% to 58.9% | held |
| W0, K = 10: rung 1 below rung 0 | 44.08% [43.04%, 45.17%] against 51.32% [50.25%, 52.44%] | below, intervals apart | held |
| W0, K = 10: rung 2 below rung 1 | 16.10% [15.35%, 16.96%] against 44.08% [43.04%, 45.17%] | below, intervals apart | held |
| W0, K = 1: mis1 against rung 0 | 0.12 points (4.55% against 4.67%) | within 1 points | held |
| W0, K = 1: mis2 against rung 0 | 0.69 points (3.99% against 4.67%) | within 1 points | held |
| W0, K = 1: gamma against rung 0 | 0.01 points (4.69% against 4.67%) | within 1 points | held |
| W0, K = 1: gamma against rung 0 | 0.01 points (4.69% against 4.67%) | within 2 points | held |
| W0, K = 5: gamma against rung 0 | 0.80 points (13.96% against 13.15%) | within 2 points | held |
| W0, K = 10: gamma against rung 0 | 1.57 points (52.89% against 51.32%) | within 2 points | held |

## 3. W1: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W1, n = 1, K = 1 | 7.92% [4.77%, 11.02%] | 0.17% to 3.6% | failed |
| W1, n = 1, K = 5 | 8.26% [5.00%, 11.94%] | 0.00% to 3.8% | failed |
| W1, n = 1, K = 10 | 9.30% [5.38%, 13.50%] | 0.00% to 2.2% | failed |
| W1, n = 3, K = 1 | 7.92% [4.77%, 11.06%] | 0.05% to 3.7% | failed |
| W1, n = 3, K = 5 | 8.26% [4.88%, 11.75%] | 0.00% to 3.7% | failed |
| W1, n = 3, K = 10 | 9.31% [5.38%, 13.43%] | 0.00% to 2.2% | failed |
| W1, n = 10, K = 1 | 7.90% [4.75%, 11.11%] | 0.14% to 3.5% | failed |
| W1, n = 10, K = 5 | 8.29% [4.80%, 11.85%] | 0.00% to 4.0% | failed |
| W1, n = 10, K = 10 | 9.38% [5.49%, 13.48%] | 0.00% to 2.2% | failed |
| W1, n = 30, K = 1 | 7.93% [4.90%, 11.03%] | 0.16% to 3.4% | failed |
| W1, n = 30, K = 5 | 8.33% [5.09%, 11.91%] | 0.00% to 3.8% | failed |
| W1, n = 30, K = 10 | 9.58% [5.61%, 13.99%] | 0.00% to 2.5% | failed |
| W1, Rung 1, K = 1 | 7.90% [4.70%, 11.14%] | 0.09% to 3.2% | failed |
| W1, Rung 1, K = 5 | 8.10% [4.54%, 11.54%] | 0.00% to 3.5% | failed |
| W1, Rung 1, K = 10 | 9.01% [5.01%, 13.26%] | 0.00% to 2.2% | failed |
| W1, Rung 2, K = 1 | 7.44% [4.11%, 10.99%] | 0.01% to 2.3% | failed |
| W1, Rung 2, K = 5 | 7.41% [3.96%, 11.09%] | 0.00% to 2.1% | failed |
| W1, Rung 2, K = 10 | 7.68% [4.05%, 11.61%] | 0.00% to 1.55% | failed |
| W1, Rung 3, K = 1 | 7.94% [4.80%, 11.30%] | 0.17% to 3.3% | failed |
| W1, Rung 3, K = 5 | 8.37% [4.91%, 11.83%] | 0.00% to 4.1% | failed |
| W1, Rung 3, K = 10 | 9.63% [5.63%, 13.76%] | 0.00% to 2.5% | failed |

## 4. Cells expected to miss the stability rule: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W1, K = 10, rung 2 | 615 right, 7395 wrong | unstable | failed |
| W1, K = 10, lc1 (near the limit; not judged) | 745 right, 7265 wrong | near the limit | stable |
| W1, K = 10, lc3 (near the limit; not judged) | 746 right, 7264 wrong | near the limit | stable |
| W1, K = 10, lc10 (near the limit; not judged) | 751 right, 7259 wrong | near the limit | stable |
| W1, K = 10, lc30 (near the limit; not judged) | 767 right, 7243 wrong | near the limit | stable |
| W1, K = 10, main (near the limit; not judged) | 774 right, 7236 wrong | near the limit | stable |
| W1, K = 10, mis1 (near the limit; not judged) | 722 right, 7288 wrong | near the limit | stable |
| W1, K = 10, gamma (near the limit; not judged) | 771 right, 7239 wrong | near the limit | stable |
