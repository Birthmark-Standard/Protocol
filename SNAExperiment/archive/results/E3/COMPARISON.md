# E3: measured against the predictions

Full run: `results/E3/`, 400 runs per cell. Measured: rate or lead [95% interval].

Verdict per item: failed if any judged cell or claim fails; unstable if every cell of the item misses the stability rule (at least 50 right and 50 wrong decisions); held otherwise. A cell that misses the stability rule is reported and not judged. Ranges are as printed in the predictions file.

| Item | Verdict | Failed cells (distance outside the range) |
|---|---|---|
| 1. Each observer at K = 1 (no grouping given) | failed | W1, R = 1, naive: 7.95% [4.87%, 11.27%], 4.65 points outside 0.08% to 3.3%; W1, R = 1, fitted: 10.28% [4.90%, 15.98%], 8.08 points outside 0.12% to 2.2%; W1, R = 1, capture-aware: 8.01% [5.11%, 11.12%], 4.61 points outside 0.44% to 3.4%; W1, R = 1, oracle: 8.14% [5.16%, 11.14%], 4.44 points outside 0.23% to 3.7%; W3, R = 1, Poisson: 4.25% [3.49%, 4.99%], 1.05 points outside 0.19% to 3.2%; W3mis, R = 1, Poisson: 6.93% [5.66%, 8.45%], 2.33 points outside 0.48% to 4.6%; W3mis, R = 1, fitted: 8.13% [7.13%, 9.26%], 1.63 points outside 2.1% to 6.5%; W2mis, R = 1, Poisson: 0.59% [0.43%, 0.76%], 0.45 points outside 0.00% to 0.14%; `addr_share` 5 unmatched (address level), R = 1, Poisson: 98.22% [96.90%, 99.47%], 1.74 points outside 99.96% to 100.0%; `addr_share` 5 unmatched (address level), R = 1, fitted: 98.20% [96.89%, 99.44%], 1.76 points outside 99.96% to 100.0% |
| 2. Each observer at K = 5 and K = 10 (R = 1) | failed | W1, K = 5, naive: 8.28% [4.84%, 11.87%], 4.48 points outside 0.00% to 3.8%; W1, K = 5, fitted: 10.69% [5.03%, 16.95%], 8.59 points outside 0.00% to 2.1%; W1, K = 5, capture-aware: 10.69% [7.75%, 13.59%], 3.29 points outside 2.7% to 7.4%; W1, K = 5, oracle: 12.05% [9.22%, 14.88%], 2.85 points outside 3.0% to 9.2%; W1, K = 10, naive: 9.66% [5.64%, 13.96%], 7.16 points outside 0.00% to 2.5%; W1, K = 10, fitted: 11.31% [5.60%, 17.86%], 9.21 points outside 0.00% to 2.1%; W1, K = 10, capture-aware: 14.12% [10.12%, 18.09%], 4.02 points outside 0.15% to 10.1%; W1, K = 10, oracle: 16.74% [12.79%, 20.95%], 3.64 points outside 1.79% to 13.1%; W2, K = 5, fitted: 12.15% [6.75%, 18.11%], 0.85 points outside 0.00% to 11.3%; W2, K = 10, fitted: 13.27% [7.72%, 19.90%], 0.27 points outside 0.00% to 13.0%; W2, K = 10, capture-aware: 18.81% [14.23%, 23.34%], 0.21 points outside 0.00% to 18.6%; W3, K = 5, Poisson: 12.33% [10.77%, 13.94%], 0.13 points outside 3.5% to 12.2%; W3mis, K = 5, Poisson: 12.87% [10.59%, 15.26%], 3.77 points outside 0.24% to 9.1%; W3mis, K = 5, fitted: 17.46% [15.28%, 19.59%], 1.76 points outside 4.6% to 15.7%; W3mis, K = 10, Poisson: 20.47% [17.39%, 23.44%], 1.57 points outside 2.7% to 18.9%; W2mis, K = 5, Poisson: 2.23% [1.79%, 2.72%], 0.03 points outside 0.20% to 2.2%; `addr_share` 5 unmatched, K = 5, Poisson: 98.21% [96.81%, 99.46%], 1.59 points outside 99.8% to 100.0%; `addr_share` 5 unmatched, K = 5, fitted: 98.21% [96.83%, 99.46%], 1.59 points outside 99.8% to 100.0%; `addr_share` 5 unmatched, K = 10, Poisson: 98.22% [96.74%, 99.48%], 1.38 points outside 99.6% to 100.0%; `addr_share` 5 unmatched, K = 10, fitted: 98.22% [96.76%, 99.46%], 1.38 points outside 99.6% to 100.0% |
| 3. Leads over the naive observer (R = 1) | failed | W1, Rate-aware, Poisson, K = 1: -5.16 [-8.44, -1.78], 3.46 points outside +1.66 (−1.7 to +5.1); W1, Rate-aware, fitted, K = 1: +2.33 [-1.53, +6.26], 1.83 points outside −0.51 (−1.6 to +0.5); W1, Rate-aware, fitted, K = 5: +2.41 [-1.63, +6.69], 1.81 points outside −0.70 (−2.0 to +0.6); W1, Rate-aware, fitted, K = 10: +1.65 [-2.86, +6.36], 0.35 points outside −0.14 (−1.6 to +1.3); W3mis, Rate-aware, fitted, K = 1: +0.02 [-0.88, +0.97], 0.62 points outside −3.05 (−5.5 to −0.6); W3mis, Rate-aware, fitted, K = 5: -3.28 [-5.27, -1.12], 0.92 points outside −9.70 (−15.2 to −4.2) |
| 4. Decoys that do not copy real traffic, and the rate-aware observers | failed | W3mis, R = 1, K = 1, fitted: +0.02 [-0.88, +0.97], predicted below zero |
| 5. Capture inference | held | - |
| 6. No record-mix arm | not judged | - |
| 7. Cells expected to miss the stability rule | failed | share5u, K = 1, Poisson: 78462 right, 1425 wrong, predicted unstable; share5u, K = 5, Poisson: 15546 right, 283 wrong, predicted unstable; share5u, K = 10, Poisson: 7677 right, 139 wrong, predicted unstable; share5u, K = 1, fitted: 78453 right, 1434 wrong, predicted unstable; share5u, K = 5, fitted: 15546 right, 283 wrong, predicted unstable; share5u, K = 10, fitted: 7677 right, 139 wrong, predicted unstable |

