# G series tables

Seeds: model (dry run). dry run of G1

Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the F1 groups.

## G1_bundle_mixed, R = 10

bundle, mixed population, no system decoys. 10 real devices, 0 system decoys, 40 runs, 8,316 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 11.97% [9.48, 14.78] | 9.75% [7.49, 12.36] | 9.53% [7.35, 11.90] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | - | 20.26% [3.27, 41.49] | 11.22% [8.63, 13.80] | 12.89% [9.84, 16.06] | 12.64% [9.73, 15.88] |
| Content server | pass | 0.00% [0.00, 0.00] | - | 3.05% [0.90, 5.61] | 11.33% [9.51, 13.39] | 9.79% [8.05, 11.67] | 9.79% [8.04, 11.67] |
| First hop | pass | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 11.79% [9.16, 14.59] | 9.60% [7.24, 12.02] | 9.39% [7.11, 11.83] |
| Credential processor | pass | 0.00% [0.00, 0.00] | - | 3.52% [0.14, 8.49] | 12.08% [10.25, 14.18] | 10.49% [8.49, 12.51] | 10.27% [8.39, 12.39] |
| Gatekeeper | pass | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 12.72% [10.29, 15.22] | 10.36% [8.30, 12.70] | 10.12% [8.12, 12.31] |
| Combined | pass | 0.00% [0.00, 0.00] | - | 3.13% [0.23, 7.62] | 12.00% [10.01, 13.99] | 10.36% [8.39, 12.51] | 10.16% [8.16, 12.24] |
| Validator | pass | 0.00% [0.00, 0.00] | - | 12.40% [6.84, 18.21] | 9.36% [7.88, 10.87] | 9.92% [8.47, 11.51] | 9.80% [8.24, 11.35] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.15 | 1.33 | 959 | 86 / 85 / 118 | 16 | 2.04% |
| top 1% | 1 | 24.20 | 1.30 | 935 | 91 / 90 / 120 | 15 | 0.00% |
| top 5% | 18 | 13.02 | 1.33 | 957 | 89 / 87 / 122 | 19 | 10.13% |
| other 95% | 382 | 2.68 | 1.33 | 959 | 85 / 85 / 117 | 15 | 0.21% |

Per run: 0.1 s to simulate, 1.8 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.32.

## G1_bundle_mixed, R = 30

bundle, mixed population, no system decoys. 31 real devices, 0 system decoys, 40 runs, 8,058 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 1.89% [0.00, 5.30] | 2.36% [1.54, 3.36] | 2.27% [1.54, 3.04] | 2.35% [1.68, 3.07] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | - | 1.89% [0.00, 5.50] | 2.67% [1.82, 3.70] | 2.52% [1.76, 3.30] | 2.58% [1.89, 3.31] |
| Content server | pass | 1.41% [0.00, 4.04] | 16.00% [6.67, 22.22] | 1.79% [0.11, 4.32] | 2.69% [1.99, 3.50] | 2.52% [1.88, 3.24] | 2.52% [1.86, 3.21] |
| First hop | pass | 0.00% [0.00, 0.00] | - | 1.89% [0.00, 5.26] | 2.38% [1.56, 3.33] | 2.28% [1.57, 3.07] | 2.36% [1.65, 3.10] |
| Credential processor | pass | 0.00% [0.00, 0.00] | - | 1.82% [0.00, 5.12] | 2.53% [1.75, 3.44] | 2.40% [1.73, 3.12] | 2.61% [1.87, 3.33] |
| Gatekeeper | pass | 0.00% [0.00, 0.00] | - | 0.91% [0.00, 3.29] | 2.41% [1.67, 3.29] | 2.12% [1.51, 2.86] | 2.20% [1.58, 2.82] |
| Combined | pass | 0.06% [0.00, 0.21] | - | 1.65% [0.02, 4.74] | 2.58% [1.84, 3.46] | 2.40% [1.77, 3.06] | 2.56% [1.87, 3.28] |
| Validator | pass | 0.00% [0.00, 0.00] | - | 7.09% [1.61, 13.98] | 3.04% [2.34, 3.79] | 3.81% [2.75, 5.05] | 3.59% [2.65, 4.57] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 3.03 | 1.33 | 960 | 86 / 86 / 119 | 16 | 2.99% |
| top 1% | 9 | 27.99 | 1.32 | 955 | 90 / 91 / 126 | 21 | 14.32% |
| top 5% | 44 | 16.78 | 1.33 | 957 | 92 / 90 / 139 | 21 | 14.31% |
| other 95% | 1196 | 2.53 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.32% |

Per run: 0.2 s to simulate, 1.9 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.09.

## G1_bundle_mixed, R = 100

bundle, mixed population, no system decoys. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.14% [0.00, 7.56] | 4.52% [4.52, 4.52] | 2.94% [0.51, 5.90] | 0.92% [0.61, 1.25] | 1.44% [0.76, 2.23] | 1.18% [0.76, 1.68] |
| Observer of every link | undecided | 2.14% [0.00, 7.01] | 4.52% [4.52, 4.52] | 2.63% [0.18, 5.67] | 0.94% [0.66, 1.25] | 1.37% [0.79, 2.14] | 1.19% [0.79, 1.68] |
| Content server | undecided | 2.00% [0.00, 6.08] | 5.57% [0.00, 8.00] | 1.83% [0.55, 3.51] | 0.94% [0.73, 1.14] | 1.17% [0.85, 1.57] | 1.17% [0.84, 1.57] |
| First hop | undecided | 2.14% [0.00, 7.27] | 4.52% [4.52, 4.52] | 2.88% [0.48, 6.01] | 0.90% [0.60, 1.23] | 1.41% [0.82, 2.17] | 1.15% [0.73, 1.67] |
| Credential processor | undecided | 3.30% [0.00, 9.11] | 5.48% [4.52, 7.84] | 1.63% [0.17, 3.44] | 0.73% [0.52, 0.96] | 0.96% [0.61, 1.39] | 0.97% [0.70, 1.36] |
| Gatekeeper | undecided | 4.18% [0.00, 11.37] | 5.85% [4.52, 7.76] | 1.74% [0.00, 4.04] | 0.80% [0.55, 1.07] | 1.04% [0.62, 1.57] | 1.08% [0.75, 1.55] |
| Combined | undecided | 3.31% [0.00, 9.20] | 5.54% [4.52, 7.82] | 1.65% [0.18, 3.50] | 0.77% [0.56, 0.98] | 0.99% [0.68, 1.43] | 0.99% [0.70, 1.38] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.40% [0.00, 1.28] | 0.77% [0.58, 0.97] | 0.67% [0.48, 0.92] | 0.79% [0.63, 0.97] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.4 s to simulate, 4.8 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 59. Every-link observer, correlation with the true captures per bundle: 0.04.

## G1_bundle_mixed, R = 300

bundle, mixed population, no system decoys. 308 real devices, 0 system decoys, 40 runs, 35,292 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 0.00% [0.00, 0.00] | - | 0.39% [0.00, 1.31] | 0.32% [0.19, 0.47] | 0.34% [0.17, 0.57] | 0.30% [0.18, 0.45] |
| Observer of every link | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.25% [0.17, 0.35] | 0.19% [0.13, 0.27] | 0.21% [0.15, 0.28] |
| Content server | undecided | 0.05% [0.00, 0.11] | 1.91% [0.00, 3.23] | 0.22% [0.02, 0.61] | 0.25% [0.19, 0.33] | 0.25% [0.16, 0.36] | 0.25% [0.17, 0.36] |
| First hop | undecided | 0.00% [0.00, 0.00] | - | 0.39% [0.00, 1.31] | 0.32% [0.20, 0.49] | 0.34% [0.17, 0.56] | 0.30% [0.19, 0.46] |
| Credential processor | undecided | 0.00% [0.00, 0.00] | - | 0.40% [0.00, 1.32] | 0.34% [0.22, 0.49] | 0.36% [0.20, 0.56] | 0.30% [0.20, 0.45] |
| Gatekeeper | undecided | 0.00% [0.00, 0.00] | - | 0.39% [0.00, 1.33] | 0.33% [0.22, 0.46] | 0.34% [0.19, 0.57] | 0.29% [0.19, 0.43] |
| Combined | undecided | 0.01% [0.00, 0.02] | - | 0.39% [0.01, 1.26] | 0.34% [0.22, 0.47] | 0.35% [0.19, 0.55] | 0.30% [0.19, 0.45] |
| Validator | undecided | 0.00% [0.00, 0.00] | 0.81% [0.81, 0.81] | 0.24% [0.00, 0.57] | 0.37% [0.27, 0.48] | 0.34% [0.25, 0.44] | 0.33% [0.27, 0.39] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.87 | 1.33 | 960 | 88 / 86 / 122 | 18 | 5.07% |
| top 1% | 97 | 29.21 | 1.34 | 963 | 114 / 104 / 204 | 45 | 43.19% |
| top 5% | 456 | 16.87 | 1.33 | 962 | 98 / 92 / 169 | 28 | 20.99% |
| other 95% | 11864 | 2.33 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.26% |

Per run: 1.3 s to simulate, 14.9 s to score, 1.26 GB peak. Records not published: 30. Published after the end of the traffic: 49. Every-link observer, correlation with the true captures per bundle: 0.03.

## G1_bundle_mixed_decoys, R = 10

bundle, mixed population, with system decoys. 10 real devices, 100 system decoys, 40 runs, 7,728 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 1.38% [0.14, 2.88] | 1.10% [0.10, 2.32] | 0.66% [0.25, 0.94] |
| Observer of every link | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.92% [0.12, 1.99] | 0.74% [0.09, 1.59] | 0.49% [0.27, 0.77] |
| Content server | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 1.19% [0.51, 2.08] | 0.95% [0.38, 1.64] | 11.69% [7.40, 16.00] |
| First hop | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 1.49% [0.30, 3.11] | 1.19% [0.19, 2.50] | 0.73% [0.50, 0.94] |
| Credential processor | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 1.73% [0.27, 3.74] | 1.38% [0.25, 3.01] | 0.88% [0.40, 1.50] |
| Gatekeeper | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 1.36% [0.36, 2.78] | 1.09% [0.28, 2.22] | 0.73% [0.51, 0.97] |
| Combined | undecided | 0.00% [0.00, 0.00] | - | 0.01% [0.00, 0.03] | 1.66% [0.39, 3.32] | 1.32% [0.34, 2.70] | 0.88% [0.47, 1.49] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.70% [0.00, 2.43] | 1.02% [0.46, 1.71] | 0.96% [0.44, 1.58] | 0.72% [0.47, 0.95] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 2.93 | 1.33 | 959 | 85 / 85 / 117 | 15 | 0.83% |
| top 1% | 1 | 20.87 | 1.30 | 935 | 91 / 90 / 119 | 15 | 0.00% |
| top 5% | 18 | 13.22 | 1.33 | 957 | 87 / 86 / 118 | 17 | 2.81% |
| other 95% | 382 | 2.44 | 1.33 | 959 | 85 / 84 / 116 | 15 | 0.32% |

Per run: 0.8 s to simulate, 10.1 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.11.

## G1_bundle_mixed_decoys, R = 30

bundle, mixed population, with system decoys. 31 real devices, 103 system decoys, 40 runs, 8,272 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.48% [0.09, 1.06] | 0.36% [0.08, 0.81] | 0.43% [0.18, 0.65] |
| Observer of every link | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 1.00% [0.28, 1.86] | 0.76% [0.20, 1.43] | 0.53% [0.25, 0.80] |
| Content server | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.53% [0.27, 0.91] | 0.40% [0.21, 0.69] | 2.30% [1.41, 3.26] |
| First hop | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.50% [0.12, 1.05] | 0.38% [0.09, 0.80] | 0.43% [0.21, 0.62] |
| Credential processor | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.33% [0.16, 0.53] | 0.25% [0.12, 0.41] | 0.37% [0.25, 0.55] |
| Gatekeeper | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.51% [0.14, 1.08] | 0.39% [0.11, 0.80] | 0.46% [0.22, 0.71] |
| Combined | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.39% [0.22, 0.64] | 0.30% [0.16, 0.47] | 0.38% [0.25, 0.56] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.76% [0.00, 1.98] | 0.51% [0.25, 0.82] | 0.57% [0.28, 0.94] | 0.80% [0.54, 1.15] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 3.04 | 1.33 | 960 | 87 / 87 / 120 | 17 | 4.32% |
| top 1% | 6 | 33.08 | 1.32 | 955 | 118 / 112 / 174 | 49 | 55.26% |
| top 5% | 58 | 15.02 | 1.33 | 958 | 94 / 91 / 149 | 24 | 17.22% |
| other 95% | 1182 | 2.45 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.24% |

Per run: 0.7 s to simulate, 7.3 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.05.

## G1_bundle_mixed_decoys, R = 100

