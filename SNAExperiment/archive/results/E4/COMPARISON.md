# E4: measured against the predictions

Full run: `results/E4/`, 400 runs per cell. Measured: rate [95% interval].

Verdict per item: failed if any judged cell or claim fails; unstable if every cell of the item misses the stability rule (at least 50 right and 50 wrong decisions); held otherwise. A cell that misses the stability rule is reported and not judged. Ranges are as printed in the predictions file.

| Item | Verdict | Failed cells (distance outside the range) |
|---|---|---|
| 1. Stride at purity 1.0 (R = 1) | held | - |
| 2. Purity (R = 1) | held | - |
| 3. R = 100 (10-hour window, K = 5) | held | - |
| 4. Cells expected to miss the stability rule | held | - |

## 1. Stride at purity 1.0 (R = 1): held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| K = 3, s = 2 | 12.87% [12.42%, 13.33%] | 10.1% to 13.5% | held |
| K = 3, s = 5 | 19.11% [18.54%, 19.69%] | 17.1% to 21.6% | held |
| K = 3, s = 10 | 18.97% [18.37%, 19.54%] | 16.0% to 20.6% | held |
| K = 5, s = 2 | 31.75% [30.93%, 32.61%] | 29.2% to 35.9% | held |
| K = 5, s = 5 | 42.09% [41.09%, 43.01%] | 38.2% to 45.5% | held |
| K = 5, s = 10 | 42.08% [41.00%, 43.04%] | 37.9% to 47.3% | held |
| K = 10, s = 2 | 82.79% [81.92%, 83.68%] | 81.7% to 89.3% | held |
| K = 10, s = 5 | 89.26% [88.50%, 90.02%] | 84.5% to 92.6% | held |
| K = 10, s = 10 | 89.76% [88.94%, 90.57%] | 83.6% to 91.1% | held |
| K = 20, s = 2 | 99.67% [99.45%, 99.86%] | 99.2% to 100.0% | unstable |
| K = 20, s = 5 | 99.87% [99.74%, 99.97%] | 99.0% to 100.0% | unstable |
| K = 20, s = 10 | 99.88% [99.73%, 100.00%] | 98.8% to 100.0% | unstable |
| K = 5: s = 5 above s = 1 | 42.09% [41.09%, 43.01%] against 13.15% [12.72%, 13.63%] | above, intervals apart | held |
| K = 10: s = 5 above s = 1 | 89.26% [88.50%, 90.02%] against 51.32% [50.19%, 52.43%] | above, intervals apart | held |

## 2. Purity (R = 1): held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| K = 3, p = 0.8, s = 1 | 5.03% [4.76%, 5.33%] | 3.9% to 5.7% | held |
| K = 3, p = 0.8, s = 5 | 7.62% [7.28%, 7.97%] | 5.8% to 8.7% | held |
| K = 3, p = 0.5, s = 1 | 2.80% [2.60%, 3.04%] | 1.89% to 3.8% | held |
| K = 3, p = 0.5, s = 5 | 2.73% [2.50%, 2.95%] | 1.57% to 3.0% | held |
| K = 5, p = 0.8, s = 1 | 10.26% [9.74%, 10.80%] | 7.8% to 13.0% | held |
| K = 5, p = 0.8, s = 5 | 21.21% [20.45%, 22.00%] | 16.8% to 22.6% | held |
| K = 5, p = 0.5, s = 1 | 6.84% [6.42%, 7.25%] | 4.4% to 9.1% | held |
| K = 5, p = 0.5, s = 5 | 10.36% [9.79%, 10.93%] | 6.6% to 11.4% | held |
| K = 10, p = 0.8, s = 1 | 27.24% [26.22%, 28.24%] | 21.4% to 30.5% | held |
| K = 10, p = 0.8, s = 5 | 45.78% [44.50%, 47.00%] | 41.4% to 51.7% | held |
| K = 10, p = 0.5, s = 1 | 9.03% [8.35%, 9.75%] | 6.8% to 12.7% | held |
| K = 10, p = 0.5, s = 5 | 12.63% [11.76%, 13.50%] | 8.1% to 17.1% | held |
| K = 20, p = 0.8, s = 1 | 51.13% [49.33%, 52.87%] | 41.5% to 53.2% | held |
| K = 20, p = 0.8, s = 5 | 72.92% [71.34%, 74.53%] | 67.7% to 85.4% | held |
| K = 20, p = 0.5, s = 1 | 15.35% [14.06%, 16.81%] | 8.7% to 19.3% | held |
| K = 20, p = 0.5, s = 5 | 23.95% [22.23%, 25.58%] | 17.6% to 33.9% | held |
| K = 10, s = 1: p = 0.8 below p = 1.0 | 27.24% [26.22%, 28.24%] against 51.32% [50.19%, 52.43%] | below, intervals apart | held |
| K = 10, s = 1: p = 0.5 below p = 0.8 | 9.03% [8.35%, 9.75%] against 27.24% [26.22%, 28.24%] | below, intervals apart | held |
| K = 10, s = 5: p = 0.8 below p = 1.0 | 45.78% [44.50%, 47.00%] against 89.26% [88.50%, 90.02%] | below, intervals apart | held |
| K = 10, s = 5: p = 0.5 below p = 0.8 | 12.63% [11.76%, 13.50%] against 45.78% [44.50%, 47.00%] | below, intervals apart | held |
| K = 5, s = 5: p = 0.8 below p = 1.0 | 21.21% [20.45%, 22.00%] against 42.09% [41.09%, 43.01%] | below, intervals apart | held |
| K = 5, s = 5: p = 0.5 below p = 0.8 | 10.36% [9.79%, 10.93%] against 21.21% [20.45%, 22.00%] | below, intervals apart | held |
| K = 5, s = 1: p = 0.8 within or below p = 1.0 | 10.26% [9.74%, 10.80%] against 13.15% [12.72%, 13.63%] | not above | held |
| K = 5, s = 1: p = 0.5 within or below p = 0.8 | 6.84% [6.42%, 7.25%] against 10.26% [9.74%, 10.80%] | not above | held |

## 3. R = 100 (10-hour window, K = 5): held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| R = 100, K = 5, p = 1.0, s = 1 | 7.16% [7.05%, 7.27%] | 6.8% to 7.7% | held |
| R = 100, K = 5, p = 1.0, s = 5 | 30.99% [30.71%, 31.28%] | 29.9% to 32.4% | held |
| R = 100, K = 5, p = 0.8, s = 1 | 5.58% [5.48%, 5.67%] | 5.2% to 5.9% | held |
| R = 100, K = 5, p = 0.8, s = 5 | 13.35% [13.16%, 13.54%] | 12.7% to 14.3% | held |
| R = 100, K = 1 | 2.52% [2.48%, 2.55%] | 2.4% to 2.7% | held |

## 4. Cells expected to miss the stability rule: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| K = 20, s = 2 | 3616 right, 12 wrong | unstable | held |
| K = 20, s = 5 | 3128 right, 4 wrong | unstable | held |
| K = 20, s = 10 | 2542 right, 3 wrong | unstable | held |
