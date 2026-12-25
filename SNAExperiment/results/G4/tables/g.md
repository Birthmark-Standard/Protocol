# G series tables

Seeds: evaluation. G4 full run

Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the F1 groups.

## G4_bundle15, R = 100

60 packets every 15 minutes, marks and batches hourly. 103 real devices, 0 system decoys, 1000 runs, 311,819 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.73% [0.92, 2.67] | 6.73% [5.84, 7.84] | 1.36% [0.97, 1.81] | 1.02% [0.94, 1.10] | 1.09% [0.99, 1.21] | 1.06% [0.97, 1.15] |
| Observer of every link | pass | 1.60% [0.82, 2.47] | 6.48% [5.66, 7.44] | 1.38% [1.01, 1.81] | 1.01% [0.93, 1.09] | 1.10% [1.00, 1.20] | 1.06% [0.98, 1.15] |
| Content server | pass | 1.34% [0.86, 1.91] | 6.81% [5.91, 7.80] | 1.10% [0.86, 1.37] | 1.01% [0.95, 1.08] | 1.03% [0.97, 1.11] | 1.03% [0.97, 1.10] |
| First hop | pass | 1.67% [0.92, 2.54] | 6.72% [5.87, 7.78] | 1.34% [0.96, 1.78] | 1.02% [0.94, 1.10] | 1.09% [1.00, 1.20] | 1.06% [0.98, 1.15] |
| Credential processor | pass | 1.39% [0.72, 2.11] | 6.43% [5.54, 7.27] | 1.17% [0.87, 1.49] | 1.01% [0.94, 1.09] | 1.05% [0.97, 1.13] | 1.01% [0.94, 1.09] |
| Gatekeeper | pass | 1.71% [0.90, 2.62] | 7.14% [5.75, 8.87] | 1.29% [0.93, 1.72] | 1.01% [0.94, 1.09] | 1.08% [0.99, 1.18] | 1.05% [0.97, 1.14] |
| Combined | pass | 1.44% [0.81, 2.18] | 6.54% [5.70, 7.41] | 1.19% [0.90, 1.50] | 1.02% [0.95, 1.09] | 1.06% [0.98, 1.14] | 1.02% [0.95, 1.10] |
| Validator | pass | 1.26% [0.67, 1.95] | 8.04% [6.08, 10.11] | 0.97% [0.73, 1.25] | 0.95% [0.89, 1.02] | 0.96% [0.89, 1.03] | 0.99% [0.92, 1.06] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 2.66 | 1920 | 78 / 78 / 106 | 8 | 1.58% |
| top 1% | 743 | 29.23 | 2.66 | 1921 | 87 / 82 / 141 | 17 | 17.49% |
| top 5% | 4196 | 16.27 | 2.66 | 1920 | 81 / 79 / 109 | 11 | 6.88% |
| other 95% | 98804 | 2.45 | 2.66 | 1920 | 77 / 78 / 105 | 7 | 0.00% |

Per run: 1.0 s to simulate, 29.8 s to score, 2.82 GB peak. Records not published: 51. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.04.

## G4_bundle15, R = 300

60 packets every 15 minutes, marks and batches hourly. 308 real devices, 0 system decoys, 400 runs, 383,591 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.21% [0.00, 0.48] | 2.84% [0.76, 5.18] | 0.30% [0.16, 0.47] | 0.31% [0.27, 0.35] | 0.31% [0.27, 0.35] | 0.33% [0.27, 0.40] |
| Observer of every link | pass | 0.22% [0.00, 0.51] | 3.03% [1.40, 5.18] | 0.28% [0.14, 0.44] | 0.31% [0.27, 0.35] | 0.30% [0.26, 0.35] | 0.33% [0.27, 0.41] |
| Content server | pass | 0.37% [0.16, 0.64] | 2.46% [1.66, 3.98] | 0.35% [0.25, 0.47] | 0.31% [0.28, 0.33] | 0.32% [0.29, 0.35] | 0.32% [0.29, 0.35] |
| First hop | pass | 0.24% [0.04, 0.50] | 3.05% [1.31, 4.68] | 0.33% [0.19, 0.49] | 0.31% [0.28, 0.35] | 0.32% [0.28, 0.36] | 0.34% [0.28, 0.41] |
| Credential processor | pass | 0.32% [0.06, 0.70] | 2.08% [1.07, 3.95] | 0.30% [0.16, 0.47] | 0.31% [0.28, 0.34] | 0.31% [0.27, 0.35] | 0.31% [0.27, 0.36] |
| Gatekeeper | pass | 0.20% [0.02, 0.45] | 3.24% [0.76, 5.18] | 0.27% [0.14, 0.41] | 0.32% [0.29, 0.36] | 0.31% [0.27, 0.35] | 0.33% [0.28, 0.40] |
| Combined | pass | 0.30% [0.07, 0.62] | 2.47% [1.46, 4.22] | 0.31% [0.18, 0.46] | 0.31% [0.28, 0.35] | 0.31% [0.27, 0.36] | 0.32% [0.28, 0.36] |
| Validator | pass | 0.37% [0.12, 0.67] | 3.02% [1.91, 4.01] | 0.27% [0.16, 0.40] | 0.34% [0.31, 0.38] | 0.33% [0.29, 0.37] | 0.34% [0.30, 0.38] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.09 | 2.66 | 1920 | 78 / 78 / 106 | 8 | 1.73% |
| top 1% | 946 | 29.21 | 2.66 | 1921 | 87 / 83 / 150 | 17 | 18.51% |
| top 5% | 5366 | 16.25 | 2.66 | 1920 | 81 / 79 / 110 | 11 | 7.23% |
| other 95% | 117834 | 2.49 | 2.66 | 1920 | 77 / 77 / 106 | 8 | 0.01% |

Per run: 2.6 s to simulate, 101.0 s to score, 5.27 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.02.

## G4_bundle30, R = 100

