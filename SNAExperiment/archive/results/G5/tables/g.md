# G series tables

Seeds: evaluation. G5 full run

Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the F1 groups.

## G5_unlinked_decoys, R = 10

unlinked filler, with system decoys. 10 real devices, 100 system decoys, 400 runs, 83,118 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.41% [0.00, 8.09] | 5.54% [5.54, 5.54] | 1.16% [0.00, 3.27] | 1.22% [0.76, 1.73] | 1.20% [0.73, 1.79] | 0.95% [0.66, 1.33] |
| Observer of every link | undecided | 2.41% [0.00, 8.48] | 5.54% [5.54, 5.54] | 1.16% [0.00, 3.14] | 0.77% [0.48, 1.13] | 0.87% [0.45, 1.42] | 0.91% [0.56, 1.42] |
| Content server | undecided | 2.63% [0.08, 6.99] | 54.35% [23.61, 60.14] | 1.66% [0.57, 3.13] | 0.97% [0.73, 1.23] | 1.14% [0.81, 1.58] | 11.15% [8.63, 14.43] |
| First hop | undecided | 2.41% [0.00, 8.53] | 5.54% [5.54, 5.54] | 1.17% [0.00, 3.27] | 1.09% [0.72, 1.52] | 1.11% [0.65, 1.69] | 0.96% [0.66, 1.32] |
| Credential processor | undecided | 2.41% [0.00, 8.18] | 5.54% [5.54, 5.54] | 1.52% [0.17, 3.56] | 1.06% [0.71, 1.46] | 1.18% [0.74, 1.76] | 0.93% [0.64, 1.29] |
| Gatekeeper | undecided | 2.41% [0.00, 8.49] | 5.54% [5.54, 5.54] | 1.67% [0.28, 3.75] | 0.99% [0.62, 1.39] | 1.16% [0.70, 1.70] | 1.02% [0.69, 1.44] |
| Combined | undecided | 2.42% [0.01, 8.30] | 5.55% [5.54, 6.06] | 1.56% [0.23, 3.64] | 0.97% [0.67, 1.32] | 1.12% [0.68, 1.67] | 0.96% [0.68, 1.32] |
| Validator | pass | 1.46% [0.00, 3.37] | 5.45% [3.49, 7.22] | 1.49% [0.78, 2.42] | 0.85% [0.67, 1.05] | 1.01% [0.77, 1.25] | 1.04% [0.84, 1.25] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.19 | 1.33 | 960 | 88 / 85 / 122 | 19 | 4.61% |
| top 1% | 35 | 29.11 | 1.33 | 961 | 120 / 98 / 271 | 52 | 36.17% |
| top 5% | 188 | 16.42 | 1.33 | 962 | 99 / 89 / 190 | 30 | 17.59% |
| other 95% | 3812 | 2.54 | 1.33 | 960 | 85 / 84 / 117 | 15 | 0.35% |

Per run: 1.2 s to simulate, 45.8 s to score, 1.14 GB peak. Records not published: 168. Published after the end of the traffic: 84. Every-link observer, correlation with the true captures per bundle: 0.13.

## G5_unlinked_decoys, R = 30

unlinked filler, with system decoys. 31 real devices, 103 system decoys, 400 runs, 78,119 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 0.52% [0.00, 1.38] | 0.75% [0.56, 0.96] | 0.70% [0.50, 0.95] | 0.63% [0.49, 0.77] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | - | 0.57% [0.00, 1.55] | 0.79% [0.58, 1.01] | 0.75% [0.52, 1.00] | 0.70% [0.55, 0.89] |
| Content server | pass | 0.10% [0.02, 0.19] | 17.31% [5.40, 28.07] | 0.51% [0.18, 0.96] | 0.72% [0.61, 0.84] | 0.68% [0.56, 0.80] | 2.81% [2.43, 3.26] |
| First hop | pass | 0.00% [0.00, 0.00] | - | 0.53% [0.00, 1.40] | 0.73% [0.54, 0.92] | 0.68% [0.49, 0.92] | 0.63% [0.50, 0.77] |
| Credential processor | pass | 0.00% [0.00, 0.00] | - | 0.91% [0.19, 1.95] | 0.73% [0.56, 0.91] | 0.77% [0.56, 0.99] | 0.73% [0.59, 0.89] |
| Gatekeeper | pass | 0.00% [0.00, 0.00] | - | 0.91% [0.11, 1.93] | 0.78% [0.60, 0.96] | 0.80% [0.59, 1.07] | 0.73% [0.58, 0.91] |
| Combined | pass | 0.06% [0.00, 0.18] | - | 0.90% [0.24, 1.79] | 0.73% [0.57, 0.89] | 0.76% [0.57, 1.00] | 0.73% [0.60, 0.90] |
| Validator | pass | 0.11% [0.00, 0.34] | 5.83% [5.83, 5.83] | 0.27% [0.05, 0.61] | 0.65% [0.53, 0.79] | 0.58% [0.46, 0.70] | 0.61% [0.50, 0.72] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.91 | 1.33 | 960 | 87 / 87 / 118 | 16 | 2.49% |
| top 1% | 83 | 26.66 | 1.33 | 962 | 101 / 93 / 173 | 31 | 24.44% |
| top 5% | 454 | 15.87 | 1.33 | 961 | 92 / 89 / 134 | 21 | 11.28% |
| other 95% | 11946 | 2.42 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.22% |

