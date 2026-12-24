# G series tables

Seeds: model (dry run). dry run of G3

Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the F1 groups.

## G3_filler, R = 100

filler test, the locked design. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.14% [0.00, 7.59] | 4.52% [4.52, 4.52] | 2.94% [0.40, 6.09] | 0.89% [0.59, 1.21] | 1.41% [0.80, 2.18] | 1.14% [0.69, 1.64] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.40% [0.00, 1.34] | 0.77% [0.59, 0.96] | 0.67% [0.48, 0.91] | 0.79% [0.63, 0.96] |
| Passive observer with the classifier | undecided | 2.14% [0.00, 7.34] | 4.52% [4.52, 4.52] | 0.80% [0.00, 2.28] | 1.00% [0.72, 1.31] | 0.95% [0.64, 1.32] | 0.95% [0.69, 1.31] |
| Observer of every link with the classifier | undecided | 2.14% [0.00, 5.97] | 5.71% [4.56, 7.04] | 0.74% [0.00, 1.83] | 1.07% [0.82, 1.33] | 0.99% [0.74, 1.27] | 1.03% [0.80, 1.30] |
| First relay with the classifier | undecided | 2.82% [0.00, 7.88] | 5.17% [4.52, 7.87] | 1.67% [0.41, 3.30] | 0.93% [0.66, 1.19] | 1.12% [0.79, 1.53] | 1.02% [0.74, 1.39] |
| One node, every role, with the classifier | undecided | 2.40% [0.00, 7.27] | 5.19% [4.52, 8.03] | 2.06% [0.72, 3.65] | 0.94% [0.74, 1.14] | 1.22% [0.89, 1.59] | 1.13% [0.86, 1.45] |
| Validator with the classifier | undecided | 1.30% [0.00, 4.06] | 8.00% [8.00, 8.00] | 1.00% [0.21, 2.03] | 0.89% [0.61, 1.20] | 0.92% [0.66, 1.19] | 0.99% [0.73, 1.32] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.498, 0.502] | 0.502 [0.496, 0.509] |
| Observer of every link | 0.500 [0.498, 0.502] | 0.502 [0.493, 0.511] |
| First relay | 0.498 [0.491, 0.505] | 0.499 [0.492, 0.505] |
| Second relay | 0.500 [0.491, 0.509] | - |
| Validator | 0.502 [0.499, 0.504] | 0.500 [0.493, 0.507] |
| Content server, on arrival | 0.500 [0.497, 0.502] | - |
| One node, every role | 0.498 [0.491, 0.505] | 0.512 [0.508, 0.515] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 6.3 s to score, 0.86 GB peak. Records not published: 0. Published after the end of the traffic: 59.

## G3_filler, R = 300

