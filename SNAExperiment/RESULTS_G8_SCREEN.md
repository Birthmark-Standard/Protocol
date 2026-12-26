# Results of the G8 screen: relay release publishes sooner, but costs privacy

**This is a screening run.** It has no predictions, few runs, and uses the dry-run seeds. No number here goes in a paper. The plan and the pass rule are in `GPLAN.md`, "G8: relay release". They were committed before the run.

## In short

- **All four new arms fail the pass rule.** Arm F did not run, because D and E did not pass.
- **Time.** Photos publish 11 minutes sooner in arm B, and 21 minutes sooner in arms C, D and E.
- **Linked photos.** Arms C, D and E give away much more than arm A. With 103 phones that are offline 5% of the time, a content server that knows 50 photos names the phone 23.4% of the time in arm A and 37.3% in arm C. Arm B gives away little more than arm A. It fails mainly on the validator and on lost records.
- **One photo at a time.** With 31 and 103 phones, no attacker goes over the limit for the busiest 1%. Two of eight attackers are undecided in arms C and D with 31 phones. With 308 phones every arm is undecided, arm A too: 16 runs are too few.
- **Records.** Arm B loses 0.2% to 0.3% of the records. Arms A, C, D and E lose none.
- **D and E bring nothing over C.** They save about 0.1 minutes or less.
- **The control works.** All eight attackers catch the recognizable filler, in arms A and C.

**Recommendation: do not run any of these arms in full.** Keep the publication mark. To publish sooner, screen a shorter lead time for the mark first. See "What to try next".

## The arms

| Arm | Change | Verdict | Rates | Records |
|---|---|---|---|---|
| A | None | Reference | - | None lost |
| B | Relay release, second-relay hold of 300 s | **Fails** | Fails with 10 phones and in all six linked cells | Fails: 0.2% to 0.3% lost |
| C | B without the second-relay hold | **Fails** | Fails with 10 phones and in all six linked cells | Passes |
| D | C without the hold of F and I before the match | **Fails** | As C | Passes |
| E | C without the gatekeeper's departure bundle | **Fails** | As C | Passes |
| F | C with both removals | Not run | - | - |

## One photo at a time

100 runs for each arm with 10, 31 and 103 phones, and 16 with 308. R = 10, 30, 100 and 300 users are 10, 31, 103 and 308 phones. Each row gives the attacker with the highest rate. `results/G8_screen/tables/screen.md` has all eight. A plain guess is 10%, 3.2%, 1.0% and 0.3%. "Different release times" is the share of photos whose three packets left their second relays at different release times. Arm A has one mark for all three, so it does not apply there.

