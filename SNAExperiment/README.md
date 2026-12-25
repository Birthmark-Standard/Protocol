# SNA Experiment

> **Start with `ANALYSIS_G.md`.** The Protocol paper reports the G series, with F1 as the baseline. The G series tests the fixed bundle. G1 to G7 are done, and `ANALYSIS_G.md` pulls them together. `GPLAN.md` holds the plan. All other rounds are an archived record under `archive/`: C1 to C6, E1 to E6, and F1, which measured the earlier mechanism (`archive/ANALYSIS_F1.md`). `archive/ARCHIVE.md` lists each round with its commit and files, and `archive/results/` holds their results folders. The text below describes the archived rounds; its paths point into `archive/`.

This experiment tests the Semantic Non-Assembly property of the Birthmark Protocol. The question is whether one compromised component can take a public registry record and name the device that produced it more often than a passive network observer can.

The experiment simulates the protocol's full message flow, with real and decoy traffic. It attacks every record from each internal vantage, with every node of the pool compromised in turn.

The Protocol paper reports it in Appendix B. The experiment has been run twice, as experiments C1 and C2. Experiments C3, C4 and C5 test stronger attackers. Experiment C6 compares two candidates: the credential path and blind-issued one-time certificates. Experiments E1 to E5 repeat the main experiment on new seeds (E1) and test the K-record attacker under conditions less favourable to it (E2 to E5). The table below lists each experiment's cells, files and code.

- `archive/PREDICTIONS_C1.md` to `archive/PREDICTIONS_C6.md` hold each experiment's predictions, committed before its run.
- `archive/RESULTS_C1.md` to `archive/RESULTS_C6.md` hold every finding.
- `archive/results/C1/` and `archive/results/C2/` hold the generated tables, data and figures. `PAPER_TABLE.md` in each has the headline tables.
- `archive/results/C3/` to `archive/results/C6/` and `archive/results/C6_second/` hold the tables of C3 to C6.

The sections "Experiments C3, C4 and C5" and "Experiment C6: two candidates" describe C3 to C6, and "Experiments E1 to E5" describes E1 to E5.

## Experiments

| Experiment | Cells | Results folder | Predictions | Results | Code |
|---|---|---|---|---|---|
| C1 | R = 1 and 150 | `archive/results/C1/` | `archive/PREDICTIONS_C1.md` | `archive/RESULTS_C1.md` | `5a138228417cdb522f11712c5d2d4309e4c5ba27`, the commit that added the results. Its code is the same as `0187bc1`. At that commit the configuration hash is `3767ea7a7f82e097`, the value in `archive/results/C1/run_info.json`. |
| C2 | R = 1, 100 and 300, with the packet-type control | `archive/results/C2/` | `archive/PREDICTIONS_C2.md` | `archive/RESULTS_C2.md` | `d70ca20c5d7008a3efd942312127e883ce63af3e`, recorded in `archive/results/C2/code_commit.txt`. At that commit the configuration hash is `c54e444f07f27a7a`, the value in `archive/results/C2/run_info.json`. `git diff d70ca20 HEAD -- sna` shows any change to the code since. |
| C3 | R = 1 and 100; R = 300 for decoy knowledge and coalitions | `archive/results/C3/` | `archive/PREDICTIONS_C3.md` | `archive/RESULTS_C3.md` | `fe7d69832c3c06161c58d9ce2d8a502b889dc579`, recorded in `archive/results/C3/run_info.json` |
| C4 | R = 1 and 100 | `archive/results/C4/` | `archive/PREDICTIONS_C4.md` | `archive/RESULTS_C4.md` | `fe7d698`, recorded in `archive/results/C4/run_info.json` |
| C5 | R = 1 and 100 | `archive/results/C5/` | `archive/PREDICTIONS_C5.md` | `archive/RESULTS_C5.md` | `fe7d698`, recorded in `archive/results/C5/run_info.json` |
| C6, first run | R = 1 and 100 | `archive/results/C6/` | `archive/PREDICTIONS_C6.md` | `archive/RESULTS_C6.md` | `42509f01a7ddbf804fbdf4ac6990ce0d97a82fae`, tag `sna-c6-run1`, recorded in `archive/results/C6/run_info.json`. It is `fe7d698` with a change to `sna/onetime.py` for identities that request certificates and make no capture in the run. |
| C6, second run | R = 1 and 100 | `archive/results/C6_second/` | `archive/PREDICTIONS_C6.md` | `archive/RESULTS_C6.md` | `d3d9fc44e884fadd729b71afe8fc4220c4bc2114`, tag `sna-c6-run2`, recorded in `archive/results/C6_second/run_info.json` |
| E1 | R = 1, 100 and 300, with the controls | `archive/results/E1/` | `archive/PREDICTIONS_E1.md` | `archive/RESULTS_E1.md` | `1a13328`, the parent of the results commit `022ccee`. `archive/results/E1/run_info.json` records no commit. |
| E2 | R = 1; R = 100 for three settings | `archive/results/E2/` | `archive/PREDICTIONS_E2.md` | `archive/RESULTS_E2.md` | `e181ccd239739b778405faf3d742a0609dcd28cb`, recorded in `archive/results/E2/run_info.json` |
| E3 | R = 1 and 100 | `archive/results/E3/` | `archive/PREDICTIONS_E3.md` | `archive/RESULTS_E3.md` | `e181ccd`, recorded in `archive/results/E3/run_info.json` |
| E4 | R = 1; R = 100 with a 10-hour window | `archive/results/E4/` | `archive/PREDICTIONS_E4.md` | `archive/RESULTS_E4.md` | `e181ccd`, recorded in `archive/results/E4/run_info.json` |
| E5 | R = 1 | `archive/results/E5/` | `archive/PREDICTIONS_E5.md` | `archive/RESULTS_E5.md` | `e181ccd`, recorded in `archive/results/E5/run_info.json` |

`git diff COMMIT HEAD -- sna` shows any change to the code since an experiment's commit.

`python -m sna run` writes to `archive/results/E1/` by default, on the E1 seeds; C2 ran it with `--seeds c2`. `archive/results/C2/` also holds the run's console output (`run_log.txt`) and the Python packages installed on the machine that ran it (`versions_before_run.txt`).

C2's R = 1 cell repeats C1's R = 1 cell: the same traffic, seeds and models. Its stored figures equal C1's (`archive/C1_C2_figures.csv`).

## What is measured

**Device named.** Every vantage starts from a registry record and names one device. A decision is right when the named device produced the record. This is the primary measure.

**Calibrated confidence.** Each vantage's match score is turned into a probability that the match is right. The fit uses half the runs and is applied to the other half, split by run parity.

Accuracy is read against two references:

