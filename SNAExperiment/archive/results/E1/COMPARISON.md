# E1: measured against the predictions

Run: `results/E1/`. Ranges are as printed in `PREDICTIONS_E1.md`. A row that misses the stability rule (at least 50 right and 50 wrong decisions) is reported as unstable and not judged. A skipped line has no data in this folder.

| Item | Verdict | Failed cells (distance outside the range) |
|---|---|---|
| 1. D and capture to finalization | held | - |
| 2. Counts in flight | held | - |
| 3. Confirmations set by the match board | held | - |
| 4. Departure to arrival at C, F or I | held | - |
| 5. The shuffle test | held | - |
| 6. Window halves | failed | R = 1: second minus first half: +1.15 [+0.18, +2.11], predicted interval contains zero |
| 7. Device-named accuracy and the correlation-rate product | failed | Passive observer, R = 300, accuracy: 1.41%, 0.17 points outside 1.58% to 2.07%; Passive observer, R = 300, product: 562, 69.98 outside 632 to 828 |
| 8. Cost | failed | Run phase (22 workers, platform Windows-11-10.0.26300-SP0): 3.27 h, 0.77 h outside 0.8 to 2.5 h |
| 9. Packet type revealed, main configuration | failed | Main, R = 1, lead: -0.10, 0.05 points outside -0.05 to +0.92 |
| 10. Packet type revealed, credential path sets the record time | held | - |
| 11. Packet type revealed, every hold off | failed | Every hold off, R = 300, lead and interval: +0.0012 [+0.0000, +0.0035], predicted 0.00 [0.00, 0.00] |
| 12. Packet type revealed, content paths set the record time | held | - |
| 13. Packet type revealed, F content path sets the record time | held | - |

## 1. D and capture to finalization: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| D, main configuration | 1168.23 s | 1,168.2 s within 0.1 s | held |
| Capture to finalization, mean, R = 1 | 1165.4 s | 1,132 to 1,226 s | held |
| Capture to finalization, mean, R = 100 | 1165.1 s | 1,139 to 1,201 s | held |
| Capture to finalization, mean, R = 300 | 1163.8 s | 1,138 to 1,202 s | held |

## 2. Counts in flight: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Main, R = 1, real | 0.992 (-0.83% from 1) | within 3% of 1 | held |
| Main, R = 1, decoys | 99.793 (-0.21% from 100) | within 3% of 100 | held |
| Main, R = 100, real | 99.816 (-0.18% from 100) | within 3% of 100 | held |
| Main, R = 100, decoys | 99.488 (-0.51% from 100) | within 3% of 100 | held |
| Main, R = 300, real | 300.181 (+0.06% from 300) | within 3% of 300 | held |
| Main, R = 300, decoys | 99.853 (-0.15% from 100) | within 3% of 100 | held |
| Every hold off, R = 1, real | 1.007 (+0.73% from 1) | within 3% of 1 | held |
| Every hold off, R = 1, decoys | 101.455 (+1.45% from 100) | within 3% of 100 | held |
| Every hold off, R = 100, real | 99.554 | 98.4 to 115.4 | held |
| Every hold off, R = 100, decoys | 99.007 | 96.7 to 112.4 | held |
| Every hold off, R = 300, real | 299.248 (-0.25% from 300) | within 3% of 300 | held |
| Every hold off, R = 300, decoys | 100.295 (+0.29% from 100) | within 3% of 100 | held |
| Credential path sets the record time, R = 1, real | 1.001 (+0.08% from 1) | within 3% of 1 | held |
| Credential path sets the record time, R = 1, decoys | 100.245 (+0.24% from 100) | within 3% of 100 | held |
| Credential path sets the record time, R = 100, real | 100.568 (+0.57% from 100) | within 3% of 100 | held |
| Credential path sets the record time, R = 100, decoys | 99.948 (-0.05% from 100) | within 3% of 100 | held |
| Credential path sets the record time, R = 300, real | 301.673 (+0.56% from 300) | within 3% of 300 | held |
| Credential path sets the record time, R = 300, decoys | 100.548 (+0.55% from 100) | within 3% of 100 | held |
| Content paths set the record time, R = 1, real | 0.995 (-0.52% from 1) | within 3% of 1 | held |
| Content paths set the record time, R = 1, decoys | 100.123 (+0.12% from 100) | within 3% of 100 | held |
| Content paths set the record time, R = 100, real | 100.217 (+0.22% from 100) | within 3% of 100 | held |
| Content paths set the record time, R = 100, decoys | 99.910 (-0.09% from 100) | within 3% of 100 | held |
| Content paths set the record time, R = 300, real | 300.538 (+0.18% from 300) | within 3% of 300 | held |
| Content paths set the record time, R = 300, decoys | 100.607 (+0.61% from 100) | within 3% of 100 | held |
| F content path sets the record time, R = 1, real | 0.992 (-0.83% from 1) | within 3% of 1 | held |
| F content path sets the record time, R = 1, decoys | 100.126 (+0.13% from 100) | within 3% of 100 | held |
| F content path sets the record time, R = 100, real | 99.912 (-0.09% from 100) | within 3% of 100 | held |
| F content path sets the record time, R = 100, decoys | 99.735 (-0.27% from 100) | within 3% of 100 | held |
| F content path sets the record time, R = 300, real | 300.724 (+0.24% from 300) | within 3% of 300 | held |
| F content path sets the record time, R = 300, decoys | 101.408 (+1.41% from 100) | within 3% of 100 | held |

