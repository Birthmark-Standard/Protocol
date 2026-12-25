# Results of G7: the final design holds as a whole

## In short

- **All eight predictions hold.** They and their rules were fixed before the run.
- **The delay setting keeps linked photos under the limit.** An attacker that knows 50 photos of one phone and watches for a week names it 3.9% of the time with 31 phones, 1.4% with 103 and 0.4% with 308. The limit is 10%.
- **The faster schedule costs nothing when the setting is on.** Every rate is at or below G6's, which had bundles every 30 minutes.
- **Small crowds are near a plain guess,** with 10 and with 31 phones, for all eight attackers.
- **No party can tell a filler packet from a real one** on the final schedule.
- **The test works.** With recognizable filler all eight attackers fail the pass bar.
- **Photos publish after about 50 minutes,** and after 13 to 14.5 hours with the delay setting.
- **Missed bundles help an attacker with a single photo too,** when the delay setting is off. With 103 phones it is right 3.5% of the time, and a plain guess is 1.0%. With the setting on it is at a guess.

**Recommendation.** Keep the design as it is. The next step is the phone test.

## The run

- **Code and predictions.** Commit 7078852. `PREDICTIONS_G7.md` last changed in that commit, before the run. Sam skipped the dry run.
- **Cells and runs.** 7 cells, 17 jobs, 2,790 runs.
- **Seeds.** Evaluation seeds: SHA-256 of `sna-g|R=<R>|run=<run id>`.
- **Machine.** Sam's Windows 11 machine, 3 to 20 workers by the memory that a cell needs, Python 3.15.2, numpy 2.5.5, scipy 1.18.1.
- **Time.** 2.5 hours for the runs and 10 minutes for the models. The largest run needed 14.3 GB.
- **Tables.** `results/G7/tables/g.md` and `g.json`.
- **Checks.** Every job has its runs, under the configuration that was committed. The run log has no errors.

## The predictions

`python judge_g7.py results/G7` prints every number behind this table.

| Item | Verdict | Key figures |
|---|---|---|
| 1. Small crowds: every attacker is near a plain guess | Holds | 32 of 32. At most 1.18 times a guess |
| 2. The control fails the pass bar | Holds | 16 of 16, at 34% to 53% (R = 100) and 20% to 24% (R = 300) |
| 3. No party tells filler from real packets | Holds | 22 of 22. Packets at 0.499 to 0.502, bundles at 0.499 to 0.504 |
| 4. The delay setting keeps linked photos under the limit | Holds | 180 of 180 verdicts pass. The highest rate is 4.9% [4.4, 5.5] |
| 5. With 103 phones and more, also for the phones that miss the most | Holds | 8 of 8, at 1.4% to 6.0% |
| 6. It protects as well as on the old schedule | Holds | 12 of 12. Every rate is below G6's |
| 7. Without the setting, linked photos are exposed | Holds | 54.0%, 43.9% and 35.6% at R = 30, 100 and 300 |
| 8. The waiting times | Holds | 49 and 50 minutes. 12.8 to 14.5 hours |

## Linked photos with the delay setting

50 linked photos, a week of watching, the passive observer that knows which bundles each phone missed. G6 had bundles every 30 minutes and the same setting.

| Phones | Group | Offline 5%, G7 | Offline 5%, G6 | Offline 20%, G7 | Offline 20%, G6 |
|---|---|---|---|---|---|
| 31 | All | **3.9% [3.5, 4.3]** | 4.0% | **4.9% [4.4, 5.5]** | 5.9% |
| 31 | Missed 2% to 10% | 3.8% [3.1, 4.5] | 4.4% | 1.4% [0.8, 1.9] | 1.6% |
| 31 | Missed over 10% | 14.1% [12.2, 16.1] | 13.0% | 7.5% [6.7, 8.4] | 9.1% |
| 103 | All | **1.4% [1.3, 1.6]** | 1.6% | **2.0% [1.8, 2.2]** | 2.4% |
| 103 | Missed 2% to 10% | 1.1% [0.9, 1.4] | 1.4% | 0.1% [0.1, 0.3] | 0.2% |
| 103 | Missed over 10% | 5.9% [5.3, 6.6] | 6.4% | 3.3% [3.0, 3.6] | 3.9% |
| 308 | All | **0.4% [0.4, 0.5]** | 0.5% | **0.8% [0.7, 0.9]** | 1.1% |
| 308 | Missed 2% to 10% | 0.2% [0.1, 0.3] | 0.3% | 0.0% [0.0, 0.0] | 0.0% |
| 308 | Missed over 10% | 2.1% [1.7, 2.6] | 2.3% | 1.3% [1.1, 1.6] | 1.9% |

