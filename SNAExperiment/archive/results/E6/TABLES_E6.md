# Experiment E6

## K = 1: each observer, no grouping given

Lead: the observer's rate minus the naive observer's on the same records, in points.

| Cell | Observer | Rate | Chance | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|
| W0, control: no mechanism, posting every 120 s | naive observer | 4.71% [4.47%, 4.93%] | 1.11% | - | 80,039 (3,766 right, 76,273 wrong; 400 runs) | stable |
| W0, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 4.70% [4.24%, 5.24%] | 1.11% | -0.00 [-0.43, +0.47] | 80,039 (3,764 right, 76,275 wrong; 400 runs) | stable |
| W0, control: no mechanism, posting every 120 s | capture-aware observer | 4.83% [4.60%, 5.06%] | 1.26% | +0.12 [+0.01, +0.23] | 80,039 (3,863 right, 76,176 wrong; 400 runs) | stable |
| W0, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 4.87% [4.65%, 5.07%] | 1.27% | +0.16 [+0.03, +0.30] | 80,039 (3,896 right, 76,143 wrong; 400 runs) | stable |
| W0, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 3.17% [2.96%, 3.39%] | 1.11% | -1.53 [-1.77, -1.30] | 80,039 (2,539 right, 77,500 wrong; 400 runs) | stable |
| W0, rule 1 with skip, hourly batch | naive observer | 2.30% [2.02%, 2.59%] | 0.99% | - | 79,930 (1,840 right, 78,090 wrong; 400 runs) | stable |
| W0, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 2.32% [1.88%, 2.82%] | 0.99% | +0.02 [-0.38, +0.46] | 79,930 (1,852 right, 78,078 wrong; 400 runs) | stable |
| W0, rule 1 with skip, hourly batch | capture-aware observer | 2.42% [2.13%, 2.71%] | 0.99% | +0.12 [-0.07, +0.29] | 79,930 (1,932 right, 77,998 wrong; 400 runs) | stable |
| W0, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.35% [2.06%, 2.66%] | 0.99% | +0.05 [-0.13, +0.24] | 79,930 (1,882 right, 78,048 wrong; 400 runs) | stable |
| W0, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.26% [1.98%, 2.55%] | 0.99% | -0.04 [-0.35, +0.26] | 79,930 (1,805 right, 78,125 wrong; 400 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 2.32% [2.04%, 2.62%] | 0.99% | - | 79,930 (1,858 right, 78,072 wrong; 400 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 2.35% [1.91%, 2.83%] | 0.99% | +0.03 [-0.36, +0.45] | 79,930 (1,878 right, 78,052 wrong; 400 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 2.39% [2.08%, 2.69%] | 0.99% | +0.07 [-0.11, +0.24] | 79,930 (1,912 right, 78,018 wrong; 400 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.36% [2.08%, 2.66%] | 0.99% | +0.04 [-0.05, +0.13] | 79,930 (1,889 right, 78,041 wrong; 400 runs) | stable |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.36% [2.06%, 2.66%] | 0.99% | +0.03 [-0.28, +0.36] | 79,930 (1,883 right, 78,047 wrong; 400 runs) | stable |
| low, control: no mechanism, posting every 120 s | naive observer | 12.40% [12.02%, 12.76%] | 3.16% | - | 39,980 (4,957 right, 35,023 wrong; 400 runs) | stable |
| low, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 12.13% [11.37%, 12.96%] | 3.16% | -0.27 [-0.97, +0.50] | 39,980 (4,850 right, 35,130 wrong; 400 runs) | stable |
| low, control: no mechanism, posting every 120 s | capture-aware observer | 12.93% [12.57%, 13.29%] | 4.45% | +0.53 [+0.23, +0.82] | 39,980 (5,169 right, 34,811 wrong; 400 runs) | stable |
| low, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 13.04% [12.66%, 13.42%] | 4.46% | +0.64 [+0.34, +0.94] | 39,980 (5,212 right, 34,768 wrong; 400 runs) | stable |
| low, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 7.76% [7.37%, 8.18%] | 3.16% | -4.64 [-5.11, -4.19] | 39,980 (3,101 right, 36,879 wrong; 400 runs) | stable |
| low, rule 1 with skip, hourly batch | naive observer | 5.10% [4.75%, 5.48%] | 1.00% | - | 39,936 (2,035 right, 37,901 wrong; 400 runs) | stable |
| low, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 4.36% [3.76%, 5.06%] | 1.00% | -0.74 [-1.30, -0.10] | 39,936 (1,740 right, 38,196 wrong; 400 runs) | stable |
| low, rule 1 with skip, hourly batch | capture-aware observer | 4.83% [4.48%, 5.20%] | 1.03% | -0.27 [-0.49, -0.04] | 39,936 (1,929 right, 38,007 wrong; 400 runs) | stable |
| low, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.83% [4.46%, 5.20%] | 1.03% | -0.27 [-0.52, -0.04] | 39,936 (1,928 right, 38,008 wrong; 400 runs) | stable |
| low, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 4.29% [3.97%, 4.61%] | 1.00% | -0.81 [-1.19, -0.45] | 39,936 (1,712 right, 38,224 wrong; 400 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | naive observer | 10.32% [9.96%, 10.67%] | 1.35% | - | 39,980 (4,124 right, 35,856 wrong; 400 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | rate-aware observer, counts fitted per cell | 9.45% [8.82%, 10.14%] | 1.35% | -0.86 [-1.42, -0.27] | 39,980 (3,780 right, 36,200 wrong; 400 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | capture-aware observer | 10.15% [9.82%, 10.47%] | 1.83% | -0.16 [-0.38, +0.05] | 39,980 (4,059 right, 35,921 wrong; 400 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | capture-distinct oracle (upper bound: told capture membership) | 10.32% [9.97%, 10.66%] | 1.84% | +0.00 [-0.24, +0.24] | 39,980 (4,124 right, 35,856 wrong; 400 runs) | stable |
| low, rule 1 with skip, exact times (posting every 120 s) | baseline observer (packet count against the address's own long-run rate) | 7.07% [6.75%, 7.43%] | 1.35% | -3.25 [-3.66, -2.82] | 39,980 (2,826 right, 37,154 wrong; 400 runs) | stable |
| low, rule 1 without skip, hourly batch | naive observer | 5.31% [4.95%, 5.70%] | 1.00% | - | 39,936 (2,122 right, 37,814 wrong; 400 runs) | stable |
| low, rule 1 without skip, hourly batch | rate-aware observer, counts fitted per cell | 4.69% [3.93%, 5.56%] | 1.00% | -0.62 [-1.34, +0.26] | 39,936 (1,873 right, 38,063 wrong; 400 runs) | stable |
| low, rule 1 without skip, hourly batch | capture-aware observer | 5.16% [4.80%, 5.54%] | 1.02% | -0.15 [-0.39, +0.08] | 39,936 (2,061 right, 37,875 wrong; 400 runs) | stable |
| low, rule 1 without skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 5.16% [4.81%, 5.52%] | 1.02% | -0.15 [-0.41, +0.08] | 39,936 (2,061 right, 37,875 wrong; 400 runs) | stable |
| low, rule 1 without skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 4.81% [4.48%, 5.16%] | 1.00% | -0.51 [-0.89, -0.11] | 39,936 (1,920 right, 38,016 wrong; 400 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 5.05% [4.69%, 5.42%] | 1.00% | - | 39,936 (2,018 right, 37,918 wrong; 400 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 4.36% [3.70%, 5.07%] | 1.00% | -0.69 [-1.30, -0.05] | 39,936 (1,743 right, 38,193 wrong; 400 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 5.02% [4.66%, 5.40%] | 1.00% | -0.04 [-0.21, +0.14] | 39,936 (2,004 right, 37,932 wrong; 400 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.99% [4.63%, 5.36%] | 1.00% | -0.07 [-0.18, +0.06] | 39,936 (1,992 right, 37,944 wrong; 400 runs) | stable |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 4.36% [4.04%, 4.70%] | 1.00% | -0.69 [-1.07, -0.30] | 39,936 (1,742 right, 38,194 wrong; 400 runs) | stable |
| sess, control: no mechanism, posting every 120 s | naive observer | 11.52% [10.76%, 12.26%] | 1.38% | - | 79,667 (9,174 right, 70,493 wrong; 400 runs) | stable |
| sess, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 33.28% [31.91%, 34.54%] | 1.38% | +21.76 [+20.44, +22.96] | 79,667 (26,512 right, 53,155 wrong; 400 runs) | stable |
| sess, control: no mechanism, posting every 120 s | capture-aware observer | 11.57% [10.82%, 12.32%] | 1.62% | +0.05 [-0.06, +0.16] | 79,667 (9,215 right, 70,452 wrong; 400 runs) | stable |
| sess, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 11.61% [10.86%, 12.31%] | 1.62% | +0.09 [-0.07, +0.26] | 79,667 (9,247 right, 70,420 wrong; 400 runs) | stable |
| sess, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 20.46% [19.73%, 21.18%] | 1.38% | +8.95 [+8.37, +9.54] | 79,667 (16,301 right, 63,366 wrong; 400 runs) | stable |
| sess, rule 1 with skip, hourly batch | naive observer | 4.91% [4.26%, 5.60%] | 0.99% | - | 79,681 (3,916 right, 75,765 wrong; 400 runs) | stable |
| sess, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 26.75% [25.23%, 28.23%] | 0.99% | +21.83 [+20.32, +23.35] | 79,681 (21,311 right, 58,370 wrong; 400 runs) | stable |
| sess, rule 1 with skip, hourly batch | capture-aware observer | 4.95% [4.26%, 5.65%] | 1.00% | +0.04 [-0.16, +0.23] | 79,681 (3,945 right, 75,736 wrong; 400 runs) | stable |
| sess, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.93% [4.29%, 5.65%] | 1.00% | +0.02 [-0.18, +0.21] | 79,681 (3,932 right, 75,749 wrong; 400 runs) | stable |
| sess, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 18.75% [17.89%, 19.65%] | 0.99% | +13.84 [+13.01, +14.72] | 79,681 (14,944 right, 64,737 wrong; 400 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 4.89% [4.20%, 5.57%] | 0.99% | - | 79,681 (3,893 right, 75,788 wrong; 400 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 26.67% [25.15%, 28.09%] | 0.99% | +21.79 [+20.32, +23.24] | 79,681 (21,253 right, 58,428 wrong; 400 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 4.75% [4.10%, 5.43%] | 0.99% | -0.13 [-0.35, +0.09] | 79,681 (3,786 right, 75,895 wrong; 400 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.78% [4.09%, 5.46%] | 0.99% | -0.11 [-0.23, +0.00] | 79,681 (3,807 right, 75,874 wrong; 400 runs) | stable |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 18.59% [17.70%, 19.53%] | 0.99% | +13.71 [+12.85, +14.59] | 79,681 (14,814 right, 64,867 wrong; 400 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | naive observer | 2.51% [2.21%, 2.80%] | 1.00% | - | 79,930 (2,005 right, 77,925 wrong; 400 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 2.56% [2.02%, 3.16%] | 1.00% | +0.05 [-0.44, +0.60] | 79,930 (2,043 right, 77,887 wrong; 400 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | capture-aware observer | 2.48% [2.19%, 2.79%] | 1.00% | -0.03 [-0.19, +0.16] | 79,930 (1,985 right, 77,945 wrong; 400 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 2.53% [2.23%, 2.85%] | 1.00% | +0.02 [-0.16, +0.20] | 79,930 (2,023 right, 77,907 wrong; 400 runs) | stable |
| W0, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 2.35% [2.05%, 2.64%] | 1.00% | -0.16 [-0.45, +0.15] | 79,930 (1,879 right, 78,051 wrong; 400 runs) | stable |
| low, batch only (hourly batch, no rule 1) | naive observer | 6.12% [5.72%, 6.54%] | 1.72% | - | 39,936 (2,446 right, 37,490 wrong; 400 runs) | stable |
| low, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 5.88% [5.27%, 6.51%] | 1.72% | -0.25 [-0.77, +0.35] | 39,936 (2,347 right, 37,589 wrong; 400 runs) | stable |
| low, batch only (hourly batch, no rule 1) | capture-aware observer | 5.94% [5.53%, 6.38%] | 1.91% | -0.19 [-0.40, +0.04] | 39,936 (2,372 right, 37,564 wrong; 400 runs) | stable |
| low, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 5.91% [5.52%, 6.32%] | 1.91% | -0.22 [-0.44, +0.02] | 39,936 (2,360 right, 37,576 wrong; 400 runs) | stable |
| low, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 5.11% [4.73%, 5.51%] | 1.72% | -1.01 [-1.43, -0.59] | 39,936 (2,042 right, 37,894 wrong; 400 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | naive observer | 5.00% [4.31%, 5.71%] | 1.12% | - | 79,681 (3,988 right, 75,693 wrong; 400 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 27.37% [25.82%, 28.85%] | 1.12% | +22.37 [+20.76, +23.79] | 79,681 (21,810 right, 57,871 wrong; 400 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | capture-aware observer | 5.07% [4.40%, 5.75%] | 1.15% | +0.07 [-0.14, +0.25] | 79,681 (4,042 right, 75,639 wrong; 400 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 5.02% [4.35%, 5.70%] | 1.15% | +0.02 [-0.18, +0.22] | 79,681 (4,001 right, 75,680 wrong; 400 runs) | stable |
| sess, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 16.63% [15.77%, 17.54%] | 1.12% | +11.62 [+10.74, +12.45] | 79,681 (13,250 right, 66,431 wrong; 400 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | naive observer | 3.25% [2.98%, 3.51%] | 0.99% | - | 39,936 (1,296 right, 38,640 wrong; 400 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | rate-aware observer, counts fitted per cell | 3.04% [2.00%, 4.25%] | 0.99% | -0.20 [-1.24, +1.03] | 39,936 (1,216 right, 38,720 wrong; 400 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | capture-aware observer | 3.07% [2.79%, 3.35%] | 0.99% | -0.17 [-0.36, +0.01] | 39,936 (1,227 right, 38,709 wrong; 400 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.98% [2.73%, 3.26%] | 0.99% | -0.26 [-0.43, -0.07] | 39,936 (1,192 right, 38,744 wrong; 400 runs) | stable |
| low, rule 1 at 3 an hour with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 3.19% [2.93%, 3.45%] | 0.99% | -0.06 [-0.35, +0.23] | 39,936 (1,272 right, 38,664 wrong; 400 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | naive observer | 10.62% [6.96%, 14.58%] | 1.39% | - | 81,065 (8,613 right, 72,452 wrong; 400 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 8.04% [5.44%, 11.10%] | 1.39% | -2.59 [-7.20, +1.22] | 81,065 (6,516 right, 74,549 wrong; 400 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | capture-aware observer | 10.64% [7.03%, 14.74%] | 1.62% | +0.01 [-0.11, +0.14] | 81,065 (8,625 right, 72,440 wrong; 400 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 10.68% [7.18%, 14.43%] | 1.63% | +0.05 [-0.18, +0.26] | 81,065 (8,656 right, 72,409 wrong; 400 runs) | stable |
| sessm, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 5.48% [4.13%, 6.92%] | 1.39% | -5.15 [-9.31, -1.43] | 81,065 (4,439 right, 76,626 wrong; 400 runs) | stable |
| sessm, rule 1 with skip, hourly batch | naive observer | 8.24% [4.09%, 12.91%] | 0.99% | - | 80,473 (6,629 right, 73,844 wrong; 400 runs) | stable |
| sessm, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 5.26% [2.83%, 8.57%] | 0.99% | -2.97 [-7.73, +0.87] | 80,473 (4,235 right, 76,238 wrong; 400 runs) | stable |
| sessm, rule 1 with skip, hourly batch | capture-aware observer | 8.21% [4.24%, 12.67%] | 1.00% | -0.03 [-0.18, +0.12] | 80,473 (6,607 right, 73,866 wrong; 400 runs) | stable |
| sessm, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 8.24% [4.11%, 12.94%] | 1.00% | +0.00 [-0.19, +0.19] | 80,473 (6,631 right, 73,842 wrong; 400 runs) | stable |
| sessm, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 4.09% [3.03%, 5.26%] | 0.99% | -4.15 [-9.06, -0.02] | 80,473 (3,292 right, 77,181 wrong; 400 runs) | stable |


## K > 1: each observer's K-record attacker

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device. The capture-aware observer and the oracle require the K records to come from K distinct captures of the named address.

| K | Grouping | Purity | Stride | Cell | Observer | Rate | Chance | Lead over naive | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | naive observer | 13.17% [12.60%, 13.73%] | 1.42% | - | 15,853 (2,088 right, 13,765 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 12.46% [11.32%, 13.74%] | 1.42% | -0.71 [-1.80, +0.49] | 15,853 (1,975 right, 13,878 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | capture-aware observer | 30.19% [29.45%, 30.91%] | 2.31% | +17.02 [+16.32, +17.72] | 15,853 (4,786 right, 11,067 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 32.59% [31.89%, 33.34%] | 2.37% | +19.42 [+18.69, +20.16] | 15,853 (5,167 right, 10,686 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 3.72% [3.41%, 4.01%] | 1.42% | -9.46 [-10.05, -8.91] | 15,853 (589 right, 15,264 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | naive observer | 52.10% [51.11%, 53.10%] | 1.94% | - | 7,833 (4,081 right, 3,752 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 44.10% [42.10%, 46.06%] | 1.94% | -8.00 [-9.80, -6.13] | 7,833 (3,454 right, 4,379 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | capture-aware observer | 87.26% [86.55%, 87.96%] | 4.96% | +35.16 [+34.15, +36.23] | 7,833 (6,835 right, 998 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 89.17% [88.45%, 89.83%] | 5.25% | +37.07 [+36.02, +38.11] | 7,833 (6,985 right, 848 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 7.34% [6.76%, 7.93%] | 1.94% | -44.76 [-45.89, -43.56] | 7,833 (575 right, 7,258 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | naive observer | 2.50% [2.20%, 2.80%] | 0.99% | - | 15,826 (395 right, 15,431 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 2.55% [2.01%, 3.21%] | 0.99% | +0.06 [-0.43, +0.60] | 15,826 (404 right, 15,422 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | capture-aware observer | 2.26% [2.03%, 2.51%] | 0.99% | -0.23 [-0.56, +0.10] | 15,826 (358 right, 15,468 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.25% [2.03%, 2.47%] | 0.99% | -0.25 [-0.60, +0.13] | 15,826 (356 right, 15,470 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.31% [2.05%, 2.58%] | 0.99% | -0.19 [-0.47, +0.09] | 15,826 (365 right, 15,461 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | naive observer | 3.06% [2.65%, 3.49%] | 0.99% | - | 7,812 (239 right, 7,573 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 3.35% [2.62%, 4.27%] | 0.99% | +0.29 [-0.41, +1.10] | 7,812 (262 right, 7,550 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | capture-aware observer | 5.27% [4.74%, 5.83%] | 0.99% | +2.21 [+1.67, +2.71] | 7,812 (412 right, 7,400 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 5.15% [4.68%, 5.63%] | 1.00% | +2.09 [+1.58, +2.59] | 7,812 (402 right, 7,410 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.53% [2.17%, 2.91%] | 0.99% | -0.52 [-0.97, -0.06] | 7,812 (198 right, 7,614 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 2.55% [2.26%, 2.86%] | 0.99% | - | 15,826 (403 right, 15,423 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 2.57% [2.03%, 3.16%] | 0.99% | +0.02 [-0.48, +0.60] | 15,826 (406 right, 15,420 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 1.88% [1.64%, 2.12%] | 0.99% | -0.67 [-1.00, -0.33] | 15,826 (297 right, 15,529 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 1.79% [1.57%, 2.01%] | 0.99% | -0.75 [-1.12, -0.38] | 15,826 (284 right, 15,542 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.32% [2.05%, 2.59%] | 0.99% | -0.23 [-0.50, +0.05] | 15,826 (367 right, 15,459 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 3.05% [2.66%, 3.46%] | 0.99% | - | 7,812 (238 right, 7,574 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 3.20% [2.47%, 4.06%] | 0.99% | +0.15 [-0.51, +0.95] | 7,812 (250 right, 7,562 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 2.78% [2.41%, 3.16%] | 0.99% | -0.27 [-0.82, +0.24] | 7,812 (217 right, 7,595 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 2.28% [1.96%, 2.61%] | 0.99% | -0.77 [-1.29, -0.26] | 7,812 (178 right, 7,634 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 2.52% [2.18%, 2.91%] | 0.99% | -0.52 [-0.97, -0.08] | 7,812 (197 right, 7,615 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | naive observer | 99.59% [99.44%, 99.73%] | 69.60% | - | 7,832 (7,800 right, 32 wrong; 400 runs) | unstable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 99.25% [99.04%, 99.44%] | 69.60% | -0.34 [-0.53, -0.19] | 7,832 (7,773 right, 59 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | capture-aware observer | 99.87% [99.78%, 99.95%] | 92.05% | +0.28 [+0.15, +0.42] | 7,832 (7,822 right, 10 wrong; 400 runs) | unstable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 99.86% [99.77%, 99.94%] | 92.14% | +0.27 [+0.14, +0.40] | 7,832 (7,821 right, 11 wrong; 400 runs) | unstable |
| 5 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 88.47% [87.68%, 89.26%] | 69.54% | -11.12 [-11.91, -10.34] | 7,832 (6,929 right, 903 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | naive observer | 100.00% [100.00%, 100.00%] | 99.57% | - | 3,809 (3,809 right, 0 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 100.00% [100.00%, 100.00%] | 99.57% | +0.00 [+0.00, +0.00] | 3,809 (3,809 right, 0 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | capture-aware observer | 100.00% [100.00%, 100.00%] | 99.99% | +0.00 [+0.00, +0.00] | 3,809 (3,809 right, 0 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 100.00% [100.00%, 100.00%] | 99.99% | +0.00 [+0.00, +0.00] | 3,809 (3,809 right, 0 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 100.00% [100.00%, 100.00%] | 99.57% | +0.00 [+0.00, +0.00] | 3,809 (3,809 right, 0 wrong; 400 runs) | unstable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | naive observer | 19.71% [18.75%, 20.70%] | 1.02% | - | 7,827 (1,543 right, 6,284 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 10.69% [9.13%, 12.39%] | 1.02% | -9.02 [-10.51, -7.46] | 7,827 (837 right, 6,990 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | capture-aware observer | 10.07% [9.31%, 10.76%] | 1.14% | -9.65 [-10.62, -8.57] | 7,827 (788 right, 7,039 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 10.59% [9.82%, 11.33%] | 1.15% | -9.12 [-10.15, -8.11] | 7,827 (829 right, 6,998 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 9.40% [8.77%, 10.04%] | 1.02% | -10.31 [-11.23, -9.39] | 7,827 (736 right, 7,091 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | naive observer | 47.89% [46.26%, 49.52%] | 1.06% | - | 3,807 (1,823 right, 1,984 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 17.94% [15.70%, 20.31%] | 1.06% | -29.94 [-32.30, -27.79] | 3,807 (683 right, 3,124 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | capture-aware observer | 39.56% [38.03%, 41.16%] | 1.31% | -8.33 [-10.05, -6.60] | 3,807 (1,506 right, 2,301 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 39.03% [37.37%, 40.66%] | 1.32% | -8.85 [-10.65, -7.10] | 3,807 (1,486 right, 2,321 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 21.09% [19.89%, 22.34%] | 1.06% | -26.79 [-28.42, -25.10] | 3,807 (803 right, 3,004 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | naive observer | 88.50% [87.77%, 89.22%] | 4.59% | - | 7,832 (6,931 right, 901 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | rate-aware observer, counts fitted per cell | 81.56% [79.66%, 83.22%] | 4.59% | -6.93 [-8.49, -5.53] | 7,832 (6,388 right, 1,444 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | capture-aware observer | 91.04% [90.41%, 91.65%] | 21.59% | +2.54 [+1.87, +3.20] | 7,832 (7,130 right, 702 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | capture-distinct oracle (upper bound: told capture membership) | 91.24% [90.61%, 91.88%] | 21.95% | +2.75 [+2.06, +3.40] | 7,832 (7,146 right, 686 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | baseline observer (packet count against the address's own long-run rate) | 41.41% [40.37%, 42.45%] | 4.58% | -47.09 [-48.16, -46.03] | 7,832 (3,243 right, 4,589 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | naive observer | 99.95% [99.87%, 100.00%] | 20.63% | - | 3,809 (3,807 right, 2 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | rate-aware observer, counts fitted per cell | 98.84% [97.94%, 99.48%] | 20.63% | -1.10 [-1.99, -0.47] | 3,809 (3,765 right, 44 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | capture-aware observer | 100.00% [100.00%, 100.00%] | 87.77% | +0.05 [+0.00, +0.13] | 3,809 (3,809 right, 0 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | capture-distinct oracle (upper bound: told capture membership) | 100.00% [100.00%, 100.00%] | 88.19% | +0.05 [+0.00, +0.13] | 3,809 (3,809 right, 0 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, rule 1 with skip, exact times (posting every 120 s) | baseline observer (packet count against the address's own long-run rate) | 87.71% [86.72%, 88.69%] | 20.59% | -12.23 [-13.28, -11.25] | 3,809 (3,341 right, 468 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | naive observer | 24.43% [23.40%, 25.46%] | 1.02% | - | 7,827 (1,912 right, 5,915 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | rate-aware observer, counts fitted per cell | 14.13% [12.57%, 15.78%] | 1.02% | -10.30 [-11.99, -8.56] | 7,827 (1,106 right, 6,721 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | capture-aware observer | 9.20% [8.56%, 9.89%] | 1.11% | -15.23 [-16.29, -14.21] | 7,827 (720 right, 7,107 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 9.24% [8.57%, 9.94%] | 1.11% | -15.19 [-16.26, -14.15] | 7,827 (723 right, 7,104 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 without skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 12.01% [11.32%, 12.73%] | 1.01% | -12.42 [-13.55, -11.37] | 7,827 (940 right, 6,887 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | naive observer | 61.65% [60.04%, 63.19%] | 1.04% | - | 3,807 (2,347 right, 1,460 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | rate-aware observer, counts fitted per cell | 26.87% [24.55%, 29.33%] | 1.04% | -34.78 [-37.30, -32.39] | 3,807 (1,023 right, 2,784 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | capture-aware observer | 32.23% [30.78%, 33.77%] | 1.23% | -29.42 [-31.19, -27.63] | 3,807 (1,227 right, 2,580 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 31.78% [30.22%, 33.38%] | 1.24% | -29.87 [-31.51, -28.20] | 3,807 (1,210 right, 2,597 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 without skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 32.07% [30.44%, 33.64%] | 1.04% | -29.58 [-31.58, -27.54] | 3,807 (1,221 right, 2,586 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 19.53% [18.59%, 20.50%] | 1.01% | - | 7,827 (1,529 right, 6,298 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 10.66% [9.08%, 12.34%] | 1.01% | -8.88 [-10.39, -7.32] | 7,827 (834 right, 6,993 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 5.33% [4.86%, 5.81%] | 1.05% | -14.21 [-15.30, -13.17] | 7,827 (417 right, 7,410 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.52% [4.04%, 5.03%] | 1.02% | -15.01 [-16.04, -13.98] | 7,827 (354 right, 7,473 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 9.63% [9.01%, 10.30%] | 1.01% | -9.90 [-10.77, -8.94] | 7,827 (754 right, 7,073 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 47.89% [46.29%, 49.51%] | 1.04% | - | 3,807 (1,823 right, 1,984 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 17.65% [15.29%, 19.81%] | 1.04% | -30.23 [-32.54, -27.94] | 3,807 (672 right, 3,135 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 15.94% [14.78%, 17.04%] | 1.11% | -31.94 [-33.79, -30.11] | 3,807 (607 right, 3,200 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 10.69% [9.67%, 11.70%] | 1.06% | -37.19 [-38.92, -35.34] | 3,807 (407 right, 3,400 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 21.41% [20.19%, 22.70%] | 1.04% | -26.48 [-28.09, -24.75] | 3,807 (815 right, 2,992 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | naive observer | 11.29% [10.52%, 12.04%] | 1.97% | - | 15,771 (1,780 right, 13,991 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 51.46% [49.29%, 53.70%] | 1.97% | +40.17 [+38.01, +42.32] | 15,771 (8,115 right, 7,656 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | capture-aware observer | 12.90% [12.20%, 13.60%] | 2.85% | +1.62 [+1.21, +2.05] | 15,771 (2,035 right, 13,736 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 13.65% [12.90%, 14.37%] | 2.91% | +2.37 [+1.91, +2.82] | 15,771 (2,153 right, 13,618 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 22.26% [21.48%, 23.05%] | 1.97% | +10.97 [+10.30, +11.61] | 15,771 (3,510 right, 12,261 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | naive observer | 10.35% [9.48%, 11.25%] | 2.63% | - | 7,796 (807 right, 6,989 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 72.93% [70.24%, 75.39%] | 2.63% | +62.58 [+59.76, +65.20] | 7,796 (5,686 right, 2,110 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | capture-aware observer | 15.73% [14.64%, 16.81%] | 4.35% | +5.37 [+4.78, +5.95] | 7,796 (1,226 right, 6,570 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 18.19% [17.02%, 19.37%] | 4.49% | +7.84 [+7.11, +8.53] | 7,796 (1,418 right, 6,378 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 29.00% [28.03%, 29.97%] | 2.63% | +18.65 [+17.65, +19.65] | 7,796 (2,261 right, 5,535 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | naive observer | 4.27% [3.66%, 4.93%] | 1.00% | - | 15,774 (674 right, 15,100 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 27.44% [25.76%, 29.08%] | 1.00% | +23.17 [+21.57, +24.85] | 15,774 (4,329 right, 11,445 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | capture-aware observer | 5.06% [4.45%, 5.66%] | 1.01% | +0.79 [+0.19, +1.38] | 15,774 (798 right, 14,976 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.44% [3.84%, 5.05%] | 1.01% | +0.16 [-0.48, +0.81] | 15,774 (700 right, 15,074 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 19.18% [18.24%, 20.09%] | 1.00% | +14.90 [+14.06, +15.80] | 15,774 (3,025 right, 12,749 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | naive observer | 3.46% [2.91%, 4.02%] | 1.00% | - | 7,798 (270 right, 7,528 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 29.40% [27.58%, 31.25%] | 1.00% | +25.94 [+24.07, +27.79] | 7,798 (2,293 right, 5,505 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | capture-aware observer | 4.92% [4.34%, 5.52%] | 1.03% | +1.46 [+0.97, +1.95] | 7,798 (384 right, 7,414 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 4.78% [4.17%, 5.33%] | 1.03% | +1.32 [+0.82, +1.81] | 7,798 (373 right, 7,425 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 20.86% [19.79%, 21.91%] | 1.00% | +17.40 [+16.46, +18.35] | 7,798 (1,627 right, 6,171 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 4.27% [3.66%, 4.88%] | 0.99% | - | 15,774 (673 right, 15,101 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 27.41% [25.75%, 28.97%] | 0.99% | +23.14 [+21.51, +24.77] | 15,774 (4,323 right, 11,451 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 5.25% [4.65%, 5.85%] | 1.00% | +0.98 [+0.40, +1.54] | 15,774 (828 right, 14,946 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 3.77% [3.23%, 4.31%] | 1.00% | -0.49 [-1.13, +0.17] | 15,774 (595 right, 15,179 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 19.05% [18.16%, 20.02%] | 0.99% | +14.78 [+13.94, +15.68] | 15,774 (3,005 right, 12,769 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | naive observer | 3.48% [2.92%, 4.06%] | 1.00% | - | 7,798 (271 right, 7,527 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | rate-aware observer, counts fitted per cell | 29.38% [27.54%, 31.15%] | 1.00% | +25.90 [+24.08, +27.74] | 7,798 (2,291 right, 5,507 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-aware observer | 4.86% [4.21%, 5.55%] | 1.01% | +1.38 [+0.90, +1.88] | 7,798 (379 right, 7,419 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | capture-distinct oracle (upper bound: told capture membership) | 3.65% [3.15%, 4.21%] | 1.00% | +0.18 [-0.37, +0.74] | 7,798 (285 right, 7,513 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, rules 1 and 2 (partial ratio 1.0), hourly batch | baseline observer (packet count against the address's own long-run rate) | 20.80% [19.76%, 21.84%] | 1.00% | +17.32 [+16.36, +18.29] | 7,798 (1,622 right, 6,176 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | naive observer | 2.54% [2.24%, 2.83%] | 1.00% | - | 15,826 (402 right, 15,424 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 2.77% [2.07%, 3.62%] | 1.00% | +0.23 [-0.43, +1.01] | 15,826 (439 right, 15,387 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | capture-aware observer | 2.34% [2.11%, 2.58%] | 1.02% | -0.20 [-0.58, +0.15] | 15,826 (370 right, 15,456 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 2.46% [2.23%, 2.70%] | 1.02% | -0.08 [-0.43, +0.28] | 15,826 (390 right, 15,436 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 2.36% [2.08%, 2.65%] | 1.00% | -0.18 [-0.46, +0.12] | 15,826 (373 right, 15,453 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | naive observer | 3.10% [2.69%, 3.48%] | 1.01% | - | 7,812 (242 right, 7,570 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 3.29% [2.32%, 4.47%] | 1.01% | +0.19 [-0.67, +1.23] | 7,812 (257 right, 7,555 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | capture-aware observer | 5.61% [5.10%, 6.15%] | 1.04% | +2.51 [+2.00, +3.05] | 7,812 (438 right, 7,374 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 5.76% [5.25%, 6.27%] | 1.04% | +2.66 [+2.18, +3.17] | 7,812 (450 right, 7,362 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | W0, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 2.56% [2.20%, 2.94%] | 1.01% | -0.54 [-0.96, -0.09] | 7,812 (200 right, 7,612 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | naive observer | 48.75% [47.61%, 49.89%] | 8.38% | - | 7,827 (3,816 right, 4,011 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 44.47% [42.86%, 46.15%] | 8.38% | -4.28 [-5.48, -2.99] | 7,827 (3,481 right, 4,346 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | capture-aware observer | 65.40% [64.31%, 66.48%] | 13.28% | +16.65 [+15.64, +17.65] | 7,827 (5,119 right, 2,708 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 65.49% [64.39%, 66.50%] | 13.31% | +16.74 [+15.71, +17.79] | 7,827 (5,126 right, 2,701 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 18.58% [17.69%, 19.51%] | 8.37% | -30.18 [-31.48, -28.81] | 7,827 (1,454 right, 6,373 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | naive observer | 96.95% [96.39%, 97.48%] | 44.18% | - | 3,807 (3,691 right, 116 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 94.77% [93.99%, 95.51%] | 44.18% | -2.18 [-2.73, -1.68] | 3,807 (3,608 right, 199 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | capture-aware observer | 99.40% [99.15%, 99.61%] | 65.55% | +2.44 [+1.96, +2.94] | 3,807 (3,784 right, 23 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 99.40% [99.14%, 99.63%] | 65.69% | +2.44 [+1.95, +2.96] | 3,807 (3,784 right, 23 wrong; 400 runs) | unstable |
| 10 | given | 1 | 1 | low, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 74.52% [73.09%, 75.98%] | 44.13% | -22.43 [-23.94, -20.94] | 3,807 (2,837 right, 970 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | naive observer | 4.30% [3.68%, 4.91%] | 1.21% | - | 15,774 (679 right, 15,095 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 28.08% [26.43%, 29.79%] | 1.21% | +23.78 [+22.18, +25.35] | 15,774 (4,430 right, 11,344 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | capture-aware observer | 5.02% [4.45%, 5.60%] | 1.27% | +0.72 [+0.16, +1.30] | 15,774 (792 right, 14,982 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 4.51% [3.93%, 5.11%] | 1.28% | +0.20 [-0.42, +0.83] | 15,774 (711 right, 15,063 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 17.14% [16.32%, 18.03%] | 1.21% | +12.83 [+12.00, +13.65] | 15,774 (2,703 right, 13,071 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | naive observer | 3.48% [2.93%, 4.04%] | 1.31% | - | 7,798 (271 right, 7,527 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | rate-aware observer, counts fitted per cell | 30.41% [28.53%, 32.13%] | 1.31% | +26.93 [+25.02, +28.80] | 7,798 (2,371 right, 5,427 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | capture-aware observer | 4.69% [4.14%, 5.26%] | 1.41% | +1.22 [+0.73, +1.72] | 7,798 (366 right, 7,432 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | capture-distinct oracle (upper bound: told capture membership) | 4.63% [4.02%, 5.21%] | 1.41% | +1.15 [+0.67, +1.64] | 7,798 (361 right, 7,437 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sess, batch only (hourly batch, no rule 1) | baseline observer (packet count against the address's own long-run rate) | 18.75% [17.74%, 19.71%] | 1.31% | +15.27 [+14.34, +16.18] | 7,798 (1,462 right, 6,336 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | naive observer | 7.21% [6.65%, 7.83%] | 0.99% | - | 7,827 (564 right, 7,263 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | rate-aware observer, counts fitted per cell | 4.29% [2.94%, 5.85%] | 0.99% | -2.91 [-4.29, -1.40] | 7,827 (336 right, 7,491 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | capture-aware observer | 2.20% [1.88%, 2.52%] | 0.99% | -5.01 [-5.63, -4.37] | 7,827 (172 right, 7,655 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 1.97% [1.66%, 2.28%] | 0.99% | -5.24 [-5.88, -4.59] | 7,827 (154 right, 7,673 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 5.38% [4.87%, 5.89%] | 0.99% | -1.83 [-2.45, -1.19] | 7,827 (421 right, 7,406 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | naive observer | 12.98% [11.93%, 14.10%] | 0.99% | - | 3,807 (494 right, 3,313 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | rate-aware observer, counts fitted per cell | 4.54% [3.01%, 6.25%] | 0.99% | -8.43 [-10.17, -6.61] | 3,807 (173 right, 3,634 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | capture-aware observer | 3.70% [3.10%, 4.31%] | 0.99% | -9.27 [-10.48, -8.10] | 3,807 (141 right, 3,666 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 3.26% [2.70%, 3.84%] | 0.99% | -9.72 [-10.92, -8.52] | 3,807 (124 right, 3,683 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | low, rule 1 at 3 an hour with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 8.46% [7.63%, 9.32%] | 0.99% | -4.52 [-5.69, -3.38] | 3,807 (322 right, 3,485 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | naive observer | 10.94% [6.89%, 15.30%] | 1.92% | - | 16,053 (1,757 right, 14,296 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 8.21% [5.25%, 11.59%] | 1.92% | -2.73 [-7.62, +1.38] | 16,053 (1,318 right, 14,735 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | capture-aware observer | 12.66% [9.25%, 16.19%] | 2.78% | +1.72 [+0.76, +2.60] | 16,053 (2,033 right, 14,020 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 13.92% [10.54%, 17.56%] | 2.84% | +2.98 [+1.89, +3.95] | 16,053 (2,235 right, 13,818 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 7.18% [5.78%, 8.69%] | 1.92% | -3.77 [-8.30, +0.39] | 16,053 (1,152 right, 14,901 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | naive observer | 11.65% [7.40%, 16.53%] | 2.55% | - | 7,929 (924 right, 7,005 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | rate-aware observer, counts fitted per cell | 9.38% [6.39%, 12.74%] | 2.55% | -2.27 [-7.37, +2.31] | 7,929 (744 right, 7,185 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | capture-aware observer | 16.26% [11.90%, 20.91%] | 4.21% | +4.60 [+3.70, +5.46] | 7,929 (1,289 right, 6,640 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | capture-distinct oracle (upper bound: told capture membership) | 18.93% [14.58%, 23.58%] | 4.34% | +7.28 [+6.06, +8.42] | 7,929 (1,501 right, 6,428 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, control: no mechanism, posting every 120 s | baseline observer (packet count against the address's own long-run rate) | 11.65% [9.97%, 13.50%] | 2.55% | +0.00 [-5.44, +5.10] | 7,929 (924 right, 7,005 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | naive observer | 8.37% [4.17%, 13.63%] | 0.99% | - | 15,933 (1,333 right, 14,600 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 5.26% [2.73%, 8.61%] | 0.99% | -3.11 [-8.29, +0.98] | 15,933 (838 right, 15,095 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | capture-aware observer | 6.33% [3.84%, 9.04%] | 1.01% | -2.04 [-4.39, -0.06] | 15,933 (1,008 right, 14,925 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 6.48% [4.01%, 9.20%] | 1.01% | -1.89 [-4.13, +0.12] | 15,933 (1,032 right, 14,901 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 4.27% [3.13%, 5.53%] | 0.99% | -4.09 [-9.06, +0.35] | 15,933 (681 right, 15,252 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | naive observer | 8.34% [3.85%, 13.75%] | 1.00% | - | 7,869 (656 right, 7,213 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | rate-aware observer, counts fitted per cell | 5.30% [2.81%, 8.95%] | 1.00% | -3.04 [-8.32, +1.39] | 7,869 (417 right, 7,452 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | capture-aware observer | 8.18% [4.49%, 12.03%] | 1.03% | -0.15 [-1.37, +0.90] | 7,869 (644 right, 7,225 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | capture-distinct oracle (upper bound: told capture membership) | 7.98% [4.25%, 11.95%] | 1.03% | -0.36 [-1.68, +0.77] | 7,869 (628 right, 7,241 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | sessm, rule 1 with skip, hourly batch | baseline observer (packet count against the address's own long-run rate) | 4.59% [3.45%, 5.82%] | 1.00% | -3.75 [-9.03, +0.90] | 7,869 (361 right, 7,508 wrong; 400 runs) | stable |


## Which part does what

For each law: the control, the hourly batch alone, rule 1 with the batch, and rules 1 and 2 with the batch. The naive observer at K = 1, 5 and 10, and the baseline and fitted rate-aware observers at K = 1.


### W0

| Arm | Naive, K = 1 | Naive, K = 5 | Naive, K = 10 | Baseline, K = 1 | Fitted rate-aware, K = 1 |
|---|---|---|---|---|---|
| control: no mechanism, posting every 120 s | 4.71% [4.47%, 4.93%] | 13.17% [12.60%, 13.73%] | 52.10% [51.11%, 53.10%] | 3.17% [2.96%, 3.39%] | 4.70% [4.24%, 5.24%] |
| batch only (hourly batch, no rule 1) | 2.51% [2.21%, 2.80%] | 2.54% [2.24%, 2.83%] | 3.10% [2.69%, 3.48%] | 2.35% [2.05%, 2.64%] | 2.56% [2.02%, 3.16%] |
| rule 1 with skip, hourly batch | 2.30% [2.02%, 2.59%] | 2.50% [2.20%, 2.80%] | 3.06% [2.65%, 3.49%] | 2.26% [1.98%, 2.55%] | 2.32% [1.88%, 2.82%] |
| rules 1 and 2 (partial ratio 1.0), hourly batch | 2.32% [2.04%, 2.62%] | 2.55% [2.26%, 2.86%] | 3.05% [2.66%, 3.46%] | 2.36% [2.06%, 2.66%] | 2.35% [1.91%, 2.83%] |


### low

| Arm | Naive, K = 1 | Naive, K = 5 | Naive, K = 10 | Baseline, K = 1 | Fitted rate-aware, K = 1 |
|---|---|---|---|---|---|
| control: no mechanism, posting every 120 s | 12.40% [12.02%, 12.76%] | 99.59% [99.44%, 99.73%] | 100.00% [100.00%, 100.00%] | 7.76% [7.37%, 8.18%] | 12.13% [11.37%, 12.96%] |
| batch only (hourly batch, no rule 1) | 6.12% [5.72%, 6.54%] | 48.75% [47.61%, 49.89%] | 96.95% [96.39%, 97.48%] | 5.11% [4.73%, 5.51%] | 5.88% [5.27%, 6.51%] |
| rule 1 with skip, hourly batch | 5.10% [4.75%, 5.48%] | 19.71% [18.75%, 20.70%] | 47.89% [46.26%, 49.52%] | 4.29% [3.97%, 4.61%] | 4.36% [3.76%, 5.06%] |
| rules 1 and 2 (partial ratio 1.0), hourly batch | 5.05% [4.69%, 5.42%] | 19.53% [18.59%, 20.50%] | 47.89% [46.29%, 49.51%] | 4.36% [4.04%, 4.70%] | 4.36% [3.70%, 5.07%] |


### sess

| Arm | Naive, K = 1 | Naive, K = 5 | Naive, K = 10 | Baseline, K = 1 | Fitted rate-aware, K = 1 |
|---|---|---|---|---|---|
| control: no mechanism, posting every 120 s | 11.52% [10.76%, 12.26%] | 11.29% [10.52%, 12.04%] | 10.35% [9.48%, 11.25%] | 20.46% [19.73%, 21.18%] | 33.28% [31.91%, 34.54%] |
| batch only (hourly batch, no rule 1) | 5.00% [4.31%, 5.71%] | 4.30% [3.68%, 4.91%] | 3.48% [2.93%, 4.04%] | 16.63% [15.77%, 17.54%] | 27.37% [25.82%, 28.85%] |
| rule 1 with skip, hourly batch | 4.91% [4.26%, 5.60%] | 4.27% [3.66%, 4.93%] | 3.46% [2.91%, 4.02%] | 18.75% [17.89%, 19.65%] | 26.75% [25.23%, 28.23%] |
| rules 1 and 2 (partial ratio 1.0), hourly batch | 4.89% [4.20%, 5.57%] | 4.27% [3.66%, 4.88%] | 3.48% [2.92%, 4.06%] | 18.59% [17.70%, 19.53%] | 26.67% [25.15%, 28.09%] |


## Volume

Mean first-hop packets an hour per identity over the run's horizon (3 per transaction, plus its partial packets), for the real device and for a decoy identity, beside the transactions in flight over the scored window.

| Cell | Real device, packets an hour | Decoy identity, packets an hour | Real in flight | Device's rule 1 decoys in flight | Decoy population in flight |
|---|---|---|---|---|---|
| W0, control: no mechanism, posting every 120 s | 9.25 | 9.24 | 0.997 | 0.000 | 99.50 |
| W0, rule 1 with skip, hourly batch | 10.17 | 10.17 | 2.484 | 0.248 | 273.37 |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | 20.33 | 20.35 | 2.484 | 0.248 | 273.37 |
| low, control: no mechanism, posting every 120 s | 1.54 | 1.54 | 0.166 | 0.000 | 16.57 |
| low, rule 1 with skip, hourly batch | 3.89 | 3.89 | 0.412 | 0.624 | 103.86 |
| low, rule 1 with skip, exact times (posting every 120 s) | 3.89 | 3.89 | 0.166 | 0.253 | 41.84 |
| low, rule 1 without skip, hourly batch | 4.54 | 4.54 | 0.412 | 0.807 | 122.08 |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | 7.77 | 7.77 | 0.412 | 0.624 | 103.86 |
| sess, control: no mechanism, posting every 120 s | 9.20 | 9.25 | 0.990 | 0.000 | 99.55 |
| sess, rule 1 with skip, hourly batch | 10.39 | 10.60 | 2.480 | 0.309 | 284.56 |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | 20.77 | 21.20 | 2.480 | 0.309 | 284.56 |
| W0, batch only (hourly batch, no rule 1) | 9.23 | 9.24 | 2.484 | 0.000 | 248.50 |
| low, batch only (hourly batch, no rule 1) | 1.54 | 1.54 | 0.412 | 0.000 | 41.41 |
| sess, batch only (hourly batch, no rule 1) | 9.22 | 9.26 | 2.480 | 0.000 | 248.87 |
| low, rule 1 at 3 an hour with skip, hourly batch | 9.43 | 9.43 | 0.412 | 2.122 | 253.48 |
| sessm, control: no mechanism, posting every 120 s | 9.36 | 9.24 | 1.008 | 0.000 | 99.43 |
| sessm, rule 1 with skip, hourly batch | 10.61 | 10.59 | 2.500 | 0.347 | 284.39 |


## Cells: windows, in flight and traffic

Per run, means over the runs. In flight over the scored window: the real device's own captures, its rule 1 decoys, and the decoy population (captures and rule 1 decoys of the decoy identities).

| Cell | Warm-up | Window | Real in flight | Device's rule 1 decoys in flight | Decoy population in flight | Real captures | Rule 1 decoys | Partial packets | Scored records | Runs |
|---|---|---|---|---|---|---|---|---|---|---|
| W0, control: no mechanism, posting every 120 s | 2617 s | 64.9 h | 0.997 | 0.000 | 99.50 | 204.5 | 0 | 0 | 200.1 | 400 |
| W0, rule 1 with skip, hourly batch | 6097 s | 64.9 h | 2.484 | 0.248 | 273.37 | 210.2 | 2147 | 0 | 199.8 | 400 |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | 6097 s | 64.9 h | 2.484 | 0.248 | 273.37 | 210.2 | 2147 | 70173 | 199.8 | 400 |
| low, control: no mechanism, posting every 120 s | 2617 s | 194.7 h | 0.166 | 0.000 | 16.57 | 100.7 | 0 | 0 | 100.0 | 400 |
| low, rule 1 with skip, hourly batch | 6097 s | 194.7 h | 0.412 | 0.624 | 103.86 | 101.6 | 15654 | 0 | 99.8 | 400 |
| low, rule 1 with skip, exact times (posting every 120 s) | 2617 s | 194.7 h | 0.166 | 0.253 | 41.84 | 100.7 | 15501 | 0 | 100.0 | 400 |
| low, rule 1 without skip, hourly batch | 6097 s | 194.7 h | 0.412 | 0.807 | 122.08 | 101.6 | 20007 | 0 | 99.8 | 400 |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | 6097 s | 194.7 h | 0.412 | 0.624 | 103.86 | 101.6 | 15654 | 77769 | 99.8 | 400 |
| sess, control: no mechanism, posting every 120 s | 2617 s | 64.9 h | 0.990 | 0.000 | 99.55 | 203.4 | 0 | 0 | 199.2 | 400 |
| sess, rule 1 with skip, hourly batch | 6097 s | 64.9 h | 2.480 | 0.309 | 284.56 | 209.8 | 3082 | 0 | 199.2 | 400 |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | 6097 s | 64.9 h | 2.480 | 0.309 | 284.56 | 209.8 | 3082 | 73086 | 199.2 | 400 |
| W0, batch only (hourly batch, no rule 1) | 6097 s | 64.9 h | 2.484 | 0.000 | 248.50 | 210.2 | 0 | 0 | 199.8 | 400 |
| low, batch only (hourly batch, no rule 1) | 6097 s | 194.7 h | 0.412 | 0.000 | 41.41 | 101.6 | 0 | 0 | 99.8 | 400 |
| sess, batch only (hourly batch, no rule 1) | 6097 s | 64.9 h | 2.480 | 0.000 | 248.87 | 209.8 | 0 | 0 | 199.2 | 400 |
| low, rule 1 at 3 an hour with skip, hourly batch | 6097 s | 194.7 h | 0.412 | 2.122 | 253.48 | 101.6 | 52611 | 0 | 99.8 | 400 |
| sessm, control: no mechanism, posting every 120 s | 2617 s | 64.9 h | 1.008 | 0.000 | 99.43 | 207.0 | 0 | 0 | 202.7 | 400 |
| sessm, rule 1 with skip, hourly batch | 6097 s | 64.9 h | 2.500 | 0.347 | 284.39 | 211.9 | 3097 | 0 | 201.2 | 400 |


## Capture inference

| Cell | Inferred | True | Inferred with three packets | Exactly one true capture |
|---|---|---|---|---|
| W0, control: no mechanism, posting every 120 s | 8,257,234 | 8,257,232 | 8,257,230 | 4,976,155 |
| W0, rule 1 with skip, hourly batch | 9,356,428 | 9,356,419 | 9,356,410 | 5,591,909 |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | 18,712,838 | 9,356,419 | 18,712,838 | 553,194 |
| low, control: no mechanism, posting every 120 s | 4,067,431 | 4,067,429 | 4,067,427 | 3,729,893 |
| low, rule 1 with skip, hourly batch | 10,369,163 | 10,369,143 | 10,369,122 | 9,424,449 |
| low, rule 1 with skip, exact times (posting every 120 s) | 10,267,981 | 10,267,975 | 10,267,969 | 9,331,800 |
| low, rule 1 without skip, hourly batch | 12,110,527 | 12,110,502 | 12,110,476 | 10,404,737 |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | 20,738,286 | 10,369,143 | 20,738,286 | 880,344 |
| sess, control: no mechanism, posting every 120 s | 8,263,680 | 8,263,679 | 8,263,678 | 3,706,752 |
| sess, rule 1 with skip, hourly batch | 9,744,848 | 9,744,843 | 9,744,838 | 4,735,535 |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | 19,489,686 | 9,744,843 | 19,489,686 | 472,630 |
| W0, batch only (hourly batch, no rule 1) | 8,497,696 | 8,497,689 | 8,497,682 | 5,121,777 |
| low, batch only (hourly batch, no rule 1) | 4,107,518 | 4,107,509 | 4,107,500 | 3,767,130 |
| sess, batch only (hourly batch, no rule 1) | 8,511,995 | 8,511,991 | 8,511,987 | 3,827,487 |
| low, rule 1 at 3 an hour with skip, hourly batch | 25,151,746 | 25,151,726 | 25,151,706 | 16,948,592 |
| sessm, control: no mechanism, posting every 120 s | 8,256,121 | 8,256,120 | 8,256,119 | 3,704,124 |
| sessm, rule 1 with skip, hourly batch | 9,739,540 | 9,739,530 | 9,739,519 | 4,726,523 |


## Regression guard

The W0 control (no mechanism) against the reference values of the K-record attacker at R = 1. The guard holds when the two intervals overlap.

| K | Reference | Control | Intervals overlap |
|---|---|---|---|
| 1 | 4.67% [4.21%, 5.18%] | 4.71% [4.47%, 4.93%] | yes |
| 5 | 13.05% [11.92%, 14.21%] | 13.17% [12.60%, 13.73%] | yes |
| 10 | 51.44% [49.54%, 53.42%] | 52.10% [51.11%, 53.10%] | yes |


## Cost

| Cell | Simulation, s per run | Scoring, s per run |
|---|---|---|
| W0, control: no mechanism, posting every 120 s | 1.8 | 0.8 |
| W0, rule 1 with skip, hourly batch | 1.9 | 0.8 |
| W0, rules 1 and 2 (partial ratio 1.0), hourly batch | 1.9 | 1.2 |
| low, control: no mechanism, posting every 120 s | 0.6 | 0.5 |
| low, rule 1 with skip, hourly batch | 1.9 | 0.8 |
| low, rule 1 with skip, exact times (posting every 120 s) | 1.8 | 0.8 |
| low, rule 1 without skip, hourly batch | 2.3 | 0.9 |
| low, rules 1 and 2 (partial ratio 1.0), hourly batch | 2.0 | 1.1 |
| sess, control: no mechanism, posting every 120 s | 1.6 | 0.8 |
| sess, rule 1 with skip, hourly batch | 1.9 | 0.7 |
| sess, rules 1 and 2 (partial ratio 1.0), hourly batch | 1.8 | 1.2 |
| W0, batch only (hourly batch, no rule 1) | 1.5 | 0.7 |
| low, batch only (hourly batch, no rule 1) | 0.6 | 0.5 |
| sess, batch only (hourly batch, no rule 1) | 1.5 | 0.6 |
| low, rule 1 at 3 an hour with skip, hourly batch | 5.0 | 1.5 |
| sessm, control: no mechanism, posting every 120 s | 1.4 | 0.7 |
| sessm, rule 1 with skip, hourly batch | 2.0 | 0.7 |
