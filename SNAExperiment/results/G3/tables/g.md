# G series tables

Seeds: evaluation. G3 full run

Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the F1 groups.

## G3_filler, R = 100

filler test, the locked design. 103 real devices, 0 system decoys, 1000 runs, 312,197 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.06% [0.37, 1.92] | 6.46% [5.88, 7.20] | 1.26% [0.85, 1.71] | 1.00% [0.93, 1.07] | 1.06% [0.96, 1.17] | 1.01% [0.93, 1.10] |
| Validator | pass | 1.04% [0.54, 1.66] | 6.66% [5.61, 7.82] | 1.17% [0.90, 1.48] | 0.90% [0.84, 0.97] | 0.97% [0.88, 1.05] | 0.99% [0.93, 1.05] |
| Passive observer with the classifier | pass | 0.71% [0.25, 1.36] | 6.08% [5.40, 6.89] | 0.93% [0.68, 1.21] | 0.97% [0.91, 1.03] | 0.96% [0.89, 1.04] | 0.97% [0.91, 1.04] |
| Observer of every link with the classifier | pass | 0.65% [0.20, 1.28] | 5.74% [4.67, 6.86] | 1.03% [0.73, 1.38] | 0.98% [0.92, 1.05] | 0.99% [0.91, 1.08] | 0.98% [0.91, 1.04] |
| First relay with the classifier | pass | 1.03% [0.39, 1.85] | 6.20% [5.70, 6.72] | 1.13% [0.80, 1.52] | 1.00% [0.95, 1.07] | 1.03% [0.95, 1.13] | 0.99% [0.92, 1.07] |
| One node, every role, with the classifier | pass | 1.11% [0.51, 1.92] | 6.36% [5.88, 7.01] | 1.15% [0.85, 1.49] | 1.02% [0.97, 1.08] | 1.05% [0.98, 1.13] | 1.02% [0.96, 1.09] |
| Validator with the classifier | pass | 1.11% [0.52, 1.78] | 6.83% [5.98, 7.62] | 1.02% [0.74, 1.33] | 0.91% [0.86, 0.97] | 0.94% [0.86, 1.02] | 0.94% [0.89, 1.00] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.500, 0.501] | 0.500 [0.499, 0.501] |
| Observer of every link | 0.500 [0.500, 0.501] | 0.502 [0.501, 0.504] |
| First relay | 0.501 [0.499, 0.503] | 0.501 [0.500, 0.503] |
| Second relay | 0.502 [0.500, 0.503] | - |
| Validator | 0.500 [0.500, 0.501] | 0.500 [0.498, 0.501] |
| Content server, on arrival | 0.500 [0.500, 0.501] | - |
| One node, every role | 0.501 [0.499, 0.503] | 0.509 [0.508, 0.510] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.02 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.12% |
| top 1% | 842 | 29.01 | 1.33 | 960 | 118 / 101 / 250 | 48 | 38.39% |
| top 5% | 4291 | 16.57 | 1.33 | 960 | 98 / 90 / 174 | 28 | 16.99% |
| other 95% | 98709 | 2.43 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.14% |

Per run: 0.5 s to simulate, 13.0 s to score, 0.93 GB peak. Records not published: 878. Published after the end of the traffic: 941.

## G3_filler, R = 300

