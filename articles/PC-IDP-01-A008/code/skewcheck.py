"""Rational checks for the moment and rectangle identities in entry 162."""
from fractions import Fraction as Q
from itertools import product, combinations


def centered(values):
    mean = sum(values) / Q(len(values))
    return tuple(x - mean for x in values)


def checks():
    slopes = (Q(-2), Q(-1), Q(1, 4), Q(1, 2), Q(2, 3), Q(2), Q(5, 2))
    points = tuple(map(Q, range(-3, 4)))
    count = 0
    for (a, b), c, lam in product(combinations(points, 2), points, slopes):
        if c in (a, b):
            continue
        s = []
        for z in (a, b):
            gap = lam * (z - c)
            s += [gap / 2, -gap / 2]
        t = centered([x-y for x, y in zip((a, c, b, c), s)])
        value = sum(x**3 for x in t)
        assert value == Q(3, 8)*(1-lam)**2*(a-b)**2*(a+b-2*c)
        assert (value == 0) == (a + b == 2*c)
        count += 1
    print("Centered cube identity", count)
    count = 0
    for lam, eta, u, v in product(slopes, slopes, range(1, 6), range(1, 6)):
        if lam == eta:
            continue
        for x, y in ((lam, eta), (1-lam, 1-eta)):
            a, b, c, d = sorted((p*x*u+q*y*v)/2 for p, q in product((-1, 1), repeat=2))
            assert ((d-a)**2 - (c-b)**2) / (4*abs(x*y)) == u*v
            count += 1
    print("Rectangle projections", count)
    count = 0
    for lhs in (0, 1, 2):
        for rhs in (0, 1, 2):
            cells = {(i, j) for i, j in product(range(3), repeat=2) if i != lhs and j != rhs}
            excluded = (lhs+rhs) % 3
            assert sorted(sum((i+j) % 3 == t for i, j in cells) for t in range(3)) == [1, 1, 2]
            assert sum((i+j) % 3 == excluded for i, j in cells) == 2
            count += 1
    print("Crossing row and column translations", count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization.")
    checks()
