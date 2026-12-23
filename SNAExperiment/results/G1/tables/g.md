# G series tables

Seeds: evaluation. G1 full run

Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the F1 groups.

## G1_bundle_mixed, R = 10

bundle, mixed population, no system decoys. 10 real devices, 0 system decoys, 400 runs, 80,918 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 23.54% [0.00, 50.80] | 52.01% [39.44, 59.56] | 13.20% [7.70, 19.35] | 10.61% [9.75, 11.50] | 11.05% [9.99, 12.21] | 10.99% [9.89, 12.10] |
| Observer of every link | undecided | 32.82% [6.66, 59.23] | 56.99% [52.88, 64.08] | 25.53% [18.39, 32.79] | 11.96% [11.04, 12.89] | 14.28% [13.00, 15.57] | 14.34% [13.08, 15.70] |
| Content server | pass | 15.38% [2.93, 29.68] | 53.38% [43.10, 58.77] | 12.56% [8.67, 16.64] | 10.49% [9.86, 11.14] | 10.84% [10.10, 11.61] | 10.84% [10.08, 11.60] |
| First hop | undecided | 23.54% [0.00, 51.44] | 52.01% [39.44, 59.56] | 12.97% [7.44, 19.08] | 10.56% [9.73, 11.41] | 10.98% [9.92, 12.07] | 10.92% [9.80, 11.97] |
| Credential processor | pass | 12.35% [0.70, 29.73] | 56.17% [27.97, 59.63] | 13.33% [9.02, 18.10] | 10.40% [9.65, 11.17] | 10.90% [10.08, 11.75] | 10.92% [10.05, 11.93] |
| Gatekeeper | pass | 19.71% [0.00, 45.12] | 53.33% [39.70, 58.88] | 12.22% [7.43, 17.70] | 10.52% [9.71, 11.37] | 10.81% [9.78, 11.81] | 10.77% [9.80, 11.79] |
| Combined | pass | 13.50% [1.22, 29.87] | 55.59% [34.04, 59.52] | 13.11% [8.80, 17.76] | 10.43% [9.73, 11.15] | 10.89% [10.06, 11.79] | 10.89% [9.99, 11.86] |
| Validator | pass | 9.82% [3.04, 16.65] | 54.17% [41.34, 65.35] | 11.67% [9.11, 14.47] | 9.84% [9.42, 10.23] | 10.15% [9.64, 10.74] | 10.18% [9.65, 10.73] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.10 | 1.33 | 960 | 86 / 85 / 118 | 16 | 2.63% |
| top 1% | 13 | 23.34 | 1.33 | 963 | 100 / 94 / 172 | 34 | 35.19% |
| top 5% | 140 | 14.38 | 1.34 | 963 | 90 / 87 / 135 | 22 | 13.94% |
| other 95% | 3860 | 2.69 | 1.33 | 960 | 85 / 84 / 117 | 15 | 0.29% |

Per run: 0.1 s to simulate, 4.2 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.34.

## G1_bundle_mixed, R = 30

bundle, mixed population, no system decoys. 31 real devices, 0 system decoys, 400 runs, 79,572 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 6.16% [0.00, 14.03] | 24.66% [22.13, 35.51] | 2.76% [0.95, 4.91] | 3.34% [2.98, 3.67] | 3.22% [2.80, 3.71] | 3.29% [2.86, 3.77] |
| Observer of every link | pass | 7.03% [1.54, 13.66] | 21.92% [19.73, 26.72] | 4.48% [2.55, 6.67] | 3.07% [2.77, 3.41] | 3.36% [2.93, 3.82] | 3.44% [3.01, 3.92] |
| Content server | pass | 5.54% [1.57, 10.82] | 26.11% [18.87, 32.15] | 2.74% [1.58, 4.13] | 3.23% [3.00, 3.47] | 3.13% [2.84, 3.43] | 3.13% [2.85, 3.45] |
| First hop | pass | 6.18% [0.02, 13.82] | 24.68% [22.13, 35.51] | 2.77% [0.92, 5.07] | 3.32% [2.99, 3.68] | 3.21% [2.77, 3.67] | 3.28% [2.86, 3.76] |
| Credential processor | pass | 5.18% [0.68, 11.74] | 24.12% [21.91, 33.58] | 2.73% [1.24, 4.68] | 3.22% [2.94, 3.50] | 3.12% [2.78, 3.52] | 3.14% [2.80, 3.51] |
| Gatekeeper | pass | 5.26% [0.21, 12.02] | 24.20% [18.40, 35.15] | 2.68% [1.08, 4.65] | 3.22% [2.93, 3.52] | 3.11% [2.74, 3.54] | 3.14% [2.78, 3.53] |
| Combined | pass | 5.19% [0.73, 11.42] | 24.21% [21.96, 33.74] | 2.72% [1.36, 4.48] | 3.21% [2.95, 3.48] | 3.11% [2.78, 3.50] | 3.14% [2.79, 3.50] |
| Validator | pass | 2.24% [0.41, 4.96] | 22.47% [14.67, 32.97] | 2.80% [1.85, 3.89] | 3.17% [2.97, 3.40] | 3.10% [2.87, 3.34] | 3.20% [2.96, 3.45] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.97 | 1.33 | 960 | 87 / 87 / 119 | 17 | 2.63% |
| top 1% | 63 | 27.18 | 1.33 | 959 | 111 / 95 / 224 | 40 | 28.63% |
| top 5% | 455 | 15.51 | 1.33 | 961 | 94 / 89 / 146 | 23 | 12.54% |
| other 95% | 11945 | 2.49 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.15% |

Per run: 0.2 s to simulate, 3.4 s to score, 1.15 GB peak. Records not published: 80. Published after the end of the traffic: 40. Every-link observer, correlation with the true captures per bundle: 0.11.

## G1_bundle_mixed, R = 100

bundle, mixed population, no system decoys. 103 real devices, 0 system decoys, 1000 runs, 312,197 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.21% [0.46, 2.13] | 6.63% [6.01, 7.40] | 1.29% [0.89, 1.72] | 0.99% [0.92, 1.06] | 1.06% [0.96, 1.18] | 1.02% [0.93, 1.11] |
| Observer of every link | pass | 0.79% [0.23, 1.52] | 6.14% [5.14, 7.19] | 1.09% [0.77, 1.45] | 0.99% [0.92, 1.06] | 1.01% [0.93, 1.11] | 1.02% [0.94, 1.10] |
| Content server | pass | 0.85% [0.43, 1.51] | 6.45% [4.66, 8.62] | 0.97% [0.73, 1.24] | 0.98% [0.93, 1.03] | 0.97% [0.91, 1.04] | 0.97% [0.91, 1.04] |
| First hop | pass | 1.12% [0.45, 2.01] | 6.24% [5.42, 7.10] | 1.25% [0.85, 1.67] | 1.00% [0.93, 1.07] | 1.06% [0.96, 1.17] | 1.02% [0.94, 1.11] |
| Credential processor | pass | 1.22% [0.47, 2.18] | 6.80% [6.14, 7.67] | 1.19% [0.83, 1.60] | 1.00% [0.94, 1.07] | 1.05% [0.96, 1.16] | 1.00% [0.93, 1.08] |
| Gatekeeper | pass | 0.98% [0.34, 1.86] | 6.15% [5.51, 6.92] | 1.14% [0.77, 1.54] | 1.01% [0.94, 1.07] | 1.04% [0.95, 1.14] | 1.00% [0.92, 1.09] |
| Combined | pass | 1.12% [0.44, 2.04] | 6.67% [6.05, 7.48] | 1.16% [0.81, 1.57] | 1.01% [0.95, 1.07] | 1.04% [0.96, 1.14] | 1.00% [0.93, 1.08] |
| Validator | pass | 1.04% [0.56, 1.62] | 6.66% [5.68, 7.84] | 1.17% [0.90, 1.47] | 0.90% [0.84, 0.97] | 0.97% [0.89, 1.05] | 0.99% [0.93, 1.05] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.02 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.12% |
| top 1% | 842 | 29.01 | 1.33 | 960 | 118 / 101 / 250 | 48 | 38.39% |
| top 5% | 4291 | 16.57 | 1.33 | 960 | 98 / 90 / 174 | 28 | 16.99% |
| other 95% | 98709 | 2.43 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.14% |

Per run: 0.6 s to simulate, 8.9 s to score, 1.15 GB peak. Records not published: 878. Published after the end of the traffic: 941. Every-link observer, correlation with the true captures per bundle: 0.04.

## G1_bundle_mixed, R = 300

bundle, mixed population, no system decoys. 308 real devices, 0 system decoys, 400 runs, 378,384 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.25% [0.02, 0.62] | 2.21% [1.50, 3.14] | 0.38% [0.18, 0.63] | 0.33% [0.29, 0.38] | 0.35% [0.29, 0.41] | 0.34% [0.29, 0.39] |
| Observer of every link | pass | 0.37% [0.09, 0.72] | 2.14% [1.87, 2.40] | 0.45% [0.26, 0.67] | 0.34% [0.30, 0.39] | 0.37% [0.31, 0.43] | 0.38% [0.32, 0.43] |
| Content server | pass | 0.24% [0.13, 0.37] | 1.52% [1.03, 2.37] | 0.31% [0.22, 0.41] | 0.33% [0.30, 0.36] | 0.33% [0.30, 0.36] | 0.33% [0.30, 0.36] |
| First hop | pass | 0.30% [0.05, 0.65] | 2.17% [1.63, 2.79] | 0.38% [0.20, 0.60] | 0.34% [0.30, 0.39] | 0.35% [0.30, 0.41] | 0.34% [0.30, 0.39] |
| Credential processor | pass | 0.10% [0.02, 0.22] | 1.65% [1.41, 2.75] | 0.28% [0.17, 0.42] | 0.33% [0.30, 0.38] | 0.32% [0.28, 0.36] | 0.32% [0.29, 0.36] |
| Gatekeeper | pass | 0.10% [0.02, 0.21] | 1.67% [1.40, 2.86] | 0.30% [0.16, 0.46] | 0.33% [0.29, 0.37] | 0.32% [0.28, 0.37] | 0.33% [0.29, 0.36] |
| Combined | pass | 0.10% [0.02, 0.21] | 1.75% [1.49, 2.74] | 0.27% [0.17, 0.38] | 0.34% [0.30, 0.39] | 0.32% [0.29, 0.36] | 0.32% [0.29, 0.36] |
| Validator | pass | 0.38% [0.10, 0.78] | 2.65% [2.12, 3.17] | 0.34% [0.21, 0.51] | 0.31% [0.28, 0.34] | 0.32% [0.28, 0.36] | 0.32% [0.30, 0.35] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.08% |
| top 1% | 1072 | 29.54 | 1.33 | 961 | 117 / 100 / 249 | 47 | 35.57% |
| top 5% | 5414 | 16.64 | 1.33 | 960 | 98 / 91 / 176 | 28 | 16.33% |
| other 95% | 117786 | 2.46 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.17% |

Per run: 2.0 s to simulate, 28.8 s to score, 1.15 GB peak. Records not published: 1745. Published after the end of the traffic: 1132. Every-link observer, correlation with the true captures per bundle: 0.03.

## G1_bundle_mixed_decoys, R = 10

bundle, mixed population, with system decoys. 10 real devices, 100 system decoys, 400 runs, 83,118 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.41% [0.00, 8.53] | 5.54% [5.54, 5.54] | 1.16% [0.00, 3.18] | 1.07% [0.66, 1.54] | 1.09% [0.62, 1.68] | 0.97% [0.65, 1.39] |
| Observer of every link | undecided | 4.85% [0.00, 13.37] | 5.65% [5.54, 5.76] | 1.60% [0.00, 4.10] | 0.82% [0.49, 1.18] | 1.01% [0.49, 1.70] | 1.24% [0.72, 1.87] |
| Content server | undecided | 2.63% [0.09, 7.47] | 54.17% [25.00, 59.88] | 1.65% [0.57, 3.11] | 0.90% [0.70, 1.14] | 1.08% [0.76, 1.48] | 11.22% [8.57, 14.58] |
| First hop | undecided | 2.41% [0.00, 8.32] | 5.54% [5.54, 5.54] | 1.17% [0.00, 3.17] | 1.09% [0.70, 1.50] | 1.11% [0.65, 1.65] | 0.96% [0.64, 1.36] |
| Credential processor | undecided | 2.62% [0.00, 8.50] | 5.52% [5.36, 5.54] | 1.67% [0.30, 3.63] | 0.93% [0.64, 1.29] | 1.12% [0.70, 1.66] | 0.95% [0.66, 1.36] |
| Gatekeeper | undecided | 2.41% [0.00, 8.62] | 5.54% [5.54, 5.54] | 1.69% [0.24, 3.73] | 0.92% [0.61, 1.26] | 1.11% [0.65, 1.70] | 1.04% [0.71, 1.47] |
| Combined | undecided | 2.39% [0.01, 8.32] | 5.53% [4.92, 5.54] | 1.62% [0.34, 3.58] | 0.95% [0.67, 1.27] | 1.12% [0.71, 1.65] | 0.97% [0.67, 1.36] |
| Validator | pass | 1.46% [0.00, 3.35] | 5.45% [3.49, 7.22] | 1.49% [0.74, 2.30] | 0.85% [0.69, 1.06] | 1.01% [0.77, 1.27] | 1.04% [0.84, 1.25] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.19 | 1.33 | 960 | 88 / 85 / 122 | 19 | 4.61% |
| top 1% | 35 | 29.11 | 1.33 | 961 | 120 / 98 / 271 | 52 | 36.17% |
| top 5% | 188 | 16.42 | 1.33 | 962 | 99 / 89 / 190 | 30 | 17.59% |
| other 95% | 3812 | 2.54 | 1.33 | 960 | 85 / 84 / 117 | 15 | 0.35% |

Per run: 1.1 s to simulate, 19.6 s to score, 1.15 GB peak. Records not published: 168. Published after the end of the traffic: 84. Every-link observer, correlation with the true captures per bundle: 0.13.

## G1_bundle_mixed_decoys, R = 30

