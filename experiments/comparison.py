#!/usr/bin/env python3
"""Exact finite controls for comparison.md and incidence.md, adapted from the Erdős 827 cutting.py. No proof of the comparison theorem."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def zeros():
    # Sign witnesses alone certify the required numbers of distinct zeros.
    # h has six prescribed zeros. q=1+x^4 is strictly positive.
    counts = [0]*7
    for roots in [(-4, -2, -1, 0, 1, 5)]:
        for orders in product(range(1, 4), repeat=6):
            for orientation in [-1, 1]:
                def h(x):
                    value = orientation
                    for a, m in zip(roots, orders):
                        value *= (x-a)**m
                    return value

                def change(x, sign):
                    return h(x) + Q(sign, 10**15)*(1+x**4)

                found = [0, 0]
                for a, m in zip(roots, orders):
                    left, right = Q(a)-Q(1, 4), Q(a)+Q(1, 4)
                    assert (h(left)*h(right) < 0) == bool(m % 2)
                    local = []
                    for i, sign in enumerate([-1, 1]):
                        l, c, r = (change(x, sign) for x in (left, Q(a), right))
                        assert l*h(left) > 0 and r*h(right) > 0 and c != 0
                        k = int(l*c < 0) + int(c*r < 0)
                        local.append(k)
                        found[i] += k
                    assert sorted(local) == ([1, 1] if m % 2 else [0, 2])
                assert sum(found) == 12 and max(found) >= 6
                counts[sum(m % 2 for m in orders)] += 1
    print("IVT witnesses by number of odd orders", counts, "total", sum(counts))


def alternation():
    # In the equality case of §5, five powers alternate in sign.
    # Test each placement of two forcing powers.
    checked = 0
    for powers in combinations(range(-7, 8), 5):
        for i, j in combinations(range(5), 2):
            roots = [p for k, p in enumerate(powers) if k not in (i, j)]
            def e(x):
                return prod(x-r for r in roots)
            assert (-1)**(i+j)*e(powers[i])*e(powers[j]) < 0
            checked += 1
    print("alternating coefficient tests", checked)


def barrier():
    # Distinct scales, dominant order two. Write a=1/(x-l), b=1/(u-x).
    # w=(a-b)/4 gives -w'-w² >= 3 max(a,b)²/16.
    for i, j in product(range(1, 150), repeat=2):
        a, b = Q(1, i), Q(1, j)
        w = (a-b)/4
        assert (a*a+b*b)/4 - w*w >= 3*max(a,b)**2/16
    print("differential inequality tests", 149**2)


if __name__ == "__main__":
    assert __debug__, "Run without -O"
    zeros()
    alternation()
    barrier()