Per run: 1.0 s to simulate, 29.4 s to score, 1.14 GB peak. Records not published: 1. Published after the end of the traffic: 20. Every-link observer, correlation with the true captures per bundle: 0.06.

## G5_unlinked_decoys, R = 100

unlinked filler, with system decoys. 103 real devices, 103 system decoys, 400 runs, 122,981 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.40% [0.00, 1.31] | 3.94% [3.94, 3.94] | 0.41% [0.12, 0.81] | 0.46% [0.36, 0.56] | 0.45% [0.34, 0.56] | 0.48% [0.39, 0.57] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | - | 0.32% [0.11, 0.60] | 0.44% [0.35, 0.54] | 0.41% [0.33, 0.51] | 0.48% [0.40, 0.56] |
| Content server | pass | 0.39% [0.14, 0.71] | 6.85% [4.41, 9.26] | 0.38% [0.25, 0.53] | 0.49% [0.43, 0.56] | 0.47% [0.41, 0.52] | 0.96% [0.87, 1.06] |
| First hop | pass | 0.40% [0.00, 1.29] | 3.94% [3.94, 3.94] | 0.45% [0.14, 0.83] | 0.46% [0.38, 0.56] | 0.46% [0.36, 0.58] | 0.48% [0.40, 0.58] |
| Credential processor | pass | 0.34% [0.00, 0.88] | 3.36% [3.08, 3.94] | 0.38% [0.14, 0.65] | 0.48% [0.40, 0.57] | 0.45% [0.37, 0.54] | 0.48% [0.41, 0.55] |
| Gatekeeper | pass | 0.62% [0.00, 1.58] | 3.35% [2.64, 3.94] | 0.41% [0.14, 0.78] | 0.47% [0.38, 0.56] | 0.45% [0.36, 0.56] | 0.47% [0.40, 0.57] |
| Combined | pass | 0.40% [0.02, 0.96] | 3.36% [2.64, 3.94] | 0.40% [0.18, 0.67] | 0.47% [0.40, 0.55] | 0.46% [0.38, 0.54] | 0.48% [0.41, 0.55] |
| Validator | pass | 0.22% [0.00, 0.69] | 4.86% [4.86, 4.86] | 0.22% [0.06, 0.45] | 0.52% [0.43, 0.62] | 0.45% [0.37, 0.54] | 0.45% [0.40, 0.52] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.98 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.23% |
| top 1% | 347 | 29.54 | 1.33 | 960 | 118 / 100 / 259 | 48 | 36.56% |
| top 5% | 1660 | 16.90 | 1.33 | 961 | 98 / 91 / 174 | 28 | 17.46% |
| other 95% | 39540 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.19% |

Per run: 1.0 s to simulate, 28.2 s to score, 3.64 GB peak. Records not published: 699. Published after the end of the traffic: 410. Every-link observer, correlation with the true captures per bundle: 0.03.

## G5_unlinked_decoys, R = 300

unlinked filler, with system decoys. 308 real devices, 103 system decoys, 400 runs, 378,696 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.06% [0.00, 0.17] | 1.73% [1.73, 1.73] | 0.11% [0.05, 0.20] | 0.27% [0.23, 0.30] | 0.23% [0.20, 0.26] | 0.24% [0.21, 0.27] |
| Observer of every link | pass | 0.20% [0.00, 0.44] | 1.87% [1.53, 2.18] | 0.21% [0.10, 0.33] | 0.26% [0.22, 0.29] | 0.24% [0.21, 0.28] | 0.26% [0.22, 0.30] |
| Content server | pass | 0.10% [0.04, 0.16] | 2.07% [1.53, 2.76] | 0.20% [0.13, 0.27] | 0.26% [0.23, 0.28] | 0.24% [0.22, 0.27] | 0.32% [0.30, 0.35] |
| First hop | pass | 0.06% [0.00, 0.18] | 1.73% [1.73, 1.73] | 0.11% [0.04, 0.18] | 0.26% [0.23, 0.29] | 0.22% [0.20, 0.25] | 0.23% [0.21, 0.27] |
| Credential processor | pass | 0.00% [0.00, 0.00] | 1.29% [1.29, 1.29] | 0.17% [0.07, 0.30] | 0.27% [0.24, 0.30] | 0.25% [0.21, 0.28] | 0.25% [0.22, 0.28] |
| Gatekeeper | pass | 0.00% [0.00, 0.00] | 1.29% [1.29, 1.29] | 0.11% [0.05, 0.19] | 0.27% [0.24, 0.30] | 0.23% [0.20, 0.26] | 0.24% [0.21, 0.27] |
| Combined | pass | 0.01% [0.00, 0.01] | 1.29% [1.29, 1.29] | 0.15% [0.07, 0.26] | 0.27% [0.24, 0.30] | 0.24% [0.21, 0.27] | 0.24% [0.21, 0.28] |
| Validator | pass | 0.40% [0.06, 0.83] | 1.78% [1.15, 2.65] | 0.32% [0.17, 0.50] | 0.26% [0.23, 0.30] | 0.28% [0.23, 0.33] | 0.25% [0.22, 0.28] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 1.33 | 960 | 88 / 86 / 120 | 18 | 3.80% |
| top 1% | 1085 | 29.45 | 1.33 | 960 | 116 / 98 / 259 | 46 | 34.33% |
| top 5% | 5355 | 16.76 | 1.33 | 960 | 97 / 90 / 169 | 27 | 15.43% |
| other 95% | 117845 | 2.46 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.17% |