bundle, mixed population, with system decoys. 31 real devices, 103 system decoys, 400 runs, 78,119 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 0.52% [0.00, 1.46] | 0.71% [0.52, 0.91] | 0.67% [0.47, 0.90] | 0.62% [0.49, 0.77] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | - | 0.57% [0.00, 1.65] | 0.79% [0.58, 1.02] | 0.74% [0.51, 1.00] | 0.68% [0.52, 0.86] |
| Content server | pass | 0.10% [0.02, 0.20] | 17.31% [5.88, 28.57] | 0.45% [0.15, 0.86] | 0.68% [0.58, 0.80] | 0.64% [0.53, 0.77] | 2.73% [2.35, 3.18] |
| First hop | pass | 0.00% [0.00, 0.00] | - | 0.53% [0.00, 1.37] | 0.73% [0.54, 0.93] | 0.68% [0.50, 0.91] | 0.63% [0.50, 0.78] |
| Credential processor | pass | 0.00% [0.00, 0.00] | - | 0.80% [0.18, 1.73] | 0.72% [0.56, 0.89] | 0.74% [0.55, 0.95] | 0.72% [0.58, 0.87] |
| Gatekeeper | pass | 0.00% [0.00, 0.00] | - | 0.87% [0.09, 1.92] | 0.73% [0.55, 0.91] | 0.76% [0.55, 1.00] | 0.73% [0.57, 0.92] |
| Combined | pass | 0.06% [0.00, 0.17] | - | 0.83% [0.19, 1.71] | 0.73% [0.58, 0.89] | 0.75% [0.57, 0.95] | 0.72% [0.59, 0.87] |
| Validator | pass | 0.11% [0.00, 0.35] | 5.83% [5.83, 5.83] | 0.27% [0.05, 0.63] | 0.65% [0.52, 0.79] | 0.58% [0.46, 0.70] | 0.61% [0.50, 0.72] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.91 | 1.33 | 960 | 87 / 87 / 118 | 16 | 2.49% |
| top 1% | 83 | 26.66 | 1.33 | 962 | 101 / 93 / 173 | 31 | 24.44% |
| top 5% | 454 | 15.87 | 1.33 | 961 | 92 / 89 / 134 | 21 | 11.28% |
| other 95% | 11946 | 2.42 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.22% |

Per run: 0.9 s to simulate, 13.1 s to score, 1.15 GB peak. Records not published: 1. Published after the end of the traffic: 20. Every-link observer, correlation with the true captures per bundle: 0.06.

## G1_bundle_mixed_decoys, R = 100

bundle, mixed population, with system decoys. 103 real devices, 103 system decoys, 400 runs, 122,981 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.40% [0.00, 1.30] | 3.94% [3.94, 3.94] | 0.41% [0.12, 0.81] | 0.48% [0.39, 0.58] | 0.46% [0.36, 0.57] | 0.47% [0.40, 0.56] |
| Observer of every link | pass | 0.23% [0.00, 0.67] | 5.21% [3.19, 6.95] | 0.49% [0.20, 0.83] | 0.43% [0.35, 0.53] | 0.45% [0.36, 0.55] | 0.51% [0.43, 0.60] |
| Content server | pass | 0.39% [0.14, 0.74] | 6.76% [4.32, 9.24] | 0.39% [0.27, 0.55] | 0.50% [0.45, 0.57] | 0.48% [0.42, 0.54] | 0.97% [0.88, 1.07] |
| First hop | pass | 0.40% [0.00, 1.27] | 3.94% [3.94, 3.94] | 0.45% [0.14, 0.83] | 0.46% [0.37, 0.56] | 0.46% [0.36, 0.58] | 0.48% [0.40, 0.58] |
| Credential processor | pass | 0.34% [0.00, 0.87] | 3.43% [3.18, 3.96] | 0.40% [0.17, 0.67] | 0.49% [0.41, 0.58] | 0.47% [0.39, 0.55] | 0.48% [0.41, 0.55] |
| Gatekeeper | pass | 0.75% [0.00, 1.88] | 3.30% [2.64, 3.94] | 0.46% [0.15, 0.82] | 0.48% [0.39, 0.57] | 0.47% [0.38, 0.59] | 0.47% [0.39, 0.56] |
| Combined | pass | 0.42% [0.03, 1.02] | 3.39% [2.64, 3.95] | 0.41% [0.18, 0.66] | 0.48% [0.41, 0.57] | 0.46% [0.39, 0.54] | 0.48% [0.41, 0.55] |
| Validator | pass | 0.22% [0.00, 0.73] | 4.86% [4.86, 4.86] | 0.22% [0.06, 0.44] | 0.52% [0.43, 0.62] | 0.45% [0.37, 0.54] | 0.45% [0.40, 0.52] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.98 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.23% |
| top 1% | 347 | 29.54 | 1.33 | 960 | 118 / 100 / 259 | 48 | 36.56% |
| top 5% | 1660 | 16.90 | 1.33 | 961 | 98 / 91 / 174 | 28 | 17.46% |
| other 95% | 39540 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.19% |

Per run: 1.2 s to simulate, 17.7 s to score, 1.15 GB peak. Records not published: 699. Published after the end of the traffic: 410. Every-link observer, correlation with the true captures per bundle: 0.03.

## G1_bundle_mixed_decoys, R = 300

bundle, mixed population, with system decoys. 308 real devices, 103 system decoys, 400 runs, 378,696 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.06% [0.00, 0.18] | 1.73% [1.73, 1.73] | 0.10% [0.04, 0.18] | 0.26% [0.22, 0.29] | 0.22% [0.19, 0.25] | 0.24% [0.21, 0.27] |
| Observer of every link | pass | 0.34% [0.06, 0.68] | 1.74% [1.41, 2.04] | 0.25% [0.13, 0.40] | 0.26% [0.22, 0.29] | 0.25% [0.22, 0.30] | 0.27% [0.22, 0.31] |
| Content server | pass | 0.14% [0.06, 0.24] | 2.17% [1.63, 2.66] | 0.20% [0.13, 0.27] | 0.26% [0.23, 0.29] | 0.24% [0.22, 0.27] | 0.32% [0.29, 0.36] |
| First hop | pass | 0.06% [0.00, 0.17] | 1.73% [1.73, 1.73] | 0.11% [0.04, 0.18] | 0.26% [0.23, 0.29] | 0.22% [0.20, 0.25] | 0.24% [0.21, 0.27] |
| Credential processor | pass | 0.00% [0.00, 0.01] | 1.65% [1.29, 2.49] | 0.16% [0.06, 0.28] | 0.27% [0.24, 0.30] | 0.24% [0.21, 0.28] | 0.24% [0.22, 0.28] |
| Gatekeeper | pass | 0.00% [0.00, 0.00] | 1.29% [1.29, 1.29] | 0.10% [0.04, 0.17] | 0.27% [0.23, 0.30] | 0.23% [0.20, 0.25] | 0.23% [0.21, 0.26] |
| Combined | pass | 0.01% [0.00, 0.02] | 1.60% [1.29, 2.49] | 0.15% [0.07, 0.27] | 0.27% [0.24, 0.30] | 0.24% [0.21, 0.27] | 0.24% [0.21, 0.27] |
| Validator | pass | 0.40% [0.05, 0.83] | 1.78% [1.18, 2.59] | 0.32% [0.16, 0.50] | 0.26% [0.23, 0.30] | 0.28% [0.23, 0.33] | 0.25% [0.23, 0.28] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 1.33 | 960 | 88 / 86 / 120 | 18 | 3.80% |
| top 1% | 1085 | 29.45 | 1.33 | 960 | 116 / 98 / 259 | 46 | 34.33% |
| top 5% | 5355 | 16.76 | 1.33 | 960 | 97 / 90 / 169 | 27 | 15.43% |
| other 95% | 117845 | 2.46 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.17% |

Per run: 2.7 s to simulate, 41.7 s to score, 1.15 GB peak. Records not published: 1390. Published after the end of the traffic: 1190. Every-link observer, correlation with the true captures per bundle: 0.03.

## G1_bundle_w0, R = 10

bundle, w0 population, no system decoys. 10 real devices, 0 system decoys, 400 runs, 79,957 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 10.10% [9.89, 10.31] | 10.10% [9.89, 10.32] | 10.07% [9.87, 10.27] |
| Observer of every link | no data | - | - | - | 10.15% [9.94, 10.37] | 10.15% [9.94, 10.36] | 10.14% [9.93, 10.34] |
| Content server | no data | - | - | - | 10.18% [10.00, 10.37] | 10.18% [10.01, 10.37] | 10.18% [10.00, 10.36] |
| First hop | no data | - | - | - | 10.10% [9.89, 10.31] | 10.10% [9.90, 10.32] | 10.07% [9.87, 10.27] |
| Credential processor | no data | - | - | - | 10.06% [9.89, 10.23] | 10.06% [9.88, 10.22] | 10.03% [9.88, 10.19] |
| Gatekeeper | no data | - | - | - | 10.15% [9.94, 10.35] | 10.15% [9.95, 10.35] | 10.10% [9.91, 10.30] |
| Combined | no data | - | - | - | 10.08% [9.91, 10.25] | 10.08% [9.92, 10.24] | 10.03% [9.88, 10.19] |
| Validator | no data | - | - | - | 10.08% [9.86, 10.29] | 10.08% [9.88, 10.30] | 10.10% [9.90, 10.31] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.08 | 1.33 | 960 | 85 / 84 / 116 | 15 | 0.00% |
| other 95% | 4000 | 3.08 | 1.33 | 960 | 85 / 84 / 116 | 15 | 0.00% |

Per run: 0.1 s to simulate, 4.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.15.

## G1_bundle_w0, R = 30

bundle, w0 population, no system decoys. 31 real devices, 0 system decoys, 400 runs, 80,090 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 3.26% [3.14, 3.37] | 3.26% [3.14, 3.37] | 3.26% [3.17, 3.35] |
| Observer of every link | no data | - | - | - | 3.28% [3.16, 3.40] | 3.28% [3.15, 3.40] | 3.29% [3.18, 3.39] |
| Content server | no data | - | - | - | 3.19% [3.10, 3.29] | 3.19% [3.09, 3.29] | 3.19% [3.09, 3.29] |
| First hop | no data | - | - | - | 3.24% [3.14, 3.36] | 3.24% [3.13, 3.36] | 3.25% [3.15, 3.35] |
| Credential processor | no data | - | - | - | 3.24% [3.15, 3.33] | 3.24% [3.15, 3.33] | 3.25% [3.18, 3.33] |
| Gatekeeper | no data | - | - | - | 3.25% [3.14, 3.35] | 3.25% [3.14, 3.36] | 3.24% [3.15, 3.32] |
| Combined | no data | - | - | - | 3.23% [3.14, 3.31] | 3.23% [3.14, 3.31] | 3.25% [3.17, 3.32] |
| Validator | no data | - | - | - | 3.39% [3.27, 3.51] | 3.39% [3.27, 3.51] | 3.32% [3.21, 3.43] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.98 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |
| other 95% | 12400 | 2.98 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |

Per run: 0.2 s to simulate, 3.4 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.05.

## G1_bundle_w0, R = 100

bundle, w0 population, no system decoys. 103 real devices, 0 system decoys, 400 runs, 122,909 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.02% [0.97, 1.07] | 1.02% [0.96, 1.07] | 1.00% [0.96, 1.04] |
| Observer of every link | no data | - | - | - | 0.97% [0.92, 1.02] | 0.97% [0.92, 1.02] | 0.97% [0.93, 1.00] |
| Content server | no data | - | - | - | 0.97% [0.93, 1.01] | 0.97% [0.93, 1.01] | 0.97% [0.93, 1.01] |
| First hop | no data | - | - | - | 1.01% [0.96, 1.06] | 1.01% [0.95, 1.06] | 1.00% [0.96, 1.03] |
| Credential processor | no data | - | - | - | 1.01% [0.96, 1.05] | 1.01% [0.96, 1.05] | 0.98% [0.95, 1.01] |
| Gatekeeper | no data | - | - | - | 1.01% [0.96, 1.06] | 1.01% [0.96, 1.06] | 1.00% [0.96, 1.03] |
| Combined | no data | - | - | - | 1.00% [0.96, 1.04] | 1.00% [0.96, 1.04] | 0.98% [0.95, 1.01] |
| Validator | no data | - | - | - | 0.96% [0.90, 1.02] | 0.96% [0.90, 1.02] | 0.96% [0.93, 1.00] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 85 / 85 / 116 | 15 | 0.00% |
| other 95% | 41200 | 2.99 | 1.33 | 960 | 85 / 85 / 116 | 15 | 0.00% |

Per run: 0.6 s to simulate, 9.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.02.

## G1_bundle_w0, R = 300

bundle, w0 population, no system decoys. 308 real devices, 0 system decoys, 400 runs, 370,461 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.32% [0.30, 0.34] | 0.32% [0.30, 0.34] | 0.32% [0.31, 0.33] |
| Observer of every link | no data | - | - | - | 0.33% [0.31, 0.35] | 0.33% [0.31, 0.35] | 0.33% [0.31, 0.34] |
| Content server | no data | - | - | - | 0.33% [0.31, 0.34] | 0.33% [0.31, 0.34] | 0.33% [0.31, 0.34] |
| First hop | no data | - | - | - | 0.32% [0.31, 0.34] | 0.32% [0.31, 0.34] | 0.32% [0.31, 0.33] |
| Credential processor | no data | - | - | - | 0.32% [0.31, 0.34] | 0.32% [0.31, 0.34] | 0.32% [0.31, 0.33] |
| Gatekeeper | no data | - | - | - | 0.32% [0.30, 0.34] | 0.32% [0.30, 0.34] | 0.32% [0.31, 0.33] |
| Combined | no data | - | - | - | 0.32% [0.31, 0.34] | 0.32% [0.31, 0.34] | 0.32% [0.31, 0.33] |
| Validator | no data | - | - | - | 0.33% [0.31, 0.34] | 0.33% [0.31, 0.34] | 0.32% [0.31, 0.34] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.00 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |
| other 95% | 123200 | 3.00 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |

Per run: 1.8 s to simulate, 27.9 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.01.

## G1_bundle_w0_decoys, R = 10

