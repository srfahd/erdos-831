"""Finite checks for radii.md, using integer and rational arithmetic only."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb
from random import Random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def norm2(x):
    return dot(x, x)


def diff(x, y):
    return tuple(a - b for a, b in zip(x, y))


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def orbit(points):
    pairs = set()
    for x, y, z in permutations(points):
        pairs.add((diff(y, x), diff(z, x)))
        pairs.add((diff(x, y), diff(x, z)))
    assert len(pairs) == 12
    return min(pairs)


def check(name, points):
    # All projected coordinates and the entire list of source points are
    # determined by the formulas below. No numerical tolerances or fitting.
    rng = Random(831)
    rows = [tuple(rng.randrange(-10**10, 10**10) for _ in points[0])
            for _ in range(2)]
    image = [tuple(dot(row, p) for row in rows) for p in points]
    assert len(set(image)) == len(points)
    by_orbit, by_radius = {}, {}
    for i, j, k in combinations(range(len(points)), 3):
        triangle = (points[i], points[j], points[k])
        a, b, c = (image[t] for t in (i, j, k))
        u, v = diff(b, a), diff(c, a)
        det = cross(u, v)
        assert det  # Noncollinearity
        radius2 = Fraction(norm2(u) * norm2(v) * norm2(diff(u, v)), 4 * det**2)
        key = orbit(triangle)
        assert by_orbit.setdefault(key, radius2) == radius2
        assert by_radius.setdefault(radius2, key) == key
        for d in image[k+1:]:
            w = diff(d, a)
            assert norm2(u)*cross(v, w) - norm2(v)*cross(u, w) + norm2(w)*det
    n = len(points)
    print(f"{name}: n={n}, triples={comb(n, 3)}, quadruples={comb(n, 4)}, "
          f"signed classes = distinct radii = {len(by_radius)}")
    assert len(by_radius) < comb(n, 3)
    return n, len(by_radius)


def shell():
    a = (1, 2, 3, 4)
    vectors = [v for v in product(range(-1, 2), repeat=4)
               if 0 < norm2(v) <= 2 and dot(v, a) % 7 == 0]
    points = [p for p in product(range(-4, 5), repeat=4)
              if 20 <= norm2(p) <= 22 and dot(p, a) % 7 == 1]
    result = [p for p in points if all(abs(dot(p, v)) > 2 for v in vectors)]
    print(f"shell: {len(points)} before local deletions, {len(result)} after")
    assert 0 < len(result) < len(points)
    for p in result:
        assert all(dot(p, diff(q, p)) < 0 for q in result if p != q)
    return result


def four_coordinates():
    # At A=64 the box in the explicit argument has 3^4 points.
    rng = Random(831)
    box = list(product(range(3), repeat=4))
    count = 0
    for _ in range(500):
        u, v = [tuple(rng.randint(-64, 64) for _ in range(4)) for _ in range(2)]
        if len({(dot(x, u), dot(x, v)) for x in box}) != len(box):
            continue
        count += 1
        lifted = {(2*dot(x, u) + norm2(u), 2*dot(x, v) + norm2(v))
                  for x in box}
        assert len(lifted) == len(box)
    print(f"injective four-coordinate pairs in the sample: {count}/500")


if __name__ == "__main__":
    assert __debug__, "Run without -O"
    check("shell", shell())
    ball = [x + (norm2(x),) for x in product(range(-2, 3), repeat=3) if norm2(x) <= 4]
    check("paraboloid", ball)
    check("trimmed paraboloid", ball[1:-1])
    four_coordinates()
