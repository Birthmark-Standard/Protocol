# Predictions for G5: does unlinked filler do as well?

Written before any G5 run on evaluation or dry-run seeds. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

In the locked design C can read a mark that says "filler" and drops the submission after the verdict. In G5 nobody marks filler. A filler packet does everything that a real one does, but the three packets of a filler submission carry hashes that never match. So C, the gatekeepers and the match boards handle it as any other, the content servers find no match and drop it after 30 minutes, and no record can form. `GPLAN.md` has the full table.

**The rules are also code.** `python judge_g5.py results/G5` reads the finished tables, with those of G1 and G3, and prints HOLDS, FAILS or UNDECIDED for each item. Where this text and the code differ, the code decides.

## Parameters

| Parameter | Value |
|---|---|
| Design | The locked bundle of G1 with unlinked filler, mixed population |
| R | 10, 30, 100 and 300 |
| Attackers | The eight of G1 |
| Traffic | The same evaluation traffic and windows as G1, so every cell pairs with a G1 cell |
| The pass bar | As in G1: five times a plain guess, on the records of the top 1%. With 103 system decoys: 2.43% at R = 100 and 1.22% at R = 300. Without: 4.85% and 1.62% |

| Cell | Runs | What it is |
|---|---|---|
| `unlinked_decoys` | 400 | The main cell: unlinked filler, with the 103 system decoys |
| `unlinked` | 400, and 1,000 at R = 100 | The same without system decoys, to compare with G1's main cell |
| `unlinked_no_mark` | 400 | Without the hourly mark, no system decoys |
| `unlinked_no_mark_decoys` | 100, at R = 100 only | Without the hourly mark, with system decoys |
| `unlinked_filler_decoys` | 400 at R = 100, 100 at R = 300 | The filler test of G3, with system decoys |

6,000 runs in total.

## What the predictions rest on

- **G1 and G3's full runs** (`RESULTS_G1.md`, `RESULTS_G3.md`). G5 uses the same traffic, so part of its outcome is known. Items 1 and 2 follow from the design and check the build.
- **A scratch sample**, on scratch seeds that no G run uses: 60 runs of the cells without system decoys and 40 of the cells with them, at R = 10, 30 and 100. At R = 300 only 4 runs per cell, for the timing. Its numbers are not results.

## 1. Outside attackers do exactly as in G1

**Prediction.** For the passive observer, the first hop, the validator and the content server, over all records, each rate is within 0.1 percentage points of G1's, with and without system decoys, at every R.

**Basis.** Everything they can see is the same, packet for packet. On 18 scratch runs scored both ways, all four named the same phone every time. A small allowance is left because exact ties are broken anew.

**Failure.** Any difference above 0.1 points.

**Can fail.** Only through an error in the build. If it fails, no other item can be read.

## 2. The same records publish as in G1, and no filler does

**Prediction.** Each cell has exactly as many published and unpublished records as its G1 cell.

**Basis.** In scratch runs the publication times were identical, and no filler had one.

**Failure.** Any count differs.

**Can fail.** Only through an error in the build.

## 3. Every attacker passes the pass bar

**Prediction.** All eight attackers pass at R = 100 and at R = 300, with and without system decoys.

**Basis.** In G1 all eight passed in both cells. Item 1 fixes four of them. In the scratch sample no attacker failed, and all were undecided at R = 100 because the sample is small.

**Failure.** Any attacker fails the bar. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes, through the credential processor, the gatekeeper, the combined attacker or the observer of every link.

## 4. Over all devices, every attacker is near a plain guess

**Prediction.** At R = 30, 100 and 300, with and without system decoys, every rate over all records is at most 1.5 times a plain guess.

**Basis.** G1: at most 1.14 times. The scratch sample is higher in places, up to 1.7 times for the observer of every link with system decoys, with intervals that include a guess.

**Failure.** Any rate above 1.5 times a guess.