bundle, w0 population, with system decoys. 10 real devices, 100 system decoys, 400 runs, 79,957 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.85% [0.58, 1.15] | 0.85% [0.58, 1.13] | 0.91% [0.84, 0.97] |
| Observer of every link | no data | - | - | - | 0.75% [0.51, 1.00] | 0.75% [0.52, 1.03] | 0.86% [0.79, 0.92] |
| Content server | no data | - | - | - | 0.91% [0.77, 1.07] | 0.91% [0.77, 1.06] | 9.96% [9.41, 10.53] |
| First hop | no data | - | - | - | 0.74% [0.50, 1.00] | 0.74% [0.50, 1.00] | 0.91% [0.84, 0.97] |
| Credential processor | no data | - | - | - | 0.90% [0.67, 1.15] | 0.90% [0.68, 1.14] | 0.88% [0.83, 0.93] |
| Gatekeeper | no data | - | - | - | 0.85% [0.59, 1.11] | 0.85% [0.60, 1.11] | 0.87% [0.82, 0.92] |
| Combined | no data | - | - | - | 0.84% [0.63, 1.07] | 0.84% [0.64, 1.05] | 0.87% [0.82, 0.92] |
| Validator | no data | - | - | - | 0.96% [0.83, 1.11] | 0.96% [0.83, 1.10] | 0.98% [0.91, 1.05] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.08 | 1.33 | 960 | 85 / 84 / 116 | 15 | 0.00% |
| other 95% | 4000 | 3.08 | 1.33 | 960 | 85 / 84 / 116 | 15 | 0.00% |

Per run: 1.0 s to simulate, 19.7 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.02.

## G1_bundle_w0_decoys, R = 30

bundle, w0 population, with system decoys. 31 real devices, 103 system decoys, 400 runs, 80,090 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.67% [0.53, 0.81] | 0.67% [0.54, 0.81] | 0.74% [0.70, 0.79] |
| Observer of every link | no data | - | - | - | 0.68% [0.54, 0.81] | 0.68% [0.54, 0.82] | 0.78% [0.72, 0.83] |
| Content server | no data | - | - | - | 0.69% [0.61, 0.76] | 0.69% [0.61, 0.76] | 3.30% [3.10, 3.49] |
| First hop | no data | - | - | - | 0.65% [0.53, 0.78] | 0.65% [0.53, 0.79] | 0.74% [0.70, 0.79] |
| Credential processor | no data | - | - | - | 0.69% [0.58, 0.81] | 0.69% [0.58, 0.81] | 0.75% [0.72, 0.79] |
| Gatekeeper | no data | - | - | - | 0.71% [0.58, 0.84] | 0.71% [0.58, 0.84] | 0.75% [0.70, 0.79] |
| Combined | no data | - | - | - | 0.68% [0.58, 0.79] | 0.68% [0.57, 0.79] | 0.75% [0.71, 0.79] |
| Validator | no data | - | - | - | 0.75% [0.65, 0.85] | 0.75% [0.66, 0.85] | 0.75% [0.70, 0.80] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.98 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |
| other 95% | 12400 | 2.98 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |

Per run: 0.9 s to simulate, 13.0 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.01.

## G1_bundle_w0_decoys, R = 100

bundle, w0 population, with system decoys. 103 real devices, 103 system decoys, 400 runs, 122,909 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.50% [0.44, 0.57] | 0.50% [0.44, 0.56] | 0.52% [0.49, 0.54] |
| Observer of every link | no data | - | - | - | 0.47% [0.41, 0.54] | 0.47% [0.41, 0.54] | 0.48% [0.45, 0.51] |
| Content server | no data | - | - | - | 0.47% [0.44, 0.51] | 0.47% [0.44, 0.51] | 0.97% [0.92, 1.03] |
| First hop | no data | - | - | - | 0.49% [0.43, 0.55] | 0.49% [0.43, 0.55] | 0.51% [0.48, 0.54] |
| Credential processor | no data | - | - | - | 0.52% [0.47, 0.58] | 0.52% [0.47, 0.58] | 0.50% [0.48, 0.52] |
| Gatekeeper | no data | - | - | - | 0.54% [0.48, 0.60] | 0.54% [0.48, 0.60] | 0.51% [0.48, 0.54] |
| Combined | no data | - | - | - | 0.52% [0.47, 0.57] | 0.52% [0.47, 0.57] | 0.50% [0.48, 0.52] |
| Validator | no data | - | - | - | 0.46% [0.40, 0.52] | 0.46% [0.41, 0.52] | 0.48% [0.45, 0.50] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 85 / 85 / 116 | 15 | 0.00% |
| other 95% | 41200 | 2.99 | 1.33 | 960 | 85 / 85 / 116 | 15 | 0.00% |

Per run: 1.2 s to simulate, 17.9 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.01.

## G1_bundle_w0_decoys, R = 300

bundle, w0 population, with system decoys. 308 real devices, 103 system decoys, 400 runs, 370,461 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.22% [0.20, 0.25] | 0.22% [0.21, 0.24] | 0.23% [0.22, 0.24] |
| Observer of every link | no data | - | - | - | 0.25% [0.23, 0.27] | 0.25% [0.23, 0.27] | 0.24% [0.23, 0.25] |
| Content server | no data | - | - | - | 0.24% [0.23, 0.26] | 0.24% [0.23, 0.25] | 0.32% [0.31, 0.34] |
| First hop | no data | - | - | - | 0.23% [0.21, 0.25] | 0.23% [0.21, 0.25] | 0.23% [0.22, 0.24] |
| Credential processor | no data | - | - | - | 0.24% [0.22, 0.26] | 0.24% [0.22, 0.26] | 0.24% [0.23, 0.25] |
| Gatekeeper | no data | - | - | - | 0.23% [0.21, 0.25] | 0.23% [0.21, 0.25] | 0.24% [0.23, 0.25] |
| Combined | no data | - | - | - | 0.24% [0.23, 0.26] | 0.24% [0.23, 0.26] | 0.24% [0.23, 0.25] |
| Validator | no data | - | - | - | 0.24% [0.22, 0.26] | 0.24% [0.22, 0.26] | 0.24% [0.23, 0.25] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.00 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |
| other 95% | 123200 | 3.00 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |

Per run: 2.5 s to simulate, 40.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.00.

## G1_fmech_mixed, R = 10

fmech, mixed population, no system decoys. 10 real devices, 0 system decoys, 400 runs, 80,918 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 92.35% [83.11, 98.23] | 54.46% [51.11, 57.82] | 87.95% [85.07, 90.81] | 23.81% [22.62, 24.92] | 34.81% [33.73, 35.91] | 31.86% [30.93, 32.80] |
| Content server | fail | 92.32% [86.42, 96.30] | 60.30% [56.60, 63.82] | 83.65% [81.22, 86.06] | 32.31% [31.26, 33.32] | 41.12% [40.23, 42.03] | 41.12% [40.22, 42.02] |
| First hop | fail | 92.35% [83.57, 98.37] | 54.46% [51.16, 57.94] | 87.93% [85.14, 90.63] | 23.81% [22.68, 24.96] | 34.81% [33.77, 35.91] | 31.86% [30.90, 32.74] |
| Credential processor | fail | 92.37% [83.44, 98.20] | 54.44% [50.93, 57.85] | 87.97% [85.18, 90.71] | 23.80% [22.66, 24.88] | 34.81% [33.74, 35.88] | 31.85% [30.91, 32.81] |
| Gatekeeper | fail | 92.35% [83.76, 98.30] | 54.46% [50.98, 58.00] | 87.77% [84.77, 90.53] | 23.85% [22.72, 25.00] | 34.81% [33.82, 35.86] | 31.86% [30.93, 32.80] |
| Combined | fail | 92.38% [84.40, 98.12] | 54.43% [51.33, 57.98] | 87.51% [84.57, 90.19] | 24.66% [23.52, 25.79] | 35.44% [34.41, 36.50] | 31.85% [30.89, 32.70] |
| Validator | fail | 93.78% [86.17, 98.36] | 53.94% [50.29, 57.45] | 88.28% [85.14, 91.09] | 23.58% [22.44, 24.67] | 34.67% [33.60, 35.74] | 31.74% [30.89, 32.68] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.10 | 0.34 | 83 | 48 / 48 / 77 | 0 | 0.00% |
| top 1% | 13 | 23.34 | 2.33 | 560 | 48 / 47 / 77 | 0 | 0.00% |
| top 5% | 140 | 14.38 | 1.44 | 346 | 49 / 48 / 77 | 0 | 0.00% |
| other 95% | 3860 | 2.69 | 0.30 | 73 | 48 / 49 / 77 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.3 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed, R = 30

fmech, mixed population, no system decoys. 31 real devices, 0 system decoys, 400 runs, 79,652 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 87.20% [81.39, 92.24] | 24.58% [22.51, 26.98] | 59.84% [56.71, 63.00] | 7.18% [6.47, 7.88] | 17.75% [16.90, 18.65] | 16.27% [15.59, 16.91] |
| Content server | fail | 84.44% [79.59, 88.55] | 29.59% [26.39, 33.07] | 58.25% [55.59, 61.12] | 12.14% [11.35, 12.88] | 21.39% [20.66, 22.23] | 21.39% [20.65, 22.19] |
| First hop | fail | 87.20% [81.13, 92.23] | 24.58% [22.30, 26.84] | 59.83% [56.83, 63.08] | 7.18% [6.45, 7.88] | 17.75% [16.94, 18.62] | 16.26% [15.60, 16.94] |
| Credential processor | fail | 87.20% [81.25, 92.17] | 24.58% [22.42, 26.87] | 59.82% [56.77, 62.99] | 7.18% [6.48, 7.91] | 17.74% [16.93, 18.65] | 16.26% [15.64, 16.96] |
| Gatekeeper | fail | 87.20% [81.64, 92.01] | 24.58% [22.41, 26.81] | 59.81% [56.83, 62.77] | 7.18% [6.47, 7.88] | 17.74% [16.93, 18.61] | 16.26% [15.64, 16.93] |
| Combined | fail | 86.92% [81.28, 91.70] | 24.58% [22.39, 26.89] | 59.67% [56.75, 62.65] | 7.67% [6.98, 8.39] | 18.11% [17.34, 19.02] | 16.26% [15.63, 16.97] |
| Validator | fail | 89.25% [83.96, 93.55] | 24.35% [22.25, 26.62] | 59.64% [56.86, 62.82] | 7.14% [6.46, 7.87] | 17.68% [16.88, 18.62] | 16.21% [15.61, 16.92] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.97 | 0.33 | 80 | 47 / 46 / 77 | 0 | 0.00% |
| top 1% | 63 | 27.18 | 2.71 | 653 | 46 / 44 / 77 | 0 | 0.00% |
| top 5% | 455 | 15.51 | 1.55 | 373 | 47 / 45 / 76 | 0 | 0.00% |
| other 95% | 11945 | 2.49 | 0.29 | 69 | 47 / 46 / 77 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.4 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed, R = 100

fmech, mixed population, no system decoys. 103 real devices, 0 system decoys, 400 runs, 124,194 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 61.12% [56.18, 65.66] | 11.28% [10.37, 12.26] | 35.11% [32.66, 37.61] | 1.82% [1.50, 2.14] | 9.87% [9.18, 10.65] | 8.79% [8.32, 9.31] |
| Content server | fail | 60.62% [56.31, 64.73] | 14.21% [12.77, 15.75] | 36.47% [34.26, 38.82] | 3.62% [3.24, 4.01] | 11.57% [10.90, 12.32] | 11.57% [10.89, 12.32] |
| First hop | fail | 61.13% [56.33, 65.83] | 11.28% [10.41, 12.23] | 35.11% [32.58, 37.63] | 1.82% [1.50, 2.15] | 9.87% [9.14, 10.67] | 8.79% [8.31, 9.32] |
| Credential processor | fail | 61.12% [56.29, 65.62] | 11.28% [10.39, 12.26] | 35.11% [32.77, 37.62] | 1.82% [1.50, 2.15] | 9.87% [9.15, 10.66] | 8.79% [8.33, 9.31] |
| Gatekeeper | fail | 61.12% [56.18, 65.35] | 11.28% [10.38, 12.20] | 35.10% [32.71, 37.46] | 1.82% [1.51, 2.14] | 9.87% [9.19, 10.65] | 8.79% [8.32, 9.30] |
| Combined | fail | 61.08% [56.45, 65.54] | 11.28% [10.36, 12.26] | 35.25% [32.95, 37.75] | 2.00% [1.69, 2.34] | 10.04% [9.33, 10.80] | 8.79% [8.30, 9.31] |
| Validator | fail | 61.61% [57.04, 66.38] | 11.28% [10.37, 12.25] | 35.30% [32.88, 37.70] | 1.74% [1.44, 2.07] | 9.86% [9.11, 10.67] | 8.78% [8.31, 9.30] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 0.33 | 81 | 48 / 48 / 77 | 0 | 0.00% |
| top 1% | 351 | 29.03 | 2.90 | 697 | 49 / 48 / 77 | 0 | 0.00% |
| top 5% | 1676 | 16.74 | 1.67 | 402 | 49 / 49 / 77 | 0 | 0.00% |
| other 95% | 39524 | 2.40 | 0.28 | 67 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.3 s to simulate, 2.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed, R = 300

