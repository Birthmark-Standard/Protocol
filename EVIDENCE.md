# From the papers to the evidence

This file lists the claims in the papers that rest on this repository. For each it gives the file with the evidence, and the command that reproduces it. It covers Protocol v185, Integration v69 and Messaging Structure v136.

## The proofs: Protocol paper, Appendix A

Every property of Table A.1 has a model and at least one twin. A twin is a copy with one deliberate fault, and it must fail. The files are in `ProverifModels/`, the twins in `ProverifModels/twins/`.

| Property | Model | Result |
|---|---|---|
| A, E | `BM_Validator_Compromise_Content_SameClass.pv`, `BM_Validator_Compromise_Secrecy.pv` | Both hold, both twins fail |
| B | `BM_Baseline_Identity.pv` | Holds, the twin fails |
| C, F | `BM_ContentChannelServer_Compromise_Identity.pv` | Holds, the twin fails |
| D | `BM_CredentialChannelServer_Compromise_Identity.pv` | Holds, the twin fails |
| G, I | `BM_Gatekeeper_Compromise_QuorumForgery.pv`, `BM_Gatekeeper_Pair_Compromise_QuorumForgery.pv` | Both hold, both twins fail |
| H | `BM_ContentChannelServer_Compromise_RegistryConvergence.pv` | Holds, the twin fails |
| J | `BM_Gatekeeper_Compromise_Identity.pv` | Holds, the twin fails |
| K | `BM_FirstRelay_Compromise_Secrecy.pv` | Holds, the twin fails |
| L | `BM_CredentialChannelServer_Compromise_TokenBinding.pv` | Holds, all three twins fail |
| The honest run reaches every stage (A.1) | `BM_Pipeline_Liveness.pv` | All 8 events are reachable |

**To reproduce:** `python run_all.py` in `ProverifModels/`. It needs ProVerif 2.05 and takes a few seconds. The results are stored in `ProverifModels/expected_results.txt`.

**More than the papers report.** Eight further models are here. They test two gatekeepers together, F and I together, the validator with C (two models), the validator with one gatekeeper, a gatekeeper that holds the C-Ring key, the validator with a gatekeeper that C skips, and the honest run with one gatekeeper skipped. `ProverifModels/README.md` explains each.

## The simulation: Protocol paper, Appendix B

The results come from the H series in `SNAExperiment/`. In this table `h.md` is `SNAExperiment/results/H/tables/h.md`. It has a section for every cell and crowd size. `h.json` beside it has the same numbers.

| Where | Claim | Report (`SNAExperiment/RESULTS_H.md`) | Tables |
|---|---|---|---|
| B.2 | 10,820 runs, and the number of records scored | The run | `h.md`, `H1_single` |
| B.2 | 20 predictions fixed before the run, 19 held | The predictions | `SNAExperiment/PREDICTIONS_H.md`, `SNAExperiment/results/H/judge_h.txt` |
| Table B.1 | Nine vantages, 100 and 300 devices | H1, 100 and 300 devices | `h.md`, `H1_single` |
| B.3 | Without bundles the busiest 1% are named on 57.1% and 36.4% of their records | H3, What each part of the design is for | `h.md`, `H3_none`, passive observer |
| B.3 | Small crowds: 4.14%, 16.89%, 49.8% | H1, 10 and 30 devices | `h.md`, `H1_single` |
| B.3 | Decoys: 1.47%, and 0.99% in 1,000 later runs | Item 4 | `h.md`, `H1_decoys`, and `SNAExperiment/results/H_checks/item4.txt` |
| B.4 | Whether an attacker can tell which guesses are right | H1, Can an attacker tell which guesses are right? | `h.md`, `H1_single`, second table |
| Table B.2 and B.5 | Linked records, missed bundles, 252 results below 1 in 10 | H2 | `h.md`, `H2_off5_7d`, `H2_delay_off5_7d`, `H2_delay_off20_7d`. Later, better attackers gave higher rates for `H2_off5_7d`: `SNAExperiment/results/H_checks/gapweights.txt`. The paper has the rates of `h.md` |
| B.6 | Everyone recognizes filler: 44% to 49%, and 20% to 26% | H3, What each part of the design is for | `h.md`, `H3_control` |
| B.6 | Filler is not recognized: ROC area 0.499 to 0.506 | H3, Filler | `h.md`, `H3_filler` |
| B.6 | The four planted mistakes are found | H3, Planted mistakes | `h.md`, `H3_plant_split`, `_size`, `_order`, `_hold` |
| B.6 | Without marks 1.9 to 2.1 times chance | H3, What each part of the design is for | `h.md`, `H3_no_mark` |
| B.6 | Empty bundles not sent: 8.2% with 103 devices | Not in the H series. It is from G4 | `SNAExperiment/archive/results/G4/tables/g.md`, `G4_skip100`, "Validator, knows the gaps", top 1%. The report is `SNAExperiment/archive/RESULTS_G4.md` |
| Table B.3 | Time from capture to publication | H1, Time and data | `h.md`, `H1_single`, `H1_delay` |
| B.7 | Capacity and waiting captures | H2, Two places a bundle for the 24-hour mark | `h.md`, `H1_delay`, `H2_delay_off5_7d`, `H2_delay_off20_7d` |
| B.7 | The daily peak, 8.3 to 8.9 times | H2, Load of the daily release | `h.md`, `H2_*` |

