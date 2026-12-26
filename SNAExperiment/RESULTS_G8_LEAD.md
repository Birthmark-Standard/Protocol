# Results of the second G8 screen: a lead time of 5 minutes

**This is a screening run.** It has no predictions, few runs, and uses the dry-run seeds. No number here goes in a paper. The plan and the pass rule are in `GPLAN.md`, "The second screen". They were committed before the run.

## In short

- **Arm L fails the pass rule.** Arm L is the final design with a lead time of 5 minutes in place of 15. It is worse than arm A in 4 of 68 comparisons.
- **The failures are small.** They are 1.3 to 1.6 points. Arms C, D and E of the first screen gave away up to 16 points, with equally trained attackers.
- **Time.** Photos publish about 10 minutes sooner: 41.9 minutes in place of 51.8 with 103 phones.
- **Records.** None is lost in either arm.
- **One photo at a time.** With 31 and 103 phones all eight attackers pass in arm L. With 308 phones both arms are undecided: 16 runs are too few.
- **The control works.** All eight attackers catch the recognizable filler, in both arms.

**Recommendation: keep the lead time of 15 minutes.** Arm L is the only arm of both screens that is close to passing. If 10 minutes are worth about 1 point on linked photos, it is the one arm to run in full. G1 to G7 all used 15 minutes, so that change needs a full run first.

## The arms

| Arm | Change | Verdict | Rates | Records |
|---|---|---|---|---|
| A | None. Lead time 15 minutes | Reference | - | None lost |
| L | Lead time 5 minutes | **Fails** | Fails in 4 of 10 cells, undecided in 2, passes in 4 | Passes |

## One photo at a time

100 runs for each arm with 10, 31 and 103 phones, and 16 with 308. R = 10, 30, 100 and 300 users are 10, 31, 103 and 308 phones. Each row gives the attacker with the highest rate. `results/G8_lead/tables/screen.md` has all eight. A plain guess is 10%, 3.2%, 1.0% and 0.3%.

| R | Arm | Strongest attacker, all phones | Strongest attacker, busiest 1% | Mean, min | 95%, min | Busiest 1%, min | Longest, min | Records lost | Credential misses its mark | Pass rule, 8 attackers |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | A | 12.66% [10.43, 15.17], Observer of every link | 49.6% [0.0, 100.0], Passive observer | 48.6 | 64.6 | 51.1 | 142 | 0 of 20,547 | - | reference |
| 10 | L | 12.14% [9.90, 14.40], Observer of every link | 49.6% [0.0, 100.0], Passive observer | 38.8 | 54.5 | 36.5 | 127 | 0 of 20,547 | 18.9% | 6 pass, 1 undecided, 1 fail |
| 30 | A | 3.49% [2.66, 4.45], Observer of every link | 9.0% [0.0, 29.5], Passive observer | 49.5 | 65.8 | 57.3 | 241 | 0 of 19,839 | - | 2 pass, 6 undecided |
| 30 | L | 3.79% [3.49, 4.09], Content server | 4.5% [1.4, 8.1], Content server | 39.9 | 56.2 | 49.0 | 226 | 0 of 19,839 | 18.1% | 8 pass |
| 100 | A | 1.05% [0.80, 1.43], Observer of every link | 1.0% [0.3, 2.0], Validator | 51.8 | 68.1 | 87.7 | 319 | 0 of 32,251 | - | 8 pass |
| 100 | L | 1.12% [1.00, 1.25], Content server | 0.8% [0.2, 1.7], Content server | 41.9 | 57.9 | 77.3 | 304 | 0 of 32,251 | 19.0% | 8 pass |
| 300 | A | 0.37% [0.29, 0.48], Content server | 0.2% [0.0, 0.4], Content server | 50.8 | 67.1 | 73.1 | 208 | 0 of 13,990 | - | 8 undecided |
| 300 | L | 0.44% [0.26, 0.66], Validator | 0.4% [0.0, 1.4], Validator | 41.2 | 57.4 | 63.9 | 193 | 0 of 13,990 | 18.2% | 8 undecided |

- **The limit for the busiest 1%** is five times a plain guess. With 10 phones the rule is "no worse than arm A" instead.
- **With 10 phones** the content server fails the rule. It is right 12.1% of the time in arm L and 10.8% in arm A.
- **With 31 phones** arm A has six undecided attackers. The cause is few phones in the busiest 1%, which gives wide intervals. It does not show a weakness of arm A.
- **"Credential misses its mark"** is the share of photos whose credential reached C after its mark. C then sends it on without waiting. It stands in for the question about different release times: the content packets of a photo share one mark in both arms. It was not counted in arm A. The check before the run gave 1.0% there.

## Linked photos, 7 days