## 1. Each observer at K = 1 (no grouping given): failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W0, R = 1, Poisson | 4.58% [4.29%, 4.87%] | 3.3% to 5.3% | held |
| W0, R = 1, fitted | 4.34% [3.97%, 4.72%] | 2.4% to 4.5% | held |
| W0, R = 1, capture-aware | 4.74% [4.53%, 4.95%] | 3.9% to 5.3% | held |
| W0, R = 1, oracle | 4.78% [4.58%, 4.99%] | 3.8% to 5.3% | held |
| W0, R = 100, Poisson | 2.49% [2.41%, 2.57%] | 2.1% to 2.8% | held |
| W0, R = 100, fitted | 2.44% [2.37%, 2.52%] | 2.0% to 2.7% | held |
| W0, R = 100, capture-aware | 2.53% [2.45%, 2.61%] | 2.2% to 2.8% | held |
| W0, R = 100, oracle | 2.58% [2.51%, 2.66%] | 2.2% to 2.8% | held |
| W1, R = 1, naive | 7.95% [4.87%, 11.27%] | 0.08% to 3.3% | failed |
| W1, R = 1, Poisson | 2.79% [2.26%, 3.39%] | 0.49% to 6.2% | held |
| W1, R = 1, fitted | 10.28% [4.90%, 15.98%] | 0.12% to 2.2% | failed |
| W1, R = 1, capture-aware | 8.01% [5.11%, 11.12%] | 0.44% to 3.4% | failed |
| W1, R = 1, oracle | 8.14% [5.16%, 11.14%] | 0.23% to 3.7% | failed |
| W1, R = 100, naive | 4.85% [4.50%, 5.20%] | 3.5% to 6.5% | held |
| W1, R = 100, Poisson | 4.80% [4.45%, 5.13%] | 3.5% to 6.6% | held |
| W1, R = 100, fitted | 4.44% [4.15%, 4.70%] | 2.8% to 5.0% | held |
| W1, R = 100, capture-aware | 4.82% [4.48%, 5.14%] | 3.5% to 6.6% | held |
| W1, R = 100, oracle | 4.91% [4.59%, 5.22%] | 3.6% to 6.6% | held |
| W2, R = 1, naive | 11.61% [7.99%, 15.61%] | 0.00% to 12.9% | held |
| W2, R = 1, Poisson | 3.18% [2.56%, 3.92%] | 0.83% to 7.3% | held |
| W2, R = 1, fitted | 11.80% [7.07%, 17.83%] | 0.00% to 11.8% | held |
| W2, R = 1, capture-aware | 11.66% [7.88%, 15.48%] | 0.00% to 12.8% | held |
| W2, R = 1, oracle | 11.74% [8.03%, 15.60%] | 0.00% to 13.1% | held |
| W2, R = 100, naive | 7.06% [6.53%, 7.61%] | 5.4% to 8.8% | held |
| W2, R = 100, Poisson | 6.79% [6.24%, 7.34%] | 5.2% to 8.9% | held |
| W2, R = 100, fitted | 5.83% [5.47%, 6.21%] | 5.3% to 8.1% | held |
| W2, R = 100, capture-aware | 7.07% [6.52%, 7.62%] | 5.1% to 8.8% | held |
| W2, R = 100, oracle | 7.10% [6.55%, 7.65%] | 5.3% to 8.8% | held |
| W3, R = 1, naive | 4.70% [4.45%, 4.96%] | 3.5% to 5.1% | held |
| W3, R = 1, Poisson | 4.25% [3.49%, 4.99%] | 0.19% to 3.2% | failed |
| W3, R = 1, fitted | 4.21% [3.74%, 4.70%] | 1.75% to 4.6% | held |
| W3, R = 1, capture-aware | 4.76% [4.49%, 5.04%] | 3.2% to 4.8% | held |
| W3, R = 1, oracle | 4.86% [4.63%, 5.10%] | 3.2% to 5.0% | held |
| W3, R = 100, naive | 4.04% [3.88%, 4.18%] | 3.6% to 4.5% | held |
| W3, R = 100, Poisson | 4.03% [3.89%, 4.17%] | 3.6% to 4.6% | held |
| W3, R = 100, fitted | 4.02% [3.88%, 4.17%] | 3.6% to 4.7% | held |
| W3, R = 100, capture-aware | 4.16% [4.01%, 4.30%] | 3.8% to 4.9% | held |
| W3, R = 100, oracle | 4.23% [4.08%, 4.37%] | 3.6% to 4.9% | held |
| W3mis, R = 1, naive | 8.11% [7.77%, 8.45%] | 6.1% to 8.6% | held |
| W3mis, R = 1, Poisson | 6.93% [5.66%, 8.45%] | 0.48% to 4.6% | failed |
| W3mis, R = 1, fitted | 8.13% [7.13%, 9.26%] | 2.1% to 6.5% | failed |
| W3mis, R = 1, capture-aware | 7.83% [7.50%, 8.14%] | 6.3% to 8.6% | held |
| W3mis, R = 1, oracle | 7.68% [7.39%, 7.96%] | 6.2% to 8.7% | held |
| W3mis, R = 100, naive | 0.53% [0.47%, 0.59%] | 0.18% to 0.63% | held |
| W3mis, R = 100, Poisson | 5.83% [5.70%, 5.96%] | 5.0% to 6.1% | held |
| W3mis, R = 100, fitted | 5.84% [5.71%, 5.96%] | 4.9% to 6.1% | held |
| W3mis, R = 100, capture-aware | 0.62% [0.56%, 0.69%] | 0.30% to 0.85% | held |
| W3mis, R = 100, oracle | 0.66% [0.60%, 0.73%] | 0.51% to 1.09% | held |
| W1mis, R = 1, naive | 0.29% [0.22%, 0.37%] | 0.05% to 0.83% | held |
| W1mis, R = 1, Poisson | 0.00% [0.00%, 0.00%] | 0.00% to 0.04% | unstable |
| W1mis, R = 1, fitted | 29.65% [27.87%, 31.41%] | 19.7% to 34.3% | held |
| W1mis, R = 1, capture-aware | 0.38% [0.30%, 0.46%] | 0.10% to 0.90% | held |
| W1mis, R = 1, oracle | 0.53% [0.45%, 0.62%] | 0.20% to 1.00% | held |
| W2mis, R = 1, naive | 11.25% [10.51%, 11.95%] | 8.7% to 14.5% | held |
| W2mis, R = 1, Poisson | 0.59% [0.43%, 0.76%] | 0.00% to 0.14% | failed |
| W2mis, R = 1, fitted | 34.14% [32.80%, 35.47%] | 31.1% to 40.5% | held |
| W2mis, R = 1, capture-aware | 11.25% [10.54%, 11.96%] | 8.4% to 14.2% | held |
| W2mis, R = 1, oracle | 11.33% [10.66%, 12.00%] | 8.6% to 14.0% | held |
| `addr_share` 5 unmatched (address level), R = 1, Poisson | 98.22% [96.90%, 99.47%] | 99.96% to 100.0% | failed |
| `addr_share` 5 unmatched (address level), R = 1, fitted | 98.20% [96.89%, 99.44%] | 99.96% to 100.0% | failed |
| `addr_share` 5 unmatched (address level), R = 1, capture-aware | 72.19% [71.21%, 73.13%] | 71.2% to 74.2% | held |
| `addr_share` 5 unmatched (address level), R = 1, oracle | 67.90% [66.89%, 68.76%] | 66.2% to 70.3% | held |