filler test, the locked design. 308 real devices, 0 system decoys, 400 runs, 378,384 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.35% [0.05, 0.74] | 2.17% [1.66, 2.85] | 0.37% [0.18, 0.61] | 0.33% [0.29, 0.38] | 0.34% [0.29, 0.40] | 0.34% [0.29, 0.40] |
| Validator | pass | 0.38% [0.10, 0.74] | 2.65% [2.09, 3.22] | 0.34% [0.20, 0.50] | 0.31% [0.28, 0.34] | 0.32% [0.28, 0.36] | 0.32% [0.30, 0.35] |
| Passive observer with the classifier | pass | 0.35% [0.07, 0.74] | 2.09% [1.53, 2.86] | 0.34% [0.20, 0.51] | 0.33% [0.29, 0.38] | 0.33% [0.29, 0.38] | 0.34% [0.31, 0.39] |
| Observer of every link with the classifier | pass | 0.39% [0.07, 0.82] | 2.26% [1.67, 2.98] | 0.36% [0.20, 0.55] | 0.36% [0.32, 0.41] | 0.36% [0.31, 0.41] | 0.33% [0.29, 0.37] |
| First relay with the classifier | pass | 0.25% [0.07, 0.51] | 2.02% [1.60, 2.54] | 0.34% [0.22, 0.46] | 0.33% [0.29, 0.37] | 0.33% [0.29, 0.37] | 0.33% [0.30, 0.36] |
| One node, every role, with the classifier | pass | 0.27% [0.12, 0.47] | 2.09% [1.74, 2.45] | 0.36% [0.24, 0.49] | 0.33% [0.29, 0.37] | 0.33% [0.30, 0.38] | 0.33% [0.30, 0.37] |
| Validator with the classifier | pass | 0.18% [0.04, 0.38] | 2.12% [1.60, 2.66] | 0.18% [0.10, 0.28] | 0.33% [0.30, 0.37] | 0.30% [0.27, 0.33] | 0.31% [0.28, 0.33] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.500, 0.501] | 0.500 [0.498, 0.501] |
| Observer of every link | 0.500 [0.500, 0.501] | 0.502 [0.500, 0.503] |
| First relay | 0.501 [0.500, 0.502] | 0.499 [0.497, 0.501] |
| Second relay | 0.499 [0.498, 0.501] | - |
| Validator | 0.500 [0.499, 0.500] | 0.500 [0.498, 0.501] |
| Content server, on arrival | 0.500 [0.499, 0.500] | - |
| One node, every role | 0.501 [0.500, 0.502] | 0.506 [0.505, 0.507] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.08% |
| top 1% | 1072 | 29.54 | 1.33 | 961 | 117 / 100 / 249 | 47 | 35.57% |
| top 5% | 5414 | 16.64 | 1.33 | 960 | 98 / 91 / 176 | 28 | 16.33% |
| other 95% | 117786 | 2.46 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.17% |

Per run: 1.6 s to simulate, 51.6 s to score, 0.93 GB peak. Records not published: 1745. Published after the end of the traffic: 1132.

## G3_filler_no_mark, R = 100

filler test, without the hourly mark. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.75% [0.00, 1.73] | 6.98% [6.09, 9.06] | 0.92% [0.48, 1.41] | 0.90% [0.80, 1.01] | 0.91% [0.79, 1.04] | 0.92% [0.82, 1.03] |
| Validator | pass | 1.46% [0.35, 3.01] | 7.83% [6.97, 8.75] | 1.25% [0.75, 1.95] | 1.08% [0.97, 1.18] | 1.12% [0.99, 1.28] | 1.16% [1.07, 1.26] |
| Passive observer with the classifier | pass | 0.83% [0.03, 1.82] | 7.27% [6.05, 11.82] | 0.97% [0.54, 1.50] | 1.00% [0.88, 1.12] | 0.99% [0.87, 1.13] | 0.92% [0.83, 1.01] |
| Observer of every link with the classifier | pass | 0.32% [0.01, 0.84] | 8.96% [7.54, 10.29] | 1.03% [0.59, 1.55] | 1.17% [1.04, 1.29] | 1.13% [1.01, 1.28] | 1.08% [0.98, 1.19] |
| First relay with the classifier | pass | 0.47% [0.06, 1.20] | 7.01% [6.22, 8.20] | 0.94% [0.56, 1.37] | 0.91% [0.82, 1.01] | 0.92% [0.81, 1.03] | 0.92% [0.83, 1.02] |
| One node, every role, with the classifier | pass | 0.69% [0.18, 1.35] | 7.03% [6.41, 7.90] | 1.07% [0.68, 1.46] | 1.00% [0.92, 1.07] | 1.01% [0.92, 1.11] | 0.99% [0.92, 1.07] |
| Validator with the classifier | pass | 0.86% [0.14, 1.83] | 7.07% [5.40, 8.85] | 0.81% [0.43, 1.27] | 1.05% [0.95, 1.15] | 0.99% [0.88, 1.12] | 1.00% [0.93, 1.07] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.499, 0.501] | 0.499 [0.497, 0.501] |
| Observer of every link | 0.500 [0.499, 0.501] | 0.543 [0.540, 0.546] |
| First relay | 0.502 [0.500, 0.504] | 0.501 [0.499, 0.503] |
| Second relay | 0.502 [0.500, 0.504] | - |
| Validator | 0.501 [0.500, 0.502] | 0.499 [0.496, 0.501] |
| Content server, on arrival | 0.500 [0.499, 0.501] | - |
| One node, every role | 0.502 [0.499, 0.504] | 0.521 [0.520, 0.522] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 63 / 61 / 97 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 91 / 76 / 208 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 72 / 65 / 148 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.08% |

