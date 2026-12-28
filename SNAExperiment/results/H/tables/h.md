# H series tables

Seeds: evaluation. H series, full run

Caught: the share of a device's records attributed to it. Right: of the records attributed to a device, the share that are its own. Intervals are 95%, from resampling runs. The groups are by captures an hour, at the cut points of the G series: 20.1 for the top 1% and 10.3 for the top 5%.

## H1_single, 10 devices

the current design, delay setting off. 0 system decoys, 400 runs, 80,964 records. A plain guess: 10.00%. Pass bar for the top 1%: 50.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 10.29% [6.64, 14.93] | 10.67% [9.38, 11.99] | 10.13% [9.81, 10.44] | 10.21% [9.88, 10.53] | 10.16% [9.86, 10.47] |
| Observer of every link | undecided | 49.81% [25.07, 73.16] | 40.61% [32.40, 48.66] | 12.79% [11.98, 13.65] | 16.89% [15.58, 18.20] | 16.92% [15.63, 18.29] |
| Validator | pass | 10.67% [7.25, 14.63] | 10.02% [8.81, 11.31] | 10.55% [10.23, 10.85] | 10.47% [10.15, 10.80] | 10.46% [10.15, 10.76] |
| Content channel server | pass | 10.31% [9.31, 11.38] | 10.15% [9.76, 10.53] | 10.07% [9.90, 10.23] | 10.08% [9.93, 10.23] | 10.08% [9.93, 10.23] |
| Second relay, reads the marks | pass | 9.32% [7.90, 10.80] | 10.47% [9.83, 11.12] | 10.25% [10.16, 10.35] | 10.28% [10.18, 10.39] | 10.28% [10.19, 10.39] |
| First relay | pass | 10.38% [9.59, 11.21] | 9.93% [9.67, 10.19] | 10.00% [9.95, 10.06] | 9.99% [9.94, 10.05] | 10.00% [9.94, 10.05] |
| C | pass | 10.27% [9.59, 11.01] | 10.05% [9.75, 10.35] | 10.01% [9.94, 10.07] | 10.01% [9.94, 10.08] | 10.00% [9.93, 10.06] |
| Gatekeeper | pass | 9.67% [8.79, 10.64] | 9.72% [9.15, 10.31] | 10.06% [9.89, 10.23] | 10.01% [9.85, 10.17] | 10.04% [9.88, 10.20] |
| One node, every role | pass | 10.02% [9.22, 11.00] | 10.28% [9.93, 10.65] | 10.13% [10.06, 10.19] | 10.15% [10.07, 10.22] | 10.18% [10.11, 10.26] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 80,964 | 0.499 | 0.143 | 0 (0) | 0 (0.00%) |
| Observer of every link | 80,964 | 0.549 | 0.167 | 0 (0) | 0 (0.00%) |
| Validator | 80,964 | 0.505 | 0.157 | 0 (0) | 0 (0.00%) |
| Content channel server | 161,928 | 0.500 | 0.143 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 1,619,280 | 0.504 | 0.148 | 0 (0) | 0 (0.00%) |
| First relay | 1,619,280 | 0.499 | 0.150 | 0 (0) | 0 (0.00%) |
| C | 1,376,388 | 0.499 | 0.143 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 242,892 | 0.501 | 0.143 | 0 (0) | 0 (0.00%) |
| One node, every role | 1,619,280 | 0.504 | 0.151 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.02 | 1.33 | 960 | 54 / 53 / 66 / 359 | 10 | 3.72% |
| top 1% | 13 | 25.03 | 1.33 | 958 | 107 / 62 / 257 / 359 | 64 | 52.02% |
| top 5% | 120 | 14.32 | 1.33 | 960 | 65 / 55 / 169 / 359 | 21 | 16.09% |
| other 95% | 3880 | 2.67 | 1.33 | 960 | 52 / 52 / 65 / 147 | 8 | 1.58% |

Largest queue at a second relay at the daily mark: 208 packets, released in batches of up to 4, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 84 (0.10%). Devices that take more than the 768 captures a day they can send: 0.03%. Every-link observer, correlation with the true captures per bundle: 0.34.

Per run: 0.1 s to simulate, 0.6 s to score, 0.14 GB peak.

## H1_single, 30 devices

the current design, delay setting off. 0 system decoys, 400 runs, 81,446 records. A plain guess: 3.33%. Pass bar for the top 1%: 16.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 3.02% [1.77, 4.39] | 3.23% [2.65, 3.83] | 3.31% [3.13, 3.50] | 3.29% [3.10, 3.49] | 3.35% [3.18, 3.52] |
| Observer of every link | pass | 5.58% [1.90, 9.75] | 5.43% [3.73, 7.19] | 3.76% [3.43, 4.10] | 4.14% [3.76, 4.54] | 4.02% [3.66, 4.42] |
| Validator | pass | 2.62% [1.52, 3.92] | 3.52% [2.93, 4.11] | 3.36% [3.20, 3.53] | 3.39% [3.23, 3.56] | 3.44% [3.28, 3.60] |
| Content channel server | pass | 3.49% [3.14, 3.86] | 3.43% [3.24, 3.63] | 3.34% [3.23, 3.45] | 3.36% [3.26, 3.45] | 3.36% [3.26, 3.46] |
| Second relay, reads the marks | pass | 3.46% [3.08, 3.86] | 3.39% [3.21, 3.57] | 3.38% [3.33, 3.43] | 3.38% [3.33, 3.43] | 3.39% [3.34, 3.43] |
| First relay | pass | 3.46% [3.16, 3.77] | 3.34% [3.21, 3.47] | 3.36% [3.33, 3.40] | 3.36% [3.32, 3.39] | 3.36% [3.33, 3.40] |
| C | pass | 3.44% [3.11, 3.78] | 3.38% [3.23, 3.52] | 3.33% [3.29, 3.37] | 3.34% [3.29, 3.38] | 3.33% [3.29, 3.37] |
| Gatekeeper | pass | 4.39% [3.53, 5.31] | 3.65% [3.27, 4.03] | 3.32% [3.21, 3.42] | 3.39% [3.29, 3.50] | 3.38% [3.29, 3.49] |
| One node, every role | pass | 3.50% [3.16, 3.90] | 3.45% [3.31, 3.60] | 3.40% [3.36, 3.44] | 3.41% [3.37, 3.46] | 3.41% [3.37, 3.45] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 81,446 | 0.500 | 0.083 | 0 (0) | 0 (0.00%) |
| Observer of every link | 81,446 | 0.537 | 0.085 | 0 (0) | 0 (0.00%) |
| Validator | 81,446 | 0.501 | 0.099 | 0 (0) | 0 (0.00%) |
| Content channel server | 162,892 | 0.500 | 0.083 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 1,628,920 | 0.502 | 0.086 | 0 (0) | 0 (0.00%) |
| First relay | 1,628,920 | 0.501 | 0.086 | 0 (0) | 6 (0.00%) |
| C | 1,384,582 | 0.500 | 0.083 | 0 (0) | 18 (0.00%) |
| Gatekeeper | 244,338 | 0.501 | 0.083 | 0 (0) | 0 (0.00%) |
| One node, every role | 1,628,920 | 0.506 | 0.088 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12000 | 3.05 | 1.33 | 960 | 54 / 53 / 68 / 349 | 11 | 6.19% |
| top 1% | 85 | 26.74 | 1.33 | 961 | 85 / 60 / 221 / 349 | 42 | 46.59% |
| top 5% | 510 | 15.77 | 1.33 | 960 | 65 / 55 / 141 / 349 | 21 | 24.01% |
| other 95% | 11490 | 2.48 | 1.33 | 960 | 51 / 52 / 65 / 107 | 8 | 0.94% |

Largest queue at a second relay at the daily mark: 389 packets, released in batches of up to 7, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 315 (0.39%). Devices that take more than the 768 captures a day they can send: 0.12%. Every-link observer, correlation with the true captures per bundle: 0.14.

Per run: 0.1 s to simulate, 0.5 s to score, 0.17 GB peak.

## H1_single, 100 devices

the current design, delay setting off. 0 system decoys, 1000 runs, 300,173 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.73% [0.48, 1.00] | 0.87% [0.73, 1.01] | 1.01% [0.95, 1.06] | 0.97% [0.92, 1.03] | 0.99% [0.95, 1.02] |
| Observer of every link | pass | 0.93% [0.30, 1.71] | 0.99% [0.73, 1.30] | 1.00% [0.94, 1.07] | 1.00% [0.92, 1.08] | 1.04% [0.97, 1.11] |
| Validator | pass | 1.04% [0.71, 1.40] | 0.97% [0.81, 1.14] | 1.08% [1.03, 1.13] | 1.05% [1.00, 1.11] | 1.07% [1.03, 1.11] |
| Content channel server | pass | 0.94% [0.85, 1.02] | 0.95% [0.90, 1.00] | 1.00% [0.97, 1.03] | 0.99% [0.96, 1.01] | 0.99% [0.96, 1.01] |
| Second relay, reads the marks | pass | 0.97% [0.89, 1.05] | 1.02% [0.98, 1.06] | 1.01% [1.00, 1.02] | 1.01% [1.00, 1.03] | 1.02% [1.01, 1.03] |
| First relay | pass | 0.98% [0.91, 1.05] | 1.00% [0.97, 1.04] | 1.00% [0.98, 1.01] | 1.00% [0.99, 1.01] | 1.00% [1.00, 1.01] |
| C | pass | 1.01% [0.94, 1.09] | 1.01% [0.97, 1.04] | 1.00% [0.99, 1.02] | 1.01% [0.99, 1.02] | 1.01% [1.00, 1.02] |
| Gatekeeper | pass | 1.00% [0.80, 1.20] | 0.98% [0.88, 1.07] | 0.99% [0.96, 1.02] | 0.99% [0.96, 1.02] | 1.01% [0.99, 1.03] |
| One node, every role | pass | 0.96% [0.90, 1.03] | 1.00% [0.96, 1.03] | 1.00% [0.99, 1.01] | 1.00% [0.99, 1.01] | 1.01% [1.00, 1.02] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 300,173 | 0.501 | 0.017 | 0 (0) | 0 (0.00%) |
| Observer of every link | 300,173 | 0.501 | 0.017 | 0 (0) | 0 (0.00%) |
| Validator | 300,173 | 0.506 | 0.022 | 0 (0) | 0 (0.00%) |
| Content channel server | 600,346 | 0.500 | 0.017 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 6,003,460 | 0.502 | 0.018 | 0 (0) | 0 (0.00%) |
| First relay | 6,003,460 | 0.502 | 0.018 | 0 (0) | 0 (0.00%) |
| C | 5,102,941 | 0.500 | 0.017 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 900,519 | 0.499 | 0.017 | 0 (0) | 0 (0.00%) |
| One node, every role | 6,003,460 | 0.499 | 0.018 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 100000 | 3.01 | 1.33 | 960 | 55 / 53 / 71 / 310 | 11 | 6.84% |
| top 1% | 815 | 28.78 | 1.33 | 960 | 91 / 65 / 220 / 310 | 48 | 53.97% |
| top 5% | 4353 | 16.39 | 1.33 | 960 | 67 / 56 / 156 / 310 | 23 | 25.69% |
| other 95% | 95647 | 2.40 | 1.33 | 960 | 51 / 52 / 65 / 105 | 8 | 0.82% |

Largest queue at a second relay at the daily mark: 1,046 packets, released in batches of up to 18, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 1,197 (0.40%). Devices that take more than the 768 captures a day they can send: 0.19%. Every-link observer, correlation with the true captures per bundle: 0.06.

Per run: 0.3 s to simulate, 0.9 s to score, 0.26 GB peak.

## H1_single, 300 devices

the current design, delay setting off. 0 system decoys, 400 runs, 351,316 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.38% [0.22, 0.56] | 0.38% [0.30, 0.47] | 0.34% [0.32, 0.37] | 0.35% [0.33, 0.38] | 0.34% [0.32, 0.36] |
| Observer of every link | pass | 0.52% [0.20, 0.92] | 0.38% [0.24, 0.53] | 0.32% [0.29, 0.35] | 0.33% [0.30, 0.37] | 0.33% [0.30, 0.38] |
| Validator | pass | 0.30% [0.14, 0.49] | 0.39% [0.29, 0.48] | 0.39% [0.36, 0.42] | 0.39% [0.36, 0.42] | 0.37% [0.36, 0.39] |
| Content channel server | pass | 0.31% [0.26, 0.36] | 0.32% [0.29, 0.35] | 0.34% [0.33, 0.36] | 0.34% [0.32, 0.35] | 0.34% [0.32, 0.35] |
| Second relay, reads the marks | pass | 0.36% [0.32, 0.40] | 0.34% [0.32, 0.36] | 0.34% [0.34, 0.35] | 0.34% [0.34, 0.35] | 0.34% [0.34, 0.34] |
| First relay | pass | 0.35% [0.31, 0.39] | 0.34% [0.32, 0.36] | 0.34% [0.33, 0.35] | 0.34% [0.33, 0.35] | 0.34% [0.33, 0.34] |
| C | pass | 0.33% [0.28, 0.38] | 0.33% [0.30, 0.35] | 0.34% [0.33, 0.35] | 0.34% [0.33, 0.34] | 0.33% [0.33, 0.34] |
| Gatekeeper | pass | 0.41% [0.30, 0.53] | 0.35% [0.30, 0.40] | 0.34% [0.32, 0.35] | 0.34% [0.32, 0.36] | 0.33% [0.32, 0.34] |
| One node, every role | pass | 0.34% [0.31, 0.38] | 0.34% [0.32, 0.36] | 0.33% [0.33, 0.34] | 0.33% [0.33, 0.34] | 0.34% [0.33, 0.34] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 351,316 | 0.503 | 0.006 | 0 (0) | 0 (0.00%) |
| Observer of every link | 351,316 | 0.490 | 0.006 | 0 (0) | 0 (0.00%) |
| Validator | 351,316 | 0.497 | 0.007 | 0 (0) | 0 (0.00%) |
| Content channel server | 702,632 | 0.500 | 0.006 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 7,026,320 | 0.498 | 0.006 | 0 (0) | 0 (0.00%) |
| First relay | 7,026,320 | 0.500 | 0.006 | 0 (0) | 0 (0.00%) |
| C | 5,972,372 | 0.500 | 0.006 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 1,053,948 | 0.500 | 0.006 | 0 (0) | 0 (0.00%) |
| One node, every role | 7,026,320 | 0.498 | 0.006 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 120000 | 2.96 | 1.33 | 960 | 55 / 53 / 70 / 315 | 11 | 6.70% |
| top 1% | 977 | 28.91 | 1.33 | 960 | 91 / 65 / 214 / 315 | 47 | 54.44% |
| top 5% | 5078 | 16.43 | 1.33 | 960 | 67 / 56 / 152 / 315 | 23 | 25.71% |
| other 95% | 114922 | 2.36 | 1.33 | 960 | 51 / 52 / 65 / 102 | 8 | 0.79% |

Largest queue at a second relay at the daily mark: 3,027 packets, released in batches of up to 51, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 1,951 (0.55%). Devices that take more than the 768 captures a day they can send: 0.20%. Every-link observer, correlation with the true captures per bundle: 0.04.

Per run: 1.1 s to simulate, 2.3 s to score, 0.48 GB peak.

## H1_decoys, 10 devices

with the 103 system decoys. 103 system decoys, 200 runs, 40,055 records. A plain guess: 0.88%. Pass bar for the top 1%: 4.42%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.91% [0.12, 1.90] | 0.44% [0.16, 0.79] | 0.86% [0.71, 1.03] | 0.77% [0.63, 0.91] | 0.84% [0.72, 0.97] |
| Observer of every link | undecided | 8.34% [0.00, 25.56] | 4.15% [0.00, 11.01] | 0.70% [0.41, 1.05] | 1.47% [0.48, 2.96] | 1.30% [0.55, 2.37] |
| Validator | pass | 1.24% [0.00, 2.85] | 1.30% [0.75, 1.98] | 1.09% [0.92, 1.27] | 1.13% [0.95, 1.33] | 1.00% [0.85, 1.14] |
| Content channel server | pass | 0.89% [0.69, 1.09] | 0.80% [0.69, 0.92] | 0.89% [0.82, 0.97] | 0.87% [0.81, 0.94] | 9.97% [9.28, 10.68] |
| Second relay, reads the marks | pass | 0.73% [0.55, 0.92] | 0.82% [0.71, 0.95] | 0.89% [0.85, 0.93] | 0.88% [0.83, 0.92] | 0.91% [0.86, 0.97] |
| First relay | pass | 1.00% [0.81, 1.23] | 0.98% [0.88, 1.08] | 0.87% [0.83, 0.90] | 0.89% [0.86, 0.93] | 0.92% [0.86, 0.98] |
| C | pass | 1.15% [0.97, 1.32] | 0.94% [0.81, 1.07] | 0.91% [0.87, 0.95] | 0.92% [0.87, 0.96] | 0.94% [0.88, 1.00] |
| Gatekeeper | pass | 0.61% [0.21, 1.07] | 0.87% [0.56, 1.23] | 0.94% [0.84, 1.03] | 0.92% [0.82, 1.04] | 0.95% [0.86, 1.07] |
| One node, every role | pass | 0.92% [0.75, 1.09] | 0.90% [0.80, 1.00] | 0.85% [0.82, 0.88] | 0.86% [0.83, 0.90] | 0.91% [0.85, 0.97] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 40,055 | 0.526 | 0.011 | 0 (0) | 0 (0.00%) |
| Observer of every link | 40,055 | 0.469 | 0.011 | 0 (0) | 0 (0.00%) |
| Validator | 40,055 | 0.554 | 0.015 | 0 (0) | 0 (0.00%) |
| Content channel server | 80,110 | 0.511 | 0.009 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 801,100 | 0.507 | 0.011 | 0 (0) | 0 (0.00%) |
| First relay | 801,100 | 0.500 | 0.011 | 0 (0) | 0 (0.00%) |
| C | 680,935 | 0.494 | 0.011 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 120,165 | 0.493 | 0.012 | 0 (0) | 0 (0.00%) |
| One node, every role | 801,100 | 0.501 | 0.012 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 2000 | 3.04 | 1.33 | 960 | 60 / 53 / 94 / 400 | 16 | 8.52% |
| top 1% | 14 | 31.90 | 1.33 | 960 | 153 / 115 / 353 / 400 | 111 | 73.05% |
| top 5% | 78 | 16.66 | 1.33 | 958 | 88 / 57 / 303 / 400 | 45 | 31.99% |
| other 95% | 1922 | 2.48 | 1.33 | 960 | 52 / 52 / 65 / 110 | 8 | 1.80% |

Largest queue at a second relay at the daily mark: 1,842 packets, released in batches of up to 31, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 248 (0.62%). Devices that take more than the 768 captures a day they can send: 0.30%. Every-link observer, correlation with the true captures per bundle: 0.14.

Per run: 0.7 s to simulate, 1.7 s to score, 0.48 GB peak.

## H1_decoys, 30 devices

with the 103 system decoys. 103 system decoys, 200 runs, 40,744 records. A plain guess: 0.75%. Pass bar for the top 1%: 3.76%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 1.24% [0.36, 2.52] | 0.65% [0.30, 1.05] | 0.80% [0.68, 0.93] | 0.76% [0.63, 0.91] | 0.74% [0.64, 0.85] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | 0.52% [0.06, 1.26] | 1.10% [0.82, 1.43] | 0.96% [0.69, 1.25] | 0.78% [0.64, 0.94] |
| Validator | pass | 1.31% [0.38, 2.42] | 0.86% [0.46, 1.33] | 0.78% [0.65, 0.93] | 0.80% [0.66, 0.94] | 0.83% [0.72, 0.94] |
| Content channel server | pass | 0.86% [0.63, 1.12] | 0.72% [0.60, 0.85] | 0.72% [0.65, 0.79] | 0.72% [0.66, 0.78] | 3.17% [2.91, 3.44] |
| Second relay, reads the marks | pass | 0.72% [0.47, 1.04] | 0.67% [0.56, 0.79] | 0.77% [0.74, 0.80] | 0.75% [0.71, 0.79] | 0.77% [0.74, 0.81] |
| First relay | pass | 0.62% [0.46, 0.80] | 0.72% [0.64, 0.81] | 0.75% [0.73, 0.78] | 0.75% [0.72, 0.77] | 0.76% [0.74, 0.79] |
| C | pass | 0.68% [0.52, 0.87] | 0.77% [0.68, 0.86] | 0.78% [0.75, 0.81] | 0.78% [0.75, 0.81] | 0.78% [0.74, 0.81] |
| Gatekeeper | pass | 1.12% [0.51, 1.78] | 0.85% [0.60, 1.13] | 0.72% [0.64, 0.81] | 0.75% [0.67, 0.83] | 0.78% [0.71, 0.85] |
| One node, every role | pass | 0.79% [0.62, 0.98] | 0.80% [0.72, 0.88] | 0.74% [0.72, 0.78] | 0.76% [0.73, 0.79] | 0.77% [0.74, 0.80] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 40,744 | 0.499 | 0.014 | 0 (0) | 0 (0.00%) |
| Observer of every link | 40,744 | 0.548 | 0.015 | 0 (0) | 0 (0.00%) |
| Validator | 40,744 | 0.564 | 0.019 | 0 (0) | 0 (0.00%) |
| Content channel server | 81,488 | 0.499 | 0.014 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 814,880 | 0.506 | 0.015 | 0 (0) | 0 (0.00%) |
| First relay | 814,880 | 0.504 | 0.015 | 0 (0) | 0 (0.00%) |
| C | 692,648 | 0.499 | 0.014 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 122,232 | 0.503 | 0.014 | 0 (0) | 0 (0.00%) |
| One node, every role | 814,880 | 0.492 | 0.015 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 6000 | 3.07 | 1.33 | 960 | 56 / 53 / 74 / 357 | 12 | 7.17% |
| top 1% | 49 | 29.15 | 1.33 | 961 | 101 / 67 / 233 / 357 | 57 | 58.20% |
| top 5% | 261 | 16.73 | 1.33 | 960 | 70 / 55 / 174 / 357 | 26 | 27.34% |
| other 95% | 5739 | 2.45 | 1.33 | 960 | 51 / 52 / 65 / 88 | 8 | 0.73% |

Largest queue at a second relay at the daily mark: 1,224 packets, released in batches of up to 21, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 71 (0.17%). Devices that take more than the 768 captures a day they can send: 0.23%. Every-link observer, correlation with the true captures per bundle: 0.07.

Per run: 0.5 s to simulate, 1.2 s to score, 0.48 GB peak.

## H1_delay, 10 devices

delay setting on for every device: the time to publication, 2 days. 0 system decoys, 100 runs, 140,246 records. A plain guess: 10.00%. Pass bar for the top 1%: 50.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 21.26% [21.26, 21.26] | 10.69% [6.60, 15.04] | 9.09% [8.59, 9.62] | 9.23% [8.69, 9.78] | 9.49% [9.00, 10.00] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 140,246 | 0.504 | 0.104 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 1000 | 3.02 | 1.33 | 960 | 1083 / 1133 / 2509 / 5326 | 230 | 47.26% |
| top 1% | 1 | 29.24 | 1.33 | 960 | 3880 / 4108 / 5278 / 5326 | 3109 | 100.00% |
| top 5% | 26 | 13.67 | 1.33 | 960 | 2518 / 2610 / 4065 / 5326 | 1720 | 100.00% |
| other 95% | 974 | 2.73 | 1.33 | 960 | 950 / 1078 / 1524 / 2807 | 92 | 42.35% |

Largest queue at a second relay at the daily mark: 364 packets, released in batches of up to 7, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 5,447 (3.74%). Devices that take more than the 192 captures a day they can send: 5.40%.

Per run: 0.5 s to simulate, 0.0 s to score, 0.48 GB peak.

## H1_delay, 30 devices

delay setting on for every device: the time to publication, 2 days. 0 system decoys, 100 runs, 401,216 records. A plain guess: 3.33%. Pass bar for the top 1%: 16.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | undecided | 8.86% [0.09, 19.40] | 6.07% [4.35, 7.89] | 3.21% [3.00, 3.41] | 3.48% [3.26, 3.70] | 3.42% [3.28, 3.58] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 401,216 | 0.507 | 0.048 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 3000 | 3.00 | 1.33 | 960 | 1115 / 1144 / 2633 / 5868 | 262 | 46.52% |
| top 1% | 13 | 23.86 | 1.33 | 960 | 4222 / 4286 / 5401 / 5868 | 3434 | 100.00% |
| top 5% | 96 | 14.89 | 1.33 | 960 | 2631 / 2653 / 4221 / 5868 | 1833 | 100.00% |
| other 95% | 2904 | 2.61 | 1.33 | 960 | 956 / 1085 / 1532 / 3028 | 96 | 40.89% |

Largest queue at a second relay at the daily mark: 998 packets, released in batches of up to 17, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 29,419 (6.83%). Devices that take more than the 192 captures a day they can send: 6.07%.

Per run: 1.6 s to simulate, 0.2 s to score, 0.55 GB peak.

## H1_delay, 100 devices

delay setting on for every device: the time to publication, 2 days. 0 system decoys, 100 runs, 1,315,533 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.74% [0.00, 1.93] | 1.07% [0.70, 1.55] | 0.98% [0.92, 1.04] | 0.99% [0.92, 1.06] | 1.01% [0.97, 1.05] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 1,315,533 | 0.503 | 0.011 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 10000 | 3.01 | 1.33 | 960 | 1129 / 1148 / 2709 / 5797 | 273 | 46.07% |
| top 1% | 53 | 27.74 | 1.33 | 960 | 4184 / 4222 / 5399 / 5796 | 3374 | 100.00% |
| top 5% | 347 | 15.86 | 1.33 | 960 | 2658 / 2679 / 4256 / 5797 | 1859 | 99.94% |
| other 95% | 9653 | 2.55 | 1.33 | 960 | 955 / 1083 / 1530 / 3962 | 93 | 39.93% |

Largest queue at a second relay at the daily mark: 3,207 packets, released in batches of up to 54, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 128,084 (8.87%). Devices that take more than the 192 captures a day they can send: 6.13%.

Per run: 6.8 s to simulate, 0.8 s to score, 1.34 GB peak.

## H1_delay, 300 devices

delay setting on for every device: the time to publication, 2 days. 0 system decoys, 30 runs, 1,182,741 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.18% [0.00, 0.53] | 0.29% [0.13, 0.47] | 0.33% [0.29, 0.38] | 0.33% [0.29, 0.37] | 0.32% [0.29, 0.34] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 1,182,741 | 0.495 | 0.004 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 9000 | 3.00 | 1.33 | 960 | 1132 / 1148 / 2733 / 5836 | 276 | 46.43% |
| top 1% | 46 | 26.39 | 1.33 | 960 | 4342 / 4360 / 5416 / 5836 | 3566 | 100.00% |
| top 5% | 314 | 15.71 | 1.33 | 960 | 2664 / 2686 / 4293 / 5836 | 1872 | 99.95% |
| other 95% | 8686 | 2.54 | 1.33 | 960 | 952 / 1080 / 1527 / 3057 | 89 | 40.15% |

Largest queue at a second relay at the daily mark: 9,369 packets, released in batches of up to 157, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 110,925 (8.57%). Devices that take more than the 192 captures a day they can send: 6.10%.

Per run: 17.8 s to simulate, 1.8 s to score, 3.41 GB peak.

## H2_off5_7d, 30 devices

