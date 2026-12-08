DRY RUN on model seeds. These are not results of D1.

# Experiment D1

## K = 1: the naive observer, no grouping given

The address-level rate counts a named address right when it belongs to the device's addresses. Strict: it is the address of the record's own capture. The user-level rate is the address-level rate divided by addr_share: it is calculated, not measured.

| Setting | Cell | Address level | Strict | Chance | User level (calculated) | Decisions | Stability |
|---|---|---|---|---|---|---|---|
| addr_share 1, addr_pool 1 | R = 1 | 5.17% [4.36%, 5.92%] | 5.17% [4.38%, 5.92%] | 1.12% | - | 7,975 (412 right, 7,563 wrong; 40 runs) | stable |
| addr_share 1, addr_pool 1 | R = 100 | 2.56% [2.30%, 2.82%] | 2.56% [2.29%, 2.83%] | 0.55% | - | 24,441 (625 right, 23,816 wrong; 40 runs) | stable |
| addr_pool 2, per_record, decoys matched | R = 1 | 4.65% [3.90%, 5.45%] | 4.06% [3.38%, 4.82%] | 1.24% | - | 7,975 (371 right, 7,604 wrong; 40 runs) | stable |
| addr_pool 2, per_record, decoys matched | R = 100 | 2.37% [2.15%, 2.60%] | 2.12% [1.93%, 2.32%] | 0.61% | - | 24,441 (579 right, 23,862 wrong; 40 runs) | stable |
| addr_pool 2, per_record, decoys unmatched | R = 1 | 1.44% [1.02%, 1.87%] | 1.27% [0.89%, 1.66%] | 1.84% | - | 7,975 (115 right, 7,860 wrong; 40 runs) | stable |
| addr_pool 3, per_record, decoys matched | R = 1 | 3.91% [3.32%, 4.56%] | 3.12% [2.63%, 3.66%] | 1.30% | - | 7,975 (312 right, 7,663 wrong; 40 runs) | stable |
| addr_pool 3, per_record, decoys unmatched | R = 1 | 0.70% [0.43%, 1.02%] | 0.58% [0.34%, 0.83%] | 2.25% | - | 7,975 (56 right, 7,919 wrong; 40 runs) | stable |
| addr_share 20, decoys matched | R = 1 | 26.22% [24.66%, 27.77%] | 26.22% [24.72%, 27.66%] | 17.04% | 1.31% | 7,975 (2,091 right, 5,884 wrong; 40 runs) | stable |
| addr_share 2, decoys matched | R = 1 | 6.37% [5.53%, 7.19%] | 6.37% [5.58%, 7.18%] | 1.99% | 3.18% | 7,975 (508 right, 7,467 wrong; 40 runs) | stable |
| addr_share 5, decoys matched | R = 1 | 10.68% [9.70%, 11.67%] | 10.68% [9.76%, 11.69%] | 4.79% | 2.14% | 7,975 (852 right, 7,123 wrong; 40 runs) | stable |
| addr_share 5, decoys matched | R = 100 | 5.38% [5.11%, 5.66%] | 5.38% [5.11%, 5.65%] | 2.39% | 1.08% | 24,441 (1,316 right, 23,125 wrong; 40 runs) | stable |
| addr_share 5 and addr_pool 2, decoys matched | R = 1 | 9.58% [8.61%, 10.52%] | 6.78% [6.07%, 7.56%] | 4.85% | 1.92% | 7,975 (764 right, 7,211 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | 76.83% [75.60%, 78.03%] | 76.83% [75.60%, 78.05%] | 1.16% | 15.37% | 7,975 (6,127 right, 1,848 wrong; 40 runs) | stable |
| addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 5.22% [4.49%, 5.92%] | 5.13% [4.43%, 5.86%] | 1.18% | - | 7,975 (416 right, 7,559 wrong; 40 runs) | stable |


## K > 1: the naive K-record attacker

Every K > 1 rate is given a grouping: the attacker is told that the K records come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. Strict: the named address is the one the group's records used most.

| K | Grouping | Purity | Stride | Setting | Cell | Address level | Strict | Chance | User level (calculated) | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 5.76% [4.89%, 6.64%] | 5.76% [4.87%, 6.63%] | 1.19% | - | 3,977 (229 right, 3,748 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 7.11% [6.11%, 8.13%] | 7.11% [6.11%, 8.05%] | 1.27% | - | 2,646 (188 right, 2,458 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 13.74% [12.22%, 15.22%] | 13.74% [12.17%, 15.26%] | 1.46% | - | 1,579 (217 right, 1,362 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 53.96% [50.90%, 57.07%] | 53.96% [50.82%, 56.96%] | 2.05% | - | 782 (422 right, 360 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 95.26% [92.93%, 97.35%] | 95.26% [92.93%, 97.38%] | 4.06% | - | 380 (362 right, 18 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 100 | 7.53% [6.68%, 8.44%] | 7.53% [6.67%, 8.43%] | 0.71% | - | 3,253 (245 right, 3,008 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 5.38% [4.58%, 6.14%] | 4.58% [3.86%, 5.33%] | 1.32% | - | 3,977 (214 right, 3,763 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 6.69% [5.70%, 7.65%] | 6.39% [5.47%, 7.38%] | 1.42% | - | 2,646 (177 right, 2,469 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 11.78% [10.10%, 13.42%] | 11.53% [9.83%, 13.22%] | 1.64% | - | 1,579 (186 right, 1,393 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 19.44% [16.75%, 22.26%] | 18.54% [15.82%, 21.41%] | 2.34% | - | 782 (152 right, 630 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 34.21% [29.50%, 38.95%] | 33.16% [28.76%, 37.80%] | 3.77% | - | 380 (130 right, 250 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 100 | 7.29% [6.34%, 8.22%] | 7.16% [6.31%, 8.03%] | 0.85% | - | 3,253 (237 right, 3,016 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.36% [0.93%, 1.82%] | 1.21% [0.80%, 1.68%] | 1.74% | - | 3,977 (54 right, 3,923 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.32% [0.84%, 1.83%] | 1.28% [0.84%, 1.79%] | 1.65% | - | 2,646 (35 right, 2,611 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.65% [1.10%, 2.22%] | 1.58% [1.03%, 2.15%] | 1.48% | - | 1,579 (26 right, 1,553 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.64% [0.13%, 1.17%] | 0.64% [0.13%, 1.18%] | 1.16% | - | 782 (5 right, 777 wrong; 40 runs) | unstable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.79% [0.00%, 1.82%] | 0.79% [0.00%, 1.81%] | 0.68% | - | 380 (3 right, 377 wrong; 40 runs) | unstable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 4.65% [3.98%, 5.37%] | 3.77% [3.25%, 4.30%] | 1.36% | - | 3,977 (185 right, 3,792 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 6.58% [5.69%, 7.59%] | 6.05% [5.13%, 7.04%] | 1.47% | - | 2,646 (174 right, 2,472 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 9.06% [7.60%, 10.57%] | 8.42% [7.13%, 9.82%] | 1.75% | - | 1,579 (143 right, 1,436 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 14.07% [11.76%, 16.40%] | 13.30% [11.14%, 15.38%] | 2.48% | - | 782 (110 right, 672 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 26.32% [22.83%, 29.37%] | 23.68% [20.42%, 27.06%] | 2.96% | - | 380 (100 right, 280 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.58% [0.32%, 0.87%] | 0.50% [0.25%, 0.78%] | 2.00% | - | 3,977 (23 right, 3,954 wrong; 40 runs) | unstable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.38% [0.15%, 0.64%] | 0.38% [0.15%, 0.65%] | 1.75% | - | 2,646 (10 right, 2,636 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.25% [0.06%, 0.51%] | 0.25% [0.06%, 0.51%] | 1.34% | - | 1,579 (4 right, 1,575 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.13% [0.00%, 0.39%] | 0.13% [0.00%, 0.39%] | 0.69% | - | 782 (1 right, 781 wrong; 40 runs) | unstable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.18% | - | 380 (0 right, 380 wrong; 40 runs) | unstable |
| 2 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 27.18% [25.49%, 28.88%] | 27.18% [25.56%, 28.79%] | 17.22% | 1.36% | 3,977 (1,081 right, 2,896 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 28.38% [26.52%, 30.32%] | 28.38% [26.56%, 30.28%] | 17.39% | 1.42% | 2,646 (751 right, 1,895 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 30.65% [28.23%, 33.29%] | 30.65% [28.22%, 33.17%] | 17.69% | 1.53% | 1,579 (484 right, 1,095 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 36.96% [33.08%, 40.69%] | 36.96% [33.12%, 40.90%] | 18.33% | 1.85% | 782 (289 right, 493 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 43.68% [38.05%, 49.35%] | 43.68% [38.26%, 49.22%] | 19.14% | 2.18% | 380 (166 right, 214 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 7.14% [6.09%, 8.12%] | 7.14% [6.17%, 8.19%] | 2.01% | 3.57% | 3,977 (284 right, 3,693 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 8.84% [7.72%, 9.93%] | 8.84% [7.73%, 10.01%] | 2.03% | 4.42% | 2,646 (234 right, 2,412 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 12.67% [10.96%, 14.43%] | 12.67% [10.94%, 14.51%] | 2.06% | 6.33% | 1,579 (200 right, 1,379 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 28.64% [26.26%, 31.43%] | 28.64% [26.09%, 31.25%] | 2.16% | 14.32% | 782 (224 right, 558 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 62.11% [56.96%, 66.93%] | 62.11% [57.03%, 67.02%] | 2.36% | 31.05% | 380 (236 right, 144 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 11.62% [10.60%, 12.70%] | 11.62% [10.57%, 12.76%] | 4.80% | 2.32% | 3,977 (462 right, 3,515 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 12.93% [11.56%, 14.38%] | 12.93% [11.57%, 14.35%] | 4.81% | 2.59% | 2,646 (342 right, 2,304 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 15.52% [13.61%, 17.44%] | 15.52% [13.65%, 17.32%] | 4.83% | 3.10% | 1,579 (245 right, 1,334 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 23.66% [20.71%, 26.84%] | 23.66% [20.64%, 26.73%] | 4.88% | 4.73% | 782 (185 right, 597 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 36.32% [32.09%, 40.79%] | 36.32% [31.93%, 40.53%] | 4.94% | 7.26% | 380 (138 right, 242 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 100 | 9.31% [8.39%, 10.23%] | 9.31% [8.40%, 10.21%] | 2.40% | 1.86% | 3,253 (303 right, 2,950 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 10.46% [9.43%, 11.49%] | 7.52% [6.49%, 8.59%] | 4.88% | 2.09% | 3,977 (416 right, 3,561 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 12.59% [11.20%, 13.94%] | 9.71% [8.65%, 10.74%] | 4.90% | 2.52% | 2,646 (333 right, 2,313 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 14.25% [12.48%, 15.93%] | 10.58% [9.08%, 12.08%] | 4.94% | 2.85% | 1,579 (225 right, 1,354 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 19.95% [17.16%, 22.77%] | 13.81% [11.13%, 16.77%] | 5.01% | 3.99% | 782 (156 right, 626 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 29.47% [25.84%, 33.16%] | 20.79% [17.49%, 24.10%] | 5.08% | 5.89% | 380 (112 right, 268 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 91.53% [90.37%, 92.54%] | 91.53% [90.38%, 92.53%] | 1.24% | 18.31% | 3,977 (3,640 right, 337 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 97.01% [96.33%, 97.70%] | 97.01% [96.30%, 97.67%] | 1.33% | 19.40% | 2,646 (2,567 right, 79 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 99.87% [99.68%, 100.00%] | 99.87% [99.68%, 100.00%] | 1.52% | 19.97% | 1,579 (1,577 right, 2 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 100.00% [100.00%, 100.00%] | 100.00% [100.00%, 100.00%] | 2.13% | 20.00% | 782 (782 right, 0 wrong; 40 runs) | unstable |
| 20 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 100.00% [100.00%, 100.00%] | 100.00% [100.00%, 100.00%] | 4.24% | 20.00% | 380 (380 right, 0 wrong; 40 runs) | unstable |
| 2 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 5.78% [4.91%, 6.68%] | 5.71% [4.85%, 6.60%] | 1.26% | - | 3,977 (230 right, 3,747 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 7.22% [6.43%, 8.00%] | 7.22% [6.43%, 7.98%] | 1.37% | - | 2,646 (191 right, 2,455 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 16.28% [14.94%, 17.57%] | 16.28% [14.88%, 17.51%] | 1.66% | - | 1,579 (257 right, 1,322 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 36.45% [32.64%, 40.13%] | 36.45% [32.73%, 40.08%] | 2.53% | - | 782 (285 right, 497 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 25.26% [20.41%, 30.05%] | 25.26% [20.48%, 30.29%] | 5.46% | - | 380 (96 right, 284 wrong; 40 runs) | stable |


## K > 1: the pair-aware attacker on the churn settings

Every K > 1 rate is given a grouping: the attacker is told that the K records come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The pair-aware attacker names a pair of addresses. Both: both belong to the device. Either: at least one does. Naive: the naive K-record attacker on the same groups.

| K | Grouping | Purity | Stride | Setting | Cell | Pair, both | Chance, both | Pair, either | Chance, either | Naive | Decisions |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.03% [0.00%, 0.08%] | 0.01% | 9.13% [8.03%, 10.26%] | 2.63% | 5.38% [4.58%, 6.14%] | 3,977 (214 right, 3,763 wrong; 40 runs) |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.08% [0.00%, 0.19%] | 0.01% | 9.75% [8.52%, 11.01%] | 2.83% | 6.69% [5.70%, 7.65%] | 2,646 (177 right, 2,469 wrong; 40 runs) |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.06% [0.00%, 0.19%] | 0.01% | 11.59% [9.94%, 13.33%] | 3.27% | 11.78% [10.10%, 13.42%] | 1,579 (186 right, 1,393 wrong; 40 runs) |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.26% [0.00%, 0.65%] | 0.01% | 25.70% [21.78%, 29.24%] | 4.67% | 19.44% [16.75%, 22.26%] | 782 (152 right, 630 wrong; 40 runs) |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 11.05% [7.89%, 14.17%] | 0.05% | 50.79% [45.38%, 55.91%] | 6.98% | 34.21% [29.50%, 38.95%] | 380 (130 right, 250 wrong; 40 runs) |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 100 | 0.06% [0.00%, 0.15%] | 0.00% | 7.81% [7.11%, 8.53%] | 1.69% | 7.29% [6.34%, 8.22%] | 3,253 (237 right, 3,016 wrong; 40 runs) |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 2.84% [2.20%, 3.53%] | 3.47% | 1.36% [0.93%, 1.82%] | 3,977 (54 right, 3,923 wrong; 40 runs) |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 2.57% [1.88%, 3.36%] | 3.28% | 1.32% [0.84%, 1.83%] | 2,646 (35 right, 2,611 wrong; 40 runs) |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 1.58% [1.02%, 2.21%] | 2.95% | 1.65% [1.10%, 2.22%] | 1,579 (26 right, 1,553 wrong; 40 runs) |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 1.28% [0.64%, 2.04%] | 2.31% | 0.64% [0.13%, 1.17%] | 782 (5 right, 777 wrong; 40 runs) |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 1.32% [0.27%, 2.42%] | 1.35% | 0.79% [0.00%, 1.82%] | 380 (3 right, 377 wrong; 40 runs) |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.05% [0.00%, 0.13%] | 0.01% | 7.57% [6.67%, 8.55%] | 2.72% | 4.65% [3.98%, 5.37%] | 3,977 (185 right, 3,792 wrong; 40 runs) |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.11% [0.00%, 0.23%] | 0.01% | 9.03% [7.82%, 10.15%] | 2.92% | 6.58% [5.69%, 7.59%] | 2,646 (174 right, 2,472 wrong; 40 runs) |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.13% [0.00%, 0.32%] | 0.02% | 10.89% [9.62%, 12.21%] | 3.48% | 9.06% [7.60%, 10.57%] | 1,579 (143 right, 1,436 wrong; 40 runs) |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.51% [0.00%, 1.16%] | 0.02% | 21.10% [18.16%, 24.14%] | 4.94% | 14.07% [11.76%, 16.40%] | 782 (110 right, 672 wrong; 40 runs) |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 5.79% [3.68%, 8.18%] | 0.03% | 39.47% [35.23%, 43.89%] | 2.73% | 26.32% [22.83%, 29.37%] | 380 (100 right, 280 wrong; 40 runs) |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.03% | 1.33% [0.90%, 1.77%] | 3.97% | 0.58% [0.32%, 0.87%] | 3,977 (23 right, 3,954 wrong; 40 runs) |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.02% | 1.25% [0.76%, 1.78%] | 3.48% | 0.38% [0.15%, 0.64%] | 2,646 (10 right, 2,636 wrong; 40 runs) |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 0.82% [0.38%, 1.34%] | 2.66% | 0.25% [0.06%, 0.51%] | 1,579 (4 right, 1,575 wrong; 40 runs) |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 0.38% [0.00%, 0.88%] | 1.37% | 0.13% [0.00%, 0.39%] | 782 (1 right, 781 wrong; 40 runs) |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 0.00% [0.00%, 0.00%] | 0.36% | 0.00% [0.00%, 0.00%] | 380 (0 right, 380 wrong; 40 runs) |
| 2 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.45% [0.22%, 0.71%] | 0.12% | 17.60% [16.31%, 18.96%] | 9.63% | 10.46% [9.43%, 11.49%] | 3,977 (416 right, 3,561 wrong; 40 runs) |
| 3 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.45% [0.22%, 0.75%] | 0.12% | 18.14% [16.56%, 19.72%] | 9.68% | 12.59% [11.20%, 13.94%] | 2,646 (333 right, 2,313 wrong; 40 runs) |
| 5 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.57% [0.25%, 1.00%] | 0.13% | 19.19% [17.10%, 21.32%] | 9.76% | 14.25% [12.48%, 15.93%] | 1,579 (225 right, 1,354 wrong; 40 runs) |
| 10 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 1.28% [0.54%, 2.13%] | 0.13% | 27.11% [24.02%, 30.19%] | 9.89% | 19.95% [17.16%, 22.77%] | 782 (156 right, 626 wrong; 40 runs) |
| 20 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 3.42% [1.61%, 5.47%] | 0.13% | 38.16% [33.24%, 43.20%] | 10.02% | 29.47% [25.84%, 33.16%] | 380 (112 right, 268 wrong; 40 runs) |
| 2 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 9.68% [8.63%, 10.75%] | 2.51% | 5.78% [4.91%, 6.68%] | 3,977 (230 right, 3,747 wrong; 40 runs) |
| 3 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 11.00% [9.87%, 12.17%] | 2.74% | 7.22% [6.43%, 8.00%] | 2,646 (191 right, 2,455 wrong; 40 runs) |
| 5 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 12.54% [11.42%, 13.70%] | 3.32% | 16.28% [14.94%, 17.57%] | 1,579 (257 right, 1,322 wrong; 40 runs) |
| 10 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 25.06% [22.50%, 27.69%] | 5.07% | 36.45% [32.64%, 40.13%] | 782 (285 right, 497 wrong; 40 runs) |
| 20 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 39.74% [34.56%, 44.77%] | 9.34% | 25.26% [20.41%, 30.05%] | 380 (96 right, 284 wrong; 40 runs) |


## The control against C4

C4's W0 rates at R = 1 (RESULTS_C4.md) against the control cell (addr_share 1, addr_pool 1).

| K | C4 | Control | C4 inside the control's interval |
|---|---|---|---|
| 1 | 4.67% [4.21%, 5.18%] | 5.17% [4.36%, 5.92%] | yes |
| 5 | 13.05% [11.92%, 14.21%] | 13.74% [12.22%, 15.22%] | yes |
| 10 | 51.44% [49.54%, 53.42%] | 53.96% [50.90%, 57.07%] | yes |
