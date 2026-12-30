# The Birthmark Protocol: Companion Repository

A provenance system must show that a registered capture device's credential authorized the submission of the content. In an ordinary design, whoever checks the device and records the content can link the two, and that link is a map of who photographed what. The Birthmark Protocol never builds the map: it splits the work across independently operated components so that no single component holds what it takes to link a device to a record.

This repository is the companion repository of the two papers in `Docs/`: "The Birthmark Protocol: Achieving Semantic Non-Assembly in Media Provenance" (the Protocol paper) and "Birthmark Protocol Integration: Capture Device, Credential Validator and Edit Workflow" (the Integration paper). Both papers cite it as https://github.com/Birthmark-Standard/Protocol.

**To check a claim in the papers,** start with `EVIDENCE.md`. It lists the claims, the file behind each, and the command that reproduces it.

## Folders

| Folder | What it holds | Where it appears in the papers |
|---|---|---|
| `Docs/` | The Protocol paper, the Integration paper and the Messaging Structure specification | |
| `ProverifModels/` | ProVerif models of the privacy and integrity properties, each with a twin that carries one deliberate fault | Protocol paper, Appendix A and Table A.1 |
| `RoutingModels/` | Small simulation and enumeration scripts for the device routing table: the validator's tag a first relay can infer, the skew of F and I, and how often roles coincide | Integration paper, Section 3.9; Protocol paper, Section 6.3 |
| `SNAExperiment/` | A simulation of the protocol's full message flow. It measures how often a network observer, or any single server, names the device behind a registry record. The current experiment is the H series, which tests a design where every device sends the same number of packets on a fixed schedule. Its results are in `SNAExperiment/RESULTS_H.md`. The G series, on the design before this one, is in `SNAExperiment/archive/` with the earlier rounds | Protocol paper, Appendix B; Integration paper, Section 7 |
| `Benchmark/` | A harness that measures, for a Raspberry Pi 4, the device-side cost of a capture, the cost of proving a SHA-256 hash in zero knowledge, and the device-side primitives of the two anonymous-credential baselines in Protocol paper Table 5. The committed results are dry runs on a virtual machine, not Pi measurements. | Protocol paper, Section 6.1 and Table 5, and Integration paper, Section 8, which calculate these costs from published benchmarks |

Each folder has a README that says what it holds, how to run it and what the output means.

## Reproduce

| Folder | Needs | Command | Time |
|---|---|---|---|
| `ProverifModels/` | ProVerif 2.05, and Python 3.8 or later for the script | `python run_all.py` from `ProverifModels/` runs all 39 files. `proverif BM_Baseline_Identity.pv` runs one | about 6 seconds for all |
| `RoutingModels/` | Python 3 and NumPy | `python run_all.py > output.txt`, then compare with `expected_output.txt`, from `RoutingModels/` | about 1 second |
| `SNAExperiment/` | Python 3.10 or later, NumPy, SciPy and Matplotlib | H series: `python -m sna.h all --out results/my_H`. G series: `python -m sna.g run --out results/my_G7 --exp G7`, then `python archive/judge_g7.py results/my_G7`. Both from `SNAExperiment/` | H series: about 2 hours with 16 worker processes. G7: about 2.5 hours with 20 |
| `Benchmark/` | A Raspberry Pi 4 with the packages `python3 check_prereqs.py` lists | `python3 run_partA.py` for Part A; `python3 run_partB.py setup`, `prove` and `hash` for Part B; `python3 run_partC.py --partA-json PATH` for Part C, from `Benchmark/` | not recorded for a Pi |

The smallest check of `SNAExperiment/` is the test suite of the H series: `python -m pytest tests/test_h.py -q` from `SNAExperiment/`, about 1 minute. Its README has the commands for smaller runs. `SNAExperiment/archive/README_G.md` has those for the G series, and `SNAExperiment/archive/README_C_E.md` those for the earlier rounds.

## Licence

See `LICENSING.md`. The licence text is in `LICENSE`.