| R | Arm | Strongest attacker, all phones | Strongest attacker, busiest 1% | Mean, min | 95%, min | Busiest 1%, min | Longest, min | Records lost | Different release times | Pass rule, 8 attackers |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | A | 11.01% [9.38, 12.79], Observer of every link | 21.3% [21.1, 21.5], Validator | 48.6 | 64.6 | 51.1 | 142 | 0 of 20,547 | - | reference |
| 10 | B | 12.72% [11.77, 13.70], Content server | 49.6% [0.0, 100.0], Passive observer | 38.1 | 51.9 | 39.0 | 127 | 66 of 20,547 | 10.0% | 1 pass, 6 undecided, 1 fail |
| 10 | C | 15.31% [13.32, 17.41], Content server | 49.6% [0.0, 100.0], Passive observer | 27.6 | 38.6 | 27.9 | 112 | 0 of 20,547 | 10.0% | 1 pass, 6 undecided, 1 fail |
| 10 | D | 15.37% [13.23, 17.56], Content server | 49.6% [0.0, 100.0], Passive observer | 27.6 | 38.6 | 27.9 | 112 | 0 of 20,547 | 10.0% | 1 pass, 6 undecided, 1 fail |
| 10 | E | 14.68% [12.67, 16.64], Content server | 7.8% [4.1, 11.4], Validator | 27.5 | 38.4 | 27.9 | 112 | 0 of 20,547 | 10.0% | 1 pass, 6 undecided, 1 fail |
| 30 | A | 3.38% [2.90, 3.90], Gatekeeper | 2.5% [0.4, 4.6], Validator | 49.5 | 65.8 | 57.3 | 241 | 0 of 19,839 | - | 8 pass |
| 30 | B | 3.98% [3.67, 4.32], Content server | 4.7% [1.0, 8.7], Validator | 39.1 | 53.1 | 47.5 | 226 | 58 of 19,839 | 10.0% | 8 pass |
| 30 | C | 5.10% [4.35, 5.89], Content server | 5.5% [0.0, 19.5], Passive observer | 28.5 | 39.8 | 36.8 | 212 | 0 of 19,839 | 10.0% | 6 pass, 2 undecided |
| 30 | D | 5.19% [4.50, 5.92], Content server | 5.5% [0.0, 20.3], Passive observer | 28.5 | 39.8 | 36.8 | 212 | 0 of 19,839 | 10.0% | 6 pass, 2 undecided |
| 30 | E | 4.20% [3.67, 4.75], Content server | 4.1% [0.5, 7.7], Validator | 28.5 | 39.6 | 36.7 | 212 | 0 of 19,839 | 10.0% | 8 pass |
| 100 | A | 1.02% [0.72, 1.38], Observer of every link | 0.9% [0.0, 3.0], Passive observer | 51.8 | 68.1 | 87.7 | 319 | 0 of 32,251 | - | 8 pass |
| 100 | B | 1.26% [1.15, 1.36], Content server | 1.3% [0.3, 2.6], Validator | 41.1 | 55.4 | 76.9 | 304 | 62 of 32,251 | 8.2% | 8 pass |
| 100 | C | 1.55% [1.29, 1.84], Content server | 1.0% [0.0, 2.6], Content server | 30.5 | 43.8 | 65.9 | 289 | 0 of 32,251 | 8.2% | 8 pass |
| 100 | D | 1.56% [1.28, 1.87], Content server | 1.0% [0.0, 2.6], Content server | 30.5 | 43.8 | 65.9 | 289 | 0 of 32,251 | 8.2% | 8 pass |
| 100 | E | 1.46% [1.24, 1.69], Content server | 0.6% [0.0, 1.6], Validator | 30.4 | 42.6 | 65.9 | 289 | 0 of 32,251 | 8.2% | 8 pass |
| 300 | A | 0.31% [0.15, 0.55], Observer of every link | 0.0% [0.0, 0.1], Content server | 50.8 | 67.1 | 73.1 | 208 | 0 of 13,990 | - | 8 undecided |
| 300 | B | 0.46% [0.35, 0.55], Content server | 1.2% [0.0, 3.0], Validator | 40.3 | 54.2 | 62.7 | 194 | 33 of 13,990 | 9.2% | 8 undecided |
| 300 | C | 0.65% [0.32, 1.05], Validator | 1.2% [0.0, 2.9], Validator | 29.6 | 41.1 | 51.8 | 179 | 0 of 13,990 | 9.2% | 8 undecided |
| 300 | D | 0.65% [0.34, 1.07], Validator | 1.2% [0.0, 2.9], Validator | 29.6 | 41.1 | 51.8 | 179 | 0 of 13,990 | 9.2% | 8 undecided |
| 300 | E | 0.48% [0.35, 0.65], Content server | 0.9% [0.0, 2.6], Validator | 29.5 | 40.4 | 51.8 | 179 | 0 of 13,990 | 9.2% | 8 undecided |

- **The limit for the busiest 1%** is five times a plain guess. With 10 phones the rule is "no worse than arm A" instead.
- **The content server gains the most.** Over all phones it is right 1.2 to 1.6 times as often as in arm A. Its rate for the busiest 1% stays under the limit.
- **With 10 phones** the content server decides the verdict. The passive observer's 49.6% [0, 100] rests on very few phones in the busiest 1% and says nothing.

## Linked photos, 7 days

20 runs for each arm with 31 and 103 phones, and 8 with 308. The delay setting is off, so the rates are high in arm A too. The observer and the validator here also know which bundles each phone missed. The pass rule compares five attackers with arm A, at 20 and 50 known photos.

