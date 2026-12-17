DRY RUN on model seeds. These are not results of E3.

# Experiment E3

## K = 1: each observer, no grouping given

Lead: the observer's rate minus the naive observer's on the same records and groups, in points. Under address sharing the rate is at the address level. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by addr_share.

| Setting | Cell | Observer | Rate | Chance | Lead | User level | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|
| W0 | R = 1 | naive observer | 4.46% [3.98%, 4.96%] | 1.11% | - | - | 7,965 (355 right, 7,610 wrong; 40 runs) | stable |
| W0 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 4.34% [3.65%, 5.10%] | 1.11% | -0.11 [-0.60, +0.42] | - | 7,965 (346 right, 7,619 wrong; 40 runs) | stable |
| W0 | R = 1 | rate-aware observer, counts fitted per workload | 3.47% [2.74%, 4.30%] | 1.11% | -0.99 [-1.65, -0.26] | - | 7,965 (276 right, 7,689 wrong; 40 runs) | stable |
| W0 | R = 1 | capture-aware observer | 4.62% [4.13%, 5.14%] | 1.28% | +0.16 [-0.19, +0.51] | - | 7,965 (368 right, 7,597 wrong; 40 runs) | stable |
| W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 4.58% [4.03%, 5.14%] | 1.29% | +0.13 [-0.33, +0.56] | - | 7,965 (365 right, 7,600 wrong; 40 runs) | stable |
| W0 | R = 100 | naive observer | 2.41% [2.17%, 2.67%] | 0.55% | - | - | 24,434 (590 right, 23,844 wrong; 40 runs) | stable |
| W0 | R = 100 | rate-aware observer, Poisson counts (misspecified) | 2.44% [2.18%, 2.68%] | 0.55% | +0.02 [+0.00, +0.05] | - | 24,434 (596 right, 23,838 wrong; 40 runs) | stable |
| W0 | R = 100 | rate-aware observer, counts fitted per workload | 2.36% [2.13%, 2.61%] | 0.55% | -0.05 [-0.17, +0.06] | - | 24,434 (577 right, 23,857 wrong; 40 runs) | stable |
| W0 | R = 100 | capture-aware observer | 2.46% [2.26%, 2.68%] | 0.64% | +0.05 [-0.09, +0.19] | - | 24,434 (602 right, 23,832 wrong; 40 runs) | stable |
| W0 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 2.49% [2.26%, 2.71%] | 0.64% | +0.08 [-0.11, +0.25] | - | 24,434 (609 right, 23,825 wrong; 40 runs) | stable |
| W1 | R = 1 | naive observer | 1.69% [0.50%, 2.84%] | 1.37% | - | - | 7,214 (122 right, 7,092 wrong; 40 runs) | stable |
| W1 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 3.35% [1.72%, 5.87%] | 1.42% | +1.66 [-0.52, +4.41] | - | 7,214 (242 right, 6,972 wrong; 40 runs) | stable |
| W1 | R = 1 | rate-aware observer, counts fitted per workload | 1.18% [0.42%, 1.95%] | 1.37% | -0.51 [-1.23, +0.27] | - | 7,214 (85 right, 7,129 wrong; 40 runs) | stable |
| W1 | R = 1 | capture-aware observer | 1.90% [0.82%, 2.94%] | 1.61% | +0.21 [+0.00, +0.39] | - | 7,214 (137 right, 7,077 wrong; 40 runs) | stable |
| W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 1.94% [0.71%, 3.19%] | 1.62% | +0.25 [+0.02, +0.49] | - | 7,214 (140 right, 7,074 wrong; 40 runs) | stable |
| W1 | R = 100 | naive observer | 5.04% [4.02%, 6.19%] | 0.68% | - | - | 24,781 (1,250 right, 23,531 wrong; 40 runs) | stable |
| W1 | R = 100 | rate-aware observer, Poisson counts (misspecified) | 5.08% [4.06%, 6.31%] | 0.68% | +0.04 [-0.07, +0.15] | - | 24,781 (1,259 right, 23,522 wrong; 40 runs) | stable |
| W1 | R = 100 | rate-aware observer, counts fitted per workload | 3.90% [3.20%, 4.75%] | 0.68% | -1.14 [-2.41, -0.16] | - | 24,781 (967 right, 23,814 wrong; 40 runs) | stable |
| W1 | R = 100 | capture-aware observer | 5.08% [4.01%, 6.24%] | 0.80% | +0.04 [-0.07, +0.15] | - | 24,781 (1,260 right, 23,521 wrong; 40 runs) | stable |
| W1 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 5.08% [4.08%, 6.25%] | 0.80% | +0.04 [-0.15, +0.22] | - | 24,781 (1,260 right, 23,521 wrong; 40 runs) | stable |
| W1mis | R = 1 | naive observer | 0.44% [0.19%, 0.75%] | 1.37% | - | - | 8,016 (35 right, 7,981 wrong; 40 runs) | unstable |
| W1mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 0.00% [0.00%, 0.00%] | 1.39% | -0.44 [-0.75, -0.19] | - | 8,016 (0 right, 8,016 wrong; 40 runs) | unstable |
| W1mis | R = 1 | rate-aware observer, counts fitted per workload | 26.98% [21.81%, 32.40%] | 1.37% | +26.55 [+21.19, +32.06] | - | 8,016 (2,163 right, 5,853 wrong; 40 runs) | stable |
| W1mis | R = 1 | capture-aware observer | 0.50% [0.23%, 0.81%] | 1.60% | +0.06 [-0.06, +0.19] | - | 8,016 (40 right, 7,976 wrong; 40 runs) | unstable |
| W1mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 0.60% [0.34%, 0.91%] | 1.61% | +0.16 [+0.04, +0.30] | - | 8,016 (48 right, 7,968 wrong; 40 runs) | unstable |
| W2 | R = 1 | naive observer | 4.83% [0.34%, 11.99%] | 1.40% | - | - | 6,980 (337 right, 6,643 wrong; 40 runs) | stable |
| W2 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 4.07% [2.25%, 6.94%] | 1.45% | -0.76 [-8.48, +5.91] | - | 6,980 (284 right, 6,696 wrong; 40 runs) | stable |
| W2 | R = 1 | rate-aware observer, counts fitted per workload | 4.67% [0.43%, 10.74%] | 1.40% | -0.16 [-1.66, +1.23] | - | 6,980 (326 right, 6,654 wrong; 40 runs) | stable |
| W2 | R = 1 | capture-aware observer | 4.96% [0.52%, 11.90%] | 1.66% | +0.13 [-0.08, +0.35] | - | 6,980 (346 right, 6,634 wrong; 40 runs) | stable |
| W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 5.19% [0.72%, 12.13%] | 1.66% | +0.36 [+0.13, +0.63] | - | 6,980 (362 right, 6,618 wrong; 40 runs) | stable |
| W2 | R = 100 | naive observer | 7.07% [5.84%, 8.30%] | 0.69% | - | - | 24,732 (1,749 right, 22,983 wrong; 40 runs) | stable |
| W2 | R = 100 | rate-aware observer, Poisson counts (misspecified) | 7.05% [5.72%, 8.47%] | 0.69% | -0.02 [-0.25, +0.21] | - | 24,732 (1,744 right, 22,988 wrong; 40 runs) | stable |
| W2 | R = 100 | rate-aware observer, counts fitted per workload | 6.72% [5.75%, 7.80%] | 0.69% | -0.35 [-1.14, +0.37] | - | 24,732 (1,663 right, 23,069 wrong; 40 runs) | stable |
| W2 | R = 100 | capture-aware observer | 6.96% [5.71%, 8.35%] | 0.82% | -0.11 [-0.22, -0.01] | - | 24,732 (1,721 right, 23,011 wrong; 40 runs) | stable |
| W2 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 7.03% [5.80%, 8.30%] | 0.82% | -0.04 [-0.21, +0.13] | - | 24,732 (1,739 right, 22,993 wrong; 40 runs) | stable |
| W2mis | R = 1 | naive observer | 11.60% [9.52%, 13.79%] | 1.40% | - | - | 8,046 (933 right, 7,113 wrong; 40 runs) | stable |
| W2mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 0.06% [0.01%, 0.13%] | 1.43% | -11.53 [-13.83, -9.41] | - | 8,046 (5 right, 8,041 wrong; 40 runs) | unstable |
| W2mis | R = 1 | rate-aware observer, counts fitted per workload | 35.81% [32.35%, 39.14%] | 1.40% | +24.21 [+20.14, +27.93] | - | 8,046 (2,881 right, 5,165 wrong; 40 runs) | stable |
| W2mis | R = 1 | capture-aware observer | 11.29% [9.27%, 13.48%] | 1.65% | -0.31 [-0.61, +0.00] | - | 8,046 (908 right, 7,138 wrong; 40 runs) | stable |
| W2mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 11.30% [9.29%, 13.24%] | 1.66% | -0.30 [-0.91, +0.23] | - | 8,046 (909 right, 7,137 wrong; 40 runs) | stable |
| W3 | R = 1 | naive observer | 4.31% [3.73%, 4.86%] | 1.12% | - | - | 8,102 (349 right, 7,753 wrong; 40 runs) | stable |
| W3 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 1.72% [0.78%, 2.99%] | 1.12% | -2.59 [-3.62, -1.23] | - | 8,102 (139 right, 7,963 wrong; 40 runs) | stable |
| W3 | R = 1 | rate-aware observer, counts fitted per workload | 3.16% [2.16%, 4.21%] | 1.12% | -1.15 [-2.16, +0.04] | - | 8,102 (256 right, 7,846 wrong; 40 runs) | stable |
| W3 | R = 1 | capture-aware observer | 4.00% [3.42%, 4.58%] | 1.29% | -0.31 [-0.61, -0.01] | - | 8,102 (324 right, 7,778 wrong; 40 runs) | stable |
| W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 4.10% [3.44%, 4.77%] | 1.30% | -0.21 [-0.54, +0.15] | - | 8,102 (332 right, 7,770 wrong; 40 runs) | stable |
| W3 | R = 100 | naive observer | 4.04% [3.68%, 4.37%] | 0.83% | - | - | 9,883 (399 right, 9,484 wrong; 40 runs) | stable |
| W3 | R = 100 | rate-aware observer, Poisson counts (misspecified) | 4.08% [3.69%, 4.43%] | 0.83% | +0.04 [-0.02, +0.11] | - | 9,883 (403 right, 9,480 wrong; 40 runs) | stable |
| W3 | R = 100 | rate-aware observer, counts fitted per workload | 4.19% [3.79%, 4.58%] | 0.83% | +0.15 [-0.05, +0.37] | - | 9,883 (414 right, 9,469 wrong; 40 runs) | stable |
| W3 | R = 100 | capture-aware observer | 4.35% [3.96%, 4.76%] | 1.11% | +0.31 [+0.07, +0.57] | - | 9,883 (430 right, 9,453 wrong; 40 runs) | stable |
| W3 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 4.24% [3.80%, 4.68%] | 1.11% | +0.20 [-0.09, +0.50] | - | 9,883 (419 right, 9,464 wrong; 40 runs) | stable |
| W3mis | R = 1 | naive observer | 7.33% [6.46%, 8.25%] | 1.11% | - | - | 8,102 (594 right, 7,508 wrong; 40 runs) | stable |
| W3mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 2.53% [1.19%, 4.17%] | 1.11% | -4.80 [-6.36, -2.85] | - | 8,102 (205 right, 7,897 wrong; 40 runs) | stable |
| W3mis | R = 1 | rate-aware observer, counts fitted per workload | 4.28% [2.86%, 6.02%] | 1.11% | -3.05 [-4.67, -1.15] | - | 8,102 (347 right, 7,755 wrong; 40 runs) | stable |
| W3mis | R = 1 | capture-aware observer | 7.47% [6.61%, 8.31%] | 1.28% | +0.14 [-0.21, +0.49] | - | 8,102 (605 right, 7,497 wrong; 40 runs) | stable |
| W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 7.44% [6.57%, 8.33%] | 1.29% | +0.11 [-0.38, +0.62] | - | 8,102 (603 right, 7,499 wrong; 40 runs) | stable |
| W3mis | R = 100 | naive observer | 0.40% [0.25%, 0.58%] | 0.66% | - | - | 9,883 (40 right, 9,843 wrong; 40 runs) | unstable |
| W3mis | R = 100 | rate-aware observer, Poisson counts (misspecified) | 5.52% [5.12%, 5.92%] | 0.66% | +5.12 [+4.73, +5.54] | - | 9,883 (546 right, 9,337 wrong; 40 runs) | stable |
| W3mis | R = 100 | rate-aware observer, counts fitted per workload | 5.51% [5.11%, 5.93%] | 0.66% | +5.11 [+4.71, +5.52] | - | 9,883 (545 right, 9,338 wrong; 40 runs) | stable |
| W3mis | R = 100 | capture-aware observer | 0.58% [0.38%, 0.78%] | 0.81% | +0.17 [+0.04, +0.31] | - | 9,883 (57 right, 9,826 wrong; 40 runs) | stable |
| W3mis | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 0.80% [0.60%, 1.02%] | 0.81% | +0.39 [+0.20, +0.58] | - | 9,883 (79 right, 9,804 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | naive observer | 76.90% [75.58%, 78.13%] | 1.15% | - | 15.38% | 7,965 (6,125 right, 1,840 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | rate-aware observer, Poisson counts (misspecified) | 100.00% [100.00%, 100.00%] | 1.15% | +23.10 [+21.81, +24.42] | 20.00% | 7,965 (7,965 right, 0 wrong; 40 runs) | unstable |
| addr_share 5, decoys unmatched | R = 1 | rate-aware observer, counts fitted per workload | 99.99% [99.96%, 100.00%] | 1.15% | +23.09 [+21.84, +24.40] | 20.00% | 7,965 (7,964 right, 1 wrong; 40 runs) | unstable |
| addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 72.67% [71.58%, 73.73%] | 1.33% | -4.23 [-4.72, -3.74] | 14.53% | 7,965 (5,788 right, 2,177 wrong; 40 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 68.24% [66.74%, 69.67%] | 1.34% | -8.66 [-9.40, -7.93] | 13.65% | 7,965 (5,435 right, 2,530 wrong; 40 runs) | stable |


## K > 1: each observer's K-record attacker

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The capture-aware observer and the oracle require the K records to come from K distinct captures of the named address. Lead: the observer's rate minus the naive observer's on the same records and groups, in points. Under address sharing the rate is at the address level. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by addr_share.

| K | Grouping | Purity | Stride | Setting | Cell | Observer | Rate | Chance | Lead | User level | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | W0 | R = 1 | naive observer | 12.06% [10.73%, 13.34%] | 1.43% | - | - | 1,576 (190 right, 1,386 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 11.68% [9.21%, 14.22%] | 1.43% | -0.38 [-2.27, +1.57] | - | 1,576 (184 right, 1,392 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | rate-aware observer, counts fitted per workload | 10.34% [7.62%, 13.46%] | 1.43% | -1.71 [-4.30, +1.09] | - | 1,576 (163 right, 1,413 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | capture-aware observer | 29.89% [27.64%, 32.18%] | 2.44% | +17.83 [+15.98, +19.79] | - | 1,576 (471 right, 1,105 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 33.06% [31.27%, 34.81%] | 2.52% | +21.00 [+19.32, +22.64] | - | 1,576 (521 right, 1,055 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | naive observer | 53.98% [50.89%, 57.02%] | 1.97% | - | - | 778 (420 right, 358 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 45.37% [40.16%, 50.62%] | 1.97% | -8.61 [-13.35, -4.16] | - | 778 (353 right, 425 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | rate-aware observer, counts fitted per workload | 39.72% [33.90%, 45.95%] | 1.97% | -14.27 [-20.87, -7.86] | - | 778 (309 right, 469 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | capture-aware observer | 88.43% [86.62%, 90.27%] | 5.57% | +34.45 [+31.30, +37.68] | - | 778 (688 right, 90 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 90.87% [89.30%, 92.45%] | 5.95% | +36.89 [+33.37, +40.39] | - | 778 (707 right, 71 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | naive observer | 1.76% [0.45%, 3.43%] | 1.94% | - | - | 1,424 (25 right, 1,399 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W1 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 18.40% [10.33%, 30.60%] | 2.04% | +16.64 [+8.10, +28.99] | - | 1,424 (262 right, 1,162 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | rate-aware observer, counts fitted per workload | 1.05% [0.33%, 1.86%] | 1.94% | -0.70 [-1.74, +0.20] | - | 1,424 (15 right, 1,409 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W1 | R = 1 | capture-aware observer | 5.06% [3.19%, 6.57%] | 2.89% | +3.30 [+1.64, +4.81] | - | 1,424 (72 right, 1,352 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 6.11% [3.74%, 8.23%] | 2.96% | +4.35 [+3.06, +5.82] | - | 1,424 (87 right, 1,337 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W1 | R = 1 | naive observer | 1.00% [0.00%, 2.14%] | 2.59% | - | - | 700 (7 right, 693 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 25.71% [14.56%, 41.35%] | 2.78% | +24.71 [+13.56, +40.65] | - | 700 (180 right, 520 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W1 | R = 1 | rate-aware observer, counts fitted per workload | 0.86% [0.00%, 1.85%] | 2.59% | -0.14 [-1.06, +1.04] | - | 700 (6 right, 694 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1 | R = 1 | capture-aware observer | 5.14% [1.82%, 9.05%] | 4.41% | +4.14 [+1.60, +6.91] | - | 700 (36 right, 664 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 7.43% [3.31%, 11.49%] | 4.56% | +6.43 [+3.33, +9.62] | - | 700 (52 right, 648 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W1mis | R = 1 | naive observer | 0.13% [0.00%, 0.32%] | 2.01% | - | - | 1,587 (2 right, 1,585 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W1mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 0.00% [0.00%, 0.00%] | 2.07% | -0.13 [-0.31, +0.00] | - | 1,587 (0 right, 1,587 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W1mis | R = 1 | rate-aware observer, counts fitted per workload | 55.20% [45.63%, 64.25%] | 2.01% | +55.07 [+46.11, +63.85] | - | 1,587 (876 right, 711 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W1mis | R = 1 | capture-aware observer | 2.65% [1.70%, 3.65%] | 3.03% | +2.52 [+1.57, +3.58] | - | 1,587 (42 right, 1,545 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W1mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 3.15% [2.08%, 4.34%] | 3.10% | +3.02 [+1.95, +4.16] | - | 1,587 (50 right, 1,537 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W1mis | R = 1 | naive observer | 0.00% [0.00%, 0.00%] | 2.72% | - | - | 784 (0 right, 784 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 0.64% [0.13%, 1.41%] | 2.84% | +0.64 [+0.13, +1.42] | - | 784 (5 right, 779 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1mis | R = 1 | rate-aware observer, counts fitted per workload | 75.13% [65.70%, 84.07%] | 2.72% | +75.13 [+65.38, +84.04] | - | 784 (589 right, 195 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W1mis | R = 1 | capture-aware observer | 1.28% [0.38%, 2.30%] | 4.70% | +1.28 [+0.38, +2.35] | - | 784 (10 right, 774 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W1mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 2.68% [1.38%, 4.20%] | 4.85% | +2.68 [+1.39, +4.27] | - | 784 (21 right, 763 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W2 | R = 1 | naive observer | 4.65% [0.23%, 11.94%] | 2.04% | - | - | 1,376 (64 right, 1,312 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 21.80% [12.36%, 35.32%] | 2.15% | +17.15 [+3.32, +34.30] | - | 1,376 (300 right, 1,076 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | rate-aware observer, counts fitted per workload | 4.36% [0.24%, 10.30%] | 2.04% | -0.29 [-1.55, +0.76] | - | 1,376 (60 right, 1,316 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | capture-aware observer | 8.14% [2.89%, 14.67%] | 3.08% | +3.49 [+2.19, +4.90] | - | 1,376 (112 right, 1,264 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 8.36% [3.46%, 14.26%] | 3.14% | +3.71 [+1.85, +5.78] | - | 1,376 (115 right, 1,261 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | naive observer | 4.71% [0.00%, 12.46%] | 2.78% | - | - | 679 (32 right, 647 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W2 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 26.80% [15.72%, 43.40%] | 3.00% | +22.09 [+6.96, +41.70] | - | 679 (182 right, 497 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | rate-aware observer, counts fitted per workload | 5.15% [0.17%, 11.48%] | 2.78% | +0.44 [-1.34, +2.49] | - | 679 (35 right, 644 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W2 | R = 1 | capture-aware observer | 9.13% [2.56%, 16.24%] | 4.81% | +4.42 [+1.95, +7.10] | - | 679 (62 right, 617 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 11.49% [4.32%, 19.13%] | 4.99% | +6.77 [+3.24, +10.49] | - | 679 (78 right, 601 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | naive observer | 11.73% [9.47%, 14.35%] | 2.00% | - | - | 1,594 (187 right, 1,407 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 1.19% [0.55%, 2.00%] | 2.07% | -10.54 [-13.39, -8.04] | - | 1,594 (19 right, 1,575 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W2mis | R = 1 | rate-aware observer, counts fitted per workload | 58.22% [52.00%, 64.42%] | 2.00% | +46.49 [+39.17, +52.71] | - | 1,594 (928 right, 666 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | capture-aware observer | 12.17% [9.90%, 14.57%] | 3.00% | +0.44 [-0.62, +1.58] | - | 1,594 (194 right, 1,400 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 13.11% [10.93%, 15.25%] | 3.06% | +1.38 [+0.00, +2.70] | - | 1,594 (209 right, 1,385 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | naive observer | 10.15% [7.44%, 13.20%] | 2.69% | - | - | 788 (80 right, 708 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 18.02% [13.06%, 23.95%] | 2.84% | +7.87 [+0.86, +14.89] | - | 788 (142 right, 646 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | rate-aware observer, counts fitted per workload | 81.35% [74.53%, 87.18%] | 2.69% | +71.19 [+62.25, +78.43] | - | 788 (641 right, 147 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | capture-aware observer | 16.75% [13.60%, 20.18%] | 4.66% | +6.60 [+4.66, +8.65] | - | 788 (132 right, 656 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 17.89% [14.28%, 21.88%] | 4.82% | +7.74 [+5.30, +10.23] | - | 788 (141 right, 647 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | naive observer | 16.66% [15.06%, 18.23%] | 1.78% | - | - | 1,609 (268 right, 1,341 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 7.89% [5.24%, 11.54%] | 1.78% | -8.76 [-11.39, -5.70] | - | 1,609 (127 right, 1,482 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | rate-aware observer, counts fitted per workload | 13.92% [10.66%, 17.37%] | 1.78% | -2.73 [-5.86, +1.00] | - | 1,609 (224 right, 1,385 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | capture-aware observer | 26.79% [25.26%, 28.24%] | 3.81% | +10.13 [+8.07, +12.25] | - | 1,609 (431 right, 1,178 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 29.46% [27.68%, 31.25%] | 3.91% | +12.80 [+10.74, +15.18] | - | 1,609 (474 right, 1,135 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | naive observer | 40.63% [38.62%, 42.64%] | 3.64% | - | - | 790 (321 right, 469 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 19.24% [15.04%, 23.92%] | 3.64% | -21.39 [-25.83, -16.19] | - | 790 (152 right, 638 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | rate-aware observer, counts fitted per workload | 32.66% [28.46%, 37.44%] | 3.64% | -7.97 [-11.89, -3.69] | - | 790 (258 right, 532 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | capture-aware observer | 70.25% [67.50%, 73.03%] | 13.91% | +29.62 [+26.61, +33.08] | - | 790 (555 right, 235 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 73.80% [70.85%, 76.59%] | 14.29% | +33.16 [+29.80, +36.29] | - | 790 (583 right, 207 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | naive observer | 19.83% [18.20%, 21.48%] | 1.41% | - | - | 1,609 (319 right, 1,290 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 4.66% [1.96%, 8.36%] | 1.41% | -15.16 [-18.45, -11.80] | - | 1,609 (75 right, 1,534 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer, counts fitted per workload | 10.13% [6.52%, 14.51%] | 1.41% | -9.70 [-13.42, -5.42] | - | 1,609 (163 right, 1,446 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | capture-aware observer | 34.99% [32.23%, 37.83%] | 2.38% | +15.16 [+12.45, +18.03] | - | 1,609 (563 right, 1,046 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 36.36% [34.06%, 38.75%] | 2.45% | +16.53 [+14.36, +18.71] | - | 1,609 (585 right, 1,024 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | naive observer | 58.35% [55.37%, 61.11%] | 1.93% | - | - | 790 (461 right, 329 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 10.76% [5.35%, 17.07%] | 1.93% | -47.59 [-53.22, -41.87] | - | 790 (85 right, 705 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer, counts fitted per workload | 27.34% [21.05%, 34.64%] | 1.93% | -31.01 [-37.69, -24.12] | - | 790 (216 right, 574 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | capture-aware observer | 88.99% [86.75%, 91.08%] | 5.33% | +30.63 [+27.56, +33.59] | - | 790 (703 right, 87 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 92.28% [90.33%, 94.04%] | 5.67% | +33.92 [+30.98, +36.72] | - | 790 (729 right, 61 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | naive observer | 99.81% [99.56%, 100.00%] | 1.49% | - | 19.96% | 1,576 (1,573 right, 3 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer, Poisson counts (misspecified) | 100.00% [100.00%, 100.00%] | 1.49% | +0.19 [+0.00, +0.39] | 20.00% | 1,576 (1,576 right, 0 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer, counts fitted per workload | 100.00% [100.00%, 100.00%] | 1.49% | +0.19 [+0.00, +0.44] | 20.00% | 1,576 (1,576 right, 0 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 86.36% [84.66%, 88.08%] | 2.54% | -13.45 [-15.13, -11.69] | 17.27% | 1,576 (1,361 right, 215 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 85.22% [83.10%, 87.34%] | 2.63% | -14.59 [-16.57, -12.69] | 17.04% | 1,576 (1,343 right, 233 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | naive observer | 100.00% [100.00%, 100.00%] | 2.06% | - | 20.00% | 778 (778 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer, Poisson counts (misspecified) | 100.00% [100.00%, 100.00%] | 2.06% | +0.00 [+0.00, +0.00] | 20.00% | 778 (778 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer, counts fitted per workload | 100.00% [100.00%, 100.00%] | 2.06% | +0.00 [+0.00, +0.00] | 20.00% | 778 (778 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 100.00% [100.00%, 100.00%] | 5.80% | +0.00 [+0.00, +0.00] | 20.00% | 778 (778 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 100.00% [100.00%, 100.00%] | 6.20% | +0.00 [+0.00, +0.00] | 20.00% | 778 (778 right, 0 wrong; 40 runs) | unstable |


## Capture inference

Captures the capture-aware observer inferred from the wire, against the true captures: the inferred captures of three packets, and those that are exactly one true capture, over every run.

| Setting | Cell | Inferred | True | Inferred with three packets | Exactly one true capture |
|---|---|---|---|---|---|
| W0 | R = 1 | 825,222 | 825,222 | 825,222 | 497,946 |
| W0 | R = 100 | 84,589 | 84,589 | 84,589 | 52,329 |
| W1 | R = 1 | 825,700 | 825,699 | 825,698 | 382,944 |
| W1 | R = 100 | 85,306 | 85,306 | 85,306 | 40,631 |
| W1mis | R = 1 | 824,146 | 824,146 | 824,146 | 384,017 |
| W2 | R = 1 | 828,361 | 828,361 | 828,361 | 370,521 |
| W2 | R = 100 | 85,040 | 85,040 | 85,040 | 39,044 |
| W2mis | R = 1 | 824,674 | 824,674 | 824,674 | 368,601 |
| W3 | R = 1 | 839,377 | 839,377 | 839,377 | 468,579 |
| W3 | R = 100 | 35,681 | 35,681 | 35,681 | 29,020 |
| W3mis | R = 1 | 825,358 | 825,358 | 825,358 | 497,675 |
| W3mis | R = 100 | 60,041 | 60,041 | 60,041 | 40,674 |
| addr_share 5, decoys unmatched | R = 1 | 825,222 | 825,222 | 825,222 | 477,691 |