filler test, the locked design. 308 real devices, 0 system decoys, 40 runs, 35,292 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 0.00% [0.00, 0.00] | - | 0.39% [0.00, 1.33] | 0.33% [0.20, 0.47] | 0.34% [0.18, 0.55] | 0.31% [0.20, 0.45] |
| Validator | undecided | 0.00% [0.00, 0.00] | 0.81% [0.81, 0.81] | 0.24% [0.00, 0.57] | 0.37% [0.27, 0.49] | 0.34% [0.25, 0.44] | 0.33% [0.27, 0.39] |
| Passive observer with the classifier | undecided | 0.00% [0.00, 0.00] | - | 0.33% [0.00, 0.98] | 0.35% [0.24, 0.48] | 0.34% [0.22, 0.52] | 0.33% [0.22, 0.46] |
| Observer of every link with the classifier | undecided | 0.00% [0.00, 0.00] | - | 0.04% [0.00, 0.13] | 0.31% [0.20, 0.45] | 0.25% [0.17, 0.35] | 0.25% [0.17, 0.35] |
| First relay with the classifier | undecided | 0.67% [0.00, 2.14] | 3.17% [3.17, 3.17] | 0.64% [0.00, 1.60] | 0.27% [0.18, 0.39] | 0.36% [0.17, 0.60] | 0.28% [0.18, 0.43] |
| One node, every role, with the classifier | undecided | 0.22% [0.00, 0.67] | 2.93% [2.93, 2.93] | 0.48% [0.03, 1.35] | 0.29% [0.19, 0.41] | 0.34% [0.19, 0.53] | 0.30% [0.20, 0.43] |
| Validator with the classifier | undecided | 0.36% [0.00, 1.23] | 1.69% [1.69, 1.69] | 0.26% [0.00, 0.62] | 0.29% [0.22, 0.37] | 0.28% [0.21, 0.38] | 0.33% [0.26, 0.42] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.499, 0.501] | 0.499 [0.496, 0.503] |
| Observer of every link | 0.500 [0.499, 0.501] | 0.500 [0.494, 0.506] |
| First relay | 0.502 [0.499, 0.505] | 0.497 [0.493, 0.502] |
| Second relay | 0.497 [0.492, 0.501] | - |
| Validator | 0.501 [0.499, 0.503] | 0.500 [0.496, 0.504] |
| Content server, on arrival | 0.499 [0.499, 0.500] | - |
| One node, every role | 0.502 [0.499, 0.505] | 0.505 [0.502, 0.508] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12320 | 2.87 | 1.33 | 960 | 88 / 86 / 122 | 18 | 5.07% |
| top 1% | 97 | 29.21 | 1.34 | 963 | 114 / 104 / 204 | 45 | 43.19% |
| top 5% | 456 | 16.87 | 1.33 | 962 | 98 / 92 / 169 | 28 | 20.99% |
| other 95% | 11864 | 2.33 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.26% |

Per run: 0.9 s to simulate, 22.0 s to score, 0.87 GB peak. Records not published: 30. Published after the end of the traffic: 49.

## G3_filler_no_mark, R = 100

filler test, without the hourly mark. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | - | 1.97% [0.48, 3.62] | 0.82% [0.52, 1.15] | 1.11% [0.75, 1.52] | 1.07% [0.71, 1.45] |
| Validator | undecided | 6.31% [0.00, 16.18] | 9.66% [9.52, 9.81] | 2.80% [0.46, 5.91] | 1.14% [0.77, 1.52] | 1.57% [0.96, 2.33] | 1.17% [0.92, 1.44] |
| Passive observer with the classifier | pass | 1.30% [0.00, 4.33] | 7.17% [6.42, 7.55] | 2.25% [0.73, 3.92] | 0.57% [0.38, 0.79] | 1.00% [0.63, 1.40] | 1.07% [0.71, 1.47] |
| Observer of every link with the classifier | undecided | 6.31% [0.00, 16.76] | 7.81% [7.41, 8.21] | 4.05% [1.30, 7.26] | 1.03% [0.72, 1.36] | 1.80% [1.20, 2.58] | 1.59% [1.14, 2.14] |
| First relay with the classifier | pass | 1.17% [0.00, 3.14] | 7.89% [6.95, 8.25] | 2.31% [0.93, 3.85] | 0.69% [0.45, 0.96] | 1.11% [0.74, 1.51] | 1.05% [0.70, 1.45] |
| One node, every role, with the classifier | undecided | 2.01% [0.00, 5.34] | 7.81% [7.56, 8.23] | 2.35% [0.99, 3.90] | 0.83% [0.62, 1.07] | 1.22% [0.86, 1.62] | 1.18% [0.86, 1.57] |
| Validator with the classifier | pass | 0.19% [0.00, 0.64] | 6.88% [6.88, 6.88] | 0.11% [0.00, 0.30] | 1.14% [0.86, 1.44] | 0.88% [0.68, 1.09] | 0.80% [0.68, 0.93] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.498, 0.502] | 0.502 [0.496, 0.509] |
| Observer of every link | 0.500 [0.498, 0.502] | 0.542 [0.532, 0.552] |
| First relay | 0.498 [0.491, 0.505] | 0.499 [0.492, 0.505] |
| Second relay | 0.497 [0.489, 0.506] | - |
| Validator | 0.502 [0.499, 0.504] | 0.500 [0.493, 0.507] |
| Content server, on arrival | 0.497 [0.493, 0.502] | - |
| One node, every role | 0.498 [0.492, 0.506] | 0.523 [0.519, 0.526] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 64 / 61 / 98 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 100 / 78 / 270 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 74 / 65 / 157 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 60 / 60 / 92 | 15 | 0.41% |

