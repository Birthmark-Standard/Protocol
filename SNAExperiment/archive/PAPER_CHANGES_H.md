# What the H series changed in the paper

This list was a section of `../RESULTS_H.md`. It compares the draft `PAPER_DRAFT_G.md` with the results of the H series. Protocol v185 reports the H series, so the list is a record and no longer a plan. The tables that it names are in `../RESULTS_H.md`.

`PAPER_DRAFT_G.md` and `PAPER_CHANGES_G.md` are not edited. The draft uses 31, 103 and 308 devices, and H uses 30, 100 and 300.

**Wording that has to change:**

| Place | Now | With H |
|---|---|---|
| B.3, first sentence, and the abstract | No vantage names the device **measurably better than chance** | Over all records no vantage does better than **1.2 times chance**. For the busiest 1% none is measurably better than chance |
| B.3, small crowds | Two vantages are above chance by a small margin, with 10 devices | One vantage is clearly above chance, the observer of every link: 16.9%. Three more are above it by at most 0.5 points |
| B.4 | With bundles no vantage has a group that is right more than half the time | The same with 10, 100 and 300 devices. With 30 devices two vantages have one, of at most 18 guesses in 1.4 million |
| B.5, one record with the delay setting | At chance | Close to chance: at most 1.5 times |
| B.8, limits | The observer of every link was not tested with the delay setting | Remove. It was tested, and it passes |

**Design text that has to change (B.2):** all three second relays hold to the mark, and C no longer holds its verdict. Every bundle has 8 submissions with an ordinary mark and 2 with a 24-hour mark. Delayed records are released in batches over 60 minutes. The match window is 2 hours. There are nine vantages, with the second relay. With the delay setting a device can send 192 captures a day, and without it 32 an hour.

**Numbers:**

| Place | Now (G) | With H |
|---|---|---|
| B.2, records scored | 80,918, 79,574, 311,026 and 383,259 | 80,964, 81,446, 300,173 and 351,316 |
| Table B.1 | Eight vantages | The first table of H1, nine vantages |
| B.3, 10 devices with decoys. The draft does not have it | - | 1.47% [0.48, 2.96] in the series, and 0.99% [0.76, 1.25] in 1,000 later runs. Chance is 0.88% |
| B.3, limit for the busiest 1% | 4.85% and 1.62% | 5.00% and 1.67% |
| Table B.2, no protection, passive observer | 11.59, 60.50, 5.91, 36.08 | 11.08, 57.09, 5.74, 36.38 |
| Table B.2, bundles, passive observer | 0.93, 0.86, 0.31, 0.14 | 0.97, 0.73, 0.35, 0.38 |
| B.3, 31 or 30 devices | 2.99% to 3.19% | 3.29% to 4.14%. Chance is 3.33% |
| B.4, ROC area with 100 and 300 devices | 0.47 to 0.52 | 0.49 to 0.51 |
| B.4, ROC area with 10 devices | 0.50 to 0.57 | 0.50 to 0.55 |
| B.4, high confidence | 33,162 guesses of 0.2 or more | None. The sentence can go |
| B.4, no protection, groups right more than half | 7 of 7, 1.05%. With 308 devices 1 of 7 | 8 of 8, 0.43%. With 300 devices 2 of 8, one guess each |
| B.5, 50 linked records, no delay | 54.0, 43.9, 35.6 | 52.8, 43.5, 36.0 |
| B.5, 50 linked records, delay | 3.9, 1.4, 0.4 | 4.6, 1.8, 0.6 |
| B.5, all results with the delay setting | 180, highest 4.9% [4.4, 5.5] | 252, highest 8.6% [7.9, 9.2] |
| B.5, missed over 10%, with delay, passive observer | 14.1, 5.9, 2.1 | 14.6, 7.8, 3.1 |
| B.6, recognizable filler, busiest 1% | 34% to 53%, and 20% to 24% | 44% to 49%, and 20% to 26% |
| B.6, recognizable filler, groups right more than half | All eight with 103 devices | None with 100 devices |
| B.6, sizes from the lower 90% | 23.0% [19.0, 27.3] | 17.3% [15.0, 19.9] |
| B.6, marks removed | 2.9 to 3.7 times chance | 1.9 to 2.1 times |
| B.7, time | 49 to 52 minutes | 54 to 55 minutes |
| B.7, busiest 1%, 100 devices | 83 minutes | 91 minutes |
| B.7, time with the delay setting | 12.8 to 14.5 hours | 18.1 to 18.9 hours always online. 23.3 to 27.2 hours with outages |
| B.7, capacity | 40 captures an hour | 32 an hour, or 192 a day with the setting |

**Numbers of the draft that H does not replace.** These were measured on earlier designs. Say so in the paper, or leave them out:

- B.2: seven experiments and 61 predictions. H adds 20 predictions, of which 19 held.
- B.3: decoys at random times (9.87, 61.12, 4.87, 37.18), and the earlier experiment with decoy identities (48.8%, 26.8%).
- B.4: the rows for decoys at random times, and both designs with decoy identities.
- B.5: linked records of devices that are always online (3.3%, 1.0%, 0.3%).
- B.6: bundles left out (8.2%).
- B.7: the schedules with 60 packets every 30 and every 60 minutes.