**Can fail.** Yes. The observer of every link is the one to watch.

## 5. Ten phones: the every-link leak shrinks

**Prediction.** At R = 10 without system decoys, the observer of every link does worse than in G1, with the intervals apart. G1 has 14.28% [13.00, 15.57], against a guess of 10%.

**Basis.** That observer traced photos by counting what C sends to the gatekeepers. With unlinked filler C sends all of it on, so the count is constant. Only the registry frames are left. Scratch sample: 9.93% [7.42, 12.83].

**Failure.** The intervals overlap.

**Can fail.** Yes.

## 6. No party tells filler from real packets

**Prediction.** At R = 100 and 300, the packet scores of all seven parties, and the bundle scores of the outside observer, the observer of every link, the first relay and the validator, lie between 0.49 and 0.51 with the whole interval.

**Basis.** G3 found this for linked filler. Scratch sample at R = 100: 0.4974 to 0.5042.

**Failure.** Any interval lies wholly outside. An interval that crosses a limit leaves the item undecided.

**Can fail.** Yes.

## 7. One node with every role learns less

**Prediction.** At R = 100 the bundle score of the node with every role is lower than in G3, with the intervals apart. G3 has 0.5089 [0.5083, 0.5095].

**Basis.** As C it no longer learns which submissions were real. As a content server it still does. Scratch sample: 0.5035 [0.5009, 0.5064]. G3's cell had no system decoys and this one has 103, so the two are not a pure comparison.

**Failure.** The intervals overlap.

**Can fail.** Yes.

## 8. The hourly mark is still needed

**Prediction.** Without the mark, at every R, the content server does better than with it, with the intervals apart.

**Basis.** The mark hides when a photo arrives at a content server. Unlinked filler does not change that. By item 1 these rates repeat G1's: 2.9 to 3.7 times a guess without the mark.

**Failure.** Any pair of intervals overlaps.

**Can fail.** Hardly. It is listed because a design without the mark would publish faster.

## 9. The cost: the gatekeepers carry the filler

**Prediction.** Each gatekeeper checks 920 to 1,000 submissions per phone a day, at every R.

**Basis.** The bundle has 960 places a day. In G1 a gatekeeper checks only the photos, about 72 per phone a day. So its load rises about 13 times.

**Failure.** Any number outside the range.

**Can fail.** Hardly. It puts the price beside the gain.

## Reported without a prediction

- The credential processor, the gatekeeper and the combined attacker beside G1's.
- The observer of every link without the hourly mark. In the scratch sample 18.35% at R = 10, against G1's 25.11%.
- `unlinked_no_mark_decoys`.
- The attackers that use the filler classifier.
- The top 5% and the other 95% of devices.

## What G5 cannot show

- **Load limits.** The simulator gives gatekeepers and match boards no limit. Whether they can carry about 13 times the checks is an engineering question.
- **What the match boards reveal.** A posted hash that no content ever claims is a filler hash. The simulator assumes that the content servers do not tell the boards which hashes they matched, as in the paper.
- **Linked photos.** They depend on when phones are offline, which filler does not change.

## Runs and time

About 50 hours of work for one cloud worker, and about 5 to 6 hours on Sam's machine. Up to 3.8 GB a run. The program lowers the number of workers for the large cells by itself.

**No dry run is proposed.** The scratch sample has as many runs as a dry run would, up to R = 100. Sam decides.

## Decisions taken

These were not fixed by Sam.

- **Every filler submission still goes to three different first relays,** as a real one does. Otherwise a first relay could tell filler by its route.
- **The cells without system decoys** are added for the comparison with G1's main cell.
- **The cells without the hourly mark** are added to see whether unlinked filler makes the mark unnecessary.


## Addendum: approved, without a dry run

Sam approved the predictions and the run numbers, and decided to skip the dry run, before any G5 run on evaluation seeds. The items and the rules of `judge_g5.py` stand as written.
