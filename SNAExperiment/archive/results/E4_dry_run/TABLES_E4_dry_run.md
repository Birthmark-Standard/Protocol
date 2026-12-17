DRY RUN on model seeds. These are not results of E4.

# Experiment E4

## K = 1: the naive observer, no grouping given

| Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|
| W0 | R = 1 | 4.46% [3.94%, 4.97%] | 1.11% | 7,965 (355 right, 7,610 wrong; 40 runs) | stable |
| W0 | R = 100 | 2.53% [2.43%, 2.63%] | 0.55% | 122,826 (3,106 right, 119,720 wrong; 40 runs) | stable |


## K > 1: the naive K-record attacker by stride and purity

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. Spacing: the mean time between successive records of a group. A share 1 - purity of each group's records, rounded to whole records, is replaced by records of other identities from the same window; the actual purity is shown.

| K | Grouping | Purity | Stride | Spacing (min) | Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | given | 1 (actual 1.00) | 1 | 20 | W0 | R = 1 | 6.77% [5.92%, 7.57%] | 1.26% | 2,645 (179 right, 2,466 wrong; 40 runs) | stable |
| 5 | given | 1 (actual 1.00) | 1 | 19 | W0 | R = 1 | 12.06% [10.78%, 13.35%] | 1.43% | 1,576 (190 right, 1,386 wrong; 40 runs) | stable |
| 10 | given | 1 (actual 1.00) | 1 | 19 | W0 | R = 1 | 53.98% [50.79%, 57.14%] | 1.97% | 778 (420 right, 358 wrong; 40 runs) | stable |
| 20 | given | 1 (actual 1.00) | 1 | 20 | W0 | R = 1 | 97.35% [95.57%, 98.92%] | 3.77% | 378 (368 right, 10 wrong; 40 runs) | unstable |
| 3 | given | 1 (actual 1.00) | 2 | 39 | W0 | R = 1 | 11.82% [10.61%, 13.05%] | 1.33% | 2,631 (311 right, 2,320 wrong; 40 runs) | stable |
| 5 | given | 1 (actual 1.00) | 2 | 39 | W0 | R = 1 | 32.57% [30.08%, 34.90%] | 1.60% | 1,563 (509 right, 1,054 wrong; 40 runs) | stable |
| 10 | given | 1 (actual 1.00) | 2 | 39 | W0 | R = 1 | 85.51% [82.72%, 88.28%] | 2.55% | 759 (649 right, 110 wrong; 40 runs) | stable |
| 20 | given | 1 (actual 1.00) | 2 | 39 | W0 | R = 1 | 100.00% [100.00%, 100.00%] | 6.43% | 359 (359 right, 0 wrong; 40 runs) | unstable |
| 3 | given | 1 (actual 1.00) | 5 | 98 | W0 | R = 1 | 19.38% [17.69%, 20.95%] | 1.39% | 2,596 (503 right, 2,093 wrong; 40 runs) | stable |
| 5 | given | 1 (actual 1.00) | 5 | 98 | W0 | R = 1 | 41.85% [39.16%, 44.45%] | 1.73% | 1,510 (632 right, 878 wrong; 40 runs) | stable |
| 10 | given | 1 (actual 1.00) | 5 | 97 | W0 | R = 1 | 88.54% [85.50%, 91.38%] | 3.03% | 707 (626 right, 81 wrong; 40 runs) | stable |
| 20 | given | 1 (actual 1.00) | 5 | 96 | W0 | R = 1 | 100.00% [100.00%, 100.00%] | 9.45% | 307 (307 right, 0 wrong; 40 runs) | unstable |
| 3 | given | 1 (actual 1.00) | 10 | 195 | W0 | R = 1 | 18.33% [16.67%, 20.00%] | 1.39% | 2,521 (462 right, 2,059 wrong; 40 runs) | stable |
| 5 | given | 1 (actual 1.00) | 10 | 194 | W0 | R = 1 | 42.57% [39.08%, 45.88%] | 1.74% | 1,440 (613 right, 827 wrong; 40 runs) | stable |
| 10 | given | 1 (actual 1.00) | 10 | 192 | W0 | R = 1 | 87.34% [84.53%, 89.95%] | 3.05% | 640 (559 right, 81 wrong; 40 runs) | stable |
| 20 | given | 1 (actual 1.00) | 10 | 185 | W0 | R = 1 | 100.00% [100.00%, 100.00%] | 9.44% | 240 (240 right, 0 wrong; 40 runs) | unstable |
| 3 | given | 0.8 (actual 0.67) | 1 | 20 | W0 | R = 1 | 4.80% [4.13%, 5.49%] | 1.20% | 2,645 (127 right, 2,518 wrong; 40 runs) | stable |
| 5 | given | 0.8 (actual 0.80) | 1 | 19 | W0 | R = 1 | 10.41% [8.49%, 12.25%] | 1.37% | 1,576 (164 right, 1,412 wrong; 40 runs) | stable |
| 10 | given | 0.8 (actual 0.80) | 1 | 19 | W0 | R = 1 | 25.96% [22.54%, 29.11%] | 1.81% | 778 (202 right, 576 wrong; 40 runs) | stable |
| 20 | given | 0.8 (actual 0.80) | 1 | 20 | W0 | R = 1 | 47.35% [43.31%, 51.81%] | 2.87% | 378 (179 right, 199 wrong; 40 runs) | stable |
| 3 | given | 0.8 (actual 0.67) | 5 | 98 | W0 | R = 1 | 7.20% [6.14%, 8.24%] | 1.23% | 2,596 (187 right, 2,409 wrong; 40 runs) | stable |
| 5 | given | 0.8 (actual 0.80) | 5 | 98 | W0 | R = 1 | 19.67% [17.65%, 21.83%] | 1.54% | 1,510 (297 right, 1,213 wrong; 40 runs) | stable |
| 10 | given | 0.8 (actual 0.80) | 5 | 97 | W0 | R = 1 | 46.53% [42.77%, 50.22%] | 2.43% | 707 (329 right, 378 wrong; 40 runs) | stable |
| 20 | given | 0.8 (actual 0.80) | 5 | 96 | W0 | R = 1 | 76.55% [69.84%, 82.64%] | 5.75% | 307 (235 right, 72 wrong; 40 runs) | stable |
| 3 | given | 0.5 (actual 0.33) | 1 | 20 | W0 | R = 1 | 2.84% [2.19%, 3.55%] | 1.09% | 2,645 (75 right, 2,570 wrong; 40 runs) | stable |
| 5 | given | 0.5 (actual 0.60) | 1 | 19 | W0 | R = 1 | 6.79% [5.11%, 8.52%] | 1.27% | 1,576 (107 right, 1,469 wrong; 40 runs) | stable |
| 10 | given | 0.5 (actual 0.50) | 1 | 19 | W0 | R = 1 | 9.77% [7.62%, 11.87%] | 1.47% | 778 (76 right, 702 wrong; 40 runs) | stable |
| 20 | given | 0.5 (actual 0.50) | 1 | 20 | W0 | R = 1 | 14.02% [10.37%, 18.09%] | 2.00% | 378 (53 right, 325 wrong; 40 runs) | stable |
| 3 | given | 0.5 (actual 0.33) | 5 | 98 | W0 | R = 1 | 2.27% [1.77%, 2.79%] | 1.08% | 2,596 (59 right, 2,537 wrong; 40 runs) | stable |
| 5 | given | 0.5 (actual 0.60) | 5 | 98 | W0 | R = 1 | 9.01% [7.21%, 10.67%] | 1.33% | 1,510 (136 right, 1,374 wrong; 40 runs) | stable |
| 10 | given | 0.5 (actual 0.50) | 5 | 97 | W0 | R = 1 | 12.59% [9.30%, 15.81%] | 1.64% | 707 (89 right, 618 wrong; 40 runs) | stable |
| 20 | given | 0.5 (actual 0.50) | 5 | 96 | W0 | R = 1 | 25.73% [19.81%, 31.58%] | 2.83% | 307 (79 right, 228 wrong; 40 runs) | stable |
| 5 | given | 1 (actual 1.00) | 1 | 19 | W0 | R = 100 | 7.25% [6.93%, 7.55%] | 0.72% | 22,919 (1,662 right, 21,257 wrong; 40 runs) | stable |
| 5 | given | 0.8 (actual 0.80) | 1 | 19 | W0 | R = 100 | 5.54% [5.26%, 5.83%] | 0.68% | 22,919 (1,270 right, 21,649 wrong; 40 runs) | stable |
| 5 | given | 1 (actual 1.00) | 5 | 97 | W0 | R = 100 | 31.19% [30.28%, 32.08%] | 0.89% | 18,623 (5,809 right, 12,814 wrong; 40 runs) | stable |
| 5 | given | 0.8 (actual 0.80) | 5 | 97 | W0 | R = 100 | 13.48% [12.93%, 14.05%] | 0.78% | 18,623 (2,510 right, 16,113 wrong; 40 runs) | stable |