Per run: 0.3 s to simulate, 6.7 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 50.

## G3_plant_split, R = 100

filler test, planted mistake: filler fully recognizable by size. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 0.00% [0.00, 0.00] | - | 0.00% [0.00, 0.00] | 0.41% [0.26, 0.60] | 0.31% [0.20, 0.44] | 0.33% [0.24, 0.43] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.40% [0.00, 1.36] | 0.77% [0.60, 0.97] | 0.67% [0.47, 0.91] | 0.79% [0.63, 0.97] |
| Passive observer with the classifier | fail | 20.89% [7.08, 37.18] | 7.77% [5.95, 8.99] | 16.72% [12.62, 21.26] | 1.26% [0.75, 1.89] | 5.23% [4.08, 6.52] | 5.11% [4.36, 5.94] |
| Observer of every link with the classifier | fail | 20.89% [7.28, 37.83] | 7.77% [5.94, 8.96] | 16.72% [12.92, 21.30] | 1.26% [0.76, 1.85] | 5.23% [4.18, 6.50] | 5.11% [4.32, 5.96] |
| First relay with the classifier | fail | 27.67% [18.10, 38.74] | 8.37% [7.38, 9.04] | 17.03% [13.83, 20.89] | 1.35% [1.08, 1.68] | 5.37% [4.48, 6.44] | 5.45% [4.83, 6.10] |
| One node, every role, with the classifier | fail | 25.99% [15.93, 37.06] | 8.39% [7.49, 9.08] | 16.13% [12.62, 19.71] | 1.36% [1.07, 1.66] | 5.15% [4.20, 6.27] | 5.32% [4.68, 5.93] |
| Validator with the classifier | fail | 31.57% [20.85, 43.33] | 7.71% [6.57, 8.98] | 21.15% [15.93, 27.11] | 1.31% [0.63, 2.15] | 6.40% [5.17, 7.75] | 6.50% [5.82, 7.26] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.995 [0.995, 0.995] | 0.994 [0.993, 0.995] |
| Observer of every link | 0.995 [0.995, 0.995] | 0.994 [0.993, 0.995] |
| First relay | 1.000 [1.000, 1.000] | 0.679 [0.671, 0.686] |
| Second relay | 1.000 [1.000, 1.000] | - |
| Validator | 0.995 [0.995, 0.995] | 0.956 [0.952, 0.959] |
| Content server, on arrival | 0.995 [0.995, 0.995] | - |
| One node, every role | 1.000 [1.000, 1.000] | 0.672 [0.665, 0.679] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 4.5 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 59.

## G3_plant_size, R = 100

