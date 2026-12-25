# G series tables

Seeds: model (dry run). dry run: screening run (G8)

Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the F1 groups.

## G8_A_control, R = 100

arm A, the final design, with publication marks, positive control: everyone recognizes filler. 103 real devices, 0 system decoys, 40 runs, 13,638 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 40.82% [28.22, 53.77] | 9.44% [8.66, 10.44] | 24.38% [19.62, 29.12] | 2.78% [1.78, 3.82] | 8.32% [7.26, 9.46] | 8.30% [7.68, 9.02] |
| Observer of every link | fail | 40.73% [28.10, 54.65] | 9.45% [8.66, 10.49] | 24.18% [19.77, 28.84] | 2.81% [1.81, 3.86] | 8.29% [7.19, 9.46] | 8.31% [7.67, 8.99] |
| Content server | fail | 32.49% [23.51, 41.57] | 9.04% [7.34, 10.65] | 21.49% [17.77, 25.36] | 3.10% [2.30, 3.97] | 7.81% [6.91, 8.85] | 7.81% [6.91, 8.82] |
| First hop | fail | 40.52% [28.13, 53.33] | 9.46% [8.71, 10.53] | 24.25% [19.79, 29.12] | 2.80% [1.79, 3.82] | 8.30% [7.21, 9.46] | 8.29% [7.67, 9.03] |
| Credential processor | fail | 40.73% [28.07, 54.89] | 9.43% [8.69, 10.45] | 24.21% [19.67, 29.18] | 2.78% [1.81, 3.82] | 8.27% [7.19, 9.41] | 8.29% [7.69, 9.04] |
| Gatekeeper | fail | 45.57% [32.63, 57.06] | 9.33% [8.62, 10.27] | 24.50% [19.94, 29.24] | 2.70% [1.74, 3.66] | 8.29% [7.18, 9.46] | 8.24% [7.58, 8.94] |
| Combined | fail | 40.59% [27.83, 53.29] | 9.41% [8.65, 10.51] | 24.00% [19.55, 28.87] | 2.80% [1.84, 3.79] | 8.24% [7.20, 9.35] | 8.28% [7.68, 8.99] |
| Validator | fail | 48.50% [36.92, 59.79] | 9.20% [8.32, 10.36] | 27.55% [23.07, 32.62] | 2.36% [1.33, 3.51] | 8.81% [7.72, 9.95] | 8.84% [8.23, 9.54] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 52 / 49 / 68 | 11 | 7.08% |
| top 1% | 37 | 33.24 | 1.33 | 961 | 89 / 58 / 271 | 48 | 45.88% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 63 / 53 / 149 | 22 | 24.43% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 48 / 48 / 64 | 8 | 1.09% |

Per run: 0.3 s to simulate, 2.9 s to score, 0.61 GB peak. Records not published: 9. Published after the end of the traffic: 27. Every-link observer, correlation with the true captures per bundle: 1.00.

## G8_C_control, R = 100

arm C, relay release, no second-relay hold, positive control: everyone recognizes filler. 103 real devices, 0 system decoys, 40 runs, 13,638 records. A plain guess: 0.97%.

Pass bar for the top 1%: 4.85%, 5 times a plain guess. It applies to the mixed population at R = 100 and 300.

| Vantage | Pass bar | Top 1%, caught | Top 1%, right | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|---|
| Passive observer | fail | 29.49% [16.94, 42.59] | 9.33% [8.76, 10.37] | 24.38% [19.18, 29.75] | 3.12% [1.95, 4.46] | 8.56% [7.30, 9.99] | 8.78% [8.23, 9.49] |
| Observer of every link | fail | 27.90% [16.82, 41.59] | 9.31% [8.72, 10.35] | 24.12% [19.16, 29.55] | 3.15% [1.94, 4.44] | 8.52% [7.23, 10.05] | 8.74% [8.16, 9.41] |
| Content server | fail | 30.95% [21.13, 41.04] | 9.09% [6.41, 12.83] | 25.78% [21.58, 30.28] | 4.98% [3.85, 6.25] | 10.31% [9.18, 11.51] | 10.31% [9.16, 11.49] |
| First hop | fail | 29.53% [17.99, 44.14] | 9.33% [8.74, 10.47] | 24.49% [19.53, 29.74] | 3.09% [1.97, 4.40] | 8.57% [7.26, 9.89] | 8.79% [8.24, 9.46] |
| Credential processor | fail | 28.62% [16.89, 42.50] | 9.35% [8.76, 10.40] | 24.33% [19.27, 29.68] | 3.07% [1.94, 4.37] | 8.52% [7.23, 9.92] | 8.79% [8.22, 9.50] |
| Gatekeeper | fail | 29.06% [18.51, 40.00] | 9.43% [8.85, 10.41] | 24.37% [20.07, 28.94] | 3.08% [2.05, 4.28] | 8.53% [7.37, 9.78] | 8.73% [8.17, 9.44] |
| Combined | fail | 28.94% [18.29, 41.54] | 9.36% [8.79, 10.40] | 24.54% [19.93, 29.26] | 3.26% [2.23, 4.54] | 8.71% [7.46, 10.00] | 8.78% [8.23, 9.44] |
| Validator | fail | 39.51% [30.69, 47.63] | 9.45% [8.56, 10.63] | 23.81% [18.83, 29.11] | 3.62% [2.35, 5.00] | 8.79% [7.85, 9.95] | 9.07% [8.54, 9.77] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% | Wait for the bundle, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4120 | 3.25 | 1.33 | 960 | 31 / 27 / 43 | 11 | 7.08% |
| top 1% | 37 | 33.24 | 1.33 | 961 | 67 / 34 / 250 | 48 | 45.88% |
| top 5% | 203 | 17.15 | 1.33 | 960 | 41 / 29 / 125 | 22 | 24.43% |
| other 95% | 3917 | 2.53 | 1.33 | 960 | 27 / 27 / 37 | 8 | 1.09% |

Per run: 0.3 s to simulate, 1.7 s to score, 0.61 GB peak. Records not published: 9. Published after the end of the traffic: 10. Every-link observer, correlation with the true captures per bundle: 1.00.