| Reference | Meaning |
|---|---|
| Chance, feasible set | A uniform guess among the devices whose packets could have produced the record, given the protocol's timing. Multiple of chance is accuracy divided by this rate. |
| Passive observer | An attacker with no keys and no internal timing. A vantage's **lead** is its accuracy minus the observer's on the same records. |

## Vantages

There are six component vantages, the passive observer, and the combined view of one node.

| Vantage | Holds | Knows exactly |
|---|---|---|
| Passive observer | nothing | the posted record time and each device packet's departure |
| First hop, credential (A) | relay transit key | its own hold, on the device packets it relayed |
| First hop, content (D or G) | relay transit key | its own hold, on the device packets it relayed |
| Credential processor (C) | transit and ring-signing keys | the median of its own three fan-out sends, over its own transactions, with a prior of 1/17 that it was the record's C |
| Validator (V) | token-decryption and signing keys | its own reply times, which name the device |
| Gatekeeper | transit and countersignature keys | its own postings |
| Content server (F or I) | transit and registry-signing keys | its content arrival, on the records it submitted |
| Combined view of one node | every key of every role the node held | every entry above for each role the node held |

"Knows exactly" lists what each likelihood uses. Every vantage also sees the posted record time and the device packets on the wire. Other links carry legs padded to one size class or gossip frames of one constant size. No likelihood uses them.

- **Every node is compromised in turn.** One run scores every node as the compromised one, on every record.
- **First hops** cannot tell which records they took part in, so they are scored on every record. A first relay cannot tell whether it relays a credential or a content packet, so one first-relay model serves A, D and G. The two first-hop rows differ only in which records count as ones the node took part in.
- **The credential processor** is scored on every record, as every node outside the active gatekeeper set.
- **The content server** is scored on the records it submitted, which it identifies by the content hash it submitted.
- **The gatekeeper** is scored as each of the three active gatekeepers.
- **The combined view** combines a node's roles as likelihood ratios against the passive observer. A second relay holds no evidence in this framework. Its decisions are classed by the roles the node held in the record's own transaction. A class is **identifiable** when it includes a destination role (C, F or I), because the node reads the plaintext hash there and can select those records. Every other class is **oracle-conditioned**: the node cannot select those records, so the row is not an attack.
- **No coincident role.** For each node vantage, the rows on the records in which the node held at most one role are reported on their own. They are the comparison for the single-role vantages.

## The protocol as simulated

**Pool and roles**
- 20 Registry Nodes serve as submission servers. There is one validator, and three nodes are active gatekeepers in each run.
- A transaction has a credential path (A → B → C) and two content paths (D → E → F and G → H → I).
- C, F and I are distinct and never active gatekeepers.
- The relays are drawn under the routing design's guarantees only. A, D and G are pairwise distinct, and each differs from its own path's destination. B, E and H each differ from their own path's first relay and destination. Every other coincidence is allowed, so one node can hold roles on two paths.

**Padding**
- Every transit leg is padded to a size drawn uniformly from 420 to 460 bytes.
- The gatekeeper fan-out uses 820 to 860 bytes.
- A 22-byte TLS 1.3 record overhead, measured on real sessions, is added on the wire.
- Registry submissions are not transit legs. They travel as gossipsub frames of a constant 284 bytes on the wire.
- The passive observer selects first-hop packets by size class. The byte values in `params.py` (relay legs 420 to 460 B, fan-out 820 to 860 B) are stand-ins for the classes specified in Integration v62 section 7.3. Results depend on class membership, not on the byte values: `tests/test_padding.py::test_specified_padding_classes_give_the_same_decisions` sets the specified classes and gives the same decisions, run by run.

**Decoys**
- A decoy is a genuine transaction from a registered identity held by the decoy infrastructure. It is approved, fanned out, posted and finalized exactly as a real transaction, and it produces a permanent registry record.
- 100 decoy transactions are in flight at every level of real traffic.
- Each decoy identity captures at the rate of one real device in the same cell, so no identity's rate stands out. In the main cells that is about once every 20 minutes.

**Board and registry**
- Each match board pushes its new matches to every content server every 10 seconds, on its own schedule.
- A content server confirms a transaction once its own pre-match hold has released and two boards' pushes carry the match. It drops the transaction after 30 minutes without quorum.
- The registry merges F's and I's submissions into one record at intake, once both have reached every Registry Node.
- The registry posts merged records on its own 120-second schedule. The posted time is the record time. The record names neither F nor I.
- A passive observer sees the submissions' gossip frames but cannot tell which record they belong to.

**Simulation scope**
- The simulation contains protocol traffic only.
- Network latency is fixed per pair of hosts within a run, with per-packet jitter. There is no queueing.
- Processing before each send is uniform: 0.5 to 3 ms per node, 5 to 50 ms at the validator, 1 to 10 ms at a gatekeeper, and 5 to 50 ms for each gossip validation.

## Hold timing

Every hold is a geometric lottery on a 10-second tick, released unconditionally at three times its own mean. Each stage's release probability is set so the stage hits its target mean.

A relay picks its hold from its hop position only. A first relay re-encrypts the routing code with the payload, and a second relay forwards the payload alone. A relay cannot tell whether a packet is on the credential path or a content path. The two relay holds add to a mean of 360 s along every path, with a standard deviation of 263.7 s before network time.

Each hold releases on one of three kinds of clock:
- **The node's own clock:** relays, C, and F's and I's pre-match holds.
- **The validator's own clock.**
- **A separate gatekeeper hold clock:** a gatekeeper's own hold.

The device's channels and the post-match lottery use a fresh random phase for each packet.

**Serialized fan-out.** From C's receipt of CV-2, the transaction's three gatekeeper legs share one draw per tick of C's node clock. Each successful draw sends the next leg, in a random order. The next draw starts at the following tick, so no two legs leave on the same tick.

**Departure bundling.** After the gatekeeper's own hold, a posting draws for a place in each 30-second bundle of that gatekeeper's grid. It has a 25% chance at each boundary and boards unconditionally at the 12th.

**Registry bundling.** Confirmed submissions from every content server leave together on one shared 120-second schedule.

**Registry posting.** The registry posts each merged record at the next boundary of its own 120-second schedule. Both submissions reach the registry just after a boundary of the registry bundle schedule, which has the same period. Within a run, the posting wait is one fixed offset between the two schedules' phases.