filler test, planted mistake: filler sizes from the lower 90% of the range. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.14% [0.00, 7.44] | 4.52% [4.52, 4.52] | 2.94% [0.52, 5.90] | 0.86% [0.54, 1.19] | 1.39% [0.78, 2.18] | 1.14% [0.73, 1.66] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.40% [0.00, 1.35] | 0.77% [0.59, 0.96] | 0.67% [0.48, 0.92] | 0.79% [0.63, 0.97] |
| Passive observer with the classifier | undecided | 12.26% [4.03, 22.30] | 8.14% [6.97, 9.07] | 9.56% [6.25, 12.85] | 1.35% [0.87, 1.93] | 3.46% [2.60, 4.48] | 4.04% [3.45, 4.59] |
| Observer of every link with the classifier | undecided | 9.19% [1.03, 19.70] | 8.72% [8.00, 9.59] | 9.10% [5.60, 12.54] | 1.38% [0.96, 1.86] | 3.36% [2.47, 4.25] | 3.39% [2.77, 3.96] |
| First relay with the classifier | undecided | 3.47% [0.63, 6.96] | 6.59% [4.80, 8.50] | 2.87% [1.49, 4.24] | 1.01% [0.84, 1.21] | 1.49% [1.16, 1.87] | 1.39% [1.14, 1.68] |
| One node, every role, with the classifier | undecided | 3.39% [0.61, 6.96] | 6.56% [4.80, 8.57] | 3.25% [1.72, 4.95] | 1.05% [0.86, 1.24] | 1.61% [1.20, 2.07] | 1.48% [1.21, 1.78] |
| Validator with the classifier | fail | 11.23% [4.86, 18.59] | 7.30% [5.71, 8.79] | 5.14% [2.77, 7.77] | 1.33% [0.86, 1.92] | 2.31% [1.74, 2.94] | 2.59% [2.00, 3.16] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.587 [0.585, 0.588] | 0.605 [0.596, 0.615] |
| Observer of every link | 0.587 [0.585, 0.588] | 0.598 [0.586, 0.609] |
| First relay | 0.638 [0.634, 0.641] | 0.530 [0.526, 0.533] |
| Second relay | 0.638 [0.635, 0.641] | - |
| Validator | 0.583 [0.581, 0.586] | 0.554 [0.547, 0.562] |
| Content server, on arrival | 0.585 [0.583, 0.586] | - |
| One node, every role | 0.638 [0.634, 0.641] | 0.526 [0.523, 0.529] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 6.1 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 59.

## G3_plant_order, R = 100

filler test, planted mistake: real packets first in every bundle. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.14% [0.00, 7.35] | 4.52% [4.52, 4.52] | 2.94% [0.49, 6.02] | 0.95% [0.64, 1.28] | 1.46% [0.86, 2.24] | 1.18% [0.75, 1.71] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.40% [0.00, 1.29] | 0.77% [0.59, 0.96] | 0.67% [0.49, 0.93] | 0.79% [0.63, 0.97] |
| Passive observer with the classifier | undecided | 2.14% [0.00, 7.17] | 4.52% [4.52, 4.52] | 1.86% [0.06, 3.90] | 1.04% [0.75, 1.33] | 1.25% [0.80, 1.81] | 1.12% [0.81, 1.52] |
| Observer of every link with the classifier | undecided | 3.44% [0.00, 9.34] | 5.20% [4.52, 7.04] | 1.14% [0.00, 2.77] | 1.05% [0.80, 1.33] | 1.08% [0.72, 1.52] | 1.08% [0.78, 1.47] |
| First relay with the classifier | undecided | 2.76% [0.00, 8.26] | 5.14% [4.52, 7.94] | 1.84% [0.59, 3.51] | 0.95% [0.68, 1.21] | 1.18% [0.82, 1.58] | 1.05% [0.74, 1.40] |
| One node, every role, with the classifier | undecided | 2.46% [0.00, 6.96] | 5.22% [4.52, 7.94] | 2.10% [0.74, 3.68] | 0.94% [0.75, 1.15] | 1.24% [0.92, 1.63] | 1.13% [0.86, 1.45] |
| Validator with the classifier | undecided | 1.30% [0.00, 3.89] | 8.00% [8.00, 8.00] | 1.00% [0.20, 2.05] | 0.89% [0.61, 1.17] | 0.92% [0.65, 1.20] | 0.99% [0.73, 1.31] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.895 [0.887, 0.905] | 0.502 [0.495, 0.508] |
| Observer of every link | 0.895 [0.887, 0.905] | 0.506 [0.497, 0.514] |
| First relay | 0.636 [0.631, 0.641] | 0.499 [0.492, 0.505] |
| Second relay | 0.500 [0.491, 0.508] | - |
| Validator | 0.502 [0.499, 0.504] | 0.500 [0.494, 0.507] |
| Content server, on arrival | 0.500 [0.497, 0.502] | - |
| One node, every role | 0.636 [0.631, 0.641] | 0.512 [0.508, 0.515] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 6.3 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 59.

## G3_plant_hold, R = 100