Per run: 2.1 s to simulate, 85.4 s to score, 3.64 GB peak. Records not published: 1390. Published after the end of the traffic: 1190. Every-link observer, correlation with the true captures per bundle: 0.03.

## G5_unlinked, R = 10

unlinked filler, no system decoys. 10 real devices, 0 system decoys, 400 runs, 80,918 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 23.54% [0.00, 49.96] | 52.01% [39.44, 59.56] | 13.20% [7.55, 19.16] | 10.47% [9.60, 11.31] | 10.93% [9.86, 12.05] | 10.88% [9.82, 12.10] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | - | 10.34% [5.66, 15.24] | 11.17% [10.28, 12.13] | 11.03% [10.05, 12.02] | 11.06% [10.06, 12.07] |
| Content server | pass | 15.38% [2.72, 29.82] | 53.38% [43.20, 61.22] | 12.56% [8.74, 16.40] | 10.44% [9.82, 11.09] | 10.81% [10.08, 11.60] | 10.81% [10.06, 11.54] |
| First hop | undecided | 23.54% [0.00, 50.89] | 52.01% [39.44, 59.56] | 12.97% [7.38, 18.67] | 10.56% [9.70, 11.41] | 10.98% [9.93, 12.14] | 10.92% [9.91, 12.11] |
| Credential processor | pass | 9.98% [0.00, 27.62] | 59.09% [46.07, 59.44] | 13.39% [8.49, 18.56] | 10.50% [9.73, 11.36] | 10.99% [10.04, 12.00] | 10.98% [9.99, 11.99] |
| Gatekeeper | pass | 17.24% [0.00, 41.74] | 54.77% [39.44, 59.56] | 12.27% [7.52, 17.96] | 10.50% [9.64, 11.36] | 10.80% [9.82, 11.84] | 10.78% [9.82, 11.87] |
| Combined | pass | 11.41% [0.55, 29.31] | 57.97% [39.44, 59.46] | 13.13% [8.35, 18.30] | 10.51% [9.73, 11.28] | 10.96% [10.00, 11.97] | 10.96% [10.02, 11.98] |
| Validator | pass | 9.82% [2.93, 17.11] | 54.17% [41.34, 64.58] | 11.67% [9.10, 14.36] | 9.85% [9.44, 10.28] | 10.16% [9.65, 10.72] | 10.20% [9.66, 10.74] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.10 | 1.33 | 960 | 86 / 85 / 118 | 16 | 2.63% |
| top 1% | 13 | 23.34 | 1.33 | 963 | 100 / 94 / 172 | 34 | 35.19% |
| top 5% | 140 | 14.38 | 1.34 | 963 | 90 / 87 / 135 | 22 | 13.94% |
| other 95% | 3860 | 2.69 | 1.33 | 960 | 85 / 84 / 117 | 15 | 0.29% |

Per run: 0.1 s to simulate, 4.6 s to score, 1.14 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.25.

## G5_unlinked, R = 30

unlinked filler, no system decoys. 31 real devices, 0 system decoys, 400 runs, 79,572 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 6.16% [0.00, 14.05] | 24.66% [22.13, 35.51] | 2.76% [0.90, 4.91] | 3.33% [3.00, 3.69] | 3.21% [2.79, 3.70] | 3.29% [2.85, 3.76] |
| Observer of every link | pass | 4.10% [0.00, 9.85] | 25.20% [20.99, 35.51] | 2.99% [1.48, 4.85] | 3.26% [2.92, 3.60] | 3.20% [2.82, 3.61] | 3.28% [2.85, 3.75] |
| Content server | pass | 5.54% [1.41, 10.67] | 26.11% [18.20, 32.37] | 2.75% [1.56, 4.15] | 3.22% [2.99, 3.46] | 3.13% [2.85, 3.44] | 3.13% [2.86, 3.45] |
| First hop | pass | 6.18% [0.02, 14.12] | 24.68% [22.13, 35.51] | 2.77% [0.91, 4.95] | 3.32% [2.99, 3.67] | 3.21% [2.78, 3.69] | 3.28% [2.85, 3.74] |
| Credential processor | pass | 4.98% [0.10, 11.89] | 23.14% [22.13, 34.76] | 2.62% [0.97, 4.64] | 3.25% [2.96, 3.56] | 3.13% [2.75, 3.54] | 3.15% [2.79, 3.56] |
| Gatekeeper | pass | 4.57% [0.16, 11.34] | 23.49% [22.13, 35.51] | 2.46% [0.93, 4.38] | 3.22% [2.94, 3.52] | 3.07% [2.71, 3.50] | 3.14% [2.79, 3.56] |
| Combined | pass | 4.94% [0.51, 11.19] | 23.21% [22.17, 34.25] | 2.63% [1.13, 4.48] | 3.24% [2.97, 3.55] | 3.12% [2.76, 3.54] | 3.15% [2.80, 3.53] |
| Validator | pass | 2.24% [0.48, 4.70] | 22.47% [14.90, 33.01] | 2.80% [1.82, 3.91] | 3.17% [2.96, 3.40] | 3.10% [2.88, 3.36] | 3.20% [2.96, 3.46] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.97 | 1.33 | 960 | 87 / 87 / 119 | 17 | 2.63% |
| top 1% | 63 | 27.18 | 1.33 | 959 | 111 / 95 / 224 | 40 | 28.63% |
| top 5% | 455 | 15.51 | 1.33 | 961 | 94 / 89 / 146 | 23 | 12.54% |
| other 95% | 11945 | 2.49 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.15% |

