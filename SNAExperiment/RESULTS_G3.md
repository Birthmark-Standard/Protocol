# Results of G3: nobody can tell filler from real packets

## In short

- **All eleven predictions hold.** They and their rules were fixed before the run.
- **No party can tell a filler packet from a real one.** All seven parties are at a coin flip, at R = 100 and at R = 300, with a classifier trained on everything they can see.
- **A classifier does not help an attacker to name a phone.** All five attackers that see the phone pass the pass bar. The highest rate for the busiest 1% of phones is 1.11% at R = 100. A plain guess is 0.97% and the limit is 4.85%.
- **The test works.** It finds all four mistakes planted on purpose.
- **There is a clear target for an app.** The design passes when up to 7% of the filler can be recognized, and fails at 10%. A safe target is under 3%.
- **G1's main assumption stands,** within the simulator. An app still has to be tested in the same way on real traffic.

## The run

- **Code and predictions.** Commit dcb874b. `PREDICTIONS_G3.md` last changed in that commit, before the run.
- **Cells and runs.** 10 cells, 5,600 runs: 1,000 for `filler` at R = 100 and for `plant_order`, and 400 for the others and for `filler` at R = 300.
- **Seeds.** The evaluation traffic is the same as in G1. The classifiers were trained on model seeds from 2,200,300,000, which are used nowhere else.
- **Machine.** Sam's Windows 11 machine, 20 workers, Python 3.15.2, numpy 2.5.5, scipy 1.18.1.
- **Time.** 67 minutes for the runs and 11 minutes for the models. Peak memory was 0.93 GB per worker.
- **Tables.** `results/G3/tables/g.md` and `g.json`.
- **Checks.** Every job has its runs. The configuration of every job is the same as in the dry run. The run log has no errors.

## The predictions

`python judge_g3.py results/G3` prints every number behind this table.

| Item | Verdict | Key figures |
|---|---|---|
| 1. No party tells a filler packet from a real one | Holds | 0.4992 to 0.5016 in 14 scores |
| 2. No party with one role tells which bundles hold a photo | Holds | 0.4990 to 0.5022 in 8 scores |
| 3. One node with every role gets a very small signal | Holds | 0.5089 at R = 100, 0.5058 at R = 300 |
| 4. Every attacker with a classifier passes the pass bar | Holds | 10 of 10 |
| 5. Over all devices, near a plain guess | Holds | 0.91 to 1.10 times a guess |
| 6. The test finds every planted mistake | Holds | 23 of 23 |
| 7. Filler that size gives away fails the pass bar | Holds | 9% to 32% for the top 1% |
| 8. Order alone does no harm | Holds | 9 of 9 |
| 9. Ten seconds more at the first relay is enough to help it | Holds | 1.44%, against a guess of 0.97% |
| 10. The hourly mark hides which bundles hold a photo | Holds | 2 of 2 |
| 11. A little recognizable filler is already too much | Holds | 9 of 9 |

## Items 1 to 3: can anyone tell?

A score of 0.5 is a coin flip. 1 is always right.

| Party | Packet, R = 100 | Packet, R = 300 | Bundle, R = 100 | Bundle, R = 300 |
|---|---|---|---|---|
| Outside observer | 0.5002 [0.4997, 0.5006] | 0.5002 [0.4998, 0.5005] | 0.5000 [0.4985, 0.5014] | 0.4997 [0.4984, 0.5010] |
| Observer of every link | 0.5002 [0.4998, 0.5006] | 0.5002 [0.4998, 0.5005] | 0.5022 [0.5006, 0.5038] | 0.5017 [0.5000, 0.5034] |
| First relay | 0.5010 [0.4995, 0.5027] | 0.5012 [0.5003, 0.5021] | 0.5013 [0.5000, 0.5027] | 0.4990 [0.4974, 0.5006] |
| Second relay | 0.5016 [0.5002, 0.5031] | 0.4992 [0.4977, 0.5008] | - | - |
| Validator | 0.5002 [0.4995, 0.5008] | 0.4999 [0.4994, 0.5005] | 0.4998 [0.4984, 0.5013] | 0.4998 [0.4983, 0.5011] |
| Content server, on arrival | 0.5003 [0.4999, 0.5007] | 0.4997 [0.4993, 0.5001] | - | - |
| One node, every role | 0.5010 [0.4995, 0.5026] | 0.5012 [0.5003, 0.5021] | 0.5089 [0.5083, 0.5095] | 0.5058 [0.5050, 0.5066] |

**Two very small signals.**

- **One node with every role.** This one is real and was predicted. As C it learns which of its own arrivals were real, so it knows whether many or few photos arrived at about that time.
- **The observer of every link.** Its bundle score is 0.002 above a coin at both crowd sizes. With this many runs that is probably real. What the hourly mark leaves over is a likely source: without the mark the score is 0.5431.

Neither helps to name a phone. The two are at 1.05% and 0.99% over all records at R = 100, against a guess of 0.97%.