## 2. Each observer at K = 5 and K = 10 (R = 1): failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W0, K = 5, Poisson | 12.33% [11.55%, 13.11%] | 8.2% to 15.1% | held |
| W0, K = 5, fitted | 11.75% [10.74%, 12.77%] | 6.3% to 14.4% | held |
| W0, K = 5, capture-aware | 30.00% [29.30%, 30.71%] | 26.8% to 33.0% | held |
| W0, K = 5, oracle | 32.21% [31.52%, 32.91%] | 30.6% to 35.5% | held |
| W0, K = 10, Poisson | 45.23% [43.49%, 47.03%] | 38.2% to 52.6% | held |
| W0, K = 10, fitted | 41.08% [39.09%, 43.09%] | 31.4% to 48.0% | held |
| W0, K = 10, capture-aware | 87.47% [86.70%, 88.20%] | 85.9% to 91.0% | held |
| W0, K = 10, oracle | 89.47% [88.80%, 90.11%] | 88.7% to 93.0% | held |
| W1, K = 5, naive | 8.28% [4.84%, 11.87%] | 0.00% to 3.8% | failed |
| W1, K = 5, Poisson | 16.58% [13.78%, 19.98%] | 4.4% to 32.4% | held |
| W1, K = 5, fitted | 10.69% [5.03%, 16.95%] | 0.00% to 2.1% | failed |
| W1, K = 5, capture-aware | 10.69% [7.75%, 13.59%] | 2.7% to 7.4% | failed |
| W1, K = 5, oracle | 12.05% [9.22%, 14.88%] | 3.0% to 9.2% | failed |
| W1, K = 10, naive | 9.66% [5.64%, 13.96%] | 0.00% to 2.5% | failed |
| W1, K = 10, Poisson | 21.46% [18.00%, 25.61%] | 7.2% to 44.2% | held |
| W1, K = 10, fitted | 11.31% [5.60%, 17.86%] | 0.00% to 2.1% | failed |
| W1, K = 10, capture-aware | 14.12% [10.12%, 18.09%] | 0.15% to 10.1% | failed |
| W1, K = 10, oracle | 16.74% [12.79%, 20.95%] | 1.79% to 13.1% | failed |
| W2, K = 5, naive | 11.70% [7.70%, 15.63%] | 0.00% to 12.7% | held |
| W2, K = 5, Poisson | 16.94% [14.02%, 20.38%] | 6.0% to 37.6% | held |
| W2, K = 5, fitted | 12.15% [6.75%, 18.11%] | 0.00% to 11.3% | failed |
| W2, K = 5, capture-aware | 14.32% [10.72%, 17.88%] | 0.01% to 16.3% | held |
| W2, K = 5, oracle | 15.30% [11.65%, 18.81%] | 0.90% to 15.8% | held |
| W2, K = 10, naive | 12.79% [8.60%, 17.31%] | 0.00% to 13.3% | held |
| W2, K = 10, Poisson | 21.90% [18.08%, 26.36%] | 7.7% to 45.9% | held |
| W2, K = 10, fitted | 13.27% [7.72%, 19.90%] | 0.00% to 13.0% | failed |
| W2, K = 10, capture-aware | 18.81% [14.23%, 23.34%] | 0.00% to 18.6% | failed |
| W2, K = 10, oracle | 21.62% [17.07%, 26.13%] | 1.26% to 21.7% | held |
| W3, K = 5, naive | 17.38% [16.83%, 17.98%] | 14.5% to 18.8% | held |
| W3, K = 5, Poisson | 12.33% [10.77%, 13.94%] | 3.5% to 12.2% | failed |
| W3, K = 5, fitted | 15.35% [14.33%, 16.37%] | 9.3% to 18.6% | held |
| W3, K = 5, capture-aware | 28.74% [28.08%, 29.38%] | 24.7% to 28.8% | held |
| W3, K = 5, oracle | 30.38% [29.73%, 31.06%] | 27.0% to 31.9% | held |
| W3, K = 10, naive | 42.01% [41.18%, 42.86%] | 37.9% to 43.4% | held |
| W3, K = 10, Poisson | 24.60% [22.48%, 26.64%] | 13.1% to 25.4% | held |
| W3, K = 10, fitted | 35.76% [34.25%, 37.29%] | 26.5% to 38.9% | held |
| W3, K = 10, capture-aware | 69.72% [68.80%, 70.68%] | 66.4% to 74.1% | held |
| W3, K = 10, oracle | 72.70% [71.84%, 73.53%] | 69.8% to 77.8% | held |
| W3mis, K = 5, naive | 20.74% [20.08%, 21.38%] | 17.6% to 22.1% | held |
| W3mis, K = 5, Poisson | 12.87% [10.59%, 15.26%] | 0.24% to 9.1% | failed |
| W3mis, K = 5, fitted | 17.46% [15.28%, 19.59%] | 4.6% to 15.7% | failed |
| W3mis, K = 5, capture-aware | 34.13% [33.34%, 34.89%] | 31.1% to 38.9% | held |
| W3mis, K = 5, oracle | 36.22% [35.49%, 36.95%] | 33.1% to 39.6% | held |
| W3mis, K = 10, naive | 60.61% [59.60%, 61.69%] | 54.4% to 62.3% | held |
| W3mis, K = 10, Poisson | 20.47% [17.39%, 23.44%] | 2.7% to 18.9% | failed |
| W3mis, K = 10, fitted | 35.72% [32.87%, 38.52%] | 18.0% to 36.7% | held |
| W3mis, K = 10, capture-aware | 88.98% [88.28%, 89.70%] | 86.0% to 92.0% | held |
| W3mis, K = 10, oracle | 90.60% [89.95%, 91.26%] | 89.7% to 94.8% | held |
| W1mis, K = 5, naive | 0.11% [0.06%, 0.17%] | 0.00% to 0.34% | unstable |
| W1mis, K = 5, Poisson | 0.00% [0.00%, 0.00%] | 0.00% to 0.19% | unstable |
| W1mis, K = 5, fitted | 56.95% [54.08%, 59.89%] | 42.3% to 68.0% | held |
| W1mis, K = 5, capture-aware | 2.51% [2.21%, 2.81%] | 1.30% to 4.0% | held |
| W1mis, K = 5, oracle | 3.28% [2.94%, 3.62%] | 1.59% to 4.7% | held |
| W1mis, K = 10, naive | 0.01% [0.00%, 0.04%] | 0.00% to 0.38% | unstable |
| W1mis, K = 10, Poisson | 0.48% [0.33%, 0.66%] | 0.00% to 1.52% | unstable |
| W1mis, K = 10, fitted | 75.14% [71.95%, 78.28%] | 62.5% to 87.8% | held |
| W1mis, K = 10, capture-aware | 1.86% [1.50%, 2.24%] | 0.00% to 2.6% | held |
| W1mis, K = 10, oracle | 3.17% [2.68%, 3.69%] | 0.73% to 4.6% | held |
| W2mis, K = 5, naive | 10.78% [10.04%, 11.54%] | 8.4% to 15.1% | held |
| W2mis, K = 5, Poisson | 2.23% [1.79%, 2.72%] | 0.20% to 2.2% | failed |
| W2mis, K = 5, fitted | 54.13% [51.88%, 56.40%] | 49.6% to 66.8% | held |
| W2mis, K = 5, capture-aware | 12.84% [12.11%, 13.57%] | 8.9% to 15.4% | held |
| W2mis, K = 5, oracle | 13.44% [12.69%, 14.26%] | 10.1% to 16.1% | held |
| W2mis, K = 10, naive | 10.37% [9.60%, 11.22%] | 6.2% to 14.1% | held |
| W2mis, K = 10, Poisson | 19.92% [17.87%, 22.14%] | 10.5% to 25.5% | held |
| W2mis, K = 10, fitted | 75.67% [72.86%, 78.29%] | 72.6% to 90.1% | held |
| W2mis, K = 10, capture-aware | 15.99% [14.97%, 17.00%] | 12.2% to 21.3% | held |
| W2mis, K = 10, oracle | 17.84% [16.65%, 19.02%] | 12.7% to 23.1% | held |
| `addr_share` 5 unmatched, K = 5, Poisson | 98.21% [96.81%, 99.46%] | 99.8% to 100.0% | failed |
| `addr_share` 5 unmatched, K = 5, fitted | 98.21% [96.83%, 99.46%] | 99.8% to 100.0% | failed |
| `addr_share` 5 unmatched, K = 5, capture-aware | 86.37% [85.45%, 87.25%] | 84.0% to 88.7% | held |
| `addr_share` 5 unmatched, K = 5, oracle | 84.28% [83.42%, 85.16%] | 82.3% to 88.1% | held |
| `addr_share` 5 unmatched, K = 10, Poisson | 98.22% [96.74%, 99.48%] | 99.6% to 100.0% | failed |
| `addr_share` 5 unmatched, K = 10, fitted | 98.22% [96.76%, 99.46%] | 99.6% to 100.0% | failed |
| `addr_share` 5 unmatched, K = 10, capture-aware | 99.56% [99.23%, 99.83%] | 99.6% to 100.0% | unstable |
| `addr_share` 5 unmatched, K = 10, oracle | 99.55% [99.29%, 99.77%] | 99.6% to 100.0% | unstable |