bundle, mixed population, with system decoys. 103 real devices, 103 system decoys, 40 runs, 13,692 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 3.92% [0.00, 10.02] | 2.53% [2.16, 2.86] | 1.77% [0.00, 3.86] | 0.90% [0.28, 1.81] | 1.12% [0.47, 1.91] | 0.99% [0.52, 1.55] |
| Observer of every link | undecided | 0.00% [0.00, 0.00] | - | 0.56% [0.00, 1.79] | 0.58% [0.29, 0.91] | 0.58% [0.27, 0.93] | 0.63% [0.38, 0.91] |
| Content server | undecided | 1.87% [0.00, 4.79] | 4.05% [3.51, 16.67] | 0.82% [0.16, 1.73] | 0.68% [0.32, 1.23] | 0.71% [0.39, 1.12] | 1.44% [0.86, 2.18] |
| First hop | undecided | 3.92% [0.00, 10.06] | 2.53% [2.16, 2.86] | 1.70% [0.00, 3.78] | 0.94% [0.30, 1.86] | 1.13% [0.48, 1.90] | 0.99% [0.53, 1.54] |
| Credential processor | undecided | 3.92% [0.00, 10.46] | 2.55% [2.18, 2.86] | 1.26% [0.00, 3.12] | 0.40% [0.19, 0.67] | 0.62% [0.25, 1.09] | 0.64% [0.33, 1.03] |
| Gatekeeper | undecided | 3.92% [0.00, 10.54] | 2.53% [2.16, 2.86] | 1.21% [0.00, 3.27] | 0.43% [0.17, 0.76] | 0.63% [0.23, 1.12] | 0.66% [0.30, 1.12] |
| Combined | undecided | 3.76% [0.00, 9.87] | 2.54% [2.18, 2.86] | 1.21% [0.02, 3.05] | 0.39% [0.19, 0.66] | 0.60% [0.24, 1.08] | 0.65% [0.31, 1.08] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.34% [0.00, 0.80] | 0.60% [0.35, 0.90] | 0.53% [0.33, 0.76] | 0.56% [0.39, 0.75] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.30 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.19% |
| top 1% | 38 | 34.69 | 1.33 | 959 | 116 / 98 / 230 | 48 | 35.34% |
| top 5% | 206 | 17.40 | 1.33 | 960 | 97 / 91 / 190 | 27 | 16.14% |
| other 95% | 3914 | 2.55 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |

Per run: 0.9 s to simulate, 9.6 s to score, 1.26 GB peak. Records not published: 83. Published after the end of the traffic: 11. Every-link observer, correlation with the true captures per bundle: 0.02.

## G1_bundle_mixed_decoys, R = 300

bundle, mixed population, with system decoys. 308 real devices, 103 system decoys, 40 runs, 35,133 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 0.00% [0.00, 0.00] | - | 0.17% [0.00, 0.55] | 0.26% [0.16, 0.38] | 0.24% [0.15, 0.35] | 0.23% [0.15, 0.32] |
| Observer of every link | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.22% [0.11, 0.33] | 0.17% [0.09, 0.26] | 0.23% [0.14, 0.33] |
| Content server | undecided | 0.05% [0.00, 0.10] | 1.12% [0.00, 5.80] | 0.12% [0.02, 0.26] | 0.26% [0.19, 0.34] | 0.23% [0.17, 0.29] | 0.32% [0.25, 0.39] |
| First hop | undecided | 0.00% [0.00, 0.00] | - | 0.17% [0.00, 0.54] | 0.26% [0.16, 0.37] | 0.24% [0.14, 0.35] | 0.23% [0.16, 0.33] |
| Credential processor | undecided | 0.00% [0.00, 0.00] | - | 0.07% [0.00, 0.22] | 0.29% [0.19, 0.39] | 0.24% [0.16, 0.33] | 0.22% [0.16, 0.28] |
| Gatekeeper | undecided | 0.00% [0.00, 0.00] | - | 0.11% [0.00, 0.36] | 0.28% [0.18, 0.39] | 0.24% [0.16, 0.33] | 0.22% [0.16, 0.30] |
| Combined | undecided | 0.00% [0.00, 0.01] | - | 0.08% [0.00, 0.25] | 0.29% [0.20, 0.39] | 0.24% [0.16, 0.32] | 0.22% [0.17, 0.28] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.12% [0.00, 0.43] | 0.20% [0.12, 0.29] | 0.19% [0.11, 0.27] | 0.21% [0.15, 0.26] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.84 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.65% |
| top 1% | 85 | 30.98 | 1.33 | 961 | 125 / 108 / 249 | 57 | 47.09% |
| top 5% | 433 | 16.98 | 1.33 | 961 | 101 / 92 / 194 | 32 | 20.77% |
| other 95% | 11887 | 2.33 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.07% |

Per run: 1.8 s to simulate, 22.1 s to score, 1.26 GB peak. Records not published: 41. Published after the end of the traffic: 73. Every-link observer, correlation with the true captures per bundle: 0.02.

## G1_bundle_w0, R = 10

bundle, w0 population, no system decoys. 10 real devices, 0 system decoys, 40 runs, 7,905 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 9.48% [8.89, 10.08] | 9.48% [8.88, 10.07] | 9.53% [8.90, 10.12] |
| Observer of every link | no data | - | - | - | 9.39% [8.67, 10.15] | 9.39% [8.63, 10.12] | 9.51% [8.85, 10.20] |
| Content server | no data | - | - | - | 9.39% [8.97, 9.80] | 9.39% [8.98, 9.79] | 9.39% [9.00, 9.79] |
| First hop | no data | - | - | - | 9.44% [8.84, 10.02] | 9.44% [8.84, 10.06] | 9.50% [8.89, 10.06] |
| Credential processor | no data | - | - | - | 9.44% [8.99, 9.92] | 9.44% [8.94, 9.89] | 9.49% [9.05, 9.93] |
| Gatekeeper | no data | - | - | - | 9.32% [8.68, 9.95] | 9.32% [8.69, 9.94] | 9.41% [8.83, 10.02] |
| Combined | no data | - | - | - | 9.43% [8.97, 9.90] | 9.43% [8.99, 9.90] | 9.48% [9.01, 9.92] |
| Validator | no data | - | - | - | 10.30% [9.63, 10.91] | 10.30% [9.65, 10.95] | 10.23% [9.57, 10.84] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.06 | 1.33 | 959 | 85 / 85 / 116 | 15 | 0.00% |
| other 95% | 400 | 3.06 | 1.33 | 959 | 85 / 85 / 116 | 15 | 0.00% |

Per run: 0.1 s to simulate, 1.9 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.13.

## G1_bundle_w0, R = 30

bundle, w0 population, no system decoys. 31 real devices, 0 system decoys, 40 runs, 7,931 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 3.42% [3.10, 3.72] | 3.42% [3.12, 3.72] | 3.28% [2.99, 3.56] |
| Observer of every link | no data | - | - | - | 3.32% [3.03, 3.61] | 3.32% [3.01, 3.60] | 3.24% [2.95, 3.53] |
| Content server | no data | - | - | - | 3.13% [2.86, 3.43] | 3.13% [2.87, 3.41] | 3.13% [2.88, 3.42] |
| First hop | no data | - | - | - | 3.40% [3.09, 3.70] | 3.40% [3.09, 3.69] | 3.27% [2.99, 3.55] |
| Credential processor | no data | - | - | - | 3.34% [3.11, 3.57] | 3.34% [3.11, 3.58] | 3.22% [3.01, 3.44] |
| Gatekeeper | no data | - | - | - | 3.22% [2.92, 3.51] | 3.22% [2.92, 3.51] | 3.12% [2.84, 3.41] |
| Combined | no data | - | - | - | 3.31% [3.09, 3.53] | 3.31% [3.09, 3.54] | 3.20% [2.99, 3.42] |
| Validator | no data | - | - | - | 3.08% [2.69, 3.46] | 3.08% [2.70, 3.50] | 3.19% [2.83, 3.54] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 2.99 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |
| other 95% | 1240 | 2.99 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |

Per run: 0.2 s to simulate, 1.9 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.03.

## G1_bundle_w0, R = 100

bundle, w0 population, no system decoys. 103 real devices, 0 system decoys, 40 runs, 12,157 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.89% [0.72, 1.07] | 0.89% [0.72, 1.06] | 0.91% [0.80, 1.01] |
| Observer of every link | no data | - | - | - | 0.94% [0.78, 1.09] | 0.94% [0.78, 1.09] | 0.98% [0.87, 1.08] |
| Content server | no data | - | - | - | 0.95% [0.83, 1.07] | 0.95% [0.83, 1.08] | 0.95% [0.83, 1.08] |
| First hop | no data | - | - | - | 0.88% [0.71, 1.05] | 0.88% [0.72, 1.06] | 0.92% [0.81, 1.03] |
| Credential processor | no data | - | - | - | 0.86% [0.73, 1.00] | 0.86% [0.73, 1.00] | 0.89% [0.81, 0.97] |
| Gatekeeper | no data | - | - | - | 0.81% [0.68, 0.95] | 0.81% [0.69, 0.95] | 0.90% [0.81, 0.99] |
| Combined | no data | - | - | - | 0.87% [0.75, 0.99] | 0.87% [0.74, 1.00] | 0.90% [0.82, 0.98] |
| Validator | no data | - | - | - | 0.90% [0.71, 1.09] | 0.90% [0.72, 1.08] | 0.96% [0.84, 1.09] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 2.99 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |
| other 95% | 4120 | 2.99 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |

Per run: 0.4 s to simulate, 4.8 s to score, 1.25 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.02.

## G1_bundle_w0, R = 300

bundle, w0 population, no system decoys. 308 real devices, 0 system decoys, 40 runs, 36,898 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.33% [0.28, 0.37] | 0.33% [0.27, 0.38] | 0.33% [0.29, 0.37] |
| Observer of every link | no data | - | - | - | 0.33% [0.28, 0.37] | 0.33% [0.28, 0.37] | 0.33% [0.29, 0.37] |
| Content server | no data | - | - | - | 0.36% [0.31, 0.40] | 0.36% [0.31, 0.40] | 0.36% [0.31, 0.40] |
| First hop | no data | - | - | - | 0.32% [0.28, 0.37] | 0.32% [0.27, 0.37] | 0.33% [0.29, 0.36] |
| Credential processor | no data | - | - | - | 0.32% [0.28, 0.37] | 0.32% [0.28, 0.37] | 0.32% [0.29, 0.36] |
| Gatekeeper | no data | - | - | - | 0.32% [0.27, 0.36] | 0.32% [0.27, 0.37] | 0.32% [0.28, 0.36] |
| Combined | no data | - | - | - | 0.32% [0.29, 0.36] | 0.32% [0.28, 0.37] | 0.32% [0.29, 0.36] |
| Validator | no data | - | - | - | 0.36% [0.30, 0.42] | 0.36% [0.30, 0.42] | 0.34% [0.31, 0.38] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.99 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |
| other 95% | 12320 | 2.99 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |

Per run: 1.3 s to simulate, 15.0 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.00.

## G1_bundle_w0_decoys, R = 10

bundle, w0 population, with system decoys. 10 real devices, 100 system decoys, 40 runs, 7,905 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.92% [0.15, 1.88] | 0.92% [0.15, 1.95] | 0.79% [0.49, 0.95] |
| Observer of every link | no data | - | - | - | 1.29% [0.28, 2.37] | 1.29% [0.27, 2.52] | 0.97% [0.87, 1.10] |
| Content server | no data | - | - | - | 0.74% [0.37, 1.17] | 0.74% [0.37, 1.17] | 8.82% [7.49, 10.55] |
| First hop | no data | - | - | - | 0.92% [0.15, 1.90] | 0.92% [0.15, 1.97] | 0.79% [0.48, 0.95] |
| Credential processor | no data | - | - | - | 0.80% [0.23, 1.52] | 0.80% [0.24, 1.49] | 0.81% [0.65, 0.91] |
| Gatekeeper | no data | - | - | - | 0.73% [0.11, 1.57] | 0.73% [0.12, 1.54] | 0.84% [0.67, 0.94] |
| Combined | no data | - | - | - | 0.84% [0.28, 1.49] | 0.84% [0.30, 1.53] | 0.79% [0.63, 0.90] |
| Validator | no data | - | - | - | 0.90% [0.49, 1.33] | 0.90% [0.51, 1.31] | 0.98% [0.75, 1.22] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.06 | 1.33 | 959 | 85 / 85 / 116 | 15 | 0.00% |
| other 95% | 400 | 3.06 | 1.33 | 959 | 85 / 85 / 116 | 15 | 0.00% |

Per run: 0.8 s to simulate, 9.8 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.02.

## G1_bundle_w0_decoys, R = 30

bundle, w0 population, with system decoys. 31 real devices, 103 system decoys, 40 runs, 7,931 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.84% [0.41, 1.33] | 0.84% [0.39, 1.33] | 0.73% [0.62, 0.84] |
| Observer of every link | no data | - | - | - | 0.87% [0.43, 1.40] | 0.87% [0.43, 1.39] | 0.70% [0.60, 0.86] |
| Content server | no data | - | - | - | 0.70% [0.46, 0.98] | 0.70% [0.46, 0.98] | 3.27% [2.61, 3.93] |
| First hop | no data | - | - | - | 0.84% [0.41, 1.36] | 0.84% [0.40, 1.35] | 0.73% [0.63, 0.83] |
| Credential processor | no data | - | - | - | 0.60% [0.29, 0.99] | 0.60% [0.29, 0.99] | 0.70% [0.60, 0.80] |
| Gatekeeper | no data | - | - | - | 0.59% [0.28, 0.94] | 0.59% [0.28, 0.94] | 0.68% [0.58, 0.78] |
| Combined | no data | - | - | - | 0.60% [0.31, 0.93] | 0.60% [0.31, 0.95] | 0.70% [0.61, 0.79] |
| Validator | no data | - | - | - | 0.67% [0.39, 0.97] | 0.67% [0.38, 0.99] | 0.77% [0.52, 1.00] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 2.99 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |
| other 95% | 1240 | 2.99 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |

Per run: 0.7 s to simulate, 7.1 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.01.

## G1_bundle_w0_decoys, R = 100

