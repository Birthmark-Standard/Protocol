# SNA Experiment

This experiment asks one question: **can someone who sees the network, or who runs one server of the Birthmark Protocol, work out which phone took a photo?** It simulates the protocol's traffic, lets eight attackers try, and counts how often they are right.

The answer is the **G series**, experiments G1 to G7. It tests the final design, in which every phone sends 30 packets every 15 minutes, whether or not it took photos.

## Start here

| To see | Read |
|---|---|
| What was found, and what it means | `ANALYSIS_G.md` |
| The design that was tested, and why | `GPLAN.md`, section "The bundle" |
| One experiment in detail | `RESULTS_G1.md` to `RESULTS_G7.md`, and `RESULTS_G7T.md` |
| What was predicted before each run | `PREDICTIONS_G1.md` to `PREDICTIONS_G7.md`, and `PREDICTIONS_G7T.md` |
| What goes into the paper | `PAPER_DRAFT_G.md` and `PAPER_CHANGES_G.md` |

**If you come from version 174 of the Protocol paper:** its Appendix B reports an earlier experiment, C2. That is in `archive/RESULTS_C2.md`, `archive/PREDICTIONS_C2.md` and `archive/results/C2/`.

## The seven experiments

| Experiment | Question | Predictions that hold | Runs |
|---|---|---|---|
| G1 | Does the design hold against eight attackers? | 8 of 9 | 23,000 |
| G2 | What do linked photos give away, over days? | 12 of 12 | 3,160 |
| G3 | Can any party tell filler from real packets? | 11 of 11 | 5,600 |
| G4 | Which schedule, and what does it cost? | 7 of 7 | 13,600 |
| G5 | Does filler work when no party can read it? | 8 of 9 | 6,000 |
| G6 | How should the delay setting be offered? | 5 of 5 | 920 |
| G7 | Does the final design hold as a whole? | 8 of 8 | 2,790 |

They ran in the order G1, G3, G2, G5, G6, G4, G7. The design changed after G5, G6 and G4, so G1 to G3 tested an earlier schedule of the same design. `ANALYSIS_G.md` says which number comes from which schedule.

**G8 is closed. It was a screening run, not a full experiment.** It asked whether the second relays can release by their own clock, in place of the mark. Every arm fails its pass rule, so the design did not change. It has no predictions, and none of its numbers go in a paper. See `RESULTS_G8_SCREEN.md`. A second screen kept the mark and tried a lead time of 5 minutes in place of 15. It publishes 10 minutes sooner and fails the pass rule by 1 to 2 points. The lead time stays at 15 minutes. See `RESULTS_G8_LEAD.md`.

**G7T repeats four cells of G7 with better-trained attackers.** The G7 numbers hold, and so do all five predictions. See `RESULTS_G7T.md`.

## The H series: the current design

The design changed after G7. All three second relays hold to the mark, C no longer waits, every bundle holds a fixed split of ordinary and 24-hour marks, and delayed records leave in batches. The H series tests that design, and replaces G1, G2, G3, G7 and G8. **It has not been run yet.** `PREDICTIONS_H.md` has the design, the cells and the predictions.

```
python -m sna.h all --out results/H
```

This runs H1, H2 and H3 back to back, builds the tables and judges the predictions. On Windows, `run_h.bat` does the same.

- **It can be stopped and started again.** It goes on from the finished runs.
- **It refuses to start** if `PREDICTIONS_H.md` is missing or has changes that are not committed.
- **A cell that fails does not stop the others.** The failures are listed at the end, and the same command tries them again.
- **`--dry`** makes one or two runs of every cell on other seeds, in `results/H_dry_run`, and writes what the full run needs to `estimate.md`.
- **`--workers` and `--memory`** (GB) work as in the G series.
- `python -m sna.h list` prints the cells. `run` and `tables` work as in `sna.g`, with `--N` for the number of devices.