| Stage | Target mean | Tick | Release probability per tick | Cap |
|---|---|---|---|---|
| First relay hop (A, D, G), every path | 60 s | 10 s | 14.46% | 180 s |
| Second relay hop (B, E, H), every path | 300 s | 10 s | 3.08% | 900 s |
| Device's credential-channel hold | 120 s | 10 s | 7.52% | 360 s |
| Device's content-channel holds, each drawn separately | 240 s | 10 s | 3.84% | 720 s |
| C's hold before sending CV-1 | 30 s | 10 s | 26.86% | 90 s |
| V's hold before sending CV-2 | 30 s | 10 s | 26.86% | 90 s |
| C's serialized fan-out, per draw | 20 s | 10 s | 37.65% | 60 s per draw |
| Gatekeeper's own hold | 30 s | 10 s | 26.86% | 90 s |
| Departure bundle inclusion lottery | 25% per boundary | 30 s | 25% | 12 boundaries |
| F's and I's pre-match hold | 120 s | 10 s | 7.52% | 360 s |
| Post-match lottery | 30 s | 10 s | 26.86% | 90 s |
| Registry bundle wait | uniform | shared 120 s schedule | not applicable | 120 s |
| Registry posting wait | one offset per run | registry's 120 s schedule | not applicable | 120 s |

The measured mean, standard deviation and maximum of every stage are in each experiment's `timing.json` and `TABLES.md`.

## The attack

- **Records.** Each record is a posted registry entry. Its record time is the posted time.
- **Candidates.** Every first-hop packet from a device is a candidate on its own. Decoy identities' packets are included for every vantage, because no vantage can tell them apart.
- **Scoring.** Each vantage scores every candidate by the likelihood of the record time given that candidate. The likelihoods are built by Monte Carlo simulation of the protocol, on seeds separate from every scored run. A capture's three packets cannot be told apart on the wire, so each likelihood is pooled over the three.
- **Decision.** For each record, a vantage names the device with the highest posterior summed over that device's packets. Ties break in a random order of the devices.
- **Pairing.** Every vantage is paired with the passive observer on the same records.

## The claim criterion

For one vantage or class in one cell, the claim criterion passes when both conditions hold:

1. **Top 1% precision.** Take the 1% of the vantage's matches that it is most confident in. The upper bound of the 95% interval on the share of them that are right must be below 50%.
2. **Coverage.** Fewer than 0.1% of the vantage's matches may belong to any most-confident group in which the matches are right more than half the time.

A vantage that passes cannot identify a meaningful subset of its own guesses and be right about most of them.

**Stability rule.** A row needs at least 50 right and 50 wrong decisions at the device level. A row that misses it is unstable. It is reported as unstable and is not read as a finding.

## Columns

Each row of `summary.csv`, `summary.json` and `controls/*.csv` is one vantage, or one class of the combined view, in one cell. Rates are fractions. The main columns:

| Column | Meaning |
|---|---|
| `config`, `cell`, `R` | the configuration, the cell and its real volume |
| `vantage`, `subset` | the vantage, and the records it is scored on: `all records`, `no coincident role`, or a class of the combined view |
| `n`, `decisions` | the records scored |
| `dev_accuracy`, `dev_ci_lo`, `dev_ci_hi` | device-named accuracy, the correlation rate, with its 95% interval |
| `dev_random` | chance: a uniform guess among the feasible devices |
| `dev_lift_random` | multiple of chance, with `_lo` and `_hi` |
| `dev_contribution` | the lead over the passive observer on the same records, with `_lo` and `_hi` |
| `count_p50` | the size of the largest group of the vantage's guesses, taken most confident first, that is right more than half the time |
| `coverage_p50` | `count_p50` as a share of the vantage's guesses |
| `auc`, `auc_lo`, `auc_hi` | the area under the ROC curve of the calibrated confidence against whether the guess is right, with its 95% interval |
| `conf_max` | the largest calibrated confidence of any guess |
| `p_at_1`, `p_at_1_hi` | the share right among the 1% most confident guesses, and the upper end of its 95% interval |
| `claim` | the claim criterion above: `p_at_1_hi` below 50% and `coverage_p50` below 0.1% |
| `stable`, `runs_needed` | the stability rule, and the runs an unstable row would need |
| `prevalence`, `identifiable` | for a class of the combined view: its share of records, and whether it holds a destination role |
| `sub_*` | the same measures at the submission level: the named packet belongs to the record's own capture |

The papers report `count_p50`, `coverage_p50`, `auc`, `shuffle_auc` (the AUC with device labels shuffled) and the confidence deciles in `summary.json` (`reliability`). `claim` applies the older thresholds of the claim criterion; the papers use neither the `p_at_1_hi` bound nor the 0.1% threshold, and report the largest group itself.

## Diagnostics

Each diagnostic is a scoring variant on the same simulated traffic.

| Diagnostic | What it does |
|---|---|
| Timing evidence off | The observer with a flat timing likelihood. The candidate set, source addresses and priors are unchanged. |
| Record time at the midpoint | The observer and the content server score with the record time at the midpoint of F's and I's registry submissions. |
| Hits by packet type | The observer's submission-level hits split by the type of the packet it named (credential, F content or I content), each against its random rate, with the delay from each packet type's departure to the record time. |
| Match board share | The share of F's and I's confirmations set by the match board rather than by their own hold release. |
| Path delay | For credential packets (arrival at C) and F and I content packets (arrival at F or I), the mean and standard deviation of the delay from the packet's departure to its arrival, network time included. |
| Window halves | The observer's device-named accuracy in the first and the second half of the scored window, in every cell. The two agree when the 95% interval on their difference contains zero. |
| Packet type revealed | The observer scored as if told each packet's true type (credential, F content or I content). Each packet is scored under the record-time density of its own type, built from the same Monte Carlo samples and bin width as the pooled density. It is paired with the pooled observer on the same records, in every cell of every configuration, with each one's chance rate and multiple of chance, the lead, and its hits by the type of the packet it named. It shows what the observer gains when the packet type is revealed, which is what the padding is worth at the first hop. It covers the first hop only: no likelihood follows packets across later links. In the main cells it mostly separates credential packets from content packets, because F and I content have the same delay to the record. A typed density can rule out more candidates, so a gain can come from a smaller feasible set; the two chance rates show it. |

## Controls

| Control | What changes | What it shows |
|---|---|---|
| Label shuffle | Within each run, every candidate's device label is permuted at random on the same scores. | Accuracy falls to the feasible chance rate for every vantage. |
| Shuffle test | For the observer, the shuffled picks are compared with the permuted unshuffled picks, the feasible counts with the unshuffled ones, and the estimator with 200 further permutations per run. | Whether any shortfall below chance comes from the shuffle, the feasible-set calculation or the estimator. |
| Every hold off | Every hold, lottery and schedule is set to zero. The 30-second departure grid and the 10-second board push remain. | The combined view's detection passes through when no hold hides it. |
| Credential path sets the record time | Relays as in the main run, and every credential-side stage at a 150 s mean: the device's credential channel, C, V, the fan-out at 50 s per draw, the gatekeeper and the inclusion lottery. Everything else is off. About 2% of transactions miss quorum within 30 minutes and are dropped. | The match board sets at least 95% of the confirmations, so the record time follows the credential path. |
| Content paths set the record time | Relays as in the main run, and the device holds both content channels at a 7,200 s mean. Everything else is off. | Content arrival sets at least 95% of the confirmations. |
| F content path sets the record time | Relays as in the main run, and the device holds its F channel at a 7,200 s mean. Everything else is off. | F's own content arrival sets F's confirmation, and F's submission is the later one, on at least 95% of the records. |

