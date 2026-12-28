# Results of G5: unlinked filler

## In short

- **Unlinked filler does as well as the filler that C can read, and better in two places.** All eight attackers pass the pass bar at R = 100 and 300, with and without the system decoys.
- **It closes the leak at ten phones.** The observer of every link is at 11.0% [10.1, 12.0], where G1 had 14.3%. A plain guess is 10%.
- **A node with every role learns less,** because C no longer knows which submissions are real.
- **No filler makes a record.** Every photo that published in G1 publishes here, and nothing else does.
- **The hourly mark is still needed.** Without it a content server is right 2.9 to 3.7 times as often as a guess, as in G1.
- **The price is at the gatekeepers.** Each one checks 960 submissions per phone a day in place of about 72.
- **Eight of nine predictions hold.** Item 1, a check of the build, fails on 2 of 32 comparisons, by 0.01 and 0.02 points beyond its allowance. The build was checked and is right. The likely cause is how ties are broken, and one short check on Sam's machine can confirm it.

## The run

- **Code and predictions.** Commit d0f97d6. `PREDICTIONS_G5.md` last changed at 1faa7a0, before the run. Sam skipped the dry run.
- **Cells and runs.** 5 cells, 6,000 runs.
- **Seeds.** The same evaluation traffic as G1 and G3.
- **Machine.** Sam's Windows 11 machine, 20 and 12 workers, Python 3.15.2, numpy 2.5.5, scipy 1.18.1.
- **Time.** 3.2 hours for the runs and 8 minutes for the models. Peak memory was 3.6 GB per worker.
- **Tables.** `results/G5/tables/g.md` and `g.json`.
- **Checks.** Every job has its runs, under the configuration that was committed. The run log has no errors.

## The predictions

`python judge_g5.py results/G5` prints every number behind this table.

| Item | Verdict | Key figures |
|---|---|---|
| 1. Outside attackers do exactly as in G1 | **Fails** | 30 of 32 within 0.1 points. The passive observer at R = 10 differs by 0.12 and 0.11 |
| 2. The same records publish as in G1, and no filler does | Holds | 8 of 8 cells, to the record |
| 3. Every attacker passes the pass bar | Holds | 32 of 32 |
| 4. Over all devices, every attacker is near a plain guess | Holds | 0.77 to 1.13 times a guess in 48 rates |
| 5. Ten phones: the every-link leak shrinks | Holds | 11.03% [10.05, 12.02] against 14.28% [13.00, 15.57] |
| 6. No party tells filler from real packets | Holds | 0.4987 to 0.5030 in 22 scores |
| 7. One node with every role learns less | Holds | 0.5026 [0.5018, 0.5034] against 0.5089 [0.5083, 0.5095] |
| 8. The hourly mark is still needed | Holds | 4 of 4 |
| 9. The cost: the gatekeepers carry the filler | Holds | 960 checks per phone a day at every R |

## Item 1: ties, not the build

The item fails as written. `PREDICTIONS_G5.md` says that no other item can be read if it does, because only an error in the build could cause it. So it was traced before anything else was read. `check_g5.py` does it on scratch seeds.

**The build is right.** On 800 runs with 10 phones, 400 without and 400 with system decoys, linked and unlinked filler were scored on the same traffic, with ties broken alike. The passive observer, the first hop, the validator and the content server named the same phone every time: 0 of 459,362 names differ. Item 2 shows the same from the other side: every count of records matches G1's.

**Ties move the rate.** When two phones have exactly the same score, a random order of the phones decides. Every cell has its own order. Phones keep their start offset for a whole run, so two phones that tie do so in every batch of it, and one run can move the rate by a visible amount.

| Cell, R = 10 | Runs with a tie, of 3,000 | Largest move by one run | Two cells of 400 runs differ by more than 0.10 points |
|---|---|---|---|
| With system decoys | 184 | 111 records | In 8.3% of cases |
| Without | 16 | 62 records | In 0.3% of cases |

- **With system decoys** the difference of 0.11 points is an ordinary result of ties.
- **Without them** the difference of 0.12 points, 97 records of 80,918, is rare in the scratch sample. That estimate rests on 16 runs with a tie, so it is rough. Ties are the only difference between the two cells that the check found, but this case is not proven.

**What settles it.** `python check_g5.py raw` compares the raw files of G1 and G5 name by name, on Sam's machine. It shows whether every name that differs was an exact tie. Its result is to be added here.

**What it means for the other items.** They do not depend on these 0.12 points. Item 5 moves a rate by 3.25 points and item 8 by 0.86 to 18.3 points, and the verdicts of items 3 and 4 are far from their limits. Items 2, 6, 7 and 9 do not use the passive observer's rate. The prediction itself was too strict: it allowed for ties, but not for ties that last a whole run.

## The attackers that can differ from G1

The other four see the same as in G1. These are all records, with no system decoys.

