# Experiment E3

## K = 1: each observer, no grouping given

Lead: the observer's rate minus the naive observer's on the same records and groups, in points. Under address sharing the rate is at the address level. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by addr_share.

| Setting | Cell | Observer | Rate | Chance | Lead | User level | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|
| W0 | R = 1 | naive observer | 4.67% [4.46%, 4.90%] | 1.11% | - | - | 79,887 (3,734 right, 76,153 wrong; 400 runs) | stable |
| W0 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 4.58% [4.29%, 4.87%] | 1.11% | -0.10 [-0.25, +0.07] | - | 79,887 (3,658 right, 76,229 wrong; 400 runs) | stable |
| W0 | R = 1 | rate-aware observer, counts fitted per workload | 4.34% [3.97%, 4.72%] | 1.11% | -0.34 [-0.65, +0.02] | - | 79,887 (3,465 right, 76,422 wrong; 400 runs) | stable |
| W0 | R = 1 | capture-aware observer | 4.74% [4.53%, 4.95%] | 1.28% | +0.07 [-0.05, +0.18] | - | 79,887 (3,786 right, 76,101 wrong; 400 runs) | stable |
| W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 4.78% [4.58%, 4.99%] | 1.29% | +0.11 [-0.03, +0.23] | - | 79,887 (3,818 right, 76,069 wrong; 400 runs) | stable |
| W0 | R = 100 | naive observer | 2.49% [2.41%, 2.57%] | 0.55% | - | - | 246,679 (6,132 right, 240,547 wrong; 400 runs) | stable |
| W0 | R = 100 | rate-aware observer, Poisson counts (misspecified) | 2.49% [2.41%, 2.57%] | 0.55% | +0.00 [-0.01, +0.01] | - | 246,679 (6,133 right, 240,546 wrong; 400 runs) | stable |
| W0 | R = 100 | rate-aware observer, counts fitted per workload | 2.44% [2.37%, 2.52%] | 0.55% | -0.04 [-0.09, +0.00] | - | 246,679 (6,029 right, 240,650 wrong; 400 runs) | stable |
| W0 | R = 100 | capture-aware observer | 2.53% [2.45%, 2.61%] | 0.64% | +0.04 [-0.00, +0.09] | - | 246,679 (6,241 right, 240,438 wrong; 400 runs) | stable |
| W0 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 2.58% [2.51%, 2.66%] | 0.64% | +0.10 [+0.04, +0.15] | - | 246,679 (6,367 right, 240,312 wrong; 400 runs) | stable |
| W1 | R = 1 | naive observer | 7.95% [4.87%, 11.27%] | 1.36% | - | - | 81,891 (6,508 right, 75,383 wrong; 400 runs) | stable |
| W1 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 2.79% [2.26%, 3.39%] | 1.17% | -5.16 [-8.44, -1.78] | - | 81,891 (2,286 right, 79,605 wrong; 400 runs) | stable |
| W1 | R = 1 | rate-aware observer, counts fitted per workload | 10.28% [4.90%, 15.98%] | 1.36% | +2.33 [-1.53, +6.26] | - | 81,891 (8,417 right, 73,474 wrong; 400 runs) | stable |
| W1 | R = 1 | capture-aware observer | 8.01% [5.11%, 11.12%] | 1.60% | +0.06 [-0.10, +0.22] | - | 81,891 (6,561 right, 75,330 wrong; 400 runs) | stable |
| W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 8.14% [5.16%, 11.14%] | 1.61% | +0.20 [-0.12, +0.49] | - | 81,891 (6,670 right, 75,221 wrong; 400 runs) | stable |
| W1 | R = 100 | naive observer | 4.85% [4.50%, 5.20%] | 0.68% | - | - | 248,120 (12,044 right, 236,076 wrong; 400 runs) | stable |
| W1 | R = 100 | rate-aware observer, Poisson counts (misspecified) | 4.80% [4.45%, 5.13%] | 0.68% | -0.06 [-0.10, -0.01] | - | 248,120 (11,901 right, 236,219 wrong; 400 runs) | stable |
| W1 | R = 100 | rate-aware observer, counts fitted per workload | 4.44% [4.15%, 4.70%] | 0.68% | -0.42 [-0.70, -0.16] | - | 248,120 (11,006 right, 237,114 wrong; 400 runs) | stable |
| W1 | R = 100 | capture-aware observer | 4.82% [4.48%, 5.14%] | 0.80% | -0.04 [-0.08, +0.00] | - | 248,120 (11,952 right, 236,168 wrong; 400 runs) | stable |
| W1 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 4.91% [4.59%, 5.22%] | 0.80% | +0.05 [-0.00, +0.11] | - | 248,120 (12,177 right, 235,943 wrong; 400 runs) | stable |
| W1mis | R = 1 | naive observer | 0.29% [0.22%, 0.37%] | 1.36% | - | - | 80,437 (236 right, 80,201 wrong; 400 runs) | stable |
| W1mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 0.00% [0.00%, 0.00%] | 1.39% | -0.29 [-0.37, -0.22] | - | 80,437 (0 right, 80,437 wrong; 400 runs) | unstable |
| W1mis | R = 1 | rate-aware observer, counts fitted per workload | 29.65% [27.87%, 31.41%] | 1.36% | +29.36 [+27.51, +31.21] | - | 80,437 (23,849 right, 56,588 wrong; 400 runs) | stable |
| W1mis | R = 1 | capture-aware observer | 0.38% [0.30%, 0.46%] | 1.60% | +0.09 [+0.05, +0.12] | - | 80,437 (305 right, 80,132 wrong; 400 runs) | stable |
| W1mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 0.53% [0.45%, 0.62%] | 1.61% | +0.24 [+0.19, +0.30] | - | 80,437 (429 right, 80,008 wrong; 400 runs) | stable |
| W2 | R = 1 | naive observer | 11.61% [7.99%, 15.61%] | 1.39% | - | - | 82,512 (9,578 right, 72,934 wrong; 400 runs) | stable |
| W2 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 3.18% [2.56%, 3.92%] | 1.17% | -8.42 [-12.47, -4.23] | - | 82,512 (2,628 right, 79,884 wrong; 400 runs) | stable |
| W2 | R = 1 | rate-aware observer, counts fitted per workload | 11.80% [7.07%, 17.83%] | 1.39% | +0.19 [-2.87, +3.51] | - | 82,512 (9,733 right, 72,779 wrong; 400 runs) | stable |
| W2 | R = 1 | capture-aware observer | 11.66% [7.88%, 15.48%] | 1.65% | +0.05 [-0.06, +0.16] | - | 82,512 (9,617 right, 72,895 wrong; 400 runs) | stable |
| W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 11.74% [8.03%, 15.60%] | 1.66% | +0.13 [-0.07, +0.34] | - | 82,512 (9,687 right, 72,825 wrong; 400 runs) | stable |
| W2 | R = 100 | naive observer | 7.06% [6.53%, 7.61%] | 0.69% | - | - | 247,583 (17,473 right, 230,110 wrong; 400 runs) | stable |
| W2 | R = 100 | rate-aware observer, Poisson counts (misspecified) | 6.79% [6.24%, 7.34%] | 0.69% | -0.26 [-0.56, -0.08] | - | 247,583 (16,819 right, 230,764 wrong; 400 runs) | stable |
| W2 | R = 100 | rate-aware observer, counts fitted per workload | 5.83% [5.47%, 6.21%] | 0.69% | -1.22 [-1.71, -0.75] | - | 247,583 (14,445 right, 233,138 wrong; 400 runs) | stable |
| W2 | R = 100 | capture-aware observer | 7.07% [6.52%, 7.62%] | 0.82% | +0.01 [-0.02, +0.05] | - | 247,583 (17,507 right, 230,076 wrong; 400 runs) | stable |
| W2 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 7.10% [6.55%, 7.65%] | 0.83% | +0.04 [-0.01, +0.09] | - | 247,583 (17,578 right, 230,005 wrong; 400 runs) | stable |
| W2mis | R = 1 | naive observer | 11.25% [10.51%, 11.95%] | 1.40% | - | - | 80,556 (9,065 right, 71,491 wrong; 400 runs) | stable |
| W2mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 0.59% [0.43%, 0.76%] | 1.43% | -10.67 [-11.40, -9.90] | - | 80,556 (473 right, 80,083 wrong; 400 runs) | stable |
| W2mis | R = 1 | rate-aware observer, counts fitted per workload | 34.14% [32.80%, 35.47%] | 1.40% | +22.89 [+21.55, +24.24] | - | 80,556 (27,505 right, 53,051 wrong; 400 runs) | stable |
| W2mis | R = 1 | capture-aware observer | 11.25% [10.54%, 11.96%] | 1.65% | -0.00 [-0.11, +0.09] | - | 80,556 (9,061 right, 71,495 wrong; 400 runs) | stable |
| W2mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 11.33% [10.66%, 12.00%] | 1.66% | +0.07 [-0.09, +0.22] | - | 80,556 (9,123 right, 71,433 wrong; 400 runs) | stable |
| W3 | R = 1 | naive observer | 4.70% [4.45%, 4.96%] | 1.12% | - | - | 81,839 (3,847 right, 77,992 wrong; 400 runs) | stable |
| W3 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 4.25% [3.49%, 4.99%] | 1.12% | -0.45 [-1.11, +0.32] | - | 81,839 (3,480 right, 78,359 wrong; 400 runs) | stable |
| W3 | R = 1 | rate-aware observer, counts fitted per workload | 4.21% [3.74%, 4.70%] | 1.12% | -0.49 [-0.94, -0.01] | - | 81,839 (3,444 right, 78,395 wrong; 400 runs) | stable |
| W3 | R = 1 | capture-aware observer | 4.76% [4.49%, 5.04%] | 1.29% | +0.06 [-0.05, +0.18] | - | 81,839 (3,899 right, 77,940 wrong; 400 runs) | stable |
| W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 4.86% [4.63%, 5.10%] | 1.30% | +0.16 [+0.03, +0.30] | - | 81,839 (3,980 right, 77,859 wrong; 400 runs) | stable |
| W3 | R = 100 | naive observer | 4.04% [3.88%, 4.18%] | 0.83% | - | - | 100,342 (4,050 right, 96,292 wrong; 400 runs) | stable |
| W3 | R = 100 | rate-aware observer, Poisson counts (misspecified) | 4.03% [3.89%, 4.17%] | 0.83% | -0.00 [-0.02, +0.01] | - | 100,342 (4,046 right, 96,296 wrong; 400 runs) | stable |
| W3 | R = 100 | rate-aware observer, counts fitted per workload | 4.02% [3.88%, 4.17%] | 0.83% | -0.02 [-0.09, +0.06] | - | 100,342 (4,031 right, 96,311 wrong; 400 runs) | stable |
| W3 | R = 100 | capture-aware observer | 4.16% [4.01%, 4.30%] | 1.10% | +0.12 [+0.04, +0.21] | - | 100,342 (4,171 right, 96,171 wrong; 400 runs) | stable |
| W3 | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 4.23% [4.08%, 4.37%] | 1.11% | +0.19 [+0.09, +0.30] | - | 100,342 (4,244 right, 96,098 wrong; 400 runs) | stable |
| W3mis | R = 1 | naive observer | 8.11% [7.77%, 8.45%] | 1.11% | - | - | 81,839 (6,635 right, 75,204 wrong; 400 runs) | stable |
| W3mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 6.93% [5.66%, 8.45%] | 1.11% | -1.17 [-2.47, +0.15] | - | 81,839 (5,674 right, 76,165 wrong; 400 runs) | stable |
| W3mis | R = 1 | rate-aware observer, counts fitted per workload | 8.13% [7.13%, 9.26%] | 1.11% | +0.02 [-0.88, +0.97] | - | 81,839 (6,655 right, 75,184 wrong; 400 runs) | stable |
| W3mis | R = 1 | capture-aware observer | 7.83% [7.50%, 8.14%] | 1.28% | -0.28 [-0.41, -0.15] | - | 81,839 (6,406 right, 75,433 wrong; 400 runs) | stable |
| W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 7.68% [7.39%, 7.96%] | 1.29% | -0.43 [-0.60, -0.27] | - | 81,839 (6,283 right, 75,556 wrong; 400 runs) | stable |
| W3mis | R = 100 | naive observer | 0.53% [0.47%, 0.59%] | 0.66% | - | - | 100,342 (531 right, 99,811 wrong; 400 runs) | stable |
| W3mis | R = 100 | rate-aware observer, Poisson counts (misspecified) | 5.83% [5.70%, 5.96%] | 0.66% | +5.30 [+5.16, +5.43] | - | 100,342 (5,848 right, 94,494 wrong; 400 runs) | stable |
| W3mis | R = 100 | rate-aware observer, counts fitted per workload | 5.84% [5.71%, 5.96%] | 0.66% | +5.31 [+5.18, +5.44] | - | 100,342 (5,860 right, 94,482 wrong; 400 runs) | stable |
| W3mis | R = 100 | capture-aware observer | 0.62% [0.56%, 0.69%] | 0.80% | +0.09 [+0.05, +0.13] | - | 100,342 (624 right, 99,718 wrong; 400 runs) | stable |
| W3mis | R = 100 | capture-distinct oracle (upper bound: told capture membership) | 0.66% [0.60%, 0.73%] | 0.81% | +0.13 [+0.08, +0.18] | - | 100,342 (665 right, 99,677 wrong; 400 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | naive observer | 76.48% [75.40%, 77.45%] | 1.15% | - | 15.30% | 79,887 (61,100 right, 18,787 wrong; 400 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | rate-aware observer, Poisson counts (misspecified) | 98.22% [96.90%, 99.47%] | 1.15% | +21.73 [+21.20, +22.23] | 19.64% | 79,887 (78,462 right, 1,425 wrong; 400 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | rate-aware observer, counts fitted per workload | 98.20% [96.89%, 99.44%] | 1.15% | +21.72 [+21.17, +22.22] | 19.64% | 79,887 (78,453 right, 1,434 wrong; 400 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 72.19% [71.21%, 73.13%] | 1.33% | -4.29 [-4.47, -4.12] | 14.44% | 79,887 (57,673 right, 22,214 wrong; 400 runs) | stable |
| addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 67.90% [66.89%, 68.76%] | 1.34% | -8.58 [-8.82, -8.35] | 13.58% | 79,887 (54,245 right, 25,642 wrong; 400 runs) | stable |


## K > 1: each observer's K-record attacker

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The capture-aware observer and the oracle require the K records to come from K distinct captures of the named address. Lead: the observer's rate minus the naive observer's on the same records and groups, in points. Under address sharing the rate is at the address level. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by addr_share.

| K | Grouping | Purity | Stride | Setting | Cell | Observer | Rate | Chance | Lead | User level | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | W0 | R = 1 | naive observer | 13.15% [12.69%, 13.66%] | 1.43% | - | - | 15,829 (2,082 right, 13,747 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 12.33% [11.55%, 13.11%] | 1.43% | -0.82 [-1.36, -0.23] | - | 15,829 (1,952 right, 13,877 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | rate-aware observer, counts fitted per workload | 11.75% [10.74%, 12.77%] | 1.43% | -1.40 [-2.28, -0.41] | - | 15,829 (1,860 right, 13,969 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | capture-aware observer | 30.00% [29.30%, 30.71%] | 2.44% | +16.85 [+16.13, +17.59] | - | 15,829 (4,749 right, 11,080 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 32.21% [31.52%, 32.91%] | 2.52% | +19.06 [+18.37, +19.75] | - | 15,829 (5,099 right, 10,730 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | naive observer | 51.32% [50.24%, 52.42%] | 1.98% | - | - | 7,816 (4,011 right, 3,805 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 45.23% [43.49%, 47.03%] | 1.98% | -6.09 [-7.47, -4.73] | - | 7,816 (3,535 right, 4,281 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | rate-aware observer, counts fitted per workload | 41.08% [39.09%, 43.09%] | 1.98% | -10.24 [-12.11, -8.43] | - | 7,816 (3,211 right, 4,605 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | capture-aware observer | 87.47% [86.70%, 88.20%] | 5.53% | +36.16 [+35.06, +37.22] | - | 7,816 (6,837 right, 979 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 89.47% [88.80%, 90.11%] | 5.88% | +38.15 [+37.09, +39.18] | - | 7,816 (6,993 right, 823 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | naive observer | 8.28% [4.84%, 11.87%] | 1.86% | - | - | 16,218 (1,343 right, 14,875 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 16.58% [13.78%, 19.98%] | 1.68% | +8.30 [+2.83, +14.20] | - | 16,218 (2,689 right, 13,529 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | rate-aware observer, counts fitted per workload | 10.69% [5.03%, 16.95%] | 1.86% | +2.41 [-1.63, +6.69] | - | 16,218 (1,734 right, 14,484 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | capture-aware observer | 10.69% [7.75%, 13.59%] | 2.72% | +2.41 [+1.48, +3.28] | - | 16,218 (1,734 right, 14,484 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 12.05% [9.22%, 14.88%] | 2.77% | +3.77 [+2.75, +4.80] | - | 16,218 (1,955 right, 14,263 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W1 | R = 1 | naive observer | 9.66% [5.64%, 13.96%] | 2.43% | - | - | 8,010 (774 right, 7,236 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W1 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 21.46% [18.00%, 25.61%] | 2.29% | +11.80 [+5.11, +18.74] | - | 8,010 (1,719 right, 6,291 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W1 | R = 1 | rate-aware observer, counts fitted per workload | 11.31% [5.60%, 17.86%] | 2.43% | +1.65 [-2.86, +6.36] | - | 8,010 (906 right, 7,104 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W1 | R = 1 | capture-aware observer | 14.12% [10.12%, 18.09%] | 4.08% | +4.46 [+3.47, +5.46] | - | 8,010 (1,131 right, 6,879 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W1 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 16.74% [12.79%, 20.95%] | 4.22% | +7.08 [+5.92, +8.33] | - | 8,010 (1,341 right, 6,669 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W1mis | R = 1 | naive observer | 0.11% [0.06%, 0.17%] | 1.99% | - | - | 15,921 (17 right, 15,904 wrong; 400 runs) | unstable |
| 5 | given | 1 | 1 | W1mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 0.00% [0.00%, 0.00%] | 2.06% | -0.11 [-0.17, -0.06] | - | 15,921 (0 right, 15,921 wrong; 400 runs) | unstable |
| 5 | given | 1 | 1 | W1mis | R = 1 | rate-aware observer, counts fitted per workload | 56.95% [54.08%, 59.89%] | 1.99% | +56.84 [+53.79, +59.76] | - | 15,921 (9,067 right, 6,854 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W1mis | R = 1 | capture-aware observer | 2.51% [2.21%, 2.81%] | 3.00% | +2.40 [+2.11, +2.68] | - | 15,921 (399 right, 15,522 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W1mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 3.28% [2.94%, 3.62%] | 3.07% | +3.17 [+2.86, +3.51] | - | 15,921 (522 right, 15,399 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W1mis | R = 1 | naive observer | 0.01% [0.00%, 0.04%] | 2.70% | - | - | 7,856 (1 right, 7,855 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | W1mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 0.48% [0.33%, 0.66%] | 2.83% | +0.47 [+0.32, +0.65] | - | 7,856 (38 right, 7,818 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | W1mis | R = 1 | rate-aware observer, counts fitted per workload | 75.14% [71.95%, 78.28%] | 2.70% | +75.13 [+72.05, +78.03] | - | 7,856 (5,903 right, 1,953 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W1mis | R = 1 | capture-aware observer | 1.86% [1.50%, 2.24%] | 4.64% | +1.85 [+1.51, +2.20] | - | 7,856 (146 right, 7,710 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W1mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 3.17% [2.68%, 3.69%] | 4.80% | +3.16 [+2.70, +3.64] | - | 7,856 (249 right, 7,607 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | naive observer | 11.70% [7.70%, 15.63%] | 1.92% | - | - | 16,339 (1,912 right, 14,427 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 16.94% [14.02%, 20.38%] | 1.71% | +5.24 [-0.55, +11.68] | - | 16,339 (2,768 right, 13,571 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | rate-aware observer, counts fitted per workload | 12.15% [6.75%, 18.11%] | 1.92% | +0.45 [-2.89, +4.25] | - | 16,339 (1,985 right, 14,354 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | capture-aware observer | 14.32% [10.72%, 17.88%] | 2.84% | +2.61 [+2.03, +3.24] | - | 16,339 (2,339 right, 14,000 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 15.30% [11.65%, 18.81%] | 2.90% | +3.60 [+2.91, +4.29] | - | 16,339 (2,500 right, 13,839 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | naive observer | 12.79% [8.60%, 17.31%] | 2.54% | - | - | 8,079 (1,033 right, 7,046 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 21.90% [18.08%, 26.36%] | 2.37% | +9.11 [+2.38, +16.32] | - | 8,079 (1,769 right, 6,310 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | rate-aware observer, counts fitted per workload | 13.27% [7.72%, 19.90%] | 2.54% | +0.48 [-3.11, +4.54] | - | 8,079 (1,072 right, 7,007 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | capture-aware observer | 18.81% [14.23%, 23.34%] | 4.34% | +6.03 [+5.00, +7.03] | - | 8,079 (1,520 right, 6,559 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 21.62% [17.07%, 26.13%] | 4.48% | +8.84 [+7.62, +10.12] | - | 8,079 (1,747 right, 6,332 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | naive observer | 10.78% [10.04%, 11.54%] | 2.00% | - | - | 15,940 (1,719 right, 14,221 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 2.23% [1.79%, 2.72%] | 2.08% | -8.56 [-9.61, -7.59] | - | 15,940 (355 right, 15,585 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | rate-aware observer, counts fitted per workload | 54.13% [51.88%, 56.40%] | 2.00% | +43.35 [+41.03, +45.62] | - | 15,940 (8,629 right, 7,311 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | capture-aware observer | 12.84% [12.11%, 13.57%] | 2.98% | +2.05 [+1.61, +2.50] | - | 15,940 (2,046 right, 13,894 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W2mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 13.44% [12.69%, 14.26%] | 3.04% | +2.65 [+2.15, +3.18] | - | 15,940 (2,142 right, 13,798 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | naive observer | 10.37% [9.60%, 11.22%] | 2.70% | - | - | 7,872 (816 right, 7,056 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 19.92% [17.87%, 22.14%] | 2.84% | +9.55 [+7.12, +12.23] | - | 7,872 (1,568 right, 6,304 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | rate-aware observer, counts fitted per workload | 75.67% [72.86%, 78.29%] | 2.70% | +65.31 [+62.34, +68.08] | - | 7,872 (5,957 right, 1,915 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | capture-aware observer | 15.99% [14.97%, 17.00%] | 4.60% | +5.63 [+5.05, +6.22] | - | 7,872 (1,259 right, 6,613 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W2mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 17.84% [16.65%, 19.02%] | 4.76% | +7.47 [+6.72, +8.19] | - | 7,872 (1,404 right, 6,468 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | naive observer | 17.38% [16.83%, 17.98%] | 1.75% | - | - | 16,201 (2,816 right, 13,385 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 12.33% [10.77%, 13.94%] | 1.75% | -5.05 [-6.41, -3.67] | - | 16,201 (1,998 right, 14,203 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | rate-aware observer, counts fitted per workload | 15.35% [14.33%, 16.37%] | 1.75% | -2.03 [-3.06, -0.92] | - | 16,201 (2,487 right, 13,714 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | capture-aware observer | 28.74% [28.08%, 29.38%] | 3.83% | +11.36 [+10.72, +11.98] | - | 16,201 (4,656 right, 11,545 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 30.38% [29.73%, 31.06%] | 3.93% | +13.00 [+12.38, +13.63] | - | 16,201 (4,922 right, 11,279 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | naive observer | 42.01% [41.18%, 42.86%] | 3.59% | - | - | 7,996 (3,359 right, 4,637 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | rate-aware observer, Poisson counts (misspecified) | 24.60% [22.48%, 26.64%] | 3.59% | -17.41 [-19.22, -15.54] | - | 7,996 (1,967 right, 6,029 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | rate-aware observer, counts fitted per workload | 35.76% [34.25%, 37.29%] | 3.59% | -6.25 [-7.91, -4.55] | - | 7,996 (2,859 right, 5,137 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | capture-aware observer | 69.72% [68.80%, 70.68%] | 13.85% | +27.71 [+26.69, +28.71] | - | 7,996 (5,575 right, 2,421 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3 | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 72.70% [71.84%, 73.53%] | 14.27% | +30.69 [+29.70, +31.73] | - | 7,996 (5,813 right, 2,183 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | naive observer | 20.74% [20.08%, 21.38%] | 1.41% | - | - | 16,201 (3,360 right, 12,841 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 12.87% [10.59%, 15.26%] | 1.41% | -7.87 [-9.99, -5.56] | - | 16,201 (2,085 right, 14,116 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer, counts fitted per workload | 17.46% [15.28%, 19.59%] | 1.41% | -3.28 [-5.27, -1.12] | - | 16,201 (2,828 right, 13,373 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | capture-aware observer | 34.13% [33.34%, 34.89%] | 2.37% | +13.39 [+12.71, +14.08] | - | 16,201 (5,529 right, 10,672 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 36.22% [35.49%, 36.95%] | 2.44% | +15.48 [+14.76, +16.19] | - | 16,201 (5,868 right, 10,333 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | naive observer | 60.61% [59.60%, 61.69%] | 1.92% | - | - | 7,996 (4,846 right, 3,150 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer, Poisson counts (misspecified) | 20.47% [17.39%, 23.44%] | 1.92% | -40.13 [-43.02, -37.17] | - | 7,996 (1,637 right, 6,359 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | rate-aware observer, counts fitted per workload | 35.72% [32.87%, 38.52%] | 1.92% | -24.89 [-27.50, -22.30] | - | 7,996 (2,856 right, 5,140 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | capture-aware observer | 88.98% [88.28%, 89.70%] | 5.25% | +28.38 [+27.35, +29.33] | - | 7,996 (7,115 right, 881 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W3mis | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 90.60% [89.95%, 91.26%] | 5.58% | +29.99 [+28.96, +30.98] | - | 7,996 (7,244 right, 752 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | naive observer | 98.36% [97.18%, 99.46%] | 1.49% | - | 19.67% | 15,829 (15,569 right, 260 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer, Poisson counts (misspecified) | 98.21% [96.81%, 99.46%] | 1.49% | -0.15 [-0.36, +0.03] | 19.64% | 15,829 (15,546 right, 283 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer, counts fitted per workload | 98.21% [96.83%, 99.46%] | 1.49% | -0.15 [-0.36, +0.03] | 19.64% | 15,829 (15,546 right, 283 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 86.37% [85.45%, 87.25%] | 2.54% | -11.98 [-12.64, -11.32] | 17.27% | 15,829 (13,672 right, 2,157 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 84.28% [83.42%, 85.16%] | 2.62% | -14.08 [-14.79, -13.29] | 16.86% | 15,829 (13,341 right, 2,488 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | naive observer | 98.99% [98.16%, 99.66%] | 2.06% | - | 19.80% | 7,816 (7,737 right, 79 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer, Poisson counts (misspecified) | 98.22% [96.74%, 99.48%] | 2.06% | -0.77 [-1.39, -0.26] | 19.64% | 7,816 (7,677 right, 139 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | rate-aware observer, counts fitted per workload | 98.22% [96.76%, 99.46%] | 2.06% | -0.77 [-1.39, -0.23] | 19.64% | 7,816 (7,677 right, 139 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-aware observer | 99.56% [99.23%, 99.83%] | 5.76% | +0.58 [+0.14, +1.10] | 19.91% | 7,816 (7,782 right, 34 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | addr_share 5, decoys unmatched | R = 1 | capture-distinct oracle (upper bound: told capture membership) | 99.55% [99.29%, 99.77%] | 6.12% | +0.56 [+0.04, +1.18] | 19.91% | 7,816 (7,781 right, 35 wrong; 400 runs) | unstable |


## Capture inference

Captures the capture-aware observer inferred from the wire, against the true captures: the inferred captures of three packets, and those that are exactly one true capture, over every run.

| Setting | Cell | Inferred | True | Inferred with three packets | Exactly one true capture |
|---|---|---|---|---|---|
| W0 | R = 1 | 8,265,535 | 8,265,533 | 8,265,531 | 4,977,072 |
| W0 | R = 100 | 852,011 | 852,011 | 852,011 | 525,667 |
| W1 | R = 1 | 8,256,882 | 8,256,881 | 8,256,880 | 3,847,830 |
| W1 | R = 100 | 851,522 | 851,521 | 851,520 | 405,038 |
| W1mis | R = 1 | 8,263,435 | 8,263,434 | 8,263,433 | 3,852,751 |
| W2 | R = 1 | 8,264,084 | 8,264,084 | 8,264,084 | 3,706,251 |
| W2 | R = 100 | 851,210 | 851,210 | 851,210 | 391,158 |
| W2mis | R = 1 | 8,250,596 | 8,250,594 | 8,250,592 | 3,688,271 |
| W3 | R = 1 | 8,376,442 | 8,376,440 | 8,376,438 | 4,673,982 |
| W3 | R = 100 | 358,077 | 358,077 | 358,077 | 290,900 |
| W3mis | R = 1 | 8,267,323 | 8,267,321 | 8,267,319 | 4,974,172 |
| W3mis | R = 100 | 605,216 | 605,216 | 605,216 | 408,548 |
| addr_share 5, decoys unmatched | R = 1 | 8,265,535 | 8,265,533 | 8,265,531 | 4,778,460 |
