# F5 design note: the Linking Attacker

This is a design note. No code is built for F5 now.

## The question

Can an attacker that is not told which records share a device link records to each other, and then name the device?

The Forensic Attacker (F2, F11) is told that K records share one device. The Linking Attacker must find those groups itself. F5 measures how well it does, and what that costs the Forensic Attacker when its grouping is inferred instead of given.

## What the attacker sees

- Every public registry record: its batch (its publish time on the hour) and nothing about its device. A decoy's content hash and metadata hash are gibberish and look like a real record's.
- The passive observer's view: every first-hop packet with its address and departure time, partial packets included.
- No content: the attacker does not compare images or metadata. That is outside this framework.

## The method

1. Per record, the observer's posterior over addresses. F2's raw files already hold each record's address scores for every observer (naive, fitted rate-aware, capture-aware, baseline), so F5 needs no new simulation.
2. Per pair of records in the window, a link score: the probability that both came from the same address, the sum over addresses of the product of the two records' posteriors.
3. Linking: records joined by agglomerative clustering on the link scores, with a threshold. A sweep of thresholds gives the trade-off between purity and group size.
4. The Forensic Attacker on the inferred groups: each group's decision as in F2, the device named right when it is the device of the group's most common true device.

## Measures

- Pairwise linking: precision and recall of "same device" against the truth, with chance beside them (the share of record pairs that share a device).
- Inferred groups: their size and purity (the share of a group's records from its most common device), set against F11's purity levels.
- End to end: the share of inferred groups whose device is named right, by group size, with chance.
- All of it by realized device rate (tertiles) and by sessions yes or no, as F2.

## Cells

The F2 cells (mechanism on and off), at R = 1 and 100. At R = 1 one real device sits among 100 fillers, so linking is mostly linking the device's records to each other against fillers' records. At R = 100 real devices also have to be told apart from each other.

## Cost

Table time only, from F2's raw files. The pairwise step is quadratic in the records of a window. At R = 100 that is about 6,000 records per run (about 18 million pairs), which fits in memory only if records are first cut into blocks by batch. This is to be measured before F5's predictions.

## Open points for Sam

- The threshold rule: a fixed sweep, or a threshold fitted on model seeds.
- Whether F5 also uses the Decoy-Classifier's discount (F4) when it builds the posteriors.
