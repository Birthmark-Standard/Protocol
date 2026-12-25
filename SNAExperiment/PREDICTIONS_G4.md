# Predictions for G4: which interval, which size, at what cost?

Written before any G4 run on evaluation or dry-run seeds. A prediction counts as made before the run once this file is committed. Each item states the prediction, its basis, what counts as a failure, and whether it can fail.

G4 measures the schedule: how often bundles leave, how large they are, and how often photos publish. It asks Sam's question of how the waiting time can evolve as the number of phones grows, and what each choice costs. All cells have the locked design with unlinked filler.

**The rules are also code.** `python judge_g4.py results/G4` reads the finished tables and prints HOLDS, FAILS or UNDECIDED for each item. Where this text and the code differ, the code decides.

## Parameters

| Parameter | Value |
|---|---|
| Population | Mixed, no system decoys, phones always on |
| R | 100 and 300: 103 and 308 phones. The size and skip cells only at R = 100 |
| Attackers | The eight of G1. The size cells have the passive observer, the observer of every link and the validator. The skip cells have the passive observer and the validator, with and without knowledge of which bundles were left out |
| The pass bar | As in G1: five times a plain guess, on the records of the top 1%: 4.85% at R = 100 and 1.62% at R = 300 |

| Cell | Packets | Bundles every | Marks and registry batches every | Runs |
|---|---|---|---|---|
| `bundle30` (locked) | 60 | 30 min | Hour | 1,000 and 400 |
| `bundle15` | 60 | 15 min | Hour | 1,000 and 400 |
| `bundle60` | 60 | 60 min | Hour | 1,000 and 400 |
| `bundle60_p120` | 120 | 60 min | Hour | 1,000 and 400 |
| `all30` | 60 | 30 min | 30 min | 1,000 and 400 |
| `all15` | 60 | 15 min | 15 min | 1,000 and 400 |
| `all15_p30` | 30 | 15 min | 15 min | 1,000 and 400 |
| `p30`, `p90` | 30, 90 | 30 min | Hour | 400 |
| `skip20`, `skip50`, `skip100` | 60 | 30 min | Hour | 1,000. 20%, 50% or 100% of the bundles without a photo are not sent |

The two run numbers are for R = 100 and R = 300. 13,600 runs in total.

## What the predictions rest on

**A scratch sample**, on scratch seeds that no G run uses: 40 runs of every cell at R = 100 and 8 at R = 300, and 400 runs of `bundle30`, `all30`, `all15` and `all15_p30` at R = 100 with the passive observer and the validator only. Its numbers are not results.

| Schedule | Photo to publication, mean | Top 1% of phones | Data a day | Checks per phone a day, each gatekeeper |
|---|---|---|---|---|
| `bundle30` (locked) | 87 min | 109 min | 1.33 MB | 960 |
| `bundle15` | 78 min | 80 min | 2.66 MB | 1,920 |
| `bundle60` | 109 min | 191 min | 0.67 MB | 480 |
| `bundle60_p120` | 101 min | 111 min | 1.33 MB | 960 |
| `all30` | 72 min | 93 min | 1.33 MB | 960 |
| `all15` | 48 min | 50 min | 2.66 MB | 1,920 |
| **`all15_p30`** | **50 min** | 67 min | **1.33 MB** | 960 |

These are at R = 100. `all15_p30` stands out: it costs the same data and checks as the locked schedule and publishes in little more than half of the time.

## 1. The faster schedules pass the pass bar

**Prediction.** `bundle15`, `all15`, `all30` and `all15_p30` pass at R = 100 and at R = 300, for all eight attackers.

**Basis.** On 400 scratch runs at R = 100, the passive observer and the validator were at 0.00% to 1.05% in the three schedules sampled, against a limit of 4.85%. In the small sample no attacker failed, and most were undecided.

**Failure.** Any attacker fails the bar. If none fails but one or more stay undecided, the item is undecided.

**Can fail.** Yes. With 64 verdicts read at once, one or two may stay undecided by chance.

## 2. Over all devices, every schedule is near a plain guess

**Prediction.** In the seven schedules, at R = 100 and 300, every rate over all records is at most 1.5 times a plain guess.