The abstract and the conclusion of the Protocol paper repeat numbers from this table. So do Integration Sections 7.1, 7.2 and 7.7, and the Messaging Structure, "Hold timing", "Decoys during initial deployment" and "Observables per party".

**To reproduce,** from `SNAExperiment/`:

| Command | What it does | Time |
|---|---|---|
| `python judge_h.py results/H` | Judges the 20 predictions from the stored tables | Seconds |
| `python -m sna.h run --out FOLDER --cells H1_single --N 10 --runs 20`, then `python -m sna.h tables --out FOLDER` | Runs a small part of one cell | About 1 minute |
| `python -m sna.h all --out FOLDER` | Runs the whole series | About 2 hours with 16 workers |
| `python check_h.py item4` | Repeats the decoy runs, and the 1,000 later runs | About 10 minutes with 4 workers |
| `python -m sna.g run --out FOLDER --exp G4` | Runs G4 again | Not recorded |

The means of Protocol Table 2 are set in `SNAExperiment/sna/params.py` and `sna/h.py`. The lottery that every hold uses is in `sna/lottery.py`.

## The routing table: Integration paper, Section 3.9

| Claim (Integration v70) | Script in `RoutingModels/` |
|---|---|
| Without the skew a first relay names the validator's tag about 38%, 63% and 94% of the time after 100, 300 and 1,000 packets | `jurisdiction_inference.py` |
| The skew lowers the largest gap from 4.8 to 0.0 points | `skew_gap.py` |
| 1.6 times as likely for one server, 1.8 times for each of the two tags of F and I, and 12.5% to about 19%. Protocol Section 6.3 also gives the 1.8 | `closed_form.py` |
| About 30% of transactions have a coincidence (30.5% by enumeration) | `coincidence_exact.py` |

**To reproduce:** `python run_all.py` in `RoutingModels/`, about 1 second. The stored output is `expected_output.txt`.

## What this repository does not support

- **Device cost: 24 to 28 ms, and 430 to 600 ms for hashing.** Protocol Section 6.1 and Integration Section 8 calculate these from published benchmarks. The calculation is in the papers. `Benchmark/` measures the encryption of an earlier design, and its stored results are dry runs on a virtual machine.
- **Zero-knowledge comparison (Integration, Section 8.3).** The figures are from the published sources that the paper cites.
- **Data per device: 3.98 MB a day (Protocol, B.7).** It is calculated from the packet sizes in Integration Section 7.3. The simulation used smaller packets, and its own figure is 1.33 MB.
- **How often devices miss bundles, and how many captures they take.** Both are assumptions of the simulation.
- **What the papers argue and do not test.** Table A.2 and Section 6.3 of the Protocol paper list it.
- **An end-to-end implementation.** None exists yet (Protocol, Section 6.3).