A device hold delays the packet before it leaves the device, so it adds no noise to a candidate's timing. Each control's measured share is reported with it.

## Cells and runs

- Real volume is R real transactions in flight, each cell with 100 decoy transactions in flight. C1 has cells R = 1 and 150. C2, and the code as it stands, have cells R = 1, 100 and 300.
- Rates are R / D and 100 / D. D is the mean time a transaction stays in the system, from capture to the registry posting its record. It is calibrated under each configuration's own holds on 40 runs at R = 150. The calibration repeats until both counts in flight are within 3% of their targets.
- The counts in flight are measured in every run and reported beside their targets in each experiment's `run_info.json`.
- Real and decoy transactions arrive at their normal rates from time zero to the end of the run.
- The warm-up lasts the longest capture-to-finalization time measured in the calibration, plus 5 minutes. Scoring starts after it, once traffic in flight is steady. Every run checks that no transaction takes longer than the warm-up, and stops if one does.
- The scored window lasts 1 hour in the main cells. At R = 1 it is extended until it holds 200 real transactions per run on average, because only real records are scored. Only records introduced in the window are scored. The in-flight counts, the chance rates and every table use the window only.
- The cool-down after the window lasts as long as the warm-up, so every record introduced in the window finalizes. Transactions keep arriving through it, because their packets are candidates for the window's late records. A real transaction introduced in the window that never finalizes, which only a quorum timeout can cause, is counted and reported.
- A control whose holds differ from the main configuration's has its warm-up, window and cool-down scaled by the ratio of its longest capture-to-finalization time to the main configuration's.
- Packets from the warm-up and the cool-down stay in every vantage's candidate list.
- Every configuration runs 100 runs per cell.
- A run's traffic depends only on its real volume and run id. So does its scoring, through a random order of the devices drawn from the configuration, the volume and the run id. A cell kept from an earlier run therefore reproduces that run's decisions on the same platform and package versions. `archive/results/C2/run_info.json` records the Python, numpy and scipy versions and the platform.

Intervals on accuracy resample whole runs, with a cluster bootstrap of 2,000 resamples. AUC intervals use the clustered-data variance of Obuchowski (1997).

## Running it

Requires Python 3.10 or later. Run from this directory.

```
pip install -r requirements.txt
python -m sna run
```

On Windows, use `py -m pip install -r requirements.txt` and `py -m sna run`.

`run` does every step:
1. calibrates D;
2. builds the attacker's models;
3. simulates and scores every run of the main configuration and the controls;
4. writes every file in the results directory (`archive/results/E1/` by default).

It is resumable: rerunning the same command skips the runs already on disk. Results depend only on the cell and run id, not on the worker count or completion order. A results directory written under other settings is refused.

- `--runs N` sets the main configuration's runs per cell. Each control runs its own count or N, whichever is smaller.
- `--workers N` sets the worker processes. The default is half the cores. Workers run at below-normal priority, so the machine stays usable. The run prints the elapsed time and an estimate of the time remaining as it goes.
- `--out DIR` sets the results directory.
- `--seeds SET` sets the traffic seed set: `e1` (default), `e1_dry` or `c2`. A results directory is resumed only on its own seed set.
- `python -m sna run --runs 2 --out results/quick` runs every step on two runs per cell, in about 20 minutes on a four-core machine.
- Fast tests: `python -m pytest tests -q`, about 3 minutes. `tests/test_e.py` checks the E1 to E5 options. The test of C2's R = 1 decisions runs only where `archive/results/C2/raw/` is and the versions are C2's.

The full run of C2 took 8.7 hours on 8 worker processes.

## Experiments C3, C4 and C5

These use C2's main configuration, its calibrated D, its windows, its traffic seeds and its models (read from `archive/results/C2/run_info.json`), and change only what each item changes. Every new option is off by default, and with every option off the code reproduces C2's R = 1 decisions.

| Experiment | Item | Attacker or variant | Module |
|---|---|---|---|
| C3 | Decoy knowledge | A party that knows one decoy operator's decoys, or both, removes their packets and replies from its candidates. A validator of a manufacturer that keeps records of its credentials has real credentials only as candidates. | `sna/decoys.py` |
| C3 | Coalitions | The validator with each node, classed by the node's role in the record's transaction. A first relay with the destination on its own path: the inner packet (CredP, ContP_F or ContP_I) is byte-identical at both, so the pair links source address to packet exactly; for a content path that names the record's device, for the credential path the record still follows by timing from the transaction's quorum on the match boards. | `sna/coalition.py` |
| C3 | Same-role coalitions | Several nodes in one role, pooled on top of the observer: first relays (2, 3 or 6 nodes, their own holds), second relays (2, 3 or 6 nodes, when each packet they relayed reached its destination), two or three gatekeepers (the later of two postings, or the quorum), and the record's F with I (both content arrivals). | `sna/coalition.py` |
| C3 | Compromised nodes | k = 1 to 6 nodes, each in every role it holds. A record is scored by what the coalition holds of it: a content path at both ends is exact; the credential path at both ends links C's transactions through A by the time after quorum; a destination uses its arrival, through its path's second relay when held; otherwise the observer with every relay, C and gatekeeper role pooled. | `sna/coalition.py` |
| C3 | Decoy concentration | Fewer decoy identities, each at a multiple of a device's rate; the observer with and without a discount for an address's capture rate. | `sna/decoys.py` |
| C3 | Decoy volume | 100, 50, 10 and 0 decoys in flight; every vantage. | `sna/stronger.py` |
| C4 | Ceiling attacker | Told each transaction's true posting, it picks one of that posting's records. | `sna/krecord.py` |
| C4 | K records and edit chains | Told that K records share a device, or told an edit chain, it sums the observer's calibrated log posteriors over the records. | `sna/krecord.py` |
| C4 | Workloads | W1 (lognormal rates), W2 (W1 with sessions), W-mismatch (real devices W2, decoys one rate). | `sna/sim.py` |
| C4 | Link-level tracer and Registry Node | A global passive observer following every leg on the wire: relays, destinations, validator, and quorum by the protocol's schedules. Pieces of up to 10 arrivals are counted exactly, larger ones by matrix scaling. It scores every device by the joint likelihood of a transaction's three packets. The Registry Node adds the link from each record to its two submissions. It is in no job. In the main configuration it scores below the observer on model seeds, so the C4 tables have no tracer row and say so. | `sna/tracer.py` |
| C5 | Delay marks and drops | A first relay, the access network or the validator delays its target's packets, or drops one and the device resubmits. Record-finding accuracy: how often the actor picks the marked transaction's record. | `sna/active.py` |
| C5 | Validator withholding | The validator answers its target and withholds or delays every other credential it serves over a window. | `sna/sim.py`, `sna/active.py` |
| C3 | Several validators | Three validators, real devices and decoys each split 50/30/20; each validator alone on its own devices' records, and C reading key_ref. | `sna/sim.py`, `sna/attacks.py` |
| C5 | Withholding under several validators | The target's own validator withholds or delays every other credential under its key. | `sna/sim.py` |