## Words used in these files

| Word | Meaning |
|---|---|
| R = 10, 30, 100, 300 | The size of the crowd: 10, 31, 103 and 308 phones |
| Named, or caught | The share of a phone's records that an attacker attributes to the right phone |
| Right | Of the records attributed to a phone, the share that are really its own |
| A plain guess | One pick at random among all phones |
| Top 1% | The busiest phones, with more than about 20 photos an hour. The average is 3 |
| Filler | Packets that carry no photo. They fill the empty places in a bundle |
| Mark | A fixed minute of the hour. Relays hold content until the next one |
| Pass bar | The limit set before a run: five times a plain guess, for the top 1% |
| Cell | One setting that was simulated, for example `G7_small` |
| Evaluation seeds | The random numbers of the reported runs |
| Dry-run and scratch seeds | Other random numbers, for tests and checks. They are never reported as results |

The eight attackers, with the names used in the code:

| Attacker | Name in the code | What it knows |
|---|---|---|
| Passive observer | `observer` | The packets that leave each phone, and the public registry |
| Observer of every link | `every_link` | Also every packet between servers |
| First relay | `first_hop` | Its keys and its own timing |
| C, the credential processor | `cred_processor` | The same |
| Validator | `validator` | The same. It knows which phone sent each credential |
| Gatekeeper | `gatekeeper` | Its keys and its own timing |
| Content server | `content_server` | The same. It knows the photo's record |
| One node with every role | `combined` | Everything that one node sees in all its roles |

`observer_informed` and `validator_informed` also know which bundles each phone missed.

## Folders

| Path | What it holds |
|---|---|
| `results/G1/` to `results/G7/` | One folder for each full run. `tables/g.md` has the tables and `g.json` the same numbers. `judge_g<n>.txt` checks the predictions. `run_info.json` records the settings and the code version, `run_log.txt` the console output, and `versions_before_run.txt` the Python packages |
| `results/G1_checks/` to `results/G5_checks/`, `results/conf_checks/`, `results/phone_checks/` | The output of the check scripts, on scratch seeds. `results/G5_checks/raw.txt` compares raw files of the full runs |
| `results/G1_dry_run/`, `results/G3_dry_run/` | The two dry runs, on dry-run seeds |
| `results/G7T/` | Part of G7 again, with better-trained attackers. `tables/compare.md` sets every rate beside G7's, `tables/conf.txt` has the confidence analysis, and `check_named.txt` the output of `check_named_g7t.py` |
| `results/H_dry_run/` | The dry run of the H series: the time, memory and disk that the full run needs |
| `results/G8_screen/` | The G8 screen, on dry-run seeds. `tables/screen.md` has every attacker in every arm |
| `results/G8_lead/` | The second G8 screen, the 5-minute lead time. Same layout |
| `results/analysis_g.json`, `results/analysis_g.txt` | The numbers behind `ANALYSIS_G.md` |
| `results/analysis_g_conf.txt` | Whether an attacker can tell which of its guesses are right |
| `sna/` | The simulator and the attackers |
| `tests/` | The tests |
| `archive/` | The earlier rounds: C1 to C6, E1 to E6 and F1. `archive/ARCHIVE.md` lists them. `archive/README_C_E.md` is the README they were run under |

The raw files of the full runs are not in the repository. They are on the machine that made them.

**Other documents.** `PHONE_TEST.md` is a plan for a test on real phones. It is set aside until an app is built.

## Scripts

Run them from this folder.