## Item 4: the pass bar

The records of the top 1% of devices, when the attacker uses its classifier.

| Attacker | R = 100 | R = 300 |
|---|---|---|
| Outside observer | 0.71% [0.25, 1.36] | 0.35% [0.07, 0.74] |
| Observer of every link | 0.65% [0.20, 1.28] | 0.39% [0.07, 0.82] |
| First relay | 1.03% [0.39, 1.85] | 0.25% [0.07, 0.51] |
| Validator | 1.11% [0.52, 1.78] | 0.18% [0.04, 0.38] |
| One node, every role | 1.11% [0.51, 1.92] | 0.27% [0.12, 0.47] |
| *A plain guess* | *0.97%* | *0.32%* |
| *The limit* | *4.85%* | *1.62%* |

## Items 6 to 9: what a mistake costs

R = 100. The last column is the attacker that gains most, on the records of the top 1%.

| Mistake | Best packet score | Best bundle score | Top 1% named by the best attacker | Pass bar |
|---|---|---|---|---|
| None | 0.502 | 0.509 | 1.11% | All pass |
| Size gives all filler away | 1.000 | 0.994 | 32.39% [27.99, 36.97], the validator | All five fail |
| Filler never uses the top tenth of the size range | 0.640 | 0.603 | 22.95% [18.97, 27.31], the outside observer | Three of five fail |
| The first relay holds filler 10 seconds longer | 0.607 | 0.529 | 2.96% [1.99, 4.11], the first relay | All pass |
| The real packets leave first | 0.902 | 0.509 | 1.13% [0.54, 1.94], one node with every role | All pass |

- **Size is the mistake that matters most.** Everybody on the path sees it, and it adds up over a bundle.
- **A longer hold for filler helps the first relay,** by about half over a plain guess, over all records. It stays under the limit. The first relay sees only a part of each bundle.
- **Order shows which packets are real, not how many.** So it names nobody.

## Item 11: how much recognizable filler can the design bear?

R = 100, the records of the top 1%. Here the attackers are told which filler to drop. No classifier is used.

| Filler recognized | Passive observer | Validator |
|---|---|---|
| 0% | 0.90% [0.18, 1.88] | 0.69% [0.18, 1.35] |
| 10% | 2.42% [1.12, 3.93] | 9.63% [7.25, 12.31] |
| 50% | 20.06% [14.96, 25.20] | 51.79% [47.19, 56.52] |
| 100% | 46.21% [41.02, 51.72] | 56.07% [51.05, 60.97] |

At 10% the validator is the only attacker that fails the bar. Five pass, and two are undecided: the observer of every link and the credential processor. The validator is the most sensitive because it sees every credential of every phone.

**Between 0% and 10%.** `check_g3.py` measures it with 1,000 runs on scratch seeds. It carries no prediction.

| Filler recognized | Validator, top 1% | Verdict | Validator, all records |
|---|---|---|---|
| 0% | 0.83% [0.35, 1.41] | Pass | 0.99% |
| 1% | 1.05% [0.50, 1.69] | Pass | 1.07% |
| 2% | 1.20% [0.67, 1.86] | Pass | 1.04% |
| 3% | 1.57% [0.94, 2.31] | Pass | 1.13% |
| 5% | 2.86% [1.95, 3.85] | Pass | 1.32% |
| 7% | 3.30% [2.28, 4.38] | Pass | 1.43% |
| 10% | 8.16% [6.55, 9.90] | Fail | 2.04% |

**A target for the app: under 3% of the filler recognizable to anyone.** It is less than half of the largest share that passed. It covers one record at a time at R = 100. Linked records may need less.

## What an app has to do

1. **Draw the size of filler and of real packets from the same range with the same law.** This is the most important rule.
2. **Shuffle the packets of a bundle,** and build them all before the first one leaves.
3. **Run the same code on both** in the relays, the validator and the content servers, with the same holds.
4. **Treat errors, retries and logs alike** until C's verdict. If retries mark even a tenth of the filler, the validator can use it.
5. **Pass this same test on captured traffic** from the phone test, before launch.

## What G3 does not show

- **That an app gets it right.** In the simulator filler and real packets come from the same code.
- **That no better classifier exists.** This one finds a filler size range that is a tenth shorter, and a hold that is 10 seconds longer. Smaller differences were not planted.
- **What a party learns over days,** or from records known to share a phone. That is G2.

## Next

1. **G2, linked records.** It needs Sam's limit for them before its predictions are written.
2. **G4, interval and size.**
3. **The phone test,** which gives the real pattern of missed bundles, and the traffic for rule 5.

## Files

- `results/G3/`: tables, `run_info.json`, `run_log.txt`, `versions_before_run.txt` and the output of `judge_g3.py`. The log and the versions file are UTF-16, the default of Windows PowerShell. The raw files are on Sam's machine.
- `results/G3_checks/share.txt`: the output of `check_g3.py`.