Run a job from this directory:

```
python -m sna.stronger c3_kc c3_conc c3_vol c3_kc_r300 c3_val --runs 100 --out archive/results/C3
python -m sna.stronger c4_obs --runs 100 --out archive/results/C4
python -m sna.stronger c5_marks c5_drops c5_withhold c5_withhold3 --runs 100 --out archive/results/C5
```

The jobs are:

| Job | Items | Cells |
|---|---|---|
| `c3_kc` | C3 decoy knowledge and coalitions | R = 1, 100 |
| `c3_kc_r300` | the same | R = 300 |
| `c3_conc` | C3 decoy concentration, factors 5 and 25 | R = 1, 100 |
| `c3_vol` | C3 decoy volume 50, 10 and 0 | R = 1, 100 |
| `c4_obs` | C4 ceiling, K records and chains on the observer, workloads | R = 1, 100 (2-hour window at R = 100) |
| `c5_marks` | C5 delay marks, shorter quorum timeouts, the match board window | R = 1, 100 (67-hour window) |
| `c5_drops` | C5 drops with resubmission | R = 1, 100 |
| `c5_withhold` | C5 validator withholding | R = 1, 100 |
| `c3_val` | C3 several validators | R = 1, 100 |
| `c5_withhold3` | C5 withholding under several validators | R = 1, 100 |

Each run of a job writes one record per output file in `raw/`, so a job is resumable as C2's is. `--workers` and `--label` work as for `python -m sna run`. After the runs, the job writes `TABLES_C3.md`, `TABLES_C4.md` or `TABLES_C5.md` (each with a `.json`), with three parts:

- **Main table.** Accuracy and its interval over runs, chance, the multiple of chance, the lead over the observer on the same records, `count_p50`, `coverage_p50`, AUC, the stability rule, and the bound from the posting schedule where it applies. C4 adds the ceiling attacker, the K-record attacker per K and the edit-chain attacker per chain length. C5 has one row per setting: how often the attacker finds the target's record.
- **Spread of the posterior and calibration.** At the calibrated temperature: Shannon entropy and min-entropy in bits, the effective anonymity set (2 to the entropy), and top-1, top-5 and top-10 accuracy. The naming rate over true devices with at least 10 records: the median, the 90th percentile, and the worst-off device (the one named most often) with its records. The calibration error, the error a perfectly calibrated attacker would reach at the 99th percentile by sampling alone at the same confidences, and a flag when the attacker is badly miscalibrated: its calibration error is above that sampling level and exceeds both 2 points and a quarter of the larger of its accuracy and its mean confidence.
- **Reliability.** For each row, the confidence deciles: mean confidence against hit rate.

