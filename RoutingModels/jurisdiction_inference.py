"""Section 3.9, first model: can a first relay infer the validator's jurisdiction tag?

Model
-----
k equal-sized jurisdiction tags, and no skew. C, F and I are in three different
tags (Section 3.7). A device never uses its validator's tag (J) for the
credential destination C, so C is uniform over the k-1 tags other than J. F and
I are two different tags, drawn uniformly from the k-1 tags other than C's.

J is never C's tag, so it is always one of the k-1 tags that F and I are drawn
from, and it is one of their two with probability 2/(k-1). A packet is equally
likely to go to C, F or I:

    P(packet's tag = J)   = 2 / (3 (k-1))
    P(packet's tag = j)   = (1 - P(packet's tag = J)) / (k-1)   for each j != J

A first relay gets at most one packet of a submission, so the tags it sees are
independent draws. The first relay sees n packets from one device and guesses
that the least-seen tag is J (ties broken at random). The script reports how
often that guess is right, over T independent trials per cell.

Paper statement supported
-------------------------
Integration v70, Section 3.9. With eight equal tags and no skew, a first relay
names the validator's tag about 38% of the time after 100 packets from one
device, 63% after 300 and 94% after 1,000. Chance is 12.5%.

Reproducibility note
--------------------
One generator (seed 1) is shared by every cell and the cells run in the order
below. Changing the order, the grid or T changes the individual estimates
(within about +/-0.8 points at T = 4000).
"""
import sys
import numpy as np

SEED = 1
T = 4000
KS = (4, 8, 16)
NS = (10, 30, 100, 300, 1000, 3000)


def trial(rng, k, n, T=T):
    p_J = 2 / (3 * (k - 1))
    p_j = (1 - p_J) / (k - 1)
    p = np.array([p_J] + [p_j] * (k - 1))
    counts = rng.multinomial(n, p, size=T)
    # argmin with a random tie-break: noise < 0.5 never reorders distinct integer counts
    noise = rng.random(counts.shape) * 0.5
    return float(np.mean(np.argmin(counts + noise, axis=1) == 0))


def main(out=sys.stdout):
    rng = np.random.default_rng(SEED)
    results = {}
    for k in KS:
        print(f"k= {k} guess= {round(1 / k, 3)}", file=out)
        for n in NS:
            r = trial(rng, k, n)
            results[(k, n)] = r
            print(f"  n={n:5d}  P(argmin=J)={r:.3f}", file=out)
    return results


if __name__ == "__main__":
    main()