| Offline | R | Arm | Observer, 50 photos | Observer, busiest 1% | Validator, 50 photos | Content server, 50 photos | Mean, min | 95%, min | Busiest 1%, min | Longest, min | Records lost | Different release times | Pass rule, 10 comparisons |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5% | 30 | A | 55.4% [52.4, 58.6] | 0.0% [0.0, 0.0] | 49.0% [45.8, 52.4] | 34.5% [30.3, 38.8] | 64.3 | 156.5 | 178.3 | 942 | 0 of 311,857 | - | reference |
| 5% | 30 | B | 55.5% [52.3, 58.6] | 0.0% [0.0, 0.0] | 51.4% [48.1, 54.9] | 37.5% [33.3, 41.8] | 54.1 | 146.0 | 166.4 | 927 | 992 of 311,857 | 11.9% | 6 pass, 1 undecided, 3 fail |
| 5% | 30 | C | 57.6% [54.6, 60.6] | 33.3% [0.0, 100.0] | 55.0% [51.9, 57.9] | 50.9% [47.2, 54.9] | 43.7 | 134.8 | 155.2 | 927 | 0 of 311,857 | 11.9% | 1 pass, 9 fail |
| 5% | 30 | D | 58.1% [55.3, 61.2] | 33.3% [0.0, 66.7] | 55.5% [52.4, 58.8] | 51.9% [47.9, 56.0] | 43.7 | 134.8 | 155.2 | 927 | 0 of 311,857 | 11.9% | 10 fail |
| 5% | 30 | E | 58.4% [55.4, 61.8] | 11.1% [0.0, 33.3] | 54.0% [50.7, 57.4] | 51.5% [48.3, 54.8] | 43.6 | 134.8 | 155.1 | 927 | 0 of 311,857 | 11.9% | 10 fail |
| 5% | 100 | A | 44.1% [42.8, 45.4] | 26.7% [4.2, 48.2] | 37.5% [34.9, 40.0] | 23.4% [21.9, 24.9] | 69.3 | 187.3 | 296.7 | 1226 | 0 of 1,036,990 | - | reference |
| 5% | 100 | B | 44.7% [43.1, 46.3] | 20.0% [0.0, 41.7] | 42.0% [40.0, 43.9] | 25.4% [23.8, 26.7] | 58.5 | 176.9 | 286.1 | 1211 | 2,308 of 1,036,990 | 8.2% | 4 pass, 1 undecided, 5 fail |
| 5% | 100 | C | 49.5% [48.2, 50.8] | 23.3% [0.0, 45.8] | 46.0% [44.3, 47.8] | 37.3% [35.5, 38.9] | 48.0 | 166.0 | 275.3 | 1196 | 0 of 1,036,990 | 8.2% | 10 fail |
| 5% | 100 | D | 49.3% [48.2, 50.5] | 26.7% [4.8, 48.5] | 45.8% [44.2, 47.4] | 37.1% [35.4, 38.7] | 48.0 | 166.0 | 275.3 | 1196 | 0 of 1,036,990 | 8.2% | 10 fail |
| 5% | 100 | E | 49.9% [48.3, 51.5] | 36.7% [11.1, 58.3] | 45.3% [43.6, 47.1] | 36.9% [35.3, 38.4] | 48.0 | 165.9 | 275.2 | 1196 | 0 of 1,036,990 | 8.2% | 10 fail |
| 5% | 300 | A | 37.1% [35.7, 38.5] | 10.3% [0.0, 16.7] | 31.6% [27.4, 34.4] | 16.5% [15.2, 17.7] | 68.6 | 157.6 | 270.9 | 1915 | 0 of 1,242,590 | - | reference |
| 5% | 300 | B | 38.2% [36.9, 39.7] | 12.8% [2.2, 33.3] | 35.9% [34.8, 37.1] | 19.1% [17.8, 20.5] | 58.2 | 146.6 | 261.2 | 1900 | 3,108 of 1,242,590 | 9.3% | 2 pass, 1 undecided, 7 fail |
| 5% | 300 | C | 42.6% [41.4, 43.9] | 2.6% [0.0, 7.8] | 39.4% [38.4, 40.4] | 28.6% [27.1, 30.2] | 47.5 | 135.7 | 250.6 | 1885 | 0 of 1,242,590 | 9.3% | 10 fail |
| 5% | 300 | D | 43.9% [42.5, 45.4] | 12.8% [5.6, 33.3] | 39.4% [38.1, 40.7] | 28.5% [27.4, 29.9] | 47.5 | 135.7 | 250.6 | 1885 | 0 of 1,242,590 | 9.3% | 10 fail |
| 5% | 300 | E | 43.2% [42.1, 44.6] | 15.4% [6.1, 33.3] | 39.4% [38.3, 40.5] | 28.5% [27.0, 30.0] | 47.4 | 135.6 | 250.5 | 1885 | 0 of 1,242,590 | 9.3% | 10 fail |
| 20% | 30 | A | 84.4% [82.1, 86.4] | 55.6% [0.0, 100.0] | 81.3% [79.0, 83.4] | 71.0% [67.9, 73.8] | 120.4 | 344.7 | 213.8 | 8067 | 0 of 308,005 | - | reference |
| 20% | 30 | B | 84.3% [81.7, 86.8] | 44.4% [0.0, 100.0] | 83.1% [80.9, 84.9] | 74.0% [71.5, 76.3] | 110.3 | 335.7 | 202.1 | 8052 | 999 of 308,005 | 11.9% | 8 pass, 2 fail |
| 20% | 30 | C | 86.2% [84.3, 88.1] | 33.3% [0.0, 100.0] | 84.3% [81.8, 87.0] | 81.8% [80.0, 83.6] | 99.8 | 325.0 | 190.8 | 8044 | 0 of 308,005 | 11.9% | 1 pass, 9 fail |
| 20% | 30 | D | 85.9% [84.0, 87.8] | 33.3% [0.0, 100.0] | 84.5% [82.3, 86.3] | 82.0% [79.9, 84.0] | 99.8 | 325.0 | 190.8 | 8044 | 0 of 308,005 | 11.9% | 1 pass, 9 fail |
| 20% | 30 | E | 85.7% [83.5, 87.8] | 33.3% [0.0, 100.0] | 85.3% [82.8, 87.7] | 82.0% [80.2, 83.8] | 99.7 | 324.9 | 190.7 | 8044 | 0 of 308,005 | 11.9% | 1 pass, 9 fail |
| 20% | 100 | A | 79.4% [77.7, 81.1] | 80.0% [57.1, 100.0] | 75.5% [73.4, 77.5] | 62.4% [60.5, 64.5] | 132.4 | 421.8 | 841.6 | 8530 | 0 of 1,023,717 | - | reference |
| 20% | 100 | B | 79.6% [78.0, 81.3] | 76.7% [52.4, 100.0] | 78.0% [76.1, 79.5] | 64.8% [62.9, 66.7] | 121.6 | 411.0 | 828.3 | 8515 | 2,213 of 1,023,717 | 8.1% | 4 pass, 6 fail |
| 20% | 100 | C | 82.3% [80.6, 84.0] | 70.0% [45.8, 91.7] | 80.6% [78.8, 82.4] | 76.2% [74.3, 78.2] | 111.1 | 400.0 | 819.8 | 8500 | 0 of 1,023,717 | 8.1% | 10 fail |
| 20% | 100 | D | 82.5% [81.0, 83.9] | 73.3% [39.4, 100.0] | 80.7% [79.0, 82.3] | 75.4% [73.7, 76.9] | 111.1 | 400.0 | 819.8 | 8500 | 0 of 1,023,717 | 8.1% | 10 fail |
| 20% | 100 | E | 82.2% [80.6, 83.7] | 86.7% [60.6, 100.0] | 80.7% [79.0, 82.4] | 75.7% [73.8, 77.6] | 111.1 | 399.9 | 819.7 | 8500 | 0 of 1,023,717 | 8.1% | 10 fail |
| 20% | 300 | A | 74.3% [72.6, 75.6] | 79.5% [55.6, 100.0] | 69.7% [66.4, 71.8] | 56.4% [55.1, 57.8] | 137.2 | 437.5 | 747.0 | 7465 | 0 of 1,233,157 | - | reference |
| 20% | 300 | B | 75.1% [74.0, 76.1] | 79.5% [61.9, 90.5] | 73.5% [72.2, 74.6] | 59.2% [57.4, 61.2] | 126.6 | 425.8 | 735.4 | 7450 | 3,090 of 1,233,157 | 9.2% | 3 pass, 7 fail |
| 20% | 300 | C | 78.8% [77.5, 80.0] | 79.5% [72.2, 91.7] | 76.2% [75.4, 77.0] | 69.1% [67.8, 70.5] | 116.1 | 415.0 | 726.5 | 7435 | 0 of 1,233,157 | 9.2% | 10 fail |
| 20% | 300 | D | 78.3% [77.4, 79.3] | 84.6% [66.7, 100.0] | 76.5% [75.5, 77.5] | 69.4% [67.9, 70.8] | 116.1 | 415.0 | 726.5 | 7435 | 0 of 1,233,157 | 9.2% | 10 fail |
| 20% | 300 | E | 78.4% [77.1, 79.7] | 79.5% [61.9, 92.6] | 76.2% [75.4, 77.2] | 68.5% [67.5, 69.6] | 116.0 | 415.0 | 726.4 | 7435 | 0 of 1,233,157 | 9.2% | 10 fail |

