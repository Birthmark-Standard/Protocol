# SNA Experiment

This experiment asks one question: **can someone who sees the network, or who runs one server of the Birthmark Protocol, work out which device took a photo?** It simulates the protocol's traffic, lets nine attackers try, and counts how often they are right.

The current experiment is the **H series**. It tests the current design, in which every device sends 30 packets every 15 minutes, whether or not it took photos. The full run is done, and its report is `RESULTS_H.md`. The earlier series are in `archive/`.

## Start here

| To see | Read |
|---|---|
| The results | `RESULTS_H.md` |
| The results of H4, on photos that an attacker already knows share a device | `RESULTS_H4.md` |
| Which file supports which number in the papers | `../EVIDENCE.md` |
| The design under test, the cells and the predictions | `PREDICTIONS_H.md` |
| What the full run needs: time, memory, disk | `results/H_dry_run/estimate.md` |
| The results of H5, on a design in which every photo waits for a 6-hour mark | `RESULTS_H5.md` |
| The results of the G series, on the earlier design | `archive/ANALYSIS_G.md` |
| Everything older | `archive/ARCHIVE.md` |

## The H series

| Experiment | Question | Runs |
|---|---|---|
| H1 | One record at a time: does any attacker name the device better than a guess? How long does a record take to publish? | 2,930 |
| H2 | Records known to come from one device, over a week, with and without the delay setting | 690 |
| H3 | Controls: can any party tell filler from real packets, and does the test find a failure when there is one? | 7,200 |

`python -m sna.h list` prints every cell.

**H4** was added after H1 to H3 were known. It asks two questions about photos that an attacker already knows share a device: how much the traffic schedule protects them, and what the validator's stored log reveals about them. The design and the predictions are in `PREDICTIONS_H4.md`, and the results in `RESULTS_H4.md`. `python run_h4.py` runs it, and `run_h4.bat` does the same on Windows. It can be stopped and started again.

**H5** tests a change to the design: every photo waits for a mark that comes every 6 hours. The design and the predictions are in `PREDICTIONS_H5.md`, and the results in `RESULTS_H5.md`. `python run_h5.py` runs it, and `run_h5.bat` does the same on Windows.

## Running it

It needs Python 3.10 or later, and Git.

```
pip install -r requirements.txt
python -m sna.h all --out results/H
```

This runs H1, H2 and H3 back to back, builds the tables and judges the predictions. On Windows, `run_h.bat` does the same. It passes options on, for example `run_h.bat --workers 16`.

- **It can be stopped and started again.** It goes on from the finished runs.
- **It refuses to start** if `PREDICTIONS_H.md` is missing or has changes that are not committed.
- **A cell that fails does not stop the others.** The failures are listed at the end, and the same command tries them again.
- **Workers and memory.** By default it uses half of the processors and 80% of the memory, and starts fewer workers for large cells. `--workers` and `--memory` (GB) change that.
- **`--dry`** makes one or two runs of every cell on other seeds, in `results/H_dry_run`, and writes what the full run needs to `estimate.md`.
- **A smaller run.** `python -m sna.h run --out FOLDER --cells H1_single --N 10 --runs 20` picks one cell, one crowd and fewer runs. `python -m sna.h tables --out FOLDER` rewrites the tables from the raw files.
- **The same seeds give the same numbers** with the same package versions on the same kind of machine.

**Tests.** `python -m pytest tests/test_h.py -q` runs those of the H series, about 1 minute. `python -m pytest tests -q` runs all of them, about 14 minutes.

## Words used in these files

| Word | Meaning |
|---|---|
| Named, or caught | The share of a device's records that an attacker attributes to the right device |
| Right | Of the records attributed to a device, the share that are really its own |
| A plain guess | One pick at random among all devices |
| Top 1% | The busiest devices, with more than about 20 captures an hour. The average is 3 |
| Filler | Packets that carry no photo. They fill the empty places in a bundle |
| Mark | A fixed minute of the hour, or 12:05 for the delay setting. The second relays hold every packet until its mark |
| Linked records | Records that an attacker knows to come from one device |
| Pass bar | The limit set before a run: five times a plain guess, for the top 1% |
| Cell | One setting that was simulated, for example `H1_single` |
| Evaluation seeds | The random numbers of the reported runs |
| Dry-run and scratch seeds | Other random numbers, for tests and checks. They are never reported as results |

The attackers, with the names used in the code:

| Attacker | Name in the code | What it knows |
|---|---|---|
| Passive observer | `observer` | The packets that leave each device, and the public registry |
| Observer of every link | `every_link` | Also every packet between servers |
| First relay | `first_hop` | Its keys, its own timing, and the marks of its packets |
| Second relay | `second_relay` | The same |
| C, the credential processor | `cred_processor` | Its keys and its own timing |
| Validator | `validator` | The same. It knows which device sent each credential |
| Gatekeeper | `gatekeeper` | Its keys and its own timing |
| Content channel server | `content_server` | The same. It knows the photo's record |
| One node with every role | `combined` | Everything that one node sees in all its roles |

`observer_informed` and `validator_informed` also know which bundles each device missed.

H4 has one more attacker, `stored_log`. It holds the validator's transaction log and the public registry, and has no live access. The log has a random ID, a date and a device for each transaction.

## Folders

| Path | What it holds |
|---|---|
| `results/H/` | The full run. `tables/h.md` has the tables and `h.json` the same numbers. `judge_h.txt` checks the predictions, `run_info.json` records the settings and the code version, and `run_log.txt` the console output |
| `results/H_dry_run/` | The dry run: the time, memory and disk that the full run needs |
| `results/H4/` | The full run of H4. `tables/h4.md` has the tables, `h4.json` the same numbers, and `h4_runs.json` the counts of every run |
| `results/H4_dry_run/` | The trial run of H4 on dry-run seeds: its tables, and the time and memory that the full run needs |
| `results/H5/` | The full run of H5. `tables/h5.md` has the tables, `h5.json` the same numbers, and `h5_runs.json` the counts of every run |
| `results/H5_dry_run/` | The trial run of H5 on dry-run seeds: its tables, and the time and memory that the full run needs |
| `results/H_checks/` | Checks made after the run, by `check_h.py`: item 4, the number of places for the 24-hour mark, and how confident the attackers with linked records are (`linkconf.txt`, with the same numbers in `linkconf.json`). `gapweights.txt` and `gapweights.json` have better attackers for `H2_off5_7d`, made later. The end of `RESULTS_H.md` explains them |
| `sna/` | The simulator and the attackers. `h.py`, `hscore.py` and `hclass.py` are the H series. They use the modules of the earlier series, so those stay here |
| `tests/` | The tests. Those of the earlier series check the code that H shares with them |
| `archive/` | The earlier rounds: C1 to C6, E1 to E6, F1, and G1 to G8 |

The raw files of the full runs are not in the repository. They are on the machine that made them.
