# Experiment E4

## K = 1: the naive observer, no grouping given

| Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|
| W0 | R = 1 | 4.67% [4.44%, 4.89%] | 1.11% | 79,887 (3,734 right, 76,153 wrong; 400 runs) | stable |
| W0 | R = 100 | 2.52% [2.48%, 2.55%] | 0.55% | 1,233,308 (31,038 right, 1,202,270 wrong; 400 runs) | stable |


## K > 1: the naive K-record attacker by stride and purity

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. Spacing: the mean time between successive records of a group. A share 1 - purity of each group's records, rounded to whole records, is replaced by records of other identities from the same window; the actual purity is shown.

| K | Grouping | Purity | Stride | Spacing (min) | Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | given | 1 (actual 1.00) | 1 | 19 | W0 | R = 1 | 6.43% [6.11%, 6.76%] | 1.26% | 26,499 (1,703 right, 24,796 wrong; 400 runs) | stable |
| 5 | given | 1 (actual 1.00) | 1 | 19 | W0 | R = 1 | 13.15% [12.72%, 13.63%] | 1.43% | 15,829 (2,082 right, 13,747 wrong; 400 runs) | stable |
| 10 | given | 1 (actual 1.00) | 1 | 19 | W0 | R = 1 | 51.32% [50.19%, 52.43%] | 1.98% | 7,816 (4,011 right, 3,805 wrong; 400 runs) | stable |
| 20 | given | 1 (actual 1.00) | 1 | 19 | W0 | R = 1 | 95.96% [95.29%, 96.58%] | 3.77% | 3,810 (3,656 right, 154 wrong; 400 runs) | stable |
| 3 | given | 1 (actual 1.00) | 2 | 39 | W0 | R = 1 | 12.87% [12.42%, 13.33%] | 1.33% | 26,365 (3,394 right, 22,971 wrong; 400 runs) | stable |
| 5 | given | 1 (actual 1.00) | 2 | 39 | W0 | R = 1 | 31.75% [30.93%, 32.61%] | 1.60% | 15,665 (4,974 right, 10,691 wrong; 400 runs) | stable |
| 10 | given | 1 (actual 1.00) | 2 | 39 | W0 | R = 1 | 82.79% [81.92%, 83.68%] | 2.55% | 7,634 (6,320 right, 1,314 wrong; 400 runs) | stable |
| 20 | given | 1 (actual 1.00) | 2 | 39 | W0 | R = 1 | 99.67% [99.45%, 99.86%] | 6.49% | 3,628 (3,616 right, 12 wrong; 400 runs) | unstable |
| 3 | given | 1 (actual 1.00) | 5 | 97 | W0 | R = 1 | 19.11% [18.54%, 19.69%] | 1.39% | 25,982 (4,966 right, 21,016 wrong; 400 runs) | stable |
| 5 | given | 1 (actual 1.00) | 5 | 97 | W0 | R = 1 | 42.09% [41.09%, 43.01%] | 1.74% | 15,183 (6,390 right, 8,793 wrong; 400 runs) | stable |
| 10 | given | 1 (actual 1.00) | 5 | 97 | W0 | R = 1 | 89.26% [88.50%, 90.02%] | 3.04% | 7,132 (6,366 right, 766 wrong; 400 runs) | stable |
| 20 | given | 1 (actual 1.00) | 5 | 96 | W0 | R = 1 | 99.87% [99.74%, 99.97%] | 9.35% | 3,132 (3,128 right, 4 wrong; 400 runs) | unstable |
| 3 | given | 1 (actual 1.00) | 10 | 194 | W0 | R = 1 | 18.97% [18.37%, 19.54%] | 1.39% | 25,286 (4,798 right, 20,488 wrong; 400 runs) | stable |
| 5 | given | 1 (actual 1.00) | 10 | 194 | W0 | R = 1 | 42.08% [41.00%, 43.04%] | 1.74% | 14,545 (6,120 right, 8,425 wrong; 400 runs) | stable |
| 10 | given | 1 (actual 1.00) | 10 | 192 | W0 | R = 1 | 89.76% [88.94%, 90.57%] | 3.07% | 6,545 (5,875 right, 670 wrong; 400 runs) | stable |
| 20 | given | 1 (actual 1.00) | 10 | 187 | W0 | R = 1 | 99.88% [99.73%, 100.00%] | 9.52% | 2,545 (2,542 right, 3 wrong; 400 runs) | unstable |
| 3 | given | 0.8 (actual 0.67) | 1 | 19 | W0 | R = 1 | 5.03% [4.76%, 5.33%] | 1.19% | 26,499 (1,333 right, 25,166 wrong; 400 runs) | stable |
| 5 | given | 0.8 (actual 0.80) | 1 | 19 | W0 | R = 1 | 10.26% [9.74%, 10.80%] | 1.36% | 15,829 (1,624 right, 14,205 wrong; 400 runs) | stable |
| 10 | given | 0.8 (actual 0.80) | 1 | 19 | W0 | R = 1 | 27.24% [26.22%, 28.24%] | 1.79% | 7,816 (2,129 right, 5,687 wrong; 400 runs) | stable |
| 20 | given | 0.8 (actual 0.80) | 1 | 19 | W0 | R = 1 | 51.13% [49.33%, 52.87%] | 3.04% | 3,810 (1,948 right, 1,862 wrong; 400 runs) | stable |
| 3 | given | 0.8 (actual 0.67) | 5 | 97 | W0 | R = 1 | 7.62% [7.28%, 7.97%] | 1.23% | 25,982 (1,980 right, 24,002 wrong; 400 runs) | stable |
| 5 | given | 0.8 (actual 0.80) | 5 | 97 | W0 | R = 1 | 21.21% [20.45%, 22.00%] | 1.55% | 15,183 (3,220 right, 11,963 wrong; 400 runs) | stable |
| 10 | given | 0.8 (actual 0.80) | 5 | 97 | W0 | R = 1 | 45.78% [44.50%, 47.00%] | 2.43% | 7,132 (3,265 right, 3,867 wrong; 400 runs) | stable |
| 20 | given | 0.8 (actual 0.80) | 5 | 96 | W0 | R = 1 | 72.92% [71.34%, 74.53%] | 5.68% | 3,132 (2,284 right, 848 wrong; 400 runs) | stable |
| 3 | given | 0.5 (actual 0.33) | 1 | 19 | W0 | R = 1 | 2.80% [2.60%, 3.04%] | 1.10% | 26,499 (743 right, 25,756 wrong; 400 runs) | stable |
| 5 | given | 0.5 (actual 0.60) | 1 | 19 | W0 | R = 1 | 6.84% [6.42%, 7.25%] | 1.28% | 15,829 (1,082 right, 14,747 wrong; 400 runs) | stable |
| 10 | given | 0.5 (actual 0.50) | 1 | 19 | W0 | R = 1 | 9.03% [8.35%, 9.75%] | 1.48% | 7,816 (706 right, 7,110 wrong; 400 runs) | stable |
| 20 | given | 0.5 (actual 0.50) | 1 | 19 | W0 | R = 1 | 15.35% [14.06%, 16.81%] | 2.14% | 3,810 (585 right, 3,225 wrong; 400 runs) | stable |
| 3 | given | 0.5 (actual 0.33) | 5 | 97 | W0 | R = 1 | 2.73% [2.50%, 2.95%] | 1.10% | 25,982 (709 right, 25,273 wrong; 400 runs) | stable |
| 5 | given | 0.5 (actual 0.60) | 5 | 97 | W0 | R = 1 | 10.36% [9.79%, 10.93%] | 1.38% | 15,183 (1,573 right, 13,610 wrong; 400 runs) | stable |
| 10 | given | 0.5 (actual 0.50) | 5 | 97 | W0 | R = 1 | 12.63% [11.76%, 13.50%] | 1.69% | 7,132 (901 right, 6,231 wrong; 400 runs) | stable |
| 20 | given | 0.5 (actual 0.50) | 5 | 96 | W0 | R = 1 | 23.95% [22.23%, 25.58%] | 2.94% | 3,132 (750 right, 2,382 wrong; 400 runs) | stable |
| 5 | given | 1 (actual 1.00) | 1 | 19 | W0 | R = 100 | 7.16% [7.05%, 7.27%] | 0.72% | 230,281 (16,490 right, 213,791 wrong; 400 runs) | stable |
| 5 | given | 0.8 (actual 0.80) | 1 | 19 | W0 | R = 100 | 5.58% [5.48%, 5.67%] | 0.68% | 230,281 (12,841 right, 217,440 wrong; 400 runs) | stable |
| 5 | given | 1 (actual 1.00) | 5 | 96 | W0 | R = 100 | 30.99% [30.71%, 31.28%] | 0.89% | 187,641 (58,145 right, 129,496 wrong; 400 runs) | stable |
| 5 | given | 0.8 (actual 0.80) | 5 | 96 | W0 | R = 100 | 13.35% [13.16%, 13.54%] | 0.77% | 187,641 (25,044 right, 162,597 wrong; 400 runs) | stable |