filler test, planted mistake: the first relay holds filler 10 s longer. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.14% [0.00, 7.14] | 4.52% [4.52, 4.52] | 2.94% [0.48, 6.03] | 0.95% [0.64, 1.27] | 1.46% [0.84, 2.23] | 1.18% [0.76, 1.71] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.40% [0.00, 1.34] | 0.77% [0.59, 0.97] | 0.67% [0.48, 0.92] | 0.79% [0.63, 0.97] |
| Passive observer with the classifier | undecided | 2.14% [0.00, 7.15] | 4.52% [4.52, 4.52] | 0.80% [0.00, 2.24] | 1.00% [0.73, 1.31] | 0.95% [0.64, 1.32] | 0.95% [0.69, 1.27] |
| Observer of every link with the classifier | undecided | 3.44% [0.00, 9.32] | 5.20% [4.52, 7.04] | 1.66% [0.31, 3.40] | 1.19% [0.93, 1.48] | 1.31% [0.97, 1.69] | 1.27% [0.98, 1.62] |
| First relay with the classifier | undecided | 2.60% [0.52, 5.36] | 6.38% [4.83, 8.95] | 3.11% [1.84, 4.49] | 1.02% [0.89, 1.17] | 1.56% [1.23, 1.97] | 1.48% [1.23, 1.76] |
| One node, every role, with the classifier | undecided | 3.01% [0.59, 6.45] | 6.70% [4.96, 8.98] | 3.24% [1.85, 4.95] | 1.02% [0.89, 1.17] | 1.59% [1.24, 2.01] | 1.51% [1.25, 1.80] |
| Validator with the classifier | undecided | 1.30% [0.00, 3.87] | 8.00% [8.00, 8.00] | 1.00% [0.20, 2.07] | 0.89% [0.60, 1.22] | 0.92% [0.66, 1.19] | 0.99% [0.73, 1.31] |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? | Does this bundle hold a real submission? |
|---|---|---|
| Outside observer | 0.500 [0.498, 0.502] | 0.502 [0.496, 0.509] |
| Observer of every link | 0.500 [0.498, 0.502] | 0.501 [0.492, 0.509] |
| First relay | 0.604 [0.598, 0.611] | 0.527 [0.522, 0.532] |
| Second relay | 0.520 [0.513, 0.529] | - |
| Validator | 0.502 [0.499, 0.504] | 0.500 [0.493, 0.507] |
| Content server, on arrival | 0.500 [0.497, 0.502] | - |
| One node, every role | 0.604 [0.598, 0.611] | 0.528 [0.525, 0.532] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 6.1 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 59.

## G3_known0, R = 100

0% of filler recognized. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.14% [0.00, 6.98] | 4.52% [4.52, 4.52] | 2.94% [0.50, 6.06] | 0.96% [0.66, 1.28] | 1.47% [0.85, 2.25] | 1.19% [0.78, 1.70] |
| Observer of every link | undecided | 2.14% [0.00, 7.87] | 4.52% [4.52, 4.52] | 2.63% [0.15, 5.55] | 0.94% [0.66, 1.22] | 1.37% [0.78, 2.11] | 1.19% [0.78, 1.66] |
| Content server | undecided | 2.00% [0.00, 6.03] | 5.57% [0.00, 8.00] | 1.83% [0.58, 3.52] | 0.96% [0.75, 1.16] | 1.18% [0.85, 1.58] | 1.18% [0.86, 1.56] |
| First hop | undecided | 2.14% [0.00, 7.10] | 4.52% [4.52, 4.52] | 2.88% [0.51, 5.96] | 0.90% [0.61, 1.21] | 1.41% [0.81, 2.20] | 1.15% [0.74, 1.69] |
| Credential processor | undecided | 3.30% [0.00, 9.61] | 5.48% [4.52, 7.84] | 1.67% [0.22, 3.47] | 0.75% [0.54, 0.98] | 0.99% [0.63, 1.46] | 0.98% [0.70, 1.36] |
| Gatekeeper | undecided | 4.18% [0.00, 11.28] | 5.85% [4.52, 7.76] | 1.74% [0.00, 3.89] | 0.81% [0.58, 1.07] | 1.05% [0.63, 1.56] | 1.08% [0.75, 1.54] |
| Combined | undecided | 3.31% [0.00, 9.16] | 5.54% [4.52, 7.82] | 1.65% [0.22, 3.41] | 0.77% [0.56, 0.97] | 0.99% [0.66, 1.44] | 0.99% [0.70, 1.37] |
| Validator | undecided | 0.00% [0.00, 0.00] | - | 0.40% [0.00, 1.31] | 0.77% [0.59, 0.97] | 0.67% [0.48, 0.92] | 0.79% [0.64, 0.97] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 2.8 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 59. Every-link observer, correlation with the true captures per bundle: 0.04.

