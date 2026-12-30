# RoutingModels

Small simulation and enumeration scripts behind the numbers in Section 3.9
("Limits of the Routing Design") of *Birthmark Protocol Integration*, version 70
(arXiv 2602.04933). Each script is short, reads top to bottom, and has its
model and the paper statement it supports in its docstring.

These are simple models. They are not part of the Protocol paper's Appendix B
experiment (`SNAExperiment/`), which tests different vantages and is run with
different code.

## Run

    pip install -r requirements.txt
    python run_all.py > output.txt
    diff output.txt expected_output.txt      # no output with NumPy 2.5.3

Runtime is about one second. Expected output was produced with Python 3.13 and
NumPy 2.5.3. `jurisdiction_inference.py` depends on NumPy's random generator
(PCG64) and on the order in which cells run (one generator, seeded once). A
different NumPy version can move an estimate: by a few tenths of a point in the
cells the paper quotes, and by up to about a point in the cells with the fewest
packets. `diff` then shows those lines, and the result is still
reproduced if they are that close. The other three scripts do not sample.

## Which script supports which sentence in the paper

| Paper statement (Integration v70, Section 3.9) | Script | Seed / size | Output |
|---|---|---|---|
| Eight equal tags, no skew: a first relay that guesses the least-seen tag names the validator's tag about 38% of the time after 100 packets, 63% after 300 and 94% after 1,000. Chance is 12.5%. | `jurisdiction_inference.py` | seed 1, 4,000 trials per cell | k = 8 rows: 0.371, 0.638, 0.941 |
| With 17 destination servers in 8 unequal tags, the largest gap between the tag frequencies a first relay sees and the line shares falls from 4.8 to 0.0 points with the skew. | `skew_gap.py` | none (full enumeration) | "max gap" lines of the first set of servers |
| Eight equal tags, with the skew: F in the validator's tag is 1.6 times as likely. For the two tags that F and I are in, each is 1.8 times as likely to be the validator's tag as a tag that neither is in, which moves a Registry Node's guess for each from 12.5% to about 19%. Protocol Section 6.3 also gives the 1.8. | `closed_form.py` | none (exact fractions) | 1.615, 1.800, 18.75% |
| About 30% of transactions in a 20-node pool have at least one coincidence of a first relay with another path's destination. | `coincidence_exact.py` | none (full enumeration of 27,907,200 combinations) | 30.46% |

The first three scripts follow the jurisdiction rules of Section 3.7: C, F and I are in three different tags, and C is
never in the validator's tag. `coincidence_exact.py` applies no jurisdiction rule, as the paper says.

The stored output of the first script has a sampling error of up to 1.5 points (95%) in the cells the paper quotes. With
400,000 trials they are 37.7%, 63.1% and 94.1%.

The `k = 4` and `k = 16` rows and the other values of n in the first script's
output are extra cells that the paper does not quote. Neither does it quote the
second set of servers in `skew_gap.py`, (4,3,3,2,2,1,1,1). There the gap falls
from 6.7 to 1.0 points: one factor for the validator's tag closes the gap at that
tag, and a smaller one stays at the other tags when their sizes differ.

## What the models leave out

* `jurisdiction_inference.py` assumes equal tags, one device, and a first relay
  that sees every packet of that device. It does not model a skew.
* `skew_gap.py` shows the gap in the tags a first relay sees. It does not
  measure what F, I or a Registry Node can infer. It draws F before I, so with
  the skew F is in the validator's tag more often than I is.
* `closed_form.py` treats tags as equal, and the 1.6 is the average over F and I.
* `coincidence_exact.py` assumes uniform choice. A real table builder may
  weight nodes differently.