Per run: 0.5 s to simulate, 14.2 s to score, 0.93 GB peak. Records not published: 616. Published after the end of the traffic: 199.

## G3_plant_split, R = 100

filler test, planted mistake: filler fully recognizable by size. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.52% [0.46, 0.58] | 0.39% [0.35, 0.45] | 0.38% [0.34, 0.42] |
| Validator | pass | 0.69% [0.17, 1.35] | 5.95% [4.67, 7.43] | 1.11% [0.70, 1.58] | 0.99% [0.89, 1.10] | 1.02% [0.89, 1.15] | 1.02% [0.94, 1.12] |
| Passive observer with the classifier | fail | 22.37% [17.17, 27.99] | 8.29% [7.63, 8.99] | 17.33% [15.39, 19.60] | 2.09% [1.83, 2.38] | 5.72% [5.29, 6.23] | 5.61% [5.34, 5.89] |
| Observer of every link with the classifier | fail | 22.37% [17.41, 27.82] | 8.29% [7.66, 9.00] | 17.33% [15.36, 19.50] | 2.09% [1.83, 2.38] | 5.72% [5.28, 6.23] | 5.61% [5.33, 5.88] |
| First relay with the classifier | fail | 27.84% [24.22, 31.40] | 8.64% [8.23, 9.09] | 17.43% [16.06, 18.91] | 1.90% [1.72, 2.10] | 5.60% [5.25, 5.98] | 5.61% [5.36, 5.86] |
| One node, every role, with the classifier | fail | 27.06% [23.47, 30.99] | 8.60% [8.19, 9.03] | 17.02% [15.55, 18.76] | 1.90% [1.73, 2.09] | 5.50% [5.11, 5.93] | 5.50% [5.26, 5.76] |
| Validator with the classifier | fail | 32.39% [27.99, 36.97] | 8.44% [7.94, 8.95] | 23.37% [21.43, 25.57] | 1.77% [1.51, 2.07] | 6.92% [6.47, 7.38] | 6.74% [6.47, 7.03] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.995 [0.995, 0.995] | 0.994 [0.993, 0.994] |
| Observer of every link | 0.995 [0.995, 0.995] | 0.994 [0.994, 0.994] |
| First relay | 1.000 [1.000, 1.000] | 0.676 [0.674, 0.679] |
| Second relay | 1.000 [1.000, 1.000] | - |
| Validator | 0.995 [0.995, 0.995] | 0.956 [0.954, 0.957] |
| Content server, on arrival | 0.995 [0.995, 0.995] | - |
| One node, every role | 1.000 [1.000, 1.000] | 0.669 [0.666, 0.671] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 116 / 101 / 234 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 97 / 91 / 171 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.08% |

Per run: 0.5 s to simulate, 9.1 s to score, 0.93 GB peak. Records not published: 616. Published after the end of the traffic: 329.

## G3_plant_size, R = 100