Per run: 0.2 s to simulate, 4.4 s to score, 1.14 GB peak. Records not published: 80. Published after the end of the traffic: 40. Every-link observer, correlation with the true captures per bundle: 0.09.

## G5_unlinked, R = 100

unlinked filler, no system decoys. 103 real devices, 0 system decoys, 1000 runs, 312,197 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.96% [0.29, 1.84] | 6.40% [5.82, 7.18] | 1.21% [0.82, 1.63] | 1.00% [0.94, 1.07] | 1.05% [0.96, 1.16] | 1.01% [0.92, 1.10] |
| Observer of every link | pass | 0.57% [0.07, 1.40] | 6.49% [5.94, 7.28] | 1.08% [0.72, 1.50] | 1.00% [0.93, 1.07] | 1.02% [0.92, 1.12] | 0.99% [0.91, 1.08] |
| Content server | pass | 0.79% [0.39, 1.38] | 6.36% [4.45, 8.68] | 0.95% [0.72, 1.22] | 0.99% [0.94, 1.04] | 0.98% [0.92, 1.05] | 0.98% [0.92, 1.05] |
| First hop | pass | 1.12% [0.45, 2.09] | 6.24% [5.47, 7.08] | 1.25% [0.87, 1.68] | 1.00% [0.94, 1.07] | 1.06% [0.96, 1.16] | 1.02% [0.93, 1.11] |
| Credential processor | pass | 1.17% [0.43, 2.17] | 6.75% [6.05, 7.69] | 1.21% [0.82, 1.66] | 1.01% [0.95, 1.08] | 1.06% [0.96, 1.17] | 1.02% [0.93, 1.10] |
| Gatekeeper | pass | 0.98% [0.31, 1.83] | 6.17% [5.50, 6.96] | 1.11% [0.77, 1.53] | 1.01% [0.94, 1.08] | 1.03% [0.94, 1.14] | 1.00% [0.92, 1.08] |
| Combined | pass | 1.16% [0.44, 2.08] | 6.69% [6.03, 7.46] | 1.18% [0.84, 1.59] | 1.01% [0.95, 1.07] | 1.05% [0.96, 1.15] | 1.01% [0.94, 1.10] |
| Validator | pass | 1.04% [0.52, 1.66] | 6.66% [5.63, 7.84] | 1.17% [0.89, 1.47] | 0.90% [0.85, 0.97] | 0.97% [0.89, 1.04] | 0.99% [0.93, 1.05] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.02 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.12% |
| top 1% | 842 | 29.01 | 1.33 | 960 | 118 / 101 / 250 | 48 | 38.39% |
| top 5% | 4291 | 16.57 | 1.33 | 960 | 98 / 90 / 174 | 28 | 16.99% |
| other 95% | 98709 | 2.43 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.14% |

Per run: 0.7 s to simulate, 20.4 s to score, 1.14 GB peak. Records not published: 878. Published after the end of the traffic: 941. Every-link observer, correlation with the true captures per bundle: 0.03.

## G5_unlinked, R = 300

unlinked filler, no system decoys. 308 real devices, 0 system decoys, 400 runs, 378,384 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.25% [0.02, 0.60] | 2.21% [1.50, 3.14] | 0.35% [0.17, 0.58] | 0.34% [0.29, 0.39] | 0.34% [0.29, 0.41] | 0.34% [0.30, 0.39] |
| Observer of every link | pass | 0.28% [0.05, 0.57] | 2.11% [1.77, 2.38] | 0.42% [0.23, 0.67] | 0.35% [0.30, 0.39] | 0.37% [0.31, 0.43] | 0.36% [0.31, 0.42] |
| Content server | pass | 0.24% [0.12, 0.38] | 1.53% [1.04, 2.43] | 0.32% [0.24, 0.42] | 0.33% [0.30, 0.36] | 0.33% [0.30, 0.36] | 0.33% [0.30, 0.36] |
| First hop | pass | 0.30% [0.05, 0.66] | 2.17% [1.59, 2.83] | 0.38% [0.20, 0.60] | 0.34% [0.30, 0.39] | 0.35% [0.30, 0.41] | 0.34% [0.30, 0.39] |
| Credential processor | pass | 0.11% [0.02, 0.23] | 1.61% [1.43, 2.46] | 0.28% [0.16, 0.40] | 0.33% [0.29, 0.38] | 0.32% [0.28, 0.36] | 0.33% [0.29, 0.37] |
| Gatekeeper | pass | 0.10% [0.02, 0.21] | 1.67% [1.40, 2.48] | 0.27% [0.16, 0.40] | 0.33% [0.29, 0.38] | 0.32% [0.28, 0.36] | 0.32% [0.29, 0.36] |
| Combined | pass | 0.11% [0.02, 0.23] | 1.70% [1.47, 2.65] | 0.28% [0.17, 0.40] | 0.34% [0.30, 0.38] | 0.32% [0.29, 0.37] | 0.32% [0.29, 0.36] |
| Validator | pass | 0.38% [0.09, 0.75] | 2.65% [2.13, 3.18] | 0.34% [0.21, 0.51] | 0.31% [0.28, 0.34] | 0.32% [0.28, 0.36] | 0.32% [0.30, 0.35] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.08% |
| top 1% | 1072 | 29.54 | 1.33 | 961 | 117 / 100 / 249 | 47 | 35.57% |
| top 5% | 5414 | 16.64 | 1.33 | 960 | 98 / 91 / 176 | 28 | 16.33% |
| other 95% | 117786 | 2.46 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.17% |