bundle, w0 population, with system decoys. 103 real devices, 103 system decoys, 40 runs, 12,157 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.53% [0.33, 0.73] | 0.53% [0.34, 0.75] | 0.43% [0.36, 0.50] |
| Observer of every link | no data | - | - | - | 0.44% [0.27, 0.63] | 0.44% [0.27, 0.64] | 0.46% [0.38, 0.54] |
| Content server | no data | - | - | - | 0.52% [0.41, 0.64] | 0.52% [0.40, 0.64] | 1.00% [0.82, 1.19] |
| First hop | no data | - | - | - | 0.49% [0.31, 0.68] | 0.49% [0.32, 0.68] | 0.44% [0.37, 0.51] |
| Credential processor | no data | - | - | - | 0.50% [0.36, 0.65] | 0.50% [0.36, 0.66] | 0.43% [0.37, 0.49] |
| Gatekeeper | no data | - | - | - | 0.55% [0.38, 0.72] | 0.55% [0.38, 0.73] | 0.45% [0.39, 0.51] |
| Combined | no data | - | - | - | 0.48% [0.36, 0.61] | 0.48% [0.35, 0.60] | 0.43% [0.37, 0.49] |
| Validator | no data | - | - | - | 0.40% [0.26, 0.57] | 0.40% [0.25, 0.58] | 0.45% [0.37, 0.54] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 2.99 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |
| other 95% | 4120 | 2.99 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.00% |

Per run: 0.9 s to simulate, 9.7 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.00.

## G1_bundle_w0_decoys, R = 300

bundle, w0 population, with system decoys. 308 real devices, 103 system decoys, 40 runs, 36,898 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.23% [0.17, 0.30] | 0.23% [0.17, 0.30] | 0.25% [0.21, 0.30] |
| Observer of every link | no data | - | - | - | 0.25% [0.19, 0.31] | 0.25% [0.19, 0.31] | 0.24% [0.21, 0.27] |
| Content server | no data | - | - | - | 0.25% [0.21, 0.30] | 0.25% [0.21, 0.30] | 0.35% [0.29, 0.40] |
| First hop | no data | - | - | - | 0.21% [0.15, 0.28] | 0.21% [0.16, 0.28] | 0.25% [0.21, 0.29] |
| Credential processor | no data | - | - | - | 0.25% [0.20, 0.30] | 0.25% [0.20, 0.31] | 0.24% [0.22, 0.28] |
| Gatekeeper | no data | - | - | - | 0.24% [0.18, 0.30] | 0.24% [0.18, 0.30] | 0.24% [0.20, 0.28] |
| Combined | no data | - | - | - | 0.24% [0.19, 0.29] | 0.24% [0.19, 0.29] | 0.24% [0.22, 0.28] |
| Validator | no data | - | - | - | 0.29% [0.23, 0.36] | 0.29% [0.23, 0.36] | 0.25% [0.21, 0.28] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.99 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |
| other 95% | 12320 | 2.99 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.00% |

Per run: 1.9 s to simulate, 21.6 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.00.

## G1_fmech_mixed, R = 10

fmech, mixed population, no system decoys. 10 real devices, 0 system decoys, 40 runs, 8,316 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 100.00% [100.00, 100.00] | 53.55% [53.55, 53.55] | 84.48% [76.48, 92.15] | 21.59% [17.92, 24.98] | 33.24% [30.58, 36.10] | 30.45% [28.11, 33.05] |
| Content server | fail | 99.43% [99.43, 99.43] | 54.37% [54.37, 54.37] | 80.71% [74.10, 87.44] | 29.86% [27.00, 32.79] | 39.27% [37.15, 41.65] | 39.27% [37.05, 41.81] |
| First hop | fail | 100.00% [100.00, 100.00] | 53.55% [53.55, 53.55] | 83.94% [75.78, 92.17] | 21.71% [18.38, 24.88] | 33.23% [30.72, 36.00] | 30.45% [28.39, 32.96] |
| Credential processor | fail | 100.00% [100.00, 100.00] | 53.55% [53.55, 53.55] | 84.21% [76.90, 91.94] | 21.64% [18.49, 24.90] | 33.23% [30.78, 36.11] | 30.44% [28.18, 32.95] |
| Gatekeeper | fail | 100.00% [100.00, 100.00] | 53.55% [53.55, 53.55] | 84.26% [76.37, 91.67] | 21.67% [18.30, 24.80] | 33.26% [30.68, 36.10] | 30.44% [28.21, 32.94] |
| Combined | fail | 99.94% [99.94, 99.94] | 53.55% [53.55, 53.55] | 83.71% [75.90, 90.91] | 22.50% [19.25, 25.80] | 33.84% [31.24, 36.73] | 30.43% [28.22, 32.97] |
| Validator | fail | 100.00% [100.00, 100.00] | 53.55% [53.55, 53.55] | 81.49% [72.21, 90.08] | 21.97% [18.42, 25.00] | 33.00% [30.32, 35.90] | 30.18% [27.93, 32.62] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.15 | 0.35 | 83 | 49 / 48 / 77 | 0 | 0.00% |
| top 1% | 1 | 24.20 | 2.42 | 581 | 50 / 49 / 78 | 0 | 0.00% |
| top 5% | 18 | 13.02 | 1.30 | 313 | 49 / 49 / 78 | 0 | 0.00% |
| other 95% | 382 | 2.68 | 0.30 | 73 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.3 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed, R = 30

fmech, mixed population, no system decoys. 31 real devices, 0 system decoys, 40 runs, 8,058 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 85.21% [64.92, 97.34] | 21.56% [17.89, 25.83] | 63.44% [52.71, 75.57] | 7.79% [5.21, 10.77] | 18.40% [16.37, 20.39] | 16.71% [15.15, 18.39] |
| Content server | fail | 78.76% [65.35, 88.74] | 25.12% [20.27, 30.41] | 60.08% [51.89, 68.90] | 12.93% [10.64, 15.43] | 21.92% [20.19, 23.68] | 21.92% [20.16, 23.69] |
| First hop | fail | 85.45% [65.31, 97.76] | 21.48% [17.35, 25.64] | 63.17% [52.24, 75.34] | 7.85% [5.31, 10.69] | 18.40% [16.39, 20.44] | 16.71% [15.15, 18.50] |
| Credential processor | fail | 85.49% [66.09, 97.70] | 21.46% [17.59, 25.51] | 63.22% [52.74, 74.84] | 7.84% [5.33, 10.90] | 18.41% [16.32, 20.52] | 16.71% [15.14, 18.44] |
| Gatekeeper | fail | 85.21% [64.18, 97.65] | 21.56% [17.80, 25.78] | 62.87% [52.31, 74.21] | 7.91% [5.34, 10.93] | 18.40% [16.40, 20.34] | 16.71% [15.06, 18.25] |
| Combined | fail | 84.94% [65.57, 96.70] | 21.41% [17.72, 25.40] | 62.84% [52.18, 74.01] | 8.37% [5.85, 11.45] | 18.76% [16.81, 20.68] | 16.72% [15.07, 18.44] |
| Validator | fail | 81.46% [59.37, 95.29] | 21.97% [18.21, 25.87] | 62.20% [51.64, 73.17] | 7.88% [5.27, 10.83] | 18.24% [16.20, 20.31] | 16.63% [15.07, 18.35] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 3.03 | 0.34 | 81 | 47 / 46 / 77 | 0 | 0.00% |
| top 1% | 9 | 27.99 | 2.79 | 672 | 46 / 43 / 76 | 0 | 0.00% |
| top 5% | 44 | 16.78 | 1.68 | 403 | 47 / 46 / 77 | 0 | 0.00% |
| other 95% | 1196 | 2.53 | 0.29 | 70 | 47 / 47 / 77 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.4 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed, R = 100

fmech, mixed population, no system decoys. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 56.92% [43.14, 70.49] | 9.99% [8.19, 11.67] | 30.96% [25.84, 36.03] | 2.35% [1.08, 3.80] | 9.69% [8.43, 10.92] | 8.66% [7.72, 9.69] |
| Content server | fail | 52.41% [39.35, 65.76] | 11.34% [9.69, 12.85] | 32.95% [28.27, 37.77] | 3.56% [2.25, 5.01] | 11.11% [10.11, 12.13] | 11.11% [10.16, 12.12] |
| First hop | fail | 56.17% [42.06, 69.51] | 10.07% [8.27, 11.73] | 30.97% [25.90, 35.91] | 2.34% [1.08, 3.74] | 9.69% [8.50, 10.90] | 8.66% [7.73, 9.64] |
| Credential processor | fail | 56.33% [43.03, 69.31] | 10.06% [8.33, 11.55] | 30.93% [26.00, 35.80] | 2.35% [1.13, 3.73] | 9.69% [8.47, 10.93] | 8.66% [7.74, 9.60] |
| Gatekeeper | fail | 56.36% [42.45, 69.71] | 10.05% [8.34, 11.63] | 31.00% [25.89, 36.02] | 2.33% [1.12, 3.71] | 9.69% [8.43, 10.86] | 8.66% [7.73, 9.67] |
| Combined | fail | 55.71% [41.32, 68.88] | 10.08% [8.38, 11.79] | 31.16% [26.02, 36.59] | 2.46% [1.27, 3.91] | 9.83% [8.63, 11.06] | 8.66% [7.76, 9.64] |
| Validator | fail | 55.52% [41.41, 69.02] | 10.10% [8.27, 11.62] | 30.94% [26.12, 36.15] | 2.29% [1.06, 3.78] | 9.64% [8.48, 10.83] | 8.67% [7.71, 9.68] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 0.36 | 87 | 48 / 48 / 77 | 0 | 0.00% |
| top 1% | 37 | 33.24 | 3.32 | 798 | 48 / 47 / 77 | 0 | 0.00% |
| top 5% | 203 | 17.15 | 1.71 | 412 | 49 / 48 / 77 | 0 | 0.00% |
| other 95% | 3917 | 2.53 | 0.29 | 70 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.3 s to simulate, 1.3 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed, R = 300

fmech, mixed population, no system decoys. 308 real devices, 0 system decoys, 40 runs, 35,322 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 35.15% [28.24, 42.69] | 4.71% [3.99, 5.59] | 19.89% [16.98, 23.78] | 0.36% [0.15, 0.62] | 4.90% [4.33, 5.54] | 4.35% [3.90, 4.84] |
| Content server | fail | 35.25% [28.30, 42.09] | 6.63% [5.64, 7.63] | 21.62% [18.66, 25.26] | 1.37% [0.90, 1.91] | 6.08% [5.45, 6.75] | 6.08% [5.47, 6.73] |
| First hop | fail | 35.11% [28.65, 42.86] | 4.71% [3.95, 5.57] | 19.88% [17.07, 23.72] | 0.36% [0.15, 0.62] | 4.90% [4.32, 5.50] | 4.35% [3.84, 4.86] |
| Credential processor | fail | 35.15% [28.31, 42.50] | 4.71% [3.98, 5.60] | 19.89% [17.02, 23.66] | 0.36% [0.15, 0.62] | 4.90% [4.31, 5.55] | 4.35% [3.87, 4.85] |
| Gatekeeper | fail | 35.15% [28.44, 42.19] | 4.71% [3.95, 5.60] | 19.89% [16.96, 23.51] | 0.36% [0.15, 0.62] | 4.90% [4.27, 5.49] | 4.35% [3.86, 4.85] |
| Combined | fail | 35.14% [28.70, 42.43] | 4.71% [3.97, 5.67] | 20.05% [17.31, 23.74] | 0.46% [0.24, 0.73] | 5.02% [4.39, 5.63] | 4.35% [3.87, 4.85] |
| Validator | fail | 36.64% [29.41, 44.35] | 4.67% [3.99, 5.47] | 19.65% [16.94, 23.71] | 0.45% [0.19, 0.78] | 4.91% [4.31, 5.53] | 4.32% [3.85, 4.88] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.87 | 0.32 | 78 | 48 / 49 / 77 | 0 | 0.00% |
| top 1% | 97 | 29.21 | 2.92 | 701 | 49 / 49 / 76 | 0 | 0.00% |
| top 5% | 456 | 16.87 | 1.68 | 405 | 48 / 48 / 76 | 0 | 0.00% |
| other 95% | 11864 | 2.33 | 0.27 | 65 | 49 / 49 / 77 | 0 | 0.00% |

Per run: 0.7 s to simulate, 7.2 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed_decoys, R = 10

fmech, mixed population, with system decoys. 10 real devices, 100 system decoys, 40 runs, 7,728 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 38.78% [38.78, 38.78] | 4.95% [4.95, 4.95] | 12.65% [3.19, 22.26] | 1.91% [0.40, 4.11] | 4.09% [1.67, 6.88] | 5.56% [4.88, 6.47] |
| Content server | fail | 22.45% [22.45, 22.45] | 55.93% [55.93, 55.93] | 16.55% [6.79, 26.49] | 3.01% [1.39, 5.15] | 5.75% [3.11, 8.85] | 57.76% [53.60, 61.60] |
| First hop | fail | 38.78% [38.78, 38.78] | 4.95% [4.95, 4.95] | 12.65% [2.75, 21.98] | 1.88% [0.35, 4.12] | 4.06% [1.66, 6.85] | 5.57% [4.89, 6.57] |
| Credential processor | fail | 38.78% [38.78, 38.78] | 4.95% [4.95, 4.95] | 12.65% [3.02, 22.09] | 1.90% [0.35, 4.07] | 4.08% [1.64, 6.71] | 5.56% [4.88, 6.52] |
| Gatekeeper | fail | 38.78% [38.78, 38.78] | 4.95% [4.95, 4.95] | 12.65% [3.11, 22.41] | 1.84% [0.33, 3.97] | 4.03% [1.54, 6.86] | 5.59% [4.92, 6.56] |
| Combined | fail | 37.14% [37.14, 37.14] | 4.95% [4.95, 4.95] | 13.04% [3.33, 22.15] | 2.00% [0.48, 4.18] | 4.23% [1.76, 6.99] | 5.57% [4.88, 6.55] |
| Validator | fail | 26.53% [26.53, 26.53] | 5.09% [5.09, 5.09] | 12.84% [2.59, 22.79] | 1.98% [0.44, 4.15] | 4.18% [1.69, 7.19] | 5.52% [4.96, 6.35] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 2.93 | 0.33 | 79 | 48 / 48 / 77 | 0 | 0.00% |
| top 1% | 1 | 20.87 | 2.08 | 501 | 47 / 45 / 76 | 0 | 0.00% |
| top 5% | 18 | 13.22 | 1.32 | 318 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 382 | 2.44 | 0.28 | 68 | 48 / 49 / 77 | 0 | 0.00% |