filler test, planted mistake: filler sizes from the lower 90% of the range. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.15% [0.23, 2.29] | 6.80% [5.98, 8.49] | 1.33% [0.77, 1.95] | 0.99% [0.88, 1.10] | 1.07% [0.92, 1.21] | 1.01% [0.89, 1.14] |
| Validator | pass | 0.69% [0.19, 1.33] | 5.95% [4.67, 7.31] | 1.11% [0.70, 1.57] | 0.99% [0.88, 1.10] | 1.02% [0.90, 1.14] | 1.02% [0.93, 1.12] |
| Passive observer with the classifier | fail | 22.95% [18.97, 27.31] | 8.55% [8.11, 9.01] | 13.57% [11.86, 15.25] | 1.45% [1.26, 1.66] | 4.34% [3.87, 4.78] | 4.40% [4.10, 4.70] |
| Observer of every link with the classifier | fail | 14.91% [11.50, 18.71] | 8.57% [7.93, 9.28] | 9.89% [8.41, 11.44] | 1.31% [1.16, 1.48] | 3.35% [2.99, 3.73] | 3.36% [3.09, 3.65] |
| First relay with the classifier | pass | 2.65% [1.67, 3.93] | 7.82% [7.00, 8.84] | 2.36% [1.90, 2.94] | 1.11% [1.04, 1.18] | 1.40% [1.28, 1.53] | 1.35% [1.26, 1.46] |
| One node, every role, with the classifier | pass | 2.62% [1.60, 3.76] | 7.75% [7.06, 8.71] | 2.27% [1.77, 2.79] | 1.09% [1.03, 1.17] | 1.37% [1.26, 1.49] | 1.33% [1.22, 1.43] |
| Validator with the classifier | fail | 9.39% [6.74, 12.39] | 8.51% [7.96, 9.11] | 6.40% [5.20, 7.65] | 1.37% [1.21, 1.56] | 2.57% [2.29, 2.87] | 2.73% [2.50, 2.95] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.585 [0.584, 0.585] | 0.603 [0.600, 0.606] |
| Observer of every link | 0.585 [0.584, 0.585] | 0.597 [0.593, 0.600] |
| First relay | 0.638 [0.638, 0.640] | 0.531 [0.530, 0.533] |
| Second relay | 0.640 [0.639, 0.641] | - |
| Validator | 0.584 [0.583, 0.584] | 0.548 [0.546, 0.551] |
| Content server, on arrival | 0.586 [0.585, 0.587] | - |
| One node, every role | 0.638 [0.637, 0.639] | 0.524 [0.523, 0.525] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 116 / 101 / 234 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 97 / 91 / 171 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.08% |

Per run: 0.5 s to simulate, 13.4 s to score, 0.93 GB peak. Records not published: 616. Published after the end of the traffic: 329.

## G3_plant_order, R = 100

filler test, planted mistake: real packets first in every bundle. 103 real devices, 0 system decoys, 1000 runs, 312,197 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.96% [0.31, 1.88] | 6.40% [5.80, 7.24] | 1.19% [0.82, 1.62] | 1.00% [0.94, 1.07] | 1.05% [0.95, 1.15] | 1.01% [0.92, 1.10] |
| Validator | pass | 1.04% [0.56, 1.68] | 6.66% [5.59, 7.74] | 1.17% [0.90, 1.47] | 0.90% [0.84, 0.96] | 0.97% [0.89, 1.05] | 0.99% [0.93, 1.05] |
| Passive observer with the classifier | pass | 0.95% [0.42, 1.66] | 6.72% [5.95, 7.67] | 1.06% [0.76, 1.38] | 1.00% [0.94, 1.07] | 1.02% [0.94, 1.10] | 1.02% [0.95, 1.09] |
| Observer of every link with the classifier | pass | 0.72% [0.20, 1.53] | 5.91% [5.02, 6.95] | 0.97% [0.65, 1.34] | 0.99% [0.93, 1.06] | 0.99% [0.90, 1.08] | 0.96% [0.89, 1.03] |
| First relay with the classifier | pass | 1.06% [0.41, 1.92] | 6.23% [5.70, 6.74] | 1.14% [0.80, 1.52] | 1.00% [0.94, 1.06] | 1.03% [0.95, 1.13] | 0.99% [0.92, 1.07] |
| One node, every role, with the classifier | pass | 1.13% [0.54, 1.94] | 6.37% [5.90, 7.01] | 1.17% [0.86, 1.52] | 1.02% [0.96, 1.07] | 1.05% [0.98, 1.14] | 1.03% [0.96, 1.10] |
| Validator with the classifier | pass | 1.11% [0.50, 1.77] | 6.83% [5.99, 7.68] | 1.02% [0.73, 1.34] | 0.91% [0.86, 0.97] | 0.94% [0.86, 1.03] | 0.94% [0.89, 1.00] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.902 [0.900, 0.903] | 0.500 [0.498, 0.501] |
| Observer of every link | 0.902 [0.900, 0.903] | 0.502 [0.501, 0.504] |
| First relay | 0.638 [0.638, 0.639] | 0.502 [0.500, 0.503] |
| Second relay | 0.502 [0.500, 0.503] | - |
| Validator | 0.500 [0.500, 0.501] | 0.500 [0.498, 0.501] |
| Content server, on arrival | 0.500 [0.500, 0.501] | - |
| One node, every role | 0.638 [0.638, 0.639] | 0.509 [0.508, 0.510] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.02 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.12% |
| top 1% | 842 | 29.01 | 1.33 | 960 | 118 / 101 / 250 | 48 | 38.39% |
| top 5% | 4291 | 16.57 | 1.33 | 960 | 98 / 90 / 174 | 28 | 16.99% |
| other 95% | 98709 | 2.43 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.14% |