- **Arm B is close to arm A for the observer.** The validator and the content server gain 1 to 9 points in this table. With equal training only the validator that does not know the gaps keeps a clear gain, 1 to 6 points. See "Checks and limits".
- **Arms C, D and E are worse than arm A for almost every attacker.** The content server gains 11 to 17 points at 50 photos, or 8 to 16 with equal training.
- **The busiest 1%** is about one phone per run at 31 phones and about three at 308, so those intervals are wide.

## Control: every party recognizes filler

40 runs for each arm. The screen is valid only if the attackers fail the pass bar here. They do: the whole interval of all eight is above the limit of 4.9%, in both arms.

| R | Arm | Strongest attacker, all phones | Strongest attacker, busiest 1% | Mean, min | 95%, min | Busiest 1%, min | Longest, min | Records lost | Different release times | Pass bar, 8 attackers |
|---|---|---|---|---|---|---|---|---|---|---|
| 100 | A | 8.81% [7.72, 9.95], Validator | 48.5% [36.9, 59.8], Validator | 51.8 | 67.7 | 89.1 | 319 | 0 of 13,638 | - | 8 fail |
| 100 | C | 10.31% [9.18, 11.51], Content server | 39.5% [30.7, 47.6], Validator | 30.5 | 43.3 | 67.4 | 289 | 0 of 13,638 | 8.0% | 8 fail |

