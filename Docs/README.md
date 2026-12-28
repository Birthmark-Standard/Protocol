# Documents

The two papers of the Birthmark Protocol, and the specification of its messages.

| File | What it is |
|---|---|
| `Birthmark_Protocol_v174.docx` | **The Protocol paper**, "The Birthmark Protocol: Achieving Semantic Non-Assembly in Media Provenance". The architecture, the threat model, the proofs (Appendix A) and the simulation (Appendix B) |
| `Birthmark_Protocol_Integration_v62.docx` | **The Integration paper**, "Birthmark Protocol Integration: Capture Device, Credential Validator and Edit Workflow". What a camera or phone, a validator and an editing tool have to do |
| `Birthmark_Protocol_Messaging_Structure_v129.md` | **The Messaging Structure specification.** Every message, field by field, with its size |

The number after `v` is the version. Only the newest version of each document is kept here. Older versions are in the Git history.

## A change that is not in the papers yet

Version 174 of the Protocol paper describes a design with random holds and about one hundred decoys, and its Appendix B reports the simulation C2. The simulation has moved on. The G series tests a new design, in which every device sends the same number of packets on a fixed schedule. That design has changed again since, and the H series tests it (`../SNAExperiment/PREDICTIONS_H.md`). It has no results yet.

- `../SNAExperiment/archive/ANALYSIS_G.md` has the results of the G series.
- `../SNAExperiment/PAPER_DRAFT_G.md` is a draft of the new Appendix B.
- `../SNAExperiment/PAPER_CHANGES_G.md` lists the other places in the papers that change.