**Basis.** On 400 scratch runs at R = 100: 0.91 to 1.04 times. In the small sample `all30` reached 1.8 times at R = 100 and 2.2 times at R = 300. The 400 runs show that the first was chance. The second was not checked again.

**Failure.** Any rate above 1.5 times a guess.

**Can fail.** Yes. The validator in `all30` at R = 300 is the one to watch.

## 3. The schedule sets the waiting time

**Prediction.** The mean time from photo to publication, in minutes, at both R:

| Schedule | Predicted | Scratch sample, R = 100 and 300 |
|---|---|---|
| `bundle15` | 74 to 83 | 78 and 77 |
| `bundle30` | 83 to 93 | 87 and 86 |
| `bundle60` | 98 to 116 | 109 and 102 |
| `all15` | 45 to 52 | 48 and 48 |
| `all30` | 68 to 76 | 72 and 71 |
| `all15_p30` | 46 to 54 | 50 and 49 |
| `bundle60_p120` | 96 to 107 | 101 and 100 |

**Failure.** Any mean outside its range.

**Can fail.** Yes.

## 4. The size of the crowd does not

**Prediction.** In the four faster schedules the means at R = 100 and 300 differ by at most 3 minutes.

**Basis.** Scratch sample: by 0 to 1 minute.

**Failure.** Any difference above 3 minutes.

**Can fail.** Yes. If it holds, more phones do not make the system faster by themselves. They make a faster schedule safer.

## 5. The data follows the number of packets

**Prediction.** The data a phone sends each day is within 5% of these: 0.665 MB for `bundle60` and `p30`, 1.33 MB for `bundle30`, `all30`, `all15_p30` and `bundle60_p120`, 1.995 MB for `p90`, and 2.66 MB for `bundle15` and `all15`.

**Basis.** It is the number of packets times their mean size.

**Failure.** Any number outside.

**Can fail.** Hardly. It puts the price beside the gain.

## 6. Bundles every 15 minutes shorten the queue of the busiest phones

**Prediction.** For the top 1% of phones, the mean time to publication in `bundle15` is at least 15 minutes shorter than in `bundle30`, at both R.

**Basis.** Scratch sample: 80 against 109 minutes, and 78 against 103.

**Failure.** A smaller difference at either R.

**Can fail.** Yes. G4's runs last a few hours and start with empty queues, so they understate the waits of busy phones over a day (`RESULTS_G1.md`, item 9).

## 7. Leaving out filler bundles gives phones away

**Prediction.** At R = 100, for the passive observer and the validator that know which bundles were left out:

- in `skip100` the rate over all records is at least twice a plain guess;
- in `skip50` the whole interval is above a plain guess.

**Basis.** Scratch sample: 2.9 and 3.3 times a guess in `skip100`, and 2.0 [1.6, 2.5] and 2.2 [1.5, 3.2] times in `skip50`.

**Failure.** Any of the four checks fails.

**Can fail.** Yes. If it holds, a phone has to send its filler bundles, and an app cannot save data by leaving some out.

## Reported without a prediction

- The pass bar for `bundle30`, `bundle60`, `bundle60_p120`, `p30`, `p90` and the skip cells.
- `skip20`.
- The median and the 95% point of the waiting time, and the share of photos that wait for a second bundle.

## What G4 cannot show

- **Linked photos.** G2 has them: faster publication costs protection when the attacker knows that photos share a phone. At 20 linked photos over a week, 26.9% with 15 minutes against 20.6% with the locked schedule, at R = 100. The delay setting protects those photos at any schedule.
- **Whether a phone can send every 15 minutes in the background.** The phone test has to show it.
- **Full days.** See item 6.

## Runs and time

About 48 hours of work for one cloud worker, and about 5 to 6 hours on Sam's machine. Up to 6 GB a run. The program lowers the number of workers for the large cells by itself.

**No dry run is proposed,** as for G2, G5 and G6. Sam decides.

## Decisions taken

These were not fixed by Sam.

- **The four faster schedules** carry the pass bar item, because they are the candidates for a change.
- **The ranges of item 3** and the 3 and 15 minutes of items 4 and 6.
- **The number of runs.** `GPLAN.md` had 200 per cell.


## Addendum: approved, without a dry run

Sam approved the predictions and the run numbers, and decided to skip the dry run, before any G4 run on evaluation seeds. The items and the rules of `judge_g4.py` stand as written.
