"""Check all cuts and two label changes with standard Python 3.11 or later."""
from fractions import Fraction as F
from math import prod


def distribution(edges, last, law):
    # An edge is (tail, head, is_undirected). The source is 0.
    cuts = []
    for interior in range(1 << (last - 1)):
        inside = (interior << 1) | 1
        mask = 0
        for k, (a, b, both) in enumerate(edges):
            u, v = (inside >> a) & 1, (inside >> b) & 1
            if u > v or (both and v > u):
                mask |= 1 << k
        cuts.append(mask)
    w = [1]
    for p in law:
        w = [x * (p.denominator - p.numerator) for x in w] + [
            x * p.numerator for x in w
        ]
    total = prod(p.denominator for p in law)
    assert total == sum(w)
    z = [0] * (len(edges) + 1)
    for mask, count in enumerate(w):
        z[min((cut & mask).bit_count() for cut in cuts)] += count
    return [F(x, total) for x in z]


def check(name, edges, last):
    m = len(edges)
    expanded, positions = [], []
    for k, (a, b, both) in enumerate(edges):
        for x, y in ([(a, b), (b, a)] if both else [(a, b)]):
            if x != last and y != 0:
                expanded.append((x, y, False))
                positions.append(k)
    print(name, "edges", m, "directed trials", len(expanded))
    for law in [[F(1, 2)] * m, [F(1 + (3 * i) % 7, 8) for i in range(m)],
                [F((5 * i + 1) % 9, 8) for i in range(m)]]:
        values = distribution(edges, last, law)
        copies = distribution(expanded, last, [law[i] for i in positions])
        assert values == copies[:len(values)] and sum(values) == 1
        q, r = values[:2]
        assert q * (r + m * q)**m >= (m * q)**m
        print("Q", q, "R", r)


def routes(arcs, starts):
    def walk(a, seen):
        if a == 't':
            yield frozenset()
        for b, c in arcs:
            if b == a and c not in seen:
                for rest in walk(c, seen | {c}):
                    yield rest | {(a, c)}
    return [r for a in starts for r in walk(a, {a})]


def state(arcs, first, second):
    a, b = routes(arcs, first), routes(arcs, second)
    return bool(a), bool(b), any(x.isdisjoint(y) for x in a for y in b)


if __name__ == "__main__":
    for size, both in ((3, True), (4, True), (5, False)):
        arcs = [(0, a, True) for a in range(1, size+1)]
        arcs += [(a, 1+a % size, both) for a in range(1, size+1)]
        arcs += [(a, size+1, True) for a in range(1, size+1)]
        check(("ring" if both else "directed cycle") + str(size), arcs, size+1)
    check("triangle with branch", [(0,1,True), (0,2,False), (1,2,True),
          (2,3,True), (3,1,True), (1,4,True), (4,5,True), (3,5,True)], 5)
    base = {"ca", "bt"}
    assert state(base, "ab", "c") == (True, False, False)
    assert state(base | {"ab"}, "a", "c") == (True, True, False)
    base.add("dt")
    assert state(base, "abd", "c") == (True, False, False)
    assert state(base | {"ab"}, "ad", "c") == (True, True, True)
    print("Both label examples verified.")
