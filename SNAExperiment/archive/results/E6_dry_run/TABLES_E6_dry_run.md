DRY RUN on model seeds. These are not results of E6.

# Experiment E6

## K = 1: each observer, no grouping given

Lead: the observer's rate minus the naive observer's on the same records, in points.

| Cell | Observer | Rate | Chance | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|
| W0, control: no mechanism, posting every 120 s | naive observer | 4.53% [3.92%, 5.24%] | 1.10% | - | 8,007 (363 right, 7,644 wrong; 40 runs) | stable |
| W0, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 3.66% [2.92%, 4.44%] | 1.10% | -0.87 [-1.50, -0.31] | 8,007 (293 right, 7,714 wrong; 40 runs) | stable |
| W0, control: no mechanism, posting every 120 s | capture-aware observer | 4.73% [4.12%, 5.41%] | 1.26% | +0.20 [-0.23, +0.59] | 8,007 (379 right, 7,628 wrong; 40 runs) | stable |
| W0, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 4.91% [4.29%, 5.53%] | 1.27% | +0.37 [-0.06, +0.81] | 8,007 (393 right, 7,614 wrong; 40 runs) | stable |
| W0, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 3.33% [2.65%, 4.05%] | 1.10% | -1.20 [-1.90, -0.49] | 8,007 (267 right, 7,740 wrong; 40 runs) | stable |
| W0, rule 1 with skip, hourly batch | naive observer | 2.95% [1.99%, 3.94%] | 0.99% | - | 7,994 (236 right, 7,758 wrong; 40 runs) | stable |
| W0, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 2.29% [1.21%, 3.49%] | 0.99% | -0.66 [-1.32, +0.00] | 7,994 (183 right, 7,811 wrong; 40 runs) | stable |
| W0, rule 1 with skip, hourly batch | capture-aware observer | 2.74% [1.80%, 3.78%] | 0.99% | -0.21 [-0.65, +0.28] | 7,994 (219 right, 7,775 wrong; 40 runs) | stable |
| W0, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.88% [1.80%, 4.02%] | 0.99% | -0.08 [-0.63, +0.56] | 7,994 (230 right, 7,764 wrong; 40 runs) | stable |
| W0, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.30% [1.44%, 3.26%] | 0.99% | -0.65 [-1.52, +0.14] | 7,994 (184 right, 7,810 wrong; 40 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 2.69% [1.77%, 3.66%] | 0.99% | - | 7,994 (215 right, 7,779 wrong; 40 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 2.10% [1.14%, 3.15%] | 0.99% | -0.59 [-1.25, +0.09] | 7,994 (168 right, 7,826 wrong; 40 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 2.69% [1.84%, 3.66%] | 0.99% | +0.00 [-0.67, +0.60] | 7,994 (215 right, 7,779 wrong; 40 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.58% [1.72%, 3.53%] | 0.99% | -0.11 [-0.40, +0.15] | 7,994 (206 right, 7,788 wrong; 40 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.26% [1.40%, 3.16%] | 0.99% | -0.43 [-1.19, +0.30] | 7,994 (181 right, 7,813 wrong; 40 runs) | stable |
| low, control: no mechanism, posting every 120 s | naive observer | 11.60% [10.42%, 12.76%] | 3.14% | - | 4,036 (468 right, 3,568 wrong; 40 runs) | stable |
| low, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 11.50% [10.11%, 12.85%] | 3.14% | -0.10 [-1.03, +0.92] | 4,036 (464 right, 3,572 wrong; 40 runs) | stable |
| low, control: no mechanism, posting every 120 s | capture-aware observer | 13.01% [11.97%, 14.07%] | 4.44% | +1.41 [+0.53, +2.30] | 4,036 (525 right, 3,511 wrong; 40 runs) | stable |
| low, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 12.74% [11.70%, 13.76%] | 4.45% | +1.14 [+0.30, +1.98] | 4,036 (514 right, 3,522 wrong; 40 runs) | stable |
| low, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 7.88% [6.47%, 9.44%] | 3.14% | -3.72 [-5.16, -2.17] | 4,036 (318 right, 3,718 wrong; 40 runs) | stable |
| low, rule 1 with skip, hourly batch | naive observer | 4.05% [3.12%, 5.11%] | 1.00% | - | 4,027 (163 right, 3,864 wrong; 40 runs) | stable |
| low, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 3.10% [2.04%, 4.36%] | 1.00% | -0.94 [-1.97, +0.28] | 4,027 (125 right, 3,902 wrong; 40 runs) | stable |
| low, rule 1 with skip, hourly batch | capture-aware observer | 5.14% [4.12%, 6.20%] | 1.02% | +1.09 [+0.42, +1.77] | 4,027 (207 right, 3,820 wrong; 40 runs) | stable |
| low, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.72% [3.64%, 5.75%] | 1.03% | +0.67 [-0.08, +1.42] | 4,027 (190 right, 3,837 wrong; 40 runs) | stable |
| low, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 4.15% [3.14%, 5.35%] | 1.00% | +0.10 [-1.28, +1.48] | 4,027 (167 right, 3,860 wrong; 40 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | naive observer | 10.21% [9.17%, 11.30%] | 1.36% | - | 4,036 (412 right, 3,624 wrong; 40 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | rate-aware observer, counts fitted per cell | 9.02% [7.76%, 10.23%] | 1.36% | -1.19 [-2.12, -0.34] | 4,036 (364 right, 3,672 wrong; 40 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | capture-aware observer | 10.26% [9.36%, 11.14%] | 1.84% | +0.05 [-0.60, +0.64] | 4,036 (414 right, 3,622 wrong; 40 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | capture-distinct oracle (upper bound: told capture membership) | 10.31% [9.35%, 11.39%] | 1.84% | +0.10 [-0.67, +0.79] | 4,036 (416 right, 3,620 wrong; 40 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | baseline observer (packet count against the address's own long-run rate) | 6.76% [5.77%, 7.74%] | 1.36% | -3.44 [-4.52, -2.33] | 4,036 (273 right, 3,763 wrong; 40 runs) | stable |
| low, rule 1 without skip, hourly batch | naive observer | 3.97% [2.93%, 5.12%] | 1.00% | - | 4,027 (160 right, 3,867 wrong; 40 runs) | stable |
| low, rule 1 without skip, hourly batch | rate-aware observer, counts fitted per cell | 2.81% [2.01%, 3.74%] | 1.00% | -1.17 [-1.95, -0.40] | 4,027 (113 right, 3,914 wrong; 40 runs) | stable |
| low, rule 1 without skip, hourly batch | capture-aware observer | 4.30% [3.26%, 5.46%] | 1.02% | +0.32 [-0.45, +1.11] | 4,027 (173 right, 3,854 wrong; 40 runs) | stable |
| low, rule 1 without skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.49% [3.43%, 5.59%] | 1.02% | +0.52 [-0.12, +1.19] | 4,027 (181 right, 3,846 wrong; 40 runs) | stable |
| low, rule 1 without skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 3.40% [2.32%, 4.66%] | 1.00% | -0.57 [-1.73, +0.57] | 4,027 (137 right, 3,890 wrong; 40 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 4.20% [3.22%, 5.22%] | 1.00% | - | 4,027 (169 right, 3,858 wrong; 40 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 3.40% [2.13%, 4.91%] | 1.00% | -0.79 [-2.02, +0.69] | 4,027 (137 right, 3,890 wrong; 40 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 4.25% [3.24%, 5.37%] | 1.00% | +0.05 [-0.55, +0.70] | 4,027 (171 right, 3,856 wrong; 40 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.27% [3.34%, 5.26%] | 1.00% | +0.07 [-0.38, +0.49] | 4,027 (172 right, 3,855 wrong; 40 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 4.25% [3.20%, 5.42%] | 1.00% | +0.05 [-1.38, +1.51] | 4,027 (171 right, 3,856 wrong; 40 runs) | stable |
| sess, control: no mechanism, posting every 120 s | naive observer | 12.77% [10.49%, 15.03%] | 1.38% | - | 8,168 (1,043 right, 7,125 wrong; 40 runs) | stable |
| sess, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 33.59% [29.96%, 36.77%] | 1.38% | +20.83 [+17.34, +23.89] | 8,168 (2,744 right, 5,424 wrong; 40 runs) | stable |
| sess, control: no mechanism, posting every 120 s | capture-aware observer | 13.01% [10.70%, 15.32%] | 1.61% | +0.24 [-0.14, +0.61] | 8,168 (1,063 right, 7,105 wrong; 40 runs) | stable |
| sess, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 12.89% [10.81%, 15.02%] | 1.62% | +0.12 [-0.35, +0.60] | 8,168 (1,053 right, 7,115 wrong; 40 runs) | stable |
| sess, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 21.65% [19.12%, 24.16%] | 1.38% | +8.88 [+7.20, +10.62] | 8,168 (1,768 right, 6,400 wrong; 40 runs) | stable |
| sess, rule 1 with skip, hourly batch | naive observer | 4.95% [3.05%, 7.31%] | 0.99% | - | 8,074 (400 right, 7,674 wrong; 40 runs) | stable |
| sess, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 28.55% [25.25%, 31.86%] | 0.99% | +23.59 [+20.23, +26.91] | 8,074 (2,305 right, 5,769 wrong; 40 runs) | stable |
| sess, rule 1 with skip, hourly batch | capture-aware observer | 5.19% [2.93%, 7.95%] | 1.00% | +0.24 [-0.28, +0.89] | 8,074 (419 right, 7,655 wrong; 40 runs) | stable |
| sess, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.64% [2.61%, 7.10%] | 1.00% | -0.31 [-1.08, +0.25] | 8,074 (375 right, 7,699 wrong; 40 runs) | stable |
| sess, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 19.88% [17.17%, 22.40%] | 0.99% | +14.92 [+11.83, +17.96] | 8,074 (1,605 right, 6,469 wrong; 40 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 4.78% [2.74%, 7.03%] | 0.99% | - | 8,074 (386 right, 7,688 wrong; 40 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 28.51% [25.03%, 31.83%] | 0.99% | +23.73 [+20.37, +27.12] | 8,074 (2,302 right, 5,772 wrong; 40 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 5.16% [2.85%, 7.74%] | 0.99% | +0.38 [+0.00, +0.96] | 8,074 (417 right, 7,657 wrong; 40 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.90% [2.86%, 7.14%] | 0.99% | +0.12 [+0.00, +0.38] | 8,074 (396 right, 7,678 wrong; 40 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 20.09% [17.42%, 22.62%] | 0.99% | +15.31 [+12.21, +18.27] | 8,074 (1,622 right, 6,452 wrong; 40 runs) | stable |


## K > 1: each observer's K-record attacker

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The capture-aware observer and the oracle require the K records to come from K distinct captures of the named address.

| K | Grouping | Purity | Stride | Cell | Observer | Rate | Chance | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | naive observer | 13.38% [12.12%, 14.60%] | 1.41% | - | 1,585 (212 right, 1,373 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 10.16% [8.41%, 11.85%] | 1.41% | -3.22 [-5.04, -1.38] | 1,585 (161 right, 1,424 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | capture-aware observer | 29.40% [26.90%, 32.19%] | 2.31% | +16.03 [+13.82, +18.56] | 1,585 (466 right, 1,119 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 33.19% [30.68%, 35.77%] | 2.38% | +19.81 [+17.29, +22.43] | 1,585 (526 right, 1,059 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 3.60% [2.79%, 4.42%] | 1.41% | -9.78 [-11.01, -8.51] | 1,585 (57 right, 1,528 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | naive observer | 51.92% [49.02%, 54.94%] | 1.93% | - | 780 (405 right, 375 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 40.64% [35.43%, 45.75%] | 1.93% | -11.28 [-15.81, -6.35] | 780 (317 right, 463 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | capture-aware observer | 89.23% [87.25%, 91.22%] | 4.96% | +37.31 [+33.93, +40.49] | 780 (696 right, 84 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 90.64% [88.59%, 92.51%] | 5.24% | +38.72 [+35.31, +41.97] | 780 (707 right, 73 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 7.18% [5.73%, 8.63%] | 1.93% | -44.74 [-47.51, -41.74] | 780 (56 right, 724 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | naive observer | 2.84% [1.89%, 3.86%] | 0.99% | - | 1,583 (45 right, 1,538 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 2.34% [1.29%, 3.43%] | 0.99% | -0.51 [-1.22, +0.19] | 1,583 (37 right, 1,546 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | capture-aware observer | 2.40% [1.53%, 3.38%] | 0.99% | -0.44 [-1.52, +0.70] | 1,583 (38 right, 1,545 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.21% [1.39%, 3.02%] | 0.99% | -0.63 [-1.78, +0.44] | 1,583 (35 right, 1,548 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.40% [1.46%, 3.50%] | 0.99% | -0.44 [-1.42, +0.51] | 1,583 (38 right, 1,545 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | naive observer | 3.07% [1.93%, 4.29%] | 0.99% | - | 782 (24 right, 758 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 2.56% [1.29%, 4.04%] | 0.99% | -0.51 [-1.68, +0.76] | 782 (20 right, 762 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | capture-aware observer | 7.16% [5.52%, 8.78%] | 0.99% | +4.09 [+2.74, +5.48] | 782 (56 right, 726 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 6.01% [4.47%, 7.61%] | 1.00% | +2.94 [+1.26, +4.74] | 782 (47 right, 735 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.17% [1.03%, 3.48%] | 0.99% | -0.90 [-2.32, +0.51] | 782 (17 right, 765 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 2.72% [1.77%, 3.73%] | 0.99% | - | 1,583 (43 right, 1,540 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 2.21% [1.27%, 3.28%] | 0.99% | -0.51 [-1.27, +0.25] | 1,583 (35 right, 1,548 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 2.27% [1.53%, 2.98%] | 0.99% | -0.44 [-1.57, +0.63] | 1,583 (36 right, 1,547 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 1.45% [0.77%, 2.16%] | 0.99% | -1.26 [-2.27, -0.19] | 1,583 (23 right, 1,560 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.40% [1.53%, 3.40%] | 0.99% | -0.32 [-1.26, +0.63] | 1,583 (38 right, 1,545 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 2.94% [1.68%, 4.30%] | 0.99% | - | 782 (23 right, 759 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 2.56% [1.30%, 3.94%] | 0.99% | -0.38 [-1.52, +0.64] | 782 (20 right, 762 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 2.17% [1.15%, 3.26%] | 0.99% | -0.77 [-2.04, +0.52] | 782 (17 right, 765 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 1.92% [1.02%, 2.98%] | 0.99% | -1.02 [-2.44, +0.39] | 782 (15 right, 767 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.30% [1.16%, 3.67%] | 0.99% | -0.64 [-2.05, +0.79] | 782 (18 right, 764 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | naive observer | 99.37% [98.84%, 99.87%] | 69.04% | - | 790 (785 right, 5 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 98.99% [98.21%, 99.62%] | 69.04% | -0.38 [-0.87, +0.00] | 790 (782 right, 8 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | capture-aware observer | 99.87% [99.61%, 100.00%] | 91.60% | +0.51 [+0.13, +1.02] | 790 (789 right, 1 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 100.00% [100.00%, 100.00%] | 91.60% | +0.63 [+0.13, +1.15] | 790 (790 right, 0 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 87.72% [85.38%, 90.09%] | 69.04% | -11.65 [-13.88, -9.47] | 790 (693 right, 97 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | naive observer | 100.00% [100.00%, 100.00%] | 99.49% | - | 389 (389 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 100.00% [100.00%, 100.00%] | 99.49% | +0.00 [+0.00, +0.00] | 389 (389 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | capture-aware observer | 100.00% [100.00%, 100.00%] | 100.00% | +0.00 [+0.00, +0.00] | 389 (389 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 100.00% [100.00%, 100.00%] | 100.00% | +0.00 [+0.00, +0.00] | 389 (389 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 99.74% [99.23%, 100.00%] | 99.49% | -0.26 [-0.78, +0.00] | 389 (388 right, 1 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | naive observer | 18.99% [15.82%, 22.36%] | 1.02% | - | 790 (150 right, 640 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 8.35% [5.22%, 12.55%] | 1.02% | -10.63 [-14.10, -6.83] | 790 (66 right, 724 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | capture-aware observer | 11.65% [9.33%, 14.10%] | 1.14% | -7.34 [-9.99, -4.81] | 790 (92 right, 698 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 11.01% [8.85%, 13.23%] | 1.15% | -7.97 [-11.13, -4.92] | 790 (87 right, 703 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 8.99% [7.07%, 10.94%] | 1.02% | -10.00 [-13.02, -7.29] | 790 (71 right, 719 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | naive observer | 49.35% [43.93%, 54.69%] | 1.06% | - | 387 (191 right, 196 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 14.21% [9.39%, 20.20%] | 1.06% | -35.14 [-41.18, -28.72] | 387 (55 right, 332 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | capture-aware observer | 37.21% [32.11%, 42.07%] | 1.32% | -12.14 [-17.49, -6.77] | 387 (144 right, 243 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 37.73% [32.64%, 42.75%] | 1.32% | -11.63 [-16.67, -6.79] | 387 (146 right, 241 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 22.48% [19.23%, 25.91%] | 1.05% | -26.87 [-32.81, -20.41] | 387 (87 right, 300 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | naive observer | 86.58% [84.12%, 88.92%] | 4.65% | - | 790 (684 right, 106 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | rate-aware observer, counts fitted per cell | 78.48% [72.44%, 83.73%] | 4.65% | -8.10 [-13.34, -3.52] | 790 (620 right, 170 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | capture-aware observer | 90.00% [88.10%, 91.90%] | 21.74% | +3.42 [+0.65, +6.17] | 790 (711 right, 79 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | capture-distinct oracle (upper bound: told capture membership) | 90.38% [88.12%, 92.38%] | 22.18% | +3.80 [+1.03, +6.48] | 790 (714 right, 76 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | baseline observer (packet count against the address's own long-run rate) | 40.76% [36.93%, 44.97%] | 4.64% | -45.82 [-50.13, -41.40] | 790 (322 right, 468 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | naive observer | 100.00% [100.00%, 100.00%] | 21.59% | - | 389 (389 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | rate-aware observer, counts fitted per cell | 99.23% [98.25%, 100.00%] | 21.59% | -0.77 [-1.81, +0.00] | 389 (386 right, 3 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | capture-aware observer | 100.00% [100.00%, 100.00%] | 85.93% | +0.00 [+0.00, +0.00] | 389 (389 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | capture-distinct oracle (upper bound: told capture membership) | 100.00% [100.00%, 100.00%] | 86.11% | +0.00 [+0.00, +0.00] | 389 (389 right, 0 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | baseline observer (packet count against the address's own long-run rate) | 88.43% [85.50%, 91.26%] | 21.53% | -11.57 [-14.47, -8.61] | 389 (344 right, 45 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | naive observer | 22.28% [19.16%, 25.44%] | 1.01% | - | 790 (176 right, 614 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | rate-aware observer, counts fitted per cell | 10.63% [7.94%, 13.57%] | 1.01% | -11.65 [-15.34, -8.42] | 790 (84 right, 706 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | capture-aware observer | 7.85% [5.93%, 9.85%] | 1.11% | -14.43 [-17.56, -11.29] | 790 (62 right, 728 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 7.97% [5.89%, 10.21%] | 1.11% | -14.30 [-17.91, -10.68] | 790 (63 right, 727 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 10.25% [8.34%, 12.42%] | 1.01% | -12.03 [-14.80, -9.16] | 790 (81 right, 709 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | naive observer | 60.21% [54.17%, 66.15%] | 1.04% | - | 387 (233 right, 154 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | rate-aware observer, counts fitted per cell | 25.84% [19.01%, 32.99%] | 1.04% | -34.37 [-42.31, -25.93] | 387 (100 right, 287 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | capture-aware observer | 30.23% [26.34%, 34.62%] | 1.24% | -29.97 [-35.57, -24.48] | 387 (117 right, 270 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 27.91% [23.64%, 32.80%] | 1.24% | -32.30 [-37.92, -27.08] | 387 (108 right, 279 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 30.75% [25.78%, 35.49%] | 1.04% | -29.46 [-36.29, -22.92] | 387 (119 right, 268 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 19.11% [15.94%, 22.67%] | 1.01% | - | 790 (151 right, 639 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 7.85% [4.80%, 11.95%] | 1.01% | -11.27 [-14.67, -7.88] | 790 (62 right, 728 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 5.32% [3.70%, 7.04%] | 1.05% | -13.80 [-17.47, -10.21] | 790 (42 right, 748 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 5.57% [3.90%, 7.41%] | 1.02% | -13.54 [-16.83, -10.49] | 790 (44 right, 746 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 9.49% [7.40%, 11.77%] | 1.01% | -9.62 [-12.82, -6.65] | 790 (75 right, 715 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 49.87% [44.58%, 54.81%] | 1.04% | - | 387 (193 right, 194 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 14.21% [9.32%, 20.10%] | 1.04% | -35.66 [-41.07, -29.32] | 387 (55 right, 332 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 11.89% [8.33%, 15.45%] | 1.11% | -37.98 [-43.86, -32.01] | 387 (46 right, 341 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 8.79% [6.12%, 11.57%] | 1.05% | -41.09 [-45.77, -36.18] | 387 (34 right, 353 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 22.48% [18.96%, 25.92%] | 1.04% | -27.39 [-32.91, -21.19] | 387 (87 right, 300 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | naive observer | 12.03% [9.73%, 14.23%] | 1.96% | - | 1,613 (194 right, 1,419 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 51.77% [45.68%, 57.46%] | 1.96% | +39.74 [+33.63, +45.72] | 1,613 (835 right, 778 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | capture-aware observer | 12.96% [10.42%, 15.59%] | 2.85% | +0.93 [-0.57, +2.51] | 1,613 (209 right, 1,404 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 13.70% [11.27%, 16.09%] | 2.90% | +1.67 [+0.26, +3.10] | 1,613 (221 right, 1,392 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 23.62% [21.08%, 26.12%] | 1.96% | +11.59 [+9.61, +13.55] | 1,613 (381 right, 1,232 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | naive observer | 11.65% [9.07%, 14.25%] | 2.62% | - | 798 (93 right, 705 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 76.07% [68.56%, 82.68%] | 2.62% | +64.41 [+56.62, +71.98] | 798 (607 right, 191 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | capture-aware observer | 17.42% [13.67%, 21.11%] | 4.32% | +5.76 [+3.62, +7.97] | 798 (139 right, 659 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 20.30% [16.34%, 23.99%] | 4.45% | +8.65 [+6.30, +11.03] | 798 (162 right, 636 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 31.20% [28.02%, 34.01%] | 2.62% | +19.55 [+16.93, +22.32] | 798 (249 right, 549 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | naive observer | 4.32% [2.50%, 6.27%] | 1.00% | - | 1,599 (69 right, 1,530 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 29.39% [25.51%, 33.01%] | 1.00% | +25.08 [+21.38, +28.63] | 1,599 (470 right, 1,129 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | capture-aware observer | 5.32% [3.60%, 7.29%] | 1.01% | +1.00 [-0.69, +2.86] | 1,599 (85 right, 1,514 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.82% [3.04%, 6.84%] | 1.01% | +0.50 [-1.10, +2.01] | 1,599 (77 right, 1,522 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 21.01% [18.42%, 23.47%] | 0.99% | +16.70 [+13.78, +19.38] | 1,599 (336 right, 1,263 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | naive observer | 3.54% [1.78%, 5.73%] | 1.00% | - | 792 (28 right, 764 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 31.19% [26.44%, 35.94%] | 1.00% | +27.65 [+22.84, +32.44] | 792 (247 right, 545 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | capture-aware observer | 5.18% [3.18%, 7.45%] | 1.03% | +1.64 [+0.13, +3.32] | 792 (41 right, 751 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.17% [2.52%, 6.13%] | 1.03% | +0.63 [-0.91, +2.10] | 792 (33 right, 759 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 22.35% [19.34%, 25.18%] | 1.00% | +18.81 [+15.74, +21.68] | 792 (177 right, 615 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 4.19% [2.24%, 6.45%] | 0.99% | - | 1,599 (67 right, 1,532 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 29.46% [25.71%, 32.94%] | 0.99% | +25.27 [+21.53, +28.75] | 1,599 (471 right, 1,128 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 4.00% [2.23%, 6.03%] | 1.00% | -0.19 [-2.30, +2.00] | 1,599 (64 right, 1,535 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 3.81% [2.11%, 5.84%] | 1.00% | -0.38 [-2.00, +1.18] | 1,599 (61 right, 1,538 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 20.95% [18.20%, 23.59%] | 0.99% | +16.76 [+13.82, +19.56] | 1,599 (335 right, 1,264 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 3.54% [1.85%, 5.69%] | 1.00% | - | 792 (28 right, 764 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 31.44% [26.72%, 35.71%] | 1.00% | +27.90 [+23.22, +32.46] | 792 (249 right, 543 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 4.29% [2.40%, 6.31%] | 1.01% | +0.76 [-0.39, +1.84] | 792 (34 right, 758 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.04% [2.43%, 5.81%] | 1.00% | +0.51 [-1.13, +2.16] | 792 (32 right, 760 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 22.22% [19.48%, 25.15%] | 1.00% | +18.69 [+15.41, +22.06] | 792 (176 right, 616 wrong; 40 runs) | stable |


## Cells: windows, in flight and traffic

Per run, means over the runs. In flight over the scored window: the real device's own captures, its rule 1 decoys, and the decoy population (captures and rule 1 decoys of the decoy identities).

| Cell | Warm-up | Window | Real in flight | Device's rule 1 decoys in flight | Decoy population in flight | Real captures | Rule 1 decoys | Partial packets | Scored records | Runs |
|---|---|---|---|---|---|---|---|---|---|---|
| W0, control: no mechanism, posting every 120 s | 2617 s | 64.9 h | 0.990 | 0.000 | 99.59 | 204.9 | 0 | 0 | 200.2 | 40 |
| W0, rule 1 with skip, hourly batch | 6097 s | 64.9 h | 2.480 | 0.263 | 273.76 | 210.8 | 2151 | 0 | 199.8 | 40 |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | 6097 s | 64.9 h | 2.480 | 0.263 | 273.76 | 210.8 | 2151 | 70371 | 199.8 | 40 |
| low, control: no mechanism, posting every 120 s | 2617 s | 194.7 h | 0.167 | 0.000 | 16.62 | 101.4 | 0 | 0 | 100.9 | 40 |
| low, rule 1 with skip, hourly batch | 6097 s | 194.7 h | 0.420 | 0.627 | 103.78 | 102.4 | 15635 | 0 | 100.7 | 40 |
| low, rule 1 with skip, exact times (posting every 120 s) | 2617 s | 194.7 h | 0.167 | 0.250 | 41.82 | 101.4 | 15479 | 0 | 100.9 | 40 |
| low, rule 1 without skip, hourly batch | 6097 s | 194.7 h | 0.420 | 0.806 | 122.04 | 102.4 | 20008 | 0 | 100.7 | 40 |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | 6097 s | 194.7 h | 0.420 | 0.627 | 103.78 | 102.4 | 15635 | 77840 | 100.7 | 40 |
| sess, control: no mechanism, posting every 120 s | 2617 s | 64.9 h | 1.012 | 0.000 | 99.18 | 210.4 | 0 | 0 | 204.2 | 40 |
| sess, rule 1 with skip, hourly batch | 6097 s | 64.9 h | 2.497 | 0.305 | 284.68 | 212.8 | 3116 | 0 | 201.8 | 40 |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | 6097 s | 64.9 h | 2.497 | 0.305 | 284.68 | 212.8 | 3116 | 73218 | 201.8 | 40 |


## Capture inference

| Cell | Inferred | True | Inferred with three packets | Exactly one true capture |
|---|---|---|---|---|
| W0, control: no mechanism, posting every 120 s | 828,133 | 828,133 | 828,133 | 497,882 |
| W0, rule 1 with skip, hourly batch | 938,279 | 938,279 | 938,279 | 559,550 |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | 1,876,558 | 938,279 | 1,876,558 | 55,335 |
| low, control: no mechanism, posting every 120 s | 408,460 | 408,460 | 408,460 | 374,013 |
| low, rule 1 with skip, hourly batch | 1,037,872 | 1,037,872 | 1,037,872 | 942,872 |
| low, rule 1 with skip, exact times (posting every 120 s) | 1,027,638 | 1,027,637 | 1,027,636 | 933,050 |
| low, rule 1 without skip, hourly batch | 1,212,794 | 1,212,791 | 1,212,788 | 1,041,095 |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | 2,075,744 | 1,037,872 | 2,075,744 | 88,847 |
| sess, control: no mechanism, posting every 120 s | 825,192 | 825,192 | 825,192 | 372,164 |
| sess, rule 1 with skip, hourly batch | 976,244 | 976,243 | 976,242 | 470,391 |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | 1,952,486 | 976,243 | 1,952,486 | 47,472 |


## Regression guard

The W0 control (no mechanism) against the reference values of the K-record attacker at R = 1. The guard holds when the two intervals overlap.

| K | Reference | Control | Intervals overlap |
|---|---|---|---|
| 1 | 4.67% [4.21%, 5.18%] | 4.53% [3.92%, 5.24%] | yes |
| 5 | 13.05% [11.92%, 14.21%] | 13.38% [12.12%, 14.60%] | yes |
| 10 | 51.44% [49.54%, 53.42%] | 51.92% [49.02%, 54.94%] | yes |


## Cost

| Cell | Simulation, s per run | Scoring, s per run |
|---|---|---|
| W0, control: no mechanism, posting every 120 s | 1.7 | 0.9 |
| W0, rule 1 with skip, hourly batch | 2.1 | 0.8 |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | 2.1 | 1.2 |
| low, control: no mechanism, posting every 120 s | 0.7 | 0.6 |
| low, rule 1 with skip, hourly batch | 2.1 | 0.8 |
| low, rule 1 with skip, exact times (posting every 120 s) | 2.1 | 0.8 |
| low, rule 1 without skip, hourly batch | 2.5 | 1.0 |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | 2.3 | 1.3 |
| sess, control: no mechanism, posting every 120 s | 1.7 | 0.9 |
| sess, rule 1 with skip, hourly batch | 2.3 | 0.8 |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | 2.1 | 1.4 |