fmech, mixed population, no system decoys. 308 real devices, 0 system decoys, 400 runs, 380,129 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 37.18% [33.80, 40.60] | 5.13% [4.80, 5.44] | 17.79% [16.50, 19.22] | 0.65% [0.53, 0.79] | 4.87% [4.53, 5.23] | 4.41% [4.20, 4.63] |
| Content server | fail | 36.07% [32.64, 39.53] | 6.94% [6.35, 7.60] | 19.65% [18.37, 21.02] | 1.40% [1.25, 1.57] | 5.89% [5.57, 6.24] | 5.89% [5.57, 6.22] |
| First hop | fail | 37.17% [33.60, 40.65] | 5.13% [4.81, 5.46] | 17.78% [16.41, 19.19] | 0.66% [0.53, 0.79] | 4.87% [4.52, 5.23] | 4.41% [4.21, 4.63] |
| Credential processor | fail | 37.18% [33.86, 40.64] | 5.13% [4.81, 5.46] | 17.78% [16.48, 19.09] | 0.66% [0.53, 0.79] | 4.87% [4.50, 5.23] | 4.41% [4.20, 4.62] |
| Gatekeeper | fail | 37.16% [33.69, 40.60] | 5.13% [4.80, 5.47] | 17.79% [16.49, 19.11] | 0.66% [0.54, 0.79] | 4.87% [4.55, 5.22] | 4.41% [4.20, 4.64] |
| Combined | fail | 37.05% [33.85, 40.49] | 5.13% [4.80, 5.48] | 17.96% [16.64, 19.38] | 0.73% [0.61, 0.86] | 4.97% [4.62, 5.32] | 4.41% [4.21, 4.62] |
| Validator | fail | 37.45% [34.11, 40.85] | 5.11% [4.78, 5.42] | 17.85% [16.59, 19.31] | 0.62% [0.50, 0.75] | 4.86% [4.53, 5.23] | 4.40% [4.20, 4.61] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 0.34 | 83 | 48 / 48 / 77 | 0 | 0.00% |
| top 1% | 1072 | 29.54 | 2.95 | 709 | 48 / 49 / 76 | 0 | 0.00% |
| top 5% | 5414 | 16.64 | 1.66 | 400 | 48 / 49 / 77 | 0 | 0.00% |
| other 95% | 117786 | 2.46 | 0.28 | 68 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.9 s to simulate, 16.8 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed_decoys, R = 10

fmech, mixed population, with system decoys. 10 real devices, 100 system decoys, 400 runs, 83,286 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 59.71% [49.61, 68.30] | 8.82% [7.62, 10.22] | 34.08% [28.61, 39.19] | 2.09% [1.52, 2.75] | 10.05% [8.11, 12.03] | 7.72% [7.08, 8.40] |
| Content server | fail | 55.05% [46.08, 62.95] | 59.90% [53.98, 65.10] | 34.39% [29.48, 39.01] | 3.89% [3.24, 4.54] | 11.47% [9.70, 13.31] | 57.39% [54.75, 60.12] |
| First hop | fail | 59.66% [50.24, 68.57] | 8.82% [7.64, 10.19] | 34.10% [28.73, 39.21] | 2.09% [1.50, 2.69] | 10.05% [8.20, 12.04] | 7.72% [7.09, 8.37] |
| Credential processor | fail | 59.71% [50.45, 68.76] | 8.82% [7.57, 10.21] | 34.08% [28.87, 39.27] | 2.09% [1.53, 2.72] | 10.04% [8.14, 11.99] | 7.72% [7.08, 8.41] |
| Gatekeeper | fail | 59.71% [49.90, 68.53] | 8.82% [7.51, 10.19] | 34.09% [28.50, 39.00] | 2.12% [1.53, 2.72] | 10.07% [8.19, 11.97] | 7.70% [7.08, 8.38] |
| Combined | fail | 59.17% [49.63, 68.03] | 8.82% [7.60, 10.32] | 34.12% [28.76, 39.39] | 2.27% [1.69, 2.88] | 10.20% [8.35, 12.14] | 7.72% [7.08, 8.40] |
| Validator | fail | 58.82% [47.53, 69.09] | 8.77% [7.60, 10.03] | 33.46% [28.01, 38.88] | 2.17% [1.54, 2.83] | 9.96% [8.14, 12.01] | 7.66% [7.03, 8.37] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.19 | 0.35 | 85 | 49 / 49 / 77 | 0 | 0.00% |
| top 1% | 35 | 29.11 | 2.91 | 699 | 49 / 49 / 77 | 0 | 0.00% |
| top 5% | 188 | 16.42 | 1.64 | 394 | 49 / 49 / 77 | 0 | 0.00% |
| other 95% | 3812 | 2.54 | 0.29 | 70 | 49 / 49 / 77 | 0 | 0.00% |

Per run: 0.5 s to simulate, 11.8 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed_decoys, R = 30

fmech, mixed population, with system decoys. 31 real devices, 103 system decoys, 400 runs, 78,120 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 42.86% [34.05, 52.36] | 7.15% [6.47, 7.93] | 24.86% [20.89, 29.04] | 2.15% [1.61, 2.74] | 6.82% [5.84, 7.86] | 6.35% [6.01, 6.72] |
| Content server | fail | 43.49% [36.46, 50.64] | 30.07% [27.29, 33.08] | 26.86% [23.53, 30.44] | 3.70% [3.14, 4.30] | 8.46% [7.56, 9.36] | 29.46% [28.03, 30.96] |
| First hop | fail | 42.85% [33.88, 51.94] | 7.16% [6.44, 7.95] | 24.91% [20.93, 29.47] | 2.15% [1.61, 2.78] | 6.83% [5.80, 7.86] | 6.33% [5.97, 6.70] |
| Credential processor | fail | 42.86% [34.13, 52.61] | 7.15% [6.42, 7.96] | 24.86% [20.98, 28.98] | 2.15% [1.61, 2.73] | 6.82% [5.80, 7.86] | 6.34% [5.99, 6.69] |
| Gatekeeper | fail | 42.86% [33.94, 52.12] | 7.15% [6.45, 7.90] | 24.88% [20.80, 29.03] | 2.15% [1.61, 2.77] | 6.82% [5.78, 7.91] | 6.34% [5.96, 6.73] |
| Combined | fail | 42.90% [34.38, 52.34] | 7.16% [6.44, 7.97] | 25.09% [21.11, 29.10] | 2.31% [1.76, 2.92] | 6.99% [6.04, 8.03] | 6.34% [5.97, 6.70] |
| Validator | fail | 43.52% [34.00, 52.75] | 7.23% [6.52, 8.01] | 24.86% [20.82, 29.13] | 2.17% [1.60, 2.77] | 6.84% [5.80, 7.86] | 6.30% [5.93, 6.64] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.91 | 0.33 | 79 | 47 / 46 / 77 | 0 | 0.00% |
| top 1% | 83 | 26.66 | 2.66 | 640 | 47 / 47 / 77 | 0 | 0.00% |
| top 5% | 454 | 15.87 | 1.59 | 381 | 47 / 46 / 77 | 0 | 0.00% |
| other 95% | 11946 | 2.42 | 0.28 | 67 | 47 / 46 / 77 | 0 | 0.00% |

Per run: 0.5 s to simulate, 5.4 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed_decoys, R = 100

fmech, mixed population, with system decoys. 103 real devices, 103 system decoys, 400 runs, 123,680 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 40.84% [34.44, 46.61] | 6.50% [5.77, 7.28] | 21.26% [18.36, 24.22] | 1.16% [0.89, 1.47] | 5.94% [5.14, 6.76] | 5.39% [5.00, 5.82] |
| Content server | fail | 40.29% [34.21, 46.37] | 15.66% [13.68, 17.54] | 23.24% [20.49, 26.00] | 2.29% [1.96, 2.63] | 7.27% [6.55, 8.03] | 13.88% [12.97, 14.87] |
| First hop | fail | 40.84% [34.65, 47.28] | 6.50% [5.81, 7.27] | 21.31% [18.39, 24.39] | 1.16% [0.90, 1.45] | 5.95% [5.16, 6.73] | 5.39% [5.00, 5.84] |
| Credential processor | fail | 40.84% [34.65, 46.77] | 6.50% [5.76, 7.25] | 21.26% [18.49, 24.18] | 1.16% [0.89, 1.45] | 5.94% [5.16, 6.79] | 5.39% [4.98, 5.82] |
| Gatekeeper | fail | 40.87% [34.26, 46.95] | 6.49% [5.78, 7.28] | 21.28% [18.38, 24.27] | 1.14% [0.87, 1.44] | 5.93% [5.13, 6.79] | 5.40% [4.98, 5.85] |
| Combined | fail | 40.79% [34.53, 46.72] | 6.50% [5.77, 7.30] | 21.48% [18.70, 24.31] | 1.27% [1.00, 1.56] | 6.08% [5.28, 6.93] | 5.39% [4.99, 5.85] |
| Validator | fail | 41.16% [34.83, 47.26] | 6.47% [5.76, 7.30] | 21.57% [18.71, 24.49] | 1.13% [0.86, 1.40] | 5.99% [5.21, 6.79] | 5.38% [4.97, 5.83] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.98 | 0.33 | 80 | 48 / 48 / 77 | 0 | 0.00% |
| top 1% | 347 | 29.54 | 2.95 | 709 | 48 / 48 / 77 | 0 | 0.00% |
| top 5% | 1660 | 16.90 | 1.69 | 406 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 39540 | 2.40 | 0.28 | 67 | 48 / 49 / 77 | 0 | 0.00% |

Per run: 0.6 s to simulate, 7.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed_decoys, R = 300

fmech, mixed population, with system decoys. 308 real devices, 103 system decoys, 400 runs, 380,085 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 28.82% [25.21, 32.65] | 4.12% [3.81, 4.45] | 14.23% [12.81, 15.80] | 0.44% [0.33, 0.56] | 3.76% [3.39, 4.14] | 3.53% [3.33, 3.75] |
| Content server | fail | 29.52% [26.08, 33.11] | 7.51% [6.79, 8.25] | 16.13% [14.78, 17.54] | 1.10% [0.95, 1.26] | 4.72% [4.37, 5.08] | 6.35% [5.98, 6.74] |
| First hop | fail | 28.80% [25.11, 32.46] | 4.12% [3.80, 4.48] | 14.24% [12.81, 15.79] | 0.44% [0.34, 0.56] | 3.76% [3.40, 4.16] | 3.53% [3.32, 3.74] |
| Credential processor | fail | 28.81% [25.04, 32.46] | 4.12% [3.78, 4.46] | 14.23% [12.83, 15.77] | 0.44% [0.34, 0.55] | 3.76% [3.39, 4.15] | 3.53% [3.32, 3.75] |
| Gatekeeper | fail | 28.88% [25.25, 32.44] | 4.11% [3.79, 4.47] | 14.25% [12.77, 15.83] | 0.44% [0.34, 0.55] | 3.77% [3.41, 4.15] | 3.53% [3.32, 3.75] |
| Combined | fail | 28.88% [25.19, 32.44] | 4.12% [3.79, 4.47] | 14.43% [12.96, 15.99] | 0.51% [0.40, 0.62] | 3.86% [3.49, 4.26] | 3.53% [3.32, 3.76] |
| Validator | fail | 29.33% [25.90, 33.10] | 4.07% [3.75, 4.42] | 14.21% [12.71, 15.79] | 0.45% [0.35, 0.56] | 3.76% [3.38, 4.16] | 3.50% [3.30, 3.72] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 0.34 | 83 | 48 / 48 / 77 | 0 | 0.00% |
| top 1% | 1085 | 29.45 | 2.94 | 707 | 48 / 48 / 76 | 0 | 0.00% |
| top 5% | 5355 | 16.76 | 1.67 | 403 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 117845 | 2.46 | 0.28 | 68 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 1.3 s to simulate, 29.3 s to score, 1.15 GB peak. Records not published: 1. Published after the end of the traffic: 0.

## G1_fmech_w0, R = 10

fmech, w0 population, no system decoys. 10 real devices, 0 system decoys, 400 runs, 79,957 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 19.11% [18.96, 19.27] | 19.11% [18.97, 19.28] | 18.62% [18.50, 18.75] |
| Content server | no data | - | - | - | 29.11% [28.92, 29.32] | 29.11% [28.91, 29.31] | 29.11% [28.91, 29.31] |
| First hop | no data | - | - | - | 19.11% [18.95, 19.27] | 19.11% [18.96, 19.27] | 18.63% [18.50, 18.75] |
| Credential processor | no data | - | - | - | 19.12% [18.95, 19.27] | 19.12% [18.97, 19.27] | 18.62% [18.50, 18.75] |
| Gatekeeper | no data | - | - | - | 19.12% [18.96, 19.27] | 19.12% [18.96, 19.27] | 18.62% [18.50, 18.75] |
| Combined | no data | - | - | - | 20.11% [19.97, 20.26] | 20.11% [19.97, 20.26] | 18.62% [18.50, 18.75] |
| Validator | no data | - | - | - | 18.80% [18.63, 18.97] | 18.80% [18.64, 18.97] | 18.35% [18.22, 18.48] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.08 | 0.32 | 77 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 4000 | 3.08 | 0.32 | 77 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.2 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0, R = 30

fmech, w0 population, no system decoys. 31 real devices, 0 system decoys, 400 runs, 80,090 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 7.40% [7.29, 7.51] | 7.40% [7.29, 7.51] | 7.17% [7.10, 7.24] |
| Content server | no data | - | - | - | 12.44% [12.29, 12.60] | 12.44% [12.30, 12.58] | 12.44% [12.29, 12.59] |
| First hop | no data | - | - | - | 7.39% [7.28, 7.51] | 7.39% [7.28, 7.50] | 7.17% [7.10, 7.24] |
| Credential processor | no data | - | - | - | 7.40% [7.29, 7.51] | 7.40% [7.28, 7.51] | 7.17% [7.10, 7.23] |
| Gatekeeper | no data | - | - | - | 7.39% [7.28, 7.51] | 7.39% [7.28, 7.50] | 7.17% [7.10, 7.24] |
| Combined | no data | - | - | - | 7.89% [7.79, 8.00] | 7.89% [7.79, 8.00] | 7.17% [7.10, 7.23] |
| Validator | no data | - | - | - | 7.21% [7.10, 7.32] | 7.21% [7.10, 7.32] | 7.00% [6.92, 7.07] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.98 | 0.31 | 75 | 47 / 46 / 77 | 0 | 0.00% |
| other 95% | 12400 | 2.98 | 0.31 | 75 | 47 / 46 / 77 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.4 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0, R = 100

fmech, w0 population, no system decoys. 103 real devices, 0 system decoys, 400 runs, 122,909 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 2.55% [2.49, 2.61] | 2.55% [2.49, 2.61] | 2.48% [2.45, 2.50] |
| Content server | no data | - | - | - | 4.61% [4.53, 4.68] | 4.61% [4.53, 4.68] | 4.61% [4.53, 4.68] |
| First hop | no data | - | - | - | 2.55% [2.50, 2.61] | 2.55% [2.49, 2.61] | 2.48% [2.45, 2.50] |
| Credential processor | no data | - | - | - | 2.55% [2.49, 2.61] | 2.55% [2.50, 2.61] | 2.48% [2.45, 2.50] |
| Gatekeeper | no data | - | - | - | 2.55% [2.49, 2.62] | 2.55% [2.49, 2.61] | 2.48% [2.45, 2.50] |
| Combined | no data | - | - | - | 2.76% [2.70, 2.82] | 2.76% [2.70, 2.81] | 2.48% [2.45, 2.50] |
| Validator | no data | - | - | - | 2.51% [2.44, 2.57] | 2.51% [2.44, 2.57] | 2.42% [2.39, 2.45] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 0.31 | 76 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 41200 | 2.99 | 0.31 | 76 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.3 s to simulate, 1.7 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0, R = 300

