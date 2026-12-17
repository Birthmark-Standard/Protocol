# Results for E1

E1 is the main experiment and its controls on new traffic seeds: five configurations (the main run, every hold off, and the credential path, the content paths or the F content path setting the record time), three cells (R = 1, 100 and 300 real transactions in flight, 100 decoys in flight), 100 runs per cell. It ran on a 24-core workstation with 22 worker processes (Windows 11, Python 3.15.2, numpy 2.5.5, scipy 1.18.1). `run_info.json` records no commit; the results commit `022ccee` has `1a13328` as its parent, and the run was made from that checkout. The tables are in `results/E1/`, the comparison with `PREDICTIONS_E1.md` in `results/E1/COMPARISON.md`. The causes below come from `examine_e.py`; its output is `results/examine_e.txt`.

Intervals are 95% and resample whole runs. A row needs at least 50 right and 50 wrong decisions to be stable. Every row cited here is stable.

Of the 13 items, 8 held and 5 failed.

## Misses

1. **Window halves (item 6).** R = 1: the observer's accuracy in the second half of the window minus the first half is +1.15 [+0.18, +2.11] points. The interval lies wholly above zero. R = 100 (−0.21 [−0.65, +0.24]) and R = 300 (−0.13 [−0.29, +0.04]) held.
2. **Passive observer at R = 300 (item 7).** Accuracy 1.41% [1.32%, 1.50%] against 1.58% to 2.07%, 0.17 points below. Its product with (100 + R) is 562 against 632 to 828. Every other cell of item 7, and the order of the products, held.
3. **Cost (item 8).** The run phase took 3.27 h (195.9 min) on 22 workers, against 0.8 to 2.5 h. The whole command took 4.01 h, against 1.0 to 3.0 h. The whole-command time comes from file times (`versions_before_run.txt` written to `TABLES.md` written), because the command stopped in its figures step before it printed its own total.
4. **Packet type revealed, main configuration (item 9).** R = 1: lead −0.10 [−0.22, +0.02] points against −0.05 to +0.92. R = 100 and 300 held.
5. **Packet type revealed, every hold off (item 11).** R = 300: lead +0.0012 [+0.0000, +0.0035] points against exactly 0.00 [0.00, 0.00]. R = 1 and 100 are exactly zero.

## Causes of the misses