delay setting off, offline 5% of the time, 7 days. 0 system decoys, 100 runs, 1,509,866 records. A plain guess: 3.33%. Pass bar for the top 1%: 16.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | 1.62% [0.00, 4.17] | 3.33% [2.84, 3.84] | 3.07% [2.58, 3.59] | 3.06% [2.60, 3.56] |
| Passive observer, knows the gaps | pass | 1.33% [0.32, 2.95] | 3.20% [1.63, 5.23] | 6.32% [5.87, 6.76] | 5.84% [5.40, 6.29] | 5.88% [5.46, 6.31] |
| Observer of every link | pass | 1.01% [0.35, 1.82] | 3.95% [1.78, 6.63] | 7.33% [6.93, 7.77] | 6.81% [6.40, 7.26] | 6.84% [6.43, 7.28] |
| Validator | pass | 3.48% [3.01, 3.90] | 3.59% [3.41, 3.78] | 3.67% [3.62, 3.72] | 3.66% [3.61, 3.70] | 3.66% [3.61, 3.71] |
| Validator, knows the gaps | pass | 3.51% [2.26, 5.62] | 3.94% [3.36, 4.62] | 6.40% [6.21, 6.59] | 6.02% [5.85, 6.19] | 6.05% [5.88, 6.22] |
| Content channel server | pass | 0.00% [0.00, 0.00] | 1.64% [0.00, 4.03] | 3.44% [2.91, 3.96] | 3.16% [2.67, 3.68] | 3.16% [2.68, 3.68] |
| Second relay, reads the marks | pass | 3.75% [3.19, 4.32] | 3.65% [3.36, 3.92] | 3.56% [3.51, 3.61] | 3.57% [3.52, 3.63] | 3.58% [3.52, 3.63] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 1,509,866 | 0.512 | 0.071 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 1,509,866 | 0.676 | 0.264 | 26,574 (5,349) | 3 (0.00%) |
| Observer of every link | 1,509,866 | 0.634 | 0.287 | 55,373 (8,995) | 0 (0.00%) |
| Validator | 1,509,866 | 0.510 | 0.086 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 1,509,866 | 0.663 | 0.281 | 16,617 (3,500) | 3 (0.00%) |
| Content channel server | 3,019,732 | 0.513 | 0.071 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 4,529,598 | 0.508 | 0.073 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 3,000 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 4.20% [3.98, 4.43] | 4.98% [4.71, 5.23] | 7.10% [6.66, 7.52] | 10.97% [10.32, 11.66] | 19.26% [18.42, 20.18] | 37.64% [36.16, 39.16] |
| Passive observer, knows the gaps | 6.52% [6.09, 6.96] | 9.20% [8.62, 9.80] | 15.44% [14.62, 16.28] | 22.52% [21.57, 23.49] | 33.29% [32.03, 34.59] | 52.84% [51.26, 54.37] |
| Observer of every link | 6.88% [6.41, 7.36] | 9.12% [8.49, 9.79] | 15.62% [14.91, 16.34] | 22.82% [21.73, 23.96] | 33.37% [32.05, 34.61] | 52.59% [51.01, 54.11] |
| Validator | 3.90% [3.44, 4.33] | 4.67% [4.28, 5.07] | 6.82% [6.28, 7.37] | 9.89% [9.30, 10.47] | 17.75% [16.93, 18.55] | 33.48% [32.11, 34.87] |
| Validator, knows the gaps | 6.58% [6.01, 7.10] | 9.44% [8.82, 10.10] | 15.13% [14.34, 15.92] | 21.60% [20.76, 22.49] | 31.06% [29.85, 32.24] | 49.60% [48.01, 51.25] |
| Content channel server | 4.09% [3.90, 4.29] | 4.87% [4.61, 5.13] | 7.23% [6.81, 7.67] | 11.41% [10.76, 12.16] | 19.29% [18.36, 20.22] | 38.69% [37.33, 40.05] |
| Second relay, reads the marks | 4.17% [3.93, 4.40] | 4.93% [4.67, 5.19] | 7.22% [6.77, 7.71] | 11.19% [10.56, 11.81] | 19.07% [18.18, 19.97] | 38.08% [36.65, 39.53] |

Records known to share a device. Devices: top 1%, 9 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 11.11% [0.00, 37.50] | 11.11% [0.00, 37.50] | 14.81% [0.00, 40.01] | 29.63% [9.52, 55.56] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 11.11% [0.00, 22.22] | 11.11% [0.00, 28.57] | 25.93% [8.33, 44.44] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 3.70% [0.00, 12.50] | 7.41% [0.00, 18.18] | 11.11% [0.00, 22.22] | 33.33% [8.33, 58.36] |
| Validator | 11.11% [0.00, 28.57] | 3.70% [0.00, 12.50] | 3.70% [0.00, 12.50] | 3.70% [0.00, 13.33] | 7.41% [0.00, 25.00] | 33.33% [9.52, 61.11] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 3.70% [0.00, 12.12] | 0.00% [0.00, 0.00] | 3.70% [0.00, 11.13] | 0.00% [0.00, 0.00] | 25.93% [4.76, 47.62] |
| Content channel server | 3.70% [0.00, 11.11] | 0.00% [0.00, 0.00] | 7.41% [0.00, 26.67] | 11.11% [0.00, 37.50] | 11.11% [0.00, 27.80] | 33.33% [5.56, 66.67] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 3.70% [0.00, 11.11] | 0.00% [0.00, 0.00] | 11.11% [0.00, 28.57] | 11.11% [0.00, 37.50] | 40.74% [13.33, 70.01] |

Records known to share a device. Devices: top 5%, 95 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 2.11% [0.00, 5.32] | 3.16% [0.34, 6.80] | 5.61% [2.30, 10.04] | 10.18% [5.56, 15.60] | 17.54% [11.11, 24.73] | 33.68% [26.09, 41.47] |
| Passive observer, knows the gaps | 1.40% [0.33, 2.88] | 3.16% [0.75, 6.01] | 6.67% [3.58, 10.15] | 8.42% [5.26, 11.78] | 11.93% [7.61, 16.86] | 33.68% [26.11, 41.15] |
| Observer of every link | 2.81% [1.01, 5.02] | 4.56% [2.02, 7.62] | 5.26% [2.72, 8.18] | 10.88% [6.98, 15.56] | 12.63% [8.25, 17.35] | 30.53% [23.51, 37.50] |
| Validator | 3.86% [1.75, 6.43] | 3.51% [1.43, 6.06] | 6.67% [3.47, 10.39] | 8.77% [4.71, 13.27] | 17.19% [11.49, 23.76] | 29.12% [21.38, 37.32] |
| Validator, knows the gaps | 4.56% [2.29, 6.96] | 4.21% [2.27, 6.59] | 4.56% [2.17, 7.33] | 7.02% [3.92, 10.56] | 15.09% [9.62, 21.40] | 28.77% [22.22, 36.08] |
| Content channel server | 2.46% [0.00, 6.00] | 3.51% [0.69, 7.32] | 7.72% [3.51, 12.93] | 9.12% [4.44, 14.51] | 15.79% [9.74, 22.46] | 36.84% [28.32, 45.83] |
| Second relay, reads the marks | 3.16% [0.34, 7.12] | 5.26% [2.31, 9.12] | 4.91% [1.14, 9.33] | 12.98% [7.48, 19.36] | 14.74% [9.09, 21.05] | 36.84% [29.33, 44.80] |

Records known to share a device. Devices: other 95%, 2,905 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 4.27% [4.03, 4.53] | 5.04% [4.75, 5.33] | 7.15% [6.68, 7.61] | 10.99% [10.32, 11.69] | 19.32% [18.41, 20.26] | 37.78% [36.23, 39.27] |
| Passive observer, knows the gaps | 6.69% [6.25, 7.17] | 9.40% [8.78, 10.03] | 15.73% [14.88, 16.60] | 22.98% [21.98, 23.98] | 33.99% [32.71, 35.36] | 53.48% [51.91, 55.09] |
| Observer of every link | 7.01% [6.52, 7.52] | 9.27% [8.63, 9.91] | 15.96% [15.26, 16.70] | 23.21% [22.13, 24.30] | 34.05% [32.75, 35.25] | 53.32% [51.70, 54.86] |
| Validator | 3.90% [3.47, 4.33] | 4.70% [4.32, 5.11] | 6.83% [6.27, 7.41] | 9.93% [9.35, 10.53] | 17.77% [16.91, 18.63] | 33.63% [32.20, 35.06] |
| Validator, knows the gaps | 6.64% [6.10, 7.25] | 9.62% [8.95, 10.27] | 15.48% [14.60, 16.32] | 22.08% [21.14, 22.98] | 31.59% [30.43, 32.79] | 50.30% [48.56, 51.89] |
| Content channel server | 4.14% [3.92, 4.37] | 4.91% [4.65, 5.18] | 7.22% [6.78, 7.65] | 11.49% [10.76, 12.27] | 19.40% [18.44, 20.42] | 38.75% [37.36, 40.17] |
| Second relay, reads the marks | 4.20% [3.96, 4.44] | 4.92% [4.63, 5.23] | 7.30% [6.84, 7.76] | 11.13% [10.44, 11.78] | 19.22% [18.29, 20.17] | 38.12% [36.62, 39.58] |

Records known to share a device. Devices: never missed, 540 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.06% [0.00, 0.20] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 1.23% [0.73, 1.82] | 0.86% [0.44, 1.36] | 0.68% [0.32, 1.09] | 0.56% [0.25, 0.90] | 1.54% [0.98, 2.16] | 3.57% [2.63, 4.60] |
| Validator, knows the gaps | 1.60% [0.96, 2.37] | 0.93% [0.44, 1.49] | 1.17% [0.69, 1.69] | 0.74% [0.32, 1.22] | 1.60% [1.07, 2.13] | 4.45% [3.32, 5.60] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.06% [0.00, 0.20] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 1,216 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.08] | 0.00% [0.00, 0.00] | 3.35% [2.66, 4.08] |
| Passive observer, knows the gaps | 0.33% [0.16, 0.54] | 0.71% [0.47, 0.97] | 1.86% [1.41, 2.35] | 2.49% [2.00, 3.01] | 3.56% [2.83, 4.41] | 12.44% [11.15, 13.78] |
| Observer of every link | 0.58% [0.34, 0.83] | 0.82% [0.51, 1.17] | 2.08% [1.58, 2.67] | 2.80% [2.21, 3.43] | 4.63% [3.95, 5.37] | 12.47% [11.19, 13.89] |
| Validator | 0.96% [0.64, 1.29] | 0.66% [0.37, 0.97] | 0.71% [0.44, 0.97] | 0.93% [0.67, 1.23] | 2.03% [1.59, 2.48] | 6.50% [5.65, 7.31] |
| Validator, knows the gaps | 1.86% [1.40, 2.32] | 1.73% [1.26, 2.24] | 2.22% [1.76, 2.70] | 2.88% [2.26, 3.46] | 4.74% [4.05, 5.45] | 12.33% [10.98, 13.71] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.11% [0.03, 0.22] | 3.35% [2.68, 4.06] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.05% [0.00, 0.14] | 0.14% [0.03, 0.30] | 3.49% [2.77, 4.23] |

Records known to share a device. Devices: missed 2% to 10%, 1,322 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.48% [0.16, 0.83] | 0.81% [0.42, 1.27] | 2.40% [1.78, 3.06] | 6.61% [5.66, 7.65] | 18.65% [17.38, 20.01] | 50.30% [48.37, 52.12] |
| Passive observer, knows the gaps | 5.95% [5.09, 6.87] | 9.05% [8.01, 10.11] | 16.16% [14.87, 17.47] | 24.21% [22.74, 25.67] | 41.24% [39.37, 43.17] | 74.31% [72.50, 76.19] |
| Observer of every link | 6.43% [5.69, 7.14] | 9.91% [8.90, 10.93] | 16.41% [15.28, 17.68] | 25.49% [23.91, 27.19] | 41.52% [39.58, 43.47] | 73.95% [72.05, 75.85] |
| Validator | 2.90% [2.30, 3.54] | 3.15% [2.64, 3.75] | 4.21% [3.49, 4.92] | 6.96% [6.13, 7.85] | 16.60% [15.44, 17.79] | 39.41% [37.59, 41.27] |
| Validator, knows the gaps | 6.53% [5.74, 7.36] | 9.23% [8.25, 10.17] | 15.43% [14.05, 16.89] | 22.77% [21.29, 24.30] | 36.29% [34.74, 37.80] | 67.31% [65.14, 69.32] |
| Content channel server | 0.43% [0.16, 0.76] | 0.81% [0.43, 1.23] | 2.22% [1.66, 2.81] | 6.71% [5.85, 7.62] | 18.80% [17.37, 20.29] | 51.99% [50.06, 53.91] |
| Second relay, reads the marks | 0.33% [0.08, 0.61] | 0.76% [0.41, 1.16] | 2.19% [1.66, 2.79] | 6.48% [5.60, 7.45] | 18.47% [16.96, 20.04] | 50.89% [48.97, 52.96] |

Records known to share a device. Devices: missed over 10%, 462 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 25.90% [23.89, 28.00] | 30.01% [27.57, 32.46] | 39.25% [36.03, 42.44] | 52.24% [48.73, 55.82] | 71.72% [68.55, 74.94] | 92.56% [90.59, 94.32] |
| Passive observer, knows the gaps | 24.46% [22.10, 27.06] | 31.96% [29.06, 34.72] | 49.13% [46.30, 52.13] | 70.42% [67.62, 73.15] | 88.82% [86.94, 90.65] | 98.51% [97.74, 99.19] |
| Observer of every link | 24.75% [22.25, 27.17] | 28.72% [26.26, 31.47] | 48.99% [46.40, 51.72] | 67.89% [65.19, 70.58] | 85.71% [83.51, 87.96] | 97.84% [96.77, 98.74] |
| Validator | 14.50% [12.75, 16.33] | 19.55% [17.52, 21.74] | 30.38% [27.88, 32.81] | 41.85% [38.76, 45.12] | 62.41% [59.66, 65.44] | 88.32% [86.36, 90.26] |
| Validator, knows the gaps | 19.12% [16.97, 21.20] | 30.38% [27.77, 33.11] | 48.27% [45.52, 51.28] | 67.53% [65.07, 70.21] | 85.43% [82.97, 87.73] | 97.84% [96.70, 98.82] |
| Content channel server | 25.32% [23.37, 27.57] | 29.29% [27.21, 31.61] | 40.62% [37.90, 43.38] | 54.91% [51.35, 58.25] | 71.14% [67.99, 74.22] | 94.49% [93.00, 95.89] |
| Second relay, reads the marks | 26.12% [24.10, 28.42] | 29.87% [27.57, 32.30] | 40.62% [37.81, 43.90] | 53.97% [50.56, 57.43] | 70.63% [67.69, 73.92] | 93.30% [91.44, 95.02] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 3000 | 2.99 | 1.26 | 913 | 67 / 54 / 140 / 2005 | 23 | 11.96% |
| top 1% | 9 | 25.01 | 1.26 | 910 | 276 / 111 / 1075 / 2005 | 234 | 71.28% |
| top 5% | 95 | 14.63 | 1.27 | 918 | 107 / 56 / 348 / 2005 | 64 | 31.82% |
| other 95% | 2905 | 2.61 | 1.26 | 913 | 60 / 53 / 93 / 1246 | 16 | 8.33% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 0.9 | 7.7 | 8.6 | 15 | 6.4 | 2.6 | 25.7 |
| content | 1.8 | 15.3 | 8.5 | 45 | 6.4 | 2.6 | 20.1 |

Devices by the share of bundles missed: never missed 18.00%, missed under 2% 40.53%, missed 2% to 10% 44.07%, missed over 10% 15.40%.

Largest queue at a second relay at the daily mark: 974 packets, released in batches of up to 17, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 1,075 (0.07%). Devices that take more than the 768 captures a day they can send: 0.03%. Every-link observer, correlation with the true captures per bundle: 0.28.

Per run: 3.1 s to simulate, 11.9 s to score, 0.72 GB peak.

## H2_off5_7d, 100 devices

delay setting off, offline 5% of the time, 7 days. 0 system decoys, 100 runs, 5,020,179 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.31% [0.00, 7.79] | 0.84% [0.01, 2.20] | 1.08% [0.93, 1.23] | 1.04% [0.84, 1.28] | 1.04% [0.85, 1.31] |
| Passive observer, knows the gaps | pass | 0.74% [0.50, 1.00] | 1.31% [1.01, 1.71] | 3.51% [3.41, 3.61] | 3.12% [3.04, 3.21] | 3.14% [3.05, 3.23] |
| Observer of every link | pass | 0.70% [0.47, 0.94] | 1.50% [1.10, 1.94] | 3.51% [3.41, 3.61] | 3.16% [3.06, 3.25] | 3.17% [3.07, 3.26] |
| Validator | pass | 1.08% [0.95, 1.20] | 1.11% [1.05, 1.16] | 1.11% [1.09, 1.12] | 1.11% [1.09, 1.12] | 1.11% [1.09, 1.12] |
| Validator, knows the gaps | pass | 0.98% [0.71, 1.26] | 1.41% [1.20, 1.65] | 3.46% [3.38, 3.54] | 3.10% [3.04, 3.16] | 3.11% [3.05, 3.18] |
| Content channel server | undecided | 2.36% [0.00, 7.64] | 0.85% [0.01, 2.19] | 1.12% [0.96, 1.28] | 1.07% [0.87, 1.32] | 1.07% [0.86, 1.31] |
| Second relay, reads the marks | pass | 1.05% [0.88, 1.25] | 1.05% [0.99, 1.11] | 1.08% [1.07, 1.09] | 1.07% [1.06, 1.09] | 1.07% [1.06, 1.09] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 5,020,179 | 0.498 | 0.018 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 5,020,179 | 0.670 | 0.084 | 0 (0) | 0 (0.00%) |
| Observer of every link | 5,020,179 | 0.644 | 0.106 | 0 (0) | 0 (0.00%) |
| Validator | 5,020,179 | 0.506 | 0.024 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 5,020,179 | 0.666 | 0.108 | 0 (0) | 0 (0.00%) |
| Content channel server | 10,040,358 | 0.499 | 0.018 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 15,060,537 | 0.506 | 0.018 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 10,000 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.39% [1.31, 1.46] | 1.66% [1.57, 1.75] | 2.90% [2.75, 3.04] | 5.28% [5.01, 5.55] | 10.87% [10.40, 11.32] | 26.89% [26.14, 27.63] |
| Passive observer, knows the gaps | 3.53% [3.33, 3.73] | 5.63% [5.37, 5.90] | 9.32% [9.00, 9.62] | 15.10% [14.65, 15.58] | 24.81% [24.23, 25.48] | 43.46% [42.57, 44.41] |
| Observer of every link | 3.89% [3.68, 4.11] | 5.56% [5.27, 5.83] | 9.04% [8.71, 9.39] | 14.52% [14.09, 14.97] | 24.68% [24.06, 25.32] | 43.11% [42.29, 43.90] |
| Validator | 1.27% [1.14, 1.40] | 1.55% [1.41, 1.68] | 2.51% [2.37, 2.66] | 4.59% [4.35, 4.83] | 9.81% [9.40, 10.23] | 23.60% [23.00, 24.26] |
| Validator, knows the gaps | 3.54% [3.34, 3.75] | 5.56% [5.30, 5.79] | 8.74% [8.45, 9.04] | 13.84% [13.36, 14.30] | 23.00% [22.38, 23.61] | 40.04% [39.20, 40.87] |
| Content channel server | 1.31% [1.24, 1.39] | 1.65% [1.57, 1.73] | 2.95% [2.78, 3.10] | 5.57% [5.30, 5.85] | 11.27% [10.81, 11.72] | 28.16% [27.43, 28.91] |
| Second relay, reads the marks | 1.28% [1.21, 1.35] | 1.75% [1.65, 1.85] | 2.92% [2.78, 3.07] | 5.41% [5.19, 5.62] | 10.86% [10.43, 11.29] | 26.88% [26.17, 27.66] |

Records known to share a device. Devices: top 1%, 47 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 2.13% [0.00, 6.90] | 2.13% [0.00, 7.02] | 0.71% [0.00, 2.38] | 4.96% [0.67, 10.69] | 9.22% [2.96, 16.28] | 30.50% [18.60, 41.88] |
| Passive observer, knows the gaps | 0.71% [0.00, 2.34] | 0.00% [0.00, 0.00] | 1.42% [0.00, 3.79] | 2.84% [0.00, 6.95] | 9.22% [3.70, 15.65] | 23.40% [14.53, 33.33] |
| Observer of every link | 2.84% [0.00, 6.50] | 1.42% [0.00, 3.57] | 2.84% [0.67, 5.67] | 3.55% [0.83, 6.92] | 6.38% [2.78, 10.42] | 23.40% [13.33, 34.11] |
| Validator | 0.71% [0.00, 2.50] | 1.42% [0.00, 4.55] | 0.00% [0.00, 0.00] | 2.84% [0.67, 5.75] | 7.09% [2.02, 13.77] | 24.11% [13.89, 35.42] |
| Validator, knows the gaps | 1.42% [0.00, 3.70] | 2.13% [0.00, 4.86] | 2.84% [0.65, 5.56] | 4.26% [0.88, 7.84] | 9.93% [4.02, 16.67] | 21.99% [13.33, 31.71] |
| Content channel server | 2.13% [0.00, 7.14] | 2.13% [0.00, 6.67] | 2.13% [0.00, 7.02] | 2.84% [0.00, 7.97] | 10.64% [4.32, 18.18] | 26.95% [16.05, 37.98] |
| Second relay, reads the marks | 1.42% [0.00, 4.65] | 2.13% [0.00, 6.67] | 2.13% [0.00, 7.14] | 4.26% [0.71, 9.52] | 6.38% [0.88, 13.58] | 24.11% [14.41, 33.92] |

Records known to share a device. Devices: top 5%, 346 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.93% [0.69, 3.31] | 2.22% [0.97, 3.69] | 2.99% [1.64, 4.55] | 5.01% [3.00, 7.14] | 10.60% [7.87, 13.70] | 27.65% [22.88, 32.31] |
| Passive observer, knows the gaps | 1.35% [0.68, 2.09] | 2.02% [1.10, 3.09] | 2.99% [1.89, 4.22] | 4.91% [3.13, 6.80] | 10.50% [7.94, 13.11] | 28.13% [24.02, 32.26] |
| Observer of every link | 2.02% [1.07, 3.08] | 2.02% [1.16, 2.97] | 3.66% [2.63, 4.77] | 4.82% [3.44, 6.31] | 10.21% [7.85, 12.67] | 26.97% [22.87, 31.33] |
| Validator | 1.16% [0.55, 1.87] | 1.45% [0.67, 2.33] | 2.70% [1.33, 4.16] | 4.82% [3.15, 6.55] | 9.73% [7.25, 12.45] | 25.14% [20.97, 29.39] |
| Validator, knows the gaps | 1.73% [0.83, 2.72] | 2.99% [1.98, 4.06] | 2.31% [1.45, 3.28] | 5.68% [4.06, 7.43] | 10.31% [7.90, 12.92] | 24.76% [20.80, 28.80] |
| Content channel server | 1.83% [0.63, 3.23] | 2.02% [0.80, 3.46] | 2.70% [1.36, 4.24] | 5.59% [3.30, 8.14] | 11.66% [8.56, 14.83] | 28.13% [23.49, 32.76] |
| Second relay, reads the marks | 1.64% [0.58, 2.81] | 2.31% [1.01, 3.87] | 3.37% [1.84, 5.19] | 6.45% [4.19, 8.72] | 10.69% [7.78, 13.55] | 27.84% [23.43, 32.16] |

Records known to share a device. Devices: other 95%, 9,654 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.37% [1.28, 1.46] | 1.64% [1.53, 1.75] | 2.89% [2.73, 3.04] | 5.29% [5.01, 5.57] | 10.88% [10.42, 11.32] | 26.86% [26.09, 27.68] |
| Passive observer, knows the gaps | 3.61% [3.40, 3.82] | 5.76% [5.49, 6.03] | 9.54% [9.19, 9.89] | 15.47% [14.98, 15.96] | 25.33% [24.65, 25.97] | 44.02% [43.09, 44.98] |
| Observer of every link | 3.96% [3.73, 4.20] | 5.68% [5.40, 5.97] | 9.23% [8.88, 9.57] | 14.87% [14.40, 15.36] | 25.20% [24.52, 25.89] | 43.70% [42.82, 44.54] |
| Validator | 1.27% [1.13, 1.42] | 1.55% [1.40, 1.70] | 2.51% [2.36, 2.66] | 4.58% [4.32, 4.83] | 9.81% [9.38, 10.25] | 23.54% [22.86, 24.22] |
| Validator, knows the gaps | 3.60% [3.39, 3.82] | 5.65% [5.38, 5.91] | 8.97% [8.66, 9.28] | 14.13% [13.64, 14.62] | 23.46% [22.80, 24.12] | 40.60% [39.74, 41.54] |
| Content channel server | 1.29% [1.21, 1.38] | 1.64% [1.55, 1.73] | 2.96% [2.78, 3.13] | 5.57% [5.27, 5.87] | 11.26% [10.79, 11.73] | 28.16% [27.34, 28.96] |
| Second relay, reads the marks | 1.26% [1.18, 1.35] | 1.73% [1.61, 1.85] | 2.91% [2.76, 3.06] | 5.37% [5.13, 5.60] | 10.86% [10.41, 11.32] | 26.85% [26.06, 27.60] |

Records known to share a device. Devices: never missed, 1,880 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.05% [0.00, 0.12] | 0.07% [0.02, 0.14] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.05] | 0.12% [0.04, 0.21] | 0.53% [0.33, 0.75] |
| Validator, knows the gaps | 0.11% [0.04, 0.19] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.04% [0.00, 0.09] | 0.04% [0.00, 0.09] | 0.69% [0.48, 0.90] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 4,010 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.14% [0.08, 0.20] |
| Passive observer, knows the gaps | 0.25% [0.17, 0.33] | 0.40% [0.28, 0.52] | 0.66% [0.52, 0.80] | 0.73% [0.58, 0.89] | 1.38% [1.15, 1.61] | 4.74% [4.22, 5.27] |
| Observer of every link | 0.32% [0.22, 0.45] | 0.51% [0.40, 0.62] | 0.59% [0.45, 0.73] | 0.89% [0.72, 1.07] | 1.64% [1.37, 1.92] | 5.01% [4.51, 5.53] |
| Validator | 0.11% [0.06, 0.17] | 0.08% [0.03, 0.13] | 0.02% [0.00, 0.06] | 0.04% [0.01, 0.08] | 0.21% [0.12, 0.29] | 1.15% [0.95, 1.36] |
| Validator, knows the gaps | 0.42% [0.32, 0.52] | 0.45% [0.33, 0.58] | 0.47% [0.35, 0.59] | 0.43% [0.33, 0.55] | 0.98% [0.80, 1.16] | 4.11% [3.70, 4.51] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.09% [0.04, 0.15] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.14% [0.08, 0.22] |