Per run: 0.5 s to simulate, 13.0 s to score, 0.93 GB peak. Records not published: 878. Published after the end of the traffic: 941.

## G3_plant_hold, R = 100

filler test, planted mistake: the first relay holds filler 10 s longer. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.24% [0.27, 2.52] | 7.06% [5.99, 8.83] | 1.34% [0.80, 1.96] | 0.99% [0.89, 1.11] | 1.08% [0.94, 1.24] | 1.03% [0.90, 1.17] |
| Validator | pass | 0.69% [0.19, 1.33] | 5.95% [4.66, 7.27] | 1.11% [0.70, 1.58] | 0.99% [0.88, 1.10] | 1.02% [0.89, 1.15] | 1.02% [0.93, 1.13] |
| Passive observer with the classifier | pass | 0.58% [0.17, 1.12] | 6.46% [4.97, 8.11] | 1.01% [0.66, 1.42] | 0.95% [0.84, 1.05] | 0.96% [0.86, 1.07] | 1.00% [0.90, 1.10] |
| Observer of every link with the classifier | pass | 0.63% [0.14, 1.26] | 6.74% [5.16, 8.52] | 0.99% [0.62, 1.43] | 0.96% [0.85, 1.08] | 0.97% [0.87, 1.08] | 0.96% [0.86, 1.05] |
| First relay with the classifier | pass | 2.96% [1.99, 4.11] | 7.80% [6.96, 8.98] | 2.43% [1.98, 2.93] | 1.13% [1.07, 1.19] | 1.44% [1.33, 1.56] | 1.40% [1.30, 1.51] |
| One node, every role, with the classifier | pass | 2.95% [1.95, 4.07] | 7.70% [6.91, 8.84] | 2.43% [1.97, 2.94] | 1.11% [1.05, 1.18] | 1.43% [1.31, 1.54] | 1.39% [1.29, 1.49] |
| Validator with the classifier | pass | 1.28% [0.37, 2.39] | 6.61% [5.20, 7.71] | 1.14% [0.64, 1.71] | 0.91% [0.83, 1.00] | 0.97% [0.84, 1.10] | 0.95% [0.86, 1.04] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.499, 0.501] | 0.499 [0.497, 0.501] |
| Observer of every link | 0.500 [0.499, 0.501] | 0.502 [0.499, 0.505] |
| First relay | 0.607 [0.605, 0.609] | 0.529 [0.527, 0.530] |
| Second relay | 0.524 [0.522, 0.526] | - |
| Validator | 0.501 [0.500, 0.502] | 0.499 [0.496, 0.501] |
| Content server, on arrival | 0.500 [0.500, 0.501] | - |
| One node, every role | 0.607 [0.605, 0.609] | 0.527 [0.526, 0.528] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 116 / 101 / 234 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 97 / 91 / 171 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.08% |

Per run: 0.5 s to simulate, 13.3 s to score, 0.93 GB peak. Records not published: 616. Published after the end of the traffic: 329.

## G3_known0, R = 100