**Chance**, in every table: the expected accuracy of naming, for each decision, one candidate drawn uniformly from the candidates the vantage finds feasible for it (a device with a packet the vantage's densities allow, or for C5 a record its density allows), and zero when the truth is not feasible. A variant that changes the candidate set, such as known decoys, gets its chance by the same definition from its own feasible candidates.

Each run's elapsed time is in its `run_info.json`, and its worker count in its `run_log.txt`.

`archive/results/C3_dry_run/` to `archive/results/C6_dry_run/` hold dry runs of C3 to C6 on model seeds (2 runs per cell for C3 and C6, 1 for C4 and C5), and `archive/results/C6_second_dry_run/` one of the second C6 run (1 run per cell).

A full run uses the evaluation seed set of C3 to C6 (`eval_seed` in `sna/stronger.py`). Add `--dry` for a dry run on model seeds; its tables are named `_dry_run` and say so on their first line:

```
python -m sna.stronger c3_kc c3_conc c3_vol c3_kc_r300 --runs 2 --dry --out archive/results/C3_dry_run
```

## Experiment C6: two candidates

C6 simulates two candidates on the same relay layer and compares them: the **credential path** (C2's main configuration, here with three validators split 50/30/20) and **blind-issued one-time certificates** (`sna/onetime.py`). Neither is a baseline. Both use the same captures from the same devices (one seed gives both the same capture times and sources), the same relay holds and schedules, the registry's 120-second submission and posting schedules, the C4 workloads and edit chains, the evaluation seeds of C3 to C5, the same metrics and the same definition of chance.

In blind-issued one-time certificates, each capture is one packet: through a first relay and a second relay, with the same wrapping as a content packet, to one destination Registry Node, which submits it to the registry. Certificates come from three issuers (split as the validators), 20 at a time, directly from the issuer: when a device's stock falls to 5, or in a variant on a random schedule independent of captures at 1.25 times the device's rate of use; they expire after two weeks. The C6 tables end with each variant's refills, stock and revocation delay. A natural variant has no device hold; a lengthened-hold variant holds the packet on the device 693 s on average, so its latency matches the credential path's.

Vantages in both candidates: the passive observer, each first relay, the destination (F or I in the credential path, the destination Registry Node in the other), and a first relay with the destination on its path. In blind-issued one-time certificates also: the destination told each source address's issuer (`destination_keyed`, an upper bound); each issuer alone, with the observer, with one first relay, and with the destination Registry Node; and the issuer withholding or delaying refills. The K-record, ceiling and edit-chain attackers run on both.

```
python -m sna.stronger c6 c6_issuer --runs 100 --out archive/results/C6
```

| Job | What | Cells |
|---|---|---|
| `c6` | both candidates (`cp`; `otc` natural and `otcL` lengthened hold, each with threshold refills or, as `otcR` and `otcLR`, the random schedule) under W0, W1, W2, W-mismatch and the two edit-chain settings | R = 1, 100 (2-hour window at R = 100) |
| `c6_issuer` | the target's issuer withholding, delaying, or not touching refills, windows of 10 to 120 minutes | R = 1, 100 (67-hour window) |

A second C6 run, in its own folder, adds the batch sweep (1, 5, 20 and 100 certificates, natural variant), a destination that drops or delays every packet it receives (the device resubmits a dropped transaction after a wait just past its candidate's longest natural delay), and the issuer's withholding windows of 6, 12 and 24 hours:

```
python -m sna.stronger c6_batch c6_dest c6_issuer_long --runs 100 --out archive/results/C6_second
```

| Job | What | Cells |
|---|---|---|
| `c6_batch` | the batch sweep: the issuer, the stock and the revocation delay per batch | R = 1, 100 |
| `c6_dest` | a dropping destination (resubmission means 30 minutes to 6 hours) or a delaying one (600 or 1,800 s), in both candidates | R = 1, 100 (67-hour window) |
| `c6_issuer_long` | the issuer withholding or delaying refills over 6, 12 or 24 hours | R = 1, 100 (67-hour window) |

The job writes `TABLES_C6.md` (and `.json`): one table per vantage with both candidates in adjacent rows for each cell and workload, and each candidate's measured latency beside it; then the spread, calibration and reliability sections of the C3 to C5 tables. `archive/C6_PARTIES.md` lists what each party holds in each candidate, from the design descriptions only.

## Experiments E1 to E5

**E1** is the main experiment and its controls on new traffic seeds: the same configuration, cells, runs per cell, vantages, controls and tables as the main experiment described above, run with `python -m sna run`. Its traffic seeds are the first 8 bytes of SHA-256 of `sna-e1|R=<R>|run=<run id>`, shifted right one bit. The `--seeds` option selects the seed set: `e1` (the default), `e1_dry` (a dry run on model seeds, 1,970,000,000 + 1,000 R + run id) or `c2`.

**E2 to E5** test the K-record attacker (`sna/krecord.py`) under conditions less favourable to it. They use the main configuration at R = 1 (one real device, 100 decoys, a 64.9-hour window holding about 200 real records), score the passive observer only, and run 400 runs per cell. Edit chains are off. Evaluation seeds are the first 8 bytes of SHA-256 of `sna-e-eval|R=<R>|run=<run id>`, shifted right one bit; models come from seed 1,900,000,000 and dry runs from 1,950,000,000. Every option is off by default, and with every option off the simulator gives the same run, bit for bit, as before the options existed.

Every K > 1 rate is given a grouping of K records that you are told come from one device. The tables give K, the grouping, its purity and its stride beside every K > 1 rate. K = 1 has no grouping and has its own tables. Every table leads with the rate, its interval and chance.

**The address layer** (`params.py`, `sim.py`). The wire shows an address; the truth stays with the identity. `addr_share` identities share an address, placed at random in groups, so a real device shares an address with decoys. `addr_pool` addresses belong to each identity; a capture's three packets leave from one of them, drawn per capture (`per_record`) or kept for a geometric stay of mean `addr_stay` captures (`sticky`). Decoys copy the structure (matched) or do not (`addr_share_decoy` 1: decoy-only addresses hold one decoy; `addr_pool_decoy` 1: decoys keep one address). The attacker names an address. It is right when the address belongs to the device; the strict rate requires the address the group's records used most. The user-level rate assumes a uniform guess among the users on the named address: the address-level rate divided by `addr_share`.

| Experiment | What changes | Attackers |
|---|---|---|
| E2 | `addr_share` 1, 2, 5, 20 and `addr_pool` 2, 3, matched and unmatched; `sticky`; `addr_share` 5 with `addr_pool` 2. R = 100 for the control, `addr_share` 5 and `addr_pool` 2 (2-hour window) | The naive observer and K-record attacker; on churn, also the pair-aware attacker: for each pair of the 20 addresses with the highest K-sum, each record scored by the better of the two, the best pair named. On the control and `addr_share` 5, matched and unmatched, at R = 1, also the volume-only attacker: each of the naive observer's candidate addresses scored by its first-hop packet count in the naive observer's windows, with no timing likelihood, summed over the group's records |
| E3 | Workloads W0, W1 (each identity's rate a lognormal multiple of the device rate), W2 (W1 with sessions for 20% of identities), W3 (every identity's rate × (1 + 0.6 cos(2π (t − 14 h) / 24 h)), time zero at 00:00) and W3mis (real devices W3, decoys W0), at R = 1 and 100. Under W1 and W2 every identity, real or decoy, draws its multiplier and its session status alike, with one scaling constant over all identities. W1mis and W2mis, at R = 1: the one real device at the device rate (W1mis) or always with sessions (W2mis); decoys draw as under W1 or W2, scaled over the decoys alone. `addr_share` 5 with unmatched decoys at R = 1 | The naive observer; the rate-aware observer with Poisson counts (misspecified) and with counts fitted per workload on model seeds; the capture-aware observer, which groups an address's packets into captures from the wire, scores each capture once by the record time after its last packet given its spread, and requires a group's K records to come from K distinct captures; the capture-distinct oracle, the same told the true captures (an upper bound) |
| E4 | Stride (every s-th record of the device, s = 1, 2, 5, 10) and purity (a share of a group's records replaced by other identities' records from the same window, rounded to whole records). R = 100 with a 10-hour window | The naive K-record attacker |
| E5 | The observer's models fitted on 1, 3, 10 and 30 model runs and the full set; on configurations with every hold's mean × 0.75 or 1.25, and × 0.5 or 2; and as one gamma density with no per-hop structure. W0 and W1 | The naive observer and K-record attacker |

Run from this directory, one experiment per folder:

```
python -m sna run --out archive/results/E1
python -m sna.eexp e2 --out archive/results/E2
python -m sna.eexp e3 --out archive/results/E3
python -m sna.eexp e4 --out archive/results/E4
python -m sna.eexp e5 --out archive/results/E5
```

E2 to E5 are resumable as the main experiment is, and write `TABLES_E2.md` to `TABLES_E5.md` (each with a `.json`) and `costs.json`, the mean worker seconds of one run per cell. `--dry` makes a dry run on model seeds; `--tables` rewrites the tables from the raw files. `archive/results/E1_dry_run/` to `archive/results/E5_dry_run/` hold the dry runs.

`python -m sna.compare E1` (or `E2` to `E5`) reads `archive/results/E1/` and `archive/PREDICTIONS_E1.md` and writes `archive/results/E1/COMPARISON.md`: one line per item or part, with the measured value, the range as printed and one word, held, failed or unstable. `--dir` names another folder to read, `--to` another folder to write. It stops with a message if the folder lacks a file it needs. E1's item 8 (cost) reads the console output, so E1 runs with its output saved:

```
python -m sna run --out archive/results/E1 --workers 22 2>&1 | tee archive/results/E1/run_log.txt
```

## Scripts

| Script | What it prints |
|---|---|
| `archive/compare_r1.py` | `python archive/compare_r1.py OLD_RESULTS --new NEW_RESULTS` compares the R = 1 cells of two runs, decision by decision, from their `raw/` folders, and prints how many decisions differ and the package versions each run recorded. `raw/` folders are not in this repository; they exist on the machine that made a run. |
| `archive/c5_marks_extra.py` | `python archive/c5_marks_extra.py archive/results/C5 > c5_marks_extra.json` reads C5's `raw/` files and prints what the C5 tables do not carry, for each setting and cell: the target's marked transactions, the share with no posted record (by path for drops), the share of the target's transactions one fixed node relayed first, and the transactions withheld or delayed. `archive/results/C5/c5_marks_extra.json` is its output for C5. It writes nothing. |
| `archive/examine_e.py` | `python archive/examine_e.py [--extra-runs DIR]` prints the figures behind the causes of the E1 to E5 misses in `archive/RESULTS_E1.md` to `archive/RESULTS_E5.md`: per-run rates against the device's record count, dry run against full run, the runs in which the device is alone on its address, and, with `--extra-runs`, 560 more `addr_pool` 2 unmatched runs. E2 to E5 parts read `raw/` folders, which exist on the machine that made a run. `archive/results/examine_e.txt` is its output. It writes nothing else. |
| `archive/check_f1_skip.py` | `python archive/check_f1_skip.py [--runs 400] [--workers 4]` tests whether rule 1's 40-minute skip window causes F1's R = 1 result: the passive observer on `F1_main` at R = 1, with the skip and with no skip, on the same scratch seeds (2,190,000,000 + run id), then the device's records and volume rank in each batch of the runs with a right pick. It writes `results/F1_skip_check/output.txt` and `runs.json`. The output that is reported is in `archive/results/F1_skip_check/`. `archive/RESULTS_F1.md` reports it. About 9 minutes on 4 cores. |
| `python -m sna.fgroups` | `python -m sna.fgroups --out results/F1 [--cells ...] [--R 100 300] [--workers 4]` builds F1's activity groups at R = 100 and 300 from the raw files, read only: realized-rate tertiles and sessions per device, with every vantage; tertile by sessions, deciles, the top 5% and 1%, concentration over devices, mechanism on minus off by group, and decoy cover. It first checks what the raw files hold, checks that the tertiles add up to `TABLES_F.json` and that R = 1 gives the F1 tables' own group rows, and stops without writing tables if a check fails. It writes `TABLES_F_groups_R100_R300.md` and `.json` and `tables_groups_build_log.txt` next to the F1 tables, never over a file. `raw/` folders exist on the machine that made a run. |
| `python -m sna.g` | The G series (`GPLAN.md`): the fixed bundle. `python -m sna.g list` prints the cells. The filler test (G3) trains a classifier per party (`sna/gclass.py`). `python -m sna.g run --out <folder> [--exp G1] [--cells ...] [--R 100] [--runs n] [--workers 4] [--dry]` runs them and writes `tables/g.md` and `g.json`. A stopped run continues where it was when the same command is given again. `python -m sna.g tables --out <folder>` rewrites the tables. `python judge_g1.py results/G1` checks a finished G1 run against `PREDICTIONS_G1.md`. `python judge_g3.py results/G3` does the same for G3 and `PREDICTIONS_G3.md`, `python judge_g2.py results/G2` for G2 and `PREDICTIONS_G2.md`, `python judge_g5.py results/G5` for G5 and `PREDICTIONS_G5.md`, `python judge_g6.py results/G6` for G6 and `PREDICTIONS_G6.md`, `python judge_g4.py results/G4` for G4 and `PREDICTIONS_G4.md`, and `python judge_g7.py results/G7` for G7 and `PREDICTIONS_G7.md`. Cells with large runs get fewer workers, so that they fit in 80% of the machine's memory (`--memory` sets another amount in GB). |
| `analyze_g.py` | `python analyze_g.py` derives the tables of `ANALYSIS_G.md` from the committed tables of G1 to G7, read only, and writes `results/analysis_g.json` and `results/analysis_g.txt`. |
| `check_conf.py` | `python check_conf.py raw` reads the raw files of G1, G4 and G7, read only, and writes `results/analysis_g_conf.txt`: whether an attacker can tell which of its guesses are right, the claim test of the paper's Appendix B.4. `python check_conf.py scratch` does the same on scratch seeds, about 6 minutes on 3 workers. |
| `check_phone.py` | `python check_phone.py --R 30\|100 [--runs 12] [--workers 2] [--cases 0 1 ...]` tests how many missed bundles, and how long gaps, the final design can bear with the delay setting on, on scratch seeds. `PHONE_TEST.md` reports it. About 5 minutes for each R, 6 GB a worker at R = 100. |
| `check_g2.py` | `python check_g2.py [--runs 12] [--workers 3]` compares 12-hour and 24-hour marks of the delay setting on scratch seeds. `RESULTS_G2.md` reports it. About 10 minutes, 5 GB a worker. |
| `check_g5.py` | `python check_g5.py same\|ties\|raw [--workers 4]` traces the one miss of G5: linked against unlinked filler on the same runs, how much ties move a rate, and the raw files of G1 and G5 name by name (on the machine that holds them). `RESULTS_G5.md` reports it. |
| `check_g4.py` | `python check_g4.py day\|small\|delay\|linked\|filler [--workers 3]` tests the 15-minute schedule where G4 did not look: whole days, 10 and 30 phones, the 24-hour delay setting, linked photos, and the filler test. `RESULTS_G4.md` reports it. 3 to 10 minutes each. |
| `check_g3.py` | `python check_g3.py [--runs 1000] [--workers 4]` measures how much recognizable filler the bundle can bear, from 0 to 10%, on scratch seeds. `RESULTS_G3.md` reports it. About 5 minutes on 4 cores. |
| `check_g1.py` | `python check_g1.py scorer\|queue\|late [--workers 4]` runs the checks behind `RESULTS_G1.md` on scratch seeds: F1's scorer against the new one, the waits of busy phones over whole days, and the photos that a normal run leaves unpublished. 1 to 3 minutes each on 4 cores. |
| `archive/analyze_f1.py` | `python archive/analyze_f1.py [--page DIR]` derives the tables of `archive/ANALYSIS_F1.md` from `archive/results/F1/TABLES_F.json` and `archive/results/F1/TABLES_F_groups_R100_R300.json`, read only, and writes `archive/results/F1/analysis_f1.json` and `analysis_f1.txt`. With `--page`, it also writes one JSON file per table of the F1 analysis page, each carrying the script's own code. |
| `archive/conf_tail.py` | `python archive/conf_tail.py archive/results/C2 --cell main__R100_D100 --vantage content_server` reads one cell's `raw/` files and prints, for one vantage: the calibrated-confidence percentiles; for each level from 0.9 down to 0.05, how many guesses reach it, how many of those are right, and their mean confidence; the confidence in each half of the runs; the belief the model gives each record's true device, and how many records reach 0.5, 0.3, 0.2 and 0.1; the most confident hit and miss; and the `--top` most confident guesses (default 25). `--vantage combined` reads the combined view. It writes nothing. |

## Contents

In the table, `results/C*/` means `archive/results/C1/` and `archive/results/C2/`. They hold the same files, except that `code_commit.txt`, `run_log.txt` and `versions_before_run.txt` are in `archive/results/C2/` only.

| Path | Contents |
|---|---|
| `archive/RESULTS_C1.md` to `archive/RESULTS_C6.md`, `archive/RESULTS_E1.md` to `archive/RESULTS_E5.md` | every finding; the E files also give the cause of each miss |
| `archive/PREDICTIONS_C1.md` to `archive/PREDICTIONS_C6.md` | the predictions, written and committed before the run; each of C3 to C6 lists its changes before the run |
| `archive/PREDICTIONS_E1.md` to `archive/PREDICTIONS_E5.md` | the predictions of E1 to E5, from their dry runs |
| `ANALYSIS_G.md`, `results/analysis_g.json`, `results/analysis_g.txt` | the whole G series in one document: findings, interpretation, what the paper can state, and the derived tables |
| `PAPER_DRAFT_G.md`, `PAPER_CHANGES_G.md` | a draft of the paper's Appendix B on the G series, and the list of other places in the paper that change |
| `results/analysis_g_conf.txt`, `results/conf_checks/` | the output of `check_conf.py raw`, and of `check_conf.py scratch` |
| `PHONE_TEST.md`, `results/phone_checks/` | the plan for the test on real phones, and the output of `check_phone.py` |
| `RESULTS_G7.md`, `results/G7/` | the results and the full run of G7: the final design as a whole |
| `RESULTS_G4.md`, `results/G4/`, `results/G4_checks/` | the results and the full run of G4: interval, size and cost, and the output of `check_g4.py` |
| `RESULTS_G6.md`, `results/G6/` | the results and the full run of G6: how to offer the 24-hour delay |
| `RESULTS_G2.md`, `RESULTS_G5.md` | the results of G2 (linked photos and the delay setting) and G5 (unlinked filler) |
| `results/G2/`, `results/G5/` | the full runs of G2 and G5: tables, `run_info.json`, `run_log.txt` and the output of the judge |
| `results/G2_checks/`, `results/G5_checks/` | the output of `check_g2.py` and `check_g5.py` |
| `RESULTS_G3.md` | the results of G3: the filler test |
| `results/G3/` | the full run of G3: tables, `run_info.json`, `run_log.txt` and the output of `judge_g3.py` |
| `results/G3_checks/` | the output of `check_g3.py` |
| `RESULTS_G1.md` | the results of G1: the fixed bundle against eight attackers |
| `results/G1/` | the full run of G1: tables, `run_info.json`, `run_log.txt` and the output of `judge_g1.py` |
| `results/G1_checks/` | the output of `check_g1.py` |
| `results/G3_dry_run/` | the dry run of G3 on dry-run seeds: tables, `run_info.json`, `run_log.txt` and the output of `judge_g3.py` |
| `results/G1_dry_run/` | the dry run of G1 on dry-run seeds: tables, `run_info.json`, `run_log.txt` and the output of `judge_g1.py` |
| `archive/results/E1_dry_run/` to `archive/results/E5_dry_run/` | the dry runs of E1 to E5 on model seeds |
| `archive/results/E1/` to `archive/results/E5/` | the tables, `run_info.json`, `run_log.txt`, `versions_before_run.txt` and `COMPARISON.md` (each item against its predicted range); E1 also `timing.json`, `summary.json`, `controls/` and `figures/`, the figures drawn after the run from `summary.json` and `timing.json` |
| `archive/results/examine_e.txt` | the output of `examine_e.py` |
| `archive/results/C3/` to `archive/results/C6/`, `archive/results/C6_second/` | `TABLES_C3.md` to `TABLES_C6.md`, each with a `.json`; `run_info.json` (the jobs with their cells, variants, runs and configuration hashes, the seeds, the code and predictions commits, the package versions and the elapsed time); `run_log.txt`, the console output; `versions_before_run.txt`, the Python packages on the machine that ran it |
| `archive/results/C5/c5_marks_extra.json` | the output of `c5_marks_extra.py` for C5 |
| `archive/results/C3_dry_run/` to `archive/results/C6_dry_run/`, `archive/results/C6_second_dry_run/` | the dry runs on model seeds: their tables, cost per run and `run_info.json` |
| `archive/C1_C2_figures.csv` | every reported figure of C1 and C2, one row each, with its value in each experiment and whether it changed |
| `results/C*/summary.json`, `summary.csv` | every row of the main configuration, with the shuffle and the diagnostics |
| `results/C*/TABLES.md` | the full tables |
| `results/C*/PAPER_TABLE.md` | the headline tables |
| `results/C*/controls/` | each control's rows, and the shuffle test |
| `results/C*/timing.json` | every stage's delay, capture to finalization, packet-type delays and the match board share, per configuration and cell |
| `results/C*/run_info.json` | seeds, runs per cell, D and its calibration, the counts in flight, the cost per run, and for C2 the package versions |
| `results/C*/figures/device_named.png` | how often each vantage names the device, against chance |
| `results/C*/figures/confidence_reliability.png` | each vantage's confidence against how often it is right |
| `results/C*/figures/latency.png` | capture to registry posting |
| `archive/results/C2/run_log.txt`, `code_commit.txt`, `versions_before_run.txt` | C2's console output, the commit it ran, and the Python packages on the machine that ran it |
| `sna/params.py` | every numeric input |
| `sna/lottery.py` | the hold lottery and the likelihood densities |
| `sna/sim.py` | the simulator |
| `sna/attacks.py` | record and candidate extraction, likelihood models, scoring of every vantage, the shuffle test |
| `sna/analyze.py` | metrics and intervals |
| `sna/experiment.py` | configurations, cells, seeds, calibration, the run worker |
| `sna/report.py` | every file in `archive/results/C2/` |
| `sna/runner.py` | resumable parallel execution |
| `sna/stronger.py` | the C3 to C6 jobs, their cells and variants, the worker, and the tables |
| `sna/decoys.py`, `sna/coalition.py`, `sna/krecord.py`, `sna/tracer.py`, `sna/active.py`, `sna/devscore.py` | the C3 to C5 attackers |
| `sna/onetime.py` | blind-issued one-time certificates: its simulator and its attackers |
| `sna/report345.py` | the C3 to C6 tables |
| `sna/eexp.py` | the E2 to E5 jobs, cells, settings, models and attackers |
| `sna/reporte.py` | the E2 to E5 tables |
| `archive/C6_PARTIES.md` | what each party holds in each candidate of C6 |
| `tests/` | fast tests |

## What this experiment does not test

The simulation uses the 20-node pool and the transaction described above. It does not model:

- the jurisdiction filter or the skew in the device's choice of destinations;
- the grouping of device-table lines by destination pseudonym;
- a first-hop vantage that is told which destination a routing code leads to;
- injection of packets to fill a relay. A device does not choose its second relay, and every hold is drawn per packet, so packets an attacker injects and knows do not change its posterior among the packets it does not know;
- a validator that chooses verdicts.