Per run: 1.5 s to simulate, 48.2 s to score, 3.64 GB peak. Records not published: 1745. Published after the end of the traffic: 1132. Every-link observer, correlation with the true captures per bundle: 0.03.

## G5_unlinked_no_mark_decoys, R = 100

unlinked filler, without the hourly mark, with system decoys. 103 real devices, 103 system decoys, 100 runs, 31,660 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.49% [0.37, 0.62] | 0.37% [0.27, 0.48] | 0.36% [0.30, 0.43] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | - | 0.21% [0.00, 0.70] | 0.48% [0.32, 0.68] | 0.42% [0.26, 0.59] | 0.39% [0.29, 0.53] |
| Content server | undecided | 1.84% [0.82, 3.26] | 24.73% [16.99, 31.84] | 1.56% [1.09, 2.08] | 1.80% [1.62, 1.97] | 1.74% [1.57, 1.91] | 3.44% [3.10, 3.77] |
| First hop | pass | 0.00% [0.00, 0.00] | - | 0.09% [0.00, 0.33] | 0.49% [0.36, 0.64] | 0.39% [0.29, 0.50] | 0.37% [0.30, 0.45] |
| Credential processor | pass | 0.00% [0.00, 0.00] | - | 0.07% [0.00, 0.25] | 0.49% [0.37, 0.63] | 0.39% [0.29, 0.50] | 0.36% [0.30, 0.44] |
| Gatekeeper | pass | 0.00% [0.00, 0.00] | - | 0.09% [0.00, 0.23] | 0.48% [0.35, 0.63] | 0.39% [0.29, 0.50] | 0.41% [0.33, 0.53] |
| Combined | pass | 0.16% [0.08, 0.28] | - | 0.24% [0.13, 0.43] | 0.61% [0.49, 0.74] | 0.52% [0.43, 0.62] | 0.38% [0.31, 0.46] |
| Validator | pass | 0.00% [0.00, 0.00] | 5.59% [5.01, 6.33] | 0.03% [0.00, 0.07] | 0.58% [0.41, 0.75] | 0.44% [0.32, 0.58] | 0.54% [0.42, 0.68] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 10300 | 3.01 | 1.33 | 960 | 63 / 61 / 97 | 18 | 4.60% |
| top 1% | 97 | 29.38 | 1.33 | 962 | 91 / 72 / 240 | 47 | 35.65% |
| top 5% | 423 | 17.17 | 1.33 | 961 | 74 / 66 / 158 | 29 | 18.31% |
| other 95% | 9877 | 2.40 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.20% |

Per run: 0.9 s to simulate, 14.1 s to score, 3.61 GB peak. Records not published: 92. Published after the end of the traffic: 122. Every-link observer, correlation with the true captures per bundle: 0.09.

## G5_unlinked_no_mark, R = 10

unlinked filler, without the hourly mark, no system decoys. 10 real devices, 0 system decoys, 400 runs, 80,918 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 19.10% [0.00, 46.37] | 55.69% [52.91, 59.11] | 11.26% [6.17, 17.14] | 10.78% [9.88, 11.73] | 10.87% [9.78, 12.00] | 10.79% [9.69, 12.00] |
| Observer of every link | undecided | 50.64% [19.10, 78.86] | 56.70% [50.30, 64.66] | 36.96% [28.81, 45.24] | 14.80% [13.80, 15.80] | 18.60% [17.22, 20.05] | 18.50% [17.04, 19.93] |
| Content server | pass | 28.68% [14.60, 44.00] | 79.37% [74.09, 84.42] | 28.97% [25.35, 32.57] | 29.17% [28.53, 29.82] | 29.14% [28.35, 29.92] | 29.14% [28.39, 29.92] |
| First hop | pass | 19.10% [0.00, 46.77] | 55.69% [52.91, 59.11] | 11.26% [6.35, 17.09] | 10.77% [9.84, 11.76] | 10.86% [9.70, 12.08] | 10.77% [9.70, 11.90] |
| Credential processor | pass | 19.10% [0.00, 45.30] | 55.69% [52.91, 59.11] | 11.25% [6.21, 16.84] | 10.80% [9.91, 11.74] | 10.87% [9.83, 12.03] | 10.78% [9.71, 11.98] |
| Gatekeeper | pass | 16.58% [0.00, 42.95] | 55.09% [52.91, 59.11] | 10.46% [5.49, 16.04] | 10.97% [10.04, 11.88] | 10.88% [9.84, 11.93] | 10.74% [9.73, 11.73] |
| Combined | pass | 19.63% [1.40, 43.46] | 55.61% [52.91, 59.11] | 12.88% [8.11, 18.59] | 12.63% [11.80, 13.48] | 12.67% [11.64, 13.81] | 10.78% [9.71, 11.95] |
| Validator | pass | 10.37% [5.27, 16.41] | 49.40% [39.61, 58.22] | 10.82% [8.65, 13.28] | 10.28% [9.87, 10.71] | 10.38% [9.86, 10.88] | 10.43% [9.97, 10.93] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.10 | 1.33 | 960 | 61 / 62 / 93 | 16 | 2.63% |
| top 1% | 13 | 23.34 | 1.33 | 963 | 79 / 74 / 146 | 34 | 35.19% |
| top 5% | 140 | 14.38 | 1.34 | 963 | 66 / 65 / 114 | 22 | 13.94% |
| other 95% | 3860 | 2.69 | 1.33 | 960 | 60 / 61 / 91 | 15 | 0.29% |