Phones that missed under 2% are at 0.1% or less.

**One group is above 10%:** with 31 phones, those that missed over 10% of their bundles, at 14.1%. G6 had the same group at 13.0% [10.8, 15.0]. A larger crowd is what helps: the same phones are at 5.9% among 103.

## Without the delay setting

The passive observer that knows the gaps, a week of watching, phones offline 5% of the time. In brackets G2, on the old schedule.

| Linked photos | 31 phones | 103 phones | 308 phones |
|---|---|---|---|
| 1 | 6.4% (5.9%) | 3.5% (3.0%) | 2.0% (1.3%) |
| 20 | 34.7% (29.7%) | 24.4% (20.6%) | 17.7% (13.7%) |
| 50 | 54.0% (49.0%) | 43.9% (38.7%) | 35.6% (30.6%) |
| *A plain guess* | *3.2%* | *1.0%* | *0.3%* |

- **The faster schedule gives away a little more here.** That was expected from G2 and G4.
- **The first row is about one photo.** G1 and G4 test one photo at a time with phones that are always on, and there no attacker beats a guess by much. Here phones miss bundles, and an attacker that follows them can rule out the phones that sent nothing. That makes it 2 to 6 times as good as a guess. The same observer without that knowledge is at 1.1 to 1.3 times.
- **The risk sits with phones that are often offline.** With 103 phones and one photo, those that missed over 10% of their bundles are at 12.5%, and those that missed under 2% at 0.2%.
- **The delay setting closes it.** One photo with the setting on: 3.4%, 1.0% and 0.4%, which is a plain guess.

The pass bar for one photo was set for phones that are always on, so this row has no verdict. The paper should state the condition.

## Filler on the final schedule

| Party | Packet, R = 100 | Bundle, R = 100 | Packet, R = 300 | Bundle, R = 300 |
|---|---|---|---|---|
| Outside observer | 0.500 | 0.501 | 0.500 | 0.501 |
| Observer of every link | 0.500 | 0.504 | 0.500 | 0.502 |
| First relay | 0.500 | 0.500 | 0.500 | 0.500 |
| Second relay | 0.502 | - | 0.499 | - |
| Validator | 0.499 | 0.499 | 0.500 | 0.499 |
| Content server | 0.500 | - | 0.500 | - |
| One node, every role | 0.500 | 0.506 | 0.500 | 0.504 |

0.5 is a coin flip. The node with every role is a little above it for bundles, as in G3 and G5. **It gains nothing from that:** it names all phones at a plain guess.

**The attackers that use the classifier** pass the pass bar at R = 100, with at most 1.1% on the top 1%. At R = 300 one passes and four are undecided, at 1.0% to 1.2% with intervals up to 2.9% and a limit of 1.6%. That cell has 100 runs, which is too few for this group. In G3, with more runs, all of them passed at both sizes. Over all records they are at a guess.

## What G7 does not show

- **How phones really miss bundles,** and whether they can send every 15 minutes in the background. The phone test has to show both.
- **That an app and the servers get it right.** The filler test has to run on captured traffic.
- **The load on the gatekeepers.** Each one checks 960 submissions per phone a day.
- **The observer of every link with the delay setting on.** That attacker is not built. Without the setting it added nothing for linked photos (`RESULTS_G2.md`).

## Files

- `results/G7/`: tables, `run_info.json`, `run_log.txt`, `versions_before_run.txt` and the output of `judge_g7.py`. The raw files are on Sam's machine.
- `ANALYSIS_G.md`: the whole G series in one document.
