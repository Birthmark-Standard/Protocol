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
| W0, batch only (hourly batch, no rule 1) | naive observer | 3.43% [2.27%, 4.67%] | 1.00% | - | 7,994 (274 right, 7,720 wrong; 40 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 1.54% [0.74%, 2.49%] | 1.00% | -1.89 [-2.81, -1.01] | 7,994 (123 right, 7,871 wrong; 40 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | capture-aware observer | 2.79% [1.87%, 3.81%] | 1.00% | -0.64 [-1.20, -0.12] | 7,994 (223 right, 7,771 wrong; 40 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 3.08% [1.95%, 4.26%] | 1.00% | -0.35 [-0.89, +0.12] | 7,994 (246 right, 7,748 wrong; 40 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 2.38% [1.46%, 3.35%] | 1.00% | -1.05 [-2.18, +0.00] | 7,994 (190 right, 7,804 wrong; 40 runs) | stable |
| low, batch only (hourly batch, no rule 1) | naive observer | 5.17% [4.15%, 6.17%] | 1.72% | - | 4,027 (208 right, 3,819 wrong; 40 runs) | stable |
| low, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 4.30% [3.37%, 5.15%] | 1.72% | -0.87 [-1.52, -0.22] | 4,027 (173 right, 3,854 wrong; 40 runs) | stable |
| low, batch only (hourly batch, no rule 1) | capture-aware observer | 5.09% [4.10%, 6.08%] | 1.91% | -0.07 [-0.54, +0.37] | 4,027 (205 right, 3,822 wrong; 40 runs) | stable |
| low, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 5.21% [4.21%, 6.24%] | 1.91% | +0.05 [-0.37, +0.46] | 4,027 (210 right, 3,817 wrong; 40 runs) | stable |
| low, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 4.10% [2.94%, 5.29%] | 1.72% | -1.07 [-2.22, +0.05] | 4,027 (165 right, 3,862 wrong; 40 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | naive observer | 4.53% [2.61%, 6.93%] | 1.12% | - | 8,074 (366 right, 7,708 wrong; 40 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 29.04% [25.58%, 32.47%] | 1.12% | +24.51 [+20.60, +27.77] | 8,074 (2,345 right, 5,729 wrong; 40 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | capture-aware observer | 4.77% [2.59%, 7.38%] | 1.16% | +0.24 [-0.28, +0.86] | 8,074 (385 right, 7,689 wrong; 40 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 4.48% [2.42%, 6.95%] | 1.16% | -0.05 [-0.51, +0.37] | 8,074 (362 right, 7,712 wrong; 40 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 16.03% [13.45%, 18.57%] | 1.12% | +11.49 [+8.80, +14.14] | 8,074 (1,294 right, 6,780 wrong; 40 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | naive observer | 3.08% [2.38%, 3.78%] | 0.99% | - | 4,027 (124 right, 3,903 wrong; 40 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | rate-aware observer, counts fitted per cell | 1.44% [0.63%, 2.46%] | 0.99% | -1.64 [-2.50, -0.62] | 4,027 (58 right, 3,969 wrong; 40 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | capture-aware observer | 3.23% [2.56%, 3.96%] | 0.99% | +0.15 [-0.23, +0.52] | 4,027 (130 right, 3,897 wrong; 40 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 3.18% [2.39%, 3.99%] | 0.99% | +0.10 [-0.32, +0.50] | 4,027 (128 right, 3,899 wrong; 40 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 3.13% [2.33%, 4.08%] | 0.99% | +0.05 [-0.80, +0.89] | 4,027 (126 right, 3,901 wrong; 40 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | naive observer | 11.65% [3.99%, 17.99%] | 1.40% | - | 8,694 (1,013 right, 7,681 wrong; 40 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 8.89% [3.18%, 13.90%] | 1.40% | -2.76 [-4.47, -1.05] | 8,694 (773 right, 7,921 wrong; 40 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | capture-aware observer | 11.72% [4.40%, 18.24%] | 1.64% | +0.07 [-0.19, +0.35] | 8,694 (1,019 right, 7,675 wrong; 40 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 11.88% [4.69%, 18.12%] | 1.65% | +0.23 [-0.01, +0.49] | 8,694 (1,033 right, 7,661 wrong; 40 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 9.63% [3.77%, 15.20%] | 1.40% | -2.02 [-4.44, +1.23] | 8,694 (837 right, 7,857 wrong; 40 runs) | stable |
| sessm, rule 1 with skip, hourly batch | naive observer | 10.49% [0.88%, 20.74%] | 0.99% | - | 8,760 (919 right, 7,841 wrong; 40 runs) | stable |
| sessm, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 7.76% [0.00%, 17.66%] | 0.99% | -2.73 [-5.05, -0.34] | 8,760 (680 right, 8,080 wrong; 40 runs) | stable |
| sessm, rule 1 with skip, hourly batch | capture-aware observer | 10.49% [0.94%, 21.21%] | 1.00% | +0.00 [+0.00, +0.00] | 8,760 (919 right, 7,841 wrong; 40 runs) | stable |
| sessm, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 10.09% [0.90%, 20.60%] | 1.00% | -0.40 [-0.90, +0.00] | 8,760 (884 right, 7,876 wrong; 40 runs) | stable |
| sessm, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 8.23% [1.65%, 14.98%] | 0.99% | -2.26 [-6.69, +1.78] | 8,760 (721 right, 8,039 wrong; 40 runs) | stable |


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
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | naive observer | 3.28% [2.23%, 4.37%] | 1.00% | - | 1,583 (52 right, 1,531 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 1.77% [1.01%, 2.64%] | 1.00% | -1.52 [-2.20, -0.89] | 1,583 (28 right, 1,555 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | capture-aware observer | 2.21% [1.45%, 2.97%] | 1.02% | -1.07 [-2.09, -0.13] | 1,583 (35 right, 1,548 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 2.21% [1.46%, 3.03%] | 1.02% | -1.07 [-2.19, +0.00] | 1,583 (35 right, 1,548 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 2.78% [1.77%, 3.87%] | 1.00% | -0.51 [-1.83, +0.71] | 1,583 (44 right, 1,539 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | naive observer | 3.71% [2.37%, 5.12%] | 1.01% | - | 782 (29 right, 753 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 1.15% [0.39%, 2.03%] | 1.01% | -2.56 [-3.72, -1.55] | 782 (9 right, 773 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | capture-aware observer | 7.16% [5.57%, 8.83%] | 1.04% | +3.45 [+1.91, +5.12] | 782 (56 right, 726 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 6.39% [4.71%, 8.11%] | 1.04% | +2.69 [+0.90, +4.37] | 782 (50 right, 732 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 2.30% [1.13%, 3.74%] | 1.01% | -1.41 [-3.06, +0.51] | 782 (18 right, 764 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | naive observer | 48.73% [44.69%, 52.40%] | 8.34% | - | 790 (385 right, 405 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 42.66% [37.77%, 47.50%] | 8.34% | -6.08 [-9.29, -2.75] | 790 (337 right, 453 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | capture-aware observer | 66.46% [62.80%, 69.94%] | 13.18% | +17.72 [+14.85, +20.60] | 790 (525 right, 265 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 66.58% [62.85%, 70.25%] | 13.21% | +17.85 [+14.99, +20.95] | 790 (526 right, 264 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 16.46% [13.49%, 19.50%] | 8.34% | -32.28 [-36.63, -28.28] | 790 (130 right, 660 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | naive observer | 95.35% [92.69%, 97.65%] | 42.90% | - | 387 (369 right, 18 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 91.47% [88.20%, 94.60%] | 42.90% | -3.88 [-6.28, -1.57] | 387 (354 right, 33 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | capture-aware observer | 99.48% [98.69%, 100.00%] | 64.67% | +4.13 [+2.05, +6.51] | 387 (385 right, 2 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 99.48% [98.69%, 100.00%] | 64.71% | +4.13 [+2.05, +6.46] | 387 (385 right, 2 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 70.54% [65.24%, 75.72%] | 42.90% | -24.81 [-31.01, -19.05] | 387 (273 right, 114 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | naive observer | 4.00% [2.20%, 6.03%] | 1.21% | - | 1,599 (64 right, 1,535 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 29.39% [25.84%, 32.66%] | 1.21% | +25.39 [+21.85, +29.13] | 1,599 (470 right, 1,129 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | capture-aware observer | 5.38% [3.47%, 7.22%] | 1.28% | +1.38 [-0.50, +3.13] | 1,599 (86 right, 1,513 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 4.69% [2.95%, 6.66%] | 1.28% | +0.69 [-0.70, +2.05] | 1,599 (75 right, 1,524 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 16.76% [14.24%, 19.23%] | 1.21% | +12.76 [+10.04, +15.57] | 1,599 (268 right, 1,331 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | naive observer | 3.16% [1.56%, 5.10%] | 1.32% | - | 792 (25 right, 767 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 32.32% [27.66%, 36.76%] | 1.32% | +29.17 [+24.53, +33.59] | 792 (256 right, 536 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | capture-aware observer | 4.55% [2.76%, 6.52%] | 1.42% | +1.39 [+0.00, +2.75] | 792 (36 right, 756 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 4.04% [2.18%, 6.30%] | 1.42% | +0.88 [-0.62, +2.37] | 792 (32 right, 760 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 18.31% [15.51%, 21.13%] | 1.32% | +15.15 [+12.22, +17.88] | 792 (145 right, 647 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | naive observer | 6.84% [5.07%, 8.72%] | 0.99% | - | 790 (54 right, 736 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | rate-aware observer, counts fitted per cell | 1.77% [0.38%, 3.86%] | 0.99% | -5.06 [-7.05, -3.06] | 790 (14 right, 776 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | capture-aware observer | 1.39% [0.64%, 2.24%] | 0.99% | -5.44 [-7.34, -3.68] | 790 (11 right, 779 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.28% [1.37%, 3.25%] | 0.99% | -4.56 [-6.61, -2.56] | 790 (18 right, 772 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 5.70% [4.44%, 7.05%] | 0.99% | -1.14 [-2.97, +0.64] | 790 (45 right, 745 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | naive observer | 11.89% [8.90%, 14.96%] | 0.99% | - | 387 (46 right, 341 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | rate-aware observer, counts fitted per cell | 2.33% [0.26%, 5.56%] | 0.99% | -9.56 [-13.09, -5.70] | 387 (9 right, 378 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | capture-aware observer | 3.10% [1.53%, 4.85%] | 0.99% | -8.79 [-12.14, -5.50] | 387 (12 right, 375 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 3.10% [1.55%, 4.91%] | 0.99% | -8.79 [-11.95, -5.67] | 387 (12 right, 375 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 8.01% [5.66%, 10.32%] | 0.99% | -3.88 [-7.99, +0.26] | 387 (31 right, 356 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | naive observer | 11.05% [3.69%, 17.34%] | 1.92% | - | 1,720 (190 right, 1,530 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 8.31% [2.75%, 13.22%] | 1.92% | -2.73 [-4.60, -0.88] | 1,720 (143 right, 1,577 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | capture-aware observer | 13.26% [6.26%, 18.99%] | 2.77% | +2.21 [+0.16, +4.23] | 1,720 (228 right, 1,492 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 14.83% [7.29%, 21.06%] | 2.82% | +3.78 [+2.28, +5.11] | 1,720 (255 right, 1,465 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 10.64% [5.05%, 16.40%] | 1.92% | -0.41 [-2.98, +3.11] | 1,720 (183 right, 1,537 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | naive observer | 10.94% [2.99%, 18.31%] | 2.54% | - | 850 (93 right, 757 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 7.65% [2.05%, 12.31%] | 2.54% | -3.29 [-5.94, -0.24] | 850 (65 right, 785 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | capture-aware observer | 15.88% [7.24%, 23.85%] | 4.18% | +4.94 [+2.08, +7.81] | 850 (135 right, 715 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 17.65% [9.90%, 23.97%] | 4.31% | +6.71 [+3.68, +9.78] | 850 (150 right, 700 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 15.06% [9.00%, 20.83%] | 2.54% | +4.12 [-0.28, +10.06] | 850 (128 right, 722 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | naive observer | 10.54% [0.80%, 21.95%] | 1.00% | - | 1,736 (183 right, 1,553 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 7.83% [0.00%, 16.65%] | 1.00% | -2.71 [-5.36, -0.06] | 1,736 (136 right, 1,600 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | capture-aware observer | 10.25% [1.70%, 19.72%] | 1.01% | -0.29 [-2.84, +2.34] | 1,736 (178 right, 1,558 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 9.22% [1.94%, 16.98%] | 1.01% | -1.32 [-5.16, +2.16] | 1,736 (160 right, 1,576 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 8.24% [1.59%, 15.53%] | 0.99% | -2.30 [-7.23, +1.89] | 1,736 (143 right, 1,593 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | naive observer | 10.14% [0.70%, 21.28%] | 1.00% | - | 858 (87 right, 771 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 7.81% [0.00%, 17.37%] | 1.00% | -2.33 [-4.95, +0.31] | 858 (67 right, 791 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | capture-aware observer | 10.02% [1.80%, 19.57%] | 1.02% | -0.12 [-2.16, +1.91] | 858 (86 right, 772 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 9.56% [2.02%, 18.17%] | 1.03% | -0.58 [-3.49, +2.30] | 858 (82 right, 776 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 8.62% [1.88%, 15.43%] | 1.00% | -1.52 [-5.99, +2.61] | 858 (74 right, 784 wrong; 40 runs) | stable |


## Which part does what

For each law: the control, the hourly batch alone, rule 1 with the batch, and rules 1 and 2 with the batch. The naive observer at K = 1, 5 and 10, and the baseline and fitted rate-aware observers at K = 1.


### W0

| Arm | Naive, K = 1 | Naive, K = 5 | Naive, K = 10 | Baseline, K = 1 | Fitted rate-aware, K = 1 |
|---|---|---|---|---|---|
| control: no mechanism, posting every 120 s | 4.53% [3.92%, 5.24%] | 13.38% [12.12%, 14.60%] | 51.92% [49.02%, 54.94%] | 3.33% [2.65%, 4.05%] | 3.66% [2.92%, 4.44%] |
| batch only (hourly batch, no rule 1) | 3.43% [2.27%, 4.67%] | 3.28% [2.23%, 4.37%] | 3.71% [2.37%, 5.12%] | 2.38% [1.46%, 3.35%] | 1.54% [0.74%, 2.49%] |
| rule 1 with skip, hourly batch | 2.95% [1.99%, 3.94%] | 2.84% [1.89%, 3.86%] | 3.07% [1.93%, 4.29%] | 2.30% [1.44%, 3.26%] | 2.29% [1.21%, 3.49%] |
| rules 1 and 2 (partial ratio 1.0), hourly batch | 2.69% [1.77%, 3.66%] | 2.72% [1.77%, 3.73%] | 2.94% [1.68%, 4.30%] | 2.26% [1.40%, 3.16%] | 2.10% [1.14%, 3.15%] |


### low

| Arm | Naive, K = 1 | Naive, K = 5 | Naive, K = 10 | Baseline, K = 1 | Fitted rate-aware, K = 1 |
|---|---|---|---|---|---|
| control: no mechanism, posting every 120 s | 11.60% [10.42%, 12.76%] | 99.37% [98.84%, 99.87%] | 100.00% [100.00%, 100.00%] | 7.88% [6.47%, 9.44%] | 11.50% [10.11%, 12.85%] |
| batch only (hourly batch, no rule 1) | 5.17% [4.15%, 6.17%] | 48.73% [44.69%, 52.40%] | 95.35% [92.69%, 97.65%] | 4.10% [2.94%, 5.29%] | 4.30% [3.37%, 5.15%] |
| rule 1 with skip, hourly batch | 4.05% [3.12%, 5.11%] | 18.99% [15.82%, 22.36%] | 49.35% [43.93%, 54.69%] | 4.15% [3.14%, 5.35%] | 3.10% [2.04%, 4.36%] |
| rules 1 and 2 (partial ratio 1.0), hourly batch | 4.20% [3.22%, 5.22%] | 19.11% [15.94%, 22.67%] | 49.87% [44.58%, 54.81%] | 4.25% [3.20%, 5.42%] | 3.40% [2.13%, 4.91%] |


### sess

| Arm | Naive, K = 1 | Naive, K = 5 | Naive, K = 10 | Baseline, K = 1 | Fitted rate-aware, K = 1 |
|---|---|---|---|---|---|
| control: no mechanism, posting every 120 s | 12.77% [10.49%, 15.03%] | 12.03% [9.73%, 14.23%] | 11.65% [9.07%, 14.25%] | 21.65% [19.12%, 24.16%] | 33.59% [29.96%, 36.77%] |
| batch only (hourly batch, no rule 1) | 4.53% [2.61%, 6.93%] | 4.00% [2.20%, 6.03%] | 3.16% [1.56%, 5.10%] | 16.03% [13.45%, 18.57%] | 29.04% [25.58%, 32.47%] |
| rule 1 with skip, hourly batch | 4.95% [3.05%, 7.31%] | 4.32% [2.50%, 6.27%] | 3.54% [1.78%, 5.73%] | 19.88% [17.17%, 22.40%] | 28.55% [25.25%, 31.86%] |
| rules 1 and 2 (partial ratio 1.0), hourly batch | 4.78% [2.74%, 7.03%] | 4.19% [2.24%, 6.45%] | 3.54% [1.85%, 5.69%] | 20.09% [17.42%, 22.62%] | 28.51% [25.03%, 31.83%] |


## Volume

Mean first-hop packets an hour per identity over the run's horizon (3 per transaction, plus its partial packets), for the real device and for a decoy identity, beside the transactions in flight over the scored window.

| Cell | Real device, packets an hour | Decoy identity, packets an hour | Real in flight | Device's rule 1 decoys in flight | Decoy population in flight |
|---|---|---|---|---|---|
| W0, control: no mechanism, posting every 120 s | 9.26 | 9.27 | 0.990 | 0.000 | 99.59 |
| W0, rule 1 with skip, hourly batch | 10.25 | 10.20 | 2.480 | 0.263 | 273.76 |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | 20.50 | 20.40 | 2.480 | 0.263 | 273.76 |
| low, control: no mechanism, posting every 120 s | 1.55 | 1.55 | 0.167 | 0.000 | 16.62 |
| low, rule 1 with skip, hourly batch | 3.89 | 3.89 | 0.420 | 0.627 | 103.78 |
| low, rule 1 with skip, exact times (posting every 120 s) | 3.88 | 3.89 | 0.167 | 0.250 | 41.82 |
| low, rule 1 without skip, hourly batch | 4.55 | 4.55 | 0.420 | 0.806 | 122.04 |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | 7.79 | 7.78 | 0.420 | 0.627 | 103.78 |
| sess, control: no mechanism, posting every 120 s | 9.51 | 9.23 | 1.012 | 0.000 | 99.18 |
| sess, rule 1 with skip, hourly batch | 10.50 | 10.62 | 2.497 | 0.305 | 284.68 |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | 20.99 | 21.23 | 2.497 | 0.305 | 284.68 |
| W0, batch only (hourly batch, no rule 1) | 9.26 | 9.27 | 2.480 | 0.000 | 248.85 |
| low, batch only (hourly batch, no rule 1) | 1.55 | 1.55 | 0.420 | 0.000 | 41.50 |
| sess, batch only (hourly batch, no rule 1) | 9.35 | 9.26 | 2.497 | 0.000 | 248.58 |
| low, rule 1 at 3 an hour with skip, hourly batch | 9.44 | 9.43 | 0.420 | 2.123 | 253.21 |
| sessm, control: no mechanism, posting every 120 s | 10.06 | 9.22 | 1.064 | 0.000 | 99.04 |
| sessm, rule 1 with skip, hourly batch | 11.49 | 10.59 | 2.718 | 0.338 | 284.00 |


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
| W0, batch only (hourly batch, no rule 1) | 6097 s | 64.9 h | 2.480 | 0.000 | 248.85 | 210.8 | 0 | 0 | 199.8 | 40 |
| low, batch only (hourly batch, no rule 1) | 6097 s | 194.7 h | 0.420 | 0.000 | 41.50 | 102.4 | 0 | 0 | 100.7 | 40 |
| sess, batch only (hourly batch, no rule 1) | 6097 s | 64.9 h | 2.497 | 0.000 | 248.58 | 212.8 | 0 | 0 | 201.8 | 40 |
| low, rule 1 at 3 an hour with skip, hourly batch | 6097 s | 194.7 h | 0.420 | 2.123 | 253.21 | 102.4 | 52583 | 0 | 100.7 | 40 |
| sessm, control: no mechanism, posting every 120 s | 2617 s | 64.9 h | 1.064 | 0.000 | 99.04 | 222.4 | 0 | 0 | 217.3 | 40 |
| sessm, rule 1 with skip, hourly batch | 6097 s | 64.9 h | 2.718 | 0.338 | 284.00 | 233.1 | 3101 | 0 | 219.0 | 40 |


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
| W0, batch only (hourly batch, no rule 1) | 852,227 | 852,227 | 852,227 | 512,318 |
| low, batch only (hourly batch, no rule 1) | 412,481 | 412,480 | 412,479 | 378,036 |
| sess, batch only (hourly batch, no rule 1) | 851,602 | 851,602 | 851,602 | 377,869 |
| low, rule 1 at 3 an hour with skip, hourly batch | 2,515,787 | 2,515,786 | 2,515,785 | 1,693,317 |
| sessm, control: no mechanism, posting every 120 s | 824,346 | 824,346 | 824,346 | 370,282 |
| sessm, rule 1 with skip, hourly batch | 974,453 | 974,452 | 974,451 | 472,553 |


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
| W0, batch only (hourly batch, no rule 1) | 1.4 | 0.7 |
| low, batch only (hourly batch, no rule 1) | 0.5 | 0.5 |
| sess, batch only (hourly batch, no rule 1) | 1.4 | 0.6 |
| low, rule 1 at 3 an hour with skip, hourly batch | 4.4 | 1.2 |
| sessm, control: no mechanism, posting every 120 s | 1.3 | 0.6 |
| sessm, rule 1 with skip, hourly batch | 1.7 | 0.8 |