0% of filler recognized. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.90% [0.18, 1.88] | 6.71% [5.97, 10.02] | 1.24% [0.74, 1.78] | 1.00% [0.89, 1.10] | 1.05% [0.92, 1.20] | 1.01% [0.89, 1.14] |
| Observer of every link | pass | 0.26% [0.00, 0.71] | 7.53% [6.59, 9.47] | 0.94% [0.56, 1.39] | 0.97% [0.86, 1.09] | 0.97% [0.86, 1.09] | 0.97% [0.87, 1.08] |
| Content server | pass | 0.73% [0.32, 1.28] | 6.24% [4.96, 8.16] | 0.95% [0.69, 1.23] | 0.99% [0.92, 1.06] | 0.98% [0.90, 1.06] | 0.98% [0.90, 1.06] |
| First hop | pass | 1.19% [0.32, 2.32] | 6.95% [6.10, 8.52] | 1.34% [0.81, 1.93] | 0.99% [0.89, 1.10] | 1.07% [0.94, 1.22] | 1.02% [0.89, 1.15] |
| Credential processor | pass | 1.22% [0.21, 2.65] | 7.35% [6.27, 9.13] | 1.14% [0.65, 1.77] | 1.04% [0.95, 1.13] | 1.06% [0.93, 1.21] | 0.97% [0.88, 1.08] |
| Gatekeeper | pass | 0.90% [0.17, 1.95] | 6.71% [5.97, 10.02] | 1.12% [0.64, 1.62] | 1.02% [0.92, 1.13] | 1.04% [0.93, 1.18] | 0.98% [0.88, 1.10] |
| Combined | pass | 1.24% [0.30, 2.56] | 7.32% [6.31, 8.86] | 1.17% [0.69, 1.72] | 1.04% [0.94, 1.13] | 1.07% [0.95, 1.20] | 0.98% [0.89, 1.09] |
| Validator | pass | 0.69% [0.18, 1.35] | 5.95% [4.68, 7.35] | 1.11% [0.70, 1.56] | 0.99% [0.88, 1.10] | 1.02% [0.90, 1.15] | 1.02% [0.93, 1.12] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 116 / 101 / 234 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 97 / 91 / 171 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.08% |

Per run: 0.5 s to simulate, 7.5 s to score, 0.93 GB peak. Records not published: 616. Published after the end of the traffic: 329. Every-link observer, correlation with the true captures per bundle: 0.03.

## G3_known10, R = 100

10% of filler recognized. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 2.42% [1.12, 3.93] | 6.93% [6.19, 8.20] | 2.10% [1.38, 2.87] | 1.13% [1.00, 1.28] | 1.36% [1.18, 1.54] | 1.29% [1.14, 1.47] |
| Observer of every link | undecided | 3.26% [1.49, 5.22] | 8.44% [6.95, 10.58] | 2.72% [1.90, 3.66] | 1.12% [0.99, 1.26] | 1.50% [1.31, 1.71] | 1.52% [1.31, 1.74] |
| Content server | pass | 2.12% [1.19, 3.29] | 7.44% [5.72, 9.61] | 1.77% [1.32, 2.29] | 1.04% [0.96, 1.12] | 1.22% [1.11, 1.33] | 1.22% [1.11, 1.34] |
| First hop | pass | 2.42% [1.11, 4.02] | 6.93% [6.20, 8.15] | 2.09% [1.39, 2.87] | 1.13% [1.00, 1.28] | 1.36% [1.19, 1.54] | 1.29% [1.14, 1.46] |
| Credential processor | undecided | 2.67% [0.82, 5.30] | 7.60% [6.75, 8.58] | 2.01% [1.22, 3.00] | 1.16% [1.05, 1.29] | 1.36% [1.17, 1.60] | 1.22% [1.09, 1.38] |
| Gatekeeper | pass | 1.98% [0.79, 3.51] | 7.46% [6.61, 8.76] | 1.96% [1.27, 2.77] | 1.12% [0.99, 1.25] | 1.32% [1.14, 1.50] | 1.21% [1.08, 1.35] |
| Combined | pass | 2.51% [0.86, 4.82] | 7.58% [6.79, 8.51] | 1.98% [1.25, 2.91] | 1.15% [1.04, 1.26] | 1.35% [1.17, 1.56] | 1.22% [1.08, 1.36] |
| Validator | fail | 9.63% [7.25, 12.31] | 8.34% [7.71, 9.05] | 5.69% [4.57, 6.91] | 1.04% [0.90, 1.18] | 2.14% [1.86, 2.43] | 2.20% [1.98, 2.43] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 116 / 101 / 234 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 97 / 91 / 171 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.08% |

Per run: 0.5 s to simulate, 7.5 s to score, 0.93 GB peak. Records not published: 616. Published after the end of the traffic: 329. Every-link observer, correlation with the true captures per bundle: 0.18.

## G3_known50, R = 100

