# F series plan

The Protocol paper reports the F series only. No C or E result is reported. Any test the paper uses is run again in the F series. The C and E rounds stay as an archived record under `archive/` (`archive/ARCHIVE.md`).

This file holds the plan. It holds no predictions. Each F experiment gets its own `PREDICTIONS_F<n>.md`, committed before its run.

## Decisions made by Sam

1. **Mechanism for every F run.** Every identity runs it, real device or filler.
   - Rule 1: one random decoy trigger per clock hour. At the trigger, the decoy is skipped if the device's last real submission was sent less than 40 minutes earlier. Send time is the first-hop departure of the real submission, not the capture time.
   - Partials: every submission, real or decoy, carries 6 partial packets. That makes 9 packets, 3 of which form a valid match. Partials never create a record.
   - Hourly batch: as E6 (`reg_post_s` 3600, phase 0).
   - A decoy uses the device's own token. Its content hash and metadata hash are gibberish.
2. **Population.** The E3 joint W2 law: every identity draws its own rate (lognormal), and a share has sessions. A daily rhythm (the W3 factor) is layered on top. Real devices and fillers follow the same law unless a cell says otherwise.
3. **F1 is the baseline.** No grouping, one registry record at a time (K = 1), all vantages, R = 1, 100 and 300, with E1's controls. Also one W0 bridge cell with the mechanism on, and a mechanism-off control on F seeds.
4. **Forensic Attacker** is the name for the K-record attacker that is told K records share one device.
5. **R default** is 1 and 100 for every F experiment. F1 also runs R = 300. F6 runs R = 1. F10 has no attacker load.
6. **Every table** states chance beside its rate.

## Open decisions (pending)

Sam has not decided these. Each is built as an option. The default is marked.

| Decision | Options | Default in the code |
|---|---|---|
| Partial count | Fixed 6, or random with mean 6 (Poisson) | Fixed 6 |
| Partial drop point | `later` or `first_relay`. Only the first-hop vantages can differ. | `later` |
| Batch cut-off | A record publishes at the first hour mark at or after its finalization | At or after finalization |

## The experiments

| ID | Question | R | Main cells |
|---|---|---|---|
| F1 | Baseline: how often is the device named, per record, with no grouping? | 1, 100, 300 | Mixed population, W0 bridge, mechanism-off control, all vantages, E1's controls |
| F2 | Forensic Attacker: match rate against K | 1, 100 | K = 1, 2, 5, 10, 20, 50. Mechanism on and off. Naive, fitted rate-aware, capture-aware, oracle and baseline observers, fitted on each cell's own traffic. Grouped by realized device rate (tertiles) and by sessions yes or no |
| F3 | What each part of the mechanism buys, and its traffic cost | 1, 100 | Build-up arms: control, batch only, plus rule 1, plus partials. One part at a time around the plan: partials 0, 2, 6, 12 and random mean 6; decoys 0 to 3 an hour; skip window none or 40 minutes; batch hourly or exact. Two drop-point cells |
| F4 | Decoy-Classifier: can decoys be told from real submissions? | 1, 100 | Labeled traffic. AUC per vantage. Output used to discount decoys in the Forensic Attacker |
| F5 | Linking Attacker | 1, 100 | Design note only now |
| F6 | Set size and filler share | 1 | 101 and larger sets. Filler share from mostly filler to little. An attacker that knows the fillers |
| F7 | Shared addresses and churn with partials | 1, 100 | `addr_share` 1, 5, 20. `addr_pool` 2, 3. Sticky. Naive, pair-aware and volume-only observers |
| F9 | Attacker model mismatch | 1, 100 | Fitted on mechanism-off traffic, on 1 to 30 runs, holds x0.5 to x2 |
| F10 | Cost and time to verified | none | Packets and registry records per hour by activity group. Share published in the first and second batch |
| F11 | Forensic Attacker with weaker grouping | 1, 100 | Stride 1, 2, 5, 10. Purity levels as E4 |
| F12 | Dependence on the activity law | 1, 100 | Mixed population against W0, W1, W2, W3. Fillers on a different law from real devices |

F8 is optional and is not built now.

Suggested order: F1, F4, F2, F3, F11, F10, F6, F12, F7, F9, F5.

## Build items

B1 to B14 are built on branch `sna-f`. Every new option is off by default. With every option off, the code reproduces the C and E decisions bit for bit.