fmech, w0 population, no system decoys. 308 real devices, 0 system decoys, 400 runs, 370,461 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.96% [0.94, 0.98] | 0.96% [0.94, 0.98] | 0.92% [0.91, 0.93] |
| Content server | no data | - | - | - | 1.79% [1.76, 1.82] | 1.79% [1.77, 1.82] | 1.79% [1.77, 1.82] |
| First hop | no data | - | - | - | 0.96% [0.94, 0.98] | 0.96% [0.94, 0.98] | 0.92% [0.91, 0.93] |
| Credential processor | no data | - | - | - | 0.96% [0.94, 0.98] | 0.96% [0.94, 0.98] | 0.92% [0.91, 0.93] |
| Gatekeeper | no data | - | - | - | 0.96% [0.94, 0.98] | 0.96% [0.94, 0.98] | 0.92% [0.91, 0.93] |
| Combined | no data | - | - | - | 1.04% [1.02, 1.06] | 1.04% [1.02, 1.06] | 0.92% [0.91, 0.93] |
| Validator | no data | - | - | - | 0.93% [0.91, 0.95] | 0.93% [0.91, 0.95] | 0.89% [0.88, 0.90] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.00 | 0.32 | 76 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 123200 | 3.00 | 0.32 | 76 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.9 s to simulate, 12.8 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0_decoys, R = 10

fmech, w0 population, with system decoys. 10 real devices, 100 system decoys, 400 runs, 79,957 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 2.63% [2.34, 2.93] | 2.63% [2.34, 2.93] | 2.31% [2.28, 2.35] |
| Content server | no data | - | - | - | 4.34% [4.16, 4.53] | 4.34% [4.16, 4.52] | 35.20% [34.58, 35.87] |
| First hop | no data | - | - | - | 2.62% [2.33, 2.93] | 2.62% [2.33, 2.93] | 2.31% [2.28, 2.35] |
| Credential processor | no data | - | - | - | 2.63% [2.35, 2.92] | 2.63% [2.34, 2.92] | 2.31% [2.28, 2.35] |
| Gatekeeper | no data | - | - | - | 2.61% [2.32, 2.90] | 2.61% [2.31, 2.92] | 2.31% [2.28, 2.35] |
| Combined | no data | - | - | - | 2.79% [2.52, 3.07] | 2.79% [2.52, 3.07] | 2.31% [2.28, 2.35] |
| Validator | no data | - | - | - | 2.59% [2.29, 2.87] | 2.59% [2.30, 2.91] | 2.28% [2.24, 2.31] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.08 | 0.32 | 77 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 4000 | 3.08 | 0.32 | 77 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.5 s to simulate, 9.8 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0_decoys, R = 30

fmech, w0 population, with system decoys. 31 real devices, 103 system decoys, 400 runs, 80,090 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.89% [1.68, 2.12] | 1.89% [1.65, 2.12] | 1.95% [1.91, 1.98] |
| Content server | no data | - | - | - | 3.41% [3.27, 3.55] | 3.41% [3.26, 3.55] | 14.31% [13.98, 14.64] |
| First hop | no data | - | - | - | 1.89% [1.67, 2.11] | 1.89% [1.68, 2.12] | 1.95% [1.91, 1.98] |
| Credential processor | no data | - | - | - | 1.89% [1.67, 2.12] | 1.89% [1.68, 2.10] | 1.94% [1.91, 1.98] |
| Gatekeeper | no data | - | - | - | 1.90% [1.67, 2.13] | 1.90% [1.68, 2.13] | 1.95% [1.91, 1.98] |
| Combined | no data | - | - | - | 2.04% [1.84, 2.26] | 2.04% [1.84, 2.26] | 1.95% [1.91, 1.98] |
| Validator | no data | - | - | - | 1.97% [1.73, 2.20] | 1.97% [1.74, 2.21] | 1.90% [1.86, 1.93] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.98 | 0.31 | 75 | 47 / 46 / 77 | 0 | 0.00% |
| other 95% | 12400 | 2.98 | 0.31 | 75 | 47 / 46 / 77 | 0 | 0.00% |

Per run: 0.4 s to simulate, 4.5 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0_decoys, R = 100

fmech, w0 population, with system decoys. 103 real devices, 103 system decoys, 400 runs, 122,909 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.32% [1.21, 1.44] | 1.32% [1.21, 1.44] | 1.33% [1.31, 1.35] |
| Content server | no data | - | - | - | 2.55% [2.45, 2.64] | 2.55% [2.45, 2.65] | 4.96% [4.86, 5.06] |
| First hop | no data | - | - | - | 1.32% [1.20, 1.44] | 1.32% [1.21, 1.44] | 1.33% [1.32, 1.35] |
| Credential processor | no data | - | - | - | 1.32% [1.21, 1.44] | 1.32% [1.21, 1.44] | 1.33% [1.31, 1.35] |
| Gatekeeper | no data | - | - | - | 1.33% [1.21, 1.44] | 1.33% [1.21, 1.45] | 1.33% [1.31, 1.35] |
| Combined | no data | - | - | - | 1.44% [1.33, 1.55] | 1.44% [1.33, 1.55] | 1.33% [1.31, 1.35] |
| Validator | no data | - | - | - | 1.40% [1.28, 1.52] | 1.40% [1.28, 1.52] | 1.29% [1.27, 1.31] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 0.31 | 76 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 41200 | 2.99 | 0.31 | 76 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.6 s to simulate, 5.8 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0_decoys, R = 300

fmech, w0 population, with system decoys. 308 real devices, 103 system decoys, 400 runs, 370,461 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.75% [0.72, 0.79] | 0.75% [0.72, 0.79] | 0.71% [0.70, 0.72] |
| Content server | no data | - | - | - | 1.36% [1.33, 1.39] | 1.36% [1.33, 1.39] | 1.82% [1.79, 1.85] |
| First hop | no data | - | - | - | 0.75% [0.72, 0.79] | 0.75% [0.72, 0.79] | 0.71% [0.70, 0.72] |
| Credential processor | no data | - | - | - | 0.75% [0.72, 0.79] | 0.75% [0.72, 0.79] | 0.71% [0.70, 0.72] |
| Gatekeeper | no data | - | - | - | 0.75% [0.72, 0.79] | 0.75% [0.72, 0.79] | 0.71% [0.70, 0.72] |
| Combined | no data | - | - | - | 0.82% [0.78, 0.85] | 0.82% [0.78, 0.85] | 0.71% [0.70, 0.72] |
| Validator | no data | - | - | - | 0.71% [0.67, 0.74] | 0.71% [0.67, 0.74] | 0.69% [0.68, 0.70] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.00 | 0.32 | 76 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 123200 | 3.00 | 0.32 | 76 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 1.2 s to simulate, 21.7 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed, R = 10

none, mixed population, no system decoys. 10 real devices, 0 system decoys, 400 runs, 80,918 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 92.45% [86.92, 96.28] | 60.57% [56.85, 64.09] | 83.83% [81.41, 86.17] | 32.72% [31.68, 33.79] | 41.48% [40.59, 42.42] | 41.49% [40.61, 42.43] |
| Content server | fail | 92.30% [86.80, 95.96] | 61.52% [57.98, 64.80] | 83.51% [81.28, 85.78] | 35.77% [34.72, 36.83] | 43.96% [43.10, 44.90] | 43.96% [43.07, 44.88] |
| First hop | fail | 92.39% [87.08, 96.22] | 60.57% [56.84, 64.16] | 83.82% [81.43, 86.14] | 32.73% [31.65, 33.84] | 41.49% [40.58, 42.39] | 41.50% [40.61, 42.45] |
| Credential processor | fail | 92.41% [87.07, 96.00] | 60.57% [57.12, 63.99] | 83.86% [81.32, 86.30] | 32.70% [31.63, 33.82] | 41.47% [40.59, 42.46] | 41.48% [40.57, 42.41] |
| Gatekeeper | fail | 92.18% [86.61, 95.95] | 60.71% [56.91, 64.28] | 83.61% [81.12, 85.86] | 32.77% [31.69, 33.88] | 41.49% [40.55, 42.35] | 41.50% [40.63, 42.42] |
| Combined | fail | 92.38% [87.20, 96.11] | 60.60% [56.90, 63.86] | 83.79% [81.28, 86.04] | 33.01% [31.93, 34.07] | 41.72% [40.82, 42.65] | 41.49% [40.56, 42.43] |
| Validator | fail | 90.97% [85.06, 94.91] | 61.52% [57.85, 65.48] | 81.13% [78.76, 83.44] | 34.25% [33.24, 35.24] | 42.29% [41.37, 43.22] | 42.31% [41.39, 43.22] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.10 | 0.10 | 74 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 13 | 23.34 | 0.78 | 560 | 20 / 19 / 28 | 0 | 0.00% |
| top 5% | 140 | 14.38 | 0.48 | 345 | 20 / 19 / 28 | 0 | 0.00% |
| other 95% | 3860 | 2.69 | 0.09 | 65 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.9 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed, R = 30

none, mixed population, no system decoys. 31 real devices, 0 system decoys, 400 runs, 79,652 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 84.35% [79.48, 88.46] | 29.84% [26.55, 33.23] | 58.16% [55.35, 60.92] | 12.32% [11.59, 13.09] | 21.52% [20.76, 22.34] | 21.57% [20.83, 22.40] |
| Content server | fail | 83.53% [78.73, 87.49] | 30.52% [27.17, 33.88] | 58.28% [55.49, 61.11] | 13.93% [13.14, 14.74] | 22.83% [22.10, 23.66] | 22.83% [22.09, 23.68] |
| First hop | fail | 84.34% [79.66, 88.40] | 29.83% [26.50, 33.35] | 58.19% [55.38, 61.02] | 12.31% [11.53, 13.08] | 21.52% [20.72, 22.38] | 21.57% [20.81, 22.41] |
| Credential processor | fail | 84.38% [79.71, 88.44] | 29.84% [26.52, 33.28] | 58.20% [55.42, 61.01] | 12.30% [11.54, 13.07] | 21.51% [20.74, 22.37] | 21.57% [20.83, 22.39] |
| Gatekeeper | fail | 84.22% [79.34, 88.04] | 29.87% [26.88, 33.39] | 58.04% [55.26, 60.94] | 12.34% [11.61, 13.13] | 21.51% [20.80, 22.33] | 21.57% [20.83, 22.39] |
| Combined | fail | 84.25% [79.56, 88.10] | 29.84% [26.60, 33.19] | 58.19% [55.44, 60.98] | 12.46% [11.73, 13.24] | 21.64% [20.90, 22.51] | 21.57% [20.84, 22.39] |
| Validator | fail | 81.72% [76.53, 86.22] | 30.62% [27.45, 34.16] | 56.60% [54.09, 59.39] | 13.39% [12.69, 14.17] | 22.06% [21.32, 22.88] | 22.13% [21.35, 22.98] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.97 | 0.10 | 71 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 63 | 27.18 | 0.90 | 652 | 20 / 19 / 28 | 0 | 0.00% |
| top 5% | 455 | 15.51 | 0.52 | 372 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 11945 | 2.49 | 0.08 | 60 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.1 s to simulate, 1.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed, R = 100

none, mixed population, no system decoys. 103 real devices, 0 system decoys, 400 runs, 124,194 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 60.50% [56.11, 64.85] | 14.14% [12.84, 15.52] | 36.36% [34.16, 38.69] | 3.69% [3.30, 4.09] | 11.59% [10.89, 12.34] | 11.62% [10.98, 12.34] |
| Content server | fail | 60.48% [56.22, 64.58] | 14.67% [13.22, 16.24] | 36.79% [34.57, 39.13] | 4.18% [3.79, 4.60] | 12.07% [11.45, 12.79] | 12.07% [11.42, 12.79] |
| First hop | fail | 60.57% [56.30, 64.82] | 14.14% [12.82, 15.57] | 36.39% [34.23, 38.80] | 3.69% [3.31, 4.10] | 11.60% [10.90, 12.37] | 11.62% [10.97, 12.34] |
| Credential processor | fail | 60.57% [55.95, 64.74] | 14.14% [12.76, 15.55] | 36.40% [34.14, 38.66] | 3.69% [3.28, 4.10] | 11.60% [10.95, 12.30] | 11.63% [10.97, 12.32] |
| Gatekeeper | fail | 60.56% [56.14, 64.85] | 14.16% [12.86, 15.52] | 36.39% [34.06, 38.60] | 3.71% [3.32, 4.11] | 11.62% [10.92, 12.37] | 11.63% [10.98, 12.33] |
| Combined | fail | 60.57% [56.42, 64.59] | 14.15% [12.84, 15.65] | 36.44% [34.27, 38.75] | 3.74% [3.36, 4.12] | 11.65% [10.99, 12.40] | 11.63% [10.96, 12.32] |
| Validator | fail | 59.25% [54.85, 63.50] | 14.53% [13.20, 15.94] | 35.88% [33.55, 38.40] | 4.03% [3.64, 4.44] | 11.74% [11.05, 12.44] | 11.80% [11.12, 12.50] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 351 | 29.03 | 0.97 | 697 | 19 / 19 / 28 | 0 | 0.00% |
| top 5% | 1676 | 16.74 | 0.56 | 402 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 39524 | 2.40 | 0.08 | 58 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.2 s to simulate, 3.0 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed, R = 300