Records known to share a device. Devices: missed 2% to 10%, 4,324 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.05] | 0.45% [0.33, 0.57] | 4.93% [4.50, 5.36] | 28.77% [27.83, 29.71] |
| Passive observer, knows the gaps | 2.96% [2.65, 3.28] | 4.30% [3.99, 4.61] | 6.95% [6.51, 7.38] | 12.10% [11.45, 12.76] | 24.61% [23.79, 25.42] | 58.17% [56.98, 59.36] |
| Observer of every link | 3.28% [2.98, 3.60] | 4.76% [4.37, 5.13] | 6.80% [6.39, 7.18] | 12.06% [11.59, 12.58] | 24.61% [23.85, 25.36] | 57.25% [56.10, 58.37] |
| Validator | 0.44% [0.33, 0.55] | 0.35% [0.25, 0.45] | 0.59% [0.46, 0.73] | 1.42% [1.21, 1.63] | 4.71% [4.35, 5.08] | 22.19% [21.30, 23.07] |
| Validator, knows the gaps | 3.09% [2.79, 3.40] | 4.37% [4.03, 4.73] | 5.94% [5.49, 6.41] | 10.28% [9.75, 10.85] | 21.57% [20.82, 22.33] | 51.31% [50.27, 52.36] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.04] | 0.50% [0.37, 0.65] | 4.54% [4.13, 4.97] | 30.91% [29.92, 31.94] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.01, 0.06] | 0.56% [0.40, 0.74] | 4.88% [4.46, 5.29] | 28.77% [27.85, 29.72] |

Records known to share a device. Devices: missed over 10%, 1,666 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 8.34% [7.80, 8.91] | 9.96% [9.28, 10.70] | 17.33% [16.28, 18.45] | 30.49% [28.72, 32.22] | 52.44% [50.37, 54.53] | 86.28% [84.98, 87.59] |
| Passive observer, knows the gaps | 12.91% [12.17, 13.70] | 21.69% [20.53, 22.96] | 36.31% [34.94, 37.71] | 57.48% [56.00, 59.01] | 81.77% [80.28, 83.22] | 98.31% [97.91, 98.67] |
| Observer of every link | 14.05% [13.11, 15.02] | 19.79% [18.60, 20.95] | 35.17% [33.76, 36.73] | 53.72% [52.12, 55.35] | 80.35% [78.93, 81.74] | 97.94% [97.47, 98.36] |
| Validator | 6.20% [5.47, 6.92] | 8.18% [7.36, 9.04] | 13.49% [12.56, 14.50] | 23.75% [22.51, 25.14] | 46.15% [44.15, 48.11] | 81.22% [79.87, 82.64] |
| Validator, knows the gaps | 12.22% [11.43, 13.03] | 20.93% [19.94, 22.05] | 35.93% [34.41, 37.50] | 55.32% [53.64, 56.98] | 79.75% [78.33, 81.13] | 97.17% [96.62, 97.67] |
| Content channel server | 7.88% [7.31, 8.50] | 9.90% [9.25, 10.59] | 17.65% [16.55, 18.81] | 32.13% [30.54, 33.88] | 55.87% [54.00, 57.85] | 88.48% [87.40, 89.55] |
| Second relay, reads the marks | 7.66% [7.12, 8.26] | 10.50% [9.76, 11.31] | 17.47% [16.49, 18.50] | 30.99% [29.65, 32.53] | 52.52% [50.56, 54.59] | 86.24% [84.90, 87.54] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 10000 | 3.00 | 1.26 | 911 | 85 / 54 / 185 / 5817 | 41 | 13.60% |
| top 1% | 47 | 28.33 | 1.27 | 917 | 607 / 198 / 2501 / 5817 | 564 | 77.85% |
| top 5% | 346 | 15.65 | 1.27 | 916 | 202 / 59 / 883 / 5817 | 158 | 37.67% |
| other 95% | 9654 | 2.54 | 1.26 | 911 | 60 / 53 / 96 / 1236 | 16 | 8.42% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 3.0 | 25.0 | 8.4 | 15 | 6.4 | 2.6 | 16.5 |
| content | 6.0 | 50.0 | 8.4 | 45 | 6.4 | 2.6 | 13.8 |

Devices by the share of bundles missed: never missed 18.80%, missed under 2% 40.10%, missed 2% to 10% 43.24%, missed over 10% 16.66%.

Largest queue at a second relay at the daily mark: 3,083 packets, released in batches of up to 52, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 20,835 (0.41%). Devices that take more than the 768 captures a day they can send: 0.12%. Every-link observer, correlation with the true captures per bundle: 0.24.

Per run: 11.3 s to simulate, 25.0 s to score, 2.20 GB peak.

## H2_off5_7d, 300 devices

delay setting off, offline 5% of the time, 7 days. 0 system decoys, 30 runs, 4,529,131 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | 0.05% [0.00, 0.15] | 0.20% [0.15, 0.24] | 0.17% [0.13, 0.21] | 0.17% [0.13, 0.21] |
| Passive observer, knows the gaps | pass | 0.36% [0.24, 0.49] | 0.60% [0.54, 0.66] | 1.82% [1.78, 1.86] | 1.60% [1.57, 1.63] | 1.61% [1.57, 1.64] |
| Observer of every link | pass | 0.47% [0.26, 0.80] | 0.63% [0.55, 0.73] | 1.79% [1.75, 1.83] | 1.57% [1.54, 1.61] | 1.58% [1.55, 1.61] |
| Validator | pass | 0.40% [0.34, 0.47] | 0.37% [0.34, 0.40] | 0.37% [0.37, 0.38] | 0.37% [0.36, 0.38] | 0.37% [0.36, 0.38] |
| Validator, knows the gaps | pass | 0.37% [0.27, 0.49] | 0.59% [0.52, 0.66] | 1.80% [1.76, 1.84] | 1.58% [1.54, 1.61] | 1.58% [1.55, 1.61] |
| Content channel server | pass | 0.00% [0.00, 0.00] | 0.04% [0.00, 0.12] | 0.20% [0.16, 0.25] | 0.17% [0.13, 0.22] | 0.17% [0.13, 0.21] |
| Second relay, reads the marks | pass | 0.39% [0.33, 0.45] | 0.37% [0.34, 0.39] | 0.35% [0.34, 0.35] | 0.35% [0.35, 0.36] | 0.35% [0.35, 0.36] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 4,529,131 | 0.511 | 0.006 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 4,529,131 | 0.603 | 0.032 | 0 (0) | 0 (0.00%) |
| Observer of every link | 4,529,131 | 0.549 | 0.038 | 0 (0) | 0 (0.00%) |
| Validator | 4,529,131 | 0.504 | 0.008 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 4,529,131 | 0.600 | 0.038 | 0 (0) | 0 (0.00%) |
| Content channel server | 9,058,262 | 0.511 | 0.006 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 13,587,393 | 0.505 | 0.006 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 9,000 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.42% [0.37, 0.47] | 0.61% [0.54, 0.69] | 1.18% [1.09, 1.29] | 2.57% [2.39, 2.76] | 6.38% [5.94, 6.81] | 19.20% [18.30, 20.02] |
| Passive observer, knows the gaps | 2.16% [1.99, 2.33] | 2.85% [2.66, 3.06] | 5.24% [4.96, 5.50] | 9.72% [9.28, 10.14] | 18.08% [17.41, 18.72] | 35.95% [35.05, 36.78] |
| Observer of every link | 2.01% [1.89, 2.14] | 2.77% [2.55, 2.98] | 5.13% [4.87, 5.39] | 9.30% [8.88, 9.69] | 17.96% [17.22, 18.64] | 35.71% [34.77, 36.64] |
| Validator | 0.50% [0.43, 0.59] | 0.54% [0.45, 0.63] | 0.98% [0.87, 1.09] | 2.34% [2.18, 2.53] | 5.63% [5.34, 5.94] | 17.13% [16.47, 17.84] |
| Validator, knows the gaps | 2.01% [1.86, 2.17] | 2.74% [2.55, 2.94] | 5.27% [5.07, 5.49] | 9.38% [8.97, 9.76] | 16.67% [16.02, 17.28] | 33.04% [32.18, 33.88] |
| Content channel server | 0.50% [0.45, 0.55] | 0.61% [0.54, 0.67] | 1.27% [1.16, 1.39] | 2.67% [2.47, 2.87] | 6.65% [6.22, 7.07] | 20.31% [19.45, 21.09] |
| Second relay, reads the marks | 0.46% [0.41, 0.51] | 0.61% [0.54, 0.68] | 1.29% [1.14, 1.41] | 2.62% [2.42, 2.81] | 6.56% [6.21, 6.91] | 19.36% [18.54, 20.21] |

Records known to share a device. Devices: top 1%, 49 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 3.40% [0.00, 7.69] | 20.41% [10.57, 30.50] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.68% [0.00, 2.17] | 0.68% [0.00, 2.18] | 2.72% [0.00, 6.29] | 6.12% [1.48, 11.90] | 12.93% [6.00, 20.14] |
| Observer of every link | 0.68% [0.00, 2.22] | 0.00% [0.00, 0.00] | 0.68% [0.00, 2.38] | 0.00% [0.00, 0.00] | 2.04% [0.00, 5.46] | 15.65% [8.16, 24.12] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.68% [0.00, 2.33] | 8.84% [3.51, 15.28] | 16.33% [7.50, 26.67] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 1.36% [0.00, 3.55] | 1.36% [0.00, 4.35] | 4.76% [1.52, 8.33] | 15.65% [7.33, 25.44] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.68% [0.00, 2.22] | 2.72% [0.00, 6.95] | 23.81% [13.07, 35.38] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 1.36% [0.00, 4.55] | 3.40% [0.00, 8.70] | 24.49% [13.33, 36.54] |

Records known to share a device. Devices: top 5%, 320 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.10% [0.00, 0.32] | 0.42% [0.00, 0.97] | 1.98% [0.93, 3.22] | 6.46% [4.30, 8.93] | 21.67% [17.43, 26.08] |
| Passive observer, knows the gaps | 0.52% [0.11, 0.98] | 1.46% [0.81, 2.20] | 1.04% [0.41, 1.78] | 3.54% [2.12, 5.04] | 6.35% [5.05, 7.64] | 23.65% [19.84, 27.78] |
| Observer of every link | 1.04% [0.31, 1.97] | 0.83% [0.40, 1.32] | 1.35% [0.72, 2.06] | 1.77% [0.90, 2.81] | 6.25% [4.27, 8.49] | 22.29% [19.29, 25.72] |
| Validator | 0.21% [0.00, 0.51] | 0.21% [0.00, 0.53] | 0.31% [0.00, 0.70] | 1.88% [0.74, 3.22] | 6.67% [4.82, 8.69] | 20.21% [16.61, 24.10] |
| Validator, knows the gaps | 0.83% [0.31, 1.40] | 0.73% [0.22, 1.29] | 1.46% [0.79, 2.19] | 2.81% [1.76, 3.97] | 6.25% [4.64, 7.96] | 21.04% [17.34, 24.90] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.52% [0.10, 1.06] | 2.08% [0.88, 3.56] | 6.35% [4.30, 8.54] | 25.00% [20.62, 29.90] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.73% [0.21, 1.41] | 2.08% [0.88, 3.49] | 6.98% [4.91, 9.13] | 24.69% [20.98, 28.44] |

Records known to share a device. Devices: other 95%, 8,680 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.43% [0.38, 0.48] | 0.63% [0.56, 0.70] | 1.21% [1.12, 1.31] | 2.59% [2.41, 2.80] | 6.38% [5.94, 6.82] | 19.10% [18.19, 19.93] |
| Passive observer, knows the gaps | 2.22% [2.04, 2.40] | 2.90% [2.70, 3.10] | 5.39% [5.13, 5.66] | 9.95% [9.53, 10.35] | 18.51% [17.82, 19.13] | 36.42% [35.51, 37.21] |
| Observer of every link | 2.05% [1.90, 2.19] | 2.84% [2.59, 3.07] | 5.26% [5.02, 5.52] | 9.57% [9.16, 9.98] | 18.39% [17.69, 19.06] | 36.21% [35.26, 37.12] |
| Validator | 0.51% [0.43, 0.61] | 0.55% [0.46, 0.65] | 1.00% [0.89, 1.11] | 2.36% [2.18, 2.55] | 5.59% [5.32, 5.89] | 17.02% [16.30, 17.70] |
| Validator, knows the gaps | 2.05% [1.88, 2.22] | 2.82% [2.63, 3.03] | 5.41% [5.19, 5.64] | 9.62% [9.20, 10.05] | 17.06% [16.36, 17.67] | 33.49% [32.65, 34.27] |
| Content channel server | 0.52% [0.47, 0.57] | 0.63% [0.56, 0.69] | 1.30% [1.18, 1.41] | 2.69% [2.50, 2.89] | 6.66% [6.27, 7.09] | 20.14% [19.33, 20.89] |
| Second relay, reads the marks | 0.48% [0.43, 0.52] | 0.63% [0.56, 0.71] | 1.31% [1.17, 1.45] | 2.64% [2.45, 2.84] | 6.54% [6.21, 6.88] | 19.15% [18.36, 19.95] |

Records known to share a device. Devices: never missed, 1,630 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.02% [0.00, 0.06] | 0.02% [0.00, 0.06] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.06] | 0.13% [0.04, 0.22] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 3,573 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.17% [0.09, 0.24] | 0.13% [0.06, 0.21] | 0.20% [0.09, 0.33] | 0.19% [0.10, 0.29] | 0.44% [0.29, 0.61] | 1.90% [1.58, 2.24] |
| Observer of every link | 0.18% [0.08, 0.28] | 0.19% [0.08, 0.31] | 0.15% [0.08, 0.23] | 0.25% [0.17, 0.34] | 0.51% [0.37, 0.65] | 2.27% [1.96, 2.60] |
| Validator | 0.03% [0.00, 0.06] | 0.01% [0.00, 0.03] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.05] | 0.23% [0.15, 0.31] |
| Validator, knows the gaps | 0.13% [0.06, 0.22] | 0.17% [0.09, 0.24] | 0.07% [0.03, 0.11] | 0.14% [0.09, 0.20] | 0.28% [0.19, 0.38] | 1.61% [1.37, 1.88] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed 2% to 10%, 4,005 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.05] | 0.98% [0.74, 1.24] | 14.95% [14.18, 15.68] |
| Passive observer, knows the gaps | 1.69% [1.41, 1.97] | 1.79% [1.46, 2.13] | 2.37% [2.05, 2.70] | 5.50% [5.15, 5.85] | 14.14% [13.36, 14.91] | 44.75% [43.55, 45.95] |
| Observer of every link | 1.54% [1.35, 1.73] | 1.83% [1.65, 2.02] | 2.70% [2.47, 2.94] | 5.59% [5.15, 6.02] | 14.54% [13.86, 15.28] | 44.12% [42.90, 45.37] |
| Validator | 0.12% [0.07, 0.19] | 0.03% [0.01, 0.07] | 0.05% [0.01, 0.10] | 0.26% [0.17, 0.35] | 1.42% [1.22, 1.64] | 12.18% [11.52, 12.91] |
| Validator, knows the gaps | 1.51% [1.30, 1.74] | 1.68% [1.52, 1.85] | 2.42% [2.18, 2.66] | 4.84% [4.53, 5.16] | 12.07% [11.49, 12.62] | 39.05% [37.90, 40.26] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.04] | 0.92% [0.70, 1.15] | 16.48% [15.63, 17.39] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.06] | 0.99% [0.77, 1.21] | 15.29% [14.66, 15.95] |

Records known to share a device. Devices: missed over 10%, 1,422 of them.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 2.65% [2.29, 3.05] | 3.89% [3.36, 4.44] | 7.48% [6.82, 8.21] | 16.20% [15.01, 17.46] | 37.60% [35.01, 40.06] | 79.40% [77.35, 81.39] |
| Passive observer, knows the gaps | 8.49% [7.64, 9.45] | 12.68% [11.38, 14.03] | 25.97% [24.52, 27.58] | 45.55% [43.40, 47.46] | 73.47% [71.87, 74.98] | 96.84% [96.34, 97.33] |
| Observer of every link | 7.97% [7.33, 8.69] | 11.88% [10.93, 12.89] | 24.47% [23.40, 25.52] | 42.45% [41.29, 43.69] | 71.38% [69.94, 72.80] | 96.12% [95.54, 96.76] |
| Validator | 2.77% [2.31, 3.26] | 3.31% [2.79, 3.84] | 6.05% [5.39, 6.74] | 14.11% [13.05, 15.22] | 31.60% [30.14, 33.21] | 73.53% [71.71, 75.53] |
| Validator, knows the gaps | 8.13% [7.37, 8.92] | 12.21% [11.24, 13.25] | 26.39% [25.08, 27.75] | 45.38% [43.74, 47.05] | 70.80% [69.28, 72.30] | 95.17% [94.52, 95.90] |
| Content channel server | 3.16% [2.79, 3.55] | 3.84% [3.43, 4.30] | 8.04% [7.32, 8.83] | 16.85% [15.74, 17.90] | 39.50% [37.23, 41.83] | 82.15% [80.21, 84.01] |
| Second relay, reads the marks | 2.91% [2.59, 3.23] | 3.87% [3.37, 4.35] | 8.13% [7.29, 8.97] | 16.50% [15.31, 17.69] | 38.71% [36.32, 40.93] | 79.42% [77.44, 81.26] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 9000 | 3.00 | 1.26 | 911 | 75 / 54 / 179 / 3150 | 31 | 13.67% |
| top 1% | 49 | 25.70 | 1.26 | 911 | 325 / 140 / 1462 / 3150 | 281 | 73.74% |
| top 5% | 320 | 15.63 | 1.26 | 911 | 141 / 58 / 509 / 3150 | 98 | 36.96% |
| other 95% | 8680 | 2.54 | 1.26 | 911 | 60 / 53 / 96 / 1275 | 16 | 8.43% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 8.9 | 73.9 | 8.3 | 15 | 6.3 | 2.6 | 12.5 |
| content | 17.9 | 148.0 | 8.3 | 30 | 6.3 | 2.6 | 11.1 |

Devices by the share of bundles missed: never missed 18.11%, missed under 2% 39.70%, missed 2% to 10% 44.50%, missed over 10% 15.80%.

Largest queue at a second relay at the daily mark: 9,016 packets, released in batches of up to 151, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 7,165 (0.16%). Devices that take more than the 768 captures a day they can send: 0.07%. Every-link observer, correlation with the true captures per bundle: 0.22.

Per run: 22.5 s to simulate, 41.4 s to score, 6.09 GB peak.

## H2_delay_off5_7d, 30 devices

delay setting on, offline 5%, 7 days. 0 system decoys, 100 runs, 1,391,190 records. A plain guess: 3.33%. Pass bar for the top 1%: 16.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | 4.20% [1.36, 8.19] | 3.06% [2.72, 3.43] | 3.17% [2.78, 3.60] | 3.18% [2.80, 3.57] |
| Passive observer, knows the gaps | pass | 0.87% [0.00, 2.95] | 3.39% [1.99, 4.98] | 3.57% [3.30, 3.84] | 3.56% [3.29, 3.83] | 3.68% [3.42, 3.94] |
| Observer of every link | pass | 0.87% [0.00, 3.03] | 4.05% [1.58, 7.17] | 3.58% [3.25, 3.91] | 3.62% [3.25, 3.98] | 3.70% [3.37, 4.05] |
| Validator | pass | 2.32% [0.93, 4.33] | 4.16% [3.34, 5.05] | 3.46% [3.33, 3.57] | 3.52% [3.40, 3.64] | 3.55% [3.44, 3.66] |
| Validator, knows the gaps | pass | 2.22% [0.84, 4.26] | 3.44% [2.66, 4.31] | 3.66% [3.52, 3.79] | 3.64% [3.50, 3.77] | 3.70% [3.58, 3.81] |
| Content channel server | pass | 0.00% [0.00, 0.00] | 4.20% [1.21, 7.55] | 3.06% [2.72, 3.42] | 3.17% [2.76, 3.59] | 3.17% [2.78, 3.59] |
| Second relay, reads the marks | pass | 3.35% [1.88, 4.80] | 3.80% [3.25, 4.35] | 3.36% [3.27, 3.46] | 3.40% [3.32, 3.49] | 3.43% [3.35, 3.50] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 1,391,190 | 0.468 | 0.067 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 1,391,190 | 0.516 | 0.079 | 0 (0) | 0 (0.00%) |
| Observer of every link | 1,391,190 | 0.513 | 0.081 | 0 (0) | 0 (0.00%) |
| Validator | 1,391,190 | 0.507 | 0.149 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 1,391,190 | 0.514 | 0.149 | 0 (0) | 0 (0.00%) |
| Content channel server | 2,782,380 | 0.468 | 0.067 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 4,173,570 | 0.501 | 0.136 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 3,000 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 3.62% [3.33, 3.91] | 3.38% [3.01, 3.76] | 3.76% [3.40, 4.13] | 3.64% [3.31, 3.96] | 4.11% [3.76, 4.45] | 3.95% [3.55, 4.35] |
| Passive observer, knows the gaps | 3.77% [3.37, 4.17] | 3.72% [3.41, 4.04] | 3.77% [3.41, 4.11] | 4.16% [3.78, 4.56] | 4.47% [4.10, 4.86] | 4.63% [4.17, 5.11] |
| Observer of every link | 3.51% [3.13, 3.89] | 3.96% [3.61, 4.30] | 4.06% [3.68, 4.43] | 4.18% [3.79, 4.60] | 4.81% [4.40, 5.23] | 5.10% [4.72, 5.50] |
| Validator | 3.64% [3.34, 3.96] | 3.71% [3.36, 4.09] | 3.80% [3.43, 4.19] | 4.44% [4.04, 4.87] | 5.00% [4.57, 5.43] | 4.98% [4.58, 5.40] |
| Validator, knows the gaps | 4.00% [3.61, 4.40] | 4.29% [3.88, 4.71] | 4.53% [4.13, 4.92] | 4.76% [4.36, 5.19] | 5.15% [4.73, 5.60] | 6.10% [5.57, 6.61] |
| Content channel server | 3.32% [2.99, 3.66] | 3.22% [2.91, 3.54] | 3.51% [3.19, 3.84] | 3.98% [3.63, 4.32] | 3.83% [3.47, 4.19] | 4.07% [3.71, 4.46] |
| Second relay, reads the marks | 3.32% [2.98, 3.69] | 3.48% [3.10, 3.87] | 3.47% [3.12, 3.81] | 3.66% [3.31, 4.01] | 4.12% [3.77, 4.48] | 3.86% [3.46, 4.24] |

Records known to share a device. Devices: top 1%, 11 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 3.03% [0.00, 9.52] | 3.03% [0.00, 10.00] | 6.06% [0.00, 20.51] | 6.06% [0.00, 14.29] | 3.03% [0.00, 10.01] |
| Passive observer, knows the gaps | 3.03% [0.00, 10.26] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 6.06% [0.00, 20.00] | 3.03% [0.00, 10.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 6.06% [0.00, 14.81] | 6.06% [0.00, 14.81] | 6.06% [0.00, 20.01] | 9.09% [0.00, 30.00] |
| Validator | 6.06% [0.00, 20.51] | 3.03% [0.00, 10.00] | 3.03% [0.00, 10.26] | 6.06% [0.00, 14.81] | 6.06% [0.00, 14.81] | 6.06% [0.00, 20.01] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 3.03% [0.00, 10.00] | 3.03% [0.00, 10.26] | 3.03% [0.00, 9.54] | 12.12% [0.00, 29.63] |
| Content channel server | 0.00% [0.00, 0.00] | 3.03% [0.00, 10.00] | 0.00% [0.00, 0.00] | 6.06% [0.00, 15.15] | 6.06% [0.00, 20.00] | 6.06% [0.00, 19.62] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 3.03% [0.00, 11.11] | 3.03% [0.00, 10.00] |

Records known to share a device. Devices: top 5%, 101 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 2.64% [0.67, 5.26] | 2.97% [1.06, 5.15] | 4.62% [2.38, 7.33] | 6.60% [3.12, 10.54] | 4.62% [1.85, 7.89] | 7.59% [3.70, 12.12] |
| Passive observer, knows the gaps | 4.29% [1.67, 7.35] | 2.64% [0.97, 4.67] | 2.97% [1.02, 5.33] | 2.97% [0.74, 5.61] | 2.97% [1.21, 5.15] | 5.28% [2.10, 9.17] |
| Observer of every link | 4.29% [1.89, 7.33] | 3.30% [1.02, 6.33] | 2.97% [1.28, 5.02] | 4.95% [1.70, 8.91] | 4.95% [1.72, 8.75] | 6.27% [2.51, 10.61] |
| Validator | 2.64% [0.72, 4.96] | 3.96% [1.96, 6.31] | 3.30% [1.42, 5.33] | 5.28% [2.87, 8.17] | 5.94% [2.59, 9.75] | 6.27% [2.81, 10.44] |
| Validator, knows the gaps | 3.63% [1.74, 5.90] | 3.96% [1.25, 7.17] | 3.96% [1.54, 7.14] | 3.96% [1.77, 6.46] | 4.95% [2.31, 8.07] | 5.94% [2.95, 9.77] |
| Content channel server | 2.31% [0.73, 4.17] | 4.62% [1.92, 7.78] | 3.96% [1.74, 6.60] | 5.28% [2.54, 8.42] | 5.61% [2.46, 9.39] | 8.25% [3.70, 13.65] |
| Second relay, reads the marks | 1.32% [0.31, 2.81] | 4.95% [2.29, 7.95] | 4.62% [2.32, 7.53] | 4.95% [1.70, 9.09] | 4.29% [1.43, 7.12] | 5.94% [2.59, 9.84] |

Records known to share a device. Devices: other 95%, 2,899 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 3.66% [3.35, 3.96] | 3.39% [3.01, 3.77] | 3.73% [3.37, 4.11] | 3.54% [3.22, 3.89] | 4.09% [3.73, 4.43] | 3.82% [3.43, 4.18] |
| Passive observer, knows the gaps | 3.75% [3.37, 4.16] | 3.76% [3.44, 4.07] | 3.79% [3.46, 4.12] | 4.20% [3.81, 4.59] | 4.53% [4.13, 4.92] | 4.60% [4.17, 5.05] |
| Observer of every link | 3.48% [3.13, 3.83] | 3.98% [3.65, 4.33] | 4.09% [3.71, 4.48] | 4.15% [3.77, 4.51] | 4.80% [4.36, 5.25] | 5.06% [4.66, 5.47] |
| Validator | 3.68% [3.37, 3.99] | 3.70% [3.34, 4.08] | 3.82% [3.41, 4.23] | 4.42% [4.00, 4.84] | 4.96% [4.50, 5.41] | 4.93% [4.52, 5.33] |
| Validator, knows the gaps | 4.01% [3.59, 4.43] | 4.30% [3.88, 4.75] | 4.55% [4.16, 4.96] | 4.78% [4.35, 5.22] | 5.16% [4.68, 5.59] | 6.11% [5.59, 6.63] |
| Content channel server | 3.36% [3.04, 3.68] | 3.17% [2.84, 3.49] | 3.50% [3.17, 3.81] | 3.93% [3.58, 4.29] | 3.77% [3.37, 4.16] | 3.92% [3.53, 4.30] |
| Second relay, reads the marks | 3.39% [3.02, 3.78] | 3.43% [3.05, 3.82] | 3.43% [3.07, 3.76] | 3.61% [3.26, 3.97] | 4.11% [3.75, 4.47] | 3.78% [3.41, 4.15] |

Records known to share a device. Devices: never missed, 446 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.75% [0.31, 1.26] | 0.52% [0.14, 0.98] | 0.45% [0.15, 0.85] | 0.67% [0.29, 1.12] | 0.75% [0.31, 1.25] | 0.76% [0.24, 1.35] |
| Validator, knows the gaps | 0.90% [0.45, 1.40] | 1.27% [0.75, 1.86] | 0.97% [0.46, 1.50] | 1.05% [0.50, 1.68] | 1.20% [0.67, 1.83] | 1.21% [0.63, 1.81] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 1,148 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.09] | 0.03% [0.00, 0.09] | 0.12% [0.00, 0.27] |
| Passive observer, knows the gaps | 0.03% [0.00, 0.09] | 0.09% [0.00, 0.23] | 0.06% [0.00, 0.15] | 0.03% [0.00, 0.09] | 0.12% [0.00, 0.26] | 0.15% [0.03, 0.32] |
| Observer of every link | 0.03% [0.00, 0.09] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.09] | 0.17% [0.03, 0.34] | 0.18% [0.06, 0.33] |
| Validator | 0.52% [0.27, 0.81] | 0.46% [0.26, 0.70] | 0.81% [0.54, 1.09] | 1.10% [0.73, 1.51] | 1.02% [0.65, 1.41] | 0.80% [0.45, 1.21] |
| Validator, knows the gaps | 1.31% [0.97, 1.67] | 1.36% [0.97, 1.77] | 1.51% [1.13, 1.93] | 1.34% [0.96, 1.73] | 1.31% [0.92, 1.75] | 1.89% [1.36, 2.49] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.09] | 0.03% [0.00, 0.09] | 0.15% [0.00, 0.35] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.09] | 0.03% [0.00, 0.09] | 0.03% [0.00, 0.09] |