## 3. Leads over the naive observer (R = 1): failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W0, Capture-aware, K = 1 | +0.07 [-0.05, +0.18] | +0.16 (−0.3 to +0.6) | held |
| W0, Capture-aware, K = 5 | +16.85 [+16.13, +17.59] | +17.83 (+15.2 to +20.5) | held |
| W0, Capture-aware, K = 10 | +36.16 [+35.06, +37.22] | +34.45 (+30.0 to +38.9) | held |
| W0, Oracle (upper bound), K = 1 | +0.11 [-0.03, +0.23] | +0.13 (−0.5 to +0.7) | held |
| W0, Oracle (upper bound), K = 5 | +19.06 [+18.37, +19.75] | +21.00 (+18.7 to +23.3) | held |
| W0, Oracle (upper bound), K = 10 | +38.15 [+37.09, +39.18] | +36.89 (+32.0 to +41.7) | held |
| W0, Rate-aware, fitted, K = 1 | -0.34 [-0.65, +0.02] | −0.99 (−1.9 to −0.0) | held |
| W0, Rate-aware, fitted, K = 5 | -1.40 [-2.28, -0.41] | −1.71 (−5.4 to +2.0) | held |
| W0, Rate-aware, fitted, K = 10 | -10.24 [-12.11, -8.43] | −14.27 (−23.2 to −5.3) | held |
| W1, Rate-aware, Poisson, K = 1 | -5.16 [-8.44, -1.78] | +1.66 (−1.7 to +5.1) | failed |
| W1, Rate-aware, Poisson, K = 5 | +8.30 [+2.83, +14.20] | +16.64 (+2.2 to +31.1) | held |
| W1, Rate-aware, Poisson, K = 10 | +11.80 [+5.11, +18.74] | +24.71 (+6.0 to +43.4) | held |
| W1, Rate-aware, fitted, K = 1 | +2.33 [-1.53, +6.26] | −0.51 (−1.6 to +0.5) | failed |
| W1, Rate-aware, fitted, K = 5 | +2.41 [-1.63, +6.69] | −0.70 (−2.0 to +0.6) | failed |
| W1, Rate-aware, fitted, K = 10 | +1.65 [-2.86, +6.36] | −0.14 (−1.6 to +1.3) | failed |
| W2, Rate-aware, Poisson, K = 1 | -8.42 [-12.47, -4.23] | −0.76 (−10.7 to +9.2) | held |
| W2, Rate-aware, Poisson, K = 5 | +5.24 [-0.55, +11.68] | +17.15 (−4.2 to +38.5) | held |
| W2, Rate-aware, Poisson, K = 10 | +9.11 [+2.38, +16.32] | +22.09 (−1.9 to +46.1) | held |
| W2, Rate-aware, fitted, K = 1 | +0.19 [-2.87, +3.51] | −0.16 (−2.1 to +1.8) | held |
| W2, Rate-aware, fitted, K = 5 | +0.45 [-2.89, +4.25] | −0.29 (−1.9 to +1.3) | held |
| W2, Rate-aware, fitted, K = 10 | +0.48 [-3.11, +4.54] | +0.44 (−2.2 to +3.1) | held |
| W3, Capture-aware, K = 1 | +0.06 [-0.05, +0.18] | −0.31 (−0.7 to +0.1) | held |
| W3, Capture-aware, K = 5 | +11.36 [+10.72, +11.98] | +10.13 (+7.2 to +13.0) | held |
| W3, Capture-aware, K = 10 | +27.71 [+26.69, +28.71] | +29.62 (+25.2 to +34.1) | held |
| W3, Rate-aware, fitted, K = 1 | -0.49 [-0.94, -0.01] | −1.15 (−2.7 to +0.4) | held |
| W3, Rate-aware, fitted, K = 5 | -2.03 [-3.06, -0.92] | −2.73 (−7.5 to +2.0) | held |
| W3, Rate-aware, fitted, K = 10 | -6.25 [-7.91, -4.55] | −7.97 (−13.6 to −2.3) | held |
| W3mis, Capture-aware, K = 1 | -0.28 [-0.41, -0.15] | +0.14 (−0.3 to +0.6) | held |
| W3mis, Capture-aware, K = 5 | +13.39 [+12.71, +14.08] | +15.16 (+11.3 to +19.0) | held |
| W3mis, Capture-aware, K = 10 | +28.38 [+27.35, +29.33] | +30.63 (+26.5 to +34.8) | held |
| W3mis, Rate-aware, fitted, K = 1 | +0.02 [-0.88, +0.97] | −3.05 (−5.5 to −0.6) | failed |
| W3mis, Rate-aware, fitted, K = 5 | -3.28 [-5.27, -1.12] | −9.70 (−15.2 to −4.2) | failed |
| W3mis, Rate-aware, fitted, K = 10 | -24.89 [-27.50, -22.30] | −31.01 (−40.4 to −21.6) | held |
| W1mis, Rate-aware, fitted, K = 1 | +29.36 [+27.51, +31.21] | +26.55 (+19.0 to +34.1) | held |
| W1mis, Rate-aware, fitted, K = 5 | +56.84 [+53.79, +59.76] | +55.07 (+42.8 to +67.3) | held |
| W1mis, Rate-aware, fitted, K = 10 | +75.13 [+72.05, +78.03] | +75.13 (+62.2 to +88.0) | held |
| W2mis, Rate-aware, fitted, K = 1 | +22.89 [+21.55, +24.24] | +24.21 (+18.8 to +29.6) | held |
| W2mis, Rate-aware, fitted, K = 5 | +43.35 [+41.03, +45.62] | +46.49 (+37.1 to +55.8) | held |
| W2mis, Rate-aware, fitted, K = 10 | +65.31 [+62.34, +68.08] | +71.19 (+60.0 to +82.4) | held |
| W0, R = 100, capture-aware, K = 1 | +0.04 | −2.7 to +0.7 | held |
| W0, R = 100, oracle, K = 1 | +0.10 | −2.7 to +0.7 | held |
| W0, R = 100, Poisson, K = 1 | +0.00 | −2.7 to +0.7 | held |
| W0, R = 100, fitted, K = 1 | -0.04 | −2.7 to +0.7 | held |
| W1, R = 100, capture-aware, K = 1 | -0.04 | −2.7 to +0.7 | held |
| W1, R = 100, oracle, K = 1 | +0.05 | −2.7 to +0.7 | held |
| W1, R = 100, Poisson, K = 1 | -0.06 | −2.7 to +0.7 | held |
| W1, R = 100, fitted, K = 1 | -0.42 | −2.7 to +0.7 | held |
| W2, R = 100, capture-aware, K = 1 | +0.01 | −2.7 to +0.7 | held |
| W2, R = 100, oracle, K = 1 | +0.04 | −2.7 to +0.7 | held |
| W2, R = 100, Poisson, K = 1 | -0.26 | −2.7 to +0.7 | held |
| W2, R = 100, fitted, K = 1 | -1.22 | −2.7 to +0.7 | held |
| W3, R = 100, capture-aware, K = 1 | +0.12 | −2.7 to +0.7 | held |
| W3, R = 100, oracle, K = 1 | +0.19 | −2.7 to +0.7 | held |
| W3, R = 100, Poisson, K = 1 | -0.00 | −2.7 to +0.7 | held |
| W3, R = 100, fitted, K = 1 | -0.02 | −2.7 to +0.7 | held |
| W3mis, R = 100, capture-aware, K = 1 | +0.09 | −2.7 to +0.7 | held |
| W3mis, R = 100, oracle, K = 1 | +0.13 | −2.7 to +0.7 | held |

