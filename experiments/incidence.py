#!/usr/bin/env python3
"""Exact exponent arithmetic for incidence.md (adapted from the Erdős 827 experiment thresholds.py), independent of geometry."""
from fractions import Fraction as Q


def parameters():
    a, b = Q(2, 5), Q(19, 20)
    loss = a-7*(1-b)
    assert loss == Q(1, 20)
    d = (a+4*b-3)/(4*b+loss/3)
    v = 4*d-1
    w = 4-4*d
    assert (d, v) == (Q(72, 229), Q(59, 229))
    assert w+v == 3 and a+w*b-loss*d/3 == 3
    assert Q(4, 3) < w-d == Q(556, 229) < 8
    assert a+(w-d)*b < 3
    assert w-7*d/3 == Q(460, 229)
    assert 1-d/3 == Q(205, 229)
    assert Q(4, 3) < w-7*d/3 and w < 8*(1-d/3)
    assert b/2-loss == Q(17, 40) and b/6-loss == Q(13, 120)
    # Test the whole chain of inequalities on a triangular grid.
    # x=log_n P', y=u log_n 2. Thus 0<=y<=x<=d/3.
    tests = 0
    for i in range(101):
        for j in range(i+1):
            x = i*d/300
            y = j*d/300
            h = x-y
            e = -y/2+(x-d/3)/6
            r = 1-h
            padded = w+e-7*h
            assert 1-d/3 <= r <= 1
            assert w-7*d/3 <= padded <= w
            assert 4*r/3 <= padded and w <= 8*r
            cost = 7*h+a*r+b*padded
            assert cost == 3-Q(17, 40)*y+Q(13, 120)*(x-d/3)
            assert cost <= 3
            tests += 1
    print("position exponent", d, "richness cutoff", v, "motion tests", tests)

    for (s, j), expected in zip([(7, 0), (6, 1), (5, 2)],
                                [Q(4013, 1374), Q(666, 229), Q(3979, 1374)]):
        # Each term n^alpha * w^beta yields n^alpha/(1-beta) / u^1/(1-beta).
        rows = [(1, Q(0)), (Q(2, 3), Q(2, 3)), (Q(6, 11), Q(9, 11)),
                (Q(6*s, 17*s-18), 1-Q(6, 17*s-18))]
        estimates = [(alpha/(1-beta), 1/(1-beta)) for alpha, beta in rows]
        assert estimates == [(1, 1), (2, 3), (3, Q(11, 2)), (s, Q(17*s-18, 6))]
        costs = [max(p+(1+j-z)*u for u in (v, Q(1))) for p, z in estimates]
        assert max(costs) <= 3 and costs[-1] == expected < 3
        print("dimension", s, "multiplicity exponent", j,
              "last term", costs[-1])

    gamma = 2-3*d
    assert gamma == Q(242, 229) and 4+3*d == 6-gamma
    print("radius exponent", gamma, "energy exponent", 6-gamma)

def partitions():
    # log_r w = a. Formulae are affine. Check both endpoints.
    for a in (Q(4, 3), Q(8)):
        t = (8-a)/20
        k = (a-4*t)/8
        assert t >= 0 and k >= 0 and k+3*t == 1
        assert 2+6*k-2*t == a
        assert a+t == Q(2, 5)+a*Q(19, 20)
    # Verify both piecewise affine cost comparisons at all breakpoints.
    # In second labels x = log_q p. Wall and six-set costs.
    for x in (Q(1, 6), Q(2)):
        d = (6*x-1)/11
        assert 0 <= d <= 1
        assert 6*x-10*d == 1+d <= x+Q(5, 6)
        assert 2*d <= 1+d
    # In first labels x = log_T p. Wall and triple costs.
    for x in (Q(0), Q(1, 2), Q(7, 2)):
        d = max(Q(0), (3*x-Q(3, 2))/5)
        assert 0 <= d <= 2
        assert 2*d <= 2+d <= max(Q(2), x+Q(3, 2))
        assert Q(1, 2)+3*x-4*d <= x+Q(3, 2)
    print("both partitions and the balance at all affine breakpoints passed")


if __name__ == "__main__":
    assert __debug__, "Run without -O"
    parameters()
    partitions()