| Attacker | R | Unlinked filler | G1 | A plain guess |
|---|---|---|---|---|
| Observer of every link | 10 | **11.03% [10.05, 12.02]** | **14.28% [13.00, 15.57]** | 10.00% |
| | 30 | 3.20% [2.82, 3.61] | 3.36% [2.93, 3.82] | 3.23% |
| | 100 | 1.02% [0.92, 1.12] | 1.01% [0.93, 1.11] | 0.97% |
| | 300 | 0.37% [0.31, 0.43] | 0.37% [0.31, 0.43] | 0.32% |
| Credential processor | 100 | 1.06% [0.96, 1.17] | 1.05% [0.96, 1.16] | 0.97% |
| Gatekeeper | 100 | 1.03% [0.94, 1.14] | 1.04% [0.95, 1.14] | 0.97% |
| Combined | 100 | 1.05% [0.96, 1.15] | 1.04% [0.96, 1.14] | 0.97% |

**The ten-phone leak was C's fault.** The observer of every link counted C's sends to the gatekeepers. With filler that C drops, each send meant a photo. Now C sends everything on, so the count says nothing. For the top 5% of devices the rate falls from 25.5% [18.4, 32.8] to 10.3% [5.7, 15.2].

## With the system decoys

This is the cell Sam asked for: 103 system decoys, whose submissions are linked and do make records.

| Attacker | R = 10 | R = 30 | R = 100 | R = 300 |
|---|---|---|---|---|
| Passive observer | 1.20% | 0.70% | 0.45% | 0.23% |
| Observer of every link | 0.87% | 0.75% | 0.41% | 0.24% |
| Credential processor | 1.18% | 0.77% | 0.45% | 0.25% |
| Gatekeeper | 1.16% | 0.80% | 0.45% | 0.23% |
| Combined | 1.12% | 0.76% | 0.46% | 0.24% |
| *A plain guess* | *0.91%* | *0.75%* | *0.49%* | *0.24%* |

Every interval includes the guess. For the top 1% of devices the highest rate is 0.62% [0.00, 1.58] at R = 100, against a limit of 2.43%.

**Are the decoys still needed at launch?** The leak that made G1 recommend them for fewer than 30 phones is closed by unlinked filler. They still make the crowd larger: with 10 phones, a plain guess is right 10% of the time without them and 0.9% with them.

## Without the hourly mark

All records, no system decoys.

| R | Content server, without the mark | With it | Observer of every link, without the mark | G1, without the mark |
|---|---|---|---|---|
| 10 | 29.14% | 10.81% | 18.60% [17.22, 20.05] | 25.11% [23.74, 26.56] |
| 30 | 10.72% | 3.13% | 4.48% [3.85, 5.18] | 6.17% [5.51, 6.89] |
| 100 | 3.42% | 0.98% | 1.08% [0.93, 1.25] | 1.31% [1.04, 1.73] |
| 300 | 1.19% | 0.33% | 0.34% [0.29, 0.38] | 0.35% [0.30, 0.41] |

Unlinked filler takes away part of what the mark hides from the observer of every link. It does nothing about the time at which a photo reaches a content server. So the relays that hold content to the mark have to stay. C's own hold to the mark hides C's sends, which are now constant. Whether C can drop its hold was not tested on its own.

## What it changes in the design

| | Filler that C reads | Unlinked filler |
|---|---|---|
| Who knows what is filler | C, for every submission it handles | Nobody in advance. A content server learns that content found no match after 30 minutes |
| A compromised C | Learns how many real submissions pass through it | Learns nothing about it |
| The "filler" mark | Has to be hidden from everyone but C | Does not exist |
| Ten phones, observer of every link | 14.3% | 11.0% |
| Gatekeeper checks per phone a day | About 72 | 960 |
| Hourly mark | Needed | Needed |

**Recommendation.** Use unlinked filler, if the gatekeepers and match boards can carry about 13 times the checks. It removes a secret that C had to keep, closes a leak, and costs nothing in time or in the phone's data.

## What G5 does not show

- **Load.** The simulator gives gatekeepers and boards no limit.
- **What the boards reveal.** A posted hash that no content claims is a filler hash. The simulator assumes, as the paper does, that the content servers do not tell the boards what they matched. If they did, a board would learn which submissions were real. It would not learn from which phone.
- **Linked photos.** They depend on missed bundles (`RESULTS_G2.md`), which filler does not change.

## Files

- `results/G5/`: tables, `run_info.json`, `run_log.txt`, `versions_before_run.txt` and the output of `judge_g5.py`. The raw files are on Sam's machine.
- `results/G5_checks/`: the output of `check_g5.py`.


## Addendum: item 1 is settled

This section was appended after Sam ran `python check_g5.py raw` on the machine that holds the raw files. The output is in `results/G5_checks/raw.txt`.

It compares the names in the raw files of G1 and G5 one by one, at R = 10. **Every name that differs was an exact tie:** 120 of 120.

| Cell | Attacker | Names that differ | Of them exact ties | Records moved |
|---|---|---|---|---|
| Without system decoys | Passive observer | 21 of 2,892, in 3 runs | 21 | -94 |
| | First hop | 0 of 57,840 | - | 0 |
| | Validator | 2 of 2,892, in 2 runs | 2 | +6 |
| With system decoys | Passive observer | 96 of 2,906, in 13 runs | 96 | +90 |
| | First hop | 0 of 58,120 | - | 0 |
| | Validator | 1 of 2,906, in 1 run | 1 | -1 |

So both misses, 0.12 and 0.11 points, come from how ties are broken, and three runs are enough to cause one of them. The build is right, and the other items can be read. The verdict of item 1 stays "fails", because its rule was written too strictly.
