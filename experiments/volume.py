"""Reproducible numerical checks for §§2–4. These estimates are not proofs."""
from math import exp, expm1, lgamma, log, log1p, pi, sqrt
from random import Random

M = 3*sqrt(3)/2
b = log(M)
C = M*sqrt(pi)*b**0.75/18


def draw_weight(d, rng):
    # Generate independent Gaussian columns using the length of the first,
    # then the parallel component and perpendicular length of the second.
    a = rng.gammavariate(d/2, 2)
    g = rng.gauss(0, 1)
    c = rng.gammavariate((d-1)/2, 2) + g*g
    t = sqrt(a)*g
    assert a*c > t*t
    # Squared lengths of the sides for the three vectors at angles
    # 0, 120 and 240 degrees, normalized to unit Frobenius norm.
    p, q, r = sorted(x/(a+c) for x in
                     (2*a, (a+3*c)/2 - sqrt(3)*t, (a+3*c)/2 + sqrt(3)*t))
    if r >= p+q:
        radius2 = r/4
    else:
        radius2 = p*q*r / (2*(p*q + q*r + r*p) - p*p - q*q - r*r)
    assert 3*radius2 >= 1-1e-12
    return exp(-d*log(3*radius2))


def parameters(d):
    # Set log n continuously to test the algebra at each optimum.
    L = b*(d-1)**2/4
    kappa = d - 2 + 2/(d+1)
    x = (L+log(2/d)+log1p(d**(-0.25)))/kappa  # log X
    t = (x - 2*log(d))/(d+1)                  # log(t/w)
    assert abs((d+1)*t-x+2*log(d)) < 1e-9
    assert abs(2*d/kappa-2-4/(d-1)) < 1e-12
    log_fraction = log(d/2) + 2*(t-x)
    if 2*(t-x) > -60:
        log_fraction = log(-expm1((d/2)*log1p(-exp(2*(t-x)))))
    survivors = exp(log1p(-1/sqrt(d)) + d*x-L + log_fraction)
    # Include the 2/3 limiting ratio only, ignoring o(1) terms in §2.
    estimate = (2*d*x + 1.5*d*log(3) + 2*lgamma(1+d/2)
                - lgamma(1+d) - log(18))
    normalized = exp(estimate - 2*L - 4*sqrt(b*L) + 0.75*log(L))
    return survivors, normalized

if __name__ == "__main__":
    assert __debug__, "Run without -O"
    rng = Random(831)
    print(f"exponent coefficient {4*sqrt(b):.12f}, leading bound {C:.12f}")
    print("d     volume ratio    estimated standard error")
    for d in (4, 16, 64, 256, 1024):
        size = 40_000
        values = [draw_weight(d, rng) for _ in range(size)]
        mean = sum(values)/size
        error = sqrt(sum((w-mean)**2 for w in values)/(size*(size-1)))
        print(f"{d:4d}  {mean:.6f}        {error:.6f}")
    print("d      lower volume/n     normalized bound, 2/3 volume approximation")
    for d in (32, 128, 512, 2048, 8192):
        s, c = parameters(d)
        print(f"{d:5d}  {s:.6f}           {c:.6f}")
