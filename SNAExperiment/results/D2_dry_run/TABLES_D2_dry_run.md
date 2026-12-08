DRY RUN on model seeds. These are not results of D2.

# Experiment D2

## K = 1: each observer, no grouping given

Lead: the observer's rate minus the naive observer's on the same records, in points. Under address sharing the rate is at the address level; the user level is calculated as that rate divided by addr_share.

| Setting | Cell | Observer | Rate | Chance | Lead over naive | User level (calculated) | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|
| W0 | R = 1 | naive observer | 5.17% [4.41%, 5.91%] | 1.12% | - | - | 7,975 (412 right, 7,563 wrong; 40 runs) | stable |
| W0 | R = 1 | rate-aware observer | 5.23% [4.56%, 5.91%] | 1.12% | +0.06 [-0.40, +0.54] points | - | 7,975 (417 right, 7,558 wrong; 40 runs) | stable |
| W0 | R = 1 | capture-aware observer | 5.08% [4.44%, 5.72%] | 1.26% | -0.09 [-0.49, +0.31] points | - | 7,975 (405 right, 7,570 wrong; 40 runs) | stable |
| W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 5.00% [4.32%, 5.66%] | 1.27% | -0.16 [-0.56, +0.21] points | - | 7,975 (399 right, 7,576 wrong; 40 runs) | stable |
| W0 | R = 100 | naive observer | 2.56% [2.29%, 2.86%] | 0.55% | - | - | 24,441 (625 right, 23,816 wrong; 40 runs) | stable |
| W0 | R = 100 | rate-aware observer | 2.57% [2.29%, 2.86%] | 0.55% | +0.01 [-0.02, +0.05] points | - | 24,441 (628 right, 23,813 wrong; 40 runs) | stable |
| W0 | R = 100 | capture-aware observer | 2.54% [2.31%, 2.79%] | 0.62% | -0.01 [-0.17, +0.13] points | - | 24,441 (622 right, 23,819 wrong; 40 runs) | stable |
| W0 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 2.57% [2.33%, 2.82%] | 0.63% | +0.02 [-0.19, +0.23] points | - | 24,441 (629 right, 23,812 wrong; 40 runs) | stable |
| W1 | R = 1 | naive observer | 0.18% [0.06%, 0.31%] | 1.36% | - | - | 7,944 (14 right, 7,930 wrong; 40 runs) | unstable |
| W1 | R = 1 | rate-aware observer | 0.00% [0.00%, 0.00%] | 1.38% | -0.18 [-0.31, -0.06] points | - | 7,944 (0 right, 7,944 wrong; 40 runs) | unstable |
| W1 | R = 1 | capture-aware observer | 0.25% [0.11%, 0.41%] | 1.56% | +0.08 [+0.01, +0.15] points | - | 7,944 (20 right, 7,924 wrong; 40 runs) | unstable |
| W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 0.29% [0.16%, 0.43%] | 1.57% | +0.11 [-0.01, +0.24] points | - | 7,944 (23 right, 7,921 wrong; 40 runs) | unstable |
| W1 | R = 100 | naive observer | 6.64% [5.40%, 8.06%] | 0.68% | - | - | 24,779 (1,645 right, 23,134 wrong; 40 runs) | stable |
| W1 | R = 100 | rate-aware observer | 6.52% [5.29%, 7.87%] | 0.68% | -0.12 [-0.31, +0.06] points | - | 24,779 (1,615 right, 23,164 wrong; 40 runs) | stable |
| W1 | R = 100 | capture-aware observer | 6.61% [5.31%, 7.99%] | 0.78% | -0.03 [-0.19, +0.13] points | - | 24,779 (1,638 right, 23,141 wrong; 40 runs) | stable |
| W1 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 6.47% [5.29%, 7.84%] | 0.79% | -0.17 [-0.38, +0.06] points | - | 24,779 (1,603 right, 23,176 wrong; 40 runs) | stable |
| W2 | R = 1 | naive observer | 12.61% [10.19%, 15.16%] | 1.38% | - | - | 8,152 (1,028 right, 7,124 wrong; 40 runs) | stable |
| W2 | R = 1 | rate-aware observer | 0.21% [0.00%, 0.62%] | 1.41% | -12.40 [-14.86, -10.04] points | - | 8,152 (17 right, 8,135 wrong; 40 runs) | unstable |
| W2 | R = 1 | capture-aware observer | 12.61% [10.09%, 15.13%] | 1.59% | +0.00 [-0.28, +0.26] points | - | 8,152 (1,028 right, 7,124 wrong; 40 runs) | stable |
| W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 12.68% [10.25%, 14.98%] | 1.60% | +0.07 [-0.39, +0.52] points | - | 8,152 (1,034 right, 7,118 wrong; 40 runs) | stable |
| W2 | R = 100 | naive observer | 7.96% [5.83%, 10.57%] | 0.70% | - | - | 24,181 (1,925 right, 22,256 wrong; 40 runs) | stable |
| W2 | R = 100 | rate-aware observer | 7.49% [5.87%, 9.05%] | 0.69% | -0.47 [-2.04, +0.54] points | - | 24,181 (1,811 right, 22,370 wrong; 40 runs) | stable |
| W2 | R = 100 | capture-aware observer | 7.98% [5.92%, 10.69%] | 0.81% | +0.02 [-0.10, +0.15] points | - | 24,181 (1,930 right, 22,251 wrong; 40 runs) | stable |
| W2 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 8.00% [6.01%, 10.52%] | 0.82% | +0.04 [-0.18, +0.26] points | - | 24,181 (1,934 right, 22,247 wrong; 40 runs) | stable |
| W3 | R = 1 | naive observer | 4.78% [3.94%, 5.67%] | 1.13% | - | - | 8,302 (397 right, 7,905 wrong; 40 runs) | stable |
| W3 | R = 1 | rate-aware observer | 1.92% [0.53%, 3.79%] | 1.13% | -2.87 [-4.60, -0.89] points | - | 8,302 (159 right, 8,143 wrong; 40 runs) | stable |
| W3 | R = 1 | capture-aware observer | 4.95% [4.15%, 5.76%] | 1.26% | +0.17 [-0.23, +0.55] points | - | 8,302 (411 right, 7,891 wrong; 40 runs) | stable |
| W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 5.23% [4.39%, 6.13%] | 1.27% | +0.45 [+0.01, +0.87] points | - | 8,302 (434 right, 7,868 wrong; 40 runs) | stable |
| W3 | R = 100 | naive observer | 3.91% [3.45%, 4.36%] | 0.84% | - | - | 9,963 (390 right, 9,573 wrong; 40 runs) | stable |
| W3 | R = 100 | rate-aware observer | 3.81% [3.34%, 4.28%] | 0.84% | -0.10 [-0.27, +0.07] points | - | 9,963 (380 right, 9,583 wrong; 40 runs) | stable |
| W3 | R = 100 | capture-aware observer | 4.01% [3.55%, 4.48%] | 1.07% | +0.10 [-0.20, +0.40] points | - | 9,963 (400 right, 9,563 wrong; 40 runs) | stable |
| W3 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 4.06% [3.62%, 4.48%] | 1.07% | +0.14 [-0.20, +0.48] points | - | 9,963 (404 right, 9,559 wrong; 40 runs) | stable |
| W3mis | R = 1 | naive observer | 9.06% [7.90%, 10.32%] | 1.12% | - | - | 8,302 (752 right, 7,550 wrong; 40 runs) | stable |
| W3mis | R = 1 | rate-aware observer | 2.69% [0.95%, 5.02%] | 1.12% | -6.37 [-8.84, -3.40] points | - | 8,302 (223 right, 8,079 wrong; 40 runs) | stable |
| W3mis | R = 1 | capture-aware observer | 8.58% [7.50%, 9.67%] | 1.26% | -0.48 [-0.86, -0.10] points | - | 8,302 (712 right, 7,590 wrong; 40 runs) | stable |
| W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 8.62% [7.42%, 9.87%] | 1.27% | -0.43 [-0.90, +0.01] points | - | 8,302 (716 right, 7,586 wrong; 40 runs) | stable |
| W3mis | R = 100 | naive observer | 0.34% [0.19%, 0.52%] | 0.66% | - | - | 9,963 (34 right, 9,929 wrong; 40 runs) | unstable |
| W3mis | R = 100 | rate-aware observer | 5.57% [5.15%, 6.01%] | 0.66% | +5.23 [+4.85, +5.67] points | - | 9,963 (555 right, 9,408 wrong; 40 runs) | stable |
| W3mis | R = 100 | capture-aware observer | 0.40% [0.24%, 0.59%] | 0.79% | +0.06 [-0.02, +0.16] points | - | 9,963 (40 right, 9,923 wrong; 40 runs) | unstable |
| W3mis | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 0.52% [0.36%, 0.69%] | 0.79% | +0.18 [+0.04, +0.32] points | - | 9,963 (52 right, 9,911 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | naive observer | 76.83% [75.61%, 78.01%] | 1.16% | - | 15.37% | 7,975 (6,127 right, 1,848 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | rate-aware observer | 100.00% [100.00%, 100.00%] | 1.16% | +23.17 [+22.04, +24.36] points | 20.00% | 7,975 (7,975 right, 0 wrong; 40 runs) | unstable |
| addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 72.92% [71.58%, 74.17%] | 1.31% | -3.91 [-4.50, -3.32] points | 14.58% | 7,975 (5,815 right, 2,160 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 68.30% [67.15%, 69.44%] | 1.32% | -8.53 [-9.13, -7.83] points | 13.66% | 7,975 (5,447 right, 2,528 wrong; 40 runs) | stable |


## K > 1: each observer's K-record attacker

Every K > 1 rate is given a grouping: the attacker is told that the K records come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device.

| K | Grouping | Purity | Stride | Setting | Cell | Observer | Rate | Chance | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | W0 | R = 1 | naive observer | 13.74% [12.24%, 15.32%] | 1.46% | - | 1,579 (217 right, 1,362 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | rate-aware observer | 14.88% [13.10%, 16.98%] | 1.46% | +1.14 [-0.69, +3.20] points | 1,579 (235 right, 1,344 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | capture-aware observer | 16.91% [15.34%, 18.51%] | 2.28% | +3.17 [+2.18, +4.21] points | 1,579 (267 right, 1,312 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 18.75% [17.12%, 20.43%] | 2.35% | +5.00 [+3.64, +6.30] points | 1,579 (296 right, 1,283 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | naive observer | 53.96% [50.77%, 57.02%] | 2.05% | - | 782 (422 right, 360 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | rate-aware observer | 55.37% [50.44%, 59.85%] | 2.05% | +1.41 [-3.28, +6.28] points | 782 (433 right, 349 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | capture-aware observer | 67.39% [63.68%, 70.98%] | 4.89% | +13.43 [+10.33, +16.31] points | 782 (527 right, 255 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 70.46% [67.37%, 73.19%] | 5.17% | +16.50 [+13.90, +19.23] points | 782 (551 right, 231 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | naive observer | 0.06% [0.00%, 0.19%] | 2.00% | - | 1,575 (1 right, 1,574 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W1 | R = 1 | rate-aware observer | 0.00% [0.00%, 0.00%] | 2.05% | -0.06 [-0.19, +0.00] points | 1,575 (0 right, 1,575 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W1 | R = 1 | capture-aware observer | 0.13% [0.00%, 0.32%] | 2.85% | +0.06 [+0.00, +0.19] points | 1,575 (2 right, 1,573 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 0.19% [0.00%, 0.44%] | 2.91% | +0.13 [+0.00, +0.32] points | 1,575 (3 right, 1,572 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1 | R = 1 | naive observer | 0.00% [0.00%, 0.00%] | 2.72% | - | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1 | R = 1 | rate-aware observer | 0.00% [0.00%, 0.00%] | 2.82% | +0.00 [+0.00, +0.00] points | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1 | R = 1 | capture-aware observer | 0.00% [0.00%, 0.00%] | 4.33% | +0.00 [+0.00, +0.00] points | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 0.13% [0.00%, 0.39%] | 4.47% | +0.13 [+0.00, +0.39] points | 778 (1 right, 777 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W2 | R = 1 | naive observer | 12.13% [9.58%, 14.60%] | 1.98% | - | 1,616 (196 right, 1,420 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | rate-aware observer | 0.12% [0.00%, 0.37%] | 2.03% | -12.00 [-14.57, -9.37] points | 1,616 (2 right, 1,614 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W2 | R = 1 | capture-aware observer | 12.38% [9.91%, 14.98%] | 2.78% | +0.25 [-0.18, +0.70] points | 1,616 (200 right, 1,416 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 12.56% [10.16%, 15.06%] | 2.83% | +0.43 [-0.12, +0.99] points | 1,616 (203 right, 1,413 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | naive observer | 12.03% [9.37%, 14.94%] | 2.66% | - | 798 (96 right, 702 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | rate-aware observer | 0.00% [0.00%, 0.00%] | 2.76% | -12.03 [-14.93, -9.38] points | 798 (0 right, 798 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W2 | R = 1 | capture-aware observer | 12.28% [9.49%, 15.02%] | 4.23% | +0.25 [-0.37, +0.88] points | 798 (98 right, 700 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 13.28% [10.53%, 16.26%] | 4.35% | +1.25 [+0.49, +2.20] points | 798 (106 right, 692 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | naive observer | 19.28% [17.59%, 20.90%] | 1.79% | - | 1,644 (317 right, 1,327 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | rate-aware observer | 7.42% [3.36%, 12.48%] | 1.79% | -11.86 [-16.70, -6.25] points | 1,644 (122 right, 1,522 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | capture-aware observer | 21.29% [19.74%, 22.99%] | 3.39% | +2.01 [+0.92, +3.13] points | 1,644 (350 right, 1,294 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 22.63% [20.84%, 24.37%] | 3.48% | +3.35 [+2.24, +4.47] points | 1,644 (372 right, 1,272 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | naive observer | 43.58% [40.73%, 46.31%] | 3.87% | - | 810 (353 right, 457 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | rate-aware observer | 16.05% [10.67%, 22.84%] | 3.87% | -27.53 [-34.46, -19.44] points | 810 (130 right, 680 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | capture-aware observer | 49.26% [46.59%, 51.95%] | 11.97% | +5.68 [+3.40, +8.28] points | 810 (399 right, 411 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 51.73% [49.00%, 54.57%] | 12.36% | +8.15 [+5.86, +10.36] points | 810 (419 right, 391 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | naive observer | 22.45% [20.47%, 24.50%] | 1.44% | - | 1,644 (369 right, 1,275 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer | 7.30% [2.67%, 13.68%] | 1.44% | -15.15 [-21.07, -8.13] points | 1,644 (120 right, 1,524 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | capture-aware observer | 24.70% [22.35%, 27.00%] | 2.22% | +2.25 [+0.98, +3.59] points | 1,644 (406 right, 1,238 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 27.13% [24.73%, 29.58%] | 2.28% | +4.68 [+3.24, +6.22] points | 1,644 (446 right, 1,198 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | naive observer | 60.12% [56.33%, 63.75%] | 1.99% | - | 810 (487 right, 323 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer | 12.22% [5.26%, 20.50%] | 1.99% | -47.90 [-57.09, -37.93] points | 810 (99 right, 711 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | capture-aware observer | 71.11% [67.98%, 73.80%] | 4.62% | +10.99 [+8.65, +13.47] points | 810 (576 right, 234 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 73.58% [70.82%, 76.50%] | 4.90% | +13.46 [+10.74, +16.09] points | 810 (596 right, 214 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | naive observer | 99.87% [99.68%, 100.00%] | 1.52% | - | 1,579 (1,577 right, 2 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer | 100.00% [100.00%, 100.00%] | 1.52% | +0.13 [+0.00, +0.32] points | 1,579 (1,579 right, 0 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 99.56% [99.24%, 99.81%] | 2.38% | -0.32 [-0.58, -0.06] points | 1,579 (1,572 right, 7 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 99.43% [99.04%, 99.75%] | 2.45% | -0.44 [-0.81, -0.13] points | 1,579 (1,570 right, 9 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | naive observer | 100.00% [100.00%, 100.00%] | 2.13% | - | 782 (782 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer | 100.00% [100.00%, 100.00%] | 2.13% | +0.00 [+0.00, +0.00] points | 782 (782 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 100.00% [100.00%, 100.00%] | 5.10% | +0.00 [+0.00, +0.00] points | 782 (782 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 100.00% [100.00%, 100.00%] | 5.39% | +0.00 [+0.00, +0.00] points | 782 (782 right, 0 wrong; 40 runs) | unstable |


## Capture inference

Captures the capture-aware observer inferred from the wire, against the true captures: the inferred captures of three packets, and those that are exactly one true capture, over every run.

| Setting | Cell | Inferred | True | Inferred with three packets | Exactly one true capture |
|---|---|---|---|---|---|
| W0 | R = 1 | 826,275 | 826,274 | 826,273 | 497,870 |
| W0 | R = 100 | 85,191 | 85,191 | 85,191 | 52,705 |
| W1 | R = 1 | 827,403 | 827,403 | 827,403 | 386,929 |
| W1 | R = 100 | 85,471 | 85,471 | 85,471 | 40,907 |
| W2 | R = 1 | 826,116 | 826,116 | 826,116 | 373,592 |
| W2 | R = 100 | 84,890 | 84,890 | 84,890 | 38,861 |
| W3 | R = 1 | 837,855 | 837,854 | 837,853 | 467,994 |
| W3 | R = 100 | 35,738 | 35,738 | 35,738 | 29,200 |
| W3mis | R = 1 | 826,561 | 826,560 | 826,559 | 497,466 |
| W3mis | R = 100 | 60,546 | 60,546 | 60,546 | 40,938 |
| addr_share 5, decoys unmatched | R = 1 | 826,275 | 826,274 | 826,273 | 477,534 |
