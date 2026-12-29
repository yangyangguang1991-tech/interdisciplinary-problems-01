"""Exact expansion of the three identities in Section 6 of Seven-arcs."""
from itertools import combinations
from math import prod


class Poly(dict):
    def __add__(self, other):
        out = Poly(self)
        if not other:
            return out
        for key, value in other.items():
            out[key] = out.get(key, 0) + value
        return out
    __radd__ = __add__

    def __mul__(self, other):
        if type(other) == int:
            return Poly({k: v*other for k, v in self.items()})
        out = Poly()
        for a, va in self.items():
            for b, vb in other.items():
                key = tuple(i+j for i, j in zip(a, b))
                out[key] = out.get(key, 0) + va*vb
        return out
    __rmul__ = __mul__


def elementary(terms, degree):
    return sum(prod(selection) for selection in combinations(terms, degree))


def expand():
    t = [Poly({tuple(int(i == k) for k in range(4)): 1}) for i in range(4)]
    odds = [sum(t[i:]) for i in range(4)]
    b, e2, e3, e4 = [elementary(odds, k) for k in range(1, 5)]
    twice = [x*((j+1)*x + sum(2*(k+1)*t[k] for k in range(j))) for j, x in enumerate(t)]
    c = [sum(twice[i:]) for i in range(1, 4)]
    assert not any((sum(c)+(-2)*e2).values())
    print("Allocation sum verified")
    for poly, expected in [(elementary(c, 2)+(-3)*b*e3, (21, 89, 1)),
                           (prod(c)+(-4)*b*b*e4, (44, 2000, 4))]:
        nonzero = [v for v in poly.values() if v]
        stats = len(nonzero), sum(nonzero), min(nonzero)
        assert stats == expected, stats
        print("Support, sum, minimum:", *stats)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    expand()