## G3_known10, R = 100

10% of filler recognized. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | undecided | 4.18% [0.00, 11.35] | 5.85% [4.52, 7.76] | 3.62% [1.01, 7.11] | 0.93% [0.62, 1.26] | 1.62% [0.98, 2.40] | 1.37% [0.89, 1.95] |
| Observer of every link | undecided | 4.18% [0.00, 11.17] | 5.85% [4.52, 7.76] | 3.40% [0.90, 6.55] | 0.94% [0.67, 1.24] | 1.57% [0.93, 2.38] | 1.37% [0.92, 1.98] |
| Content server | undecided | 2.88% [0.08, 7.34] | 6.16% [5.03, 16.36] | 2.64% [1.13, 4.38] | 0.89% [0.69, 1.10] | 1.34% [0.97, 1.79] | 1.34% [0.97, 1.77] |
| First hop | undecided | 4.18% [0.00, 11.08] | 5.85% [4.52, 7.76] | 3.62% [1.11, 6.79] | 0.93% [0.60, 1.27] | 1.62% [1.00, 2.37] | 1.37% [0.90, 1.93] |
| Credential processor | undecided | 3.62% [0.00, 9.81] | 5.62% [4.52, 7.79] | 3.32% [1.26, 5.46] | 0.72% [0.53, 0.92] | 1.39% [0.87, 1.91] | 1.25% [0.87, 1.74] |
| Gatekeeper | undecided | 4.18% [0.00, 11.33] | 5.85% [4.52, 7.76] | 3.00% [0.76, 5.71] | 0.86% [0.59, 1.13] | 1.41% [0.89, 2.08] | 1.31% [0.91, 1.82] |
| Combined | undecided | 3.66% [0.00, 9.92] | 5.68% [4.52, 7.76] | 3.23% [1.30, 5.54] | 0.76% [0.58, 0.97] | 1.40% [0.91, 1.97] | 1.26% [0.87, 1.73] |
| Validator | undecided | 5.39% [0.64, 10.47] | 8.21% [6.45, 10.35] | 3.28% [1.40, 5.39] | 0.95% [0.68, 1.21] | 1.55% [1.06, 2.10] | 1.78% [1.33, 2.26] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 2.9 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 59. Every-link observer, correlation with the true captures per bundle: 0.18.

## G3_known50, R = 100