Per run: 0.4 s to simulate, 6.4 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed_decoys, R = 30

fmech, mixed population, with system decoys. 31 real devices, 103 system decoys, 40 runs, 8,272 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 46.09% [0.00, 78.43] | 9.08% [6.50, 13.07] | 24.57% [14.06, 34.85] | 1.96% [0.69, 3.60] | 7.39% [4.22, 10.78] | 6.69% [4.99, 8.46] |
| Content server | undecided | 46.42% [0.00, 65.69] | 31.20% [0.00, 44.40] | 26.54% [15.50, 37.37] | 3.57% [1.92, 5.31] | 9.08% [5.89, 12.45] | 31.07% [26.23, 35.94] |
| First hop | undecided | 46.09% [0.00, 78.43] | 9.08% [6.50, 13.07] | 24.60% [14.24, 34.89] | 1.96% [0.69, 3.57] | 7.39% [4.26, 10.57] | 6.68% [5.00, 8.59] |
| Credential processor | undecided | 46.09% [0.00, 78.43] | 9.08% [6.50, 13.07] | 24.64% [13.72, 35.04] | 1.96% [0.67, 3.55] | 7.40% [4.37, 10.78] | 6.66% [4.99, 8.54] |
| Gatekeeper | undecided | 46.09% [0.00, 77.78] | 9.08% [6.50, 13.07] | 24.61% [13.51, 35.48] | 1.96% [0.67, 3.51] | 7.39% [4.26, 10.57] | 6.68% [5.06, 8.58] |
| Combined | undecided | 46.12% [0.00, 77.16] | 9.08% [6.50, 13.07] | 24.81% [14.19, 35.11] | 2.12% [0.76, 3.68] | 7.57% [4.45, 10.83] | 6.67% [4.98, 8.57] |
| Validator | undecided | 46.09% [0.00, 75.34] | 9.08% [6.50, 13.07] | 24.37% [13.51, 34.59] | 1.83% [0.56, 3.36] | 7.24% [4.21, 10.42] | 6.66% [5.01, 8.57] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 3.04 | 0.34 | 82 | 47 / 47 / 77 | 0 | 0.00% |
| top 1% | 6 | 33.08 | 3.30 | 794 | 46 / 43 / 75 | 0 | 0.00% |
| top 5% | 58 | 15.02 | 1.50 | 361 | 47 / 46 / 76 | 0 | 0.00% |
| other 95% | 1182 | 2.45 | 0.28 | 68 | 48 / 47 / 77 | 0 | 0.00% |

Per run: 0.4 s to simulate, 2.9 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed_decoys, R = 100

fmech, mixed population, with system decoys. 103 real devices, 103 system decoys, 40 runs, 13,775 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 41.83% [25.84, 56.43] | 8.05% [5.04, 12.17] | 21.84% [15.81, 28.47] | 0.97% [0.07, 2.05] | 6.48% [4.63, 8.36] | 6.43% [4.72, 8.80] |
| Content server | fail | 41.36% [25.77, 54.33] | 13.85% [11.45, 15.89] | 22.88% [16.72, 29.16] | 2.12% [1.10, 3.39] | 7.60% [5.83, 9.36] | 12.57% [11.08, 14.01] |
| First hop | fail | 41.83% [24.19, 56.72] | 8.05% [5.05, 12.26] | 21.84% [15.27, 28.87] | 0.97% [0.06, 2.09] | 6.48% [4.65, 8.32] | 6.43% [4.80, 8.86] |
| Credential processor | fail | 41.83% [25.75, 57.22] | 8.05% [5.02, 12.25] | 21.84% [15.17, 28.63] | 0.97% [0.07, 2.09] | 6.48% [4.70, 8.29] | 6.43% [4.78, 9.00] |
| Gatekeeper | fail | 41.83% [25.36, 56.74] | 8.05% [5.02, 12.10] | 21.84% [15.46, 28.82] | 0.97% [0.06, 2.02] | 6.48% [4.78, 8.30] | 6.43% [4.71, 8.89] |
| Combined | fail | 41.80% [25.59, 56.19] | 8.05% [5.05, 11.90] | 21.95% [15.35, 28.61] | 1.08% [0.27, 2.19] | 6.60% [4.78, 8.48] | 6.43% [4.72, 8.89] |
| Validator | fail | 39.03% [21.19, 54.35] | 8.21% [5.04, 12.51] | 20.11% [13.26, 26.79] | 1.21% [0.33, 2.34] | 6.21% [4.31, 8.08] | 6.38% [4.66, 8.71] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.30 | 0.36 | 87 | 49 / 48 / 77 | 0 | 0.00% |
| top 1% | 38 | 34.69 | 3.46 | 833 | 49 / 49 / 78 | 0 | 0.00% |
| top 5% | 206 | 17.40 | 1.74 | 418 | 49 / 48 / 77 | 0 | 0.00% |
| other 95% | 3914 | 2.55 | 0.29 | 70 | 49 / 49 / 77 | 0 | 0.00% |

Per run: 0.5 s to simulate, 3.6 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_mixed_decoys, R = 300

fmech, mixed population, with system decoys. 308 real devices, 103 system decoys, 40 runs, 35,174 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 36.46% [26.92, 46.57] | 3.80% [3.18, 4.46] | 16.95% [11.96, 23.31] | 0.71% [0.32, 1.17] | 4.31% [3.27, 5.49] | 3.36% [2.94, 3.83] |
| Content server | fail | 38.63% [29.17, 47.67] | 7.95% [6.31, 9.62] | 18.86% [13.99, 24.28] | 1.25% [0.80, 1.77] | 5.16% [4.06, 6.36] | 7.09% [6.02, 8.26] |
| First hop | fail | 36.46% [26.44, 47.62] | 3.80% [3.13, 4.47] | 16.95% [12.17, 23.03] | 0.71% [0.34, 1.15] | 4.31% [3.22, 5.48] | 3.36% [2.94, 3.80] |
| Credential processor | fail | 36.46% [26.58, 46.87] | 3.80% [3.15, 4.49] | 16.95% [12.03, 23.18] | 0.71% [0.33, 1.18] | 4.31% [3.25, 5.52] | 3.36% [2.93, 3.81] |
| Gatekeeper | fail | 36.46% [26.62, 47.03] | 3.80% [3.13, 4.45] | 16.95% [11.90, 23.46] | 0.68% [0.31, 1.12] | 4.29% [3.23, 5.57] | 3.36% [2.94, 3.84] |
| Combined | fail | 36.67% [26.75, 46.54] | 3.80% [3.15, 4.47] | 17.14% [12.52, 23.27] | 0.75% [0.38, 1.21] | 4.39% [3.30, 5.59] | 3.36% [2.93, 3.83] |
| Validator | fail | 36.46% [26.52, 47.21] | 3.83% [3.18, 4.54] | 17.41% [12.67, 23.29] | 0.73% [0.34, 1.17] | 4.44% [3.36, 5.59] | 3.34% [2.91, 3.79] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.84 | 0.32 | 77 | 48 / 49 / 77 | 0 | 0.00% |
| top 1% | 85 | 30.98 | 3.09 | 744 | 49 / 49 / 77 | 0 | 0.00% |
| top 5% | 433 | 16.98 | 1.70 | 408 | 49 / 49 / 77 | 0 | 0.00% |
| other 95% | 11887 | 2.33 | 0.27 | 65 | 48 / 49 / 77 | 0 | 0.00% |

Per run: 1.0 s to simulate, 11.2 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0, R = 10

fmech, w0 population, no system decoys. 10 real devices, 0 system decoys, 40 runs, 7,905 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 19.17% [18.66, 19.65] | 19.17% [18.68, 19.67] | 18.53% [18.13, 18.95] |
| Content server | no data | - | - | - | 30.33% [29.80, 30.87] | 30.33% [29.81, 30.88] | 30.33% [29.81, 30.88] |
| First hop | no data | - | - | - | 19.16% [18.69, 19.66] | 19.16% [18.69, 19.67] | 18.53% [18.11, 18.96] |
| Credential processor | no data | - | - | - | 19.17% [18.68, 19.66] | 19.17% [18.66, 19.68] | 18.53% [18.12, 18.96] |
| Gatekeeper | no data | - | - | - | 19.20% [18.72, 19.71] | 19.20% [18.74, 19.70] | 18.55% [18.15, 18.96] |
| Combined | no data | - | - | - | 20.29% [19.84, 20.74] | 20.29% [19.82, 20.76] | 18.53% [18.13, 18.98] |
| Validator | no data | - | - | - | 19.06% [18.53, 19.60] | 19.06% [18.53, 19.61] | 18.33% [17.89, 18.79] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.06 | 0.32 | 77 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 400 | 3.06 | 0.32 | 77 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.2 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0, R = 30

fmech, w0 population, no system decoys. 31 real devices, 0 system decoys, 40 runs, 7,931 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 7.54% [7.14, 7.99] | 7.54% [7.11, 7.98] | 7.22% [7.00, 7.47] |
| Content server | no data | - | - | - | 12.38% [11.84, 12.94] | 12.38% [11.83, 12.92] | 12.38% [11.83, 12.92] |
| First hop | no data | - | - | - | 7.54% [7.12, 7.99] | 7.54% [7.13, 8.00] | 7.21% [6.98, 7.44] |
| Credential processor | no data | - | - | - | 7.53% [7.11, 7.96] | 7.53% [7.10, 7.99] | 7.21% [7.00, 7.46] |
| Gatekeeper | no data | - | - | - | 7.54% [7.09, 7.97] | 7.54% [7.10, 8.00] | 7.21% [6.99, 7.44] |
| Combined | no data | - | - | - | 8.01% [7.60, 8.43] | 8.01% [7.60, 8.44] | 7.21% [6.97, 7.44] |
| Validator | no data | - | - | - | 7.35% [6.92, 7.81] | 7.35% [6.91, 7.79] | 7.07% [6.85, 7.29] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 2.99 | 0.31 | 76 | 47 / 46 / 76 | 0 | 0.00% |
| other 95% | 1240 | 2.99 | 0.31 | 76 | 47 / 46 / 76 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.3 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0, R = 100

fmech, w0 population, no system decoys. 103 real devices, 0 system decoys, 40 runs, 12,157 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 2.61% [2.44, 2.77] | 2.61% [2.45, 2.77] | 2.48% [2.40, 2.56] |
| Content server | no data | - | - | - | 4.75% [4.44, 5.05] | 4.75% [4.45, 5.05] | 4.75% [4.47, 5.05] |
| First hop | no data | - | - | - | 2.60% [2.45, 2.75] | 2.60% [2.45, 2.76] | 2.48% [2.40, 2.55] |
| Credential processor | no data | - | - | - | 2.60% [2.45, 2.77] | 2.60% [2.44, 2.77] | 2.48% [2.40, 2.56] |
| Gatekeeper | no data | - | - | - | 2.60% [2.43, 2.76] | 2.60% [2.44, 2.75] | 2.48% [2.40, 2.55] |
| Combined | no data | - | - | - | 2.81% [2.67, 2.96] | 2.81% [2.66, 2.96] | 2.48% [2.40, 2.55] |
| Validator | no data | - | - | - | 2.37% [2.22, 2.52] | 2.37% [2.22, 2.52] | 2.41% [2.33, 2.49] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 2.99 | 0.31 | 76 | 48 / 48 / 76 | 0 | 0.00% |
| other 95% | 4120 | 2.99 | 0.31 | 76 | 48 / 48 / 76 | 0 | 0.00% |

Per run: 0.2 s to simulate, 1.0 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0, R = 300

fmech, w0 population, no system decoys. 308 real devices, 0 system decoys, 40 runs, 36,898 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.87% [0.81, 0.93] | 0.87% [0.81, 0.93] | 0.91% [0.89, 0.94] |
| Content server | no data | - | - | - | 1.78% [1.69, 1.86] | 1.78% [1.69, 1.86] | 1.78% [1.70, 1.87] |
| First hop | no data | - | - | - | 0.87% [0.81, 0.93] | 0.87% [0.80, 0.93] | 0.91% [0.89, 0.94] |
| Credential processor | no data | - | - | - | 0.87% [0.80, 0.93] | 0.87% [0.80, 0.93] | 0.91% [0.89, 0.94] |
| Gatekeeper | no data | - | - | - | 0.86% [0.80, 0.93] | 0.86% [0.80, 0.92] | 0.91% [0.89, 0.94] |
| Combined | no data | - | - | - | 0.96% [0.91, 1.01] | 0.96% [0.90, 1.01] | 0.91% [0.89, 0.94] |
| Validator | no data | - | - | - | 0.89% [0.84, 0.95] | 0.89% [0.84, 0.95] | 0.88% [0.85, 0.91] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.99 | 0.31 | 76 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 12320 | 2.99 | 0.31 | 76 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.6 s to simulate, 5.9 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0_decoys, R = 10