20 runs for each arm with 31 and 103 phones, and 8 with 308. The delay setting is off, so the rates are high in arm A too. The observer and the validator here also know which bundles each phone missed. The pass rule compares five attackers with arm A, at 20 and 50 known photos.

| Offline | R | Arm | Observer, 50 photos | Observer, busiest 1% | Validator, 50 photos | Content server, 50 photos | Mean, min | 95%, min | Busiest 1%, min | Longest, min | Records lost | Credential misses its mark | Pass rule, 10 comparisons |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5% | 30 | A | 55.9% [53.3, 58.6] | 33.3% [0.0, 100.0] | 52.5% [49.4, 55.7] | 36.9% [33.1, 41.0] | 64.3 | 156.5 | 178.3 | 942 | 0 of 311,857 | - | reference |
| 5% | 30 | L | 55.6% [52.6, 58.7] | 22.2% [0.0, 66.7] | 53.0% [49.7, 56.7] | 38.2% [34.2, 42.8] | 55.5 | 148.4 | 167.3 | 927 | 0 of 311,857 | 16.2% | 9 pass, 1 undecided |
| 5% | 100 | A | 44.5% [43.0, 46.2] | 30.0% [8.3, 52.8] | 41.3% [39.5, 43.1] | 24.8% [23.4, 26.2] | 69.3 | 187.3 | 296.7 | 1226 | 0 of 1,036,990 | - | reference |
| 5% | 100 | L | 44.7% [43.2, 46.3] | 20.0% [0.0, 42.9] | 42.1% [40.3, 43.8] | 26.4% [25.1, 27.6] | 59.6 | 178.4 | 287.9 | 1211 | 0 of 1,036,990 | 18.8% | 9 pass, 1 fail |
| 5% | 300 | A | 36.9% [35.6, 38.1] | 10.3% [0.0, 39.4] | 34.8% [33.5, 36.2] | 18.3% [17.4, 19.2] | 68.6 | 157.6 | 270.9 | 1915 | 0 of 1,242,590 | - | reference |
| 5% | 300 | L | 37.2% [36.0, 38.4] | 5.1% [0.0, 8.8] | 35.4% [34.4, 36.6] | 18.5% [17.0, 19.9] | 58.9 | 146.8 | 260.2 | 1900 | 0 of 1,242,590 | 18.0% | 10 pass |
| 20% | 30 | A | 84.1% [82.2, 86.1] | 44.4% [0.0, 100.0] | 82.2% [80.0, 84.3] | 74.0% [72.2, 75.9] | 120.4 | 344.7 | 213.8 | 8067 | 0 of 308,005 | - | reference |
| 20% | 30 | L | 84.0% [81.8, 86.3] | 33.3% [0.0, 100.0] | 82.1% [80.0, 84.2] | 75.8% [74.1, 77.6] | 111.5 | 337.2 | 202.9 | 8067 | 0 of 308,005 | 16.4% | 10 pass |
| 20% | 100 | A | 79.5% [77.7, 81.2] | 76.7% [52.8, 95.8] | 77.0% [75.3, 78.8] | 65.6% [63.6, 67.6] | 132.4 | 421.8 | 841.6 | 8530 | 0 of 1,023,717 | - | reference |
| 20% | 100 | L | 80.1% [78.5, 81.7] | 80.0% [55.6, 100.0] | 78.3% [76.5, 79.9] | 66.0% [64.0, 67.8] | 122.7 | 412.3 | 833.0 | 8530 | 0 of 1,023,717 | 18.8% | 9 pass, 1 fail |
| 20% | 300 | A | 74.7% [73.3, 75.9] | 87.2% [77.8, 97.0] | 72.6% [71.5, 73.6] | 59.3% [57.9, 60.8] | 137.2 | 437.5 | 747.0 | 7465 | 0 of 1,233,157 | - | reference |
| 20% | 300 | L | 74.7% [73.2, 76.0] | 84.6% [56.4, 97.8] | 72.7% [71.5, 73.9] | 59.7% [58.4, 61.2] | 127.5 | 427.1 | 736.2 | 7450 | 0 of 1,233,157 | 18.1% | 9 pass, 1 fail |

**The three failures here:**

| Offline | R | Attacker | Known photos | Arm A | Arm L | Difference, points |
|---|---|---|---|---|---|---|
| 5% | 100 | Content server | 50 | 24.8% | 26.4% | +1.6 [+0.1, +3.1] |
| 20% | 100 | Validator, knows the gaps | 50 | 77.0% | 78.3% | +1.3 [+0.2, +2.4] |
| 20% | 300 | Validator | 50 | 53.5% | 55.1% | +1.6 [+0.1, +3.1] |

