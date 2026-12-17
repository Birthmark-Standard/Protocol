# Experiment E2

## K = 1: the naive observer, no grouping given

Rate: the named address belongs to the device's addresses (address level). Strict: it is the address of the record's own capture. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by addr_share.

| Setting | Cell | Rate | Chance | Strict | User level | Decisions | Stability |
|---|---|---|---|---|---|---|---|
| addr_share 1, addr_pool 1 | R = 1 | 4.67% [4.44%, 4.90%] | 1.11% | 4.67% [4.44%, 4.90%] | - | 79,887 (3,734 right, 76,153 wrong; 400 runs) | stable |
| addr_share 1, addr_pool 1 | R = 100 | 2.49% [2.41%, 2.57%] | 0.55% | 2.49% [2.41%, 2.57%] | - | 246,679 (6,132 right, 240,547 wrong; 400 runs) | stable |
| addr_pool 2, per_record, decoys matched | R = 1 | 4.13% [3.92%, 4.34%] | 1.23% | 3.67% [3.49%, 3.86%] | - | 79,887 (3,303 right, 76,584 wrong; 400 runs) | stable |
| addr_pool 2, per_record, decoys matched | R = 100 | 2.25% [2.18%, 2.32%] | 0.61% | 2.01% [1.95%, 2.08%] | - | 246,679 (5,546 right, 241,133 wrong; 400 runs) | stable |
| addr_pool 2, per_record, decoys unmatched | R = 1 | 1.00% [0.90%, 1.10%] | 1.84% | 0.88% [0.79%, 0.98%] | - | 79,887 (797 right, 79,090 wrong; 400 runs) | stable |
| addr_pool 3, per_record, decoys matched | R = 1 | 4.01% [3.81%, 4.20%] | 1.28% | 3.35% [3.18%, 3.52%] | - | 79,887 (3,206 right, 76,681 wrong; 400 runs) | stable |
| addr_pool 3, per_record, decoys unmatched | R = 1 | 0.38% [0.32%, 0.45%] | 2.25% | 0.33% [0.27%, 0.39%] | - | 79,887 (307 right, 79,580 wrong; 400 runs) | stable |
| addr_share 20, decoys matched | R = 1 | 25.10% [24.57%, 25.61%] | 17.01% | 25.10% [24.55%, 25.62%] | 1.25% | 79,887 (20,050 right, 59,837 wrong; 400 runs) | stable |
| addr_share 2, decoys matched | R = 1 | 6.21% [5.95%, 6.45%] | 1.99% | 6.21% [5.97%, 6.46%] | 3.10% | 79,887 (4,960 right, 74,927 wrong; 400 runs) | stable |
| addr_share 5, decoys matched | R = 1 | 9.81% [9.50%, 10.12%] | 4.79% | 9.81% [9.50%, 10.10%] | 1.96% | 79,887 (7,836 right, 72,051 wrong; 400 runs) | stable |
| addr_share 5, decoys matched | R = 100 | 5.40% [5.29%, 5.51%] | 2.39% | 5.40% [5.29%, 5.51%] | 1.08% | 246,679 (13,325 right, 233,354 wrong; 400 runs) | stable |
| addr_share 5 and addr_pool 2, decoys matched | R = 1 | 9.28% [9.00%, 9.56%] | 4.83% | 6.96% [6.75%, 7.18%] | 1.86% | 79,887 (7,415 right, 72,472 wrong; 400 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | 76.48% [75.40%, 77.42%] | 1.15% | 76.48% [75.34%, 77.44%] | 15.30% | 79,887 (61,100 right, 18,787 wrong; 400 runs) | stable |
| addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 4.59% [4.36%, 4.81%] | 1.17% | 4.54% [4.32%, 4.76%] | - | 79,887 (3,670 right, 76,217 wrong; 400 runs) | stable |


## K > 1: the naive K-record attacker

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. Rate: address level. Strict: the named address is the one the group's records used most. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by addr_share.

| K | Grouping | Purity | Stride | Setting | Cell | Rate | Chance | Strict | User level | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 5.29% [5.04%, 5.54%] | 1.18% | 5.29% [5.03%, 5.54%] | - | 39,848 (2,107 right, 37,741 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 6.43% [6.11%, 6.76%] | 1.26% | 6.43% [6.11%, 6.76%] | - | 26,499 (1,703 right, 24,796 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 13.15% [12.68%, 13.63%] | 1.43% | 13.15% [12.63%, 13.64%] | - | 15,829 (2,082 right, 13,747 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 51.32% [50.19%, 52.44%] | 1.98% | 51.32% [50.21%, 52.41%] | - | 7,816 (4,011 right, 3,805 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 95.96% [95.33%, 96.56%] | 3.77% | 95.96% [95.31%, 96.58%] | - | 3,810 (3,656 right, 154 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 100 | 7.72% [7.44%, 8.03%] | 0.70% | 7.72% [7.43%, 8.01%] | - | 32,985 (2,548 right, 30,437 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 4.94% [4.72%, 5.17%] | 1.30% | 4.35% [4.12%, 4.57%] | - | 39,848 (1,970 right, 37,878 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 6.57% [6.25%, 6.89%] | 1.39% | 6.34% [6.05%, 6.64%] | - | 26,499 (1,741 right, 24,758 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 11.16% [10.68%, 11.65%] | 1.61% | 10.89% [10.42%, 11.34%] | - | 15,829 (1,766 right, 14,063 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 19.91% [19.02%, 20.77%] | 2.32% | 19.08% [18.26%, 19.91%] | - | 7,816 (1,556 right, 6,260 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 37.19% [35.76%, 38.74%] | 4.54% | 35.43% [33.91%, 36.97%] | - | 3,810 (1,417 right, 2,393 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 100 | 7.25% [7.00%, 7.53%] | 0.83% | 7.19% [6.92%, 7.45%] | - | 32,985 (2,393 right, 30,592 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.95% [0.85%, 1.05%] | 1.76% | 0.83% [0.74%, 0.93%] | - | 39,848 (377 right, 39,471 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.01% [0.88%, 1.13%] | 1.67% | 0.99% [0.87%, 1.12%] | - | 26,499 (267 right, 26,232 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.99% [0.84%, 1.13%] | 1.51% | 0.97% [0.83%, 1.12%] | - | 15,829 (156 right, 15,673 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.29% [1.06%, 1.54%] | 1.18% | 1.29% [1.06%, 1.52%] | - | 7,816 (101 right, 7,715 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 1.47% [1.08%, 1.83%] | 0.72% | 1.47% [1.10%, 1.83%] | - | 3,810 (56 right, 3,754 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 4.86% [4.62%, 5.10%] | 1.34% | 4.05% [3.86%, 4.27%] | - | 39,848 (1,938 right, 37,910 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 6.48% [6.17%, 6.77%] | 1.42% | 6.10% [5.79%, 6.37%] | - | 26,499 (1,717 right, 24,782 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 9.03% [8.59%, 9.47%] | 1.65% | 8.74% [8.33%, 9.17%] | - | 15,829 (1,430 right, 14,399 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 12.56% [11.84%, 13.31%] | 2.43% | 12.14% [11.44%, 12.85%] | - | 7,816 (982 right, 6,834 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 25.51% [24.21%, 26.83%] | 2.71% | 23.18% [21.98%, 24.46%] | - | 3,810 (972 right, 2,838 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.34% [0.28%, 0.41%] | 2.00% | 0.30% [0.24%, 0.36%] | - | 39,848 (136 right, 39,712 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.30% [0.24%, 0.37%] | 1.75% | 0.28% [0.22%, 0.34%] | - | 26,499 (80 right, 26,419 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.20% [0.13%, 0.28%] | 1.34% | 0.20% [0.13%, 0.27%] | - | 15,829 (32 right, 15,797 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.17% [0.09%, 0.26%] | 0.67% | 0.17% [0.08%, 0.27%] | - | 7,816 (13 right, 7,803 wrong; 400 runs) | unstable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.03% [0.00%, 0.08%] | 0.19% | 0.03% [0.00%, 0.08%] | - | 3,810 (1 right, 3,809 wrong; 400 runs) | unstable |
| 2 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 25.92% [25.27%, 26.53%] | 17.18% | 25.92% [25.25%, 26.52%] | 1.30% | 39,848 (10,328 right, 29,520 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 27.18% [26.44%, 27.89%] | 17.35% | 27.18% [26.45%, 27.88%] | 1.36% | 26,499 (7,203 right, 19,296 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 29.21% [28.37%, 30.04%] | 17.66% | 29.21% [28.38%, 30.01%] | 1.46% | 15,829 (4,623 right, 11,206 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 32.93% [31.76%, 34.05%] | 18.28% | 32.93% [31.77%, 34.14%] | 1.65% | 7,816 (2,574 right, 5,242 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 20, decoys matched | R = 1 | 40.26% [38.63%, 41.99%] | 19.08% | 40.26% [38.62%, 41.90%] | 2.01% | 3,810 (1,534 right, 2,276 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 7.28% [6.98%, 7.58%] | 2.00% | 7.28% [6.98%, 7.56%] | 3.64% | 39,848 (2,899 right, 36,949 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 8.34% [7.97%, 8.71%] | 2.02% | 8.34% [7.97%, 8.72%] | 4.17% | 26,499 (2,211 right, 24,288 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 12.71% [12.17%, 13.24%] | 2.06% | 12.71% [12.17%, 13.26%] | 6.36% | 15,829 (2,012 right, 13,817 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 27.66% [26.62%, 28.72%] | 2.15% | 27.66% [26.66%, 28.68%] | 13.83% | 7,816 (2,162 right, 5,654 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 2, decoys matched | R = 1 | 62.89% [61.09%, 64.66%] | 2.33% | 62.89% [61.27%, 64.60%] | 31.44% | 3,810 (2,396 right, 1,414 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 11.01% [10.65%, 11.37%] | 4.80% | 11.01% [10.67%, 11.37%] | 2.20% | 39,848 (4,388 right, 35,460 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 12.07% [11.63%, 12.50%] | 4.81% | 12.07% [11.62%, 12.49%] | 2.41% | 26,499 (3,198 right, 23,301 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 14.95% [14.37%, 15.56%] | 4.83% | 14.95% [14.39%, 15.58%] | 2.99% | 15,829 (2,367 right, 13,462 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 22.38% [21.43%, 23.37%] | 4.88% | 22.38% [21.46%, 23.37%] | 4.48% | 7,816 (1,749 right, 6,067 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 37.06% [35.50%, 38.60%] | 4.93% | 37.06% [35.53%, 38.63%] | 7.41% | 3,810 (1,412 right, 2,398 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 100 | 9.16% [8.85%, 9.47%] | 2.40% | 9.16% [8.85%, 9.45%] | 1.83% | 32,985 (3,021 right, 29,964 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 10.02% [9.67%, 10.36%] | 4.86% | 7.22% [6.92%, 7.51%] | 2.00% | 39,848 (3,993 right, 35,855 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 11.15% [10.77%, 11.57%] | 4.88% | 8.83% [8.49%, 9.21%] | 2.23% | 26,499 (2,955 right, 23,544 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 13.03% [12.50%, 13.60%] | 4.92% | 10.06% [9.55%, 10.56%] | 2.61% | 15,829 (2,063 right, 13,766 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 17.54% [16.67%, 18.46%] | 4.98% | 13.33% [12.64%, 14.09%] | 3.51% | 7,816 (1,371 right, 6,445 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 27.48% [25.93%, 29.04%] | 5.05% | 21.29% [19.97%, 22.58%] | 5.50% | 3,810 (1,047 right, 2,763 wrong; 400 runs) | stable |
| 2 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 90.49% [89.26%, 91.54%] | 1.23% | 90.49% [89.24%, 91.55%] | 18.10% | 39,848 (36,057 right, 3,791 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 95.99% [94.67%, 97.02%] | 1.31% | 95.99% [94.61%, 97.05%] | 19.20% | 26,499 (25,436 right, 1,063 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 98.36% [97.09%, 99.45%] | 1.49% | 98.36% [97.08%, 99.41%] | 19.67% | 15,829 (15,569 right, 260 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 98.99% [98.24%, 99.64%] | 2.06% | 98.99% [98.16%, 99.70%] | 19.80% | 7,816 (7,737 right, 79 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 99.66% [99.32%, 99.92%] | 3.92% | 99.66% [99.32%, 99.92%] | 19.93% | 3,810 (3,797 right, 13 wrong; 400 runs) | unstable |
| 2 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 5.32% [5.06%, 5.57%] | 1.25% | 5.26% [5.00%, 5.50%] | - | 39,848 (2,118 right, 37,730 wrong; 400 runs) | stable |
| 3 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 7.08% [6.74%, 7.43%] | 1.35% | 7.08% [6.74%, 7.42%] | - | 26,499 (1,877 right, 24,622 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 15.69% [15.06%, 16.31%] | 1.57% | 15.69% [15.11%, 16.28%] | - | 15,829 (2,483 right, 13,346 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 36.49% [35.45%, 37.60%] | 2.31% | 36.49% [35.41%, 37.59%] | - | 7,816 (2,852 right, 4,964 wrong; 400 runs) | stable |
| 20 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 26.17% [24.79%, 27.54%] | 5.11% | 26.17% [24.78%, 27.57%] | - | 3,810 (997 right, 2,813 wrong; 400 runs) | stable |


## K > 1: the pair-aware attacker on the churn settings

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The pair-aware attacker names a pair of addresses. Both: both belong to the device. Either: at least one does. Each has its own chance. Naive: the naive K-record attacker on the same groups.

| K | Grouping | Purity | Stride | Setting | Cell | Both | Chance, both | Either | Chance, either | Naive | Decisions | Stability (both, either) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.04% [0.02%, 0.07%] | 0.01% | 8.54% [8.24%, 8.84%] | 2.59% | 4.94% [4.72%, 5.17%] | 39,848 (1,970 right, 37,878 wrong; 400 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.04% [0.02%, 0.07%] | 0.01% | 9.05% [8.68%, 9.42%] | 2.77% | 6.57% [6.25%, 6.89%] | 26,499 (1,741 right, 24,758 wrong; 400 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.09% [0.05%, 0.15%] | 0.01% | 11.47% [10.96%, 11.97%] | 3.20% | 11.16% [10.68%, 11.65%] | 15,829 (1,766 right, 14,063 wrong; 400 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 0.47% [0.32%, 0.64%] | 0.02% | 24.41% [23.47%, 25.30%] | 4.62% | 19.91% [19.02%, 20.77%] | 7,816 (1,556 right, 6,260 wrong; 400 runs) | unstable, stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 1 | 13.41% [12.40%, 14.49%] | 0.06% | 54.99% [53.42%, 56.60%] | 8.02% | 37.19% [35.76%, 38.74%] | 3,810 (1,417 right, 2,393 wrong; 400 runs) | stable, stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys matched | R = 100 | 0.03% [0.01%, 0.05%] | 0.00% | 7.61% [7.34%, 7.89%] | 1.66% | 7.25% [7.00%, 7.53%] | 32,985 (2,393 right, 30,592 wrong; 400 runs) | unstable, stable |
| 2 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.01%] | 0.01% | 2.22% [2.05%, 2.41%] | 3.50% | 0.95% [0.85%, 1.05%] | 39,848 (377 right, 39,471 wrong; 400 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.01%] | 0.01% | 1.94% [1.76%, 2.12%] | 3.32% | 1.01% [0.88%, 1.13%] | 26,499 (267 right, 26,232 wrong; 400 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 1.66% [1.46%, 1.87%] | 3.01% | 0.99% [0.84%, 1.13%] | 15,829 (156 right, 15,673 wrong; 400 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 1.29% [1.05%, 1.54%] | 2.35% | 1.29% [1.06%, 1.54%] | 7,816 (101 right, 7,715 wrong; 400 runs) | unstable, stable |
| 20 | given | 1 | 1 | addr_pool 2, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 1.55% [1.18%, 1.94%] | 1.44% | 1.47% [1.08%, 1.83%] | 3,810 (56 right, 3,754 wrong; 400 runs) | unstable, stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.04% [0.02%, 0.07%] | 0.01% | 8.20% [7.88%, 8.50%] | 2.67% | 4.86% [4.62%, 5.10%] | 39,848 (1,938 right, 37,910 wrong; 400 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.04% [0.02%, 0.07%] | 0.01% | 8.55% [8.20%, 8.93%] | 2.83% | 6.48% [6.17%, 6.77%] | 26,499 (1,717 right, 24,782 wrong; 400 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.08% [0.04%, 0.12%] | 0.01% | 11.55% [11.04%, 12.07%] | 3.29% | 9.03% [8.59%, 9.47%] | 15,829 (1,430 right, 14,399 wrong; 400 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 0.58% [0.40%, 0.77%] | 0.02% | 21.38% [20.42%, 22.33%] | 4.79% | 12.56% [11.84%, 13.31%] | 7,816 (982 right, 6,834 wrong; 400 runs) | unstable, stable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys matched | R = 1 | 5.43% [4.78%, 6.15%] | 0.04% | 38.24% [36.54%, 39.82%] | 2.54% | 25.51% [24.21%, 26.83%] | 3,810 (972 right, 2,838 wrong; 400 runs) | stable, stable |
| 2 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.01%] | 0.03% | 0.89% [0.78%, 1.00%] | 3.98% | 0.34% [0.28%, 0.41%] | 39,848 (136 right, 39,712 wrong; 400 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.01%] | 0.02% | 0.74% [0.63%, 0.86%] | 3.49% | 0.30% [0.24%, 0.37%] | 26,499 (80 right, 26,419 wrong; 400 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.01% | 0.51% [0.40%, 0.62%] | 2.66% | 0.20% [0.13%, 0.28%] | 15,829 (32 right, 15,797 wrong; 400 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 0.17% [0.09%, 0.26%] | 1.33% | 0.17% [0.09%, 0.26%] | 7,816 (13 right, 7,803 wrong; 400 runs) | unstable, unstable |
| 20 | given | 1 | 1 | addr_pool 3, per_record, decoys unmatched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 0.03% [0.00%, 0.08%] | 0.38% | 0.03% [0.00%, 0.08%] | 3,810 (1 right, 3,809 wrong; 400 runs) | unstable, unstable |
| 2 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.40% [0.34%, 0.47%] | 0.12% | 17.84% [17.39%, 18.28%] | 9.60% | 10.02% [9.67%, 10.36%] | 39,848 (3,993 right, 35,855 wrong; 400 runs) | stable, stable |
| 3 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.43% [0.35%, 0.50%] | 0.12% | 17.90% [17.39%, 18.42%] | 9.64% | 11.15% [10.77%, 11.57%] | 26,499 (2,955 right, 23,544 wrong; 400 runs) | stable, stable |
| 5 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 0.51% [0.40%, 0.62%] | 0.12% | 19.75% [19.09%, 20.38%] | 9.71% | 13.03% [12.50%, 13.60%] | 15,829 (2,063 right, 13,766 wrong; 400 runs) | stable, stable |
| 10 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 1.10% [0.86%, 1.34%] | 0.13% | 25.19% [24.25%, 26.20%] | 9.83% | 17.54% [16.67%, 18.46%] | 7,816 (1,371 right, 6,445 wrong; 400 runs) | stable, stable |
| 20 | given | 1 | 1 | addr_share 5 and addr_pool 2, decoys matched | R = 1 | 2.60% [2.07%, 3.14%] | 0.13% | 35.28% [33.75%, 36.88%] | 9.96% | 27.48% [25.93%, 29.04%] | 3,810 (1,047 right, 2,763 wrong; 400 runs) | stable, stable |
| 2 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 9.40% [9.05%, 9.75%] | 2.49% | 5.32% [5.06%, 5.57%] | 39,848 (2,118 right, 37,730 wrong; 400 runs) | unstable, stable |
| 3 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.01% [0.00%, 0.02%] | 0.00% | 9.99% [9.61%, 10.39%] | 2.69% | 7.08% [6.74%, 7.43%] | 26,499 (1,877 right, 24,622 wrong; 400 runs) | unstable, stable |
| 5 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 12.91% [12.34%, 13.49%] | 3.14% | 15.69% [15.06%, 16.31%] | 15,829 (2,483 right, 13,346 wrong; 400 runs) | unstable, stable |
| 10 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 23.43% [22.39%, 24.37%] | 4.62% | 36.49% [35.45%, 37.60%] | 7,816 (2,852 right, 4,964 wrong; 400 runs) | unstable, stable |
| 20 | given | 1 | 1 | addr_pool 3, sticky, mean stay 10 captures, decoys matched | R = 1 | 0.00% [0.00%, 0.00%] | 0.00% | 38.27% [36.74%, 39.79%] | 8.85% | 26.17% [24.79%, 27.54%] | 3,810 (997 right, 2,813 wrong; 400 runs) | unstable, stable |


## K = 1: the volume-only attacker, no grouping given

The volume-only attacker scores each candidate address of a record (the naive observer's) by its first-hop packet count in the naive observer's windows, with no timing likelihood; for K > 1 it sums the counts over the group's records. Rate: address level. Lead over naive: the volume-only rate minus the naive rate on the same records and groups, in points.

| Setting | Cell | Rate | Chance | Strict | Naive | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|
| addr_share 1, addr_pool 1 | R = 1 | 3.40% [3.16%, 3.65%] | 1.11% | 3.40% [3.17%, 3.64%] | 4.67% | -1.27 [-1.49, -1.06] | 79,887 (2,718 right, 77,169 wrong; 400 runs) | stable |
| addr_share 5, decoys matched | R = 1 | 8.13% [7.78%, 8.45%] | 4.79% | 8.13% [7.81%, 8.47%] | 9.81% | -1.68 [-1.94, -1.42] | 79,887 (6,491 right, 73,396 wrong; 400 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | 92.56% [91.29%, 93.62%] | 1.15% | 92.56% [91.33%, 93.68%] | 76.48% | +16.07 [+15.67, +16.46] | 79,887 (73,940 right, 5,947 wrong; 400 runs) | stable |


## K > 1: the volume-only attacker

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The volume-only attacker scores each candidate address of a record (the naive observer's) by its first-hop packet count in the naive observer's windows, with no timing likelihood; for K > 1 it sums the counts over the group's records. Rate: address level. Lead over naive: the volume-only rate minus the naive rate on the same records and groups, in points.

| K | Grouping | Purity | Stride | Setting | Cell | Rate | Chance | Strict | Naive | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 3.89% [3.58%, 4.19%] | 1.43% | 3.89% [3.58%, 4.18%] | 13.15% | -9.27 [-9.73, -8.79] | 15,829 (615 right, 15,214 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 1, addr_pool 1 | R = 1 | 7.14% [6.54%, 7.76%] | 1.98% | 7.14% [6.55%, 7.73%] | 51.32% | -44.18 [-45.28, -43.09] | 7,816 (558 right, 7,258 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 9.12% [8.62%, 9.59%] | 4.83% | 9.12% [8.63%, 9.60%] | 14.95% | -5.84 [-6.34, -5.33] | 15,829 (1,443 right, 14,386 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys matched | R = 1 | 12.06% [11.41%, 12.79%] | 4.88% | 12.06% [11.36%, 12.74%] | 22.38% | -10.31 [-11.15, -9.45] | 7,816 (943 right, 6,873 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 98.24% [96.88%, 99.46%] | 1.49% | 98.24% [96.88%, 99.43%] | 98.36% | -0.11 [-0.29, +0.03] | 15,829 (15,551 right, 278 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | 98.35% [97.06%, 99.51%] | 2.06% | 98.35% [97.04%, 99.46%] | 98.99% | -0.64 [-1.20, -0.20] | 7,816 (7,687 right, 129 wrong; 400 runs) | stable |


## Regression guard

The control cell (every option at its default) against the reference values of the K-record attacker at R = 1: K = 1 4.67% [4.21%, 5.18%], K = 5 13.05% [11.92%, 14.21%], K = 10 51.44% [49.54%, 53.42%]. The guard holds when the two intervals overlap.

| K | Reference | Control | Intervals overlap |
|---|---|---|---|
| 1 | 4.67% [4.21%, 5.18%] | 4.67% [4.44%, 4.90%] | yes |
| 5 | 13.05% [11.92%, 14.21%] | 13.15% [12.68%, 13.63%] | yes |
| 10 | 51.44% [49.54%, 53.42%] | 51.32% [50.19%, 52.44%] | yes |