fmech, w0 population, with system decoys. 10 real devices, 100 system decoys, 40 runs, 7,905 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 2.57% [1.62, 3.66] | 2.57% [1.65, 3.58] | 2.34% [2.26, 2.43] |
| Content server | no data | - | - | - | 4.72% [4.04, 5.42] | 4.72% [4.06, 5.40] | 34.73% [33.31, 36.09] |
| First hop | no data | - | - | - | 2.53% [1.57, 3.56] | 2.53% [1.63, 3.55] | 2.34% [2.26, 2.43] |
| Credential processor | no data | - | - | - | 2.53% [1.61, 3.50] | 2.53% [1.61, 3.52] | 2.34% [2.26, 2.43] |
| Gatekeeper | no data | - | - | - | 2.50% [1.56, 3.50] | 2.50% [1.51, 3.54] | 2.34% [2.25, 2.43] |
| Combined | no data | - | - | - | 2.75% [1.88, 3.71] | 2.75% [1.87, 3.67] | 2.34% [2.25, 2.43] |
| Validator | no data | - | - | - | 2.47% [1.51, 3.62] | 2.47% [1.46, 3.60] | 2.27% [2.14, 2.42] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.06 | 0.32 | 77 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 400 | 3.06 | 0.32 | 77 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.4 s to simulate, 4.9 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0_decoys, R = 30

fmech, w0 population, with system decoys. 31 real devices, 103 system decoys, 40 runs, 7,931 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.74% [0.99, 2.64] | 1.74% [0.95, 2.61] | 2.04% [1.92, 2.16] |
| Content server | no data | - | - | - | 3.53% [2.95, 4.17] | 3.53% [2.94, 4.20] | 15.02% [13.95, 16.07] |
| First hop | no data | - | - | - | 1.75% [0.97, 2.60] | 1.75% [1.00, 2.61] | 2.03% [1.91, 2.15] |
| Credential processor | no data | - | - | - | 1.74% [0.95, 2.63] | 1.74% [0.95, 2.68] | 2.04% [1.91, 2.16] |
| Gatekeeper | no data | - | - | - | 1.74% [0.97, 2.67] | 1.74% [0.97, 2.64] | 2.04% [1.92, 2.15] |
| Combined | no data | - | - | - | 1.93% [1.22, 2.81] | 1.93% [1.21, 2.76] | 2.03% [1.91, 2.16] |
| Validator | no data | - | - | - | 2.08% [1.25, 2.98] | 2.08% [1.27, 3.00] | 1.93% [1.81, 2.04] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 2.99 | 0.31 | 76 | 47 / 46 / 76 | 0 | 0.00% |
| other 95% | 1240 | 2.99 | 0.31 | 76 | 47 / 46 / 76 | 0 | 0.00% |

Per run: 0.3 s to simulate, 2.3 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0_decoys, R = 100

fmech, w0 population, with system decoys. 103 real devices, 103 system decoys, 40 runs, 12,157 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.41% [1.08, 1.76] | 1.41% [1.06, 1.77] | 1.33% [1.28, 1.38] |
| Content server | no data | - | - | - | 2.62% [2.35, 2.91] | 2.62% [2.35, 2.90] | 5.00% [4.66, 5.36] |
| First hop | no data | - | - | - | 1.41% [1.06, 1.77] | 1.41% [1.07, 1.79] | 1.33% [1.28, 1.38] |
| Credential processor | no data | - | - | - | 1.41% [1.06, 1.78] | 1.41% [1.06, 1.78] | 1.33% [1.28, 1.38] |
| Gatekeeper | no data | - | - | - | 1.41% [1.06, 1.79] | 1.41% [1.07, 1.77] | 1.33% [1.28, 1.38] |
| Combined | no data | - | - | - | 1.53% [1.20, 1.87] | 1.53% [1.19, 1.86] | 1.33% [1.28, 1.38] |
| Validator | no data | - | - | - | 1.30% [0.97, 1.62] | 1.30% [0.97, 1.63] | 1.26% [1.20, 1.30] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 2.99 | 0.31 | 76 | 48 / 48 / 76 | 0 | 0.00% |
| other 95% | 4120 | 2.99 | 0.31 | 76 | 48 / 48 / 76 | 0 | 0.00% |

Per run: 0.5 s to simulate, 2.8 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_fmech_w0_decoys, R = 300

fmech, w0 population, with system decoys. 308 real devices, 103 system decoys, 40 runs, 36,898 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 0.68% [0.58, 0.78] | 0.68% [0.58, 0.78] | 0.69% [0.67, 0.71] |
| Content server | no data | - | - | - | 1.39% [1.30, 1.48] | 1.39% [1.30, 1.48] | 1.79% [1.71, 1.87] |
| First hop | no data | - | - | - | 0.68% [0.58, 0.77] | 0.68% [0.58, 0.77] | 0.69% [0.67, 0.71] |
| Credential processor | no data | - | - | - | 0.68% [0.58, 0.78] | 0.68% [0.58, 0.77] | 0.69% [0.67, 0.72] |
| Gatekeeper | no data | - | - | - | 0.70% [0.60, 0.79] | 0.70% [0.60, 0.79] | 0.69% [0.67, 0.72] |
| Combined | no data | - | - | - | 0.75% [0.66, 0.83] | 0.75% [0.66, 0.84] | 0.69% [0.67, 0.72] |
| Validator | no data | - | - | - | 0.60% [0.48, 0.71] | 0.60% [0.47, 0.72] | 0.68% [0.65, 0.71] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.99 | 0.31 | 76 | 48 / 48 / 77 | 0 | 0.00% |
| other 95% | 12320 | 2.99 | 0.31 | 76 | 48 / 48 / 77 | 0 | 0.00% |

Per run: 0.9 s to simulate, 9.6 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed, R = 10

none, mixed population, no system decoys. 10 real devices, 0 system decoys, 40 runs, 8,316 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 100.00% [100.00, 100.00] | 55.08% [55.08, 55.08] | 81.49% [74.46, 88.43] | 29.86% [26.72, 32.96] | 39.42% [37.11, 41.84] | 39.45% [37.30, 41.72] |
| Content server | fail | 100.00% [100.00, 100.00] | 54.95% [54.95, 54.95] | 81.20% [74.48, 87.63] | 33.52% [30.18, 36.76] | 42.35% [40.02, 44.82] | 42.35% [40.14, 44.74] |
| First hop | fail | 100.00% [100.00, 100.00] | 55.08% [55.08, 55.08] | 81.73% [74.26, 88.29] | 29.88% [26.71, 32.87] | 39.48% [37.19, 41.76] | 39.51% [37.36, 41.84] |
| Credential processor | fail | 100.00% [100.00, 100.00] | 55.08% [55.08, 55.08] | 81.71% [74.64, 88.15] | 29.88% [26.67, 32.95] | 39.48% [37.24, 42.04] | 39.51% [37.22, 41.96] |
| Gatekeeper | fail | 100.00% [100.00, 100.00] | 55.02% [55.02, 55.02] | 81.77% [74.61, 88.52] | 30.05% [26.73, 33.09] | 39.63% [37.33, 42.11] | 39.66% [37.32, 42.20] |
| Combined | fail | 100.00% [100.00, 100.00] | 55.08% [55.08, 55.08] | 81.73% [74.65, 88.99] | 30.26% [27.01, 33.24] | 39.79% [37.52, 42.22] | 39.55% [37.42, 41.91] |
| Validator | fail | 100.00% [100.00, 100.00] | 55.25% [55.25, 55.25] | 78.38% [70.90, 85.29] | 31.92% [29.05, 35.00] | 40.52% [38.19, 43.19] | 40.56% [38.23, 42.98] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.15 | 0.10 | 76 | 20 / 19 / 28 | 0 | 0.00% |
| top 1% | 1 | 24.20 | 0.81 | 581 | 20 / 20 / 27 | 0 | 0.00% |
| top 5% | 18 | 13.02 | 0.43 | 313 | 20 / 19 / 28 | 0 | 0.00% |
| other 95% | 382 | 2.68 | 0.09 | 64 | 20 / 19 / 28 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.6 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed, R = 30

none, mixed population, no system decoys. 31 real devices, 0 system decoys, 40 runs, 8,058 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 78.64% [63.23, 90.44] | 26.23% [20.87, 32.50] | 60.96% [52.57, 69.83] | 13.07% [10.32, 15.92] | 22.20% [20.31, 24.22] | 22.46% [20.67, 24.41] |
| Content server | fail | 78.29% [64.89, 88.56] | 26.55% [21.47, 31.65] | 60.25% [51.91, 68.52] | 14.87% [12.42, 17.57] | 23.52% [21.57, 25.39] | 23.52% [21.70, 25.40] |
| First hop | fail | 78.63% [64.78, 89.06] | 26.31% [21.36, 32.77] | 60.94% [52.49, 69.66] | 13.08% [10.51, 15.96] | 22.21% [20.23, 24.13] | 22.48% [20.69, 24.27] |
| Credential processor | fail | 78.74% [65.04, 89.70] | 26.29% [21.26, 32.61] | 61.04% [52.53, 70.10] | 13.08% [10.63, 15.92] | 22.23% [20.24, 24.20] | 22.48% [20.67, 24.41] |
| Gatekeeper | fail | 78.72% [65.01, 89.97] | 26.37% [21.52, 32.58] | 60.81% [52.44, 69.15] | 13.20% [10.58, 16.04] | 22.28% [20.33, 24.30] | 22.57% [20.80, 24.42] |
| Combined | fail | 78.73% [64.65, 89.96] | 26.34% [21.19, 32.97] | 60.84% [52.40, 69.47] | 13.28% [10.74, 16.32] | 22.35% [20.46, 24.32] | 22.50% [20.80, 24.36] |
| Validator | fail | 77.46% [63.02, 88.91] | 28.51% [24.16, 35.24] | 58.56% [50.66, 66.86] | 14.14% [11.89, 16.87] | 22.61% [20.94, 24.38] | 22.89% [21.17, 24.52] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 3.03 | 0.10 | 73 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 9 | 27.99 | 0.93 | 672 | 20 / 20 / 29 | 0 | 0.00% |
| top 5% | 44 | 16.78 | 0.56 | 403 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 1196 | 2.53 | 0.08 | 61 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.6 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed, R = 100

none, mixed population, no system decoys. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 52.37% [38.42, 64.71] | 11.85% [9.94, 13.63] | 32.79% [27.97, 37.58] | 3.53% [2.28, 5.06] | 11.04% [10.00, 12.14] | 11.12% [10.04, 12.23] |
| Content server | fail | 51.49% [38.26, 64.49] | 11.36% [9.73, 12.83] | 32.91% [28.33, 37.60] | 4.01% [2.67, 5.35] | 11.43% [10.44, 12.46] | 11.43% [10.48, 12.44] |
| First hop | fail | 52.33% [39.58, 64.70] | 11.85% [9.94, 13.63] | 32.69% [28.08, 37.57] | 3.55% [2.27, 4.97] | 11.03% [10.03, 12.14] | 11.11% [10.03, 12.21] |
| Credential processor | fail | 52.56% [38.34, 65.68] | 11.86% [10.03, 13.66] | 32.84% [28.19, 37.85] | 3.52% [2.20, 4.90] | 11.05% [10.01, 12.17] | 11.13% [10.07, 12.19] |
| Gatekeeper | fail | 52.40% [39.11, 65.44] | 11.81% [9.89, 13.60] | 32.64% [28.23, 37.86] | 3.58% [2.29, 4.99] | 11.04% [10.03, 12.16] | 11.12% [10.10, 12.19] |
| Combined | fail | 52.37% [39.12, 65.52] | 11.85% [10.00, 13.63] | 32.76% [28.15, 37.47] | 3.59% [2.34, 4.99] | 11.08% [10.04, 12.14] | 11.11% [10.08, 12.24] |
| Validator | fail | 52.00% [39.92, 64.00] | 11.67% [9.87, 13.34] | 32.36% [27.90, 37.19] | 3.76% [2.46, 5.24] | 11.10% [10.12, 12.17] | 11.28% [10.27, 12.37] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 0.11 | 78 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 37 | 33.24 | 1.11 | 798 | 20 / 19 / 29 | 0 | 0.00% |
| top 5% | 203 | 17.15 | 0.57 | 412 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 3917 | 2.53 | 0.08 | 61 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.2 s to simulate, 1.8 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed, R = 300

none, mixed population, no system decoys. 308 real devices, 0 system decoys, 40 runs, 35,322 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 35.31% [28.65, 42.16] | 6.73% [5.71, 7.85] | 21.67% [18.87, 25.44] | 1.44% [0.99, 1.97] | 6.14% [5.56, 6.76] | 6.08% [5.49, 6.71] |
| Content server | fail | 35.46% [27.88, 42.33] | 6.85% [5.83, 7.90] | 21.97% [19.19, 25.76] | 1.50% [1.02, 2.05] | 6.26% [5.67, 6.89] | 6.26% [5.67, 6.88] |
| First hop | fail | 35.34% [28.21, 41.98] | 6.73% [5.72, 7.87] | 21.68% [18.86, 25.34] | 1.43% [0.95, 1.99] | 6.14% [5.52, 6.77] | 6.07% [5.47, 6.70] |
| Credential processor | fail | 35.32% [28.42, 42.61] | 6.73% [5.69, 7.84] | 21.66% [18.78, 25.20] | 1.44% [0.98, 1.99] | 6.14% [5.52, 6.75] | 6.07% [5.52, 6.66] |
| Gatekeeper | fail | 35.26% [28.29, 42.06] | 6.75% [5.69, 7.81] | 21.66% [18.88, 25.29] | 1.42% [0.96, 1.95] | 6.13% [5.53, 6.77] | 6.07% [5.50, 6.71] |
| Combined | fail | 35.37% [28.16, 42.06] | 6.74% [5.75, 7.82] | 21.71% [18.80, 25.17] | 1.44% [0.96, 2.01] | 6.15% [5.57, 6.79] | 6.07% [5.48, 6.72] |
| Validator | fail | 35.44% [28.49, 42.61] | 6.65% [5.68, 7.63] | 21.43% [18.76, 24.80] | 1.39% [0.95, 1.92] | 6.05% [5.46, 6.69] | 6.04% [5.44, 6.65] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.87 | 0.10 | 69 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 97 | 29.21 | 0.97 | 701 | 19 / 19 / 28 | 0 | 0.00% |
| top 5% | 456 | 16.87 | 0.56 | 405 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 11864 | 2.33 | 0.08 | 56 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.5 s to simulate, 8.9 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed_decoys, R = 10