## 4. Decoys that do not copy real traffic, and the rate-aware observers: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W3mis, R = 1, K = 1, Poisson | -1.17 [-2.47, +0.15] | below zero | held |
| W3mis, R = 1, K = 1, fitted | +0.02 [-0.88, +0.97] | below zero | failed |
| W3mis, R = 1, K = 5, Poisson | -7.87 [-9.99, -5.56] | below zero | held |
| W3mis, R = 1, K = 5, fitted | -3.28 [-5.27, -1.12] | below zero | held |
| W3mis, R = 1, K = 10, Poisson | -40.13 [-43.02, -37.17] | below zero | held |
| W3mis, R = 1, K = 10, fitted | -24.89 [-27.50, -22.30] | below zero | held |
| W3mis, R = 100, Poisson | +5.30 [+5.16, +5.43] | above zero, +4.6 to +5.7 | held |
| W3mis, R = 100, fitted | +5.31 [+5.18, +5.44] | above zero, +4.5 to +5.7 | held |
| `addr_share` 5 unmatched, K = 1, Poisson | +21.73 [+21.20, +22.23] | above zero, +21.3 to +24.9 | held |
| `addr_share` 5 unmatched, K = 1, fitted | +21.72 [+21.17, +22.22] | above zero, +21.3 to +24.9 | held |
| W1mis, K = 1, Poisson | -0.29 [-0.37, -0.22] | at or below zero | unstable |
| W1mis, K = 5, Poisson | -0.11 [-0.17, -0.06] | at or below zero | unstable |
| W1mis, K = 1, fitted | +29.36 [+27.51, +31.21] | above zero | held |
| W1mis, K = 5, fitted | +56.84 [+53.79, +59.76] | above zero | held |
| W1mis, K = 10, fitted | +75.13 [+72.05, +78.03] | above zero | held |
| W2mis, K = 1, Poisson | -10.67 [-11.40, -9.90] | at or below zero | held |
| W2mis, K = 5, Poisson | -8.56 [-9.61, -7.59] | at or below zero | held |
| W2mis, K = 1, fitted | +22.89 [+21.55, +24.24] | above zero | held |
| W2mis, K = 5, fitted | +43.35 [+41.03, +45.62] | above zero | held |
| W2mis, K = 10, fitted | +65.31 [+62.34, +68.08] | above zero | held |
| W1, K = 5, Poisson | +8.30 [+2.83, +14.20] | above zero | held |
| W1, K = 10, Poisson | +11.80 [+5.11, +18.74] | above zero | held |