50% of filler recognized. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 20.06% [14.96, 25.20] | 8.58% [8.07, 9.12] | 12.89% [10.83, 14.97] | 1.63% [1.41, 1.86] | 4.31% [3.83, 4.84] | 4.33% [3.99, 4.68] |
| Observer of every link | fail | 32.87% [27.23, 38.56] | 8.54% [8.11, 8.99] | 19.45% [17.26, 21.75] | 1.26% [1.05, 1.50] | 5.59% [5.05, 6.16] | 5.54% [5.18, 5.87] |
| Content server | fail | 18.94% [15.14, 23.01] | 9.39% [7.93, 11.02] | 11.78% [10.25, 13.45] | 1.49% [1.32, 1.66] | 3.94% [3.55, 4.36] | 3.94% [3.56, 4.37] |
| First hop | fail | 20.03% [15.16, 25.42] | 8.58% [8.05, 9.16] | 12.90% [10.84, 15.00] | 1.63% [1.40, 1.84] | 4.31% [3.82, 4.84] | 4.34% [4.00, 4.68] |
| Credential processor | fail | 22.16% [17.53, 27.06] | 8.85% [8.36, 9.44] | 13.95% [11.94, 15.95] | 1.55% [1.36, 1.77] | 4.51% [4.06, 4.99] | 4.52% [4.20, 4.87] |
| Gatekeeper | fail | 20.39% [15.91, 25.29] | 8.79% [8.32, 9.31] | 13.21% [11.29, 15.14] | 1.57% [1.35, 1.80] | 4.34% [3.88, 4.84] | 4.33% [3.98, 4.68] |
| Combined | fail | 21.65% [17.27, 26.54] | 8.84% [8.36, 9.40] | 13.67% [11.79, 15.62] | 1.55% [1.36, 1.76] | 4.44% [3.99, 4.94] | 4.50% [4.14, 4.84] |
| Validator | fail | 51.79% [47.19, 56.52] | 9.06% [8.71, 9.44] | 27.45% [25.15, 29.70] | 1.41% [1.14, 1.67] | 7.61% [7.01, 8.26] | 7.41% [7.09, 7.70] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 116 / 101 / 234 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 97 / 91 / 171 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.08% |

Per run: 0.5 s to simulate, 7.5 s to score, 0.93 GB peak. Records not published: 616. Published after the end of the traffic: 329. Every-link observer, correlation with the true captures per bundle: 0.64.

## G3_known100, R = 100

100% of filler recognized. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 46.21% [41.02, 51.72] | 8.98% [8.59, 9.39] | 26.85% [24.72, 29.19] | 1.89% [1.59, 2.21] | 7.83% [7.30, 8.40] | 7.79% [7.52, 8.07] |
| Observer of every link | fail | 46.15% [40.54, 51.80] | 8.99% [8.62, 9.40] | 26.82% [24.76, 29.09] | 1.89% [1.59, 2.19] | 7.83% [7.28, 8.39] | 7.78% [7.51, 8.06] |
| Content server | fail | 46.31% [41.95, 51.06] | 9.43% [8.46, 10.47] | 26.86% [24.87, 28.88] | 1.92% [1.65, 2.22] | 7.86% [7.34, 8.39] | 7.86% [7.35, 8.39] |
| First hop | fail | 46.20% [40.48, 51.71] | 8.98% [8.60, 9.38] | 26.85% [24.57, 29.12] | 1.89% [1.58, 2.20] | 7.83% [7.30, 8.39] | 7.80% [7.52, 8.07] |
| Credential processor | fail | 47.51% [42.24, 52.70] | 9.00% [8.62, 9.41] | 27.47% [25.31, 29.83] | 1.91% [1.62, 2.24] | 8.00% [7.45, 8.53] | 7.86% [7.60, 8.15] |
| Gatekeeper | fail | 47.68% [42.59, 52.99] | 9.03% [8.66, 9.44] | 27.81% [25.79, 30.03] | 1.86% [1.56, 2.19] | 8.04% [7.51, 8.63] | 7.84% [7.58, 8.13] |
| Combined | fail | 47.41% [42.57, 52.77] | 9.01% [8.63, 9.40] | 27.45% [25.38, 29.52] | 1.90% [1.60, 2.23] | 7.99% [7.46, 8.57] | 7.86% [7.59, 8.12] |
| Validator | fail | 56.07% [51.05, 60.97] | 8.97% [8.64, 9.30] | 30.92% [28.72, 33.14] | 1.73% [1.43, 2.05] | 8.68% [8.11, 9.29] | 8.40% [8.15, 8.66] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 116 / 101 / 234 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 97 / 91 / 171 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.08% |

Per run: 0.5 s to simulate, 4.8 s to score, 0.93 GB peak. Records not published: 616. Published after the end of the traffic: 329. Every-link observer, correlation with the true captures per bundle: 1.00.