## Why the new arms give away more

**The registry batch of a record tells when its bundle left the phone.** The fewer batches a bundle's records can land in, the more it tells. This is the share of records by the batch they publish in, from the one-photo cells with 103 phones:

| Arm | First possible batch | One batch later | Two batches later |
|---|---|---|---|
| A | 47% | 53% | 0% |
| B | 24% | 71% | 5% |
| C | 89% | 11% | 0% |
| D | 89% | 11% | 0% |
| E | 90% | 10% | 0% |

- **In arm A** a record that misses the batch 10 minutes after its mark waits for the next one. The second relay's random hold makes that about an even chance.
- **In arms C, D and E** nothing holds the packets after the release time, so nine in ten records make the first batch.
- **D and E save no time for the same reason.** The records are ready before the batch either way.
- **In arm B** the spread over the batches is as wide as in arm A, yet the validator still gains. The screen does not show why.

## Lost records

The simulator models the 30-minute match window. A content server drops a record when the quorum comes more than 30 minutes after the content packet. It does not model the other direction, so the screen counted it: no record in any arm had its content more than 30 minutes after the quorum.

- **Every loss in arm B** comes from a photo whose three packets left at different release times. In the one-photo cells with 31 and 103 phones, 2% to 3% of those photos are lost.
- **The cause** is one side leaving 15 minutes later than the other, with a long second-relay hold on top.
- **Arms C, D and E** have the same split, 8% to 12% of photos, but no such hold. Their longest wait for the quorum is under the window.