## 5. Capture inference: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W0, R = 1: inferred against true captures | 8,265,535 against 8,265,533 (0.000%) | within 0.1% | held |
| W0, R = 1: inferred captures that are exactly one true capture | 60.2% | 57% to 64% | held |

## 6. No record-mix arm: not judged

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| No prediction: the item states that the arm is dropped. | - | - | - |

## 7. Cells expected to miss the stability rule: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| W1mis, K = 5, naive | 17 right, 15904 wrong | unstable | held |
| W1mis, K = 10, naive | 1 right, 7855 wrong | unstable | held |
| W1mis, K = 1, Poisson | 0 right, 80437 wrong | unstable | held |
| W1mis, K = 5, Poisson | 0 right, 15921 wrong | unstable | held |
| share5u, K = 1, Poisson | 78462 right, 1425 wrong | unstable | failed |
| share5u, K = 5, Poisson | 15546 right, 283 wrong | unstable | failed |
| share5u, K = 10, Poisson | 7677 right, 139 wrong | unstable | failed |
| share5u, K = 1, fitted | 78453 right, 1434 wrong | unstable | failed |
| share5u, K = 5, fitted | 15546 right, 283 wrong | unstable | failed |
| share5u, K = 10, fitted | 7677 right, 139 wrong | unstable | failed |
| share5u, K = 10, capture-aware | 7782 right, 34 wrong | unstable | held |
| share5u, K = 10, oracle | 7781 right, 35 wrong | unstable | held |
| W1mis, K = 10, Poisson (near the limit; not judged) | 38 right, 7818 wrong | near the limit | unstable |
| W2mis, K = 1, Poisson (near the limit; not judged) | 473 right, 80083 wrong | near the limit | stable |
| W1, K = 10, naive (near the limit; not judged) | 774 right, 7236 wrong | near the limit | stable |
| W1, K = 10, fitted (near the limit; not judged) | 906 right, 7104 wrong | near the limit | stable |