Records known to share a device. Devices: missed 2% to 10%, 1,392 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.29% [0.93, 1.68] | 2.37% [1.87, 2.92] | 3.57% [3.06, 4.15] | 3.40% [2.83, 3.98] | 4.46% [3.77, 5.16] | 4.81% [4.06, 5.63] |
| Passive observer, knows the gaps | 2.73% [2.13, 3.32] | 2.90% [2.39, 3.43] | 3.07% [2.51, 3.72] | 4.12% [3.44, 4.80] | 4.61% [3.96, 5.33] | 5.05% [4.17, 5.98] |
| Observer of every link | 2.66% [2.10, 3.26] | 3.23% [2.56, 3.96] | 3.83% [3.17, 4.57] | 4.05% [3.47, 4.65] | 4.92% [4.18, 5.70] | 5.42% [4.69, 6.23] |
| Validator | 2.97% [2.48, 3.49] | 3.16% [2.58, 3.74] | 3.33% [2.75, 3.93] | 4.19% [3.55, 4.85] | 5.40% [4.65, 6.14] | 5.81% [5.03, 6.64] |
| Validator, knows the gaps | 3.54% [2.88, 4.21] | 4.02% [3.35, 4.72] | 4.12% [3.45, 4.84] | 4.77% [4.05, 5.47] | 5.26% [4.67, 5.86] | 5.96% [5.09, 6.82] |
| Content channel server | 1.32% [0.90, 1.78] | 1.84% [1.39, 2.32] | 3.04% [2.49, 3.62] | 3.86% [3.23, 4.48] | 4.32% [3.65, 4.95] | 4.71% [3.95, 5.48] |
| Second relay, reads the marks | 1.44% [1.01, 1.88] | 2.54% [1.94, 3.15] | 3.11% [2.54, 3.71] | 3.93% [3.32, 4.62] | 4.37% [3.64, 5.10] | 4.66% [3.84, 5.57] |

Records known to share a device. Devices: missed over 10%, 460 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 19.71% [17.64, 22.05] | 14.86% [12.86, 16.96] | 13.70% [11.86, 15.79] | 13.41% [11.70, 15.27] | 13.19% [10.97, 15.60] | 10.94% [8.75, 13.04] |
| Passive observer, knows the gaps | 16.23% [13.98, 18.74] | 15.29% [13.39, 17.38] | 15.14% [13.04, 17.46] | 14.57% [12.31, 16.93] | 14.93% [12.90, 17.14] | 14.58% [12.40, 17.00] |
| Observer of every link | 14.78% [12.75, 17.00] | 16.01% [14.12, 18.20] | 14.86% [12.82, 16.95] | 14.93% [12.88, 17.01] | 16.01% [13.59, 18.59] | 16.52% [14.10, 19.01] |
| Validator | 13.48% [11.66, 15.37] | 13.48% [12.02, 14.98] | 12.68% [11.03, 14.48] | 13.55% [11.86, 15.35] | 13.70% [11.59, 15.82] | 12.95% [10.66, 15.48] |
| Validator, knows the gaps | 12.10% [10.21, 14.05] | 12.39% [10.60, 14.40] | 13.33% [11.41, 15.50] | 13.26% [11.13, 15.46] | 14.42% [12.26, 16.60] | 17.11% [14.65, 19.64] |
| Content channel server | 17.68% [15.79, 19.68] | 15.43% [13.38, 17.49] | 13.70% [12.18, 15.31] | 14.20% [12.49, 16.04] | 11.81% [9.97, 13.84] | 11.98% [9.78, 14.34] |
| Second relay, reads the marks | 17.32% [15.01, 19.56] | 15.00% [13.01, 17.20] | 13.19% [11.49, 14.95] | 11.88% [9.95, 13.64] | 13.55% [11.59, 15.68] | 11.01% [8.82, 13.25] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 3000 | 3.00 | 1.26 | 912 | 1396 / 1186 / 4308 / 11677 | 544 | 51.00% |
| top 1% | 11 | 24.47 | 1.29 | 934 | 7188 / 7185 / 10174 / 11677 | 6401 | 100.00% |
| top 5% | 101 | 14.58 | 1.27 | 918 | 4603 / 4321 / 8289 / 11677 | 3808 | 99.98% |
| other 95% | 2899 | 2.60 | 1.26 | 912 | 1058 / 1125 / 2106 / 6713 | 200 | 45.84% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 0.9 | 7.9 | 8.9 | 30 | 6.7 | 2.6 | 25.7 |
| content | 1.8 | 15.8 | 8.8 | 15 | 6.7 | 2.6 | 19.6 |

Devices by the share of bundles missed: never missed 14.87%, missed under 2% 38.27%, missed 2% to 10% 46.40%, missed over 10% 15.33%.

Largest queue at a second relay at the daily mark: 961 packets, released in batches of up to 17, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 123,963 (8.18%). Devices that take more than the 192 captures a day they can send: 6.13%. Every-link observer, correlation with the true captures per bundle: 0.11.

Per run: 4.3 s to simulate, 12.8 s to score, 2.20 GB peak.

## H2_delay_off5_7d, 100 devices

delay setting on, offline 5%, 7 days. 0 system decoys, 100 runs, 4,546,178 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | undecided | 3.46% [0.00, 9.19] | 0.85% [0.18, 1.67] | 1.01% [0.90, 1.13] | 1.00% [0.89, 1.12] | 1.01% [0.89, 1.13] |
| Passive observer, knows the gaps | pass | 0.16% [0.00, 0.55] | 0.88% [0.54, 1.27] | 1.15% [1.09, 1.20] | 1.12% [1.07, 1.17] | 1.11% [1.07, 1.16] |
| Observer of every link | pass | 0.19% [0.00, 0.65] | 1.32% [0.69, 2.04] | 1.19% [1.12, 1.26] | 1.20% [1.13, 1.28] | 1.17% [1.11, 1.23] |
| Validator | pass | 1.98% [0.83, 3.23] | 1.47% [1.17, 1.79] | 1.15% [1.10, 1.19] | 1.18% [1.14, 1.22] | 1.17% [1.13, 1.21] |
| Validator, knows the gaps | pass | 0.77% [0.11, 1.58] | 1.27% [0.98, 1.58] | 1.20% [1.15, 1.24] | 1.20% [1.16, 1.25] | 1.19% [1.15, 1.23] |
| Content channel server | undecided | 3.46% [0.00, 8.66] | 0.85% [0.20, 1.79] | 1.01% [0.90, 1.13] | 1.00% [0.88, 1.11] | 1.00% [0.88, 1.12] |
| Second relay, reads the marks | pass | 0.71% [0.38, 1.04] | 0.96% [0.80, 1.14] | 1.04% [1.01, 1.06] | 1.03% [1.00, 1.06] | 1.03% [1.01, 1.05] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 4,546,178 | 0.512 | 0.016 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 4,546,178 | 0.515 | 0.037 | 0 (0) | 0 (0.00%) |
| Observer of every link | 4,546,178 | 0.513 | 0.038 | 0 (0) | 0 (0.00%) |
| Validator | 4,546,178 | 0.514 | 0.032 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 4,546,178 | 0.511 | 0.060 | 0 (0) | 0 (0.00%) |
| Content channel server | 9,092,356 | 0.512 | 0.016 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 13,638,534 | 0.503 | 0.022 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 9,999 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.09% [1.00, 1.19] | 1.12% [1.00, 1.23] | 1.18% [1.07, 1.29] | 1.20% [1.09, 1.32] | 1.32% [1.21, 1.44] | 1.28% [1.16, 1.39] |
| Passive observer, knows the gaps | 1.17% [1.06, 1.29] | 1.19% [1.07, 1.31] | 1.21% [1.09, 1.32] | 1.45% [1.31, 1.59] | 1.53% [1.38, 1.66] | 1.77% [1.61, 1.92] |
| Observer of every link | 1.17% [1.06, 1.27] | 1.21% [1.11, 1.32] | 1.28% [1.16, 1.40] | 1.42% [1.31, 1.54] | 1.57% [1.43, 1.71] | 1.75% [1.59, 1.92] |
| Validator | 1.09% [0.98, 1.20] | 1.20% [1.10, 1.31] | 1.29% [1.17, 1.41] | 1.42% [1.28, 1.56] | 1.61% [1.47, 1.76] | 1.71% [1.55, 1.87] |
| Validator, knows the gaps | 1.20% [1.09, 1.31] | 1.28% [1.16, 1.40] | 1.50% [1.37, 1.63] | 1.57% [1.43, 1.72] | 1.90% [1.73, 2.06] | 2.18% [2.00, 2.37] |
| Content channel server | 1.11% [1.01, 1.22] | 1.15% [1.04, 1.25] | 1.17% [1.06, 1.29] | 1.23% [1.11, 1.36] | 1.24% [1.10, 1.37] | 1.33% [1.20, 1.46] |
| Second relay, reads the marks | 1.06% [0.97, 1.15] | 0.99% [0.89, 1.10] | 1.15% [1.03, 1.27] | 1.20% [1.07, 1.33] | 1.26% [1.15, 1.38] | 1.22% [1.10, 1.36] |

Records known to share a device. Devices: top 1%, 48 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.69% [0.00, 2.33] | 1.39% [0.00, 3.51] | 2.08% [0.00, 5.67] | 2.78% [0.00, 6.94] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.69% [0.00, 2.42] | 0.00% [0.00, 0.00] | 2.08% [0.00, 5.56] | 0.69% [0.00, 2.33] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.69% [0.00, 2.50] | 0.69% [0.00, 2.38] | 1.39% [0.00, 3.62] | 2.08% [0.00, 5.77] | 0.69% [0.00, 2.33] |
| Validator | 1.39% [0.00, 4.65] | 0.69% [0.00, 2.38] | 0.69% [0.00, 2.33] | 2.08% [0.00, 5.56] | 3.47% [0.62, 7.34] | 1.39% [0.00, 3.51] |
| Validator, knows the gaps | 0.69% [0.00, 2.27] | 0.69% [0.00, 2.38] | 0.00% [0.00, 0.00] | 0.69% [0.00, 2.33] | 4.86% [0.83, 10.20] | 2.08% [0.00, 5.69] |
| Content channel server | 0.00% [0.00, 0.00] | 1.39% [0.00, 3.64] | 0.69% [0.00, 2.27] | 2.08% [0.00, 5.56] | 2.08% [0.00, 7.14] | 0.69% [0.00, 2.22] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 2.08% [0.00, 4.67] | 2.08% [0.00, 4.52] | 0.69% [0.00, 2.38] | 2.08% [0.00, 5.80] |

Records known to share a device. Devices: top 5%, 340 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.27% [0.47, 2.27] | 1.08% [0.40, 1.90] | 0.59% [0.20, 1.08] | 1.57% [0.70, 2.59] | 1.76% [0.86, 2.74] | 1.18% [0.41, 2.10] |
| Passive observer, knows the gaps | 0.59% [0.10, 1.16] | 1.37% [0.60, 2.28] | 1.08% [0.40, 1.85] | 1.18% [0.49, 1.98] | 1.76% [0.76, 2.81] | 2.35% [1.16, 3.75] |
| Observer of every link | 0.88% [0.11, 1.81] | 1.18% [0.48, 2.08] | 1.47% [0.62, 2.48] | 1.67% [0.66, 2.94] | 1.67% [0.80, 2.59] | 2.25% [1.21, 3.37] |
| Validator | 1.08% [0.41, 1.90] | 1.47% [0.73, 2.31] | 1.08% [0.42, 1.92] | 1.47% [0.74, 2.25] | 1.86% [0.94, 2.94] | 1.67% [0.85, 2.63] |
| Validator, knows the gaps | 1.08% [0.47, 1.72] | 1.37% [0.70, 2.10] | 0.78% [0.28, 1.36] | 1.37% [0.71, 2.15] | 1.76% [0.89, 2.81] | 2.55% [1.22, 4.11] |
| Content channel server | 0.78% [0.28, 1.41] | 0.98% [0.42, 1.60] | 1.47% [0.63, 2.44] | 1.67% [0.70, 2.75] | 1.27% [0.41, 2.31] | 1.37% [0.50, 2.38] |
| Second relay, reads the marks | 1.18% [0.40, 2.04] | 1.27% [0.49, 2.28] | 1.27% [0.64, 2.02] | 1.47% [0.81, 2.25] | 1.67% [0.87, 2.57] | 1.47% [0.62, 2.53] |

Records known to share a device. Devices: other 95%, 9,659 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.09% [0.99, 1.19] | 1.12% [1.00, 1.23] | 1.20% [1.09, 1.30] | 1.19% [1.06, 1.31] | 1.31% [1.19, 1.43] | 1.28% [1.15, 1.40] |
| Passive observer, knows the gaps | 1.19% [1.08, 1.31] | 1.18% [1.06, 1.30] | 1.21% [1.10, 1.33] | 1.46% [1.31, 1.60] | 1.52% [1.36, 1.66] | 1.75% [1.60, 1.90] |
| Observer of every link | 1.18% [1.07, 1.28] | 1.21% [1.10, 1.33] | 1.27% [1.15, 1.39] | 1.41% [1.31, 1.51] | 1.56% [1.41, 1.71] | 1.73% [1.57, 1.89] |
| Validator | 1.09% [0.98, 1.21] | 1.19% [1.07, 1.30] | 1.30% [1.18, 1.43] | 1.41% [1.28, 1.55] | 1.60% [1.47, 1.74] | 1.71% [1.57, 1.88] |
| Validator, knows the gaps | 1.20% [1.08, 1.33] | 1.27% [1.15, 1.40] | 1.53% [1.39, 1.66] | 1.58% [1.44, 1.72] | 1.90% [1.74, 2.06] | 2.16% [1.98, 2.35] |
| Content channel server | 1.13% [1.02, 1.23] | 1.15% [1.04, 1.26] | 1.16% [1.04, 1.28] | 1.21% [1.10, 1.33] | 1.24% [1.10, 1.37] | 1.33% [1.21, 1.46] |
| Second relay, reads the marks | 1.06% [0.97, 1.16] | 0.98% [0.88, 1.09] | 1.15% [1.02, 1.28] | 1.19% [1.05, 1.33] | 1.25% [1.14, 1.37] | 1.21% [1.08, 1.35] |

Records known to share a device. Devices: never missed, 1,485 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.02% [0.00, 0.07] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.04% [0.00, 0.11] | 0.02% [0.00, 0.07] | 0.02% [0.00, 0.07] |
| Validator, knows the gaps | 0.04% [0.00, 0.11] | 0.09% [0.00, 0.21] | 0.04% [0.00, 0.11] | 0.04% [0.00, 0.11] | 0.16% [0.07, 0.28] | 0.05% [0.00, 0.12] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 3,797 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.01% [0.00, 0.03] | 0.01% [0.00, 0.03] |
| Validator | 0.02% [0.00, 0.04] | 0.02% [0.00, 0.04] | 0.01% [0.00, 0.03] | 0.03% [0.00, 0.06] | 0.07% [0.03, 0.13] | 0.03% [0.00, 0.06] |
| Validator, knows the gaps | 0.06% [0.03, 0.11] | 0.09% [0.03, 0.16] | 0.15% [0.09, 0.22] | 0.16% [0.09, 0.24] | 0.20% [0.13, 0.29] | 0.15% [0.08, 0.24] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed 2% to 10%, 4,614 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.03% [0.00, 0.07] | 0.13% [0.07, 0.19] | 0.46% [0.35, 0.58] | 0.57% [0.44, 0.71] | 0.84% [0.66, 1.03] | 0.99% [0.78, 1.20] |
| Passive observer, knows the gaps | 0.77% [0.61, 0.94] | 0.66% [0.50, 0.83] | 0.71% [0.57, 0.86] | 0.91% [0.75, 1.09] | 0.96% [0.79, 1.15] | 1.14% [0.94, 1.37] |
| Observer of every link | 0.69% [0.53, 0.84] | 0.64% [0.51, 0.78] | 0.72% [0.58, 0.88] | 0.77% [0.62, 0.94] | 0.95% [0.76, 1.16] | 1.19% [0.98, 1.42] |
| Validator | 0.36% [0.25, 0.48] | 0.54% [0.43, 0.66] | 0.82% [0.68, 0.95] | 0.98% [0.77, 1.19] | 1.17% [0.99, 1.35] | 1.37% [1.15, 1.61] |
| Validator, knows the gaps | 0.95% [0.80, 1.11] | 0.90% [0.74, 1.07] | 1.03% [0.87, 1.18] | 1.26% [1.04, 1.48] | 1.58% [1.37, 1.79] | 1.81% [1.54, 2.09] |
| Content channel server | 0.06% [0.01, 0.11] | 0.12% [0.07, 0.18] | 0.50% [0.38, 0.63] | 0.69% [0.56, 0.84] | 0.64% [0.49, 0.80] | 1.03% [0.83, 1.24] |
| Second relay, reads the marks | 0.02% [0.00, 0.05] | 0.11% [0.06, 0.17] | 0.42% [0.30, 0.54] | 0.59% [0.45, 0.74] | 0.70% [0.54, 0.87] | 0.92% [0.73, 1.13] |

Records known to share a device. Devices: missed over 10%, 1,588 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 6.80% [6.16, 7.49] | 6.65% [5.91, 7.41] | 6.07% [5.46, 6.71] | 5.90% [5.18, 6.63] | 5.88% [5.30, 6.55] | 5.15% [4.53, 5.82] |
| Passive observer, knows the gaps | 5.14% [4.49, 5.81] | 5.56% [4.92, 6.23] | 5.54% [4.93, 6.15] | 6.47% [5.69, 7.28] | 6.81% [6.01, 7.63] | 7.78% [6.81, 8.75] |
| Observer of every link | 5.35% [4.75, 5.99] | 5.79% [5.12, 6.43] | 5.94% [5.29, 6.62] | 6.70% [6.01, 7.40] | 7.06% [6.24, 7.89] | 7.50% [6.67, 8.40] |
| Validator | 5.77% [5.18, 6.45] | 5.96% [5.32, 6.63] | 5.75% [5.12, 6.37] | 6.02% [5.40, 6.70] | 6.56% [5.82, 7.31] | 6.71% [5.83, 7.58] |
| Validator, knows the gaps | 4.64% [4.06, 5.23] | 5.21% [4.51, 5.90] | 6.11% [5.35, 6.88] | 5.86% [5.20, 6.57] | 6.87% [5.97, 7.82] | 8.08% [7.05, 9.05] |
| Content channel server | 6.84% [6.12, 7.57] | 6.86% [6.17, 7.62] | 5.94% [5.29, 6.70] | 5.71% [5.08, 6.35] | 5.93% [5.18, 6.66] | 5.36% [4.62, 6.13] |
| Second relay, reads the marks | 6.63% [6.03, 7.27] | 5.94% [5.31, 6.60] | 6.02% [5.34, 6.74] | 5.86% [5.12, 6.60] | 5.93% [5.24, 6.64] | 5.00% [4.33, 5.69] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 10000 | 3.00 | 1.26 | 911 | 1412 / 1184 / 4401 / 13165 | 558 | 50.72% |
| top 1% | 49 | 27.59 | 1.26 | 912 | 7747 / 7766 / 11039 / 13165 | 6951 | 100.00% |
| top 5% | 341 | 15.68 | 1.27 | 914 | 4804 / 4434 / 8518 / 13165 | 4007 | 100.00% |
| other 95% | 9659 | 2.55 | 1.26 | 911 | 1060 / 1123 / 2135 / 8557 | 200 | 45.61% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 3.0 | 25.7 | 8.6 | 45 | 6.6 | 2.6 | 16.1 |
| content | 6.0 | 51.5 | 8.6 | 30 | 6.6 | 2.6 | 14.6 |

Devices by the share of bundles missed: never missed 14.85%, missed under 2% 37.97%, missed 2% to 10% 46.14%, missed over 10% 15.89%.

Largest queue at a second relay at the daily mark: 3,083 packets, released in batches of up to 52, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 500,936 (9.93%). Devices that take more than the 192 captures a day they can send: 6.14%. Every-link observer, correlation with the true captures per bundle: 0.11.

Per run: 13.6 s to simulate, 25.4 s to score, 2.53 GB peak.

## H2_delay_off5_7d, 300 devices

delay setting on, offline 5%, 7 days. 0 system decoys, 30 runs, 4,079,008 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | 0.21% [0.00, 0.62] | 0.33% [0.26, 0.40] | 0.32% [0.25, 0.39] | 0.33% [0.26, 0.39] |
| Passive observer, knows the gaps | pass | 0.00% [0.00, 0.00] | 0.58% [0.23, 0.98] | 0.40% [0.36, 0.44] | 0.42% [0.37, 0.47] | 0.42% [0.38, 0.47] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | 0.46% [0.20, 0.76] | 0.42% [0.38, 0.47] | 0.43% [0.38, 0.48] | 0.42% [0.38, 0.47] |
| Validator | pass | 0.02% [0.00, 0.06] | 0.37% [0.23, 0.52] | 0.41% [0.38, 0.44] | 0.41% [0.38, 0.43] | 0.40% [0.38, 0.42] |
| Validator, knows the gaps | pass | 0.08% [0.00, 0.25] | 0.51% [0.27, 0.78] | 0.42% [0.38, 0.46] | 0.43% [0.38, 0.47] | 0.42% [0.39, 0.45] |
| Content channel server | pass | 0.00% [0.00, 0.00] | 0.21% [0.00, 0.56] | 0.33% [0.25, 0.41] | 0.32% [0.25, 0.39] | 0.32% [0.25, 0.38] |
| Second relay, reads the marks | pass | 0.35% [0.11, 0.64] | 0.32% [0.23, 0.42] | 0.35% [0.34, 0.37] | 0.35% [0.34, 0.37] | 0.35% [0.34, 0.36] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 4,079,008 | 0.485 | 0.005 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 4,079,008 | 0.531 | 0.009 | 0 (0) | 0 (0.00%) |
| Observer of every link | 4,079,008 | 0.534 | 0.009 | 0 (0) | 0 (0.00%) |
| Validator | 4,079,008 | 0.518 | 0.016 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 4,079,008 | 0.524 | 0.016 | 0 (0) | 0 (0.00%) |
| Content channel server | 8,158,016 | 0.485 | 0.005 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 12,237,024 | 0.500 | 0.006 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 9,000 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.36% [0.29, 0.43] | 0.32% [0.26, 0.39] | 0.41% [0.35, 0.48] | 0.40% [0.34, 0.47] | 0.52% [0.44, 0.60] | 0.53% [0.44, 0.61] |
| Passive observer, knows the gaps | 0.38% [0.30, 0.45] | 0.39% [0.33, 0.44] | 0.46% [0.38, 0.53] | 0.59% [0.53, 0.66] | 0.60% [0.53, 0.66] | 0.61% [0.53, 0.70] |
| Observer of every link | 0.36% [0.29, 0.45] | 0.41% [0.34, 0.47] | 0.54% [0.45, 0.65] | 0.60% [0.51, 0.70] | 0.66% [0.56, 0.76] | 0.69% [0.60, 0.79] |
| Validator | 0.38% [0.30, 0.46] | 0.42% [0.35, 0.51] | 0.42% [0.33, 0.51] | 0.56% [0.48, 0.64] | 0.56% [0.47, 0.65] | 0.71% [0.62, 0.81] |
| Validator, knows the gaps | 0.40% [0.35, 0.46] | 0.43% [0.35, 0.52] | 0.48% [0.39, 0.56] | 0.65% [0.55, 0.76] | 0.63% [0.54, 0.72] | 0.87% [0.75, 1.00] |
| Content channel server | 0.33% [0.26, 0.39] | 0.37% [0.30, 0.44] | 0.37% [0.31, 0.43] | 0.49% [0.39, 0.59] | 0.49% [0.42, 0.56] | 0.57% [0.48, 0.66] |
| Second relay, reads the marks | 0.30% [0.24, 0.37] | 0.43% [0.37, 0.49] | 0.49% [0.41, 0.57] | 0.48% [0.41, 0.55] | 0.46% [0.39, 0.53] | 0.48% [0.40, 0.57] |

Records known to share a device. Devices: top 1%, 48 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.69% [0.00, 2.33] | 0.69% [0.00, 2.33] | 0.69% [0.00, 2.34] | 0.69% [0.00, 2.33] | 0.00% [0.00, 0.00] | 0.69% [0.00, 2.27] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.69% [0.00, 2.22] | 1.39% [0.00, 3.51] | 0.69% [0.00, 2.42] | 0.69% [0.00, 2.33] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 2.08% [0.00, 7.50] | 1.39% [0.00, 4.55] | 1.39% [0.00, 4.45] |
| Validator | 0.00% [0.00, 0.00] | 1.39% [0.00, 3.47] | 2.08% [0.00, 5.44] | 2.08% [0.00, 5.34] | 1.39% [0.00, 4.44] | 0.00% [0.00, 0.00] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.69% [0.00, 2.33] | 1.39% [0.00, 3.33] |
| Content channel server | 0.69% [0.00, 2.42] | 2.08% [0.00, 6.67] | 0.69% [0.00, 2.22] | 0.69% [0.00, 2.22] | 2.08% [0.00, 7.15] | 2.08% [0.00, 6.98] |
| Second relay, reads the marks | 1.39% [0.00, 4.55] | 0.69% [0.00, 2.27] | 1.39% [0.00, 3.62] | 0.69% [0.00, 2.27] | 0.69% [0.00, 2.27] | 1.39% [0.00, 3.57] |