none, mixed population, no system decoys. 308 real devices, 0 system decoys, 400 runs, 380,129 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 36.08% [32.90, 39.36] | 6.86% [6.30, 7.41] | 19.75% [18.39, 21.10] | 1.39% [1.24, 1.56] | 5.91% [5.59, 6.25] | 5.88% [5.60, 6.17] |
| Content server | fail | 36.17% [32.79, 39.37] | 7.13% [6.53, 7.73] | 20.02% [18.73, 21.35] | 1.53% [1.36, 1.70] | 6.08% [5.77, 6.41] | 6.08% [5.76, 6.41] |
| First hop | fail | 36.07% [32.76, 39.41] | 6.86% [6.34, 7.40] | 19.75% [18.49, 21.00] | 1.40% [1.24, 1.57] | 5.91% [5.58, 6.23] | 5.88% [5.60, 6.17] |
| Credential processor | fail | 36.08% [32.81, 39.20] | 6.86% [6.33, 7.42] | 19.75% [18.48, 21.07] | 1.40% [1.24, 1.56] | 5.91% [5.60, 6.24] | 5.88% [5.60, 6.19] |
| Gatekeeper | fail | 36.03% [32.83, 39.28] | 6.86% [6.31, 7.43] | 19.74% [18.37, 21.10] | 1.40% [1.24, 1.56] | 5.91% [5.59, 6.24] | 5.88% [5.58, 6.17] |
| Combined | fail | 36.08% [32.84, 39.39] | 6.86% [6.33, 7.42] | 19.77% [18.49, 21.06] | 1.41% [1.25, 1.57] | 5.93% [5.60, 6.25] | 5.88% [5.61, 6.18] |
| Validator | fail | 36.24% [32.93, 39.70] | 6.89% [6.35, 7.45] | 19.75% [18.37, 21.07] | 1.39% [1.24, 1.56] | 5.91% [5.59, 6.23] | 5.89% [5.60, 6.19] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 0.10 | 74 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 1072 | 29.54 | 0.98 | 709 | 19 / 19 / 28 | 0 | 0.00% |
| top 5% | 5414 | 16.64 | 0.55 | 399 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 117786 | 2.46 | 0.08 | 59 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.8 s to simulate, 21.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed_decoys, R = 10

none, mixed population, with system decoys. 10 real devices, 100 system decoys, 400 runs, 83,286 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 55.65% [46.59, 63.50] | 12.52% [10.52, 14.79] | 34.78% [29.82, 39.22] | 3.92% [3.28, 4.55] | 11.59% [9.72, 13.42] | 11.79% [10.91, 12.73] |
| Content server | fail | 55.12% [46.54, 62.78] | 61.14% [55.64, 65.95] | 35.00% [30.09, 39.37] | 4.24% [3.58, 4.93] | 11.89% [10.23, 13.79] | 58.63% [56.19, 61.28] |
| First hop | fail | 55.59% [46.49, 63.62] | 12.52% [10.55, 14.94] | 34.74% [29.65, 39.55] | 3.92% [3.27, 4.59] | 11.59% [9.89, 13.44] | 11.80% [10.88, 12.75] |
| Credential processor | fail | 55.61% [46.74, 63.48] | 12.51% [10.56, 14.91] | 34.73% [29.85, 39.27] | 3.92% [3.27, 4.58] | 11.58% [9.71, 13.41] | 11.79% [10.90, 12.76] |
| Gatekeeper | fail | 55.60% [46.48, 63.68] | 12.48% [10.47, 14.86] | 34.70% [29.65, 39.41] | 3.88% [3.27, 4.55] | 11.54% [9.72, 13.46] | 11.77% [10.88, 12.68] |
| Combined | fail | 55.54% [47.03, 63.55] | 12.51% [10.49, 14.97] | 34.75% [29.45, 39.43] | 3.95% [3.32, 4.66] | 11.61% [9.86, 13.54] | 11.79% [10.91, 12.78] |
| Validator | fail | 53.43% [44.32, 61.20] | 12.94% [10.85, 15.38] | 34.06% [29.52, 38.48] | 4.17% [3.57, 4.80] | 11.61% [9.83, 13.30] | 11.87% [10.99, 12.81] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.19 | 0.11 | 77 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 35 | 29.11 | 0.97 | 699 | 20 / 19 / 28 | 0 | 0.00% |
| top 5% | 188 | 16.42 | 0.55 | 394 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 3812 | 2.54 | 0.08 | 61 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.5 s to simulate, 31.5 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed_decoys, R = 30

none, mixed population, with system decoys. 31 real devices, 103 system decoys, 400 runs, 78,120 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 43.22% [36.05, 50.11] | 9.06% [8.14, 10.09] | 26.67% [23.19, 30.21] | 3.85% [3.25, 4.47] | 8.53% [7.61, 9.51] | 8.99% [8.54, 9.49] |
| Content server | fail | 43.65% [36.58, 50.66] | 31.33% [28.48, 34.44] | 27.30% [23.98, 30.82] | 4.15% [3.55, 4.73] | 8.91% [8.03, 9.87] | 30.82% [29.45, 32.19] |
| First hop | fail | 43.29% [36.19, 50.14] | 9.06% [8.14, 10.06] | 26.70% [23.29, 30.29] | 3.84% [3.27, 4.47] | 8.54% [7.62, 9.54] | 8.99% [8.52, 9.47] |
| Credential processor | fail | 43.22% [36.36, 50.73] | 9.05% [8.12, 10.07] | 26.69% [23.35, 30.32] | 3.85% [3.26, 4.44] | 8.54% [7.57, 9.46] | 8.98% [8.51, 9.43] |
| Gatekeeper | fail | 43.10% [36.36, 50.35] | 9.07% [8.15, 10.14] | 26.79% [23.41, 30.10] | 3.80% [3.19, 4.44] | 8.53% [7.62, 9.47] | 8.98% [8.53, 9.44] |
| Combined | fail | 43.26% [36.42, 50.31] | 9.06% [8.11, 10.03] | 26.76% [23.34, 30.24] | 3.87% [3.28, 4.44] | 8.57% [7.69, 9.57] | 8.99% [8.52, 9.47] |
| Validator | fail | 42.27% [36.06, 48.63] | 9.40% [8.49, 10.36] | 26.85% [23.81, 30.26] | 3.95% [3.38, 4.54] | 8.66% [7.77, 9.54] | 9.10% [8.64, 9.57] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.91 | 0.10 | 70 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 83 | 26.66 | 0.89 | 640 | 19 / 19 / 28 | 0 | 0.00% |
| top 5% | 454 | 15.87 | 0.53 | 381 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 11946 | 2.42 | 0.08 | 58 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.4 s to simulate, 10.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed_decoys, R = 100

none, mixed population, with system decoys. 103 real devices, 103 system decoys, 400 runs, 123,680 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 39.94% [33.98, 46.09] | 8.65% [7.56, 9.83] | 23.33% [20.65, 26.16] | 2.33% [2.00, 2.68] | 7.32% [6.58, 8.11] | 7.57% [7.05, 8.13] |
| Content server | fail | 40.54% [34.65, 46.20] | 16.24% [14.29, 18.25] | 23.89% [21.28, 26.59] | 2.47% [2.16, 2.84] | 7.57% [6.78, 8.33] | 14.45% [13.53, 15.38] |
| First hop | fail | 39.95% [33.68, 45.86] | 8.66% [7.52, 9.90] | 23.34% [20.72, 26.18] | 2.32% [1.98, 2.70] | 7.32% [6.58, 8.15] | 7.57% [7.03, 8.14] |
| Credential processor | fail | 39.95% [33.62, 46.16] | 8.66% [7.47, 9.85] | 23.34% [20.56, 26.01] | 2.33% [1.97, 2.69] | 7.33% [6.52, 8.11] | 7.57% [7.04, 8.11] |
| Gatekeeper | fail | 39.98% [33.72, 45.91] | 8.65% [7.54, 9.80] | 23.32% [20.69, 26.18] | 2.32% [1.99, 2.68] | 7.31% [6.55, 8.12] | 7.57% [7.04, 8.15] |
| Combined | fail | 40.02% [33.53, 46.15] | 8.66% [7.54, 9.86] | 23.40% [20.65, 25.96] | 2.34% [2.00, 2.69] | 7.35% [6.61, 8.19] | 7.57% [7.05, 8.13] |
| Validator | fail | 40.40% [34.14, 46.17] | 8.90% [7.80, 9.99] | 23.45% [20.80, 26.22] | 2.32% [1.98, 2.66] | 7.34% [6.61, 8.14] | 7.64% [7.13, 8.22] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.98 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 347 | 29.54 | 0.98 | 709 | 19 / 19 / 28 | 0 | 0.00% |
| top 5% | 1660 | 16.90 | 0.56 | 406 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 39540 | 2.40 | 0.08 | 58 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.6 s to simulate, 9.3 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed_decoys, R = 300

none, mixed population, with system decoys. 308 real devices, 103 system decoys, 400 runs, 380,085 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 29.59% [26.03, 33.00] | 5.67% [5.19, 6.19] | 16.15% [14.80, 17.65] | 1.13% [0.98, 1.29] | 4.74% [4.40, 5.12] | 4.84% [4.56, 5.13] |
| Content server | fail | 29.84% [26.42, 33.38] | 7.74% [7.02, 8.55] | 16.41% [15.01, 17.88] | 1.23% [1.08, 1.40] | 4.88% [4.55, 5.23] | 6.55% [6.18, 6.93] |
| First hop | fail | 29.62% [26.02, 33.15] | 5.67% [5.19, 6.19] | 16.16% [14.78, 17.63] | 1.12% [0.97, 1.29] | 4.74% [4.42, 5.11] | 4.84% [4.58, 5.13] |
| Credential processor | fail | 29.60% [26.25, 33.06] | 5.67% [5.18, 6.21] | 16.16% [14.83, 17.68] | 1.13% [0.98, 1.28] | 4.74% [4.39, 5.10] | 4.84% [4.58, 5.11] |
| Gatekeeper | fail | 29.60% [26.11, 33.09] | 5.67% [5.15, 6.19] | 16.13% [14.68, 17.50] | 1.12% [0.97, 1.28] | 4.73% [4.40, 5.09] | 4.84% [4.58, 5.12] |
| Combined | fail | 29.64% [26.13, 33.28] | 5.67% [5.19, 6.23] | 16.18% [14.85, 17.66] | 1.13% [0.97, 1.29] | 4.75% [4.42, 5.11] | 4.84% [4.59, 5.12] |
| Validator | fail | 29.43% [25.99, 33.06] | 5.63% [5.14, 6.19] | 16.05% [14.67, 17.47] | 1.14% [0.99, 1.30] | 4.73% [4.38, 5.11] | 4.84% [4.59, 5.13] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 0.10 | 74 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 1085 | 29.45 | 0.98 | 707 | 19 / 19 / 28 | 0 | 0.00% |
| top 5% | 5355 | 16.76 | 0.56 | 402 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 117845 | 2.46 | 0.08 | 59 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 1.2 s to simulate, 35.0 s to score, 1.15 GB peak. Records not published: 1. Published after the end of the traffic: 0.

## G1_none_w0, R = 10

none, w0 population, no system decoys. 10 real devices, 0 system decoys, 400 runs, 79,957 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 29.58% [29.35, 29.83] | 29.58% [29.34, 29.83] | 29.57% [29.32, 29.82] |
| Content server | no data | - | - | - | 33.13% [32.89, 33.36] | 33.13% [32.91, 33.37] | 33.13% [32.89, 33.36] |
| First hop | no data | - | - | - | 29.58% [29.34, 29.82] | 29.58% [29.33, 29.82] | 29.57% [29.33, 29.79] |
| Credential processor | no data | - | - | - | 29.55% [29.32, 29.79] | 29.55% [29.31, 29.80] | 29.54% [29.31, 29.77] |
| Gatekeeper | no data | - | - | - | 29.47% [29.23, 29.72] | 29.47% [29.23, 29.72] | 29.47% [29.22, 29.69] |
| Combined | no data | - | - | - | 29.89% [29.68, 30.10] | 29.89% [29.67, 30.12] | 29.53% [29.29, 29.76] |
| Validator | no data | - | - | - | 30.84% [30.55, 31.16] | 30.84% [30.56, 31.13] | 30.80% [30.52, 31.09] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.08 | 0.10 | 74 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 4000 | 3.08 | 0.10 | 74 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.8 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0, R = 30

none, w0 population, no system decoys. 31 real devices, 0 system decoys, 400 runs, 80,090 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 12.58% [12.40, 12.76] | 12.58% [12.40, 12.77] | 12.54% [12.36, 12.72] |
| Content server | no data | - | - | - | 14.40% [14.22, 14.56] | 14.40% [14.23, 14.56] | 14.40% [14.23, 14.56] |
| First hop | no data | - | - | - | 12.58% [12.40, 12.76] | 12.58% [12.39, 12.76] | 12.55% [12.37, 12.72] |
| Credential processor | no data | - | - | - | 12.56% [12.38, 12.74] | 12.56% [12.38, 12.73] | 12.53% [12.34, 12.70] |
| Gatekeeper | no data | - | - | - | 12.52% [12.34, 12.69] | 12.52% [12.35, 12.69] | 12.50% [12.33, 12.67] |
| Combined | no data | - | - | - | 12.74% [12.56, 12.90] | 12.74% [12.57, 12.91] | 12.53% [12.36, 12.70] |
| Validator | no data | - | - | - | 13.26% [13.06, 13.47] | 13.26% [13.06, 13.46] | 13.22% [13.02, 13.43] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.98 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 12400 | 2.98 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.1 s to simulate, 1.0 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0, R = 100

none, w0 population, no system decoys. 103 real devices, 0 system decoys, 400 runs, 122,909 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 4.59% [4.50, 4.68] | 4.59% [4.50, 4.68] | 4.60% [4.51, 4.68] |
| Content server | no data | - | - | - | 5.45% [5.37, 5.53] | 5.45% [5.37, 5.53] | 5.45% [5.37, 5.53] |
| First hop | no data | - | - | - | 4.59% [4.50, 4.69] | 4.59% [4.50, 4.68] | 4.60% [4.51, 4.68] |
| Credential processor | no data | - | - | - | 4.59% [4.50, 4.68] | 4.59% [4.51, 4.69] | 4.60% [4.52, 4.68] |
| Gatekeeper | no data | - | - | - | 4.60% [4.51, 4.69] | 4.60% [4.51, 4.68] | 4.59% [4.51, 4.67] |
| Combined | no data | - | - | - | 4.68% [4.59, 4.76] | 4.68% [4.59, 4.76] | 4.59% [4.51, 4.67] |
| Validator | no data | - | - | - | 4.95% [4.84, 5.06] | 4.95% [4.84, 5.06] | 4.95% [4.85, 5.04] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 41200 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.3 s to simulate, 2.7 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0, R = 300

