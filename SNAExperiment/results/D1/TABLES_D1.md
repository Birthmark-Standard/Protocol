# Experiment D1

## K = 1: the naive observer, no grouping given

The address-level rate counts a named address right when it belongs to the device's addresses. Strict: it is the address of the record's own capture. The user-level rate is the address-level rate divided by addr_share: it is calculated, not measured.

| Setting | Cell | Address level | Strict | Chance | User level (calculated) | Decisions | Stability |
|---|---|---|---|---|---|---|---|
| addr_share 1, addr_pool 1 | R = 1 | 4.44% [4.22%, 4.66%] | 4.44% [4.22%, 4.66%] | 1.11% | - | 79,541 (3,531 right, 76,010 wrong; 400 runs) | stable |
| addr_share 1, addr_pool 1 | R = 100 | 2.53% [2.45%, 2.61%] | 2.53% [2.45%, 2.61%] | 0.55% | - | 247,023 (6,255 right, 240,768 wrong; 400 runs) | stable |
| addr_pool 2, per_record, decoys matched | R = 1 | 4.16% [3.95%, 4.38%] | 3.71% [3.53%, 3.89%] | 1.23% | - | 79,541 (3,312 right, 76,229 wrong; 400 runs) | stable |
| addr_pool 2, per_record, decoys matched | R = 100 | 2.25% [2.18%, 2.33%] | 2.02% [1.95%, 2.09%] | 0.61% | - | 247,023 (5,566 right, 241,457 wrong; 400 runs) | stable |
| addr_pool 2, per_record, decoys unmatched | R = 1 | 1.04% [0.93%, 1.14%] | 0.94% [0.85%, 1.04%] | 1.84% | - | 79,541 (825 right, 78,716 wrong; 400 runs) | stable |
| addr_pool 3, per_record, decoys matched | R = 1 | 3.71% [3.51%, 3.91%] | 3.11% [2.93%, 3.28%] | 1.29% | - | 79,541 (2,949 right, 76,592 wrong; 400 runs) | stable |
| addr_pool 3, per_record, decoys unmatched | R = 1 | 0.37% [0.31%, 0.44%] | 0.32% [0.27%, 0.38%] | 2.24% | - | 79,541 (296 right, 79,245 wrong; 400 runs) | stable |
| addr_share 20, decoys matched | R = 1 | 25.12% [24.64%, 25.59%] | 25.12% [24.63%, 25.61%] | 17.04% | 1.26% | 79,541 (19,984 right, 59,557 wrong; 400 runs) | stable |
| addr_share 2, decoys matched | R = 1 | 6.01% [5.76%, 6.26%] | 6.01% [5.77%, 6.25%] | 1.99% | 3.01% | 79,541 (4,782 right, 74,759 wrong; 400 runs) | stable |
| addr_share 5, decoys matched | R = 1 | 9.69% [9.40%, 9.98%] | 9.69% [9.39%, 9.99%] | 4.79% | 1.94% | 79,541 (7,706 right, 71,835 wrong; 400 runs) | stable |
| addr_share 5, decoys matched | R = 100 | 5.44% [5.34%, 5.55%] | 5.44% [5.34%, 5.54%] | 2.39% | 1.09% | 247,023 (13,439 right, 233,584 wrong; 400 runs) | stable |
| addr_share 5 and addr_pool 2, decoys matched | R = 1 | 9.10% [8.83%, 9.38%] | 6.77% [6.54%, 6.99%] | 4.84% | 1.82% | 79,541 (7,237 right, 72,304 wrong; 400 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | 76.76% [75.87%, 77.50%] | 76.76% [75.86%, 77.50%] | 1.16% | 15.35% | 79,541 (61,055 right, 18,486 wrong; 400 runs) | stable |
| addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 4.30% [4.09%, 4.52%] | 4.25% [4.04%, 4.47%] | 1.17% | - | 79,541 (3,424 right, 76,117 wrong; 400 runs) | stable |


## K > 1: the naive K-record attacker

Every K > 1 rate is given a grouping: the attacker is told that the K records come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. Strict: the named address is the one the group's records used most.

| K | Grouping | Purity | Stride | Setting | Cell | Address level | Strict | Chance | User level (calculated) | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 5.16% [4.90%, 5.42%] | 5.16% [4.92%, 5.42%] | 1.19% | - | 39,674 (2,049 right, 37,625 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 6.35% [6.03%, 6.65%] | 6.35% [6.03%, 6.66%] | 1.27% | - | 26,381 (1,674 right, 24,707 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 12.58% [12.02%, 13.14%] | 12.58% [11.99%, 13.13%] | 1.46% | - | 15,764 (1,983 right, 13,781 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 51.34% [50.19%, 52.51%] | 51.34% [50.22%, 52.48%] | 2.05% | - | 7,784 (3,996 right, 3,788 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 95.39% [94.74%, 96.04%] | 95.39% [94.72%, 96.05%] | 4.05% | - | 3,797 (3,622 right, 175 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 100 | 7.66% [7.37%, 7.95%] | 7.66% [7.37%, 7.95%] | 0.71% | - | 32,909 (2,520 right, 30,389 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 4.97% [4.73%, 5.21%] | 4.38% [4.16%, 4.59%] | 1.31% | - | 39,674 (1,972 right, 37,702 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 6.66% [6.37%, 6.95%] | 6.43% [6.14%, 6.70%] | 1.40% | - | 26,381 (1,758 right, 24,623 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 11.03% [10.52%, 11.56%] | 10.84% [10.33%, 11.36%] | 1.62% | - | 15,764 (1,739 right, 14,025 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 18.81% [17.94%, 19.61%] | 18.27% [17.45%, 19.11%] | 2.34% | - | 7,784 (1,464 right, 6,320 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 33.26% [31.71%, 34.85%] | 31.63% [30.15%, 33.07%] | 4.96% | - | 3,797 (1,263 right, 2,534 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 100 | 7.04% [6.75%, 7.35%] | 6.98% [6.69%, 7.27%] | 0.85% | - | 32,909 (2,317 right, 30,592 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.99% [0.88%, 1.11%] | 0.90% [0.80%, 1.01%] | 1.76% | - | 39,674 (392 right, 39,282 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.01% [0.89%, 1.13%] | 0.97% [0.85%, 1.09%] | 1.67% | - | 26,381 (267 right, 26,114 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.22% [1.06%, 1.40%] | 1.21% [1.04%, 1.37%] | 1.52% | - | 15,764 (193 right, 15,571 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.54% [1.27%, 1.82%] | 1.54% [1.27%, 1.82%] | 1.17% | - | 7,784 (120 right, 7,664 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.55% [1.19%, 1.92%] | 1.55% [1.18%, 1.92%] | 0.71% | - | 3,797 (59 right, 3,738 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 4.45% [4.23%, 4.68%] | 3.71% [3.51%, 3.90%] | 1.35% | - | 39,674 (1,767 right, 37,907 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 6.24% [5.92%, 6.54%] | 5.87% [5.58%, 6.17%] | 1.44% | - | 26,381 (1,645 right, 24,736 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 9.33% [8.87%, 9.79%] | 8.96% [8.53%, 9.39%] | 1.69% | - | 15,764 (1,471 right, 14,293 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 13.19% [12.36%, 14.00%] | 12.67% [11.91%, 13.47%] | 2.53% | - | 7,784 (1,027 right, 6,757 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 25.60% [24.18%, 27.02%] | 24.55% [23.20%, 25.87%] | 2.93% | - | 3,797 (972 right, 2,825 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.32% [0.26%, 0.38%] | 0.27% [0.22%, 0.32%] | 1.99% | - | 39,674 (127 right, 39,547 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.28% [0.22%, 0.35%] | 0.27% [0.20%, 0.33%] | 1.75% | - | 26,381 (75 right, 26,306 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.29% [0.21%, 0.38%] | 0.29% [0.22%, 0.37%] | 1.33% | - | 15,764 (46 right, 15,718 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.12% [0.05%, 0.19%] | 0.12% [0.05%, 0.19%] | 0.67% | - | 7,784 (9 right, 7,775 wrong; 400 runs) | unstable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% [0.00%, 0.00%] | 0.17% | - | 3,797 (0 right, 3,797 wrong; 400 runs) | unstable |
| 2 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 26.02% [25.50%, 26.56%] | 26.02% [25.49%, 26.60%] | 17.22% | 1.30% | 39,674 (10,325 right, 29,349 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 27.30% [26.69%, 27.92%] | 27.30% [26.68%, 27.91%] | 17.41% | 1.36% | 26,381 (7,201 right, 19,180 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 29.01% [28.23%, 29.78%] | 29.01% [28.18%, 29.78%] | 17.72% | 1.45% | 15,764 (4,573 right, 11,191 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 33.67% [32.59%, 34.74%] | 33.67% [32.51%, 34.81%] | 18.37% | 1.68% | 7,784 (2,621 right, 5,163 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 40.32% [38.75%, 41.80%] | 40.32% [38.70%, 41.96%] | 19.15% | 2.02% | 3,797 (1,531 right, 2,266 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 7.00% [6.71%, 7.31%] | 7.00% [6.72%, 7.30%] | 2.01% | 3.50% | 39,674 (2,779 right, 36,895 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 8.37% [7.98%, 8.77%] | 8.37% [7.99%, 8.76%] | 2.03% | 4.18% | 26,381 (2,208 right, 24,173 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 12.60% [12.06%, 13.13%] | 12.60% [12.06%, 13.11%] | 2.07% | 6.30% | 15,764 (1,987 right, 13,777 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 28.06% [26.90%, 29.13%] | 28.06% [26.99%, 29.17%] | 2.16% | 14.03% | 7,784 (2,184 right, 5,600 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 62.34% [60.53%, 64.05%] | 62.34% [60.65%, 64.13%] | 2.37% | 31.17% | 3,797 (2,367 right, 1,430 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 10.78% [10.43%, 11.13%] | 10.78% [10.45%, 11.15%] | 4.80% | 2.16% | 39,674 (4,278 right, 35,396 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 12.22% [11.81%, 12.63%] | 12.22% [11.77%, 12.65%] | 4.81% | 2.44% | 26,381 (3,224 right, 23,157 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 15.11% [14.50%, 15.68%] | 15.11% [14.53%, 15.70%] | 4.84% | 3.02% | 15,764 (2,382 right, 13,382 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 22.66% [21.73%, 23.59%] | 22.66% [21.74%, 23.61%] | 4.88% | 4.53% | 7,784 (1,764 right, 6,020 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 38.74% [37.27%, 40.20%] | 38.74% [37.19%, 40.16%] | 4.94% | 7.75% | 3,797 (1,471 right, 2,326 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 100 | 9.20% [8.91%, 9.48%] | 9.20% [8.92%, 9.49%] | 2.40% | 1.84% | 32,909 (3,026 right, 29,883 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 10.11% [9.80%, 10.45%] | 7.23% [6.95%, 7.51%] | 4.87% | 2.02% | 39,674 (4,012 right, 35,662 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 10.86% [10.45%, 11.27%] | 8.56% [8.21%, 8.92%] | 4.89% | 2.17% | 26,381 (2,866 right, 23,515 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 12.64% [12.13%, 13.18%] | 9.90% [9.45%, 10.36%] | 4.93% | 2.53% | 15,764 (1,992 right, 13,772 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 18.64% [17.80%, 19.53%] | 14.29% [13.57%, 15.05%] | 4.99% | 3.73% | 7,784 (1,451 right, 6,333 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 26.68% [25.20%, 28.03%] | 20.15% [18.94%, 21.41%] | 5.06% | 5.34% | 3,797 (1,013 right, 2,784 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 91.09% [90.00%, 91.93%] | 91.09% [89.99%, 91.93%] | 1.24% | 18.22% | 39,674 (36,141 right, 3,533 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 96.69% [95.64%, 97.58%] | 96.69% [95.65%, 97.58%] | 1.32% | 19.34% | 26,381 (25,509 right, 872 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 98.92% [97.93%, 99.66%] | 98.92% [97.91%, 99.66%] | 1.51% | 19.78% | 15,764 (15,594 right, 170 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 99.29% [98.50%, 99.86%] | 99.29% [98.50%, 99.86%] | 2.13% | 19.86% | 7,784 (7,729 right, 55 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 99.76% [99.50%, 99.95%] | 99.76% [99.52%, 99.95%] | 4.22% | 19.95% | 3,797 (3,788 right, 9 wrong; 400 runs) | unstable |
| 2 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 5.16% [4.93%, 5.40%] | 5.11% [4.88%, 5.35%] | 1.25% | - | 39,674 (2,048 right, 37,626 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 6.86% [6.55%, 7.18%] | 6.85% [6.53%, 7.17%] | 1.36% | - | 26,381 (1,809 right, 24,572 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 15.27% [14.69%, 15.84%] | 15.26% [14.67%, 15.84%] | 1.61% | - | 15,764 (2,407 right, 13,357 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 36.65% [35.54%, 37.84%] | 36.65% [35.59%, 37.75%] | 2.43% | - | 7,784 (2,853 right, 4,931 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 24.94% [23.64%, 26.30%] | 24.94% [23.65%, 26.31%] | 5.24% | - | 3,797 (947 right, 2,850 wrong; 400 runs) | stable |


## K > 1: the pair-aware attacker on the churn settings

Every K > 1 rate is given a grouping: the attacker is told that the K records come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The pair-aware attacker names a pair of addresses. Both: both belong to the device. Either: at least one does. Naive: the naive K-record attacker on the same groups.

| K | Grouping | Purity | Stride | Setting | Cell | Pair, both | Chance, both | Pair, either | Chance, either | Naive | Decisions |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.03% [0.02%, 0.05%] | 0.01% | 8.42% [8.10%, 8.74%] | 2.60% | 4.97% [4.73%, 5.21%] | 39,674 (1,972 right, 37,702 wrong; 400 runs) |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.04% [0.02%, 0.07%] | 0.01% | 8.93% [8.56%, 9.29%] | 2.79% | 6.66% [6.37%, 6.95%] | 26,381 (1,758 right, 24,623 wrong; 400 runs) |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.03% [0.01%, 0.06%] | 0.01% | 11.25% [10.75%, 11.77%] | 3.23% | 11.03% [10.52%, 11.56%] | 15,764 (1,739 right, 14,025 wrong; 400 runs) |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.30% [0.18%, 0.42%] | 0.02% | 23.51% [22.59%, 24.44%] | 4.66% | 18.81% [17.94%, 19.61%] | 7,784 (1,464 right, 6,320 wrong; 400 runs) |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 10.96% [9.97%, 11.93%] | 0.03% | 51.51% [49.91%, 53.13%] | 8.14% | 33.26% [31.71%, 34.85%] | 3,797 (1,263 right, 2,534 wrong; 400 runs) |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 100 | 0.00% [0.00%, 0.01%] | 0.00% | 7.44% [7.18%, 7.73%] | 1.69% | 7.04% [6.75%, 7.35%] | 32,909 (2,317 right, 30,592 wrong; 400 runs) |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 2.24% [2.07%, 2.41%] | 3.50% | 0.99% [0.88%, 1.11%] | 39,674 (392 right, 39,282 wrong; 400 runs) |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.01%] | 0.01% | 2.01% [1.84%, 2.20%] | 3.33% | 1.01% [0.89%, 1.13%] | 26,381 (267 right, 26,114 wrong; 400 runs) |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 1.50% [1.33%, 1.70%] | 3.02% | 1.22% [1.06%, 1.40%] | 15,764 (193 right, 15,571 wrong; 400 runs) |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 1.37% [1.11%, 1.65%] | 2.34% | 1.54% [1.27%, 1.82%] | 7,784 (120 right, 7,664 wrong; 400 runs) |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 1.19% [0.85%, 1.53%] | 1.41% | 1.55% [1.19%, 1.92%] | 3,797 (59 right, 3,738 wrong; 400 runs) |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.05% [0.03%, 0.08%] | 0.01% | 7.80% [7.48%, 8.13%] | 2.69% | 4.45% [4.23%, 4.68%] | 39,674 (1,767 right, 37,907 wrong; 400 runs) |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.06% [0.03%, 0.09%] | 0.01% | 8.25% [7.87%, 8.61%] | 2.87% | 6.24% [5.92%, 6.54%] | 26,381 (1,645 right, 24,736 wrong; 400 runs) |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.06% [0.03%, 0.10%] | 0.01% | 11.18% [10.67%, 11.69%] | 3.36% | 9.33% [8.87%, 9.79%] | 15,764 (1,471 right, 14,293 wrong; 400 runs) |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.67% [0.50%, 0.85%] | 0.02% | 20.91% [20.01%, 21.81%] | 4.98% | 13.19% [12.36%, 14.00%] | 7,784 (1,027 right, 6,757 wrong; 400 runs) |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 5.00% [4.34%, 5.66%] | 0.01% | 38.19% [36.64%, 39.73%] | 2.32% | 25.60% [24.18%, 27.02%] | 3,797 (972 right, 2,825 wrong; 400 runs) |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.03% | 0.86% [0.75%, 0.97%] | 3.96% | 0.32% [0.26%, 0.38%] | 39,674 (127 right, 39,547 wrong; 400 runs) |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.02% | 0.75% [0.64%, 0.86%] | 3.47% | 0.28% [0.22%, 0.35%] | 26,381 (75 right, 26,306 wrong; 400 runs) |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 0.48% [0.37%, 0.59%] | 2.64% | 0.29% [0.21%, 0.38%] | 15,764 (46 right, 15,718 wrong; 400 runs) |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 0.17% [0.09%, 0.26%] | 1.33% | 0.12% [0.05%, 0.19%] | 7,784 (9 right, 7,775 wrong; 400 runs) |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 0.05% [0.00%, 0.13%] | 0.34% | 0.00% [0.00%, 0.00%] | 3,797 (0 right, 3,797 wrong; 400 runs) |
| 2 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.29% [0.24%, 0.34%] | 0.12% | 17.31% [16.84%, 17.74%] | 9.61% | 10.11% [9.80%, 10.45%] | 39,674 (4,012 right, 35,662 wrong; 400 runs) |
| 3 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.36% [0.28%, 0.43%] | 0.12% | 17.78% [17.23%, 18.36%] | 9.66% | 10.86% [10.45%, 11.27%] | 26,381 (2,866 right, 23,515 wrong; 400 runs) |
| 5 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.46% [0.36%, 0.55%] | 0.12% | 18.99% [18.34%, 19.67%] | 9.74% | 12.64% [12.13%, 13.18%] | 15,764 (1,992 right, 13,772 wrong; 400 runs) |
| 10 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.87% [0.68%, 1.08%] | 0.13% | 24.22% [23.30%, 25.16%] | 9.86% | 18.64% [17.80%, 19.53%] | 7,784 (1,451 right, 6,333 wrong; 400 runs) |
| 20 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 2.19% [1.71%, 2.63%] | 0.13% | 34.79% [33.25%, 36.31%] | 10.00% | 26.68% [25.20%, 28.03%] | 3,797 (1,013 right, 2,784 wrong; 400 runs) |
| 2 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.01%] | 0.00% | 8.96% [8.60%, 9.32%] | 2.51% | 5.16% [4.93%, 5.40%] | 39,674 (2,048 right, 37,626 wrong; 400 runs) |
| 3 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.01%] | 0.00% | 9.67% [9.29%, 10.05%] | 2.72% | 6.86% [6.55%, 7.18%] | 26,381 (1,809 right, 24,572 wrong; 400 runs) |
| 5 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 11.96% [11.46%, 12.49%] | 3.21% | 15.27% [14.69%, 15.84%] | 15,764 (2,407 right, 13,357 wrong; 400 runs) |
| 10 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 23.12% [22.14%, 24.07%] | 4.86% | 36.65% [35.54%, 37.84%] | 7,784 (2,853 right, 4,931 wrong; 400 runs) |
| 20 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 36.27% [34.63%, 37.85%] | 9.01% | 24.94% [23.64%, 26.30%] | 3,797 (947 right, 2,850 wrong; 400 runs) |


## The control against C4

C4's W0 rates at R = 1 (RESULTS_C4.md) against the control cell (addr_share 1, addr_pool 1).

| K | C4 | Control | C4 inside the control's interval |
|---|---|---|---|
| 1 | 4.67% [4.21%, 5.18%] | 4.44% [4.22%, 4.66%] | no |
| 5 | 13.05% [11.92%, 14.21%] | 12.58% [12.02%, 13.14%] | yes |
| 10 | 51.44% [49.54%, 53.42%] | 51.34% [50.19%, 52.51%] | yes |