60 packets every 30 minutes, marks and batches hourly. 103 real devices, 0 system decoys, 1000 runs, 311,013 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.79% [0.78, 3.02] | 8.23% [6.40, 10.66] | 1.12% [0.74, 1.57] | 0.96% [0.89, 1.03] | 1.00% [0.90, 1.09] | 0.95% [0.87, 1.05] |
| Observer of every link | pass | 1.55% [0.59, 2.72] | 8.51% [6.40, 11.59] | 1.14% [0.76, 1.58] | 0.97% [0.90, 1.05] | 1.01% [0.92, 1.11] | 0.97% [0.88, 1.05] |
| Content server | pass | 1.35% [0.72, 2.07] | 7.89% [6.33, 10.29] | 1.01% [0.76, 1.27] | 0.95% [0.90, 1.00] | 0.96% [0.90, 1.03] | 0.96% [0.90, 1.03] |
| First hop | pass | 1.78% [0.81, 2.95] | 8.16% [6.32, 10.70] | 1.12% [0.72, 1.57] | 0.97% [0.89, 1.04] | 1.00% [0.91, 1.11] | 0.96% [0.88, 1.05] |
| Credential processor | pass | 1.36% [0.63, 2.30] | 7.44% [6.41, 8.84] | 1.07% [0.74, 1.40] | 0.97% [0.91, 1.03] | 0.99% [0.91, 1.08] | 0.96% [0.89, 1.03] |
| Gatekeeper | pass | 1.72% [0.76, 2.90] | 7.76% [6.49, 9.22] | 1.20% [0.82, 1.63] | 0.95% [0.89, 1.02] | 1.01% [0.91, 1.11] | 0.99% [0.91, 1.08] |
| Combined | pass | 1.37% [0.64, 2.20] | 7.49% [6.39, 9.06] | 1.08% [0.77, 1.45] | 0.97% [0.90, 1.03] | 0.99% [0.92, 1.08] | 0.96% [0.90, 1.03] |
| Validator | pass | 0.82% [0.30, 1.48] | 6.76% [5.38, 8.05] | 1.09% [0.78, 1.42] | 0.95% [0.89, 1.02] | 0.98% [0.91, 1.06] | 0.95% [0.90, 0.99] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 1.33 | 960 | 88 / 86 / 120 | 18 | 3.62% |
| top 1% | 743 | 29.23 | 1.33 | 960 | 118 / 99 / 256 | 49 | 34.76% |
| top 5% | 4196 | 16.27 | 1.33 | 960 | 97 / 90 / 163 | 27 | 15.17% |
| other 95% | 98804 | 2.45 | 1.33 | 960 | 85 / 85 / 116 | 15 | 0.23% |

Per run: 0.8 s to simulate, 23.4 s to score, 0.92 GB peak. Records not published: 857. Published after the end of the traffic: 424. Every-link observer, correlation with the true captures per bundle: 0.04.

## G4_bundle30, R = 300

60 packets every 30 minutes, marks and batches hourly. 308 real devices, 0 system decoys, 400 runs, 383,230 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.09% [0.00, 0.30] | 2.58% [2.18, 7.12] | 0.36% [0.21, 0.52] | 0.31% [0.28, 0.36] | 0.32% [0.28, 0.37] | 0.33% [0.29, 0.37] |
| Observer of every link | pass | 0.09% [0.00, 0.30] | 2.60% [2.18, 7.12] | 0.30% [0.16, 0.47] | 0.31% [0.28, 0.35] | 0.31% [0.27, 0.35] | 0.32% [0.28, 0.36] |
| Content server | pass | 0.17% [0.06, 0.33] | 2.66% [1.98, 4.19] | 0.35% [0.25, 0.47] | 0.32% [0.29, 0.35] | 0.33% [0.30, 0.36] | 0.33% [0.30, 0.36] |
| First hop | pass | 0.12% [0.00, 0.34] | 2.18% [1.97, 5.57] | 0.34% [0.20, 0.50] | 0.30% [0.27, 0.33] | 0.31% [0.27, 0.35] | 0.32% [0.28, 0.36] |
| Credential processor | pass | 0.04% [0.00, 0.11] | 2.63% [1.83, 3.71] | 0.35% [0.22, 0.51] | 0.32% [0.29, 0.36] | 0.33% [0.29, 0.38] | 0.33% [0.29, 0.37] |
| Gatekeeper | pass | 0.06% [0.00, 0.21] | 2.76% [2.18, 7.12] | 0.36% [0.22, 0.53] | 0.31% [0.28, 0.35] | 0.32% [0.28, 0.36] | 0.32% [0.28, 0.36] |
| Combined | pass | 0.07% [0.01, 0.16] | 2.39% [1.96, 3.23] | 0.35% [0.23, 0.50] | 0.31% [0.28, 0.34] | 0.32% [0.29, 0.36] | 0.32% [0.29, 0.36] |
| Validator | pass | 0.28% [0.08, 0.51] | 2.60% [2.04, 3.18] | 0.32% [0.19, 0.46] | 0.33% [0.29, 0.36] | 0.32% [0.29, 0.36] | 0.33% [0.30, 0.35] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.09 | 1.33 | 960 | 88 / 86 / 121 | 18 | 4.12% |
| top 1% | 946 | 29.21 | 1.33 | 960 | 123 / 100 / 286 | 53 | 37.12% |
| top 5% | 5366 | 16.25 | 1.33 | 960 | 99 / 91 / 177 | 29 | 16.59% |
| other 95% | 117834 | 2.49 | 1.33 | 960 | 85 / 85 / 117 | 15 | 0.24% |

Per run: 2.0 s to simulate, 57.1 s to score, 2.82 GB peak. Records not published: 361. Published after the end of the traffic: 473. Every-link observer, correlation with the true captures per bundle: 0.03.

## G4_bundle60, R = 100