**The average over the six cells.** This was added after the run and is not part of the pass rule. The intervals are not widened.

| Attacker | 20 photos, points | 50 photos, points |
|---|---|---|
| Observer | +0.4 [-0.2, +0.9] | 0.0 [-0.5, +0.5] |
| Observer, knows the gaps | +0.3 [-0.3, +0.9] | +0.1 [-0.3, +0.6] |
| Content server | +0.1 [-0.4, +0.7] | +1.0 [+0.4, +1.5] |
| Validator | +1.0 [+0.4, +1.5] | +0.8 [+0.1, +1.4] |
| Validator, knows the gaps | +0.4 [-0.2, +0.9] | +0.5 [0.0, +1.0] |

- **The content server and the validator gain** about 1 point. The gain is small, and chance is an unlikely cause.
- **The observer gains nothing** that this screen can measure.

## Control: every party recognizes filler

40 runs for each arm. The screen is valid only if the attackers fail the pass bar here. They do: the whole interval of all eight is above the limit of 4.9%, in both arms.

| R | Arm | Strongest attacker, all phones | Strongest attacker, busiest 1% | Mean, min | 95%, min | Busiest 1%, min | Longest, min | Records lost | Credential misses its mark | Pass bar, 8 attackers |
|---|---|---|---|---|---|---|---|---|---|---|
| 100 | A | 8.95% [8.00, 10.00], Content server | 46.3% [35.8, 56.7], Validator | 51.8 | 67.7 | 89.1 | 319 | 0 of 13,638 | - | 8 fail |
| 100 | L | 9.26% [8.30, 10.30], Content server | 45.3% [32.9, 56.9], Validator | 42.1 | 57.8 | 79.4 | 304 | 0 of 13,638 | 18.9% | 8 fail |

## Why arm L gives away a little more

**A late credential is a clue.** The credential passes its second relay's hold, 5 minutes on average, before it waits for the mark at C. With a lead time of 5 minutes, about 1 credential in 5 misses the mark. Its quorum is late. That tells the content server that the bundle left shortly before the mark.

The one-photo cells with 10 and 31 phones show it. With 103 phones the intervals overlap. This is how often the content server is right, for the photos whose credential is late in arm L, and for the same photos in arm A:

| R | Late photos, arm A | Late photos, arm L | Other photos, arm A | Other photos, arm L |
|---|---|---|---|---|
| 10 | 10.3% [8.3, 12.5] | 14.9% [13.4, 16.6] | 10.9% [9.8, 12.2] | 11.5% [10.5, 12.5] |
| 30 | 3.1% [2.5, 3.7] | 4.6% [3.9, 5.2] | 3.4% [3.0, 3.8] | 3.6% [3.3, 3.9] |
| 100 | 1.0% [0.8, 1.2] | 1.3% [1.0, 1.5] | 1.0% [0.8, 1.1] | 1.1% [1.0, 1.2] |

The screen does not show why the validator gains.

**The registry batches do not explain it.** Arm L spreads its records over more batches than arm A. This is the share of records by batch, with 103 phones:

| Arm | One batch sooner than arm A's first | Arm A's first batch | One batch later |
|---|---|---|---|
| A | 0% | 47% | 53% |
| L | 30% | 54% | 17% |

## Lost records

No record is lost in either arm, in 5.2 million records per arm. The longest wait for the quorum is 21 minutes in arm L and 11 in arm A. The match window is 30 minutes. No record had its content more than 30 minutes after the quorum.

## Checks and limits

- **Equal training.** The attackers of both arms have 80 model runs. The first screen gave arm A fewer. That gap is closed here.
- **The attackers know the lead time.** The content server uses the time of the quorum in arm L. `tests/test_g8.py` compares the timing models with the simulator.
- **How the rule was read.** It is the reading of the first screen. A comparison fails if its whole interval is above arm A, however small the difference is. An arm fails if one cell fails.
- **Chance.** The intervals are widened for the comparisons within a cell, not across the cells. One failure by chance over all cells is possible. Four are not likely.
- **The delay setting** is off in both arms. The limit of 1 in 10 for linked photos applies with the setting on. This screen does not test arm L with it.

## The run

- **Cells and runs.** 22 cells and crowd sizes, 904 runs, 90 minutes. The photos are those of the first screen.
- **Seeds.** The dry-run seeds, 2250000000 + 1000 R + run id.
- **Tables.** `results/G8_lead/tables/screen.md` has every attacker in both arms, with the difference to arm A. `screen.json` has the same numbers. `g.md` and `g.json` are the usual tables.
- **To repeat it.** `python -m sna.g run --out FOLDER --exp G8L --dry`, then `python -m sna.g tables --out FOLDER`, then `python screen_g8.py FOLDER`.
