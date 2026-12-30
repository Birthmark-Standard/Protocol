"""Section 3.9, third statement: the residual signal after the skew (closed form).

With the skew on and eight equal tags (line share s = 1/8), a first relay sees
the validator's tag J in 1/8 of the packets. C is never in J, so all of these go
to F or I. On average over the two:
    F (or I) is in J with probability                  3 s / 2        = 3/16   = 0.1875
    F (or I) is in a given other tag with probability  (1 - 3/16) / 7 = 13/112 = 0.1161
Likelihood ratio for "F is in X", X = J against X != J:  0.1875 / 0.1161 = 1.6

A Registry Node sees which two servers submitted a record, so it sees the two
tags of F and I. They are never the same tag (Section 3.7).
    The two tags are a given pair with J in it with probability     (3/8) / 7  = 3/56
    The two tags are a given pair without J with probability        (5/8) / 21 = 5/168
where 3/8 = 2 * 3/16 is the probability that F or I is in J, 7 is the number of
partners J can have, and 21 the number of pairs among the other seven tags.
    Each of the two tags is (3/56) / (5/168) = 1.8 times as likely to be J as a
    tag that neither is in.
    The probability for each of the two moves from 1/8 = 12.5 % to
    1.8 / (2 * 1.8 + 6) = 18.75 %.

Paper statement supported
-------------------------
Integration v70, Section 3.9. A server that is F or I is 1.6 times as likely to
be in the validator's tag as in a given other tag. For the two tags that F and I
are in, each is 1.8 times as likely to be the validator's tag as a tag that
neither is in, and the probability for each moves from 12.5% to about 19%.
Protocol Section 6.3 gives the 1.8.

Not modelled: tags of unequal size, any other signal, and an order between F and
I. If a device draws F first and I second, F is in J a little more often than I.
The 1.6 is the average of the two. The 1.8 does not depend on the order.
"""
from fractions import Fraction
import sys


def main(out=sys.stdout):
    k = 8
    s = Fraction(1, k)
    p_in = Fraction(3, 2) * s                                       # F in J
    p_out = (1 - p_in) / (k - 1)                                    # F in a given other tag
    lr_one = p_in / p_out
    pair_with = 2 * p_in / (k - 1)                                  # the two tags are {J, a given other tag}
    pair_without = (1 - 2 * p_in) / Fraction((k - 1) * (k - 2), 2)  # the two tags are a given pair without J
    lr_pair = pair_with / pair_without
    post = lr_pair / (2 * lr_pair + k - 2)                          # each of the two tags, from a prior of 1 in k
    print(f"P(F in J | J is validator's tag)   = {float(p_in):.4f}  ({p_in})", file=out)
    print(f"P(F in X | X is not the tag)       = {float(p_out):.4f}  ({p_out})", file=out)
    print(f"likelihood ratio, F in X           = {float(lr_one):.3f}", file=out)
    print(f"likelihood ratio, each of the two tags of F and I = {float(lr_pair):.3f}  ({lr_pair})", file=out)
    print(f"prior (chance)                     = {100 * float(s):.1f} %", file=out)
    print(f"posterior, each of the two tags    = {100 * float(post):.2f} %", file=out)
    return float(lr_one), float(lr_pair), float(post)


if __name__ == "__main__":
    main()