| Script | What it does |
|---|---|
| `python -m sna.g list` | Prints every cell of G1 to G8, with G7T |
| `python -m sna.g run --out FOLDER --exp G7` | Runs an experiment and writes its tables. See "Running it" |
| `python -m sna.g tables --out FOLDER` | Rewrites the tables of a finished run from its raw files |
| `python judge_g7.py results/G7` | Checks a finished run against its predictions. One script for each experiment, `judge_g1.py` to `judge_g7.py` |
| `python judge_g7t.py results/G7T` | Checks G7T against its predictions, with the rules of G7 |
| `python compare_g7t.py results/G7T` | Sets every rate of G7T beside G7's. It needs the raw files |
| `python check_named_g7t.py` | Which phone the attacker names when a phone misses many bundles, behind `RESULTS_G7T.md`. It needs the raw files |
| `python judge_h.py results/H` | Checks a finished H run against its predictions. `all` runs it at the end |
| `python screen_g8.py results/G8_screen` | Applies the pass rule of the G8 screen. It needs the raw files |
| `python analyze_g.py` | Rebuilds the numbers of `ANALYSIS_G.md` from the committed tables |
| `python check_conf.py raw\|scratch` | Whether an attacker can tell which of its guesses are right. `raw` needs the raw files |
| `python check_g1.py scorer\|queue\|late` | Checks behind `RESULTS_G1.md` |
| `python check_g2.py` | 12-hour against 24-hour delay, behind `RESULTS_G2.md` |
| `python check_g3.py` | How much recognizable filler the design can bear, behind `RESULTS_G3.md` |
| `python check_g4.py day\|small\|delay\|linked\|filler` | The final schedule where G4 did not look, behind `RESULTS_G4.md` |
| `python check_g5.py same\|ties\|raw` | The one miss of G5, behind `RESULTS_G5.md` |
| `python check_phone.py --R 30\|100` | How many missed bundles the design can bear, behind `PHONE_TEST.md` |

The scripts of the earlier rounds are in `archive/`.

## Running it

It needs Python 3.10 or later.

```
pip install -r requirements.txt
python -m sna.g run --out results/my_G7 --exp G7
```

- **Use a new folder** for `--out`. A folder that holds a run made with other settings is refused.
- **It can be stopped and continued.** The same command skips the runs that are already there.
- **Time.** G7 took 2.5 hours with up to 20 workers, and G4, the longest, took 7.
- **Memory.** Cells that cover seven days with 308 phones need up to 17 GB for one run. The program starts fewer workers for them. `--memory` sets how many GB it may use, and `--workers` how many workers.
- **A smaller run.** `--cells G7_small --R 10 --runs 20` picks one cell, one crowd size and fewer runs.
- **A quick look.** `python -m sna.g run --out results/quick --cells G7_small --R 10 --runs 2 --dry --quick-models` finishes in seconds. Its numbers mean nothing.
- **The same seeds give the same numbers** with the same package versions on the same kind of machine.

**Tests.** `python -m pytest tests -q` runs all of them, which takes about 11 minutes. `python -m pytest tests/test_g.py -q` runs those of the G series, about 2 minutes.

## The code in `sna/`

The G series is built on the simulator of the earlier rounds. Every option that was added is off by default, so the earlier rounds can still be reproduced.

| Module | What it does |
|---|---|
| `g.py` | **G.** The cells, the runs, the seeds and the tables |
| `gscore.py` | **G.** The attackers' scores |
| `gclass.py` | **G.** The classifier that tries to tell filler from real packets |
| `sim.py` | The simulator |
| `params.py` | Every number that goes into the simulator |
| `lottery.py` | The random holds of the servers |
| `attacks.py` | The timing models that the attackers use |
| `runner.py` | Runs many simulations in parallel |
| `f.py` | The F series. G uses its timing models and helpers |
| The others | Earlier rounds. Some hold small helpers that G loads. `archive/README_C_E.md` describes most of them |

## What this experiment does not show

- **Real phones and real servers.** Everything here is a simulation. How often real phones miss a bundle is an assumption.
- **Attackers that interfere,** by dropping, delaying or adding packets.
- **Several operators that work together,** beyond one node with every role.
- **More than 50 linked photos, or more than a week of watching.**

`ANALYSIS_G.md` has the full list.