Records known to share a device. Devices: top 5%, 315 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.11% [0.00, 0.33] | 0.32% [0.00, 0.82] | 0.53% [0.20, 0.94] | 0.53% [0.11, 0.99] | 0.74% [0.20, 1.47] | 0.63% [0.12, 1.18] |
| Passive observer, knows the gaps | 0.32% [0.00, 0.69] | 0.11% [0.00, 0.33] | 0.74% [0.21, 1.37] | 0.74% [0.30, 1.23] | 0.95% [0.34, 1.61] | 1.27% [0.44, 2.30] |
| Observer of every link | 0.32% [0.00, 0.65] | 0.32% [0.00, 0.81] | 0.53% [0.10, 1.08] | 0.95% [0.11, 1.99] | 1.06% [0.32, 1.94] | 0.95% [0.24, 1.80] |
| Validator | 0.32% [0.00, 0.70] | 0.42% [0.00, 0.96] | 0.63% [0.10, 1.35] | 1.06% [0.36, 1.88] | 0.53% [0.10, 1.14] | 0.53% [0.11, 1.08] |
| Validator, knows the gaps | 0.42% [0.00, 0.94] | 0.32% [0.00, 0.66] | 0.63% [0.20, 1.21] | 0.53% [0.10, 1.11] | 0.85% [0.21, 1.67] | 1.38% [0.57, 2.30] |
| Content channel server | 0.21% [0.00, 0.53] | 0.42% [0.00, 1.14] | 0.42% [0.10, 0.83] | 1.27% [0.53, 2.19] | 0.63% [0.10, 1.40] | 1.06% [0.34, 1.90] |
| Second relay, reads the marks | 0.32% [0.00, 0.85] | 0.42% [0.10, 0.84] | 0.63% [0.21, 1.12] | 0.32% [0.00, 0.66] | 1.06% [0.51, 1.70] | 0.63% [0.20, 1.20] |

Records known to share a device. Devices: other 95%, 8,685 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.37% [0.29, 0.45] | 0.32% [0.26, 0.40] | 0.41% [0.35, 0.47] | 0.40% [0.33, 0.46] | 0.51% [0.43, 0.59] | 0.52% [0.44, 0.61] |
| Passive observer, knows the gaps | 0.38% [0.31, 0.46] | 0.40% [0.35, 0.45] | 0.45% [0.37, 0.52] | 0.59% [0.51, 0.66] | 0.59% [0.51, 0.66] | 0.59% [0.51, 0.67] |
| Observer of every link | 0.36% [0.29, 0.45] | 0.41% [0.34, 0.48] | 0.55% [0.44, 0.65] | 0.59% [0.50, 0.69] | 0.64% [0.54, 0.75] | 0.68% [0.59, 0.78] |
| Validator | 0.38% [0.30, 0.47] | 0.42% [0.35, 0.51] | 0.41% [0.32, 0.50] | 0.55% [0.46, 0.62] | 0.56% [0.47, 0.65] | 0.72% [0.62, 0.81] |
| Validator, knows the gaps | 0.40% [0.35, 0.46] | 0.44% [0.35, 0.53] | 0.47% [0.38, 0.56] | 0.66% [0.55, 0.76] | 0.62% [0.53, 0.71] | 0.85% [0.73, 0.98] |
| Content channel server | 0.33% [0.26, 0.40] | 0.37% [0.29, 0.45] | 0.37% [0.31, 0.44] | 0.46% [0.36, 0.56] | 0.48% [0.41, 0.55] | 0.55% [0.46, 0.64] |
| Second relay, reads the marks | 0.30% [0.24, 0.38] | 0.43% [0.37, 0.49] | 0.48% [0.40, 0.56] | 0.49% [0.41, 0.56] | 0.44% [0.36, 0.51] | 0.48% [0.39, 0.56] |

Records known to share a device. Devices: never missed, 1,363 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.08] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 3,430 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator, knows the gaps | 0.01% [0.00, 0.03] | 0.02% [0.00, 0.05] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.01% [0.00, 0.03] | 0.03% [0.00, 0.07] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed 2% to 10%, 4,156 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.09% [0.03, 0.16] | 0.08% [0.04, 0.12] | 0.28% [0.16, 0.40] | 0.20% [0.10, 0.32] |
| Passive observer, knows the gaps | 0.22% [0.14, 0.31] | 0.18% [0.11, 0.27] | 0.26% [0.15, 0.38] | 0.26% [0.18, 0.35] | 0.29% [0.15, 0.44] | 0.29% [0.16, 0.44] |
| Observer of every link | 0.29% [0.18, 0.40] | 0.21% [0.13, 0.29] | 0.30% [0.19, 0.44] | 0.26% [0.15, 0.38] | 0.33% [0.23, 0.44] | 0.39% [0.23, 0.54] |
| Validator | 0.06% [0.02, 0.12] | 0.07% [0.03, 0.11] | 0.08% [0.03, 0.14] | 0.22% [0.11, 0.36] | 0.29% [0.19, 0.39] | 0.37% [0.23, 0.52] |
| Validator, knows the gaps | 0.29% [0.22, 0.36] | 0.21% [0.13, 0.29] | 0.24% [0.16, 0.32] | 0.38% [0.26, 0.49] | 0.36% [0.26, 0.48] | 0.48% [0.32, 0.64] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.05% [0.02, 0.09] | 0.11% [0.06, 0.17] | 0.14% [0.08, 0.22] | 0.23% [0.13, 0.33] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.01% [0.00, 0.02] | 0.09% [0.05, 0.14] | 0.13% [0.07, 0.19] | 0.12% [0.06, 0.18] | 0.20% [0.10, 0.32] |

Records known to share a device. Devices: missed over 10%, 1,414 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 2.29% [1.81, 2.79] | 2.05% [1.63, 2.51] | 2.36% [1.92, 2.82] | 2.31% [1.92, 2.75] | 2.48% [2.08, 2.92] | 2.77% [2.16, 3.38] |
| Passive observer, knows the gaps | 1.74% [1.40, 2.07] | 1.93% [1.57, 2.29] | 2.15% [1.72, 2.63] | 3.02% [2.51, 3.53] | 2.97% [2.51, 3.47] | 3.05% [2.45, 3.67] |
| Observer of every link | 1.46% [1.11, 1.80] | 1.98% [1.55, 2.43] | 2.57% [2.03, 3.12] | 3.09% [2.50, 3.75] | 3.21% [2.64, 3.89] | 3.27% [2.63, 3.96] |
| Validator | 2.24% [1.75, 2.77] | 2.48% [2.01, 3.01] | 2.43% [1.92, 3.02] | 2.92% [2.45, 3.41] | 2.71% [2.24, 3.21] | 3.44% [2.88, 4.01] |
| Validator, knows the gaps | 1.67% [1.41, 1.95] | 2.10% [1.67, 2.57] | 2.33% [1.86, 2.83] | 3.04% [2.48, 3.58] | 2.93% [2.31, 3.52] | 4.06% [3.38, 4.77] |
| Content channel server | 2.07% [1.62, 2.55] | 2.38% [1.94, 2.85] | 2.22% [1.81, 2.64] | 2.78% [2.23, 3.34] | 2.69% [2.22, 3.19] | 2.93% [2.31, 3.56] |
| Second relay, reads the marks | 1.93% [1.52, 2.40] | 2.71% [2.37, 3.04] | 2.85% [2.35, 3.37] | 2.69% [2.21, 3.14] | 2.57% [2.08, 3.10] | 2.48% [1.96, 2.99] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 9000 | 3.00 | 1.26 | 912 | 1433 / 1188 / 4520 / 12646 | 579 | 50.84% |
| top 1% | 48 | 25.89 | 1.26 | 907 | 7670 / 7591 / 10657 / 12646 | 6872 | 100.00% |
| top 5% | 315 | 15.67 | 1.26 | 912 | 4912 / 4522 / 8666 / 12646 | 4115 | 100.00% |
| other 95% | 8685 | 2.54 | 1.26 | 912 | 1058 / 1126 / 2083 / 6896 | 198 | 45.54% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 8.9 | 77.0 | 8.6 | 30 | 6.6 | 2.6 | 13.0 |
| content | 17.9 | 153.5 | 8.6 | 45 | 6.6 | 2.6 | 11.6 |

Devices by the share of bundles missed: never missed 15.14%, missed under 2% 38.11%, missed 2% to 10% 46.18%, missed over 10% 15.71%.

Largest queue at a second relay at the daily mark: 8,911 packets, released in batches of up to 149, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 454,465 (10.02%). Devices that take more than the 192 captures a day they can send: 6.24%. Every-link observer, correlation with the true captures per bundle: 0.11.

Per run: 30.5 s to simulate, 49.0 s to score, 7.20 GB peak.

## H2_delay_off20_7d, 30 devices

delay setting on, offline 20%, 7 days. 0 system decoys, 100 runs, 1,310,211 records. A plain guess: 3.33%. Pass bar for the top 1%: 16.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | undecided | 13.90% [2.27, 29.10] | 4.61% [1.83, 8.23] | 3.59% [3.23, 3.96] | 3.68% [3.30, 4.10] | 3.69% [3.32, 4.07] |
| Passive observer, knows the gaps | pass | 1.13% [0.00, 4.59] | 3.43% [2.02, 5.01] | 4.01% [3.79, 4.24] | 3.96% [3.72, 4.19] | 3.99% [3.78, 4.20] |
| Observer of every link | pass | 4.08% [0.00, 9.15] | 5.22% [2.06, 8.88] | 3.63% [3.26, 4.00] | 3.76% [3.38, 4.21] | 3.79% [3.41, 4.16] |
| Validator | pass | 3.19% [0.66, 5.73] | 4.20% [3.24, 5.16] | 3.76% [3.60, 3.93] | 3.80% [3.63, 3.97] | 3.84% [3.68, 4.00] |
| Validator, knows the gaps | pass | 2.48% [0.69, 5.66] | 3.66% [2.66, 4.70] | 3.88% [3.72, 4.04] | 3.86% [3.71, 4.01] | 3.96% [3.83, 4.10] |
| Content channel server | undecided | 13.90% [2.18, 28.61] | 4.61% [1.76, 8.02] | 3.59% [3.27, 3.98] | 3.68% [3.28, 4.09] | 3.68% [3.26, 4.10] |
| Second relay, reads the marks | pass | 4.94% [1.87, 8.30] | 3.66% [2.87, 4.43] | 3.59% [3.44, 3.74] | 3.59% [3.45, 3.72] | 3.63% [3.51, 3.75] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 1,310,211 | 0.523 | 0.071 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 1,310,211 | 0.499 | 0.145 | 0 (0) | 0 (0.00%) |
| Observer of every link | 1,310,211 | 0.513 | 0.154 | 0 (0) | 0 (0.00%) |
| Validator | 1,310,211 | 0.517 | 0.150 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 1,310,211 | 0.516 | 0.145 | 0 (0) | 0 (0.00%) |
| Content channel server | 2,620,422 | 0.523 | 0.071 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 3,930,633 | 0.498 | 0.142 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 2,995 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 4.04% [3.67, 4.42] | 4.25% [3.86, 4.63] | 4.87% [4.45, 5.34] | 5.46% [4.97, 5.97] | 5.73% [5.28, 6.19] | 6.51% [5.89, 7.13] |
| Passive observer, knows the gaps | 3.91% [3.55, 4.26] | 4.33% [3.89, 4.77] | 5.23% [4.77, 5.70] | 5.96% [5.39, 6.54] | 6.82% [6.36, 7.33] | 7.30% [6.64, 7.95] |
| Observer of every link | 4.12% [3.77, 4.49] | 4.51% [4.14, 4.89] | 5.08% [4.65, 5.55] | 5.67% [5.18, 6.19] | 6.52% [5.99, 7.09] | 7.83% [7.19, 8.46] |
| Validator | 3.87% [3.49, 4.24] | 4.34% [3.95, 4.72] | 5.08% [4.63, 5.56] | 5.41% [4.90, 5.93] | 6.54% [5.99, 7.10] | 7.46% [6.84, 8.15] |
| Validator, knows the gaps | 4.17% [3.82, 4.55] | 4.06% [3.63, 4.55] | 5.35% [4.89, 5.83] | 6.02% [5.55, 6.49] | 6.78% [6.23, 7.31] | 8.57% [7.93, 9.23] |
| Content channel server | 3.96% [3.61, 4.35] | 4.02% [3.62, 4.41] | 5.40% [4.89, 5.93] | 5.27% [4.76, 5.80] | 5.95% [5.44, 6.48] | 6.44% [5.86, 7.02] |
| Second relay, reads the marks | 3.58% [3.22, 3.96] | 4.23% [3.79, 4.68] | 4.71% [4.22, 5.20] | 5.25% [4.76, 5.76] | 6.04% [5.54, 6.56] | 6.45% [5.84, 7.11] |

Records known to share a device. Devices: top 1%, 11 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 15.15% [0.00, 37.79] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 12.12% [0.00, 33.33] | 0.00% [0.00, 0.00] | 9.09% [0.00, 30.77] |
| Passive observer, knows the gaps | 3.03% [0.00, 10.26] | 6.06% [0.00, 14.29] | 3.03% [0.00, 11.11] | 9.09% [0.00, 30.00] | 3.03% [0.00, 9.52] | 6.06% [0.00, 20.00] |
| Observer of every link | 6.06% [0.00, 20.51] | 3.03% [0.00, 10.00] | 6.06% [0.00, 22.22] | 3.03% [0.00, 10.00] | 6.06% [0.00, 20.51] | 9.09% [0.00, 23.81] |
| Validator | 3.03% [0.00, 10.00] | 3.03% [0.00, 10.26] | 9.09% [0.00, 25.00] | 9.09% [0.00, 30.00] | 6.06% [0.00, 20.00] | 9.09% [0.00, 30.00] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 3.03% [0.00, 10.00] | 6.06% [0.00, 14.81] | 3.03% [0.00, 10.00] | 15.15% [0.00, 38.10] |
| Content channel server | 9.09% [0.00, 24.24] | 12.12% [0.00, 25.93] | 6.06% [0.00, 15.16] | 9.09% [0.00, 18.52] | 9.09% [0.00, 23.81] | 6.06% [0.00, 20.00] |
| Second relay, reads the marks | 9.09% [0.00, 23.33] | 3.03% [0.00, 9.52] | 6.06% [0.00, 14.81] | 0.00% [0.00, 0.00] | 3.03% [0.00, 10.00] | 6.06% [0.00, 20.00] |

Records known to share a device. Devices: top 5%, 100 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 7.00% [3.49, 11.22] | 4.00% [1.31, 7.45] | 5.67% [3.00, 9.03] | 6.67% [3.44, 10.42] | 6.67% [3.46, 10.15] | 5.33% [2.04, 9.09] |
| Passive observer, knows the gaps | 2.00% [0.66, 3.64] | 4.67% [1.98, 7.97] | 6.33% [3.24, 9.86] | 7.33% [3.46, 12.37] | 4.33% [1.56, 7.84] | 6.33% [2.59, 10.68] |
| Observer of every link | 3.67% [1.33, 6.25] | 4.00% [1.43, 7.26] | 5.33% [2.49, 8.59] | 6.00% [2.85, 9.72] | 6.33% [2.84, 10.33] | 7.00% [3.33, 11.23] |
| Validator | 3.67% [1.43, 6.54] | 2.00% [0.65, 3.63] | 4.33% [1.90, 7.45] | 5.33% [2.31, 8.75] | 4.67% [2.00, 7.90] | 8.33% [4.76, 12.73] |
| Validator, knows the gaps | 1.33% [0.31, 2.81] | 4.00% [1.43, 7.09] | 6.00% [3.03, 9.33] | 4.33% [2.00, 6.93] | 6.00% [2.94, 9.71] | 6.33% [2.59, 10.49] |
| Content channel server | 5.67% [2.67, 8.91] | 4.00% [1.75, 6.47] | 7.00% [3.74, 11.00] | 6.00% [2.84, 9.52] | 5.67% [2.90, 8.87] | 7.33% [4.13, 11.11] |
| Second relay, reads the marks | 5.00% [2.11, 8.60] | 5.33% [2.64, 8.60] | 3.33% [1.47, 5.50] | 5.67% [2.81, 9.38] | 6.33% [2.87, 10.46] | 8.00% [4.30, 12.04] |

Records known to share a device. Devices: other 95%, 2,895 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 3.94% [3.57, 4.31] | 4.26% [3.87, 4.66] | 4.85% [4.38, 5.34] | 5.41% [4.92, 5.93] | 5.70% [5.22, 6.15] | 6.55% [5.97, 7.20] |
| Passive observer, knows the gaps | 3.97% [3.61, 4.34] | 4.32% [3.88, 4.78] | 5.19% [4.73, 5.67] | 5.91% [5.37, 6.50] | 6.91% [6.44, 7.42] | 7.34% [6.65, 8.04] |
| Observer of every link | 4.13% [3.79, 4.51] | 4.53% [4.15, 4.91] | 5.07% [4.65, 5.55] | 5.66% [5.14, 6.16] | 6.53% [5.98, 7.12] | 7.86% [7.21, 8.51] |
| Validator | 3.88% [3.48, 4.27] | 4.42% [3.99, 4.81] | 5.10% [4.63, 5.60] | 5.41% [4.92, 5.92] | 6.61% [6.03, 7.19] | 7.43% [6.74, 8.10] |
| Validator, knows the gaps | 4.27% [3.91, 4.66] | 4.06% [3.61, 4.52] | 5.33% [4.86, 5.84] | 6.08% [5.58, 6.58] | 6.81% [6.25, 7.34] | 8.65% [8.02, 9.34] |
| Content channel server | 3.90% [3.55, 4.25] | 4.02% [3.62, 4.43] | 5.34% [4.83, 5.89] | 5.24% [4.70, 5.79] | 5.96% [5.39, 6.52] | 6.41% [5.83, 6.98] |
| Second relay, reads the marks | 3.53% [3.17, 3.96] | 4.19% [3.77, 4.62] | 4.76% [4.26, 5.25] | 5.24% [4.76, 5.73] | 6.03% [5.53, 6.56] | 6.40% [5.75, 7.02] |

Records known to share a device. Devices: never missed, 135 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.25% [0.00, 0.85] | 0.00% [0.00, 0.00] |
| Validator, knows the gaps | 0.25% [0.00, 0.82] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.49% [0.00, 1.20] | 0.25% [0.00, 0.84] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 359 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.09% [0.00, 0.29] | 0.00% [0.00, 0.00] | 0.19% [0.00, 0.46] | 0.28% [0.00, 0.63] | 0.09% [0.00, 0.30] |
| Validator, knows the gaps | 0.28% [0.00, 0.63] | 0.00% [0.00, 0.00] | 0.28% [0.00, 0.62] | 0.37% [0.09, 0.77] | 0.37% [0.09, 0.77] | 0.47% [0.09, 1.06] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed 2% to 10%, 833 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.08% [0.00, 0.20] | 0.32% [0.08, 0.57] | 0.88% [0.45, 1.39] | 1.08% [0.61, 1.58] | 2.00% [1.33, 2.76] |
| Passive observer, knows the gaps | 0.44% [0.15, 0.87] | 0.48% [0.24, 0.73] | 0.72% [0.34, 1.13] | 1.04% [0.61, 1.53] | 1.00% [0.51, 1.51] | 1.51% [0.93, 2.19] |
| Observer of every link | 0.40% [0.12, 0.72] | 0.44% [0.20, 0.72] | 0.56% [0.29, 0.85] | 1.40% [0.96, 1.86] | 1.04% [0.61, 1.54] | 1.63% [1.01, 2.33] |
| Validator | 0.16% [0.04, 0.33] | 0.36% [0.12, 0.62] | 0.84% [0.52, 1.18] | 1.44% [0.98, 1.96] | 1.96% [1.33, 2.68] | 2.37% [1.76, 3.02] |
| Validator, knows the gaps | 0.44% [0.17, 0.74] | 0.36% [0.16, 0.60] | 1.16% [0.70, 1.66] | 1.24% [0.77, 1.79] | 1.56% [1.05, 2.11] | 2.86% [2.00, 3.72] |
| Content channel server | 0.00% [0.00, 0.00] | 0.08% [0.00, 0.20] | 0.68% [0.39, 0.99] | 0.96% [0.60, 1.39] | 1.80% [1.19, 2.40] | 2.04% [1.37, 2.79] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.12% [0.00, 0.27] | 0.36% [0.13, 0.63] | 1.32% [0.84, 1.88] | 1.56% [1.04, 2.14] | 2.24% [1.50, 3.11] |

Records known to share a device. Devices: missed over 10%, 1,803 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 6.71% [6.08, 7.38] | 7.03% [6.36, 7.73] | 7.95% [7.17, 8.73] | 8.66% [7.85, 9.46] | 9.02% [8.30, 9.78] | 9.91% [8.89, 10.91] |
| Passive observer, knows the gaps | 6.29% [5.72, 6.88] | 6.97% [6.30, 7.71] | 8.36% [7.60, 9.12] | 9.42% [8.41, 10.45] | 10.88% [10.01, 11.79] | 11.46% [10.28, 12.64] |
| Observer of every link | 6.66% [6.04, 7.30] | 7.28% [6.68, 7.91] | 8.17% [7.42, 8.93] | 8.77% [7.93, 9.65] | 10.36% [9.42, 11.35] | 12.27% [11.31, 13.33] |
| Validator | 6.36% [5.69, 7.04] | 7.03% [6.39, 7.70] | 8.04% [7.28, 8.85] | 8.29% [7.50, 9.05] | 9.91% [9.00, 10.85] | 11.31% [10.27, 12.48] |
| Validator, knows the gaps | 6.67% [6.05, 7.25] | 6.58% [5.89, 7.31] | 8.30% [7.57, 9.10] | 9.36% [8.51, 10.21] | 10.47% [9.54, 11.35] | 12.84% [11.85, 13.96] |
| Content channel server | 6.58% [5.95, 7.28] | 6.64% [6.01, 7.30] | 8.65% [7.87, 9.48] | 8.31% [7.44, 9.22] | 9.06% [8.24, 9.93] | 9.77% [8.86, 10.75] |
| Second relay, reads the marks | 5.95% [5.31, 6.61] | 6.97% [6.25, 7.69] | 7.65% [6.87, 8.47] | 8.12% [7.37, 8.92] | 9.32% [8.48, 10.19] | 9.70% [8.72, 10.64] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 3000 | 3.00 | 1.07 | 772 | 1608 / 1251 / 5156 / 13278 | 761 | 60.81% |
| top 1% | 11 | 24.47 | 1.13 | 813 | 7642 / 7653 / 10982 / 12663 | 6858 | 100.00% |
| top 5% | 101 | 14.58 | 1.10 | 796 | 5033 / 4611 / 8922 / 12663 | 4236 | 100.00% |
| other 95% | 2899 | 2.60 | 1.07 | 772 | 1297 / 1199 / 3196 / 13278 | 446 | 57.26% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 0.8 | 6.7 | 8.9 | 30 | 6.7 | 2.6 | 26.4 |
| content | 1.5 | 13.4 | 8.9 | 15 | 6.7 | 2.6 | 19.8 |

Devices by the share of bundles missed: never missed 4.50%, missed under 2% 11.97%, missed 2% to 10% 27.77%, missed over 10% 60.27%.

Largest queue at a second relay at the daily mark: 888 packets, released in batches of up to 15, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 204,942 (13.53%). Devices that take more than the 192 captures a day they can send: 6.13%. Every-link observer, correlation with the true captures per bundle: 0.19.

Per run: 3.9 s to simulate, 11.8 s to score, 2.20 GB peak.

## H2_delay_off20_7d, 100 devices

delay setting on, offline 20%, 7 days. 0 system decoys, 100 runs, 4,274,479 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | undecided | 2.28% [0.00, 6.41] | 1.17% [0.32, 2.16] | 0.99% [0.88, 1.11] | 1.01% [0.89, 1.13] | 1.02% [0.91, 1.13] |
| Passive observer, knows the gaps | pass | 0.58% [0.00, 2.02] | 1.01% [0.59, 1.49] | 1.20% [1.14, 1.26] | 1.18% [1.12, 1.24] | 1.19% [1.13, 1.24] |
| Observer of every link | pass | 0.62% [0.00, 2.02] | 1.03% [0.49, 1.74] | 1.13% [1.05, 1.21] | 1.12% [1.05, 1.20] | 1.13% [1.06, 1.20] |
| Validator | pass | 0.48% [0.09, 1.06] | 1.50% [1.12, 1.92] | 1.19% [1.14, 1.23] | 1.21% [1.17, 1.26] | 1.21% [1.17, 1.25] |
| Validator, knows the gaps | pass | 0.09% [0.00, 0.23] | 0.72% [0.47, 1.00] | 1.21% [1.16, 1.26] | 1.17% [1.13, 1.22] | 1.20% [1.16, 1.24] |
| Content channel server | undecided | 2.28% [0.00, 6.37] | 1.17% [0.34, 2.23] | 0.99% [0.89, 1.11] | 1.01% [0.89, 1.14] | 1.01% [0.89, 1.13] |
| Second relay, reads the marks | pass | 1.24% [0.60, 2.00] | 1.53% [1.23, 1.84] | 1.10% [1.07, 1.14] | 1.13% [1.10, 1.17] | 1.12% [1.09, 1.16] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 4,274,479 | 0.494 | 0.021 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 4,274,479 | 0.492 | 0.043 | 0 (0) | 0 (0.00%) |
| Observer of every link | 4,274,479 | 0.513 | 0.048 | 0 (0) | 0 (0.00%) |
| Validator | 4,274,479 | 0.507 | 0.040 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 4,274,479 | 0.503 | 0.056 | 0 (0) | 3 (0.00%) |
| Content channel server | 8,548,958 | 0.494 | 0.021 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 12,823,437 | 0.506 | 0.030 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 9,969 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.20% [1.07, 1.34] | 1.32% [1.20, 1.44] | 1.71% [1.56, 1.87] | 1.83% [1.66, 1.99] | 2.19% [1.99, 2.38] | 2.66% [2.43, 2.91] |
| Passive observer, knows the gaps | 1.23% [1.12, 1.35] | 1.45% [1.33, 1.57] | 1.69% [1.53, 1.84] | 2.22% [2.04, 2.38] | 2.51% [2.33, 2.68] | 3.29% [3.04, 3.56] |
| Observer of every link | 1.23% [1.12, 1.35] | 1.47% [1.32, 1.62] | 1.84% [1.70, 1.99] | 2.07% [1.88, 2.26] | 2.62% [2.42, 2.81] | 3.28% [3.03, 3.53] |
| Validator | 1.15% [1.04, 1.27] | 1.37% [1.23, 1.51] | 1.70% [1.54, 1.85] | 1.95% [1.79, 2.10] | 2.34% [2.13, 2.54] | 2.78% [2.57, 3.00] |
| Validator, knows the gaps | 1.20% [1.07, 1.33] | 1.48% [1.34, 1.62] | 1.79% [1.63, 1.95] | 2.08% [1.90, 2.26] | 2.52% [2.36, 2.68] | 3.35% [3.13, 3.58] |
| Content channel server | 1.23% [1.09, 1.35] | 1.37% [1.25, 1.49] | 1.58% [1.46, 1.72] | 2.03% [1.87, 2.20] | 2.28% [2.12, 2.46] | 2.64% [2.40, 2.89] |
| Second relay, reads the marks | 1.21% [1.09, 1.33] | 1.46% [1.35, 1.59] | 1.72% [1.57, 1.87] | 1.89% [1.72, 2.04] | 2.24% [2.06, 2.42] | 2.60% [2.38, 2.82] |

