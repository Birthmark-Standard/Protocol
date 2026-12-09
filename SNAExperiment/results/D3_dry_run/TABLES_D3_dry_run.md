DRY RUN on model seeds. These are not results of D3.

# Experiment D3

## K = 1: the naive observer, no grouping given

| Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|
| W0 | R = 1 | 5.17% [4.36%, 5.91%] | 1.12% | 7,975 (412 right, 7,563 wrong; 40 runs) | stable |
| W0 | R = 100 | 2.47% [2.35%, 2.59%] | 0.55% | 122,822 (3,032 right, 119,790 wrong; 40 runs) | stable |


## K > 1: the naive K-record attacker by stride and purity

Every K > 1 rate is given a grouping: the attacker is told that the K records come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. Spacing: the mean time between successive records of a group. A share 1 - purity of each group's records is replaced by records of other identities from the same window.

| K | Grouping | Purity | Stride | Spacing (min) | Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | given | 1 (realized 1.00) | 1 | 19 | W0 | R = 1 | 7.11% [6.10%, 8.07%] | 1.27% | 2,646 (188 right, 2,458 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 1 | 19 | W0 | R = 1 | 13.74% [12.31%, 15.20%] | 1.46% | 1,579 (217 right, 1,362 wrong; 40 runs) | stable |
| 10 | given | 1 (realized 1.00) | 1 | 19 | W0 | R = 1 | 53.96% [50.78%, 57.03%] | 2.05% | 782 (422 right, 360 wrong; 40 runs) | stable |
| 20 | given | 1 (realized 1.00) | 1 | 19 | W0 | R = 1 | 95.26% [92.89%, 97.40%] | 4.06% | 380 (362 right, 18 wrong; 40 runs) | unstable |
| 3 | given | 1 (realized 1.00) | 2 | 39 | W0 | R = 1 | 12.04% [10.65%, 13.42%] | 1.35% | 2,633 (317 right, 2,316 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 2 | 38 | W0 | R = 1 | 33.27% [30.73%, 35.90%] | 1.65% | 1,566 (521 right, 1,045 wrong; 40 runs) | stable |
| 10 | given | 1 (realized 1.00) | 2 | 39 | W0 | R = 1 | 81.87% [78.60%, 84.94%] | 2.68% | 761 (623 right, 138 wrong; 40 runs) | stable |
| 20 | given | 1 (realized 1.00) | 2 | 39 | W0 | R = 1 | 99.72% [99.15%, 100.00%] | 7.14% | 359 (358 right, 1 wrong; 40 runs) | unstable |
| 3 | given | 1 (realized 1.00) | 5 | 96 | W0 | R = 1 | 19.34% [17.42%, 21.32%] | 1.41% | 2,590 (501 right, 2,089 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 5 | 97 | W0 | R = 1 | 42.28% [39.32%, 45.33%] | 1.79% | 1,516 (641 right, 875 wrong; 40 runs) | stable |
| 10 | given | 1 (realized 1.00) | 5 | 96 | W0 | R = 1 | 90.65% [88.46%, 92.77%] | 3.23% | 706 (640 right, 66 wrong; 40 runs) | stable |
| 20 | given | 1 (realized 1.00) | 5 | 95 | W0 | R = 1 | 100.00% [100.00%, 100.00%] | 10.76% | 306 (306 right, 0 wrong; 40 runs) | unstable |
| 3 | given | 1 (realized 1.00) | 10 | 194 | W0 | R = 1 | 19.20% [17.48%, 20.98%] | 1.42% | 2,516 (483 right, 2,033 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 10 | 193 | W0 | R = 1 | 43.43% [40.58%, 46.24%] | 1.80% | 1,439 (625 right, 814 wrong; 40 runs) | stable |
| 10 | given | 1 (realized 1.00) | 10 | 191 | W0 | R = 1 | 91.24% [89.16%, 93.35%] | 3.26% | 639 (583 right, 56 wrong; 40 runs) | stable |
| 20 | given | 1 (realized 1.00) | 10 | 186 | W0 | R = 1 | 100.00% [100.00%, 100.00%] | 10.56% | 239 (239 right, 0 wrong; 40 runs) | unstable |
| 3 | given | 0.8 (realized 0.67) | 1 | 19 | W0 | R = 1 | 5.52% [4.59%, 6.51%] | 1.20% | 2,646 (146 right, 2,500 wrong; 40 runs) | stable |
| 5 | given | 0.8 (realized 0.80) | 1 | 19 | W0 | R = 1 | 9.44% [7.84%, 10.85%] | 1.38% | 1,579 (149 right, 1,430 wrong; 40 runs) | stable |
| 10 | given | 0.8 (realized 0.80) | 1 | 19 | W0 | R = 1 | 27.49% [23.91%, 30.90%] | 1.84% | 782 (215 right, 567 wrong; 40 runs) | stable |
| 20 | given | 0.8 (realized 0.80) | 1 | 19 | W0 | R = 1 | 52.37% [46.74%, 57.51%] | 3.41% | 380 (199 right, 181 wrong; 40 runs) | stable |
| 3 | given | 0.8 (realized 0.67) | 5 | 96 | W0 | R = 1 | 7.30% [6.18%, 8.41%] | 1.27% | 2,590 (189 right, 2,401 wrong; 40 runs) | stable |
| 5 | given | 0.8 (realized 0.80) | 5 | 97 | W0 | R = 1 | 20.84% [18.45%, 23.26%] | 1.59% | 1,516 (316 right, 1,200 wrong; 40 runs) | stable |
| 10 | given | 0.8 (realized 0.80) | 5 | 96 | W0 | R = 1 | 43.63% [39.41%, 47.73%] | 2.47% | 706 (308 right, 398 wrong; 40 runs) | stable |
| 20 | given | 0.8 (realized 0.80) | 5 | 95 | W0 | R = 1 | 71.90% [66.33%, 77.10%] | 6.63% | 306 (220 right, 86 wrong; 40 runs) | stable |
| 3 | given | 0.5 (realized 0.33) | 1 | 19 | W0 | R = 1 | 2.80% [2.19%, 3.42%] | 1.11% | 2,646 (74 right, 2,572 wrong; 40 runs) | stable |
| 5 | given | 0.5 (realized 0.60) | 1 | 19 | W0 | R = 1 | 7.85% [6.38%, 9.51%] | 1.30% | 1,579 (124 right, 1,455 wrong; 40 runs) | stable |
| 10 | given | 0.5 (realized 0.50) | 1 | 19 | W0 | R = 1 | 10.87% [8.19%, 13.67%] | 1.63% | 782 (85 right, 697 wrong; 40 runs) | stable |
| 20 | given | 0.5 (realized 0.50) | 1 | 19 | W0 | R = 1 | 13.95% [10.16%, 18.18%] | 2.41% | 380 (53 right, 327 wrong; 40 runs) | stable |
| 3 | given | 0.5 (realized 0.33) | 5 | 96 | W0 | R = 1 | 2.55% [1.89%, 3.32%] | 1.13% | 2,590 (66 right, 2,524 wrong; 40 runs) | stable |
| 5 | given | 0.5 (realized 0.60) | 5 | 97 | W0 | R = 1 | 10.16% [8.53%, 11.79%] | 1.41% | 1,516 (154 right, 1,362 wrong; 40 runs) | stable |
| 10 | given | 0.5 (realized 0.50) | 5 | 96 | W0 | R = 1 | 12.04% [8.99%, 15.31%] | 1.78% | 706 (85 right, 621 wrong; 40 runs) | stable |
| 20 | given | 0.5 (realized 0.50) | 5 | 95 | W0 | R = 1 | 27.45% [21.83%, 33.00%] | 3.32% | 306 (84 right, 222 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 1 | 19 | W0 | R = 100 | 7.29% [6.98%, 7.62%] | 0.73% | 22,923 (1,672 right, 21,251 wrong; 40 runs) | stable |
| 5 | given | 0.8 (realized 0.80) | 1 | 19 | W0 | R = 100 | 5.34% [5.05%, 5.64%] | 0.69% | 22,923 (1,224 right, 21,699 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 5 | 97 | W0 | R = 100 | 30.77% [30.09%, 31.48%] | 0.91% | 18,756 (5,771 right, 12,985 wrong; 40 runs) | stable |
| 5 | given | 0.8 (realized 0.80) | 5 | 97 | W0 | R = 100 | 12.95% [12.53%, 13.41%] | 0.79% | 18,756 (2,428 right, 16,328 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 1 | 19 | C6: credential path, W0 | R = 1 | 13.74% [12.29%, 15.31%] | 1.46% | 1,579 (217 right, 1,362 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 5 | 97 | C6: credential path, W0 | R = 1 | 42.22% [39.27%, 45.21%] | 1.79% | 1,516 (640 right, 876 wrong; 40 runs) | stable |
| 10 | given | 1 (realized 1.00) | 1 | 19 | C6: credential path, W0 | R = 1 | 53.84% [50.59%, 57.07%] | 2.05% | 782 (421 right, 361 wrong; 40 runs) | stable |
| 10 | given | 1 (realized 1.00) | 5 | 96 | C6: credential path, W0 | R = 1 | 90.65% [88.42%, 92.66%] | 3.23% | 706 (640 right, 66 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 1 | 19 | C6: blind-issued one-time certificates, natural, W0 | R = 1 | 30.40% [27.98%, 32.76%] | 4.42% | 1,579 (480 right, 1,099 wrong; 40 runs) | stable |
| 5 | given | 1 (realized 1.00) | 5 | 97 | C6: blind-issued one-time certificates, natural, W0 | R = 1 | 53.89% [50.85%, 56.94%] | 7.41% | 1,516 (817 right, 699 wrong; 40 runs) | stable |
| 10 | given | 1 (realized 1.00) | 1 | 19 | C6: blind-issued one-time certificates, natural, W0 | R = 1 | 81.84% [79.08%, 84.51%] | 17.55% | 782 (640 right, 142 wrong; 40 runs) | stable |
| 10 | given | 1 (realized 1.00) | 5 | 96 | C6: blind-issued one-time certificates, natural, W0 | R = 1 | 95.75% [94.19%, 97.08%] | 46.43% | 706 (676 right, 30 wrong; 40 runs) | unstable |