60 packets every 60 minutes, marks and batches hourly. 103 real devices, 0 system decoys, 1000 runs, 308,020 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.80% [0.18, 1.57] | 6.25% [4.68, 12.28] | 1.02% [0.68, 1.42] | 0.94% [0.87, 1.01] | 0.95% [0.87, 1.05] | 0.97% [0.90, 1.04] |
| Observer of every link | pass | 0.91% [0.27, 1.74] | 6.22% [4.85, 10.62] | 1.10% [0.74, 1.50] | 0.98% [0.90, 1.06] | 1.00% [0.92, 1.11] | 1.00% [0.93, 1.08] |
| Content server | pass | 0.95% [0.49, 1.51] | 6.75% [5.22, 8.57] | 0.98% [0.76, 1.23] | 0.97% [0.92, 1.03] | 0.97% [0.91, 1.03] | 0.97% [0.92, 1.04] |
| First hop | pass | 0.62% [0.12, 1.29] | 5.91% [4.66, 13.37] | 1.04% [0.73, 1.43] | 0.94% [0.86, 1.01] | 0.96% [0.87, 1.05] | 0.97% [0.90, 1.04] |
| Credential processor | pass | 0.91% [0.31, 1.63] | 5.59% [4.74, 7.63] | 0.88% [0.63, 1.17] | 0.98% [0.91, 1.06] | 0.96% [0.89, 1.04] | 0.98% [0.92, 1.05] |
| Gatekeeper | pass | 0.62% [0.14, 1.23] | 5.71% [4.59, 8.54] | 0.87% [0.62, 1.15] | 0.96% [0.89, 1.04] | 0.94% [0.87, 1.02] | 1.00% [0.93, 1.07] |
| Combined | pass | 0.76% [0.27, 1.34] | 5.43% [4.73, 7.08] | 0.88% [0.65, 1.13] | 0.98% [0.91, 1.06] | 0.96% [0.89, 1.04] | 0.98% [0.92, 1.05] |
| Validator | pass | 0.56% [0.20, 1.00] | 5.45% [4.86, 6.17] | 0.76% [0.56, 0.98] | 0.99% [0.92, 1.06] | 0.94% [0.87, 1.01] | 0.95% [0.91, 0.98] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 0.67 | 480 | 110 / 103 / 175 | 40 | 8.32% |
| top 1% | 743 | 29.23 | 0.67 | 481 | 215 / 196 / 407 | 145 | 75.44% |
| top 5% | 4196 | 16.27 | 0.67 | 480 | 144 / 120 / 322 | 74 | 34.67% |
| other 95% | 98804 | 2.45 | 0.67 | 480 | 100 / 100 / 142 | 31 | 0.91% |

Per run: 0.5 s to simulate, 10.3 s to score, 0.92 GB peak. Records not published: 3850. Published after the end of the traffic: 2061. Every-link observer, correlation with the true captures per bundle: 0.05.

## G4_bundle60, R = 300

60 packets every 60 minutes, marks and batches hourly. 308 real devices, 0 system decoys, 400 runs, 378,755 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.26% [0.00, 0.69] | 1.78% [1.64, 1.98] | 0.27% [0.13, 0.43] | 0.34% [0.30, 0.38] | 0.32% [0.28, 0.37] | 0.31% [0.28, 0.35] |
| Observer of every link | pass | 0.30% [0.00, 0.74] | 1.82% [1.64, 2.00] | 0.30% [0.15, 0.47] | 0.34% [0.31, 0.38] | 0.33% [0.29, 0.37] | 0.34% [0.30, 0.38] |
| Content server | pass | 0.36% [0.13, 0.67] | 2.94% [1.81, 4.78] | 0.28% [0.18, 0.39] | 0.31% [0.28, 0.33] | 0.30% [0.28, 0.33] | 0.30% [0.28, 0.33] |
| First hop | pass | 0.28% [0.00, 0.69] | 1.80% [1.64, 1.99] | 0.32% [0.17, 0.49] | 0.34% [0.31, 0.38] | 0.34% [0.30, 0.38] | 0.33% [0.29, 0.37] |
| Credential processor | pass | 0.23% [0.00, 0.60] | 1.77% [1.29, 2.00] | 0.25% [0.14, 0.39] | 0.32% [0.29, 0.35] | 0.30% [0.27, 0.34] | 0.31% [0.28, 0.34] |
| Gatekeeper | pass | 0.26% [0.00, 0.68] | 1.78% [1.64, 1.98] | 0.27% [0.14, 0.43] | 0.32% [0.29, 0.35] | 0.31% [0.27, 0.35] | 0.32% [0.29, 0.36] |
| Combined | pass | 0.25% [0.02, 0.61] | 1.77% [1.40, 1.99] | 0.26% [0.15, 0.39] | 0.32% [0.29, 0.35] | 0.31% [0.28, 0.34] | 0.32% [0.29, 0.35] |
| Validator | pass | 0.55% [0.20, 0.97] | 1.64% [1.54, 1.79] | 0.37% [0.25, 0.52] | 0.34% [0.31, 0.38] | 0.35% [0.31, 0.39] | 0.33% [0.31, 0.35] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.09 | 0.67 | 480 | 110 / 103 / 178 | 40 | 8.39% |
| top 1% | 946 | 29.21 | 0.67 | 480 | 214 / 192 / 407 | 143 | 72.97% |
| top 5% | 5366 | 16.25 | 0.67 | 480 | 144 / 119 / 326 | 74 | 33.90% |
| other 95% | 117834 | 2.49 | 0.67 | 480 | 101 / 100 / 142 | 31 | 0.84% |

Per run: 1.3 s to simulate, 27.8 s to score, 2.81 GB peak. Records not published: 4836. Published after the end of the traffic: 2651. Every-link observer, correlation with the true captures per bundle: 0.04.

## G4_all15, R = 100