Records known to share a device. Devices: top 1%, 44 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 1.52% [0.00, 4.85] | 0.76% [0.00, 2.27] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.76% [0.00, 2.47] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.76% [0.00, 2.56] | 1.52% [0.00, 4.65] | 0.76% [0.00, 2.34] | 0.76% [0.00, 2.33] | 0.76% [0.00, 2.38] | 0.76% [0.00, 2.44] |
| Validator | 0.76% [0.00, 2.56] | 0.00% [0.00, 0.00] | 1.52% [0.00, 5.26] | 1.52% [0.00, 5.26] | 1.52% [0.00, 4.94] | 0.76% [0.00, 2.63] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.76% [0.00, 2.44] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.76% [0.00, 2.63] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: top 5%, 326 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.23% [0.49, 2.22] | 0.72% [0.10, 1.62] | 1.53% [0.55, 2.78] | 1.84% [0.81, 3.10] | 2.05% [1.00, 3.28] | 2.56% [1.35, 4.05] |
| Passive observer, knows the gaps | 0.92% [0.21, 1.73] | 1.23% [0.42, 2.15] | 0.41% [0.00, 0.98] | 0.82% [0.11, 1.73] | 1.13% [0.39, 2.13] | 2.15% [0.83, 3.83] |
| Observer of every link | 0.72% [0.20, 1.36] | 0.92% [0.21, 1.86] | 1.33% [0.58, 2.21] | 0.82% [0.21, 1.57] | 1.54% [0.51, 2.77] | 1.54% [0.63, 2.62] |
| Validator | 0.41% [0.10, 0.83] | 0.92% [0.21, 1.74] | 1.33% [0.52, 2.21] | 1.84% [1.07, 2.73] | 1.13% [0.49, 1.93] | 1.74% [0.71, 2.99] |
| Validator, knows the gaps | 0.20% [0.00, 0.52] | 0.51% [0.11, 0.97] | 0.61% [0.19, 1.19] | 0.51% [0.11, 0.96] | 1.03% [0.23, 2.02] | 1.13% [0.40, 2.06] |
| Content channel server | 1.33% [0.49, 2.40] | 0.92% [0.21, 1.76] | 0.61% [0.10, 1.18] | 1.53% [0.76, 2.51] | 1.54% [0.66, 2.58] | 1.64% [0.74, 2.73] |
| Second relay, reads the marks | 0.72% [0.11, 1.45] | 1.33% [0.53, 2.26] | 1.02% [0.39, 1.79] | 1.12% [0.43, 1.95] | 1.13% [0.52, 1.78] | 1.85% [0.87, 2.99] |

Records known to share a device. Devices: other 95%, 9,643 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.20% [1.06, 1.33] | 1.34% [1.22, 1.46] | 1.72% [1.57, 1.87] | 1.83% [1.67, 1.99] | 2.19% [2.00, 2.38] | 2.66% [2.42, 2.91] |
| Passive observer, knows the gaps | 1.24% [1.12, 1.37] | 1.46% [1.34, 1.58] | 1.73% [1.58, 1.89] | 2.26% [2.10, 2.44] | 2.55% [2.37, 2.74] | 3.33% [3.07, 3.61] |
| Observer of every link | 1.25% [1.13, 1.37] | 1.49% [1.34, 1.65] | 1.86% [1.71, 2.01] | 2.11% [1.91, 2.31] | 2.65% [2.45, 2.86] | 3.34% [3.08, 3.59] |
| Validator | 1.18% [1.05, 1.29] | 1.38% [1.25, 1.52] | 1.71% [1.55, 1.86] | 1.95% [1.81, 2.11] | 2.38% [2.18, 2.60] | 2.81% [2.60, 3.04] |
| Validator, knows the gaps | 1.23% [1.10, 1.37] | 1.52% [1.38, 1.66] | 1.83% [1.66, 1.99] | 2.13% [1.94, 2.32] | 2.57% [2.40, 2.75] | 3.42% [3.18, 3.67] |
| Content channel server | 1.22% [1.09, 1.37] | 1.39% [1.26, 1.51] | 1.62% [1.49, 1.75] | 2.05% [1.89, 2.21] | 2.31% [2.13, 2.49] | 2.67% [2.42, 2.92] |
| Second relay, reads the marks | 1.23% [1.10, 1.36] | 1.47% [1.35, 1.59] | 1.74% [1.59, 1.90] | 1.91% [1.75, 2.08] | 2.27% [2.07, 2.47] | 2.63% [2.40, 2.84] |

Records known to share a device. Devices: never missed, 417 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 1,245 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.09] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.08] | 0.00% [0.00, 0.00] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed 2% to 10%, 2,730 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.06] | 0.11% [0.04, 0.21] | 0.27% [0.15, 0.42] |
| Passive observer, knows the gaps | 0.04% [0.00, 0.08] | 0.01% [0.00, 0.04] | 0.04% [0.00, 0.09] | 0.07% [0.01, 0.15] | 0.10% [0.02, 0.20] | 0.15% [0.05, 0.27] |
| Observer of every link | 0.05% [0.00, 0.12] | 0.01% [0.00, 0.04] | 0.06% [0.01, 0.13] | 0.04% [0.00, 0.08] | 0.12% [0.04, 0.22] | 0.17% [0.05, 0.32] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.06] | 0.05% [0.01, 0.10] | 0.21% [0.11, 0.30] | 0.41% [0.26, 0.60] |
| Validator, knows the gaps | 0.02% [0.00, 0.06] | 0.04% [0.00, 0.08] | 0.04% [0.00, 0.08] | 0.07% [0.02, 0.13] | 0.16% [0.06, 0.27] | 0.36% [0.21, 0.54] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.02% [0.00, 0.06] | 0.09% [0.02, 0.16] | 0.16% [0.08, 0.26] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.04% [0.00, 0.09] | 0.05% [0.00, 0.12] | 0.16% [0.07, 0.27] |

Records known to share a device. Devices: missed over 10%, 5,994 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 1.99% [1.77, 2.21] | 2.19% [1.98, 2.41] | 2.85% [2.59, 3.10] | 3.03% [2.76, 3.30] | 3.59% [3.28, 3.89] | 4.29% [3.91, 4.68] |
| Passive observer, knows the gaps | 2.04% [1.84, 2.23] | 2.41% [2.22, 2.63] | 2.79% [2.55, 3.03] | 3.65% [3.37, 3.94] | 4.13% [3.82, 4.44] | 5.40% [4.99, 5.81] |
| Observer of every link | 2.03% [1.84, 2.23] | 2.44% [2.18, 2.69] | 3.03% [2.80, 3.26] | 3.43% [3.12, 3.75] | 4.30% [3.98, 4.61] | 5.36% [4.98, 5.77] |
| Validator | 1.91% [1.71, 2.12] | 2.27% [2.04, 2.53] | 2.81% [2.56, 3.07] | 3.22% [2.98, 3.46] | 3.80% [3.47, 4.15] | 4.42% [4.07, 4.78] |
| Validator, knows the gaps | 1.98% [1.77, 2.18] | 2.45% [2.23, 2.68] | 2.96% [2.70, 3.22] | 3.43% [3.13, 3.73] | 4.11% [3.84, 4.41] | 5.39% [5.04, 5.77] |
| Content channel server | 2.04% [1.83, 2.26] | 2.28% [2.07, 2.48] | 2.64% [2.42, 2.85] | 3.37% [3.11, 3.62] | 3.76% [3.47, 4.06] | 4.31% [3.89, 4.71] |
| Second relay, reads the marks | 2.02% [1.82, 2.22] | 2.43% [2.22, 2.63] | 2.86% [2.61, 3.12] | 3.12% [2.85, 3.42] | 3.70% [3.41, 4.00] | 4.25% [3.91, 4.62] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 10000 | 3.00 | 1.06 | 768 | 1617 / 1246 / 5412 / 13075 | 769 | 60.80% |
| top 1% | 49 | 27.59 | 1.07 | 774 | 8038 / 8179 / 11290 / 12946 | 7240 | 100.00% |
| top 5% | 341 | 15.68 | 1.08 | 780 | 5280 / 5100 / 9059 / 12946 | 4484 | 100.00% |
| other 95% | 9659 | 2.55 | 1.06 | 768 | 1298 / 1196 / 3232 / 13075 | 446 | 57.39% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 2.5 | 21.7 | 8.7 | 30 | 6.6 | 2.6 | 17.1 |
| content | 5.0 | 43.5 | 8.7 | 45 | 6.6 | 2.6 | 14.3 |

Devices by the share of bundles missed: never missed 4.17%, missed under 2% 12.45%, missed 2% to 10% 27.30%, missed over 10% 60.25%.

Largest queue at a second relay at the daily mark: 2,724 packets, released in batches of up to 46, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 772,635 (15.31%). Devices that take more than the 192 captures a day they can send: 6.14%. Every-link observer, correlation with the true captures per bundle: 0.19.

Per run: 11.7 s to simulate, 22.1 s to score, 2.53 GB peak.

## H2_delay_off20_7d, 300 devices

delay setting on, offline 20%, 7 days. 0 system decoys, 30 runs, 3,822,926 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | 0.52% [0.00, 1.48] | 0.30% [0.23, 0.37] | 0.31% [0.24, 0.40] | 0.31% [0.24, 0.38] |
| Passive observer, knows the gaps | pass | 0.00% [0.00, 0.00] | 0.06% [0.00, 0.19] | 0.44% [0.40, 0.47] | 0.41% [0.37, 0.44] | 0.42% [0.39, 0.45] |
| Observer of every link | pass | 0.00% [0.00, 0.00] | 0.16% [0.00, 0.41] | 0.44% [0.39, 0.48] | 0.42% [0.37, 0.46] | 0.42% [0.38, 0.46] |
| Validator | pass | 0.00% [0.00, 0.00] | 0.25% [0.12, 0.42] | 0.39% [0.37, 0.42] | 0.38% [0.36, 0.40] | 0.38% [0.36, 0.40] |
| Validator, knows the gaps | pass | 0.00% [0.00, 0.00] | 0.24% [0.11, 0.38] | 0.43% [0.40, 0.46] | 0.42% [0.39, 0.44] | 0.43% [0.41, 0.46] |
| Content channel server | pass | 0.00% [0.00, 0.00] | 0.52% [0.00, 1.43] | 0.30% [0.23, 0.36] | 0.31% [0.24, 0.40] | 0.31% [0.24, 0.41] |
| Second relay, reads the marks | pass | 0.23% [0.06, 0.52] | 0.45% [0.35, 0.54] | 0.37% [0.35, 0.38] | 0.37% [0.36, 0.39] | 0.37% [0.35, 0.38] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 3,822,926 | 0.488 | 0.006 | 0 (0) | 0 (0.00%) |
| Passive observer, knows the gaps | 3,822,926 | 0.515 | 0.012 | 0 (0) | 0 (0.00%) |
| Observer of every link | 3,822,926 | 0.519 | 0.015 | 0 (0) | 0 (0.00%) |
| Validator | 3,822,926 | 0.515 | 0.016 | 0 (0) | 0 (0.00%) |
| Validator, knows the gaps | 3,822,926 | 0.513 | 0.025 | 0 (0) | 0 (0.00%) |
| Content channel server | 7,645,852 | 0.488 | 0.006 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 11,468,778 | 0.504 | 0.007 | 0 (0) | 0 (0.00%) |

Records known to share a device. Devices: all, 8,973 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.45% [0.38, 0.53] | 0.55% [0.45, 0.66] | 0.65% [0.59, 0.71] | 0.88% [0.76, 1.01] | 1.12% [1.01, 1.24] | 1.48% [1.34, 1.62] |
| Passive observer, knows the gaps | 0.48% [0.40, 0.55] | 0.64% [0.55, 0.72] | 0.70% [0.60, 0.79] | 0.91% [0.83, 1.00] | 1.21% [1.06, 1.36] | 1.72% [1.56, 1.87] |
| Observer of every link | 0.43% [0.36, 0.52] | 0.56% [0.48, 0.66] | 0.77% [0.66, 0.90] | 0.95% [0.84, 1.06] | 1.22% [1.09, 1.36] | 1.65% [1.52, 1.77] |
| Validator | 0.47% [0.38, 0.56] | 0.49% [0.42, 0.57] | 0.76% [0.66, 0.88] | 0.87% [0.75, 0.98] | 1.20% [1.05, 1.35] | 1.49% [1.34, 1.65] |
| Validator, knows the gaps | 0.42% [0.36, 0.48] | 0.52% [0.42, 0.61] | 0.69% [0.60, 0.78] | 0.89% [0.80, 0.99] | 1.24% [1.09, 1.38] | 1.63% [1.47, 1.80] |
| Content channel server | 0.51% [0.43, 0.60] | 0.57% [0.49, 0.66] | 0.72% [0.61, 0.84] | 0.94% [0.80, 1.07] | 1.21% [1.07, 1.33] | 1.59% [1.41, 1.75] |
| Second relay, reads the marks | 0.48% [0.41, 0.54] | 0.58% [0.49, 0.68] | 0.76% [0.67, 0.85] | 0.84% [0.71, 0.96] | 1.12% [0.98, 1.27] | 1.48% [1.35, 1.60] |

Records known to share a device. Devices: top 1%, 45 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.74% [0.00, 2.44] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 1.48% [0.00, 4.65] | 0.74% [0.00, 2.38] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 1.48% [0.00, 4.55] |

Records known to share a device. Devices: top 5%, 308 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.22% [0.00, 0.53] | 0.54% [0.10, 1.09] | 0.22% [0.00, 0.53] | 0.87% [0.30, 1.55] | 0.65% [0.21, 1.22] | 1.41% [0.53, 2.46] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.11% [0.00, 0.33] | 0.43% [0.00, 1.19] | 0.65% [0.00, 1.50] | 0.54% [0.00, 1.28] | 0.97% [0.21, 2.01] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.11% [0.00, 0.33] | 0.65% [0.10, 1.47] | 0.43% [0.00, 1.20] | 0.54% [0.00, 1.36] | 0.76% [0.20, 1.60] |
| Validator | 0.32% [0.00, 0.72] | 0.00% [0.00, 0.00] | 0.43% [0.00, 0.97] | 0.11% [0.00, 0.34] | 0.76% [0.21, 1.44] | 0.43% [0.11, 0.84] |
| Validator, knows the gaps | 0.43% [0.00, 1.01] | 0.11% [0.00, 0.33] | 0.11% [0.00, 0.33] | 0.54% [0.11, 1.12] | 0.43% [0.00, 1.00] | 0.32% [0.00, 0.83] |
| Content channel server | 0.22% [0.00, 0.54] | 0.43% [0.11, 0.84] | 0.54% [0.00, 1.33] | 0.43% [0.00, 0.99] | 0.76% [0.20, 1.48] | 0.43% [0.11, 0.88] |
| Second relay, reads the marks | 0.32% [0.00, 0.99] | 0.32% [0.00, 0.84] | 0.65% [0.11, 1.38] | 0.76% [0.22, 1.34] | 0.76% [0.11, 1.61] | 1.08% [0.33, 2.03] |

Records known to share a device. Devices: other 95%, 8,665 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.46% [0.38, 0.54] | 0.55% [0.45, 0.66] | 0.67% [0.61, 0.73] | 0.88% [0.76, 1.01] | 1.14% [1.01, 1.27] | 1.48% [1.34, 1.63] |
| Passive observer, knows the gaps | 0.49% [0.42, 0.57] | 0.65% [0.57, 0.74] | 0.71% [0.61, 0.80] | 0.92% [0.84, 1.01] | 1.23% [1.08, 1.38] | 1.74% [1.58, 1.89] |
| Observer of every link | 0.45% [0.37, 0.54] | 0.58% [0.48, 0.67] | 0.77% [0.65, 0.90] | 0.97% [0.86, 1.08] | 1.24% [1.11, 1.38] | 1.68% [1.56, 1.80] |
| Validator | 0.47% [0.38, 0.56] | 0.51% [0.44, 0.59] | 0.77% [0.66, 0.90] | 0.90% [0.77, 1.02] | 1.22% [1.06, 1.37] | 1.53% [1.37, 1.69] |
| Validator, knows the gaps | 0.42% [0.36, 0.48] | 0.53% [0.44, 0.63] | 0.71% [0.62, 0.81] | 0.90% [0.81, 1.01] | 1.26% [1.12, 1.41] | 1.68% [1.51, 1.85] |
| Content channel server | 0.52% [0.45, 0.60] | 0.58% [0.49, 0.66] | 0.73% [0.62, 0.85] | 0.95% [0.81, 1.09] | 1.22% [1.09, 1.36] | 1.63% [1.45, 1.79] |
| Second relay, reads the marks | 0.48% [0.40, 0.55] | 0.59% [0.50, 0.68] | 0.76% [0.67, 0.86] | 0.84% [0.72, 0.97] | 1.13% [0.99, 1.29] | 1.49% [1.36, 1.61] |

Records known to share a device. Devices: never missed, 364 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed under 2%, 1,097 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed 2% to 10%, 2,513 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.08] |
| Passive observer, knows the gaps | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.01% [0.00, 0.04] |
| Observer of every link | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |
| Validator | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.03% [0.00, 0.07] |
| Validator, knows the gaps | 0.01% [0.00, 0.04] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.01% [0.00, 0.04] | 0.03% [0.00, 0.07] |
| Content channel server | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.01% [0.00, 0.04] |
| Second relay, reads the marks | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] |

Records known to share a device. Devices: missed over 10%, 5,363 of them. The limit is 10.00%.

| Vantage | K = 1 | K = 2 | K = 5 | K = 10 | K = 20 | K = 50 |
|---|---|---|---|---|---|---|
| Passive observer | 0.76% [0.63, 0.89] | 0.93% [0.75, 1.12] | 1.09% [0.99, 1.19] | 1.47% [1.28, 1.69] | 1.87% [1.68, 2.08] | 2.46% [2.22, 2.70] |
| Passive observer, knows the gaps | 0.80% [0.67, 0.91] | 1.06% [0.92, 1.21] | 1.17% [1.01, 1.32] | 1.52% [1.38, 1.67] | 2.02% [1.79, 2.26] | 2.87% [2.61, 3.12] |
| Observer of every link | 0.73% [0.59, 0.86] | 0.94% [0.80, 1.10] | 1.29% [1.10, 1.49] | 1.59% [1.42, 1.77] | 2.04% [1.84, 2.26] | 2.76% [2.55, 2.95] |
| Validator | 0.78% [0.64, 0.94] | 0.83% [0.71, 0.95] | 1.27% [1.09, 1.48] | 1.45% [1.27, 1.66] | 2.01% [1.74, 2.26] | 2.48% [2.22, 2.74] |
| Validator, knows the gaps | 0.70% [0.59, 0.80] | 0.86% [0.71, 1.01] | 1.15% [1.00, 1.30] | 1.49% [1.32, 1.65] | 2.06% [1.83, 2.28] | 2.71% [2.45, 2.99] |
| Content channel server | 0.86% [0.73, 0.99] | 0.96% [0.82, 1.10] | 1.21% [1.03, 1.40] | 1.57% [1.34, 1.79] | 2.02% [1.80, 2.23] | 2.65% [2.37, 2.94] |
| Second relay, reads the marks | 0.80% [0.68, 0.91] | 0.97% [0.82, 1.13] | 1.27% [1.11, 1.42] | 1.40% [1.20, 1.60] | 1.87% [1.65, 2.12] | 2.47% [2.25, 2.68] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 9000 | 3.00 | 1.07 | 769 | 1631 / 1246 / 5555 / 13005 | 782 | 60.73% |
| top 1% | 48 | 25.89 | 1.05 | 757 | 8295 / 8532 / 11356 / 12789 | 7500 | 100.00% |
| top 5% | 315 | 15.67 | 1.07 | 769 | 5493 / 5391 / 9728 / 12979 | 4697 | 100.00% |
| other 95% | 8685 | 2.54 | 1.07 | 769 | 1287 / 1195 / 3132 / 13005 | 434 | 57.24% |

Packets that reach one server, a minute, after the daily mark.

| Server | Normal | Peak minute | Times the normal rate | Minute of the peak | Mean over the release hour, times normal | Highest minute outside it, times normal | Busiest minute at any one server, times normal |
|---|---|---|---|---|---|---|---|
| credential | 7.5 | 65.3 | 8.7 | 30 | 6.6 | 2.6 | 13.4 |
| content | 15.1 | 130.0 | 8.6 | 30 | 6.6 | 2.6 | 12.1 |

Devices by the share of bundles missed: never missed 4.04%, missed under 2% 12.19%, missed 2% to 10% 27.92%, missed over 10% 59.89%.

Largest queue at a second relay at the daily mark: 7,887 packets, released in batches of up to 132, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 710,547 (15.67%). Devices that take more than the 192 captures a day they can send: 6.24%. Every-link observer, correlation with the true captures per bundle: 0.19.

Per run: 26.4 s to simulate, 43.0 s to score, 7.20 GB peak.

## H3_filler, 100 devices

the filler test. 0 system decoys, 1000 runs, 300,173 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 1.23% [0.87, 1.63] | 1.04% [0.87, 1.22] | 0.98% [0.93, 1.04] | 1.00% [0.95, 1.05] | 0.99% [0.95, 1.03] |
| Validator | pass | 1.04% [0.71, 1.39] | 0.97% [0.80, 1.14] | 1.08% [1.03, 1.13] | 1.05% [1.00, 1.11] | 1.07% [1.03, 1.11] |
| Passive observer with the classifier | pass | 1.12% [0.79, 1.49] | 0.98% [0.83, 1.14] | 1.00% [0.95, 1.05] | 0.99% [0.94, 1.05] | 1.01% [0.97, 1.04] |
| Observer of every link with the classifier | pass | 0.99% [0.69, 1.32] | 0.99% [0.83, 1.15] | 0.97% [0.92, 1.01] | 0.97% [0.92, 1.02] | 0.98% [0.95, 1.02] |
| First relay with the classifier | pass | 1.04% [0.94, 1.13] | 1.01% [0.97, 1.05] | 1.00% [0.99, 1.01] | 1.00% [0.99, 1.02] | 1.01% [1.00, 1.02] |
| One node, every role, with the classifier | pass | 1.05% [0.95, 1.14] | 1.03% [0.99, 1.07] | 1.00% [0.99, 1.02] | 1.01% [1.00, 1.02] | 1.01% [1.00, 1.02] |
| Validator with the classifier | pass | 0.84% [0.52, 1.17] | 1.06% [0.89, 1.25] | 1.06% [1.01, 1.11] | 1.06% [1.00, 1.11] | 1.06% [1.02, 1.10] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 300,173 | 0.500 | 0.017 | 0 (0) | 0 (0.00%) |
| Validator | 300,173 | 0.506 | 0.022 | 0 (0) | 0 (0.00%) |
| Passive observer with the classifier | 300,173 | 0.507 | 0.022 | 0 (0) | 0 (0.00%) |
| Observer of every link with the classifier | 300,173 | 0.498 | 0.021 | 0 (0) | 0 (0.00%) |
| First relay with the classifier | 6,003,460 | 0.502 | 0.019 | 0 (0) | 0 (0.00%) |
| One node, every role, with the classifier | 6,003,460 | 0.501 | 0.021 | 0 (0) | 0 (0.00%) |
| Validator with the classifier | 300,173 | 0.493 | 0.026 | 0 (0) | 0 (0.00%) |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? Among packets with the same kind of mark | The same, among all packets, for a party that reads marks | Does this bundle hold a capture? |
|---|---|---|---|
| Outside observer | 0.5002 [0.4998, 0.5005] | - | 0.4992 [0.4981, 0.5002] |
| Observer of every link | 0.5002 [0.4999, 0.5005] | - | 0.5021 [0.5008, 0.5034] |
| First relay | 0.5009 [0.4998, 0.5019] | 0.6102 [0.6093, 0.6111] | 0.4995 [0.4985, 0.5004] |
| Second relay | 0.5015 [0.4996, 0.5034] | 0.6106 [0.6092, 0.6121] | - |
| Validator | 0.5006 [0.4994, 0.5017] | - | 0.5002 [0.4988, 0.5016] |
| Content server, on arrival | 0.5000 [0.4996, 0.5004] | - | - |
| One node, every role | 0.5009 [0.4996, 0.5020] | 0.6102 [0.6092, 0.6111] | 0.5057 [0.5051, 0.5063] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 100000 | 3.01 | 1.33 | 960 | 55 / 53 / 71 / 310 | 11 | 6.84% |
| top 1% | 815 | 28.78 | 1.33 | 960 | 91 / 65 / 220 / 310 | 48 | 53.97% |
| top 5% | 4353 | 16.39 | 1.33 | 960 | 67 / 56 / 156 / 310 | 23 | 25.69% |
| other 95% | 95647 | 2.40 | 1.33 | 960 | 51 / 52 / 65 / 105 | 8 | 0.82% |

Largest queue at a second relay at the daily mark: 1,046 packets, released in batches of up to 18, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 1,197 (0.40%). Devices that take more than the 768 captures a day they can send: 0.19%.

Per run: 0.3 s to simulate, 4.6 s to score, 0.29 GB peak.

## H3_filler, 300 devices

the filler test. 0 system decoys, 400 runs, 351,316 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.35% [0.20, 0.53] | 0.33% [0.25, 0.41] | 0.33% [0.31, 0.36] | 0.33% [0.30, 0.36] | 0.32% [0.30, 0.34] |
| Validator | pass | 0.30% [0.14, 0.49] | 0.39% [0.30, 0.48] | 0.39% [0.36, 0.42] | 0.39% [0.36, 0.42] | 0.37% [0.36, 0.39] |
| Passive observer with the classifier | pass | 0.44% [0.24, 0.69] | 0.31% [0.23, 0.41] | 0.34% [0.31, 0.37] | 0.33% [0.31, 0.36] | 0.34% [0.32, 0.36] |
| Observer of every link with the classifier | pass | 0.38% [0.20, 0.58] | 0.29% [0.22, 0.38] | 0.31% [0.29, 0.34] | 0.31% [0.28, 0.34] | 0.33% [0.31, 0.35] |
| First relay with the classifier | pass | 0.36% [0.28, 0.46] | 0.36% [0.32, 0.40] | 0.33% [0.32, 0.34] | 0.34% [0.33, 0.35] | 0.33% [0.32, 0.34] |
| One node, every role, with the classifier | pass | 0.34% [0.28, 0.40] | 0.34% [0.31, 0.37] | 0.33% [0.32, 0.34] | 0.33% [0.32, 0.34] | 0.33% [0.33, 0.34] |
| Validator with the classifier | pass | 0.22% [0.09, 0.39] | 0.32% [0.23, 0.42] | 0.38% [0.35, 0.41] | 0.36% [0.33, 0.40] | 0.36% [0.34, 0.38] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 351,316 | 0.503 | 0.006 | 0 (0) | 0 (0.00%) |
| Validator | 351,316 | 0.497 | 0.007 | 0 (0) | 0 (0.00%) |
| Passive observer with the classifier | 351,316 | 0.485 | 0.007 | 0 (0) | 0 (0.00%) |
| Observer of every link with the classifier | 351,316 | 0.514 | 0.006 | 0 (0) | 0 (0.00%) |
| First relay with the classifier | 7,026,320 | 0.502 | 0.007 | 0 (0) | 0 (0.00%) |
| One node, every role, with the classifier | 7,026,320 | 0.493 | 0.007 | 0 (0) | 0 (0.00%) |
| Validator with the classifier | 351,316 | 0.491 | 0.008 | 0 (0) | 0 (0.00%) |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? Among packets with the same kind of mark | The same, among all packets, for a party that reads marks | Does this bundle hold a capture? |
|---|---|---|---|
| Outside observer | 0.4997 [0.4993, 0.5000] | - | 0.4998 [0.4987, 0.5007] |
| Observer of every link | 0.4997 [0.4993, 0.5000] | - | 0.5016 [0.5005, 0.5028] |
| First relay | 0.5002 [0.4991, 0.5013] | 0.6095 [0.6086, 0.6103] | 0.5002 [0.4992, 0.5011] |
| Second relay | 0.5004 [0.4988, 0.5020] | 0.6097 [0.6083, 0.6109] | - |
| Validator | 0.4998 [0.4987, 0.5008] | - | 0.4991 [0.4981, 0.5002] |
| Content server, on arrival | 0.4994 [0.4989, 0.4998] | - | - |
| One node, every role | 0.5002 [0.4991, 0.5012] | 0.6095 [0.6086, 0.6104] | 0.5041 [0.5035, 0.5047] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 120000 | 2.96 | 1.33 | 960 | 55 / 53 / 70 / 315 | 11 | 6.70% |
| top 1% | 977 | 28.91 | 1.33 | 960 | 91 / 65 / 214 / 315 | 47 | 54.44% |
| top 5% | 5078 | 16.43 | 1.33 | 960 | 67 / 56 / 152 / 315 | 23 | 25.71% |
| other 95% | 114922 | 2.36 | 1.33 | 960 | 51 / 52 / 65 / 102 | 8 | 0.79% |