none, mixed population, with system decoys. 10 real devices, 100 system decoys, 40 runs, 7,728 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 22.45% [22.45, 22.45] | 7.94% [7.94, 7.94] | 14.38% [6.24, 23.26] | 3.03% [1.36, 5.35] | 5.33% [2.98, 8.11] | 10.03% [8.78, 11.25] |
| Content server | fail | 26.19% [26.19, 26.19] | 59.23% [59.23, 59.23] | 16.65% [7.32, 26.51] | 3.37% [1.67, 5.45] | 6.06% [3.67, 8.68] | 57.52% [53.63, 61.37] |
| First hop | fail | 22.72% [22.72, 22.72] | 7.86% [7.86, 7.86] | 14.46% [5.95, 23.72] | 3.03% [1.39, 5.33] | 5.34% [2.98, 7.87] | 10.04% [8.78, 11.33] |
| Credential processor | fail | 22.57% [22.57, 22.57] | 7.92% [7.92, 7.92] | 14.35% [5.93, 23.76] | 3.03% [1.43, 5.14] | 5.32% [3.01, 7.86] | 10.03% [8.76, 11.31] |
| Gatekeeper | fail | 24.04% [24.04, 24.04] | 7.50% [7.50, 7.50] | 14.50% [6.71, 23.45] | 3.00% [1.33, 5.27] | 5.33% [2.98, 7.97] | 9.90% [8.65, 11.20] |
| Combined | fail | 23.16% [23.16, 23.16] | 7.81% [7.81, 7.81] | 14.66% [6.29, 24.84] | 3.06% [1.42, 5.15] | 5.41% [3.10, 8.09] | 10.01% [8.75, 11.29] |
| Validator | fail | 29.25% [29.25, 29.25] | 8.43% [8.43, 8.43] | 15.59% [6.83, 24.86] | 3.12% [1.65, 4.89] | 5.64% [3.43, 8.09] | 9.93% [8.77, 11.19] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 2.93 | 0.10 | 70 | 20 / 19 / 28 | 0 | 0.00% |
| top 1% | 1 | 20.87 | 0.69 | 501 | 20 / 20 / 29 | 0 | 0.00% |
| top 5% | 18 | 13.22 | 0.44 | 317 | 20 / 19 / 28 | 0 | 0.00% |
| other 95% | 382 | 2.44 | 0.08 | 59 | 20 / 20 / 28 | 0 | 0.00% |

Per run: 0.4 s to simulate, 16.7 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed_decoys, R = 30

none, mixed population, with system decoys. 31 real devices, 103 system decoys, 40 runs, 8,272 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 46.76% [6.07, 64.77] | 10.83% [7.69, 16.85] | 26.79% [16.23, 37.28] | 3.48% [1.81, 5.43] | 9.08% [6.04, 12.52] | 10.06% [8.30, 11.99] |
| Content server | fail | 46.42% [5.73, 61.97] | 32.60% [22.73, 46.43] | 27.37% [16.83, 37.96] | 3.92% [2.33, 5.68] | 9.55% [6.43, 12.72] | 32.04% [27.60, 36.62] |
| First hop | fail | 46.69% [5.21, 63.95] | 10.81% [7.69, 16.79] | 26.86% [15.21, 37.09] | 3.49% [1.84, 5.39] | 9.10% [5.81, 12.58] | 10.04% [8.34, 11.89] |
| Credential processor | fail | 46.76% [5.21, 65.58] | 10.83% [7.69, 16.85] | 26.88% [16.14, 37.41] | 3.48% [1.89, 5.51] | 9.10% [6.06, 12.62] | 10.05% [8.28, 11.88] |
| Gatekeeper | fail | 45.94% [5.21, 65.93] | 10.79% [7.69, 16.85] | 26.72% [15.86, 37.26] | 3.51% [1.87, 5.50] | 9.08% [6.01, 12.54] | 10.05% [8.34, 12.03] |
| Combined | fail | 46.58% [7.74, 66.83] | 10.81% [7.69, 16.80] | 26.88% [15.57, 36.80] | 3.53% [1.90, 5.55] | 9.14% [6.05, 12.78] | 10.03% [8.19, 11.83] |
| Validator | undecided | 45.19% [3.64, 61.44] | 10.94% [4.76, 16.18] | 26.13% [15.82, 36.92] | 3.53% [2.02, 5.16] | 8.96% [6.02, 12.38] | 9.90% [8.13, 11.91] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 3.04 | 0.10 | 73 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 6 | 33.08 | 1.10 | 794 | 20 / 21 / 29 | 0 | 0.00% |
| top 5% | 58 | 15.02 | 0.50 | 360 | 20 / 19 / 28 | 0 | 0.00% |
| other 95% | 1182 | 2.45 | 0.08 | 59 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.3 s to simulate, 5.0 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed_decoys, R = 100

none, mixed population, with system decoys. 103 real devices, 103 system decoys, 40 runs, 13,775 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 41.66% [24.57, 55.22] | 7.32% [6.03, 8.28] | 23.16% [16.75, 29.25] | 2.26% [1.15, 3.53] | 7.78% [5.87, 9.62] | 6.98% [6.28, 7.68] |
| Content server | fail | 41.28% [25.88, 53.75] | 13.97% [11.42, 15.77] | 23.31% [16.95, 29.56] | 2.47% [1.43, 3.89] | 7.98% [6.16, 9.77] | 13.05% [11.68, 14.50] |
| First hop | fail | 41.47% [25.46, 55.80] | 7.32% [6.04, 8.28] | 23.10% [16.95, 29.02] | 2.26% [1.12, 3.50] | 7.76% [5.95, 9.61] | 6.98% [6.31, 7.67] |
| Credential processor | fail | 41.59% [24.87, 54.95] | 7.32% [6.00, 8.21] | 23.13% [16.57, 29.09] | 2.26% [1.21, 3.54] | 7.78% [5.92, 9.59] | 6.98% [6.30, 7.70] |
| Gatekeeper | fail | 41.15% [25.01, 54.93] | 7.36% [6.03, 8.31] | 22.88% [16.40, 29.32] | 2.31% [1.20, 3.64] | 7.74% [5.86, 9.56] | 6.99% [6.29, 7.72] |
| Combined | fail | 41.32% [25.49, 54.10] | 7.33% [6.04, 8.28] | 23.07% [16.67, 29.05] | 2.28% [1.19, 3.58] | 7.78% [5.86, 9.57] | 6.98% [6.28, 7.66] |
| Validator | fail | 39.63% [24.18, 51.79] | 7.32% [6.01, 8.27] | 22.72% [16.70, 28.96] | 2.43% [1.43, 3.57] | 7.79% [5.97, 9.53] | 6.92% [6.15, 7.68] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.30 | 0.11 | 79 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 38 | 34.69 | 1.15 | 833 | 20 / 19 / 28 | 0 | 0.00% |
| top 5% | 206 | 17.40 | 0.58 | 418 | 20 / 19 / 28 | 0 | 0.00% |
| other 95% | 3914 | 2.55 | 0.08 | 61 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.4 s to simulate, 5.1 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_mixed_decoys, R = 300

none, mixed population, with system decoys. 308 real devices, 103 system decoys, 40 runs, 35,174 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 39.53% [30.04, 49.32] | 5.82% [4.68, 7.01] | 19.11% [14.16, 24.84] | 1.25% [0.80, 1.81] | 5.22% [4.08, 6.46] | 5.30% [4.52, 6.07] |
| Content server | fail | 39.01% [29.54, 48.10] | 8.19% [6.44, 9.83] | 19.02% [14.04, 25.17] | 1.37% [0.88, 1.90] | 5.29% [4.12, 6.44] | 7.27% [6.14, 8.48] |
| First hop | fail | 39.51% [29.76, 48.26] | 5.82% [4.73, 7.05] | 19.08% [14.15, 24.79] | 1.26% [0.79, 1.79] | 5.22% [4.08, 6.44] | 5.30% [4.55, 6.09] |
| Credential processor | fail | 39.53% [29.66, 47.91] | 5.82% [4.73, 6.99] | 19.10% [13.91, 24.85] | 1.25% [0.81, 1.78] | 5.22% [4.05, 6.52] | 5.30% [4.52, 6.10] |
| Gatekeeper | fail | 39.29% [29.42, 48.30] | 5.83% [4.73, 7.00] | 19.00% [14.18, 24.59] | 1.28% [0.81, 1.87] | 5.22% [4.07, 6.53] | 5.28% [4.52, 6.08] |
| Combined | fail | 39.40% [29.16, 48.20] | 5.83% [4.67, 6.99] | 19.06% [14.21, 24.75] | 1.27% [0.82, 1.82] | 5.22% [4.10, 6.55] | 5.30% [4.53, 6.10] |
| Validator | fail | 39.09% [29.21, 47.58] | 5.99% [4.92, 7.03] | 19.28% [14.18, 24.85] | 1.32% [0.87, 1.87] | 5.31% [4.18, 6.58] | 5.34% [4.62, 6.13] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.84 | 0.09 | 68 | 19 / 19 / 28 | 0 | 0.00% |
| top 1% | 85 | 30.98 | 1.03 | 744 | 19 / 19 / 28 | 0 | 0.00% |
| top 5% | 433 | 16.98 | 0.56 | 408 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 11887 | 2.33 | 0.08 | 56 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.8 s to simulate, 13.8 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0, R = 10

none, w0 population, no system decoys. 10 real devices, 0 system decoys, 40 runs, 7,905 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 30.08% [29.22, 30.92] | 30.08% [29.26, 30.90] | 30.01% [29.14, 30.82] |
| Content server | no data | - | - | - | 33.84% [33.15, 34.57] | 33.84% [33.14, 34.56] | 33.84% [33.13, 34.56] |
| First hop | no data | - | - | - | 30.11% [29.24, 30.96] | 30.11% [29.27, 30.91] | 30.04% [29.21, 30.83] |
| Credential processor | no data | - | - | - | 30.06% [29.19, 30.87] | 30.06% [29.17, 30.88] | 29.98% [29.17, 30.80] |
| Gatekeeper | no data | - | - | - | 30.12% [29.40, 30.85] | 30.12% [29.37, 30.84] | 30.05% [29.37, 30.75] |
| Combined | no data | - | - | - | 30.43% [29.65, 31.18] | 30.43% [29.68, 31.25] | 30.01% [29.18, 30.83] |
| Validator | no data | - | - | - | 31.30% [30.51, 32.07] | 31.30% [30.54, 32.06] | 31.30% [30.53, 32.01] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.06 | 0.10 | 73 | 20 / 19 / 28 | 0 | 0.00% |
| other 95% | 400 | 3.06 | 0.10 | 73 | 20 / 19 / 28 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.5 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0, R = 30

none, w0 population, no system decoys. 31 real devices, 0 system decoys, 40 runs, 7,931 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 12.73% [12.19, 13.32] | 12.73% [12.18, 13.33] | 12.81% [12.26, 13.39] |
| Content server | no data | - | - | - | 14.67% [14.14, 15.21] | 14.67% [14.09, 15.19] | 14.67% [14.15, 15.21] |
| First hop | no data | - | - | - | 12.70% [12.14, 13.26] | 12.70% [12.17, 13.27] | 12.78% [12.21, 13.31] |
| Credential processor | no data | - | - | - | 12.73% [12.17, 13.28] | 12.73% [12.19, 13.27] | 12.79% [12.27, 13.34] |
| Gatekeeper | no data | - | - | - | 12.56% [12.04, 13.10] | 12.56% [12.02, 13.09] | 12.65% [12.14, 13.16] |
| Combined | no data | - | - | - | 12.87% [12.35, 13.40] | 12.87% [12.40, 13.40] | 12.75% [12.25, 13.29] |
| Validator | no data | - | - | - | 13.35% [12.61, 14.15] | 13.35% [12.59, 14.16] | 13.46% [12.69, 14.20] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 1240 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.1 s to simulate, 0.6 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0, R = 100

none, w0 population, no system decoys. 103 real devices, 0 system decoys, 40 runs, 12,157 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 4.67% [4.41, 4.95] | 4.67% [4.39, 4.94] | 4.71% [4.43, 4.99] |
| Content server | no data | - | - | - | 5.28% [5.04, 5.53] | 5.28% [5.04, 5.55] | 5.28% [5.03, 5.52] |
| First hop | no data | - | - | - | 4.68% [4.42, 4.92] | 4.68% [4.44, 4.93] | 4.71% [4.44, 5.00] |
| Credential processor | no data | - | - | - | 4.68% [4.42, 4.93] | 4.68% [4.41, 4.94] | 4.71% [4.42, 4.98] |
| Gatekeeper | no data | - | - | - | 4.73% [4.50, 4.99] | 4.73% [4.50, 4.98] | 4.74% [4.48, 5.01] |
| Combined | no data | - | - | - | 4.75% [4.51, 4.98] | 4.75% [4.52, 4.99] | 4.71% [4.44, 4.99] |
| Validator | no data | - | - | - | 4.93% [4.60, 5.25] | 4.93% [4.61, 5.27] | 4.84% [4.54, 5.14] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 4120 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.2 s to simulate, 1.4 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0, R = 300