Per run: 0.1 s to simulate, 3.9 s to score, 1.14 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.48.

## G5_unlinked_no_mark, R = 30

unlinked filler, without the hourly mark, no system decoys. 31 real devices, 0 system decoys, 400 runs, 79,572 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 4.79% [0.00, 11.56] | 21.39% [20.50, 45.00] | 2.52% [0.94, 4.37] | 3.28% [2.95, 3.64] | 3.12% [2.75, 3.56] | 3.18% [2.83, 3.56] |
| Observer of every link | undecided | 19.43% [9.14, 31.41] | 24.65% [22.33, 28.18] | 8.10% [4.96, 11.72] | 3.58% [3.23, 3.93] | 4.48% [3.85, 5.18] | 4.54% [3.98, 5.16] |
| Content server | pass | 11.48% [7.66, 15.72] | 54.63% [47.61, 61.50] | 9.83% [8.45, 11.34] | 10.94% [10.62, 11.25] | 10.72% [10.38, 11.07] | 10.72% [10.39, 11.10] |
| First hop | pass | 4.77% [0.00, 11.53] | 21.36% [20.50, 45.00] | 2.52% [0.99, 4.46] | 3.28% [2.96, 3.61] | 3.12% [2.76, 3.56] | 3.18% [2.83, 3.56] |
| Credential processor | pass | 4.57% [0.00, 11.30] | 21.07% [20.50, 45.00] | 2.47% [0.99, 4.50] | 3.28% [2.97, 3.63] | 3.12% [2.75, 3.53] | 3.18% [2.83, 3.58] |
| Gatekeeper | pass | 4.92% [0.15, 11.82] | 21.77% [20.50, 45.00] | 2.32% [0.91, 4.29] | 3.33% [3.04, 3.64] | 3.13% [2.78, 3.53] | 3.23% [2.89, 3.58] |
| Combined | pass | 5.25% [0.98, 11.60] | 21.11% [20.50, 45.00] | 3.16% [1.77, 4.90] | 4.05% [3.74, 4.35] | 3.87% [3.52, 4.24] | 3.19% [2.84, 3.56] |
| Validator | pass | 2.27% [0.54, 4.67] | 19.19% [15.94, 23.78] | 3.90% [2.76, 5.29] | 3.29% [3.03, 3.54] | 3.41% [3.13, 3.73] | 3.36% [3.14, 3.59] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.97 | 1.33 | 960 | 61 / 60 / 94 | 17 | 2.63% |
| top 1% | 63 | 27.18 | 1.33 | 959 | 84 / 71 / 205 | 40 | 28.63% |
| top 5% | 455 | 15.51 | 1.33 | 961 | 68 / 64 / 115 | 23 | 12.54% |
| other 95% | 11945 | 2.49 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.15% |

Per run: 0.2 s to simulate, 3.2 s to score, 1.14 GB peak. Records not published: 80. Published after the end of the traffic: 18. Every-link observer, correlation with the true captures per bundle: 0.24.

## G5_unlinked_no_mark, R = 100