## 3. Confirmations set by the match board: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Main, R = 1: confirmations set by the match board | 50.3% | 47% to 53% | held |
| Main, R = 100: confirmations set by the match board | 50.6% | 47% to 53% | held |
| Main, R = 300: confirmations set by the match board | 50.2% | 47% to 53% | held |
| Credential path sets the record time, R = 1: intended path's share | 96.0% | at least 95% | held |
| Credential path sets the record time, R = 100: intended path's share | 96.1% | at least 95% | held |
| Credential path sets the record time, R = 300: intended path's share | 96.0% | at least 95% | held |
| Content paths set the record time, R = 1: intended path's share | 98.2% | at least 95% | held |
| Content paths set the record time, R = 100: intended path's share | 98.0% | at least 95% | held |
| Content paths set the record time, R = 300: intended path's share | 98.0% | at least 95% | held |
| F content path sets the record time, R = 1: intended path's share | 96.8% | at least 95% | held |
| F content path sets the record time, R = 100: intended path's share | 96.9% | at least 95% | held |
| F content path sets the record time, R = 300: intended path's share | 96.9% | at least 95% | held |

## 4. Departure to arrival at C, F or I: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Main, R = 1, credential at C, mean | 360.2 s | 350 to 372 s | held |
| Main, R = 1, credential at C, standard deviation | 262.7 s | 250 to 275 s | held |
| Main, R = 1, F content at F, mean | 362.4 s | 350 to 372 s | held |
| Main, R = 1, F content at F, standard deviation | 263.9 s | 250 to 275 s | held |
| Main, R = 1, I content at I, mean | 360.9 s | 350 to 372 s | held |
| Main, R = 1, I content at I, standard deviation | 263.0 s | 250 to 275 s | held |
| Main, R = 100, credential at C, mean | 361.8 s | 350 to 372 s | held |
| Main, R = 100, credential at C, standard deviation | 264.6 s | 250 to 275 s | held |
| Main, R = 100, F content at F, mean | 360.1 s | 350 to 372 s | held |
| Main, R = 100, F content at F, standard deviation | 263.8 s | 250 to 275 s | held |
| Main, R = 100, I content at I, mean | 358.9 s | 350 to 372 s | held |
| Main, R = 100, I content at I, standard deviation | 262.8 s | 250 to 275 s | held |
| Main, R = 300, credential at C, mean | 361.7 s | 350 to 372 s | held |
| Main, R = 300, credential at C, standard deviation | 265.0 s | 250 to 275 s | held |
| Main, R = 300, F content at F, mean | 359.3 s | 350 to 372 s | held |
| Main, R = 300, F content at F, standard deviation | 263.7 s | 250 to 275 s | held |
| Main, R = 300, I content at I, mean | 359.3 s | 350 to 372 s | held |
| Main, R = 300, I content at I, standard deviation | 263.5 s | 250 to 275 s | held |

## 5. The shuffle test: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| R = 1: shuffle mismatches | 0.000% of records | below 0.1% | held |
| R = 1: feasible-count changes | 0 | none | held |
| R = 1: mean shuffled accuracy against exact | -0.82% | within 3% | held |
| R = 1: mean chance rate against exact | +0.01% | within 3% | held |
| R = 1: interval coverage | 92.0% | 90% to 99% | held |
| R = 100: shuffle mismatches | 0.000% of records | below 0.1% | held |
| R = 100: feasible-count changes | 0 | none | held |
| R = 100: mean shuffled accuracy against exact | +0.41% | within 3% | held |
| R = 100: mean chance rate against exact | -0.01% | within 3% | held |
| R = 100: interval coverage | 92.0% | 90% to 99% | held |
| R = 300: shuffle mismatches | 0.000% of records | below 0.1% | held |
| R = 300: feasible-count changes | 0 | none | held |
| R = 300: mean shuffled accuracy against exact | +0.13% | within 3% | held |
| R = 300: mean chance rate against exact | +0.00% | within 3% | held |
| R = 300: interval coverage | 94.0% | 90% to 99% | held |