## What to try next

**Arm A with a shorter lead time.** Today a photo waits for the first mark that is at least 15 minutes after its bundle left. With 5 minutes, records would publish 10 minutes sooner, which is what arm B gains.

- **It should keep arm A's privacy.** Every hold after the mark stays, so the spread over the batches stays the same.
- **It should not lose records.** All packets of a photo still share one mark. A first relay holds a packet for one minute on average, so few arrive after a mark 5 minutes away.
- **It needs no new mechanism.** `release_lead_s` already exists.

This has not been simulated. It is a reason to screen it, not a result.

## Checks and limits

- **Arm A's attackers have less training.** They keep the 26 model runs of G1 to G7, so that arm A gives the same results as before. The attackers of the new arms have 80. This could make the new arms look worse than they are, so arm A was run again with 80, on the same seeds. The verdicts stand:
  - **Cells.** One photo with 10, 31 and 103 phones, and linked photos with 31 and 103. The two linked cells with 308 phones were not repeated.
  - **Arms C, D and E** still fail with 10 phones, and fail 7 to 10 of the 10 comparisons in every linked cell.
  - **Arm B** still fails with 10 phones, and 1 to 3 of 10 comparisons in every linked cell, in place of 2 to 6. It also still loses records.
  - **Arm A's own rates rise a little with more training.** The strongest attacker, the observer that knows the gaps, moves by 0.5 points at most. The validator rises by up to 4.1 points, and the content server by up to 3.2. The delay setting is off here. The G1 to G7 rates of those two attackers may therefore be a few points low for linked photos without the setting.
  - **Numbers.** `results/G8_screen/check_arm_a_training.txt`.
- **How the rule was read.** The task leaves "no worse than arm A, beyond the intervals" open. The plan fixed it before the run. A comparison fails if its whole interval is above arm A. It is undecided if the interval includes zero and also goes above arm A's rate by more than a fifth. The intervals are widened for the 8 or 10 comparisons in a cell. An arm fails if one cell fails.
- **The attackers know their arm.** The timing models were rebuilt for each arm. `tests/test_g8.py` compares them with the simulator, and shows that a stale model does worse.
- **A bug in reading interrupted runs was found and fixed.** The linked runs with 308 phones were stopped once by a time limit and then resumed. The reader dropped one run in each of those ten cells, although it was on disk. All 8 runs are read now. No other G8 cell was interrupted. The fix is in `sna/runner.py`, with a test in `tests/test_sna.py`.
- **The delay setting** is off in every arm. Relay release is not built with it.

## The run

- **Cells and runs.** 52 cells and crowd sizes, 2,140 runs, the same traffic in all arms.
- **Seeds.** The dry-run seeds, 2250000000 + 1000 R + run id.
- **Tables.** `results/G8_screen/tables/screen.md` has every attacker in every cell, with the difference to arm A. `screen.json` has the same numbers. `g.md` and `g.json` are the usual tables.
- **To repeat it.** `python -m sna.g run --out FOLDER --exp G8 --dry`, then `python screen_g8.py FOLDER`. `--exp G8` alone also runs arm F.

## Correction, added after this file was first committed

"What to try next" says that all packets of a photo still share one mark, and that few would arrive after a mark 5 minutes away. That holds for the two content packets only. The credential passes its second relay's hold of 5 minutes before it waits for the mark at C. With a 5-minute lead time about 1 credential in 5 comes too late for its mark. The spread over the batches therefore does not stay the same. The second screen, G8L, tests this (`GPLAN.md`).

## Second correction, added later

This file and `check_arm_a_training.txt` say that G1 to G7, and arm A, used 26 model runs. That number is not right. The program adds model runs until it has 300,000 records. In arm A that took 32 runs for one photo with 10, 31 and 103 phones and 25 with 308, and 20 runs for linked photos with 31 and 103 phones and 16 with 308. The comparison with 80 runs stands. In G7 the cells with the delay setting stopped after 3 or 4 model runs of 2 days each. `PREDICTIONS_G7T.md` has the table.