60 packets every 15 minutes, marks and batches every 15 minutes. 103 real devices, 0 system decoys, 1000 runs, 311,819 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.56% [0.50, 3.00] | 8.91% [5.71, 12.32] | 1.09% [0.67, 1.56] | 1.03% [0.94, 1.12] | 1.04% [0.94, 1.17] | 1.02% [0.93, 1.12] |
| Observer of every link | pass | 1.56% [0.48, 3.02] | 8.91% [5.68, 12.66] | 1.10% [0.71, 1.60] | 1.04% [0.96, 1.12] | 1.05% [0.94, 1.17] | 1.01% [0.92, 1.12] |
| Content server | pass | 0.91% [0.65, 1.23] | 6.91% [5.79, 8.34] | 0.92% [0.80, 1.06] | 0.99% [0.95, 1.03] | 0.97% [0.93, 1.02] | 0.97% [0.93, 1.02] |
| First hop | pass | 1.56% [0.46, 2.91] | 8.91% [5.73, 12.49] | 1.09% [0.67, 1.56] | 1.04% [0.96, 1.12] | 1.05% [0.94, 1.17] | 1.02% [0.93, 1.12] |
| Credential processor | pass | 1.16% [0.44, 2.12] | 8.18% [5.60, 11.99] | 1.06% [0.76, 1.40] | 1.03% [0.95, 1.11] | 1.03% [0.94, 1.13] | 1.02% [0.94, 1.10] |
| Gatekeeper | pass | 1.26% [0.63, 2.03] | 8.39% [6.62, 11.02] | 1.02% [0.76, 1.31] | 1.01% [0.94, 1.09] | 1.01% [0.94, 1.10] | 0.99% [0.92, 1.06] |
| Combined | pass | 1.15% [0.49, 1.99] | 8.18% [5.84, 11.83] | 1.03% [0.76, 1.32] | 1.02% [0.95, 1.10] | 1.02% [0.94, 1.10] | 1.01% [0.93, 1.09] |
| Validator | pass | 1.11% [0.72, 1.54] | 8.42% [6.97, 10.05] | 0.97% [0.80, 1.17] | 0.94% [0.89, 0.99] | 0.94% [0.89, 1.00] | 0.97% [0.93, 1.01] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 2.66 | 1920 | 49 / 48 / 64 | 8 | 1.58% |
| top 1% | 743 | 29.23 | 2.66 | 1921 | 58 / 51 / 116 | 17 | 17.49% |
| top 5% | 4196 | 16.27 | 2.66 | 1920 | 51 / 49 / 67 | 11 | 6.88% |
| other 95% | 98804 | 2.45 | 2.66 | 1920 | 48 / 48 / 63 | 7 | 0.00% |

Per run: 0.9 s to simulate, 18.7 s to score, 2.82 GB peak. Records not published: 51. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.06.

## G4_all15, R = 300

60 packets every 15 minutes, marks and batches every 15 minutes. 308 real devices, 0 system decoys, 400 runs, 383,591 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.22% [0.00, 0.55] | 2.65% [1.22, 4.05] | 0.30% [0.14, 0.51] | 0.34% [0.31, 0.38] | 0.33% [0.29, 0.39] | 0.33% [0.29, 0.37] |
| Observer of every link | pass | 0.22% [0.00, 0.56] | 2.65% [1.22, 4.05] | 0.32% [0.15, 0.53] | 0.34% [0.30, 0.38] | 0.33% [0.29, 0.38] | 0.34% [0.29, 0.38] |
| Content server | pass | 0.30% [0.18, 0.46] | 2.13% [1.62, 2.63] | 0.33% [0.26, 0.40] | 0.32% [0.30, 0.35] | 0.32% [0.30, 0.35] | 0.32% [0.30, 0.35] |
| First hop | pass | 0.20% [0.00, 0.53] | 3.07% [1.03, 4.05] | 0.31% [0.15, 0.50] | 0.34% [0.31, 0.38] | 0.33% [0.29, 0.38] | 0.33% [0.29, 0.37] |
| Credential processor | pass | 0.15% [0.00, 0.48] | 3.01% [1.22, 3.76] | 0.27% [0.13, 0.44] | 0.33% [0.29, 0.36] | 0.31% [0.28, 0.36] | 0.30% [0.26, 0.33] |
| Gatekeeper | pass | 0.19% [0.01, 0.52] | 2.79% [1.21, 3.62] | 0.24% [0.13, 0.38] | 0.34% [0.30, 0.37] | 0.31% [0.28, 0.35] | 0.31% [0.28, 0.34] |
| Combined | pass | 0.18% [0.03, 0.47] | 2.97% [1.33, 3.72] | 0.28% [0.16, 0.43] | 0.33% [0.30, 0.36] | 0.32% [0.28, 0.36] | 0.30% [0.27, 0.34] |
| Validator | pass | 0.19% [0.08, 0.32] | 2.41% [1.84, 3.02] | 0.26% [0.19, 0.33] | 0.34% [0.31, 0.36] | 0.32% [0.30, 0.34] | 0.32% [0.30, 0.34] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.09 | 2.66 | 1920 | 49 / 48 / 64 | 8 | 1.73% |
| top 1% | 946 | 29.21 | 2.66 | 1921 | 57 / 51 / 114 | 17 | 18.51% |
| top 5% | 5366 | 16.25 | 2.66 | 1920 | 51 / 49 / 68 | 11 | 7.23% |
| other 95% | 117834 | 2.49 | 2.66 | 1920 | 48 / 48 / 64 | 8 | 0.01% |

Per run: 2.6 s to simulate, 53.5 s to score, 5.27 GB peak. Records not published: 0. Published after the end of the traffic: 0. Every-link observer, correlation with the true captures per bundle: 0.03.

## G4_all30, R = 100

60 packets every 30 minutes, marks and batches every 30 minutes. 103 real devices, 0 system decoys, 1000 runs, 311,013 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.65% [0.15, 1.24] | 8.90% [6.28, 15.65] | 0.97% [0.67, 1.30] | 1.05% [0.96, 1.15] | 1.03% [0.94, 1.14] | 1.03% [0.95, 1.11] |
| Observer of every link | pass | 0.43% [0.07, 0.89] | 12.67% [9.38, 20.23] | 0.85% [0.57, 1.15] | 1.01% [0.93, 1.09] | 0.97% [0.89, 1.06] | 0.97% [0.90, 1.05] |
| Content server | pass | 0.80% [0.50, 1.15] | 7.13% [5.72, 8.91] | 0.96% [0.79, 1.14] | 1.02% [0.96, 1.08] | 1.00% [0.95, 1.06] | 1.00% [0.95, 1.06] |
| First hop | pass | 0.65% [0.17, 1.26] | 8.92% [6.12, 15.47] | 0.98% [0.68, 1.28] | 1.05% [0.96, 1.15] | 1.03% [0.95, 1.13] | 1.03% [0.95, 1.12] |
| Credential processor | pass | 0.65% [0.23, 1.16] | 8.90% [5.82, 13.41] | 1.05% [0.78, 1.33] | 1.01% [0.92, 1.10] | 1.02% [0.94, 1.11] | 1.03% [0.96, 1.11] |
| Gatekeeper | pass | 0.91% [0.35, 1.58] | 8.97% [6.77, 12.35] | 1.06% [0.77, 1.36] | 1.01% [0.93, 1.10] | 1.02% [0.94, 1.11] | 1.03% [0.95, 1.11] |
| Combined | pass | 0.69% [0.30, 1.17] | 8.92% [6.07, 12.87] | 1.05% [0.80, 1.31] | 1.01% [0.93, 1.09] | 1.02% [0.94, 1.10] | 1.03% [0.96, 1.11] |
| Validator | pass | 0.81% [0.43, 1.26] | 7.39% [6.25, 8.54] | 1.12% [0.90, 1.35] | 0.98% [0.92, 1.04] | 1.01% [0.95, 1.08] | 1.00% [0.95, 1.04] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 1.33 | 960 | 73 / 71 / 94 | 18 | 3.62% |
| top 1% | 743 | 29.23 | 1.33 | 960 | 103 / 79 / 238 | 49 | 34.76% |
| top 5% | 4196 | 16.27 | 1.33 | 960 | 82 / 73 / 146 | 27 | 15.17% |
| other 95% | 98804 | 2.45 | 1.33 | 960 | 70 / 70 / 91 | 15 | 0.23% |