50% of filler recognized. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 23.31% [7.52, 40.06] | 8.33% [6.71, 9.18] | 14.47% [9.33, 20.09] | 0.79% [0.49, 1.16] | 4.30% [2.91, 5.93] | 4.32% [3.34, 5.31] |
| Observer of every link | fail | 29.53% [13.96, 45.56] | 8.60% [7.94, 9.10] | 16.92% [12.00, 21.96] | 0.64% [0.30, 1.03] | 4.82% [3.56, 6.19] | 5.63% [4.71, 6.48] |
| Content server | fail | 20.19% [7.84, 34.27] | 9.50% [6.55, 11.95] | 12.11% [7.87, 16.60] | 0.94% [0.69, 1.21] | 3.81% [2.69, 4.98] | 3.81% [2.71, 5.10] |
| First hop | fail | 23.31% [7.68, 40.17] | 8.33% [6.63, 9.20] | 14.45% [9.03, 19.85] | 0.79% [0.49, 1.14] | 4.30% [2.91, 5.78] | 4.32% [3.33, 5.28] |
| Credential processor | fail | 23.31% [8.68, 40.09] | 8.44% [7.05, 9.21] | 13.47% [8.87, 18.35] | 0.84% [0.56, 1.16] | 4.08% [2.84, 5.49] | 4.51% [3.58, 5.36] |
| Gatekeeper | fail | 24.05% [9.60, 39.99] | 8.35% [6.80, 9.15] | 13.84% [8.75, 19.21] | 0.82% [0.51, 1.17] | 4.16% [2.82, 5.58] | 4.30% [3.33, 5.27] |
| Combined | fail | 22.94% [9.46, 39.16] | 8.42% [7.01, 9.23] | 13.36% [8.82, 17.95] | 0.85% [0.59, 1.14] | 4.06% [2.85, 5.41] | 4.47% [3.57, 5.40] |
| Validator | fail | 52.92% [37.39, 67.53] | 9.19% [8.16, 10.56] | 27.28% [21.34, 33.89] | 1.85% [0.72, 3.07] | 8.38% [6.84, 9.95] | 7.78% [6.91, 8.70] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 2.8 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 59. Every-link observer, correlation with the true captures per bundle: 0.66.

## G3_known100, R = 100

100% of filler recognized. 103 real devices, 0 system decoys, 40 runs, 13,647 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 50.60% [37.62, 63.06] | 8.87% [7.85, 10.00] | 25.63% [20.60, 30.96] | 1.88% [0.93, 3.01] | 7.98% [6.65, 9.33] | 8.01% [7.29, 8.82] |
| Observer of every link | fail | 52.55% [40.30, 64.69] | 8.77% [7.80, 9.84] | 24.71% [19.56, 30.25] | 1.88% [0.89, 3.10] | 7.75% [6.49, 9.15] | 7.92% [7.17, 8.72] |
| Content server | fail | 46.33% [35.05, 57.15] | 9.28% [7.47, 10.98] | 24.32% [19.90, 29.05] | 1.78% [1.07, 2.66] | 7.57% [6.37, 8.80] | 7.57% [6.42, 8.80] |
| First hop | fail | 50.60% [36.85, 62.78] | 8.87% [7.89, 10.05] | 25.63% [20.59, 30.88] | 1.88% [0.91, 2.97] | 7.98% [6.74, 9.28] | 8.01% [7.27, 8.82] |
| Credential processor | fail | 49.92% [36.98, 61.73] | 8.88% [7.87, 10.05] | 25.46% [20.39, 30.67] | 1.75% [0.90, 2.77] | 7.84% [6.52, 9.23] | 7.93% [7.19, 8.75] |
| Gatekeeper | fail | 50.60% [37.70, 63.31] | 8.88% [7.89, 10.03] | 25.46% [20.41, 31.02] | 1.93% [0.95, 3.09] | 7.97% [6.64, 9.27] | 7.99% [7.22, 8.79] |
| Combined | fail | 49.66% [36.59, 61.58] | 8.88% [7.88, 10.10] | 25.34% [20.53, 30.68] | 1.79% [0.98, 2.73] | 7.83% [6.53, 9.19] | 7.94% [7.15, 8.73] |
| Validator | fail | 52.18% [35.98, 67.15] | 9.23% [8.30, 10.61] | 26.08% [19.56, 32.63] | 2.32% [1.23, 3.62] | 8.42% [6.91, 9.95] | 8.46% [7.80, 9.30] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 89 / 87 / 122 | 19 | 4.74% |
| top 1% | 37 | 33.24 | 1.33 | 962 | 125 / 102 / 293 | 56 | 39.55% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 98 / 90 / 184 | 29 | 17.27% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 85 / 86 / 117 | 15 | 0.41% |

Per run: 0.3 s to simulate, 1.9 s to score, 0.87 GB peak. Records not published: 0. Published after the end of the traffic: 59. Every-link observer, correlation with the true captures per bundle: 0.99.
