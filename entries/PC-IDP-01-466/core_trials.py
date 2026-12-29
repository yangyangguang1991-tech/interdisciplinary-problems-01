"""Finite checks for the core reduction in the first binomial flow comparison.
Python 3.11 or later. No external data or dependencies are required.
"""

from itertools import product
from math import comb


def weighted_laws(n):
    """Binomial masses with integer weights, plus the total weight."""
    for i in range(1, 8):
        yield tuple(comb(n, j) * i ** j * (8-i) ** (n-j)
                    for j in range(n+1)), 8**n


def capacities():
    pairs = gains = 0
    for n in range(1, 10):
        for k in range(1, n+1):
            for (x, sx), (y, sy) in product(weighted_laws(n), weighted_laws(k)):
                mass = [0] * (k+1)
                for i, a in enumerate(x):
                    for j, b in enumerate(y):
                        mass[min(i, j)] += a*b
                total = sx*sy
                assert sum(mass) == total
                z, r = mass[:2]
                assert z * (n*z+r)**n >= total * (n*z)**n
                pairs += 1
                for j in range(11):
                    # Exponentiate the terminal gain at alpha = j/10.
                    lhs = (10*z+j*(total-z)) * (10*n*z+r*(10-j))**n
                    rhs = 10*total * (10*n*z)**n
                    assert lhs >= rhs
                    gains += 1
    print("Pairs of independent binomial capacities", pairs)
    print("Terminal gain comparisons", gains)


# Active starts {0,1}, {2,3}. Inactive vertices 4,5. Sink 6.
# Give every allowable internal transition one arc. Different directed
# traversals of the same pair are separate arcs. The four directed arcs
# between partners and both arcs between 4 and 5 are always available.
# Two separately identified terminal arcs may leave each inactive vertex.
ARCS = ([(x, b) for x in range(4) for b in (4, 5)] +
        [(b, x) for x in range(4) for b in (4, 5)] +
        [(x, x ^ 1) for x in range(4)] + [(4, 5), (5, 4)] +
        [(4, 6), (4, 6), (5, 6), (5, 6)])


def paths(start):
    def visit(vertices, arcs):
        if vertices[-1] == 6:
            yield vertices, arcs
            return
        for i, (u, v) in enumerate(ARCS):
            if u == vertices[-1] and v not in vertices:
                yield from visit(vertices + (v,), arcs | (1 << i))
    return list(visit((start,), 0))


def path_masks():
    # For each exit compute all directed supports that realize a conflict
    # with a companion path avoiding the entire foreign prefix.
    sets = [paths(x) for x in range(4)]
    witnesses = {}
    for j, (x, b) in enumerate(ARCS[:8]):
        pairs = set()
        for other in range(4):
            if other // 2 == x // 2:
                continue
            for v, mask in sets[other]:
                if not (mask >> j) & 1:
                    continue
                prefix = set(v[:v.index(x)+1])
                for own in (x, x ^ 1):
                    for w, second in sets[own]:
                        if second & mask or not prefix.isdisjoint(w):
                            continue
                        pairs.add((mask | second) & ~(((1 << 6)-1) << 16))
        witnesses[j] = pairs
    return witnesses


def six_vertices():
    witnesses = path_masks()
    tests = blocked = 0
    for exits in range(256):
        if not all(exits & (3 << (2*x)) for x in range(4)):
            continue
        for incoming in range(256):
            for c, d in product(range(3), repeat=2):
                available = exits | (incoming << 8)
                available |= ((1 << c)-1) << 22
                available |= ((1 << d)-1) << 24
                tests += 1
                bad = True
                for j, (x, b) in enumerate(ARCS[:8]):
                    if not exits & (1 << j):
                        continue
                    realized = any(s & available == s for s in witnesses[j])
                    # The characterization uses distinct tails, so adding
                    # parallel copies does not supply a missing witness.
                    k = b - 4
                    expected = ((c, d)[k] == 2
                                and incoming & (1 << (j ^ 1)) != 0
                                and exits & (1 << (j ^ 2)) != 0
                                and any(exits & (1 << (2*u+(1-k)))
                                        for u in range(4) if u//2 != x//2))
                    assert realized == expected
                    bad = bad and realized
                if bad:
                    blocked += 1
                    assert c == d == 2 and exits | incoming == 255
                    assert any(all(
                        exits & (1 << (2*x + ((x//2) ^ side)))
                        and incoming & (1 << (2*x + 1 - ((x//2) ^ side)))
                        for x in range(4)) for side in range(2))
    print("Six-vertex residual patterns", tests)
    print("Patterns blocking every private trial", blocked)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    capacities()
    six_vertices()