none, w0 population, no system decoys. 308 real devices, 0 system decoys, 40 runs, 36,898 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.92% [1.82, 2.02] | 1.92% [1.82, 2.01] | 1.93% [1.85, 2.01] |
| Content server | no data | - | - | - | 2.15% [2.09, 2.23] | 2.15% [2.08, 2.22] | 2.15% [2.08, 2.22] |
| First hop | no data | - | - | - | 1.91% [1.81, 2.01] | 1.91% [1.81, 2.01] | 1.92% [1.84, 2.00] |
| Credential processor | no data | - | - | - | 1.91% [1.81, 2.00] | 1.91% [1.81, 2.00] | 1.92% [1.84, 2.00] |
| Gatekeeper | no data | - | - | - | 1.87% [1.77, 1.96] | 1.87% [1.78, 1.97] | 1.89% [1.82, 1.96] |
| Combined | no data | - | - | - | 1.93% [1.84, 2.02] | 1.93% [1.84, 2.02] | 1.92% [1.84, 1.99] |
| Validator | no data | - | - | - | 1.89% [1.75, 2.03] | 1.89% [1.74, 2.03] | 1.92% [1.79, 2.04] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 12320 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.5 s to simulate, 8.6 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0_decoys, R = 10

none, w0 population, with system decoys. 10 real devices, 100 system decoys, 40 runs, 7,905 records. A plain guess: 0.91%.

Pass bar for the top 1%: 4.55%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 4.87% [4.03, 5.74] | 4.87% [4.04, 5.71] | 5.58% [5.22, 5.89] |
| Content server | no data | - | - | - | 5.72% [5.00, 6.47] | 5.72% [4.99, 6.53] | 40.47% [38.63, 42.16] |
| First hop | no data | - | - | - | 4.88% [3.99, 5.72] | 4.88% [4.07, 5.74] | 5.59% [5.26, 5.88] |
| Credential processor | no data | - | - | - | 4.87% [4.03, 5.74] | 4.87% [4.04, 5.77] | 5.56% [5.26, 5.88] |
| Gatekeeper | no data | - | - | - | 4.85% [4.02, 5.73] | 4.85% [4.03, 5.71] | 5.62% [5.31, 5.89] |
| Combined | no data | - | - | - | 4.97% [4.15, 5.86] | 4.97% [4.18, 5.84] | 5.59% [5.28, 5.87] |
| Validator | no data | - | - | - | 5.24% [4.59, 5.91] | 5.24% [4.61, 5.95] | 6.12% [5.70, 6.56] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.06 | 0.10 | 73 | 20 / 19 / 28 | 0 | 0.00% |
| other 95% | 400 | 3.06 | 0.10 | 73 | 20 / 19 / 28 | 0 | 0.00% |

Per run: 0.4 s to simulate, 12.6 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0_decoys, R = 30

none, w0 population, with system decoys. 31 real devices, 103 system decoys, 40 runs, 7,931 records. A plain guess: 0.75%.

Pass bar for the top 1%: 3.73%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 3.64% [3.04, 4.29] | 3.64% [3.02, 4.26] | 4.04% [3.71, 4.35] |
| Content server | no data | - | - | - | 4.34% [3.79, 4.90] | 4.34% [3.81, 4.89] | 17.33% [16.32, 18.29] |
| First hop | no data | - | - | - | 3.66% [3.05, 4.33] | 3.66% [3.08, 4.32] | 4.05% [3.77, 4.37] |
| Credential processor | no data | - | - | - | 3.64% [3.06, 4.27] | 3.64% [3.03, 4.31] | 4.04% [3.72, 4.35] |
| Gatekeeper | no data | - | - | - | 3.64% [3.06, 4.31] | 3.64% [3.04, 4.27] | 4.02% [3.73, 4.34] |
| Combined | no data | - | - | - | 3.73% [3.16, 4.35] | 3.73% [3.17, 4.37] | 4.04% [3.73, 4.33] |
| Validator | no data | - | - | - | 3.92% [3.28, 4.56] | 3.92% [3.33, 4.55] | 4.08% [3.58, 4.52] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 1240 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.3 s to simulate, 4.5 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0_decoys, R = 100

none, w0 population, with system decoys. 103 real devices, 103 system decoys, 40 runs, 12,157 records. A plain guess: 0.49%.

Pass bar for the top 1%: 2.43%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 2.59% [2.23, 2.93] | 2.59% [2.24, 2.95] | 2.62% [2.42, 2.84] |
| Content server | no data | - | - | - | 2.99% [2.67, 3.33] | 2.99% [2.66, 3.32] | 5.71% [5.37, 6.05] |
| First hop | no data | - | - | - | 2.59% [2.28, 2.95] | 2.59% [2.26, 2.93] | 2.62% [2.42, 2.83] |
| Credential processor | no data | - | - | - | 2.59% [2.25, 2.93] | 2.59% [2.24, 2.94] | 2.62% [2.41, 2.83] |
| Gatekeeper | no data | - | - | - | 2.53% [2.16, 2.91] | 2.53% [2.18, 2.89] | 2.59% [2.39, 2.79] |
| Combined | no data | - | - | - | 2.62% [2.31, 2.97] | 2.62% [2.30, 2.99] | 2.61% [2.42, 2.81] |
| Validator | no data | - | - | - | 2.77% [2.44, 3.14] | 2.77% [2.43, 3.16] | 2.76% [2.50, 3.02] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 4120 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.4 s to simulate, 3.8 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_none_w0_decoys, R = 300

none, w0 population, with system decoys. 308 real devices, 103 system decoys, 40 runs, 36,898 records. A plain guess: 0.24%.

Pass bar for the top 1%: 1.22%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | no data | - | - | - | 1.57% [1.47, 1.67] | 1.57% [1.47, 1.67] | 1.49% [1.42, 1.55] |
| Content server | no data | - | - | - | 1.74% [1.65, 1.83] | 1.74% [1.65, 1.83] | 2.20% [2.11, 2.29] |
| First hop | no data | - | - | - | 1.57% [1.47, 1.66] | 1.57% [1.46, 1.66] | 1.48% [1.41, 1.55] |
| Credential processor | no data | - | - | - | 1.57% [1.47, 1.66] | 1.57% [1.47, 1.66] | 1.48% [1.41, 1.55] |
| Gatekeeper | no data | - | - | - | 1.54% [1.44, 1.64] | 1.54% [1.44, 1.64] | 1.46% [1.40, 1.53] |
| Combined | no data | - | - | - | 1.58% [1.48, 1.67] | 1.58% [1.48, 1.67] | 1.48% [1.41, 1.55] |
| Validator | no data | - | - | - | 1.52% [1.40, 1.66] | 1.52% [1.39, 1.65] | 1.52% [1.43, 1.60] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |
| other 95% | 12320 | 2.99 | 0.10 | 72 | 19 / 19 / 28 | 0 | 0.00% |

Per run: 0.8 s to simulate, 14.2 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0.

## G1_control, R = 10

positive control: everyone recognizes filler. 10 real devices, 0 system decoys, 40 runs, 8,316 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 100.00% [100.00, 100.00] | 56.23% [56.23, 56.23] | 86.49% [77.49, 94.10] | 19.73% [16.07, 23.30] | 32.09% [29.37, 35.15] | 33.04% [30.06, 36.29] |
| Observer of every link | fail | 100.00% [100.00, 100.00] | 56.23% [56.23, 56.23] | 86.49% [77.56, 93.94] | 19.76% [15.94, 23.26] | 32.12% [29.52, 35.17] | 33.06% [29.98, 36.40] |
| Content server | fail | 100.00% [100.00, 100.00] | 54.35% [54.35, 54.35] | 83.86% [75.89, 91.05] | 19.97% [16.69, 23.21] | 31.81% [28.90, 34.71] | 31.81% [29.03, 34.69] |
| First hop | fail | 100.00% [100.00, 100.00] | 56.23% [56.23, 56.23] | 86.46% [77.69, 94.05] | 19.74% [16.28, 23.45] | 32.10% [29.36, 34.96] | 33.05% [30.15, 36.13] |
| Credential processor | fail | 100.00% [100.00, 100.00] | 56.23% [56.23, 56.23] | 85.20% [75.90, 92.87] | 19.99% [16.61, 23.40] | 32.07% [29.34, 35.17] | 33.00% [30.20, 36.22] |
| Gatekeeper | fail | 100.00% [100.00, 100.00] | 56.23% [56.23, 56.23] | 86.80% [77.46, 94.26] | 19.80% [16.07, 23.48] | 32.21% [29.51, 35.04] | 33.14% [30.13, 36.48] |
| Combined | fail | 100.00% [100.00, 100.00] | 56.23% [56.23, 56.23] | 85.13% [76.32, 92.36] | 19.99% [16.40, 23.27] | 32.05% [29.20, 35.26] | 33.02% [30.12, 36.45] |
| Validator | fail | 100.00% [100.00, 100.00] | 56.23% [56.23, 56.23] | 85.32% [76.34, 93.71] | 21.46% [17.84, 24.93] | 33.29% [30.76, 36.11] | 34.15% [31.42, 37.15] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.15 | 1.33 | 959 | 86 / 85 / 118 | 16 | 2.04% |
| top 1% | 1 | 24.20 | 1.30 | 935 | 91 / 90 / 120 | 15 | 0.00% |
| top 5% | 18 | 13.02 | 1.33 | 957 | 89 / 87 / 122 | 19 | 10.13% |
| other 95% | 382 | 2.68 | 1.33 | 959 | 85 / 85 / 117 | 15 | 0.21% |

Per run: 0.1 s to simulate, 1.7 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 1.00.

## G1_control, R = 30

positive control: everyone recognizes filler. 31 real devices, 0 system decoys, 40 runs, 8,058 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 77.23% [52.50, 94.43] | 23.04% [19.82, 26.56] | 51.85% [41.12, 63.32] | 9.20% [6.70, 11.79] | 17.34% [15.51, 19.28] | 17.81% [16.22, 19.50] |
| Observer of every link | fail | 77.23% [54.07, 94.61] | 23.04% [19.82, 26.41] | 51.85% [41.59, 63.64] | 9.11% [6.72, 11.60] | 17.26% [15.41, 19.23] | 17.76% [16.12, 19.34] |
| Content server | fail | 72.54% [49.49, 91.28] | 20.06% [13.82, 28.09] | 49.51% [39.90, 60.95] | 9.11% [6.71, 11.46] | 16.82% [14.85, 18.89] | 16.82% [14.89, 18.79] |
| First hop | fail | 77.23% [53.46, 94.70] | 23.04% [19.89, 26.57] | 51.69% [41.28, 63.63] | 9.22% [6.91, 11.76] | 17.32% [15.46, 19.27] | 17.80% [16.24, 19.45] |
| Credential processor | fail | 76.94% [56.79, 91.76] | 23.71% [20.41, 26.55] | 49.83% [39.33, 62.36] | 9.44% [7.02, 11.97] | 17.15% [15.23, 19.20] | 17.72% [16.10, 19.44] |
| Gatekeeper | fail | 77.23% [53.27, 95.18] | 23.04% [19.87, 26.60] | 51.31% [40.24, 63.10] | 9.27% [6.76, 11.92] | 17.29% [15.50, 19.35] | 17.82% [16.09, 19.58] |
| Combined | fail | 76.77% [55.26, 91.63] | 23.57% [19.98, 26.55] | 50.05% [38.98, 62.38] | 9.39% [6.99, 11.83] | 17.15% [15.14, 19.11] | 17.74% [16.15, 19.55] |
| Validator | fail | 93.66% [84.42, 100.00] | 22.68% [19.70, 25.82] | 64.09% [54.28, 74.67] | 7.64% [5.21, 10.46] | 18.40% [16.44, 20.35] | 18.71% [17.21, 20.24] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 3.03 | 1.33 | 960 | 86 / 86 / 119 | 16 | 2.99% |
| top 1% | 9 | 27.99 | 1.32 | 955 | 90 / 91 / 126 | 21 | 14.32% |
| top 5% | 44 | 16.78 | 1.33 | 957 | 92 / 90 / 139 | 21 | 14.31% |
| other 95% | 1196 | 2.53 | 1.33 | 960 | 85 / 86 / 116 | 15 | 0.32% |

Per run: 0.2 s to simulate, 1.3 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 1.00.

## G1_control, R = 100

positive control: everyone recognizes filler. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 50.60% [37.43, 62.61] | 8.87% [7.84, 9.99] | 25.63% [20.57, 30.91] | 1.88% [0.96, 2.97] | 7.98% [6.65, 9.41] | 8.01% [7.31, 8.82] |
| Observer of every link | fail | 52.55% [40.50, 64.34] | 8.77% [7.76, 9.87] | 24.71% [19.48, 29.81] | 1.88% [0.90, 3.00] | 7.75% [6.41, 9.01] | 7.92% [7.15, 8.81] |
| Content server | fail | 46.33% [34.79, 56.99] | 9.28% [7.40, 10.96] | 24.32% [19.63, 28.96] | 1.78% [1.08, 2.62] | 7.57% [6.35, 8.80] | 7.57% [6.39, 8.79] |
| First hop | fail | 50.60% [37.86, 63.35] | 8.87% [7.83, 9.93] | 25.63% [20.65, 31.02] | 1.88% [0.90, 2.99] | 7.98% [6.64, 9.25] | 8.01% [7.26, 8.76] |
| Credential processor | fail | 49.92% [37.37, 62.68] | 8.88% [7.83, 10.09] | 25.46% [20.36, 31.23] | 1.75% [0.98, 2.71] | 7.84% [6.54, 9.13] | 7.93% [7.21, 8.73] |
| Gatekeeper | fail | 50.60% [36.98, 62.93] | 8.88% [7.89, 10.07] | 25.46% [20.23, 30.86] | 1.93% [1.00, 3.06] | 7.97% [6.62, 9.34] | 7.99% [7.26, 8.77] |
| Combined | fail | 49.66% [37.26, 61.91] | 8.88% [7.81, 10.06] | 25.34% [20.52, 30.52] | 1.79% [0.96, 2.74] | 7.83% [6.55, 9.25] | 7.94% [7.17, 8.71] |
| Validator | fail | 52.18% [35.81, 65.98] | 9.23% [8.34, 10.52] | 26.08% [19.66, 32.76] | 2.32% [1.24, 3.55] | 8.42% [6.93, 10.00] | 8.46% [7.78, 9.23] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.4 s to simulate, 3.1 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 59. Every-link observer, correlation with the true captures per bundle: 0.99.