Per run: 0.8 s to simulate, 17.5 s to score, 0.92 GB peak. Records not published: 857. Published after the end of the traffic: 293. Every-link observer, correlation with the true captures per bundle: 0.06.

## G4_all30, R = 300

60 packets every 30 minutes, marks and batches every 30 minutes. 308 real devices, 0 system decoys, 400 runs, 383,230 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.22% [0.00, 0.56] | 2.31% [0.62, 4.79] | 0.28% [0.13, 0.47] | 0.31% [0.28, 0.35] | 0.31% [0.26, 0.35] | 0.30% [0.26, 0.33] |
| Observer of every link | pass | 0.18% [0.00, 0.50] | 3.80% [3.42, 4.79] | 0.28% [0.13, 0.45] | 0.34% [0.30, 0.37] | 0.32% [0.28, 0.37] | 0.30% [0.27, 0.34] |
| Content server | pass | 0.31% [0.14, 0.57] | 2.40% [1.60, 3.12] | 0.33% [0.23, 0.46] | 0.32% [0.30, 0.34] | 0.32% [0.29, 0.36] | 0.32% [0.29, 0.36] |
| First hop | pass | 0.22% [0.00, 0.55] | 2.31% [0.62, 4.79] | 0.30% [0.15, 0.48] | 0.31% [0.28, 0.34] | 0.31% [0.27, 0.35] | 0.29% [0.26, 0.33] |
| Credential processor | pass | 0.20% [0.01, 0.53] | 2.77% [0.72, 4.65] | 0.38% [0.19, 0.60] | 0.32% [0.29, 0.36] | 0.34% [0.29, 0.39] | 0.31% [0.28, 0.35] |
| Gatekeeper | pass | 0.20% [0.00, 0.53] | 3.29% [1.57, 4.79] | 0.32% [0.18, 0.51] | 0.33% [0.29, 0.37] | 0.33% [0.29, 0.37] | 0.31% [0.28, 0.35] |
| Combined | pass | 0.22% [0.03, 0.56] | 2.83% [0.80, 4.64] | 0.34% [0.19, 0.52] | 0.32% [0.29, 0.35] | 0.33% [0.29, 0.37] | 0.31% [0.28, 0.34] |
| Validator | pass | 0.18% [0.02, 0.40] | 2.56% [1.97, 3.28] | 0.24% [0.15, 0.34] | 0.34% [0.31, 0.36] | 0.31% [0.29, 0.34] | 0.31% [0.29, 0.34] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.09 | 1.33 | 960 | 73 / 71 / 94 | 18 | 4.12% |
| top 1% | 946 | 29.21 | 1.33 | 960 | 108 / 81 / 273 | 53 | 37.12% |
| top 5% | 5366 | 16.25 | 1.33 | 960 | 84 / 74 / 162 | 29 | 16.59% |
| other 95% | 117834 | 2.49 | 1.33 | 960 | 70 / 70 / 91 | 15 | 0.24% |

Per run: 2.0 s to simulate, 39.2 s to score, 2.82 GB peak. Records not published: 361. Published after the end of the traffic: 261. Every-link observer, correlation with the true captures per bundle: 0.04.

## G4_all15_p30, R = 100

30 packets every 15 minutes, marks and batches every 15 minutes. 103 real devices, 0 system decoys, 1000 runs, 311,026 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.86% [0.11, 2.03] | 8.60% [5.49, 15.47] | 0.69% [0.38, 1.11] | 1.00% [0.92, 1.08] | 0.93% [0.84, 1.04] | 0.91% [0.84, 0.99] |
| Observer of every link | pass | 1.00% [0.20, 2.25] | 7.79% [5.18, 12.72] | 0.82% [0.48, 1.25] | 1.00% [0.93, 1.07] | 0.96% [0.87, 1.06] | 0.93% [0.85, 1.01] |
| Content server | pass | 0.87% [0.63, 1.16] | 6.95% [6.06, 8.06] | 0.87% [0.75, 0.99] | 1.01% [0.97, 1.06] | 0.98% [0.94, 1.02] | 0.98% [0.94, 1.02] |
| First hop | pass | 0.87% [0.11, 2.05] | 8.59% [5.29, 15.38] | 0.70% [0.41, 1.08] | 1.01% [0.93, 1.09] | 0.94% [0.85, 1.04] | 0.92% [0.85, 1.00] |
| Credential processor | pass | 0.73% [0.25, 1.31] | 7.73% [5.51, 12.48] | 0.80% [0.58, 1.07] | 0.99% [0.92, 1.06] | 0.94% [0.87, 1.02] | 0.93% [0.87, 1.01] |
| Gatekeeper | pass | 0.84% [0.39, 1.42] | 8.15% [6.11, 11.65] | 0.80% [0.59, 1.03] | 0.98% [0.91, 1.04] | 0.94% [0.87, 1.00] | 0.92% [0.86, 0.98] |
| Combined | pass | 0.76% [0.34, 1.27] | 7.80% [5.72, 12.05] | 0.82% [0.61, 1.03] | 0.99% [0.93, 1.05] | 0.95% [0.89, 1.02] | 0.94% [0.87, 1.01] |
| Validator | pass | 1.00% [0.65, 1.40] | 6.87% [6.11, 7.68] | 0.95% [0.79, 1.13] | 0.96% [0.91, 1.01] | 0.96% [0.91, 1.02] | 0.96% [0.92, 1.00] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 1.33 | 960 | 51 / 49 / 67 | 10 | 4.99% |
| top 1% | 743 | 29.23 | 1.33 | 961 | 83 / 57 / 227 | 43 | 41.11% |
| top 5% | 4196 | 16.27 | 1.33 | 960 | 61 / 52 / 129 | 20 | 19.76% |
| other 95% | 98804 | 2.45 | 1.33 | 960 | 48 / 48 / 64 | 8 | 0.66% |