Largest queue at a second relay at the daily mark: 3,027 packets, released in batches of up to 51, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 1,951 (0.55%). Devices that take more than the 768 captures a day they can send: 0.20%.

Per run: 1.2 s to simulate, 25.1 s to score, 0.59 GB peak.

## H3_control, 100 devices

control: everyone recognizes filler. 0 system decoys, 200 runs, 60,736 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | fail | 49.03% [43.22, 55.60] | 27.44% [24.90, 30.24] | 2.37% [1.93, 2.86] | 8.45% [7.79, 9.18] | 8.19% [7.94, 8.46] |
| Observer of every link | fail | 44.33% [37.70, 51.11] | 26.68% [24.20, 29.46] | 2.56% [2.10, 3.05] | 8.41% [7.80, 9.10] | 8.15% [7.90, 8.43] |
| Validator | fail | 48.59% [42.69, 54.50] | 27.28% [24.86, 29.85] | 2.38% [1.94, 2.86] | 8.42% [7.81, 9.07] | 8.10% [7.83, 8.41] |
| Content channel server | fail | 43.97% [39.12, 49.02] | 25.78% [23.73, 28.16] | 3.28% [2.81, 3.75] | 8.74% [8.19, 9.34] | 8.74% [8.20, 9.28] |
| Second relay, reads the marks | fail | 46.99% [41.82, 52.43] | 27.05% [24.69, 29.66] | 2.53% [2.09, 2.98] | 8.48% [7.89, 9.08] | 8.21% [7.95, 8.51] |
| First relay | fail | 48.35% [42.67, 54.35] | 27.38% [24.89, 30.23] | 2.39% [1.93, 2.87] | 8.45% [7.80, 9.11] | 8.16% [7.90, 8.46] |
| C | fail | 48.51% [42.74, 54.61] | 27.44% [24.97, 29.99] | 2.41% [1.94, 2.87] | 8.48% [7.84, 9.16] | 8.16% [7.90, 8.44] |
| Gatekeeper | fail | 49.35% [43.83, 55.54] | 27.77% [25.12, 30.46] | 2.31% [1.88, 2.80] | 8.49% [7.86, 9.15] | 8.16% [7.91, 8.45] |
| One node, every role | fail | 46.76% [41.73, 52.54] | 26.97% [24.65, 29.46] | 2.60% [2.16, 3.05] | 8.51% [7.90, 9.11] | 8.21% [7.94, 8.49] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 60,736 | 0.582 | 0.260 | 357 (63) | 0 (0.00%) |
| Observer of every link | 60,736 | 0.575 | 0.259 | 332 (58) | 0 (0.00%) |
| Validator | 60,736 | 0.577 | 0.295 | 536 (88) | 0 (0.00%) |
| Content channel server | 121,472 | 0.591 | 0.296 | 1,312 (266) | 0 (0.00%) |
| Second relay, reads the marks | 1,214,720 | 0.576 | 0.264 | 7,018 (1,238) | 0 (0.00%) |
| First relay | 1,214,720 | 0.576 | 0.260 | 7,140 (1,260) | 0 (0.00%) |
| C | 1,032,512 | 0.576 | 0.260 | 6,069 (1,071) | 0 (0.00%) |
| Gatekeeper | 182,208 | 0.575 | 0.259 | 988 (184) | 0 (0.00%) |
| One node, every role | 1,214,720 | 0.578 | 0.296 | 7,559 (1,378) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 20000 | 3.03 | 1.33 | 960 | 55 / 53 / 71 / 306 | 11 | 7.12% |
| top 1% | 172 | 28.38 | 1.33 | 960 | 88 / 64 / 211 / 306 | 45 | 54.15% |
| top 5% | 877 | 16.46 | 1.33 | 960 | 66 / 56 / 149 / 306 | 23 | 26.58% |
| other 95% | 19123 | 2.42 | 1.33 | 960 | 51 / 52 / 65 / 89 | 8 | 0.88% |

Largest queue at a second relay at the daily mark: 1,018 packets, released in batches of up to 17, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 252 (0.41%). Devices that take more than the 768 captures a day they can send: 0.19%. Every-link observer, correlation with the true captures per bundle: 1.00.

Per run: 0.3 s to simulate, 0.8 s to score, 0.59 GB peak.

## H3_control, 300 devices

control: everyone recognizes filler. 0 system decoys, 200 runs, 170,733 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | fail | 25.31% [22.26, 28.67] | 12.21% [10.98, 13.68] | 0.95% [0.76, 1.16] | 3.50% [3.24, 3.76] | 3.19% [3.05, 3.34] |
| Observer of every link | fail | 20.91% [17.78, 24.49] | 11.51% [10.23, 13.00] | 1.15% [0.96, 1.35] | 3.49% [3.23, 3.76] | 3.20% [3.07, 3.35] |
| Validator | fail | 23.69% [20.62, 27.11] | 11.88% [10.67, 13.31] | 1.05% [0.86, 1.26] | 3.50% [3.24, 3.75] | 3.23% [3.09, 3.37] |
| Content channel server | fail | 20.12% [17.80, 22.69] | 11.18% [10.11, 12.41] | 1.29% [1.11, 1.49] | 3.53% [3.31, 3.76] | 3.53% [3.32, 3.74] |
| Second relay, reads the marks | fail | 24.04% [21.30, 27.19] | 11.92% [10.80, 13.25] | 1.03% [0.84, 1.23] | 3.49% [3.25, 3.72] | 3.22% [3.09, 3.38] |
| First relay | fail | 25.50% [22.71, 28.67] | 12.20% [11.02, 13.58] | 0.93% [0.74, 1.15] | 3.47% [3.25, 3.71] | 3.20% [3.06, 3.35] |
| C | fail | 25.63% [22.98, 28.89] | 12.25% [11.09, 13.63] | 0.91% [0.72, 1.11] | 3.47% [3.23, 3.74] | 3.20% [3.06, 3.34] |
| Gatekeeper | fail | 25.59% [22.70, 28.88] | 12.28% [11.07, 13.62] | 0.91% [0.73, 1.12] | 3.48% [3.25, 3.73] | 3.20% [3.07, 3.36] |
| One node, every role | fail | 23.70% [21.09, 26.80] | 11.87% [10.74, 13.10] | 1.05% [0.87, 1.24] | 3.49% [3.27, 3.72] | 3.23% [3.09, 3.37] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 170,733 | 0.614 | 0.108 | 0 (0) | 0 (0.00%) |
| Observer of every link | 170,733 | 0.616 | 0.106 | 0 (0) | 0 (0.00%) |
| Validator | 170,733 | 0.609 | 0.112 | 0 (0) | 49 (0.03%) |
| Content channel server | 341,466 | 0.617 | 0.111 | 0 (0) | 92 (0.03%) |
| Second relay, reads the marks | 3,414,660 | 0.613 | 0.111 | 0 (0) | 0 (0.00%) |
| First relay | 3,414,660 | 0.613 | 0.108 | 0 (0) | 0 (0.00%) |
| C | 2,902,461 | 0.614 | 0.108 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 512,199 | 0.611 | 0.107 | 0 (0) | 0 (0.00%) |
| One node, every role | 3,414,660 | 0.613 | 0.111 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 60000 | 2.90 | 1.33 | 960 | 54 / 53 / 68 / 315 | 11 | 6.19% |
| top 1% | 458 | 28.87 | 1.33 | 960 | 85 / 64 / 196 / 315 | 42 | 52.74% |
| top 5% | 2405 | 16.39 | 1.33 | 960 | 65 / 55 / 139 / 315 | 21 | 24.40% |
| other 95% | 57595 | 2.33 | 1.33 | 960 | 51 / 52 / 65 / 102 | 8 | 0.87% |

Largest queue at a second relay at the daily mark: 3,027 packets, released in batches of up to 51, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 973 (0.57%). Devices that take more than the 768 captures a day they can send: 0.20%. Every-link observer, correlation with the true captures per bundle: 1.00.

Per run: 1.2 s to simulate, 2.0 s to score, 0.59 GB peak.

## H3_plant_split, 100 devices

the filler test, planted mistake: filler fully recognizable by size. 0 system decoys, 400 runs, 119,225 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | 0.00% [0.00, 0.00] | 0.55% [0.50, 0.60] | 0.42% [0.38, 0.46] | 0.43% [0.40, 0.46] |
| Validator | pass | 1.23% [0.74, 1.79] | 1.06% [0.80, 1.33] | 1.08% [1.00, 1.17] | 1.08% [0.99, 1.16] | 1.10% [1.03, 1.16] |
| Passive observer with the classifier | fail | 43.59% [40.02, 47.71] | 25.77% [24.13, 27.53] | 2.29% [2.00, 2.63] | 7.92% [7.54, 8.32] | 7.71% [7.51, 7.95] |
| Observer of every link with the classifier | fail | 43.73% [39.57, 48.05] | 25.59% [24.02, 27.32] | 2.37% [2.07, 2.67] | 7.94% [7.56, 8.32] | 7.72% [7.50, 7.93] |
| First relay with the classifier | fail | 26.62% [25.28, 28.17] | 16.60% [15.82, 17.38] | 2.67% [2.51, 2.85] | 6.01% [5.80, 6.22] | 5.99% [5.84, 6.14] |
| One node, every role, with the classifier | fail | 27.04% [25.61, 28.52] | 16.77% [15.99, 17.56] | 2.66% [2.50, 2.84] | 6.04% [5.83, 6.26] | 6.01% [5.86, 6.16] |
| Validator with the classifier | fail | 37.58% [34.39, 41.01] | 23.87% [22.50, 25.52] | 2.66% [2.37, 2.96] | 7.74% [7.39, 8.08] | 7.58% [7.38, 7.83] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 119,225 | 0.460 | 0.067 | 0 (0) | 0 (0.00%) |
| Validator | 119,225 | 0.506 | 0.020 | 0 (0) | 0 (0.00%) |
| Passive observer with the classifier | 119,225 | 0.562 | 0.208 | 42 (3) | 0 (0.00%) |
| Observer of every link with the classifier | 119,225 | 0.563 | 0.207 | 42 (3) | 0 (0.00%) |
| First relay with the classifier | 2,384,500 | 0.571 | 0.151 | 0 (0) | 0 (0.00%) |
| One node, every role, with the classifier | 2,384,500 | 0.572 | 0.148 | 0 (0) | 14 (0.00%) |
| Validator with the classifier | 119,225 | 0.565 | 0.209 | 8 (8) | 12 (0.01%) |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? Among packets with the same kind of mark | The same, among all packets, for a party that reads marks | Does this bundle hold a capture? |
|---|---|---|---|
| Outside observer | 0.9877 [0.9877, 0.9878] | - | 0.9951 [0.9950, 0.9953] |
| Observer of every link | 0.9877 [0.9877, 0.9878] | - | 0.9952 [0.9951, 0.9954] |
| First relay | 0.9997 [0.9997, 0.9997] | 0.9998 [0.9998, 0.9998] | 0.6854 [0.6836, 0.6872] |
| Second relay | 0.9997 [0.9997, 0.9997] | 0.9998 [0.9998, 0.9998] | - |
| Validator | 0.9946 [0.9946, 0.9947] | - | 0.9778 [0.9773, 0.9783] |
| Content server, on arrival | 0.9879 [0.9878, 0.9879] | - | - |
| One node, every role | 0.9997 [0.9997, 0.9997] | 0.9998 [0.9998, 0.9998] | 0.6779 [0.6761, 0.6796] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 40000 | 3.00 | 1.33 | 960 | 55 / 53 / 71 / 306 | 11 | 6.86% |
| top 1% | 332 | 29.12 | 1.33 | 960 | 89 / 64 / 218 / 306 | 45 | 53.68% |
| top 5% | 1706 | 16.56 | 1.33 | 960 | 66 / 56 / 150 / 306 | 23 | 26.24% |
| other 95% | 38294 | 2.39 | 1.33 | 960 | 51 / 52 / 65 / 105 | 8 | 0.75% |

Largest queue at a second relay at the daily mark: 1,033 packets, released in batches of up to 18, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 550 (0.46%). Devices that take more than the 768 captures a day they can send: 0.19%.

Per run: 0.3 s to simulate, 4.3 s to score, 0.59 GB peak.

## H3_plant_size, 100 devices

the filler test, planted mistake: filler sizes from the lower 90% of the range. 0 system decoys, 400 runs, 119,225 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.93% [0.43, 1.47] | 1.15% [0.90, 1.44] | 1.00% [0.92, 1.09] | 1.04% [0.95, 1.13] | 1.05% [0.99, 1.12] |
| Validator | pass | 1.23% [0.72, 1.78] | 1.06% [0.80, 1.34] | 1.08% [1.00, 1.17] | 1.08% [0.99, 1.16] | 1.10% [1.04, 1.16] |
| Passive observer with the classifier | fail | 16.82% [14.76, 19.12] | 10.39% [9.46, 11.36] | 1.91% [1.73, 2.10] | 3.94% [3.70, 4.19] | 3.86% [3.71, 4.02] |
| Observer of every link with the classifier | fail | 17.32% [15.00, 19.87] | 10.54% [9.54, 11.57] | 1.92% [1.76, 2.10] | 3.99% [3.71, 4.25] | 3.88% [3.72, 4.05] |
| First relay with the classifier | pass | 3.68% [3.40, 3.97] | 2.84% [2.72, 2.96] | 1.34% [1.32, 1.37] | 1.70% [1.66, 1.74] | 1.73% [1.70, 1.76] |
| One node, every role, with the classifier | pass | 3.57% [3.31, 3.82] | 2.72% [2.59, 2.84] | 1.33% [1.31, 1.36] | 1.66% [1.63, 1.70] | 1.69% [1.66, 1.72] |
| Validator with the classifier | fail | 6.59% [5.12, 8.19] | 4.51% [3.88, 5.17] | 1.47% [1.35, 1.59] | 2.20% [2.04, 2.37] | 2.20% [2.09, 2.32] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 119,225 | 0.499 | 0.016 | 0 (0) | 0 (0.00%) |
| Validator | 119,225 | 0.506 | 0.020 | 0 (0) | 0 (0.00%) |
| Passive observer with the classifier | 119,225 | 0.587 | 0.074 | 0 (0) | 0 (0.00%) |
| Observer of every link with the classifier | 119,225 | 0.560 | 0.068 | 0 (0) | 0 (0.00%) |
| First relay with the classifier | 2,384,500 | 0.549 | 0.032 | 0 (0) | 0 (0.00%) |
| One node, every role, with the classifier | 2,384,500 | 0.536 | 0.032 | 0 (0) | 0 (0.00%) |
| Validator with the classifier | 119,225 | 0.556 | 0.036 | 0 (0) | 0 (0.00%) |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? Among packets with the same kind of mark | The same, among all packets, for a party that reads marks | Does this bundle hold a capture? |
|---|---|---|---|
| Outside observer | 0.5844 [0.5839, 0.5850] | - | 0.6118 [0.6097, 0.6138] |
| Observer of every link | 0.5844 [0.5839, 0.5850] | - | 0.6119 [0.6099, 0.6140] |
| First relay | 0.6331 [0.6321, 0.6340] | 0.7133 [0.7125, 0.7141] | 0.5314 [0.5304, 0.5324] |
| Second relay | 0.6314 [0.6300, 0.6328] | 0.7120 [0.7109, 0.7131] | - |
| Validator | 0.5788 [0.5775, 0.5800] | - | 0.5567 [0.5546, 0.5587] |
| Content server, on arrival | 0.5800 [0.5793, 0.5807] | - | - |
| One node, every role | 0.6331 [0.6320, 0.6341] | 0.7133 [0.7125, 0.7141] | 0.5267 [0.5259, 0.5274] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 40000 | 3.00 | 1.33 | 960 | 55 / 53 / 71 / 306 | 11 | 6.86% |
| top 1% | 332 | 29.12 | 1.33 | 960 | 89 / 64 / 218 / 306 | 45 | 53.68% |
| top 5% | 1706 | 16.56 | 1.33 | 960 | 66 / 56 / 150 / 306 | 23 | 26.24% |
| other 95% | 38294 | 2.39 | 1.33 | 960 | 51 / 52 / 65 / 105 | 8 | 0.75% |

Largest queue at a second relay at the daily mark: 1,033 packets, released in batches of up to 18, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 550 (0.46%). Devices that take more than the 768 captures a day they can send: 0.19%.

Per run: 0.3 s to simulate, 4.5 s to score, 0.59 GB peak.

## H3_plant_order, 100 devices

the filler test, planted mistake: real packets first in every bundle. 0 system decoys, 1000 runs, 300,173 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.92% [0.63, 1.25] | 0.90% [0.75, 1.06] | 0.97% [0.93, 1.02] | 0.96% [0.91, 1.01] | 0.98% [0.95, 1.02] |
| Validator | pass | 1.04% [0.71, 1.41] | 0.97% [0.80, 1.15] | 1.08% [1.03, 1.13] | 1.05% [1.00, 1.11] | 1.07% [1.03, 1.11] |
| Passive observer with the classifier | pass | 1.09% [0.76, 1.47] | 0.95% [0.80, 1.11] | 1.03% [0.98, 1.08] | 1.01% [0.96, 1.06] | 1.02% [0.98, 1.05] |
| Observer of every link with the classifier | pass | 0.78% [0.52, 1.08] | 0.90% [0.75, 1.04] | 0.98% [0.93, 1.04] | 0.96% [0.91, 1.01] | 0.96% [0.92, 1.00] |
| First relay with the classifier | pass | 1.37% [1.26, 1.48] | 1.29% [1.24, 1.34] | 1.06% [1.05, 1.08] | 1.12% [1.10, 1.13] | 1.11% [1.10, 1.12] |
| One node, every role, with the classifier | pass | 1.22% [1.12, 1.33] | 1.14% [1.10, 1.19] | 1.03% [1.02, 1.04] | 1.06% [1.04, 1.07] | 1.06% [1.05, 1.07] |
| Validator with the classifier | pass | 0.84% [0.56, 1.19] | 1.06% [0.90, 1.25] | 1.06% [1.00, 1.11] | 1.06% [1.00, 1.11] | 1.06% [1.03, 1.10] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 300,173 | 0.501 | 0.017 | 0 (0) | 0 (0.00%) |
| Validator | 300,173 | 0.506 | 0.022 | 0 (0) | 0 (0.00%) |
| Passive observer with the classifier | 300,173 | 0.503 | 0.024 | 0 (0) | 0 (0.00%) |
| Observer of every link with the classifier | 300,173 | 0.497 | 0.021 | 0 (0) | 0 (0.00%) |
| First relay with the classifier | 6,003,460 | 0.503 | 0.020 | 0 (0) | 0 (0.00%) |
| One node, every role, with the classifier | 6,003,460 | 0.496 | 0.021 | 0 (0) | 0 (0.00%) |
| Validator with the classifier | 300,173 | 0.493 | 0.026 | 0 (0) | 0 (0.00%) |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? Among packets with the same kind of mark | The same, among all packets, for a party that reads marks | Does this bundle hold a capture? |
|---|---|---|---|
| Outside observer | 0.8824 [0.8809, 0.8839] | - | 0.4988 [0.4978, 0.4999] |
| Observer of every link | 0.8824 [0.8809, 0.8839] | - | 0.5025 [0.5012, 0.5038] |
| First relay | 0.6082 [0.6076, 0.6088] | 0.6940 [0.6936, 0.6944] | 0.5030 [0.5021, 0.5039] |
| Second relay | 0.5015 [0.4996, 0.5034] | 0.6106 [0.6092, 0.6122] | - |
| Validator | 0.5006 [0.4994, 0.5017] | - | 0.5002 [0.4989, 0.5016] |
| Content server, on arrival | 0.5000 [0.4995, 0.5004] | - | - |
| One node, every role | 0.6082 [0.6076, 0.6088] | 0.6940 [0.6936, 0.6944] | 0.5069 [0.5063, 0.5074] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 100000 | 3.01 | 1.33 | 960 | 55 / 53 / 71 / 310 | 11 | 6.84% |
| top 1% | 815 | 28.78 | 1.33 | 960 | 91 / 65 / 220 / 310 | 48 | 53.97% |
| top 5% | 4353 | 16.39 | 1.33 | 960 | 67 / 56 / 156 / 310 | 23 | 25.69% |
| other 95% | 95647 | 2.40 | 1.33 | 960 | 51 / 52 / 65 / 105 | 8 | 0.82% |

Largest queue at a second relay at the daily mark: 1,046 packets, released in batches of up to 18, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 1,197 (0.40%). Devices that take more than the 768 captures a day they can send: 0.19%.

Per run: 0.3 s to simulate, 4.5 s to score, 0.59 GB peak.

## H3_plant_hold, 100 devices

the filler test, planted mistake: the first relay holds filler 10 s longer. 0 system decoys, 400 runs, 119,225 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 1.27% [0.72, 1.92] | 1.46% [1.18, 1.75] | 0.92% [0.85, 0.99] | 1.05% [0.97, 1.13] | 1.06% [1.01, 1.12] |
| Validator | pass | 1.23% [0.76, 1.78] | 1.06% [0.79, 1.34] | 1.08% [1.00, 1.16] | 1.08% [0.99, 1.17] | 1.10% [1.03, 1.16] |
| Passive observer with the classifier | pass | 1.30% [0.71, 1.95] | 1.03% [0.75, 1.31] | 1.02% [0.94, 1.11] | 1.02% [0.93, 1.12] | 1.01% [0.94, 1.07] |
| Observer of every link with the classifier | pass | 1.17% [0.64, 1.75] | 1.02% [0.77, 1.30] | 1.00% [0.92, 1.08] | 1.00% [0.92, 1.09] | 0.95% [0.90, 1.01] |
| First relay with the classifier | pass | 3.71% [3.44, 3.97] | 2.86% [2.73, 2.98] | 1.37% [1.35, 1.40] | 1.73% [1.69, 1.77] | 1.72% [1.70, 1.75] |
| One node, every role, with the classifier | pass | 3.77% [3.50, 4.04] | 2.91% [2.78, 3.04] | 1.39% [1.36, 1.41] | 1.75% [1.71, 1.79] | 1.74% [1.71, 1.76] |
| Validator with the classifier | pass | 0.55% [0.21, 0.97] | 0.94% [0.70, 1.21] | 1.03% [0.95, 1.11] | 1.01% [0.93, 1.09] | 1.06% [1.00, 1.12] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 119,225 | 0.499 | 0.016 | 0 (0) | 0 (0.00%) |
| Validator | 119,225 | 0.506 | 0.020 | 0 (0) | 0 (0.00%) |
| Passive observer with the classifier | 119,225 | 0.515 | 0.022 | 0 (0) | 0 (0.00%) |
| Observer of every link with the classifier | 119,225 | 0.518 | 0.021 | 0 (0) | 0 (0.00%) |
| First relay with the classifier | 2,384,500 | 0.516 | 0.035 | 0 (0) | 0 (0.00%) |
| One node, every role, with the classifier | 2,384,500 | 0.512 | 0.036 | 0 (0) | 0 (0.00%) |
| Validator with the classifier | 119,225 | 0.494 | 0.023 | 0 (0) | 0 (0.00%) |

Telling filler from real packets: the area under the ROC curve within a clock hour. 0.5 is a coin, 1 is always right.

| Party | Is this packet real? Among packets with the same kind of mark | The same, among all packets, for a party that reads marks | Does this bundle hold a capture? |
|---|---|---|---|
| Outside observer | 0.5000 [0.4994, 0.5005] | - | 0.4991 [0.4974, 0.5008] |
| Observer of every link | 0.5000 [0.4994, 0.5005] | - | 0.5019 [0.5000, 0.5038] |
| First relay | 0.6061 [0.6045, 0.6077] | 0.6922 [0.6910, 0.6935] | 0.5279 [0.5267, 0.5291] |
| Second relay | 0.5083 [0.5049, 0.5117] | 0.6158 [0.6134, 0.6183] | - |
| Validator | 0.5004 [0.4986, 0.5023] | - | 0.5005 [0.4981, 0.5026] |
| Content server, on arrival | 0.5000 [0.4993, 0.5007] | - | - |
| One node, every role | 0.6061 [0.6046, 0.6077] | 0.6922 [0.6910, 0.6935] | 0.5262 [0.5254, 0.5269] |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 40000 | 3.00 | 1.33 | 960 | 55 / 53 / 71 / 306 | 11 | 6.86% |
| top 1% | 332 | 29.12 | 1.33 | 960 | 89 / 64 / 218 / 306 | 45 | 53.68% |
| top 5% | 1706 | 16.56 | 1.33 | 960 | 66 / 56 / 150 / 306 | 23 | 26.24% |
| other 95% | 38294 | 2.39 | 1.33 | 960 | 51 / 52 / 65 / 105 | 8 | 0.75% |

Largest queue at a second relay at the daily mark: 1,033 packets, released in batches of up to 18, the last one 59 minutes after the mark.

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 550 (0.46%). Devices that take more than the 768 captures a day they can send: 0.19%.

Per run: 0.3 s to simulate, 4.4 s to score, 0.59 GB peak.

## H3_none, 10 devices