1. **Window halves (item 6).** Not established. At R = 1 the second half is higher in 4 of the 5 configurations of this run (main +1.15, credential path +0.61, content paths +0.35, every hold off +0.02, F content path −0.17) and in all 5 configurations of each dry run. Only the main configuration's interval excludes zero. The 30-run dry run of the R = 1 cells gives +0.14 [−1.18, +1.42] for the main configuration. The per-record files of this run are on the machine that made it; the tables do not separate a drift from chance.
2. **Passive observer at R = 300 (item 7).** The range came from a 6-run dry run whose interval was too narrow. The dry run gave 1.83% [1.66%, 2.01%]; this run gives 1.41% [1.32%, 1.50%]. A 6-run interval covers less than its stated level (item 5's basis). The passive observer stays at 0.85 times the content server in every cell (4.30% against 5.05%, 2.49% against 2.90%, 1.41% against 1.66%); the content server's R = 300 range was wider and held.
3. **Cost (item 8).** Each worker was 3.1 times slower than on the dry-run machine. One run of every cell took 2,534 worker-seconds here and 826 on the dry run (Linux, Python 3.11). The workers were busy for 70.4 of the 71.8 worker-hours of the run phase, so the time was not lost to scheduling. The prediction assumed the dry run's speed per worker. The remaining 0.74 h of the whole command is calibration, models and tables. Why each worker was slower is not examined.
4. **Packet type revealed, main (item 9).** The same 6-run cause as item 7. The dry run gave +0.43 [+0.09, +0.80]; this run gives −0.10 [−0.22, +0.02].
5. **Packet type revealed, every hold off (item 11).** One decision. The lead is 1.17 × 10⁻⁵ of 85,710 records: on one record the typed observer named the device and the pooled observer did not. The typed observer scores each packet under its own type's density, each built from that type's share of the Monte Carlo samples with the pooled density's bin width (`sna/attacks.py`). With every hold off the three types have the same true delay, so the densities agree in expectation but not exactly as estimated. The basis assumed exact agreement.

## Correlation rates

| Vantage | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| Passive observer | 4.30% [3.86%, 4.74%] | 2.49% [2.29%, 2.69%] | 1.41% [1.32%, 1.50%] |
| First hop, credential | 4.32% [3.89%, 4.77%] | 2.50% [2.30%, 2.69%] | 1.40% [1.31%, 1.49%] |
| First hop, content | 4.32% [3.89%, 4.78%] | 2.50% [2.29%, 2.69%] | 1.40% [1.31%, 1.49%] |
| Credential processor | 4.29% [3.87%, 4.73%] | 2.49% [2.29%, 2.68%] | 1.41% [1.32%, 1.49%] |
| Validator | 4.72% [4.32%, 5.12%] | 2.72% [2.52%, 2.91%] | 1.56% [1.47%, 1.65%] |
| Gatekeeper | 4.30% [3.85%, 4.73%] | 2.47% [2.27%, 2.65%] | 1.41% [1.33%, 1.50%] |
| Content server | 5.05% [4.66%, 5.47%] | 2.90% [2.73%, 3.06%] | 1.66% [1.58%, 1.73%] |
| Combined | 4.38% [3.94%, 4.84%] | 2.53% [2.34%, 2.72%] | 1.42% [1.34%, 1.51%] |

Chance among the feasible devices is 1.11% at R = 1, 0.55% at R = 100 and 0.28% at R = 300. Every vantage passes the claim criterion in every cell.

## Lead over the observer

The lead is a vantage's rate minus the observer's rate, in points.

| Vantage | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| Validator | +0.42 [+0.06, +0.80] | +0.23 [+0.00, +0.45] | +0.15 [+0.05, +0.25] |
| Content server | +0.75 [+0.49, +1.02] | +0.41 [+0.27, +0.56] | +0.25 [+0.18, +0.32] |
| Combined | +0.07 [+0.02, +0.13] | +0.04 [+0.00, +0.07] | +0.02 [+0.01, +0.03] |
| Credential processor | −0.01 [−0.03, +0.02] | −0.01 [−0.02, +0.01] | +0.00 [−0.00, +0.00] |
| Gatekeeper | +0.00 [−0.08, +0.08] | −0.02 [−0.07, +0.03] | +0.01 [−0.01, +0.02] |

The content server and the validator lead the observer in every cell. The credential processor and the gatekeeper match the observer.

## Rate against volume

The product of the rate in percent and (100 + R):

| Vantage | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| Passive observer | 434 | 498 | 562 |
| Content server | 510 | 579 | 664 |

The product rises with R for both: the rate falls more slowly than 1 / (100 + R).

## Controls

Passive observer, by configuration:

| Configuration | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| Main | 4.30% [3.86%, 4.74%] | 2.49% [2.29%, 2.69%] | 1.41% [1.32%, 1.50%] |
| Every hold off | 1.34% [1.12%, 1.57%] | 0.94% [0.82%, 1.04%] | 0.46% [0.43%, 0.50%] |
| Credential path sets the record time | 4.26% [3.80%, 4.76%] | 2.49% [2.28%, 2.70%] | 1.35% [1.27%, 1.43%] |
| Content paths set the record time | 11.09% [10.62%, 11.59%] | 12.33% [11.81%, 12.82%] | 6.76% [6.59%, 6.93%] |
| F content path sets the record time | 5.61% [5.25%, 6.00%] | 7.40% [7.06%, 7.71%] | 4.05% [3.94%, 4.17%] |

Lead of the observer told each packet's type over the pooled observer, in points (items 9 to 13):

| Configuration | R = 1 | R = 100 | R = 300 |
|---|---|---|---|
| Main | −0.10 [−0.22, +0.02] | −0.01 [−0.09, +0.07] | −0.02 [−0.05, +0.01] |
| Every hold off | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.0012 [+0.0000, +0.0035] |
| Credential path sets the record time | −0.04 [−0.18, +0.09] | +0.02 [−0.05, +0.09] | −0.00 [−0.04, +0.03] |
| Content paths set the record time | +3.76 [+3.35, +4.17] | +2.18 [+1.83, +2.53] | +1.32 [+1.17, +1.48] |
| F content path sets the record time | +10.77 [+10.27, +11.27] | +6.54 [+6.18, +6.90] | +3.91 [+3.78, +4.06] |

When the match board sets the record time (main), knowing the packet type gives the observer nothing. When one content path sets it, the type leads by 1.3 to 10.8 points.

## Checks that held

- **D (item 1).** 1,168.23 s against 1,168.2 s. Mean capture to finalization 1,165.4 s, 1,165.1 s and 1,163.8 s at R = 1, 100 and 300.
- **Counts in flight (item 2).** Every count of every configuration and cell lies within 3% of its target or in its own range.
- **The match board (item 3).** It sets 50.3%, 50.6% and 50.2% of F's and I's confirmations in the main cells. In each path control the intended path sets 96.0% to 98.2%.
- **Departure to arrival (item 4).** Means 358.9 s to 362.4 s, standard deviations 262.7 s to 265.0 s, for credential packets at C and content packets at F and I.
- **The shuffle test (item 5).** No mismatches and no feasible-count change in any cell. Mean shuffled accuracy within 0.82% of exact, mean chance within 0.01%. Coverage 92.0%, 92.0% and 94.0%.
- **Items 10, 12 and 13.** The credential path control's leads lie in their ranges. The content path controls' leads lie in their ranges with intervals above zero.

## Figures

The run's figures step stopped: matplotlib was not installed on the run machine. Every table had been written. `results/E1/figures/` was drawn afterwards from `summary.json` and `timing.json` with `sna.report.figures`.