Per run: 0.8 s to simulate, 24.1 s to score, 0.92 GB peak. Records not published: 844. Published after the end of the traffic: 165. Every-link observer, correlation with the true captures per bundle: 0.07.

## G4_all15_p30, R = 300

30 packets every 15 minutes, marks and batches every 15 minutes. 308 real devices, 0 system decoys, 400 runs, 383,259 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.14% [0.00, 0.43] | 3.56% [3.44, 8.89] | 0.29% [0.14, 0.47] | 0.32% [0.29, 0.36] | 0.31% [0.27, 0.36] | 0.31% [0.27, 0.35] |
| Observer of every link | pass | 0.14% [0.00, 0.44] | 3.56% [3.44, 8.89] | 0.31% [0.16, 0.50] | 0.33% [0.29, 0.37] | 0.33% [0.28, 0.37] | 0.31% [0.28, 0.35] |
| Content server | pass | 0.35% [0.24, 0.48] | 2.44% [2.04, 2.85] | 0.31% [0.24, 0.40] | 0.32% [0.30, 0.34] | 0.32% [0.29, 0.34] | 0.32% [0.30, 0.34] |
| First hop | pass | 0.14% [0.00, 0.43] | 3.56% [3.44, 8.89] | 0.31% [0.17, 0.49] | 0.32% [0.29, 0.36] | 0.32% [0.28, 0.36] | 0.31% [0.28, 0.35] |
| Credential processor | pass | 0.16% [0.00, 0.47] | 3.35% [1.59, 8.45] | 0.25% [0.12, 0.41] | 0.32% [0.29, 0.36] | 0.31% [0.27, 0.35] | 0.30% [0.27, 0.33] |
| Gatekeeper | pass | 0.19% [0.01, 0.55] | 3.00% [1.92, 5.51] | 0.26% [0.13, 0.43] | 0.33% [0.30, 0.37] | 0.32% [0.28, 0.36] | 0.31% [0.28, 0.35] |
| Combined | pass | 0.21% [0.04, 0.53] | 3.48% [2.24, 4.63] | 0.28% [0.15, 0.44] | 0.33% [0.30, 0.36] | 0.31% [0.28, 0.35] | 0.31% [0.27, 0.34] |
| Validator | pass | 0.23% [0.10, 0.38] | 2.45% [2.01, 2.88] | 0.37% [0.28, 0.46] | 0.31% [0.28, 0.33] | 0.32% [0.30, 0.35] | 0.32% [0.30, 0.33] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.09 | 1.33 | 960 | 52 / 49 / 67 | 11 | 5.56% |
| top 1% | 946 | 29.21 | 1.33 | 960 | 88 / 59 / 253 | 47 | 43.82% |
| top 5% | 5366 | 16.25 | 1.33 | 960 | 63 / 52 / 143 | 22 | 21.30% |
| other 95% | 117834 | 2.49 | 1.33 | 960 | 48 / 48 / 64 | 8 | 0.65% |

Per run: 2.0 s to simulate, 63.2 s to score, 2.82 GB peak. Records not published: 332. Published after the end of the traffic: 183. Every-link observer, correlation with the true captures per bundle: 0.03.

## G4_bundle60_p120, R = 100

120 packets every 60 minutes, marks and batches hourly. 103 real devices, 0 system decoys, 1000 runs, 310,993 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.68% [0.20, 1.35] | 8.54% [5.71, 14.78] | 0.90% [0.63, 1.19] | 0.96% [0.89, 1.04] | 0.95% [0.87, 1.04] | 0.98% [0.91, 1.06] |
| Observer of every link | pass | 0.70% [0.21, 1.34] | 7.98% [5.76, 12.72] | 0.90% [0.62, 1.20] | 0.99% [0.91, 1.07] | 0.97% [0.88, 1.05] | 1.00% [0.93, 1.08] |
| Content server | pass | 0.86% [0.45, 1.40] | 7.58% [5.78, 10.03] | 0.95% [0.75, 1.16] | 0.96% [0.91, 1.01] | 0.96% [0.90, 1.02] | 0.96% [0.90, 1.02] |
| First hop | pass | 0.49% [0.13, 0.95] | 7.94% [5.36, 12.76] | 0.87% [0.60, 1.14] | 0.97% [0.89, 1.04] | 0.95% [0.87, 1.02] | 0.98% [0.91, 1.05] |
| Credential processor | pass | 0.72% [0.26, 1.30] | 8.53% [6.16, 12.23] | 0.85% [0.60, 1.14] | 1.00% [0.93, 1.08] | 0.97% [0.90, 1.05] | 1.00% [0.93, 1.07] |
| Gatekeeper | pass | 0.52% [0.12, 1.02] | 8.43% [5.65, 13.77] | 0.82% [0.58, 1.09] | 0.99% [0.91, 1.07] | 0.95% [0.88, 1.03] | 0.97% [0.90, 1.04] |
| Combined | pass | 0.60% [0.23, 1.06] | 8.31% [5.87, 11.80] | 0.82% [0.60, 1.06] | 1.00% [0.94, 1.07] | 0.96% [0.89, 1.03] | 0.99% [0.92, 1.06] |
| Validator | pass | 0.76% [0.27, 1.38] | 7.99% [6.35, 9.74] | 0.89% [0.64, 1.16] | 1.01% [0.94, 1.09] | 0.98% [0.91, 1.06] | 0.96% [0.92, 1.01] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 1.33 | 960 | 102 / 101 / 145 | 32 | 2.32% |
| top 1% | 743 | 29.23 | 1.33 | 961 | 131 / 114 / 272 | 61 | 27.12% |
| top 5% | 4196 | 16.27 | 1.33 | 960 | 111 / 105 / 178 | 41 | 10.11% |
| other 95% | 98804 | 2.45 | 1.33 | 960 | 100 / 100 / 141 | 30 | 0.03% |