## 6. Window halves: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| R = 1: second minus first half | +1.15 [+0.18, +2.11] | interval contains zero | failed |
| R = 100: second minus first half | -0.21 [-0.65, +0.24] | interval contains zero | held |
| R = 300: second minus first half | -0.13 [-0.29, +0.04] | interval contains zero | held |

## 7. Device-named accuracy and the correlation-rate product: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Passive observer, R = 1, accuracy | 4.30% | 1.33% to 4.92% | held |
| Passive observer, R = 1, product | 434 | 135 to 497 | held |
| Passive observer, R = 100, accuracy | 2.49% | 1.95% to 3.86% | held |
| Passive observer, R = 100, product | 498 | 391 to 771 | held |
| Passive observer, R = 300, accuracy | 1.41% | 1.58% to 2.07% | failed |
| Passive observer, R = 300, product | 562 | 632 to 828 | failed |
| Content server, R = 1, accuracy | 5.05% | 2.34% to 7.30% | held |
| Content server, R = 1, product | 510 | 236 to 737 | held |
| Content server, R = 100, accuracy | 2.90% | 2.14% to 3.83% | held |
| Content server, R = 100, product | 579 | 429 to 765 | held |
| Content server, R = 300, accuracy | 1.66% | 1.40% to 2.16% | held |
| Content server, R = 300, product | 664 | 560 to 864 | held |
| Passive observer: product at R = 300 above R = 100 | 562 against 498 | above | held |
| Content server: product at R = 300 above R = 100 | 664 against 579 | above | held |

## 8. Cost: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Run phase (22 workers, platform Windows-11-10.0.26300-SP0) | 3.27 h | 0.8 to 2.5 h | failed |
| Whole command | - | - | skipped: the log has no 'done in' line |

## 9. Packet type revealed, main configuration: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Main, R = 1, lead | -0.10 | -0.05 to +0.92 | failed |
| Main, R = 100, lead | -0.01 | -0.17 to +0.49 | held |
| Main, R = 300, lead | -0.02 | -0.09 to +0.16 | held |

## 10. Packet type revealed, credential path sets the record time: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Credential path sets the record time, R = 1, lead | -0.04 | -0.98 to +0.45 | held |
| Credential path sets the record time, R = 100, lead | +0.02 | -0.28 to +0.28 | held |
| Credential path sets the record time, R = 300, lead | -0.00 | -0.16 to +0.16 | held |

## 11. Packet type revealed, every hold off: failed

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Every hold off, R = 1, lead and interval | +0.0000 [+0.0000, +0.0000] | 0.00 [0.00, 0.00] | held |
| Every hold off, R = 100, lead and interval | +0.0000 [+0.0000, +0.0000] | 0.00 [0.00, 0.00] | held |
| Every hold off, R = 300, lead and interval | +0.0012 [+0.0000, +0.0035] | 0.00 [0.00, 0.00] | failed |

## 12. Packet type revealed, content paths set the record time: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| Content paths set the record time, R = 1, interval above zero | +3.76 [+3.35, +4.17] | interval above zero | held |
| Content paths set the record time, R = 1, lead | +3.76 | +1.91 to +6.62 | held |
| Content paths set the record time, R = 100, interval above zero | +2.18 [+1.83, +2.53] | interval above zero | held |
| Content paths set the record time, R = 100, lead | +2.18 | +1.49 to +3.39 | held |
| Content paths set the record time, R = 300, interval above zero | +1.32 [+1.17, +1.48] | interval above zero | held |
| Content paths set the record time, R = 300, lead | +1.32 | +0.16 to +1.96 | held |

## 13. Packet type revealed, F content path sets the record time: held

| Cell | Measured | Predicted | Word |
|---|---|---|---|
| F content path sets the record time, R = 1, interval above zero | +10.77 [+10.27, +11.27] | interval above zero | held |
| F content path sets the record time, R = 1, lead | +10.77 | +9.00 to +13.72 | held |
| F content path sets the record time, R = 100, interval above zero | +6.54 [+6.18, +6.90] | interval above zero | held |
| F content path sets the record time, R = 100, lead | +6.54 | +5.87 to +7.69 | held |
| F content path sets the record time, R = 300, interval above zero | +3.91 [+3.78, +4.06] | interval above zero | held |
| F content path sets the record time, R = 300, lead | +3.91 | +3.14 to +4.86 | held |

## Counts

| Lines | Count |
|---|---|
| held | 112 |
| failed | 6 |
| unstable | 0 |
| skipped | 1 |

| Items | Count |
|---|---|
| held | 8 |
| failed | 5 |
| unstable | 0 |
| not judged | 0 |
