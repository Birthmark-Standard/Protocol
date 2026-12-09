DRY RUN on model seeds. These are not results of E2.

# Experiment E2

## K = 1: the naive observer, no grouping given

Rate: the named address belongs to the device's addresses (address level). Strict: it is the address of the record's own capture. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by addr_share.

| Setting | Cell | Rate | Chance | Strict | User level | Decisions | Stability |
|---|---|---|---|---|---|---|---|
| addr_share 1, addr_pool 1 | R = 1 | 4.46% [3.97%, 4.95%] | 1.11% | 4.46% [3.99%, 4.97%] | - | 7,965 (355 right, 7,610 wrong; 40 runs) | stable |
| addr_share 1, addr_pool 1 | R = 100 | 2.41% [2.16%, 2.66%] | 0.55% | 2.41% [2.16%, 2.64%] | - | 24,434 (590 right, 23,844 wrong; 40 runs) | stable |
| addr_pool 2, per_record, decoys matched | R = 1 | 4.33% [3.67%, 5.10%] | 1.22% | 3.93% [3.30%, 4.61%] | - | 7,965 (345 right, 7,620 wrong; 40 runs) | stable |
| addr_pool 2, per_record, decoys matched | R = 100 | 2.20% [1.95%, 2.44%] | 0.61% | 1.98% [1.75%, 2.22%] | - | 24,434 (538 right, 23,896 wrong; 40 runs) | stable |
| addr_pool 2, per_record, decoys unmatched | R = 1 | 1.02% [0.76%, 1.30%] | 1.84% | 0.93% [0.66%, 1.19%] | - | 7,965 (81 right, 7,884 wrong; 40 runs) | stable |
| addr_pool 3, per_record, decoys matched | R = 1 | 4.02% [3.38%, 4.64%] | 1.28% | 3.31% [2.75%, 3.88%] | - | 7,965 (320 right, 7,645 wrong; 40 runs) | stable |
| addr_pool 3, per_record, decoys unmatched | R = 1 | 0.60% [0.36%, 0.85%] | 2.24% | 0.51% [0.29%, 0.73%] | - | 7,965 (48 right, 7,917 wrong; 40 runs) | unstable |
| addr_share 20, decoys matched | R = 1 | 24.81% [23.35%, 26.25%] | 17.02% | 24.81% [23.38%, 26.28%] | 1.24% | 7,965 (1,976 right, 5,989 wrong; 40 runs) | stable |
| addr_share 2, decoys matched | R = 1 | 6.05% [5.32%, 6.83%] | 1.99% | 6.05% [5.31%, 6.79%] | 3.03% | 7,965 (482 right, 7,483 wrong; 40 runs) | stable |
| addr_share 5, decoys matched | R = 1 | 9.96% [8.99%, 10.93%] | 4.79% | 9.96% [9.00%, 10.90%] | 1.99% | 7,965 (793 right, 7,172 wrong; 40 runs) | stable |
| addr_share 5, decoys matched | R = 100 | 5.07% [4.79%, 5.36%] | 2.39% | 5.07% [4.77%, 5.37%] | 1.01% | 24,434 (1,240 right, 23,194 wrong; 40 runs) | stable |
| addr_share 5 and addr_pool 2, decoys matched | R = 1 | 9.22% [8.28%, 10.15%] | 4.85% | 6.58% [5.87%, 7.29%] | 1.84% | 7,965 (734 right, 7,231 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | 76.90% [75.65%, 78.14%] | 1.15% | 76.90% [75.60%, 78.21%] | 15.38% | 7,965 (6,125 right, 1,840 wrong; 40 runs) | stable |
| addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 4.29% [3.72%, 4.86%] | 1.17% | 4.27% [3.75%, 4.84%] | - | 7,965 (342 right, 7,623 wrong; 40 runs) | stable |


## K > 1: the naive K-record attacker

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. Rate: address level. Strict: the named address is the one the group's records used most. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by addr_share.

| K | Grouping | Purity | Stride | Setting | Cell | Rate | Chance | Strict | User level | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 4.93% [4.41%, 5.49%] | 1.18% | 4.93% [4.38%, 5.48%] | - | 3,972 (196 right, 3,776 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 6.77% [5.96%, 7.56%] | 1.26% | 6.77% [5.91%, 7.64%] | - | 2,645 (179 right, 2,466 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 12.06% [10.78%, 13.39%] | 1.43% | 12.06% [10.77%, 13.29%] | - | 1,576 (190 right, 1,386 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 53.98% [50.91%, 56.96%] | 1.97% | 53.98% [50.59%, 56.96%] | - | 778 (420 right, 358 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 97.35% [95.73%, 98.92%] | 3.77% | 97.35% [95.69%, 98.92%] | - | 378 (368 right, 10 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 100 | 7.79% [6.76%, 8.95%] | 0.70% | 7.79% [6.72%, 8.97%] | - | 3,246 (253 right, 2,993 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 5.31% [4.42%, 6.22%] | 1.29% | 4.76% [3.97%, 5.61%] | - | 3,972 (211 right, 3,761 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 6.73% [5.77%, 7.66%] | 1.37% | 6.58% [5.58%, 7.56%] | - | 2,645 (178 right, 2,467 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 11.36% [9.75%, 13.07%] | 1.58% | 10.98% [9.27%, 12.63%] | - | 1,576 (179 right, 1,397 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 17.87% [14.69%, 21.20%] | 2.29% | 17.48% [14.30%, 20.51%] | - | 778 (139 right, 639 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 36.77% [32.37%, 41.21%] | 4.17% | 34.39% [30.33%, 38.58%] | - | 378 (139 right, 239 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 100 | 6.96% [6.05%, 7.87%] | 0.83% | 6.87% [6.01%, 7.76%] | - | 3,246 (226 right, 3,020 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.86% [0.58%, 1.16%] | 1.75% | 0.70% [0.45%, 0.98%] | - | 3,972 (34 right, 3,938 wrong; 40 runs) | unstable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.02% [0.66%, 1.43%] | 1.65% | 0.95% [0.60%, 1.30%] | - | 2,645 (27 right, 2,618 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.40% [0.83%, 2.04%] | 1.49% | 1.40% [0.79%, 2.02%] | - | 1,576 (22 right, 1,554 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.03% [0.39%, 1.69%] | 1.18% | 1.03% [0.39%, 1.68%] | - | 778 (8 right, 770 wrong; 40 runs) | unstable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.73% | 0.00% [0.00%, 0.00%] | - | 378 (0 right, 378 wrong; 40 runs) | unstable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 4.61% [3.91%, 5.38%] | 1.34% | 3.73% [3.06%, 4.41%] | - | 3,972 (183 right, 3,789 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 7.07% [6.06%, 8.13%] | 1.44% | 6.69% [5.72%, 7.66%] | - | 2,645 (187 right, 2,458 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 9.52% [7.55%, 11.55%] | 1.66% | 9.14% [7.36%, 10.95%] | - | 1,576 (150 right, 1,426 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 12.72% [10.45%, 15.45%] | 2.27% | 12.47% [9.92%, 15.15%] | - | 778 (99 right, 679 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 25.40% [21.33%, 29.64%] | 3.15% | 24.34% [20.27%, 28.76%] | - | 378 (96 right, 282 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.43% [0.23%, 0.62%] | 2.00% | 0.40% [0.23%, 0.60%] | - | 3,972 (17 right, 3,955 wrong; 40 runs) | unstable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.64% [0.38%, 0.95%] | 1.76% | 0.60% [0.31%, 0.92%] | - | 2,645 (17 right, 2,628 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.38% [0.06%, 0.75%] | 1.32% | 0.38% [0.06%, 0.75%] | - | 1,576 (6 right, 1,570 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.26% [0.00%, 0.64%] | 0.68% | 0.26% [0.00%, 0.64%] | - | 778 (2 right, 776 wrong; 40 runs) | unstable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.20% | 0.00% [0.00%, 0.00%] | - | 378 (0 right, 378 wrong; 40 runs) | unstable |
| 2 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 25.58% [23.85%, 27.37%] | 17.20% | 25.58% [23.85%, 27.37%] | 1.28% | 3,972 (1,016 right, 2,956 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 27.03% [25.15%, 28.92%] | 17.37% | 27.03% [25.03%, 28.98%] | 1.35% | 2,645 (715 right, 1,930 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 28.87% [26.42%, 31.27%] | 17.69% | 28.87% [26.45%, 31.25%] | 1.44% | 1,576 (455 right, 1,121 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 35.22% [31.43%, 39.28%] | 18.24% | 35.22% [31.37%, 39.11%] | 1.76% | 778 (274 right, 504 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 41.80% [36.85%, 46.77%] | 19.07% | 41.80% [37.01%, 46.81%] | 2.09% | 378 (158 right, 220 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 6.39% [5.57%, 7.23%] | 2.00% | 6.39% [5.49%, 7.26%] | 3.20% | 3,972 (254 right, 3,718 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 8.24% [7.13%, 9.26%] | 2.02% | 8.24% [7.18%, 9.29%] | 4.12% | 2,645 (218 right, 2,427 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 12.25% [10.73%, 13.75%] | 2.06% | 12.25% [10.67%, 13.78%] | 6.12% | 1,576 (193 right, 1,383 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 27.12% [23.94%, 30.24%] | 2.14% | 27.12% [23.69%, 30.44%] | 13.56% | 778 (211 right, 567 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 65.08% [60.53%, 69.36%] | 2.32% | 65.08% [60.43%, 69.55%] | 32.54% | 378 (246 right, 132 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 11.53% [10.54%, 12.45%] | 4.80% | 11.53% [10.56%, 12.48%] | 2.31% | 3,972 (458 right, 3,514 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 12.55% [11.28%, 13.85%] | 4.81% | 12.55% [11.17%, 13.82%] | 2.51% | 2,645 (332 right, 2,313 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 16.81% [14.67%, 18.72%] | 4.83% | 16.81% [14.70%, 18.77%] | 3.36% | 1,576 (265 right, 1,311 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 22.88% [20.15%, 25.55%] | 4.88% | 22.88% [19.97%, 25.54%] | 4.58% | 778 (178 right, 600 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 37.83% [33.25%, 42.28%] | 4.94% | 37.83% [33.16%, 42.27%] | 7.57% | 378 (143 right, 235 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 100 | 8.69% [7.91%, 9.56%] | 2.39% | 8.69% [7.86%, 9.64%] | 1.74% | 3,246 (282 right, 2,964 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 9.92% [8.86%, 10.96%] | 4.88% | 6.62% [5.86%, 7.45%] | 1.98% | 3,972 (394 right, 3,578 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 12.10% [10.82%, 13.51%] | 4.91% | 9.04% [7.82%, 10.30%] | 2.42% | 2,645 (320 right, 2,325 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 14.53% [12.74%, 16.38%] | 4.96% | 11.61% [9.82%, 13.56%] | 2.91% | 1,576 (229 right, 1,347 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 20.05% [17.41%, 22.86%] | 5.05% | 16.20% [13.72%, 18.60%] | 4.01% | 778 (156 right, 622 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 29.37% [25.07%, 33.60%] | 5.16% | 21.16% [17.11%, 25.40%] | 5.87% | 378 (111 right, 267 wrong; 40 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 90.71% [89.78%, 91.69%] | 1.23% | 90.71% [89.76%, 91.68%] | 18.14% | 3,972 (3,603 right, 369 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 97.32% [96.62%, 97.95%] | 1.31% | 97.32% [96.65%, 97.92%] | 19.46% | 2,645 (2,574 right, 71 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 99.81% [99.61%, 100.00%] | 1.49% | 99.81% [99.56%, 100.00%] | 19.96% | 1,576 (1,573 right, 3 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 100.00% [100.00%, 100.00%] | 2.06% | 100.00% [100.00%, 100.00%] | 20.00% | 778 (778 right, 0 wrong; 40 runs) | unstable |
| 20 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 100.00% [100.00%, 100.00%] | 3.94% | 100.00% [100.00%, 100.00%] | 20.00% | 378 (378 right, 0 wrong; 40 runs) | unstable |
| 2 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 5.34% [4.63%, 6.15%] | 1.24% | 5.29% [4.52%, 6.01%] | - | 3,972 (212 right, 3,760 wrong; 40 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 7.60% [6.69%, 8.50%] | 1.33% | 7.60% [6.68%, 8.52%] | - | 2,645 (201 right, 2,444 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 15.48% [13.98%, 16.94%] | 1.54% | 15.48% [13.96%, 16.90%] | - | 1,576 (244 right, 1,332 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 35.35% [32.44%, 38.33%] | 2.19% | 35.35% [32.43%, 38.28%] | - | 778 (275 right, 503 wrong; 40 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 23.81% [20.16%, 27.60%] | 3.72% | 23.81% [20.21%, 27.25%] | - | 378 (90 right, 288 wrong; 40 runs) | stable |


## K > 1: the pair-aware attacker on the churn settings

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The pair-aware attacker names a pair of addresses. Both: both belong to the device. Either: at least one does. Each has its own chance. Naive: the naive K-record attacker on the same groups.

| K | Grouping | Purity | Stride | Setting | Cell | Both | Chance, both | Either | Chance, either | Naive | Decisions | Stability (both, either) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.05% [0.00%, 0.13%] | 0.01% | 9.11% [8.07%, 10.22%] | 2.58% | 5.31% [4.42%, 6.22%] | 3,972 (211 right, 3,761 wrong; 40 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 8.88% [7.81%, 9.98%] | 2.73% | 6.73% [5.77%, 7.66%] | 2,645 (178 right, 2,467 wrong; 40 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.06% [0.00%, 0.19%] | 0.01% | 11.23% [9.68%, 12.88%] | 3.14% | 11.36% [9.75%, 13.07%] | 1,576 (179 right, 1,397 wrong; 40 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.77% [0.26%, 1.40%] | 0.02% | 23.52% [20.28%, 26.80%] | 4.56% | 17.87% [14.69%, 21.20%] | 778 (139 right, 639 wrong; 40 runs) | unstable, stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 9.26% [5.82%, 12.67%] | 0.10% | 51.59% [46.01%, 57.33%] | 7.71% | 36.77% [32.37%, 41.21%] | 378 (139 right, 239 wrong; 40 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 100 | 0.00% [0.00%, 0.00%] | 0.00% | 7.49% [6.51%, 8.39%] | 1.67% | 6.96% [6.05%, 7.87%] | 3,246 (226 right, 3,020 wrong; 40 runs) | unstable, stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 2.14% [1.68%, 2.64%] | 3.48% | 0.86% [0.58%, 1.16%] | 3,972 (34 right, 3,938 wrong; 40 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 1.93% [1.47%, 2.42%] | 3.29% | 1.02% [0.66%, 1.43%] | 2,645 (27 right, 2,618 wrong; 40 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 2.03% [1.40%, 2.66%] | 2.97% | 1.40% [0.83%, 2.04%] | 1,576 (22 right, 1,554 wrong; 40 runs) | unstable, unstable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 1.03% [0.39%, 1.80%] | 2.36% | 1.03% [0.39%, 1.69%] | 778 (8 right, 770 wrong; 40 runs) | unstable, unstable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 1.06% [0.26%, 2.14%] | 1.46% | 0.00% [0.00%, 0.00%] | 378 (0 right, 378 wrong; 40 runs) | unstable, unstable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.13% [0.02%, 0.25%] | 0.01% | 8.43% [7.42%, 9.46%] | 2.68% | 4.61% [3.91%, 5.38%] | 3,972 (183 right, 3,789 wrong; 40 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.08% [0.00%, 0.23%] | 0.01% | 8.88% [7.70%, 10.13%] | 2.86% | 7.07% [6.06%, 8.13%] | 2,645 (187 right, 2,458 wrong; 40 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.06% [0.00%, 0.19%] | 0.01% | 10.98% [9.40%, 12.64%] | 3.30% | 9.52% [7.55%, 11.55%] | 1,576 (150 right, 1,426 wrong; 40 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.64% [0.13%, 1.26%] | 0.02% | 22.49% [19.04%, 25.96%] | 4.52% | 12.72% [10.45%, 15.45%] | 778 (99 right, 679 wrong; 40 runs) | unstable, stable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 6.35% [3.95%, 9.21%] | 0.00% | 42.06% [36.83%, 47.33%] | 3.13% | 25.40% [21.33%, 29.64%] | 378 (96 right, 282 wrong; 40 runs) | unstable, stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.03% | 1.11% [0.74%, 1.53%] | 3.98% | 0.43% [0.23%, 0.62%] | 3,972 (17 right, 3,955 wrong; 40 runs) | unstable, unstable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.02% | 0.98% [0.60%, 1.38%] | 3.50% | 0.64% [0.38%, 0.95%] | 2,645 (17 right, 2,628 wrong; 40 runs) | unstable, unstable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 0.95% [0.52%, 1.40%] | 2.64% | 0.38% [0.06%, 0.75%] | 1,576 (6 right, 1,570 wrong; 40 runs) | unstable, unstable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 0.26% [0.00%, 0.64%] | 1.35% | 0.26% [0.00%, 0.64%] | 778 (2 right, 776 wrong; 40 runs) | unstable, unstable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 0.00% [0.00%, 0.00%] | 0.40% | 0.00% [0.00%, 0.00%] | 378 (0 right, 378 wrong; 40 runs) | unstable, unstable |
| 2 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.25% [0.10%, 0.44%] | 0.12% | 18.25% [16.88%, 19.81%] | 9.64% | 9.92% [8.86%, 10.96%] | 3,972 (394 right, 3,578 wrong; 40 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.30% [0.11%, 0.53%] | 0.12% | 17.13% [15.82%, 18.52%] | 9.70% | 12.10% [10.82%, 13.51%] | 2,645 (320 right, 2,325 wrong; 40 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.57% [0.19%, 1.02%] | 0.13% | 19.86% [17.87%, 21.93%] | 9.79% | 14.53% [12.74%, 16.38%] | 1,576 (229 right, 1,347 wrong; 40 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.64% [0.13%, 1.17%] | 0.13% | 24.94% [22.11%, 27.64%] | 9.97% | 20.05% [17.41%, 22.86%] | 778 (156 right, 622 wrong; 40 runs) | unstable, stable |
| 20 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 3.17% [1.58%, 4.86%] | 0.14% | 35.71% [30.85%, 40.58%] | 10.18% | 29.37% [25.07%, 33.60%] | 378 (111 right, 267 wrong; 40 runs) | unstable, stable |
| 2 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 9.52% [8.44%, 10.47%] | 2.48% | 5.34% [4.63%, 6.15%] | 3,972 (212 right, 3,760 wrong; 40 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 10.21% [9.12%, 11.40%] | 2.65% | 7.60% [6.69%, 8.50%] | 2,645 (201 right, 2,444 wrong; 40 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 12.18% [10.59%, 13.89%] | 3.07% | 15.48% [13.98%, 16.94%] | 1,576 (244 right, 1,332 wrong; 40 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 24.55% [20.84%, 28.22%] | 4.38% | 35.35% [32.44%, 38.33%] | 778 (275 right, 503 wrong; 40 runs) | unstable, stable |
| 20 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 33.60% [28.65%, 38.40%] | 6.90% | 23.81% [20.16%, 27.60%] | 378 (90 right, 288 wrong; 40 runs) | unstable, stable |


## K = 1: the volume-only attacker, no grouping given

The volume-only attacker scores each candidate address of a record (the naive observer's) by its first-hop packet count in the naive observer's windows, with no timing likelihood; for K > 1 it sums the counts over the group's records. Rate: address level. Lead over naive: the volume-only rate minus the naive rate on the same records and groups, in points.

| Setting | Cell | Rate | Chance | Strict | Naive | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|
| addr_share 1, addr_pool 1 | R = 1 | 3.39% [2.64%, 4.17%] | 1.11% | 3.39% [2.69%, 4.19%] | 4.46% | -1.07 [-1.79, -0.34] | 7,965 (270 right, 7,695 wrong; 40 runs) | stable |
| addr_share 5, decoys matched | R = 1 | 8.91% [7.82%, 10.00%] | 4.79% | 8.91% [7.89%, 10.00%] | 9.96% | -1.04 [-1.89, -0.09] | 7,965 (710 right, 7,255 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | 93.63% [92.93%, 94.35%] | 1.15% | 93.63% [92.92%, 94.34%] | 76.90% | +16.74 [+15.75, +17.77] | 7,965 (7,458 right, 507 wrong; 40 runs) | stable |


## K > 1: the volume-only attacker

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The volume-only attacker scores each candidate address of a record (the naive observer's) by its first-hop packet count in the naive observer's windows, with no timing likelihood; for K > 1 it sums the counts over the group's records. Rate: address level. Lead over naive: the volume-only rate minus the naive rate on the same records and groups, in points.

| K | Grouping | Purity | Stride | Setting | Cell | Rate | Chance | Strict | Naive | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 3.93% [3.14%, 4.75%] | 1.43% | 3.93% [3.11%, 4.81%] | 12.06% | -8.12 [-9.40, -6.74] | 1,576 (62 right, 1,514 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 7.84% [5.88%, 10.17%] | 1.97% | 7.84% [5.79%, 10.10%] | 53.98% | -46.14 [-49.54, -42.93] | 778 (61 right, 717 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 10.98% [9.40%, 12.61%] | 4.83% | 10.98% [9.41%, 12.63%] | 16.81% | -5.84 [-7.61, -4.20] | 1,576 (173 right, 1,403 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 11.95% [9.95%, 14.04%] | 4.88% | 11.95% [9.92%, 14.04%] | 22.88% | -10.93 [-13.76, -8.44] | 778 (93 right, 685 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 100.00% [100.00%, 100.00%] | 1.49% | 100.00% [100.00%, 100.00%] | 99.81% | +0.19 [+0.00, +0.44] | 1,576 (1,576 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 100.00% [100.00%, 100.00%] | 2.06% | 100.00% [100.00%, 100.00%] | 100.00% | +0.00 [+0.00, +0.00] | 778 (778 right, 0 wrong; 40 runs) | unstable |


## Regression guard

The control cell (every option at its default) against the reference values of the K-record attacker at R = 1: K = 1 4.67% [4.21%, 5.18%], K = 5 13.05% [11.92%, 14.21%], K = 10 51.44% [49.54%, 53.42%]. The guard holds when the two intervals overlap.

| K | Reference | Control | Intervals overlap |
|---|---|---|---|
| 1 | 4.67% [4.21%, 5.18%] | 4.46% [3.97%, 4.95%] | yes |
| 5 | 13.05% [11.92%, 14.21%] | 12.06% [10.78%, 13.39%] | yes |
| 10 | 51.44% [49.54%, 53.42%] | 53.98% [50.91%, 56.96%] | yes |