Per run: 0.8 s to simulate, 13.2 s to score, 0.92 GB peak. Records not published: 877. Published after the end of the traffic: 403. Every-link observer, correlation with the true captures per bundle: 0.04.

## G4_bundle60_p120, R = 300

120 packets every 60 minutes, marks and batches hourly. 308 real devices, 0 system decoys, 400 runs, 383,190 records. A plain guess: 0.32%.

Pass bar for the top 1%: 1.62%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 0.08% [0.00, 0.20] | 3.18% [1.91, 5.34] | 0.27% [0.14, 0.42] | 0.31% [0.28, 0.34] | 0.30% [0.26, 0.34] | 0.29% [0.26, 0.33] |
| Observer of every link | pass | 0.04% [0.00, 0.14] | 5.34% [5.34, 5.34] | 0.17% [0.08, 0.30] | 0.33% [0.29, 0.36] | 0.29% [0.26, 0.33] | 0.29% [0.26, 0.32] |
| Content server | pass | 0.23% [0.07, 0.46] | 3.06% [1.85, 5.32] | 0.27% [0.18, 0.39] | 0.31% [0.29, 0.34] | 0.30% [0.27, 0.33] | 0.30% [0.27, 0.33] |
| First hop | pass | 0.07% [0.00, 0.17] | 3.55% [1.93, 5.34] | 0.25% [0.14, 0.38] | 0.32% [0.29, 0.35] | 0.30% [0.27, 0.34] | 0.29% [0.26, 0.32] |
| Credential processor | pass | 0.13% [0.00, 0.34] | 3.00% [1.90, 5.34] | 0.25% [0.14, 0.40] | 0.32% [0.29, 0.35] | 0.31% [0.27, 0.35] | 0.29% [0.26, 0.33] |
| Gatekeeper | pass | 0.06% [0.00, 0.16] | 3.54% [1.87, 5.34] | 0.25% [0.14, 0.39] | 0.32% [0.29, 0.35] | 0.30% [0.27, 0.34] | 0.29% [0.26, 0.32] |
| Combined | pass | 0.14% [0.01, 0.33] | 3.14% [1.93, 5.34] | 0.24% [0.14, 0.35] | 0.33% [0.30, 0.36] | 0.31% [0.28, 0.34] | 0.29% [0.26, 0.33] |
| Validator | pass | 0.62% [0.21, 1.12] | 2.42% [1.92, 2.97] | 0.33% [0.19, 0.50] | 0.35% [0.32, 0.39] | 0.35% [0.31, 0.39] | 0.33% [0.31, 0.35] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 123200 | 3.09 | 1.33 | 960 | 103 / 101 / 146 | 33 | 2.76% |
| top 1% | 946 | 29.21 | 1.33 | 960 | 136 / 116 / 293 | 65 | 29.89% |
| top 5% | 5366 | 16.25 | 1.33 | 960 | 112 / 105 / 186 | 42 | 11.47% |
| other 95% | 117834 | 2.49 | 1.33 | 960 | 100 / 100 / 141 | 30 | 0.04% |

Per run: 2.1 s to simulate, 31.6 s to score, 2.81 GB peak. Records not published: 401. Published after the end of the traffic: 605. Every-link observer, correlation with the true captures per bundle: 0.03.

## G4_p30, R = 100

30 packets every 30 minutes, marks and batches hourly. 103 real devices, 0 system decoys, 400 runs, 121,234 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.81% [0.40, 3.52] | 5.48% [4.33, 7.01] | 1.30% [0.74, 1.90] | 0.93% [0.83, 1.04] | 1.01% [0.88, 1.17] | 1.01% [0.89, 1.14] |
| Observer of every link | pass | 1.54% [0.33, 3.14] | 5.50% [4.32, 7.24] | 1.23% [0.69, 1.85] | 0.94% [0.83, 1.05] | 1.00% [0.87, 1.14] | 1.01% [0.89, 1.13] |
| Validator | pass | 0.87% [0.24, 1.67] | 4.78% [4.38, 5.32] | 0.87% [0.55, 1.26] | 1.00% [0.89, 1.10] | 0.97% [0.87, 1.08] | 0.97% [0.91, 1.02] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 0.67 | 480 | 96 / 88 / 164 | 26 | 11.21% |
| top 1% | 301 | 29.34 | 0.67 | 480 | 203 / 180 / 391 | 132 | 83.93% |
| top 5% | 1663 | 16.33 | 0.67 | 480 | 131 / 104 / 314 | 62 | 44.11% |
| other 95% | 39537 | 2.42 | 0.67 | 480 | 86 / 85 / 118 | 16 | 1.93% |

Per run: 0.5 s to simulate, 11.1 s to score, 0.91 GB peak. Records not published: 1561. Published after the end of the traffic: 657. Every-link observer, correlation with the true captures per bundle: 0.05.

## G4_p90, R = 100

90 packets every 30 minutes, marks and batches hourly. 103 real devices, 0 system decoys, 400 runs, 122,689 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.90% [0.29, 4.22] | 8.11% [6.11, 11.29] | 1.07% [0.46, 1.88] | 1.04% [0.92, 1.16] | 1.05% [0.89, 1.24] | 1.00% [0.89, 1.14] |
| Observer of every link | pass | 1.02% [0.00, 2.28] | 6.97% [6.11, 8.90] | 0.87% [0.43, 1.41] | 0.99% [0.88, 1.12] | 0.97% [0.85, 1.09] | 0.94% [0.83, 1.05] |
| Validator | pass | 0.66% [0.19, 1.29] | 7.68% [6.53, 9.00] | 0.94% [0.60, 1.34] | 0.87% [0.79, 0.96] | 0.89% [0.79, 1.00] | 0.95% [0.87, 1.04] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 41200 | 2.99 | 2.00 | 1440 | 86 / 85 / 118 | 17 | 1.71% |
| top 1% | 301 | 29.34 | 2.00 | 1440 | 105 / 91 / 235 | 35 | 18.30% |
| top 5% | 1663 | 16.33 | 2.00 | 1441 | 91 / 87 / 125 | 22 | 7.39% |
| other 95% | 39537 | 2.42 | 2.00 | 1440 | 85 / 85 / 116 | 15 | 0.01% |