unlinked filler, without the hourly mark, no system decoys. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.75% [0.00, 1.67] | 6.98% [6.09, 9.06] | 0.92% [0.48, 1.43] | 0.89% [0.79, 0.99] | 0.90% [0.79, 1.02] | 0.91% [0.81, 1.02] |
| Observer of every link | pass | 0.75% [0.03, 1.67] | 7.45% [6.09, 9.87] | 1.25% [0.68, 1.91] | 1.02% [0.91, 1.16] | 1.08% [0.93, 1.25] | 1.03% [0.92, 1.14] |
| Content server | pass | 3.10% [2.38, 3.82] | 22.87% [19.47, 26.52] | 3.37% [2.97, 3.77] | 3.44% [3.32, 3.55] | 3.42% [3.31, 3.55] | 3.42% [3.30, 3.55] |
| First hop | pass | 0.75% [0.00, 1.71] | 6.98% [6.09, 9.06] | 0.93% [0.49, 1.47] | 0.91% [0.81, 1.00] | 0.91% [0.80, 1.04] | 0.92% [0.82, 1.03] |
| Credential processor | pass | 0.75% [0.00, 1.78] | 6.98% [6.09, 9.06] | 0.94% [0.51, 1.47] | 0.90% [0.81, 1.01] | 0.91% [0.80, 1.04] | 0.92% [0.82, 1.02] |
| Gatekeeper | pass | 0.40% [0.00, 1.04] | 7.51% [6.81, 9.06] | 0.86% [0.51, 1.27] | 0.92% [0.83, 1.02] | 0.91% [0.80, 1.02] | 0.89% [0.80, 0.97] |
| Combined | pass | 0.94% [0.29, 1.80] | 7.03% [6.11, 9.77] | 1.17% [0.77, 1.61] | 1.16% [1.07, 1.26] | 1.16% [1.06, 1.28] | 0.92% [0.82, 1.02] |
| Validator | pass | 1.46% [0.34, 3.09] | 7.83% [6.99, 8.71] | 1.25% [0.75, 1.91] | 1.08% [0.98, 1.18] | 1.12% [0.98, 1.28] | 1.16% [1.07, 1.26] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 63 / 61 / 97 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 91 / 76 / 208 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 72 / 65 / 148 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.08% |

Per run: 0.6 s to simulate, 10.7 s to score, 1.14 GB peak. Records not published: 616. Published after the end of the traffic: 199. Every-link observer, correlation with the true captures per bundle: 0.12.

## G5_unlinked_no_mark, R = 300

unlinked filler, without the hourly mark, no system decoys. 308 real devices, 0 system decoys, 400 runs, 378,384 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.43% [0.08, 0.89] | 2.61% [1.82, 3.31] | 0.41% [0.21, 0.62] | 0.29% [0.26, 0.32] | 0.32% [0.27, 0.37] | 0.32% [0.28, 0.37] |
| Observer of every link | pass | 0.37% [0.07, 0.76] | 2.73% [2.01, 3.35] | 0.44% [0.26, 0.65] | 0.30% [0.27, 0.34] | 0.34% [0.29, 0.38] | 0.35% [0.31, 0.40] |
| Content server | pass | 1.20% [0.92, 1.51] | 8.36% [7.25, 9.64] | 1.19% [1.06, 1.33] | 1.19% [1.15, 1.22] | 1.19% [1.15, 1.23] | 1.19% [1.15, 1.23] |
| First hop | pass | 0.43% [0.08, 0.94] | 2.61% [1.82, 3.31] | 0.43% [0.24, 0.66] | 0.29% [0.26, 0.32] | 0.33% [0.28, 0.38] | 0.33% [0.29, 0.38] |
| Credential processor | pass | 0.43% [0.08, 0.91] | 2.61% [1.82, 3.31] | 0.43% [0.23, 0.64] | 0.29% [0.26, 0.32] | 0.32% [0.27, 0.38] | 0.33% [0.29, 0.38] |
| Gatekeeper | pass | 0.37% [0.08, 0.77] | 2.62% [1.97, 3.40] | 0.41% [0.24, 0.62] | 0.31% [0.28, 0.34] | 0.33% [0.29, 0.38] | 0.33% [0.29, 0.37] |
| Combined | pass | 0.51% [0.20, 0.92] | 2.61% [1.87, 3.32] | 0.50% [0.33, 0.70] | 0.38% [0.35, 0.41] | 0.41% [0.37, 0.46] | 0.33% [0.29, 0.38] |
| Validator | pass | 0.34% [0.08, 0.74] | 2.21% [1.66, 2.76] | 0.36% [0.20, 0.53] | 0.31% [0.28, 0.34] | 0.32% [0.28, 0.36] | 0.33% [0.31, 0.36] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 1.33 | 960 | 62 / 61 / 96 | 18 | 4.08% |
| top 1% | 1072 | 29.54 | 1.33 | 961 | 92 / 74 / 225 | 47 | 35.57% |
| top 5% | 5414 | 16.64 | 1.33 | 960 | 72 / 65 / 148 | 28 | 16.33% |
| other 95% | 117786 | 2.46 | 1.33 | 960 | 59 / 59 / 92 | 15 | 0.17% |

Per run: 1.5 s to simulate, 26.9 s to score, 3.64 GB peak. Records not published: 1745. Published after the end of the traffic: 758. Every-link observer, correlation with the true captures per bundle: 0.08.

## G5_unlinked_filler_decoys, R = 100