## G1_control, R = 300

positive control: everyone recognizes filler. 308 real devices, 0 system decoys, 40 runs, 35,292 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 27.93% [19.65, 36.93] | 3.37% [3.07, 3.78] | 15.04% [11.74, 18.96] | 0.54% [0.22, 0.99] | 3.90% [3.23, 4.58] | 3.40% [3.16, 3.72] |
| Observer of every link | fail | 27.67% [19.64, 37.53] | 3.37% [3.05, 3.78] | 15.16% [12.28, 19.11] | 0.51% [0.17, 0.95] | 3.91% [3.24, 4.64] | 3.38% [3.13, 3.68] |
| Content server | fail | 26.81% [20.17, 34.21] | 3.87% [3.02, 4.78] | 14.90% [12.10, 18.37] | 0.55% [0.26, 0.94] | 3.88% [3.28, 4.52] | 3.88% [3.27, 4.50] |
| First hop | fail | 27.94% [19.94, 36.75] | 3.36% [3.05, 3.79] | 14.99% [11.80, 18.83] | 0.54% [0.20, 0.95] | 3.89% [3.18, 4.61] | 3.40% [3.15, 3.68] |
| Credential processor | fail | 27.02% [19.27, 36.57] | 3.37% [3.04, 3.79] | 15.17% [11.77, 19.48] | 0.54% [0.22, 0.94] | 3.93% [3.26, 4.66] | 3.44% [3.16, 3.76] |
| Gatekeeper | fail | 28.11% [20.61, 37.56] | 3.37% [3.04, 3.81] | 15.56% [12.45, 19.65] | 0.59% [0.26, 1.01] | 4.06% [3.38, 4.81] | 3.42% [3.17, 3.74] |
| Combined | fail | 27.35% [19.78, 35.82] | 3.37% [3.04, 3.80] | 15.31% [12.01, 19.62] | 0.55% [0.21, 0.97] | 3.97% [3.26, 4.74] | 3.43% [3.17, 3.78] |
| Validator | fail | 28.52% [20.19, 37.24] | 3.52% [3.22, 3.95] | 15.81% [12.17, 19.88] | 0.71% [0.33, 1.16] | 4.21% [3.35, 5.09] | 3.58% [3.31, 3.90] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.87 | 1.33 | 960 | 88 / 86 / 122 | 18 | 5.07% |
| top 1% | 97 | 29.21 | 1.34 | 963 | 114 / 104 / 204 | 45 | 43.19% |
| top 5% | 456 | 16.87 | 1.33 | 962 | 98 / 92 / 169 | 28 | 20.99% |
| other 95% | 11864 | 2.33 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.26% |

Per run: 1.3 s to simulate, 9.3 s to score, 1.26 GB peak. Records not published: 30. Published after the end of the traffic: 49. Every-link observer, correlation with the true captures per bundle: 1.00.

## G1_no_mark, R = 10

bundle without the hourly mark. 10 real devices, 0 system decoys, 40 runs, 8,316 records. A plain guess: 10.00%.

Pass bar for the top 1%: 50.00%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 7.86% [0.00, 22.86] | 9.98% [7.70, 12.52] | 9.58% [7.21, 12.16] | 9.62% [7.20, 12.43] |
| Observer of every link | fail | 100.00% [100.00, 100.00] | 56.31% [56.31, 56.31] | 61.49% [41.72, 79.69] | 15.48% [12.18, 19.08] | 24.00% [19.91, 28.29] | 24.65% [20.50, 28.88] |
| Content server | pass | 21.71% [21.71, 21.71] | 75.25% [75.25, 75.25] | 23.77% [16.66, 30.85] | 28.35% [25.79, 30.75] | 27.50% [25.14, 29.82] | 27.50% [25.25, 29.88] |
| First hop | pass | 0.00% [0.00, 0.00] | - | 7.86% [0.00, 22.58] | 9.98% [7.65, 12.46] | 9.58% [7.13, 12.46] | 9.62% [7.26, 12.35] |
| Credential processor | pass | 0.00% [0.00, 0.00] | - | 7.22% [0.00, 20.21] | 10.05% [7.93, 12.64] | 9.53% [7.28, 12.20] | 9.59% [7.34, 12.27] |
| Gatekeeper | pass | 0.00% [0.00, 0.00] | - | 5.28% [0.00, 14.98] | 10.23% [8.24, 12.38] | 9.32% [7.29, 11.66] | 9.40% [7.37, 11.67] |
| Combined | pass | 1.97% [1.97, 1.97] | - | 8.57% [1.90, 21.04] | 11.88% [9.66, 14.16] | 11.27% [9.14, 13.86] | 9.55% [7.29, 11.98] |
| Validator | pass | 0.00% [0.00, 0.00] | - | 6.23% [1.91, 11.82] | 10.64% [8.97, 12.56] | 9.82% [8.49, 11.49] | 9.94% [8.51, 11.62] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 400 | 3.15 | 1.33 | 959 | 61 / 62 / 93 | 16 | 2.04% |
| top 1% | 1 | 24.20 | 1.30 | 935 | 64 / 66 / 90 | 15 | 0.00% |
| top 5% | 18 | 13.02 | 1.33 | 957 | 63 / 63 / 104 | 19 | 10.13% |
| other 95% | 382 | 2.68 | 1.33 | 959 | 61 / 61 / 92 | 15 | 0.21% |

Per run: 0.1 s to simulate, 1.7 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.64.

## G1_no_mark, R = 30

bundle without the hourly mark. 31 real devices, 0 system decoys, 40 runs, 8,058 records. A plain guess: 3.23%.

Pass bar for the top 1%: 16.13%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 0.91% [0.00, 3.54] | 3.39% [2.49, 4.48] | 2.92% [2.10, 3.72] | 2.97% [2.23, 3.77] |
| Observer of every link | undecided | 8.92% [0.00, 31.32] | 14.78% [14.78, 14.78] | 13.21% [5.19, 23.01] | 4.37% [2.79, 5.95] | 6.06% [4.60, 7.56] | 5.81% [4.41, 7.16] |
| Content server | undecided | 7.86% [1.29, 16.86] | 36.22% [24.70, 46.90] | 7.12% [4.27, 10.41] | 10.84% [9.82, 11.88] | 10.13% [9.41, 10.88] | 10.13% [9.37, 10.85] |
| First hop | pass | 0.00% [0.00, 0.00] | - | 0.91% [0.00, 3.38] | 3.39% [2.42, 4.43] | 2.92% [2.17, 3.74] | 2.97% [2.22, 3.75] |
| Credential processor | pass | 0.00% [0.00, 0.00] | - | 0.91% [0.00, 3.23] | 3.28% [2.40, 4.17] | 2.83% [2.13, 3.53] | 2.89% [2.24, 3.61] |
| Gatekeeper | pass | 1.33% [0.00, 4.92] | 12.50% [12.50, 12.50] | 1.58% [0.00, 4.24] | 3.21% [2.50, 3.98] | 2.90% [2.32, 3.50] | 2.93% [2.32, 3.55] |
| Combined | pass | 0.96% [0.13, 2.15] | 12.50% [12.50, 12.50] | 1.67% [0.57, 3.80] | 4.01% [3.26, 4.84] | 3.57% [2.96, 4.18] | 2.90% [2.26, 3.61] |
| Validator | undecided | 8.22% [0.00, 23.25] | 32.46% [19.32, 41.56] | 3.97% [0.78, 8.07] | 3.08% [2.30, 4.10] | 3.25% [2.35, 4.35] | 3.71% [2.60, 5.19] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1240 | 3.03 | 1.33 | 960 | 60 / 60 / 93 | 16 | 2.99% |
| top 1% | 9 | 27.99 | 1.32 | 955 | 63 / 60 / 103 | 21 | 14.32% |
| top 5% | 44 | 16.78 | 1.33 | 957 | 66 / 64 / 120 | 21 | 14.31% |
| other 95% | 1196 | 2.53 | 1.33 | 960 | 59 / 59 / 91 | 15 | 0.32% |

Per run: 0.2 s to simulate, 1.9 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.32.

## G1_no_mark, R = 100

bundle without the hourly mark. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 1.97% [0.51, 3.60] | 0.82% [0.52, 1.15] | 1.11% [0.73, 1.50] | 1.07% [0.72, 1.43] |
| Observer of every link | undecided | 2.04% [0.00, 7.42] | 7.41% [7.41, 7.41] | 3.17% [0.89, 5.97] | 1.08% [0.76, 1.44] | 1.62% [1.05, 2.28] | 1.43% [0.97, 2.04] |
| Content server | undecided | 3.44% [0.79, 6.79] | 24.18% [17.00, 33.33] | 4.24% [2.57, 6.15] | 3.40% [3.07, 3.73] | 3.62% [3.19, 4.09] | 3.62% [3.18, 4.11] |
| First hop | pass | 0.00% [0.00, 0.00] | - | 1.97% [0.51, 3.69] | 0.82% [0.50, 1.18] | 1.11% [0.73, 1.53] | 1.07% [0.70, 1.48] |
| Credential processor | pass | 0.09% [0.00, 0.32] | 6.49% [6.49, 6.49] | 1.97% [0.54, 3.72] | 0.77% [0.49, 1.07] | 1.08% [0.72, 1.50] | 1.06% [0.70, 1.44] |
| Gatekeeper | pass | 1.67% [0.00, 4.33] | 8.27% [7.79, 8.99] | 2.19% [0.85, 3.64] | 0.66% [0.46, 0.88] | 1.06% [0.67, 1.46] | 0.95% [0.64, 1.31] |
| Combined | pass | 0.72% [0.07, 1.58] | 7.38% [6.99, 8.99] | 2.23% [0.87, 3.68] | 1.01% [0.76, 1.31] | 1.33% [1.01, 1.69] | 1.04% [0.69, 1.41] |
| Validator | undecided | 6.31% [0.00, 15.89] | 9.66% [9.52, 9.81] | 2.80% [0.47, 5.97] | 1.14% [0.78, 1.53] | 1.57% [0.97, 2.38] | 1.17% [0.94, 1.44] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 64 / 61 / 98 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 100 / 78 / 270 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 74 / 65 / 157 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.41% |

Per run: 0.4 s to simulate, 5.0 s to score, 1.26 GB peak. Records not published: 0. Published after the end of the traffic: 50. Every-link observer, correlation with the true captures per bundle: 0.18.

## G1_no_mark, R = 300

bundle without the hourly mark. 308 real devices, 0 system decoys, 40 runs, 35,292 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 3.06% [0.00, 9.76] | 2.36% [2.36, 2.36] | 1.15% [0.00, 3.70] | 0.35% [0.23, 0.49] | 0.54% [0.21, 1.12] | 0.35% [0.21, 0.55] |
| Observer of every link | undecided | 3.06% [0.00, 9.50] | 2.36% [2.36, 2.36] | 1.31% [0.00, 3.89] | 0.32% [0.20, 0.45] | 0.55% [0.22, 1.14] | 0.40% [0.26, 0.59] |
| Content server | undecided | 1.45% [0.25, 3.28] | 11.34% [5.48, 16.31] | 1.54% [0.91, 2.25] | 1.14% [1.03, 1.24] | 1.23% [1.08, 1.41] | 1.23% [1.08, 1.41] |
| First hop | undecided | 3.06% [0.00, 9.67] | 2.36% [2.36, 2.36] | 1.15% [0.00, 3.65] | 0.34% [0.23, 0.47] | 0.53% [0.20, 1.09] | 0.35% [0.21, 0.55] |
| Credential processor | undecided | 3.07% [0.00, 9.78] | 2.35% [1.74, 2.36] | 1.15% [0.00, 3.83] | 0.33% [0.23, 0.44] | 0.52% [0.20, 1.11] | 0.35% [0.21, 0.54] |
| Gatekeeper | undecided | 0.24% [0.00, 0.74] | 2.15% [1.87, 2.28] | 0.24% [0.00, 0.50] | 0.27% [0.19, 0.37] | 0.27% [0.19, 0.35] | 0.28% [0.19, 0.38] |
| Combined | undecided | 2.51% [0.05, 7.40] | 2.33% [1.87, 2.36] | 1.07% [0.12, 3.05] | 0.40% [0.31, 0.49] | 0.56% [0.31, 0.98] | 0.34% [0.22, 0.50] |
| Validator | undecided | 0.00% [0.00, 0.00] | 2.44% [2.44, 2.44] | 0.60% [0.05, 1.36] | 0.42% [0.32, 0.53] | 0.46% [0.33, 0.64] | 0.43% [0.34, 0.51] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.87 | 1.33 | 960 | 63 / 61 / 97 | 18 | 5.07% |
| top 1% | 97 | 29.21 | 1.34 | 963 | 89 / 77 / 180 | 45 | 43.19% |
| top 5% | 456 | 16.87 | 1.33 | 962 | 72 / 66 / 141 | 28 | 20.99% |
| other 95% | 11864 | 2.33 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.26% |

Per run: 1.3 s to simulate, 16.6 s to score, 1.26 GB peak. Records not published: 30. Published after the end of the traffic: 15. Every-link observer, correlation with the true captures per bundle: 0.10.