| Item | What |
|---|---|
| B1 | Skip window in seconds for rule 1. 0 keeps E6's behavior. |
| B2 | Partial count per submission: fixed, or random with a given mean. |
| B3 | Publish time and batch index of every record. Share published in the first and second batch after capture. |
| B4 | Partial drop point: `later` or `first_relay`. |
| B5 | W2 joint law with the W3 daily factor. Zero amplitude reproduces W2 joint bit for bit. |
| B6 | Filler share, filler law, and an attacker that knows the fillers. |
| B7 | Every model fitted on each cell's own configuration, on F model seeds. Baseline observer. Per-group tables. |
| B8 | K = 1, 2, 5, 10, 20, 50, with a window sized for the device's records. A K that does not fit is "not run", with the reason. |
| B9 | Decoy-Classifier (F4). AUC per vantage with a cluster bootstrap interval. Discount option for the Forensic Attacker. |
| B10 | Linking Attacker (F5): `F5_DESIGN.md` only. |
| B11 | Stride and purity (F11), address layer (F7), mismatch (F9), with the mechanism on. |
| B12 | Cost and latency (F10). |
| B13 | `sna/f.py`: cell registry, CLI, resumable runs, tables one cell at a time with peak memory logged. |
| B14 | Seeds: evaluation from SHA-256 of `sna-f|R=<R>|run=<run id>`. Models from 2,100,000,000. Dry runs from 2,150,000,000 + 1000 R + run id. |

## Build notes (stage 2)

The code is in `sna/f.py` (registry, workers, tables, command line), `sna/fclass.py` (the Decoy-Classifier) and new options in `sna/params.py` and `sna/sim.py`. `python -m sna.f list` prints every cell.

How the plan is read in the code. Each point is a choice that the plan did not fix.

- **R.** As in E2 to E6: real rate R / D and filler rate 100 / D, D from `e_params.json`. R = 1 gives 1 real device and 100 fillers. R = 100 gives 103 and 103. R = 300 gives 308 and 103. F6 sets its real devices and fillers directly, each at one capture per 20 minutes.
- **Send time (rule 1).** A submission's send time is the first departure of its three first-hop packets. The skip window replaces E6's in-hour skip when it is above 0.
- **Partial drop point.** `later`: the first relay holds a partial on its node clock and forwards it to another node, which drops it. So the first relay sees a hold, as for any packet. `first_relay`: the partial stops at the first relay, which knows it and leaves it out of its first-hop and combined likelihoods. E6's partials (option unset) stopped at the first relay with no hold seen, and no vantage left them out.
- **Daily factor.** The W2 joint law is drawn at its rate times 1 + 0.6, then thinned by the W3 factor on its own stream. Each run starts at a whole hour of the day drawn from its seed (`clock_random_start`). Without that, every run would start at 00:00, and a short window (R = 100) would always fall in the night trough.
- **Fillers.** Filler identities are E's decoy population. `filler_workload` gives them their own law. A filler on its own law takes no daily factor. The attacker that knows the fillers removes every filler address from its candidates.
- **E1's controls in F1.** E1's control holds with the F mechanism and population on. E1's controls posted at intake. Here the hourly batch posts them, as in every F run. Their warm-up and cool-down are the bound on capture to posting.
- **Windows.** F2 at R = 100 uses a 20-hour window (72,000 s), so a typical device has about 60 records for K = 50. F11 at R = 100 uses E4's 36,000 s. Everything else uses E's windows: about 200 real records per run at R = 1, and 1 hour at R = 100 and 300.
- **Models.** Every model is keyed by the hash of the configuration it is built under. Cells that differ only in R share timing and capture models.
- **Batch cut-off option.** `batch_min_wait_s` (default 0): a record waits for the first hour mark at least this long after its finalization.
- **Decoy-Classifier units.** The classifier is told which packets form a submission (an upper bound on its grouping).

## Smoke run and cost (stage 3)

The smoke run made 2 runs per cell for every cell at every listed R. It used the dry (model) seeds and quick models, in a scratch folder. Its outputs are not in the repository. `smoke/costs.json` holds the cost of each cell, the time of one full build of each model kind, and the proposed runs.

These are proposals. Each experiment's own prompt sets its runs per cell. The proposal is the most runs per cell, up to 400, that fit 12 hours on 4 workers:

| Experiment | Runs per cell | Hours |
|---|---|---|
| F1, R = 1 and 100 | 92 | 12.0 |
| F1, R = 300 | 18 | 11.7 |
| F2 | 400 | 1.0 |
| F3 | 400 | 5.6 |
| F4 | 400 | 0.1 |
| F6 | 400 | 1.1 |
| F7 | 400 | 0.5 |
| F9 | 400 | 0.1 |
| F10 | 400 | 0.0 |
| F11 | 400 | 0.3 |
| F12 | 400 | 0.5 |

Limits found:

- E1's two content-hold controls dominate F1. Their device holds average 2 hours, so a record's candidate band spans hours of packets. A run takes 5 to 10 minutes at R = 1. At R = 100 some runs pass 30 minutes. They were not run at R = 300. The F1 R = 300 line uses an estimate of about an hour per run for them.
- F2 at R = 100 writes 137 MB of raw output per run, and its tables needed 6 GB for 2 runs. The cause is the capture-aware observer and the oracle with 6 partials over a 20-hour window. At 400 runs this does not fit, so it needs a change before F2's run.
- F6 with 501 identities peaks at 4.6 GB per worker, so it runs on at most 3 workers in 16 GB.