Per run: 0.8 s to simulate, 7.8 s to score, 2.82 GB peak. Records not published: 106. Published after the end of the traffic: 208. Every-link observer, correlation with the true captures per bundle: 0.04.

## G4_skip20, R = 100

20% of all-filler bundles skipped. 103 real devices, 0 system decoys, 1000 runs, 311,013 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.68% [0.73, 2.79] | 8.21% [6.21, 11.14] | 1.28% [0.88, 1.73] | 1.09% [1.01, 1.17] | 1.13% [1.03, 1.24] | 1.07% [0.99, 1.16] |
| Passive observer, knows the gaps | pass | 1.82% [0.81, 2.99] | 8.18% [6.40, 10.61] | 1.65% [1.23, 2.14] | 1.28% [1.20, 1.37] | 1.37% [1.26, 1.48] | 1.30% [1.22, 1.40] |
| Validator | pass | 0.60% [0.24, 1.03] | 7.86% [7.01, 8.69] | 1.08% [0.82, 1.36] | 1.08% [1.01, 1.14] | 1.08% [1.00, 1.15] | 1.11% [1.06, 1.17] |
| Validator, knows the gaps | pass | 1.06% [0.50, 1.75] | 7.85% [6.98, 8.80] | 1.49% [1.16, 1.83] | 1.25% [1.17, 1.33] | 1.30% [1.22, 1.39] | 1.31% [1.26, 1.37] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 1.22 | 878 | 88 / 86 / 120 | 18 | 3.62% |
| top 1% | 743 | 29.23 | 1.33 | 959 | 118 / 99 / 256 | 49 | 34.76% |
| top 5% | 4196 | 16.27 | 1.32 | 956 | 97 / 90 / 163 | 27 | 15.17% |
| other 95% | 98804 | 2.45 | 1.21 | 874 | 85 / 85 / 116 | 15 | 0.23% |

Per run: 0.8 s to simulate, 0.1 s to score, 0.92 GB peak. Records not published: 857. Published after the end of the traffic: 424.

## G4_skip50, R = 100

50% of all-filler bundles skipped. 103 real devices, 0 system decoys, 1000 runs, 311,013 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 1.86% [0.83, 3.05] | 8.04% [6.42, 10.40] | 1.50% [1.08, 1.98] | 1.29% [1.21, 1.37] | 1.34% [1.24, 1.45] | 1.31% [1.22, 1.39] |
| Passive observer, knows the gaps | undecided | 3.72% [2.46, 5.36] | 8.58% [7.34, 10.06] | 3.46% [2.86, 4.07] | 1.77% [1.68, 1.87] | 2.15% [2.03, 2.28] | 2.10% [2.00, 2.22] |
| Validator | pass | 1.30% [0.69, 2.04] | 7.94% [7.15, 8.74] | 1.42% [1.12, 1.73] | 1.39% [1.32, 1.46] | 1.40% [1.33, 1.48] | 1.44% [1.38, 1.49] |
| Validator, knows the gaps | pass | 3.03% [2.00, 4.18] | 7.45% [6.77, 8.11] | 3.12% [2.66, 3.62] | 1.76% [1.68, 1.85] | 2.07% [1.96, 2.17] | 2.07% [2.01, 2.14] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 1.04 | 753 | 88 / 86 / 120 | 18 | 3.62% |
| top 1% | 743 | 29.23 | 1.33 | 956 | 118 / 99 / 256 | 49 | 34.76% |
| top 5% | 4196 | 16.27 | 1.31 | 949 | 97 / 90 / 163 | 27 | 15.17% |
| other 95% | 98804 | 2.45 | 1.03 | 745 | 85 / 85 / 116 | 15 | 0.23% |

Per run: 0.7 s to simulate, 0.1 s to score, 0.92 GB peak. Records not published: 857. Published after the end of the traffic: 424.

## G4_skip100, R = 100

100% of all-filler bundles skipped. 103 real devices, 0 system decoys, 1000 runs, 311,013 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | pass | 2.68% [1.51, 4.03] | 8.14% [6.97, 9.73] | 2.32% [1.84, 2.85] | 1.78% [1.69, 1.87] | 1.90% [1.79, 2.02] | 1.86% [1.78, 1.96] |
| Passive observer, knows the gaps | undecided | 6.90% [4.79, 9.20] | 8.86% [7.85, 9.96] | 6.14% [5.31, 7.00] | 1.99% [1.88, 2.09] | 2.93% [2.77, 3.12] | 2.85% [2.73, 2.99] |
| Validator | pass | 3.09% [1.96, 4.24] | 7.80% [6.98, 8.76] | 3.11% [2.60, 3.60] | 1.77% [1.69, 1.85] | 2.07% [1.97, 2.19] | 2.06% [1.99, 2.14] |
| Validator, knows the gaps | fail | 8.18% [6.55, 10.05] | 7.86% [7.20, 8.56] | 6.70% [5.96, 7.43] | 1.98% [1.88, 2.09] | 3.05% [2.90, 3.21] | 2.96% [2.86, 3.06] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 103000 | 3.01 | 0.76 | 547 | 88 / 86 / 120 | 18 | 3.62% |
| top 1% | 743 | 29.23 | 1.32 | 952 | 118 / 99 / 256 | 49 | 34.76% |
| top 5% | 4196 | 16.27 | 1.30 | 938 | 97 / 90 / 163 | 27 | 15.17% |
| other 95% | 98804 | 2.45 | 0.73 | 530 | 85 / 85 / 116 | 15 | 0.23% |

Per run: 0.6 s to simulate, 0.1 s to score, 0.92 GB peak. Records not published: 857. Published after the end of the traffic: 424.