unlinked filler, the filler test, with system decoys. 103 real devices, 103 system decoys, 400 runs, 122,981 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.40% [0.00, 1.30] | 3.94% [3.94, 3.94] | 0.41% [0.11, 0.79] | 0.45% [0.36, 0.56] | 0.44% [0.34, 0.55] | 0.48% [0.39, 0.57] |
| Validator | pass | 0.22% [0.00, 0.70] | 4.86% [4.86, 4.86] | 0.22% [0.06, 0.44] | 0.52% [0.43, 0.62] | 0.45% [0.37, 0.54] | 0.45% [0.40, 0.51] |
| Passive observer with the classifier | pass | 0.41% [0.00, 1.08] | 4.29% [4.15, 4.49] | 0.45% [0.20, 0.73] | 0.49% [0.41, 0.58] | 0.48% [0.40, 0.57] | 0.47% [0.41, 0.53] |
| Observer of every link with the classifier | pass | 0.33% [0.00, 0.76] | 3.62% [2.17, 5.72] | 0.39% [0.17, 0.64] | 0.47% [0.40, 0.55] | 0.45% [0.37, 0.53] | 0.49% [0.43, 0.56] |
| First relay with the classifier | pass | 0.38% [0.03, 1.02] | 3.68% [3.03, 3.97] | 0.44% [0.20, 0.73] | 0.48% [0.39, 0.57] | 0.47% [0.38, 0.56] | 0.49% [0.43, 0.57] |
| One node, every role, with the classifier | pass | 0.43% [0.04, 1.10] | 4.04% [3.29, 6.17] | 0.46% [0.22, 0.78] | 0.50% [0.41, 0.58] | 0.49% [0.41, 0.58] | 0.49% [0.43, 0.56] |
| Validator with the classifier | pass | 0.17% [0.00, 0.46] | 4.11% [2.28, 7.81] | 0.65% [0.31, 1.05] | 0.48% [0.41, 0.56] | 0.52% [0.43, 0.63] | 0.52% [0.45, 0.60] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.500, 0.500] | 0.501 [0.499, 0.502] |
| Observer of every link | 0.500 [0.500, 0.500] | 0.502 [0.500, 0.504] |
| First relay | 0.501 [0.499, 0.502] | 0.499 [0.498, 0.501] |
| Second relay | 0.500 [0.499, 0.502] | - |
| Validator | 0.500 [0.499, 0.501] | 0.501 [0.499, 0.502] |
| Content server, on arrival | 0.500 [0.500, 0.501] | - |
| One node, every role | 0.501 [0.499, 0.502] | 0.503 [0.502, 0.503] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.98 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.23% |
| top 1% | 347 | 29.54 | 1.33 | 960 | 118 / 100 / 259 | 48 | 36.56% |
| top 5% | 1660 | 16.90 | 1.33 | 961 | 98 / 91 / 174 | 28 | 17.46% |
| other 95% | 39540 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.19% |

Per run: 1.0 s to simulate, 27.8 s to score, 3.64 GB peak. Records not published: 699. Published after the end of the traffic: 410.

## G5_unlinked_filler_decoys, R = 300

unlinked filler, the filler test, with system decoys. 308 real devices, 103 system decoys, 100 runs, 96,241 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 0.06% [0.00, 0.18] | 0.27% [0.20, 0.34] | 0.22% [0.16, 0.28] | 0.22% [0.17, 0.27] |
| Validator | undecided | 0.51% [0.00, 1.69] | 5.18% [5.18, 5.18] | 0.43% [0.12, 0.88] | 0.26% [0.21, 0.32] | 0.30% [0.21, 0.42] | 0.26% [0.21, 0.31] |
| Passive observer with the classifier | pass | 0.19% [0.00, 0.64] | 1.64% [1.58, 1.69] | 0.23% [0.05, 0.49] | 0.26% [0.21, 0.32] | 0.26% [0.19, 0.32] | 0.27% [0.21, 0.33] |
| Observer of every link with the classifier | pass | 0.00% [0.00, 0.00] | - | 0.32% [0.07, 0.63] | 0.25% [0.18, 0.31] | 0.26% [0.19, 0.34] | 0.27% [0.21, 0.34] |
| First relay with the classifier | pass | 0.03% [0.00, 0.11] | 1.66% [1.66, 1.66] | 0.16% [0.04, 0.33] | 0.23% [0.18, 0.28] | 0.21% [0.17, 0.27] | 0.23% [0.18, 0.28] |
| One node, every role, with the classifier | pass | 0.03% [0.00, 0.09] | 1.67% [1.67, 1.67] | 0.28% [0.09, 0.50] | 0.22% [0.17, 0.27] | 0.23% [0.18, 0.29] | 0.24% [0.19, 0.30] |
| Validator with the classifier | pass | 0.39% [0.00, 1.05] | 2.18% [1.93, 2.50] | 0.35% [0.11, 0.65] | 0.25% [0.20, 0.30] | 0.27% [0.20, 0.35] | 0.24% [0.19, 0.30] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.499, 0.500] | 0.501 [0.499, 0.504] |
| Observer of every link | 0.500 [0.499, 0.500] | 0.502 [0.499, 0.504] |
| First relay | 0.500 [0.498, 0.502] | 0.503 [0.501, 0.506] |
| Second relay | 0.499 [0.497, 0.500] | - |
| Validator | 0.500 [0.499, 0.501] | 0.501 [0.498, 0.503] |
| Content server, on arrival | 0.500 [0.499, 0.500] | - |
| One node, every role | 0.500 [0.498, 0.502] | 0.504 [0.503, 0.506] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 30800 | 3.14 | 1.33 | 960 | 88 / 86 / 121 | 18 | 3.97% |
| top 1% | 266 | 29.45 | 1.33 | 961 | 113 / 98 / 247 | 43 | 33.74% |
| top 5% | 1382 | 16.56 | 1.33 | 961 | 97 / 90 / 166 | 26 | 16.06% |
| other 95% | 29418 | 2.51 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.17% |

Per run: 2.1 s to simulate, 62.6 s to score, 3.61 GB peak. Records not published: 73. Published after the end of the traffic: 220.