no filler schedule: no bundles, no filler, no marks. 0 system decoys, 400 runs, 81,048 records. A plain guess: 10.00%. Pass bar for the top 1%: 50.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | fail | 95.75% [92.48, 98.07] | 84.97% [82.37, 87.20] | 33.74% [32.57, 34.85] | 41.34% [40.40, 42.36] | 41.34% [40.33, 42.38] |
| Content channel server | fail | 95.46% [92.00, 97.86] | 84.83% [82.49, 87.11] | 36.81% [35.64, 37.95] | 43.93% [43.01, 44.94] | 43.93% [43.01, 44.95] |
| First relay | fail | 95.73% [92.50, 98.14] | 84.96% [82.39, 87.38] | 33.74% [32.66, 34.82] | 41.34% [40.29, 42.39] | 41.34% [40.33, 42.38] |
| C | fail | 95.75% [92.64, 97.97] | 85.02% [82.34, 87.40] | 33.71% [32.60, 34.82] | 41.32% [40.38, 42.37] | 41.32% [40.35, 42.40] |
| Gatekeeper | fail | 95.67% [92.42, 98.04] | 85.01% [82.32, 87.43] | 33.83% [32.65, 34.88] | 41.42% [40.48, 42.42] | 41.42% [40.49, 42.44] |
| One node, every role | fail | 95.71% [92.56, 97.96] | 85.01% [82.46, 87.40] | 34.03% [32.93, 35.12] | 41.59% [40.65, 42.64] | 41.33% [40.33, 42.43] |
| Validator | fail | 94.76% [91.61, 97.08] | 82.71% [79.96, 85.14] | 35.24% [34.19, 36.30] | 42.28% [41.35, 43.29] | 42.30% [41.28, 43.32] |
| Second relay, reads the marks | fail | 95.70% [92.54, 97.94] | 85.05% [82.35, 87.49] | 33.84% [32.77, 34.93] | 41.43% [40.47, 42.41] | 41.43% [40.46, 42.47] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 81,048 | 0.670 | 1.000 | 79,581 (33,230) | 48,470 (59.80%) |
| Content channel server | 162,096 | 0.679 | 1.000 | 159,880 (70,813) | 119,021 (73.43%) |
| First relay | 1,620,960 | 0.670 | 1.000 | 1,591,654 (664,575) | 969,863 (59.83%) |
| C | 1,377,816 | 0.670 | 1.000 | 1,352,503 (564,567) | 824,063 (59.81%) |
| Gatekeeper | 243,144 | 0.670 | 1.000 | 238,682 (99,854) | 147,249 (60.56%) |
| One node, every role | 1,620,960 | 0.671 | 1.000 | 1,591,976 (668,811) | 996,845 (61.50%) |
| Validator | 81,048 | 0.673 | 1.000 | 80,154 (34,094) | 52,613 (64.92%) |
| Second relay, reads the marks | 1,620,960 | 0.670 | 1.000 | 1,591,542 (666,103) | 979,421 (60.42%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.02 | 0.10 | 73 | 19 / 19 / 28 / 40 | 0 | 0.00% |
| top 1% | 13 | 25.03 | 0.83 | 601 | 19 / 19 / 28 / 37 | 0 | 0.00% |
| top 5% | 120 | 14.32 | 0.48 | 344 | 19 / 19 / 28 / 39 | 0 | 0.00% |
| other 95% | 3880 | 2.67 | 0.09 | 64 | 19 / 19 / 28 / 40 | 0 | 0.00% |

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 0.

Per run: 0.0 s to simulate, 0.7 s to score, 0.59 GB peak.

## H3_none, 30 devices

no filler schedule: no bundles, no filler, no marks. 0 system decoys, 400 runs, 81,761 records. A plain guess: 3.33%. Pass bar for the top 1%: 16.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | fail | 83.55% [78.71, 87.75] | 59.37% [56.65, 62.04] | 11.44% [10.65, 12.25] | 22.47% [21.65, 23.31] | 22.56% [21.75, 23.50] |
| Content channel server | fail | 82.81% [78.17, 86.85] | 59.84% [57.25, 62.35] | 13.11% [12.28, 13.93] | 23.87% [23.10, 24.76] | 23.87% [23.07, 24.70] |
| First relay | fail | 83.55% [78.43, 87.56] | 59.37% [56.72, 62.11] | 11.43% [10.65, 12.22] | 22.47% [21.62, 23.33] | 22.56% [21.75, 23.45] |
| C | fail | 83.55% [78.74, 87.75] | 59.37% [56.70, 62.14] | 11.41% [10.66, 12.20] | 22.45% [21.64, 23.31] | 22.54% [21.66, 23.41] |
| Gatekeeper | fail | 83.44% [78.60, 87.59] | 59.30% [56.55, 62.09] | 11.47% [10.68, 12.30] | 22.49% [21.68, 23.35] | 22.57% [21.71, 23.45] |
| One node, every role | fail | 83.46% [78.54, 87.57] | 59.40% [56.72, 62.12] | 11.59% [10.81, 12.39] | 22.59% [21.81, 23.39] | 22.54% [21.71, 23.38] |
| Validator | fail | 80.63% [75.45, 84.82] | 57.69% [54.95, 60.40] | 12.64% [11.87, 13.45] | 23.01% [22.19, 23.89] | 23.13% [22.31, 23.97] |
| Second relay, reads the marks | fail | 83.51% [78.95, 87.48] | 59.38% [56.65, 62.25] | 11.47% [10.70, 12.29] | 22.50% [21.69, 23.39] | 22.59% [21.78, 23.46] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 81,761 | 0.653 | 0.842 | 35,647 (11,079) | 7,278 (8.90%) |
| Content channel server | 163,522 | 0.653 | 0.912 | 77,534 (24,788) | 16,553 (10.12%) |
| First relay | 1,635,220 | 0.654 | 0.844 | 713,072 (221,660) | 145,322 (8.89%) |
| C | 1,389,937 | 0.654 | 0.843 | 604,342 (188,076) | 123,493 (8.88%) |
| Gatekeeper | 245,283 | 0.653 | 0.844 | 107,029 (33,272) | 21,848 (8.91%) |
| One node, every role | 1,635,220 | 0.654 | 0.912 | 717,882 (223,945) | 147,151 (9.00%) |
| Validator | 81,761 | 0.654 | 0.886 | 40,707 (12,395) | 7,393 (9.04%) |
| Second relay, reads the marks | 1,635,220 | 0.653 | 0.851 | 711,477 (221,707) | 145,468 (8.90%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12000 | 3.05 | 0.10 | 73 | 19 / 19 / 28 / 39 | 0 | 0.00% |
| top 1% | 85 | 26.74 | 0.89 | 642 | 20 / 19 / 28 / 36 | 0 | 0.00% |
| top 5% | 510 | 15.77 | 0.52 | 378 | 19 / 19 / 28 / 38 | 0 | 0.00% |
| other 95% | 11490 | 2.48 | 0.08 | 60 | 19 / 19 / 28 / 39 | 0 | 0.00% |

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 0.

Per run: 0.1 s to simulate, 0.8 s to score, 0.59 GB peak.

## H3_none, 100 devices

no filler schedule: no bundles, no filler, no marks. 0 system decoys, 400 runs, 119,775 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | fail | 57.09% [52.85, 61.33] | 34.05% [31.97, 36.01] | 3.70% [3.31, 4.06] | 11.08% [10.55, 11.65] | 11.13% [10.68, 11.62] |
| Content channel server | fail | 57.48% [53.30, 61.75] | 34.90% [32.87, 36.90] | 4.22% [3.83, 4.64] | 11.68% [11.20, 12.23] | 11.68% [11.17, 12.22] |
| First relay | fail | 57.05% [52.47, 61.25] | 34.05% [32.10, 36.10] | 3.71% [3.34, 4.09] | 11.08% [10.56, 11.67] | 11.13% [10.67, 11.60] |
| C | fail | 57.06% [52.84, 61.35] | 34.05% [32.08, 36.06] | 3.70% [3.33, 4.08] | 11.08% [10.57, 11.65] | 11.13% [10.67, 11.59] |
| Gatekeeper | fail | 57.11% [53.08, 61.38] | 34.08% [32.12, 36.19] | 3.69% [3.32, 4.06] | 11.08% [10.57, 11.65] | 11.13% [10.67, 11.63] |
| One node, every role | fail | 57.09% [52.57, 61.54] | 34.13% [32.17, 36.15] | 3.75% [3.37, 4.16] | 11.14% [10.59, 11.68] | 11.13% [10.66, 11.61] |
| Validator | fail | 56.55% [52.43, 60.57] | 34.10% [32.17, 36.17] | 4.02% [3.65, 4.43] | 11.34% [10.81, 11.88] | 11.33% [10.88, 11.81] |
| Second relay, reads the marks | fail | 57.14% [52.83, 61.51] | 34.09% [32.22, 36.20] | 3.70% [3.31, 4.12] | 11.09% [10.56, 11.63] | 11.13% [10.68, 11.62] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 119,775 | 0.650 | 0.534 | 10,120 (2,724) | 430 (0.36%) |
| Content channel server | 239,550 | 0.646 | 0.835 | 20,960 (5,759) | 1,019 (0.43%) |
| First relay | 2,395,500 | 0.649 | 0.535 | 202,238 (54,444) | 8,638 (0.36%) |
| C | 2,036,175 | 0.650 | 0.534 | 171,708 (46,227) | 7,342 (0.36%) |
| Gatekeeper | 359,325 | 0.649 | 0.535 | 29,904 (8,076) | 1,294 (0.36%) |
| One node, every role | 2,395,500 | 0.649 | 0.831 | 202,283 (54,620) | 8,951 (0.37%) |
| Validator | 119,775 | 0.648 | 0.548 | 9,948 (2,683) | 477 (0.40%) |
| Second relay, reads the marks | 2,395,500 | 0.650 | 0.536 | 201,139 (54,171) | 8,638 (0.36%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 40000 | 3.00 | 0.10 | 72 | 19 / 19 / 28 / 40 | 0 | 0.00% |
| top 1% | 332 | 29.12 | 0.97 | 699 | 19 / 19 / 28 / 39 | 0 | 0.00% |
| top 5% | 1706 | 16.56 | 0.55 | 397 | 19 / 19 / 28 / 39 | 0 | 0.00% |
| other 95% | 38294 | 2.39 | 0.08 | 57 | 19 / 19 / 28 / 40 | 0 | 0.00% |

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 0.

Per run: 0.2 s to simulate, 2.2 s to score, 0.59 GB peak.

## H3_none, 300 devices

no filler schedule: no bundles, no filler, no marks. 0 system decoys, 400 runs, 353,267 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | fail | 36.38% [33.67, 39.11] | 19.52% [18.35, 20.68] | 1.36% [1.19, 1.53] | 5.74% [5.46, 6.02] | 5.74% [5.50, 6.03] |
| Content channel server | fail | 36.84% [34.04, 39.52] | 19.93% [18.86, 21.07] | 1.52% [1.36, 1.69] | 5.96% [5.68, 6.25] | 5.96% [5.69, 6.24] |
| First relay | fail | 36.39% [33.67, 39.19] | 19.52% [18.37, 20.66] | 1.36% [1.21, 1.54] | 5.74% [5.49, 6.02] | 5.74% [5.49, 6.01] |
| C | fail | 36.39% [33.54, 39.12] | 19.52% [18.35, 20.73] | 1.36% [1.20, 1.54] | 5.74% [5.47, 6.02] | 5.74% [5.49, 6.01] |
| Gatekeeper | fail | 36.35% [33.47, 39.13] | 19.50% [18.38, 20.68] | 1.37% [1.21, 1.54] | 5.74% [5.47, 6.03] | 5.74% [5.49, 6.01] |
| One node, every role | fail | 36.43% [33.74, 39.26] | 19.56% [18.41, 20.84] | 1.38% [1.22, 1.54] | 5.77% [5.50, 6.04] | 5.74% [5.49, 6.00] |
| Validator | fail | 36.66% [33.90, 39.46] | 19.71% [18.61, 20.92] | 1.40% [1.24, 1.57] | 5.81% [5.55, 6.11] | 5.81% [5.55, 6.09] |
| Second relay, reads the marks | fail | 36.42% [33.65, 39.13] | 19.53% [18.45, 20.70] | 1.36% [1.21, 1.53] | 5.74% [5.47, 6.02] | 5.74% [5.49, 6.01] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 353,267 | 0.654 | 0.279 | 2,701 (655) | 0 (0.00%) |
| Content channel server | 706,534 | 0.651 | 0.661 | 5,702 (1,358) | 1 (0.00%) |
| First relay | 7,065,340 | 0.654 | 0.280 | 53,983 (13,091) | 0 (0.00%) |
| C | 6,005,539 | 0.654 | 0.279 | 45,875 (11,123) | 0 (0.00%) |
| Gatekeeper | 1,059,801 | 0.654 | 0.279 | 7,830 (1,894) | 0 (0.00%) |
| One node, every role | 7,065,340 | 0.653 | 0.658 | 54,018 (13,068) | 1 (0.00%) |
| Validator | 353,267 | 0.651 | 0.293 | 2,740 (656) | 0 (0.00%) |
| Second relay, reads the marks | 7,065,340 | 0.654 | 0.282 | 53,565 (12,975) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 120000 | 2.96 | 0.10 | 71 | 19 / 19 / 28 / 40 | 0 | 0.00% |
| top 1% | 977 | 28.91 | 0.96 | 694 | 19 / 19 / 28 / 38 | 0 | 0.00% |
| top 5% | 5078 | 16.43 | 0.55 | 394 | 19 / 19 / 28 / 39 | 0 | 0.00% |
| other 95% | 114922 | 2.36 | 0.08 | 57 | 19 / 19 / 28 / 40 | 0 | 0.00% |

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 0.

Per run: 0.6 s to simulate, 16.3 s to score, 0.59 GB peak.

## H3_no_mark, 10 devices

the current design without the publication mark. 0 system decoys, 400 runs, 80,964 records. A plain guess: 10.00%. Pass bar for the top 1%: 50.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 6.25% [0.00, 22.69] | 9.12% [4.06, 15.39] | 9.69% [8.89, 10.52] | 9.61% [8.68, 10.59] | 9.63% [8.73, 10.57] |
| Observer of every link | undecided | 37.61% [13.88, 63.36] | 31.53% [23.60, 39.60] | 12.41% [11.58, 13.29] | 15.23% [14.07, 16.54] | 15.25% [14.03, 16.53] |
| Content channel server | pass | 18.37% [14.17, 22.74] | 19.57% [17.86, 21.39] | 19.37% [19.03, 19.70] | 19.40% [19.06, 19.75] | 19.40% [19.04, 19.74] |
| First relay | pass | 6.25% [0.00, 22.86] | 9.36% [4.55, 15.15] | 9.73% [8.94, 10.52] | 9.67% [8.76, 10.60] | 9.70% [8.79, 10.68] |
| C | pass | 6.73% [0.00, 22.17] | 9.90% [5.34, 15.38] | 9.67% [8.98, 10.37] | 9.71% [8.84, 10.67] | 9.74% [8.89, 10.68] |
| Gatekeeper | pass | 7.65% [0.43, 18.09] | 11.31% [7.40, 15.76] | 9.73% [9.24, 10.23] | 9.96% [9.35, 10.62] | 9.99% [9.33, 10.66] |
| One node, every role | pass | 8.09% [1.59, 21.12] | 11.08% [7.16, 15.62] | 10.66% [10.08, 11.28] | 10.72% [10.04, 11.49] | 9.80% [8.98, 10.65] |
| Validator | pass | 17.23% [13.03, 20.63] | 12.06% [10.68, 13.58] | 11.21% [10.92, 11.51] | 11.34% [11.03, 11.66] | 11.33% [11.02, 11.62] |
| Second relay, reads the marks | pass | 6.71% [0.00, 24.05] | 9.76% [5.04, 14.90] | 9.76% [9.06, 10.46] | 9.76% [8.92, 10.62] | 9.79% [8.91, 10.77] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 80,964 | 0.499 | 0.183 | 0 (0) | 0 (0.00%) |
| Observer of every link | 80,964 | 0.576 | 0.163 | 0 (0) | 0 (0.00%) |
| Content channel server | 161,928 | 0.603 | 1.000 | 83,596 (19,623) | 2,509 (1.55%) |
| First relay | 1,619,280 | 0.498 | 0.183 | 0 (0) | 0 (0.00%) |
| C | 1,376,388 | 0.500 | 0.199 | 0 (0) | 1 (0.00%) |
| Gatekeeper | 242,892 | 0.505 | 0.219 | 6 (0) | 0 (0.00%) |
| One node, every role | 1,619,280 | 0.548 | 1.000 | 83,797 (19,624) | 2,273 (0.14%) |
| Validator | 80,964 | 0.517 | 0.189 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 1,619,280 | 0.499 | 0.185 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 4000 | 3.02 | 1.33 | 960 | 32 / 30 / 44 / 329 | 10 | 3.72% |
| top 1% | 13 | 25.03 | 1.33 | 958 | 86 / 44 / 234 / 329 | 64 | 52.02% |
| top 5% | 120 | 14.32 | 1.33 | 960 | 43 / 31 / 148 / 329 | 21 | 16.09% |
| other 95% | 3880 | 2.67 | 1.33 | 960 | 30 / 30 / 43 / 132 | 8 | 1.58% |

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 84 (0.10%). Devices that take more than the 768 captures a day they can send: 0.03%. Every-link observer, correlation with the true captures per bundle: 0.36.

Per run: 0.1 s to simulate, 3.2 s to score, 0.59 GB peak.

## H3_no_mark, 30 devices

the current design without the publication mark. 0 system decoys, 400 runs, 81,446 records. A plain guess: 3.33%. Pass bar for the top 1%: 16.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 2.82% [0.00, 6.84] | 2.39% [1.17, 3.71] | 3.20% [2.89, 3.52] | 3.02% [2.67, 3.37] | 2.94% [2.62, 3.27] |
| Observer of every link | pass | 4.79% [0.78, 9.84] | 4.39% [2.69, 6.33] | 3.37% [3.07, 3.69] | 3.60% [3.22, 4.04] | 3.58% [3.20, 4.02] |
| Content channel server | pass | 6.85% [5.94, 7.84] | 6.58% [6.14, 7.04] | 6.78% [6.63, 6.94] | 6.74% [6.59, 6.89] | 6.74% [6.59, 6.89] |
| First relay | pass | 2.46% [0.00, 6.35] | 2.50% [1.32, 3.92] | 3.23% [2.93, 3.55] | 3.06% [2.73, 3.43] | 2.99% [2.68, 3.35] |
| C | pass | 2.37% [0.02, 6.19] | 2.51% [1.33, 3.92] | 3.26% [2.97, 3.57] | 3.09% [2.77, 3.42] | 3.02% [2.73, 3.36] |
| Gatekeeper | pass | 2.94% [1.01, 5.28] | 3.21% [2.17, 4.45] | 3.49% [3.26, 3.73] | 3.43% [3.17, 3.70] | 3.35% [3.12, 3.61] |
| One node, every role | pass | 2.91% [1.02, 6.27] | 3.07% [2.07, 4.22] | 3.66% [3.41, 3.91] | 3.52% [3.25, 3.81] | 3.09% [2.81, 3.38] |
| Validator | pass | 3.53% [2.25, 4.98] | 4.25% [3.57, 4.97] | 3.65% [3.46, 3.86] | 3.79% [3.59, 3.99] | 3.75% [3.59, 3.94] |
| Second relay, reads the marks | pass | 2.33% [0.07, 6.15] | 2.54% [1.47, 3.86] | 3.27% [2.99, 3.57] | 3.11% [2.81, 3.44] | 3.04% [2.76, 3.36] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 81,446 | 0.517 | 0.148 | 0 (0) | 0 (0.00%) |
| Observer of every link | 81,446 | 0.515 | 0.149 | 0 (0) | 0 (0.00%) |
| Content channel server | 162,892 | 0.585 | 1.000 | 1,967 (326) | 3 (0.00%) |
| First relay | 1,628,920 | 0.519 | 0.149 | 0 (0) | 0 (0.00%) |
| C | 1,384,582 | 0.518 | 0.151 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 244,338 | 0.499 | 0.165 | 0 (0) | 0 (0.00%) |
| One node, every role | 1,628,920 | 0.561 | 1.000 | 2,041 (317) | 3 (0.00%) |
| Validator | 81,446 | 0.516 | 0.109 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 1,628,920 | 0.517 | 0.150 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 12000 | 3.05 | 1.33 | 960 | 33 / 30 / 48 / 334 | 11 | 6.19% |
| top 1% | 85 | 26.74 | 1.33 | 961 | 64 / 39 / 201 / 334 | 42 | 46.59% |
| top 5% | 510 | 15.77 | 1.33 | 960 | 43 / 33 / 118 / 334 | 21 | 24.01% |
| other 95% | 11490 | 2.48 | 1.33 | 960 | 30 / 29 / 42 / 85 | 8 | 0.94% |

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 315 (0.39%). Devices that take more than the 768 captures a day they can send: 0.12%. Every-link observer, correlation with the true captures per bundle: 0.17.

Per run: 0.2 s to simulate, 4.2 s to score, 0.59 GB peak.

## H3_no_mark, 100 devices

the current design without the publication mark. 0 system decoys, 400 runs, 119,225 records. A plain guess: 1.00%. Pass bar for the top 1%: 5.00%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.92% [0.00, 2.56] | 0.82% [0.35, 1.46] | 1.04% [0.93, 1.15] | 0.99% [0.86, 1.15] | 0.97% [0.86, 1.08] |
| Observer of every link | pass | 1.18% [0.00, 3.62] | 1.44% [0.67, 2.55] | 0.99% [0.89, 1.10] | 1.10% [0.91, 1.34] | 1.05% [0.92, 1.20] |
| Content channel server | pass | 2.27% [1.95, 2.63] | 2.10% [1.95, 2.25] | 2.12% [2.06, 2.19] | 2.12% [2.06, 2.18] | 2.12% [2.06, 2.18] |
| First relay | pass | 0.97% [0.00, 2.81] | 0.89% [0.37, 1.59] | 1.04% [0.94, 1.13] | 1.00% [0.87, 1.18] | 0.96% [0.86, 1.08] |
| C | pass | 0.90% [0.00, 2.73] | 0.85% [0.38, 1.51] | 1.03% [0.93, 1.12] | 0.99% [0.86, 1.15] | 0.96% [0.86, 1.06] |
| Gatekeeper | pass | 1.45% [0.39, 2.86] | 1.12% [0.69, 1.63] | 1.04% [0.97, 1.12] | 1.06% [0.95, 1.19] | 1.03% [0.94, 1.13] |
| One node, every role | pass | 1.13% [0.31, 2.67] | 1.06% [0.66, 1.62] | 1.14% [1.07, 1.22] | 1.12% [1.01, 1.26] | 0.98% [0.89, 1.07] |
| Validator | pass | 1.37% [0.82, 2.00] | 1.15% [0.89, 1.43] | 1.25% [1.16, 1.34] | 1.23% [1.14, 1.32] | 1.24% [1.17, 1.31] |
| Second relay, reads the marks | pass | 0.89% [0.00, 2.51] | 0.88% [0.42, 1.55] | 1.03% [0.93, 1.12] | 0.99% [0.87, 1.14] | 0.96% [0.87, 1.06] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 119,225 | 0.507 | 0.038 | 0 (0) | 0 (0.00%) |
| Observer of every link | 119,225 | 0.488 | 0.040 | 0 (0) | 0 (0.00%) |
| Content channel server | 238,450 | 0.574 | 1.000 | 90 (5) | 0 (0.00%) |
| First relay | 2,384,500 | 0.508 | 0.038 | 0 (0) | 0 (0.00%) |
| C | 2,026,825 | 0.508 | 0.039 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 357,675 | 0.495 | 0.044 | 0 (0) | 0 (0.00%) |
| One node, every role | 2,384,500 | 0.550 | 1.000 | 103 (7) | 0 (0.00%) |
| Validator | 119,225 | 0.486 | 0.035 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 2,384,500 | 0.507 | 0.038 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 40000 | 3.00 | 1.33 | 960 | 33 / 30 / 49 / 283 | 11 | 6.86% |
| top 1% | 332 | 29.12 | 1.33 | 960 | 67 / 42 / 195 / 283 | 45 | 53.68% |
| top 5% | 1706 | 16.56 | 1.33 | 960 | 45 / 33 / 128 / 283 | 23 | 26.24% |
| other 95% | 38294 | 2.39 | 1.33 | 960 | 30 / 30 / 42 / 75 | 8 | 0.75% |

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 550 (0.46%). Devices that take more than the 768 captures a day they can send: 0.19%. Every-link observer, correlation with the true captures per bundle: 0.08.

Per run: 0.4 s to simulate, 10.7 s to score, 0.59 GB peak.

## H3_no_mark, 300 devices

the current design without the publication mark. 0 system decoys, 400 runs, 351,316 records. A plain guess: 0.33%. Pass bar for the top 1%: 1.67%.

| Vantage | Pass bar | Top 1%, caught | Top 5%, caught | Other 95%, caught | All, caught | All, right |
|---|---|---|---|---|---|---|
| Passive observer | pass | 0.00% [0.00, 0.00] | 0.22% [0.11, 0.34] | 0.36% [0.32, 0.40] | 0.33% [0.29, 0.37] | 0.32% [0.29, 0.36] |
| Observer of every link | pass | 0.21% [0.00, 0.48] | 0.35% [0.20, 0.53] | 0.32% [0.29, 0.36] | 0.33% [0.29, 0.37] | 0.33% [0.29, 0.37] |
| Content channel server | pass | 0.75% [0.65, 0.86] | 0.73% [0.68, 0.79] | 0.70% [0.68, 0.73] | 0.71% [0.69, 0.73] | 0.71% [0.69, 0.73] |
| First relay | pass | 0.02% [0.00, 0.06] | 0.22% [0.12, 0.33] | 0.36% [0.32, 0.39] | 0.32% [0.29, 0.36] | 0.32% [0.29, 0.35] |
| C | pass | 0.00% [0.00, 0.00] | 0.21% [0.11, 0.33] | 0.36% [0.32, 0.40] | 0.32% [0.29, 0.36] | 0.32% [0.29, 0.35] |
| Gatekeeper | pass | 0.37% [0.12, 0.69] | 0.37% [0.25, 0.51] | 0.32% [0.30, 0.35] | 0.33% [0.30, 0.37] | 0.35% [0.32, 0.39] |
| One node, every role | pass | 0.16% [0.10, 0.22] | 0.30% [0.21, 0.39] | 0.39% [0.36, 0.42] | 0.37% [0.34, 0.39] | 0.33% [0.30, 0.36] |
| Validator | pass | 0.21% [0.08, 0.36] | 0.34% [0.26, 0.43] | 0.42% [0.39, 0.44] | 0.40% [0.37, 0.43] | 0.40% [0.39, 0.42] |
| Second relay, reads the marks | pass | 0.02% [0.00, 0.05] | 0.22% [0.12, 0.35] | 0.36% [0.32, 0.39] | 0.32% [0.29, 0.36] | 0.32% [0.29, 0.36] |

| Vantage | Guesses | ROC area | Highest confidence | Stated at 0.2 or more (right) | Largest group right more than half the time |
|---|---|---|---|---|---|
| Passive observer | 351,316 | 0.492 | 0.017 | 0 (0) | 0 (0.00%) |
| Observer of every link | 351,316 | 0.502 | 0.017 | 0 (0) | 0 (0.00%) |
| Content channel server | 702,632 | 0.573 | 1.000 | 33 (1) | 0 (0.00%) |
| First relay | 7,026,320 | 0.494 | 0.017 | 0 (0) | 0 (0.00%) |
| C | 5,972,372 | 0.494 | 0.017 | 0 (0) | 0 (0.00%) |
| Gatekeeper | 1,053,948 | 0.518 | 0.019 | 0 (0) | 0 (0.00%) |
| One node, every role | 7,026,320 | 0.547 | 1.000 | 38 (2) | 0 (0.00%) |
| Validator | 351,316 | 0.513 | 0.016 | 0 (0) | 0 (0.00%) |
| Second relay, reads the marks | 7,026,320 | 0.491 | 0.017 | 0 (0) | 0 (0.00%) |

| Group | Devices | Captures an hour | MB a day | Validator checks a day | Capture to publication, min: mean / median / 95% / max | Wait for a place, min | Queued past the first bundle |
|---|---|---|---|---|---|---|---|
| all | 120000 | 2.96 | 1.33 | 960 | 33 / 30 / 49 / 285 | 11 | 6.70% |
| top 1% | 977 | 28.91 | 1.33 | 960 | 69 / 43 / 191 / 285 | 47 | 54.44% |
| top 5% | 5078 | 16.43 | 1.33 | 960 | 45 / 33 / 129 / 285 | 23 | 25.71% |
| other 95% | 114922 | 2.36 | 1.33 | 960 | 30 / 30 / 42 / 87 | 8 | 0.79% |

Captures that left and made no record: 0. Captures that no bundle had carried by the end of the run: 1,951 (0.55%). Devices that take more than the 768 captures a day they can send: 0.20%. Every-link observer, correlation with the true captures per bundle: 0.04.

Per run: 1.5 s to simulate, 54.5 s to score, 1.09 GB peak.