none, w0 population, no system decoys. 308 real devices, 0 system decoys, 400 runs, 370,461 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.76% [1.72, 1.79] | 1.76% [1.73, 1.79] | 1.78% [1.76, 1.81] |
| Content server | no data | - | - | - | 2.12% [2.10, 2.15] | 2.12% [2.10, 2.15] | 2.12% [2.09, 2.16] |
| First hop | no data | - | - | - | 1.76% [1.73, 1.80] | 1.76% [1.73, 1.80] | 1.79% [1.76, 1.81] |
| Credential processor | no data | - | - | - | 1.76% [1.73, 1.80] | 1.76% [1.73, 1.80] | 1.79% [1.76, 1.82] |
| Gatekeeper | no data | - | - | - | 1.76% [1.73, 1.79] | 1.76% [1.73, 1.79] | 1.77% [1.75, 1.80] |
| Combined | no data | - | - | - | 1.80% [1.77, 1.83] | 1.80% [1.77, 1.83] | 1.79% [1.76, 1.81] |
| Validator | no data | - | - | - | 1.84% [1.80, 1.88] | 1.84% [1.80, 1.88] | 1.83% [1.80, 1.87] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.00 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 123200 | 3.00 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.8 s to simulate, 17.6 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0_decoys, R = 10

none, w0 population, with system decoys. 10 real devices, 100 system decoys, 400 runs, 79,957 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 4.33% [4.12, 4.55] | 4.33% [4.13, 4.55] | 5.42% [5.29, 5.55] |
| Content server | no data | - | - | - | 5.02% [4.85, 5.20] | 5.02% [4.85, 5.21] | 38.63% [37.99, 39.27] |
| First hop | no data | - | - | - | 4.32% [4.12, 4.54] | 4.32% [4.12, 4.53] | 5.41% [5.29, 5.54] |
| Credential processor | no data | - | - | - | 4.32% [4.12, 4.54] | 4.32% [4.11, 4.54] | 5.41% [5.28, 5.54] |
| Gatekeeper | no data | - | - | - | 4.25% [4.05, 4.46] | 4.25% [4.05, 4.46] | 5.36% [5.24, 5.48] |
| Combined | no data | - | - | - | 4.38% [4.18, 4.60] | 4.38% [4.17, 4.58] | 5.40% [5.28, 5.53] |
| Validator | no data | - | - | - | 4.61% [4.40, 4.81] | 4.61% [4.41, 4.81] | 5.85% [5.70, 5.99] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.08 | 0.10 | 74 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 4000 | 3.08 | 0.10 | 74 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.5 s to simulate, 26.4 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0_decoys, R = 30

none, w0 population, with system decoys. 31 real devices, 103 system decoys, 400 runs, 80,090 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 3.48% [3.31, 3.66] | 3.48% [3.30, 3.66] | 3.82% [3.72, 3.92] |
| Content server | no data | - | - | - | 4.14% [3.97, 4.31] | 4.14% [3.98, 4.32] | 16.73% [16.39, 17.07] |
| First hop | no data | - | - | - | 3.48% [3.30, 3.65] | 3.48% [3.29, 3.65] | 3.82% [3.73, 3.91] |
| Credential processor | no data | - | - | - | 3.48% [3.30, 3.65] | 3.48% [3.31, 3.65] | 3.82% [3.73, 3.92] |
| Gatekeeper | no data | - | - | - | 3.44% [3.26, 3.61] | 3.44% [3.27, 3.61] | 3.79% [3.70, 3.87] |
| Combined | no data | - | - | - | 3.54% [3.37, 3.71] | 3.54% [3.37, 3.71] | 3.82% [3.73, 3.90] |
| Validator | no data | - | - | - | 3.90% [3.73, 4.06] | 3.90% [3.74, 4.07] | 4.05% [3.94, 4.16] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.98 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 12400 | 2.98 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.4 s to simulate, 9.4 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0_decoys, R = 100

none, w0 population, with system decoys. 103 real devices, 103 system decoys, 400 runs, 122,909 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 2.53% [2.41, 2.65] | 2.53% [2.41, 2.66] | 2.57% [2.51, 2.63] |
| Content server | no data | - | - | - | 2.98% [2.88, 3.08] | 2.98% [2.87, 3.09] | 5.83% [5.71, 5.94] |
| First hop | no data | - | - | - | 2.53% [2.42, 2.65] | 2.53% [2.42, 2.65] | 2.57% [2.51, 2.63] |
| Credential processor | no data | - | - | - | 2.53% [2.42, 2.66] | 2.53% [2.42, 2.66] | 2.57% [2.51, 2.63] |
| Gatekeeper | no data | - | - | - | 2.54% [2.42, 2.65] | 2.54% [2.42, 2.65] | 2.56% [2.50, 2.61] |
| Combined | no data | - | - | - | 2.58% [2.47, 2.69] | 2.58% [2.47, 2.69] | 2.57% [2.51, 2.62] |
| Validator | no data | - | - | - | 2.76% [2.65, 2.87] | 2.76% [2.66, 2.86] | 2.73% [2.65, 2.80] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 41200 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.5 s to simulate, 8.0 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0_decoys, R = 300

none, w0 population, with system decoys. 308 real devices, 103 system decoys, 400 runs, 370,461 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.36% [1.32, 1.40] | 1.36% [1.32, 1.40] | 1.39% [1.36, 1.41] |
| Content server | no data | - | - | - | 1.66% [1.63, 1.70] | 1.66% [1.62, 1.70] | 2.20% [2.17, 2.24] |
| First hop | no data | - | - | - | 1.37% [1.33, 1.41] | 1.37% [1.33, 1.41] | 1.39% [1.37, 1.41] |
| Credential processor | no data | - | - | - | 1.37% [1.33, 1.41] | 1.37% [1.33, 1.41] | 1.39% [1.37, 1.42] |
| Gatekeeper | no data | - | - | - | 1.35% [1.31, 1.39] | 1.35% [1.31, 1.39] | 1.38% [1.35, 1.40] |
| Combined | no data | - | - | - | 1.39% [1.36, 1.43] | 1.39% [1.36, 1.43] | 1.39% [1.37, 1.41] |
| Validator | no data | - | - | - | 1.43% [1.39, 1.48] | 1.43% [1.39, 1.48] | 1.42% [1.38, 1.45] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.00 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 123200 | 3.00 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 1.1 s to simulate, 27.7 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_control, R = 10

positive control: everyone recognizes filler. 10 real devices, 0 system decoys, 400 runs, 80,918 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 92.65% [82.99, 98.41] | 57.00% [53.15, 61.20] | 81.57% [77.45, 85.24] | 23.32% [22.24, 24.36] | 33.31% [32.30, 34.44] | 33.42% [32.33, 34.52] |
| Observer of every link | fail | 92.65% [82.68, 98.27] | 57.00% [53.12, 61.30] | 81.61% [77.82, 85.16] | 23.29% [22.25, 24.31] | 33.29% [32.16, 34.37] | 33.41% [32.36, 34.50] |
| Content server | fail | 92.40% [82.01, 98.03] | 56.69% [52.99, 60.82] | 79.72% [75.85, 83.33] | 23.29% [22.29, 24.28] | 32.96% [31.89, 34.11] | 32.96% [31.87, 34.01] |
| First hop | fail | 92.65% [82.87, 98.25] | 57.00% [53.15, 61.20] | 81.60% [77.79, 85.41] | 23.31% [22.26, 24.39] | 33.30% [32.27, 34.34] | 33.42% [32.35, 34.51] |
| Credential processor | fail | 92.84% [82.93, 98.36] | 56.85% [53.18, 60.99] | 81.23% [77.21, 84.87] | 23.38% [22.30, 24.50] | 33.30% [32.23, 34.37] | 33.41% [32.35, 34.51] |
| Gatekeeper | fail | 92.91% [82.90, 98.62] | 56.71% [53.11, 60.94] | 81.71% [77.75, 85.37] | 23.32% [22.34, 24.36] | 33.34% [32.28, 34.47] | 33.46% [32.35, 34.52] |
| Combined | fail | 92.82% [83.77, 98.36] | 56.85% [53.14, 60.80] | 81.18% [77.23, 84.93] | 23.35% [22.34, 24.45] | 33.27% [32.15, 34.39] | 33.42% [32.38, 34.54] |
| Validator | fail | 94.18% [86.72, 99.12] | 56.55% [53.07, 60.29] | 87.15% [83.82, 90.37] | 23.94% [22.77, 25.06] | 34.78% [33.78, 35.84] | 34.88% [33.86, 35.89] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.10 | 1.33 | 960 | 86 / 85 / 118 | 16 | 2.63% |
| top 1% | 13 | 23.34 | 1.33 | 963 | 100 / 94 / 172 | 34 | 35.19% |
| top 5% | 140 | 14.38 | 1.34 | 963 | 90 / 87 / 135 | 22 | 13.94% |
| other 95% | 3860 | 2.69 | 1.33 | 960 | 85 / 84 / 117 | 15 | 0.29% |

Per run: 0.1 s to simulate, 4.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 1.00.

## G1_control, R = 30

positive control: everyone recognizes filler. 31 real devices, 0 system decoys, 400 runs, 79,572 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 86.16% [80.11, 91.25] | 24.30% [23.07, 25.65] | 50.35% [46.78, 54.16] | 7.89% [7.26, 8.51] | 16.38% [15.58, 17.27] | 16.82% [16.15, 17.48] |
| Observer of every link | fail | 86.16% [80.24, 91.05] | 24.30% [22.99, 25.54] | 50.24% [46.57, 53.90] | 7.90% [7.26, 8.58] | 16.37% [15.58, 17.19] | 16.81% [16.18, 17.46] |
| Content server | fail | 84.60% [78.80, 89.52] | 25.22% [22.39, 28.34] | 49.85% [46.71, 53.44] | 7.68% [7.07, 8.34] | 16.11% [15.31, 16.94] | 16.11% [15.34, 17.01] |
| First hop | fail | 86.16% [80.01, 91.21] | 24.30% [23.07, 25.64] | 50.32% [46.68, 54.29] | 7.89% [7.26, 8.55] | 16.38% [15.60, 17.22] | 16.82% [16.19, 17.49] |
| Credential processor | fail | 85.90% [79.92, 90.67] | 24.27% [23.00, 25.56] | 51.07% [47.68, 54.75] | 7.69% [7.06, 8.34] | 16.36% [15.61, 17.20] | 16.87% [16.27, 17.50] |
| Gatekeeper | fail | 86.65% [81.14, 91.44] | 24.33% [23.06, 25.64] | 50.52% [46.84, 54.25] | 7.82% [7.17, 8.47] | 16.35% [15.56, 17.23] | 16.88% [16.28, 17.52] |
| Combined | fail | 85.82% [80.21, 90.75] | 24.28% [23.06, 25.60] | 50.89% [47.41, 54.75] | 7.71% [7.09, 8.35] | 16.34% [15.56, 17.24] | 16.87% [16.26, 17.49] |
| Validator | fail | 89.18% [83.70, 93.77] | 23.89% [22.61, 25.22] | 58.95% [56.08, 62.12] | 7.09% [6.40, 7.81] | 17.46% [16.66, 18.31] | 17.70% [17.11, 18.34] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.97 | 1.33 | 960 | 87 / 87 / 119 | 17 | 2.63% |
| top 1% | 63 | 27.18 | 1.33 | 959 | 111 / 95 / 224 | 40 | 28.63% |
| top 5% | 455 | 15.51 | 1.33 | 961 | 94 / 89 / 146 | 23 | 12.54% |
| other 95% | 11945 | 2.49 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.15% |

Per run: 0.2 s to simulate, 2.8 s to score, 1.15 GB peak. Records not published: 80. Published after the end of the traffic: 40. Every-link observer, correlation with the true captures per bundle: 1.00.

## G1_control, R = 100

positive control: everyone recognizes filler. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 46.21% [40.88, 51.74] | 8.98% [8.60, 9.39] | 26.85% [24.72, 29.23] | 1.89% [1.58, 2.21] | 7.83% [7.31, 8.38] | 7.79% [7.53, 8.08] |
| Observer of every link | fail | 46.15% [40.77, 51.99] | 8.99% [8.60, 9.40] | 26.82% [24.64, 29.26] | 1.89% [1.59, 2.20] | 7.83% [7.29, 8.38] | 7.78% [7.51, 8.07] |
| Content server | fail | 46.31% [41.32, 51.03] | 9.43% [8.44, 10.48] | 26.86% [24.85, 28.96] | 1.92% [1.65, 2.23] | 7.86% [7.35, 8.43] | 7.86% [7.37, 8.42] |
| First hop | fail | 46.20% [40.69, 51.86] | 8.98% [8.62, 9.38] | 26.85% [24.76, 29.16] | 1.89% [1.58, 2.20] | 7.83% [7.31, 8.42] | 7.80% [7.53, 8.07] |
| Credential processor | fail | 47.51% [42.42, 52.76] | 9.00% [8.64, 9.41] | 27.47% [25.40, 29.88] | 1.91% [1.60, 2.23] | 8.00% [7.47, 8.58] | 7.86% [7.59, 8.15] |
| Gatekeeper | fail | 47.68% [42.36, 52.90] | 9.03% [8.66, 9.43] | 27.81% [25.74, 30.06] | 1.86% [1.55, 2.19] | 8.04% [7.48, 8.61] | 7.84% [7.58, 8.12] |
| Combined | fail | 47.41% [42.48, 52.76] | 9.01% [8.63, 9.41] | 27.45% [25.39, 29.56] | 1.90% [1.61, 2.22] | 7.99% [7.48, 8.53] | 7.86% [7.59, 8.13] |
| Validator | fail | 56.07% [51.27, 60.87] | 8.97% [8.65, 9.33] | 30.92% [28.74, 33.20] | 1.73% [1.43, 2.04] | 8.68% [8.08, 9.30] | 8.40% [8.16, 8.65] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 116 / 101 / 234 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 97 / 91 / 171 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.08% |

