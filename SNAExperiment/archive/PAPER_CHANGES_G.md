# What else changes in the paper

Notes for the author. This goes with `PAPER_DRAFT_G.md`, which is a new Appendix B. The paper itself (v174) has not been touched.

## What the confidence test shows

Section 1.1 of the paper defines "beyond the residual" by the confidence test of Appendix B.4. The full runs now have it (`results/analysis_g_conf.txt`).

- **With bundles the test passes without exception:** all eight vantages, at all four crowd sizes.
- **Without bundles it passes in some cells and fails in others.** Where it fails, the group is small, about 1% of the guesses at most.
- **An earlier version of this file said that the paper's claim rests on the bundles alone, because the test fails without them.** That came from a sample of 80 runs, which gave groups of about 5%. The full runs do not support it. With decoy identities, the design closest to the current paper, there is no such group with 103 devices, and two vantages have one of at most 0.04% with 308.

**What the bundles do change** is the exposure of the busiest devices, from 40% to 61% of their records with 103 devices down to chance. The confidence test does not see that. Without bundles an observer names a busy device far more often than that device is the source. So most of its guesses are wrong, even while it catches most of that device's records. So the paper should report the busiest 1% beside the confidence test, and describe the bundles in Section 3.

## Sentences for the abstract and the conclusion

These replace the passages that begin "With 100 decoy transactions in flight".

> Every device sends the same number of packets on the same schedule, and filler takes the empty places. For a single record from devices that are online, neither a network observer nor any single server names the device measurably better than chance, with 103 or 308 devices. This includes the busiest 1% of devices, which an observer names on 61% of their records when volume is not hidden. When an attacker knows that 50 records come from one device, a 24-hour delay keeps it under 1 in 10 on average, with 31 devices or more and devices offline up to 20% of the time. With 103 devices offline 5% of the time it is right 1.4% of the time.

## Places that describe the old design

| Place | What it says now | What it needs |
|---|---|---|
| Abstract, last sentences | 4.8% and 1.4%, 100 decoys, ROC area 0.51 to 0.57 | The sentences above |
| 1.1, the residual | "In no cell of Table B.1 does a vantage have a group of its most confident guesses that is right more than half the time" | Still true with bundles. Add the busiest 1% beside it |
| 3.2, delivery mechanism | Random timing, padding, unrelated traffic | Add the fixed bundle and filler |
| 3.4 and Table 2 | Device holds of 240 s and 120 s, second relay 300 s, registry every 120 s | The device holds are gone, and the wait for the bundle replaces them. Second relays and C hold to the marks. The registry publishes every 15 minutes |
| 3.4, decoys | About one hundred decoy transactions in flight, two decoy operators | No decoys by default. Filler makes no record. Decoys can stay as an option for crowds under about 30 devices |
| Table 3 | Row for a decoy operator | Remove it, or keep it for the option |
| Table 4 | Row for both decoy operators | The same |
| 6.3, limitations | Passive attackers, no coalitions | Add: devices must be able to send every 15 minutes, linked records need the delay setting, and missed bundles are not measured |
| 7, conclusion | 4.8% and 5.5%, 100 decoys | The sentences above |
| Table A.2, row 13 | Joint inference across a device's repeated transactions: not tested | Tested for the network and for single servers, for up to 50 linked records (B.5). The argument about the validator's log over years stays open |
| Table A.2, row 16 | Misuse of decoy credentials | Remove it if decoys go |
| The Integration paper [3] | Device timing (3.10), holds (7.1), traffic figures | The same design change |

## Questions the text will raise

- **Cameras.** The paper is about cameras first. A camera has to be switched on and connected to send a bundle every 15 minutes. If it is not, it misses bundles, and B.5 applies. Section 3 should say how a camera sends.
- **Member lists.** C knows the member list of each submission. Every crowd size in the draft is then the number of devices on that list, against C.
- **The statement on AI use** names the models used so far. It may need an update if this draft is used.

## Where the numbers come from

| Part of the draft | Source |
|---|---|
| B.3, Table B.1 | G4, `G4_all15_p30` |
| B.3, Table B.2 | G1 for the first two rows, G4 for the third. The earlier experiment is F1, `F1_main`. The 40% above is `G1_none_mixed_decoys` |
| B.3, small crowds | G7, `G7_small` |
| B.4, Table B.3 | `results/analysis_g_conf.txt`, from the raw files of G1, G4 and G7 (`check_conf.py raw`) |
| B.5 | G7. The devices that never miss a bundle are G2, `G2_on_7d` |
| B.6 | G7 for recognizable filler and the classifiers, G3 for the planted mistakes, G5 for the marks, G4 for the omitted bundles |
| B.7 | G4 and G7 |
