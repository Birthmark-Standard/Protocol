"""Section 3.9, second model: how much does the Section 3.7 skew close the gap?

Model
-----
17 destination servers spread over 8 unequal-sized jurisdiction tags (server
counts 3,2,2,2,2,2,2,2). Every server has the same number of device-table
lines, so a tag's share of lines equals its share of servers. The device's
validator is in tag J = 0.

For each submission the device picks C, F and I in three different tags
(Section 3.7):
    C : uniform over the servers outside J
    F : from the servers outside C's tag
    I : from the servers outside C's tag and F's tag
Without the skew F and I are uniform over those servers. With the skew the
servers in J have their weight multiplied by one factor. The factor is solved
so that J's share of the tags a first relay sees (over C, F and I) equals its
share of lines.

Every combination of three tags is enumerated with its probability, so the
result is exact (no sampling error). Servers in one tag are interchangeable, so
it is enough to enumerate tags.

A submission uses each tag at most once in its three lines. No tag can then be
seen in more than one-third of the packets, so no tag may hold more than
one-third of the lines. The script stops if one does.

The script reports the largest absolute gap between the tag frequencies a
first relay sees and the line shares.

F is drawn before I, so with the skew F is in J more often than I is. The
frequencies a first relay sees cover both and do not depend on the order.

Paper statement supported
-------------------------
Integration v70, Section 3.9. With 17 destination servers in 8 unequal-sized
tags, the largest gap is 4.8 points without the skew and 0.0 points with it.

The second set of server counts (4,3,3,2,2,1,1,1) is not in the paper. It shows
that one factor for J closes the gap at J only. Where the other tags differ in
size, a gap remains at those.
"""
import sys
import numpy as np

SERVERS = (3, 2, 2, 2, 2, 2, 2, 2)              # in each tag, as in the paper
OTHER_SERVERS = (4, 3, 3, 2, 2, 1, 1, 1)        # not in the paper
J = 0


def check(servers):
    """The rule of Section 3.7: no tag holds more than one-third of the lines."""
    total = sum(servers)
    for tag, n in enumerate(servers):
        if 3 * n > total:
            raise ValueError(f"tag {tag} holds {n} of {total} lines ({100 * n / total:.1f}%). No tag may hold more than "
                             "one-third of the lines, because a submission uses each tag at most once in its three lines.")


def tag_probabilities(servers, J, factor):
    """P(C in tag), P(F in tag) and P(I in tag), by enumerating every three different tags."""
    tags = range(len(servers))
    w = [n * (factor if t == J else 1.0) for t, n in enumerate(servers)]
    out = np.zeros((3, len(servers)))
    for c in tags:
        if c == J:
            continue
        p_c = servers[c] / (sum(servers) - servers[J])
        for f in tags:
            if f == c:
                continue
            p_f = p_c * w[f] / (sum(w) - w[c])
            for i in tags:
                if i in (c, f):
                    continue
                p = p_f * w[i] / (sum(w) - w[c] - w[f])
                out[0, c] += p
                out[1, f] += p
                out[2, i] += p
    return out


def solve_factor(servers, J):
    """The factor on J's weight at which J's seen share equals its line share (bisection)."""
    share = servers[J] / sum(servers)
    if 3 * servers[J] == sum(servers):
        raise ValueError("the validator's tag holds exactly one-third of the lines: F or I would always have to be in it, "
                         "and no finite factor gives that.")
    seen = lambda factor: tag_probabilities(servers, J, factor)[:, J].sum() / 3
    lo, hi = 0.0, 1.0
    while seen(hi) < share:
        hi *= 2
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if seen(mid) < share else (lo, mid)
    return (lo + hi) / 2


def run(servers, J, skew):
    check(servers)
    factor = solve_factor(servers, J) if skew else 1.0
    p = tag_probabilities(servers, J, factor)
    return np.array(servers) / sum(servers), p.sum(axis=0) / 3, factor, p


def main(out=sys.stdout):
    gaps = {}
    for servers in (SERVERS, OTHER_SERVERS):
        print(f"servers in each tag: {servers}{'' if servers == SERVERS else '   (not in the paper)'}", file=out)
        for skew in (False, True):
            share, seen, factor, p = run(servers, J, skew)
            gap = float(np.abs(seen - share).max())
            gaps[servers, skew] = gap
            print(f"skew {skew}" + (f"   factor on J's weight = {factor:.3f}" if skew else ""), file=out)
            print(" share", np.round(share, 3), file=out)
            print(" seen ", np.round(seen, 3), file=out)
            print(f" max gap = {100 * gap:.1f} points   P(F in J) = {p[1, J]:.3f}   P(I in J) = {p[2, J]:.3f}", file=out)
    return gaps


if __name__ == "__main__":
    main()