Per run: 0.6 s to simulate, 6.3 s to score, 1.15 GB peak. Records not published: 616. Published after the end of the traffic: 329. Every-link observer, correlation with the true captures per bundle: 1.00.

## G1_control, R = 300

positive control: everyone recognizes filler. 308 real devices, 0 system decoys, 400 runs, 378,384 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 23.70% [21.00, 26.52] | 3.34% [3.23, 3.48] | 11.39% [10.35, 12.52] | 0.57% [0.47, 0.69] | 3.19% [2.95, 3.46] | 3.20% [3.11, 3.30] |
| Observer of every link | fail | 23.80% [21.14, 26.66] | 3.35% [3.22, 3.47] | 11.49% [10.40, 12.66] | 0.59% [0.48, 0.71] | 3.23% [2.98, 3.50] | 3.20% [3.10, 3.30] |
| Content server | fail | 23.12% [20.69, 25.63] | 3.56% [3.20, 3.95] | 11.38% [10.41, 12.40] | 0.56% [0.47, 0.67] | 3.18% [2.96, 3.43] | 3.18% [2.97, 3.42] |
| First hop | fail | 23.73% [21.09, 26.35] | 3.34% [3.22, 3.48] | 11.40% [10.38, 12.52] | 0.58% [0.46, 0.69] | 3.20% [2.96, 3.47] | 3.21% [3.11, 3.30] |
| Credential processor | fail | 23.90% [21.25, 26.72] | 3.33% [3.21, 3.47] | 11.46% [10.46, 12.58] | 0.57% [0.46, 0.67] | 3.21% [2.95, 3.47] | 3.21% [3.12, 3.31] |
| Gatekeeper | fail | 24.28% [21.65, 27.20] | 3.33% [3.21, 3.46] | 11.64% [10.64, 12.77] | 0.55% [0.44, 0.66] | 3.24% [2.98, 3.52] | 3.21% [3.12, 3.31] |
| Combined | fail | 23.90% [21.40, 26.66] | 3.33% [3.21, 3.46] | 11.48% [10.44, 12.60] | 0.56% [0.46, 0.68] | 3.21% [2.97, 3.47] | 3.21% [3.12, 3.31] |
| Validator | fail | 28.49% [25.75, 31.40] | 3.42% [3.31, 3.54] | 13.22% [12.18, 14.37] | 0.48% [0.38, 0.59] | 3.57% [3.31, 3.83] | 3.44% [3.34, 3.53] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.08% |
| top 1% | 1072 | 29.54 | 1.33 | 961 | 117 / 100 / 249 | 47 | 35.57% |
| top 5% | 5414 | 16.64 | 1.33 | 960 | 98 / 91 / 176 | 28 | 16.33% |
| other 95% | 117786 | 2.46 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.17% |

Per run: 2.0 s to simulate, 18.0 s to score, 1.15 GB peak. Records not published: 1745. Published after the end of the traffic: 1132. Every-link observer, correlation with the true captures per bundle: 1.00.

## G1_no_mark, R = 10

bundle without the hourly mark. 10 real devices, 0 system decoys, 400 runs, 80,918 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 19.10% [0.00, 47.04] | 55.69% [52.91, 59.11] | 11.26% [6.16, 17.23] | 10.78% [9.87, 11.74] | 10.87% [9.74, 12.05] | 10.79% [9.71, 11.95] |
| Observer of every link | undecided | 67.87% [42.34, 90.52] | 57.29% [52.72, 62.99] | 63.12% [55.90, 69.91] | 17.24% [16.18, 18.31] | 25.11% [23.74, 26.56] | 25.23% [23.82, 26.59] |
| Content server | pass | 28.68% [14.31, 44.05] | 79.37% [74.04, 84.77] | 28.82% [24.95, 32.82] | 29.20% [28.54, 29.85] | 29.14% [28.35, 29.93] | 29.14% [28.36, 29.91] |
| First hop | pass | 19.10% [0.00, 46.32] | 55.69% [52.91, 59.11] | 11.26% [6.09, 17.39] | 10.77% [9.83, 11.75] | 10.86% [9.76, 11.98] | 10.77% [9.70, 11.93] |
| Credential processor | pass | 18.55% [0.00, 44.06] | 55.60% [52.88, 59.06] | 11.12% [5.79, 16.96] | 10.83% [9.95, 11.78] | 10.88% [9.81, 12.01] | 10.79% [9.78, 11.93] |
| Gatekeeper | pass | 14.91% [0.00, 36.94] | 55.75% [53.46, 58.84] | 10.42% [5.85, 16.01] | 10.72% [9.91, 11.49] | 10.67% [9.77, 11.68] | 10.55% [9.63, 11.45] |
| Combined | pass | 19.03% [1.50, 43.65] | 55.63% [52.95, 59.04] | 12.77% [8.05, 17.77] | 12.62% [11.83, 13.47] | 12.65% [11.70, 13.64] | 10.74% [9.72, 11.82] |
| Validator | pass | 10.37% [5.58, 16.00] | 49.40% [39.43, 57.78] | 10.82% [8.59, 13.19] | 10.28% [9.86, 10.71] | 10.38% [9.90, 10.89] | 10.43% [9.93, 10.93] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.10 | 1.33 | 960 | 61 / 62 / 93 | 16 | 2.63% |
| top 1% | 13 | 23.34 | 1.33 | 963 | 79 / 74 / 146 | 34 | 35.19% |
| top 5% | 140 | 14.38 | 1.34 | 963 | 66 / 65 / 114 | 22 | 13.94% |
| other 95% | 3860 | 2.69 | 1.33 | 960 | 60 / 61 / 91 | 15 | 0.29% |

Per run: 0.1 s to simulate, 4.1 s to score, 1.15 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.63.

## G1_no_mark, R = 30

bundle without the hourly mark. 31 real devices, 0 system decoys, 400 runs, 79,572 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 4.79% [0.00, 11.61] | 21.39% [20.50, 45.00] | 2.52% [0.98, 4.55] | 3.28% [2.97, 3.63] | 3.13% [2.76, 3.55] | 3.18% [2.83, 3.55] |
| Observer of every link | fail | 27.00% [16.27, 38.79] | 24.85% [22.56, 27.56] | 14.55% [10.97, 18.68] | 4.07% [3.66, 4.49] | 6.17% [5.51, 6.89] | 6.45% [5.77, 7.12] |
| Content server | pass | 11.47% [7.54, 15.67] | 54.63% [47.72, 61.95] | 9.84% [8.47, 11.21] | 10.92% [10.60, 11.21] | 10.70% [10.34, 11.03] | 10.70% [10.35, 11.04] |
| First hop | pass | 4.77% [0.00, 11.63] | 21.36% [20.50, 45.00] | 2.52% [1.00, 4.49] | 3.28% [2.97, 3.61] | 3.12% [2.76, 3.55] | 3.18% [2.85, 3.56] |
| Credential processor | pass | 4.90% [0.21, 11.70] | 21.58% [20.50, 45.00] | 2.57% [1.05, 4.46] | 3.27% [2.95, 3.58] | 3.13% [2.77, 3.56] | 3.21% [2.86, 3.61] |
| Gatekeeper | pass | 4.29% [0.15, 10.27] | 21.85% [20.71, 45.00] | 2.16% [0.78, 4.06] | 3.34% [3.05, 3.63] | 3.11% [2.77, 3.51] | 3.19% [2.87, 3.56] |
| Combined | pass | 5.51% [1.09, 11.81] | 21.66% [20.52, 45.00] | 3.24% [1.88, 5.05] | 4.03% [3.74, 4.34] | 3.88% [3.55, 4.27] | 3.21% [2.87, 3.59] |
| Validator | pass | 2.27% [0.51, 4.69] | 19.19% [15.78, 23.93] | 3.90% [2.74, 5.18] | 3.29% [3.04, 3.54] | 3.41% [3.12, 3.71] | 3.36% [3.13, 3.57] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12400 | 2.97 | 1.33 | 960 | 61 / 60 / 94 | 17 | 2.63% |
| top 1% | 63 | 27.18 | 1.33 | 959 | 84 / 71 / 205 | 40 | 28.63% |
| top 5% | 455 | 15.51 | 1.33 | 961 | 68 / 64 / 115 | 23 | 12.54% |
| other 95% | 11945 | 2.49 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.15% |

Per run: 0.2 s to simulate, 3.8 s to score, 1.15 GB peak. Records not published: 80. Published after the end of the traffic: 18. Every-link observer, correlation with the true captures per bundle: 0.33.

## G1_no_mark, R = 100

bundle without the hourly mark. 103 real devices, 0 system decoys, 400 runs, 123,578 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.75% [0.00, 1.79] | 6.98% [6.09, 9.06] | 0.92% [0.49, 1.42] | 0.91% [0.81, 1.02] | 0.91% [0.80, 1.04] | 0.92% [0.82, 1.03] |
| Observer of every link | undecided | 2.48% [0.13, 6.51] | 7.33% [5.66, 8.81] | 1.87% [0.78, 3.46] | 1.13% [1.01, 1.27] | 1.31% [1.04, 1.73] | 1.28% [1.13, 1.46] |
| Content server | pass | 3.03% [2.33, 3.82] | 22.63% [19.08, 26.51] | 3.31% [2.93, 3.72] | 3.44% [3.33, 3.56] | 3.41% [3.29, 3.53] | 3.41% [3.29, 3.53] |
| First hop | pass | 0.75% [0.00, 1.72] | 6.98% [6.09, 9.06] | 0.93% [0.51, 1.42] | 0.91% [0.81, 1.01] | 0.91% [0.80, 1.05] | 0.92% [0.82, 1.03] |
| Credential processor | pass | 0.75% [0.00, 1.75] | 6.98% [6.09, 9.06] | 0.95% [0.52, 1.45] | 0.92% [0.83, 1.02] | 0.93% [0.81, 1.05] | 0.92% [0.82, 1.03] |
| Gatekeeper | pass | 0.39% [0.00, 1.05] | 7.60% [6.81, 9.17] | 0.85% [0.50, 1.25] | 0.92% [0.83, 1.02] | 0.91% [0.81, 1.02] | 0.90% [0.82, 0.98] |
| Combined | pass | 0.92% [0.28, 1.82] | 7.04% [6.11, 9.08] | 1.18% [0.77, 1.63] | 1.17% [1.08, 1.26] | 1.17% [1.07, 1.28] | 0.92% [0.82, 1.02] |
| Validator | pass | 1.46% [0.37, 3.08] | 7.83% [6.94, 8.76] | 1.25% [0.74, 1.90] | 1.08% [0.98, 1.18] | 1.12% [0.98, 1.28] | 1.16% [1.07, 1.26] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 1.33 | 960 | 63 / 61 / 97 | 18 | 4.39% |
| top 1% | 351 | 29.03 | 1.33 | 960 | 91 / 76 / 208 | 46 | 39.79% |
| top 5% | 1676 | 16.74 | 1.33 | 961 | 72 / 65 / 148 | 28 | 18.17% |
| other 95% | 39524 | 2.40 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.08% |

Per run: 0.6 s to simulate, 10.3 s to score, 1.15 GB peak. Records not published: 616. Published after the end of the traffic: 199. Every-link observer, correlation with the true captures per bundle: 0.17.

## G1_no_mark, R = 300

bundle without the hourly mark. 308 real devices, 0 system decoys, 400 runs, 378,384 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.43% [0.08, 0.96] | 2.61% [1.82, 3.31] | 0.44% [0.24, 0.66] | 0.29% [0.26, 0.33] | 0.33% [0.28, 0.38] | 0.33% [0.29, 0.39] |
| Observer of every link | pass | 0.53% [0.08, 1.15] | 2.65% [2.09, 3.17] | 0.48% [0.27, 0.72] | 0.31% [0.28, 0.35] | 0.35% [0.30, 0.41] | 0.35% [0.31, 0.40] |
| Content server | pass | 1.25% [0.97, 1.57] | 8.33% [7.22, 9.50] | 1.19% [1.06, 1.33] | 1.19% [1.16, 1.23] | 1.19% [1.15, 1.23] | 1.19% [1.15, 1.23] |
| First hop | pass | 0.43% [0.09, 0.93] | 2.61% [1.82, 3.31] | 0.43% [0.24, 0.66] | 0.29% [0.26, 0.32] | 0.33% [0.28, 0.38] | 0.33% [0.29, 0.38] |
| Credential processor | pass | 0.43% [0.08, 0.92] | 2.61% [1.82, 3.31] | 0.43% [0.23, 0.65] | 0.29% [0.26, 0.33] | 0.33% [0.28, 0.38] | 0.33% [0.29, 0.38] |
| Gatekeeper | pass | 0.36% [0.07, 0.73] | 2.65% [2.03, 3.41] | 0.41% [0.24, 0.61] | 0.31% [0.28, 0.34] | 0.33% [0.29, 0.38] | 0.33% [0.29, 0.37] |
| Combined | pass | 0.50% [0.19, 0.90] | 2.61% [1.96, 3.32] | 0.50% [0.33, 0.71] | 0.38% [0.35, 0.41] | 0.41% [0.37, 0.46] | 0.33% [0.29, 0.37] |
| Validator | pass | 0.34% [0.07, 0.73] | 2.21% [1.67, 2.79] | 0.35% [0.20, 0.52] | 0.31% [0.28, 0.34] | 0.32% [0.28, 0.37] | 0.33% [0.31, 0.36] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.08 | 1.33 | 960 | 62 / 61 / 96 | 18 | 4.08% |
| top 1% | 1072 | 29.54 | 1.33 | 961 | 92 / 74 / 225 | 47 | 35.57% |
| top 5% | 5414 | 16.64 | 1.33 | 960 | 72 / 65 / 148 | 28 | 16.33% |
| other 95% | 117786 | 2.46 | 1.33 | 960 | 59 / 59 / 92 | 15 | 0.17% |

Per run: 2.0 s to simulate, 30.0 s to score, 1.15 GB peak. Records not published: 1745. Published after the end of the traffic: 758. Every-link observer, correlation with the true captures per bundle: 0.10.
