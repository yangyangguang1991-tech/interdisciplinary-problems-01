"""Small exact tests for conditioning, the partition derivative and a cavity."""
from fractions import Fraction as F
from itertools import combinations
from math import prod


def parts(n, edges):
    a = list(range(n))
    for i, j in edges:
        x, y = a[i], a[j]
        a = [x if z == y else z for z in a]
    return sorted(sum(1 << i for i in range(n) if a[i] == k) for k in set(a))


def cases(n, edges):
    for m in range(1 << len(edges)):
        e = [b for i, b in enumerate(edges) if m >> i & 1]
        yield m, e, parts(n, e)


def coloring(n, edges, red, q):
    w = F(2, 5)
    got, want = {}, {}
    allbits = (1 << n) - 1
    inside = lambda e, s: [b for b in e if all(s >> i & 1 for i in b)]
    for _, e, cc in cases(n, edges):
        if any((c & red) not in (0, c) for c in cc):
            continue
        mass = w ** len(e) * prod(q if c & red else 1-q for c in cc)
        k = tuple(inside(e, red))
        got[k] = got.get(k, 0) + mass
    for _, e, cc in cases(n, inside(edges, red)):
        want[tuple(e)] = w ** len(e) * q ** sum(bool(c & red) for c in cc)
    blue = red ^ allbits
    factor = sum(w ** len(e) * (1-q) ** sum(bool(c & blue) for c in cc)
                 for _, e, cc in cases(n, inside(edges, blue)))
    assert got == {k: v * factor for k, v in want.items()}
    return len(got)


def checks(n, e, q):
    weights = {b: F(i+2, 13+i) for i, b in enumerate(e)}
    z = z0 = zt = 0
    opened = [F(0)] * len(e)
    derivative = opened[:]
    for mask, a, cc in cases(n, e):
        mass = q ** len(cc) * prod(weights[b] for b in a)
        z += mass
        # Tilt by the count of singleton components on even vertices.
        f = sum(c.bit_count() == 1 and c.bit_length() % 2 for c in cc)
        tilted = mass * F(7, 4) ** f
        zt += tilted
        for j, (u, v) in enumerate(e):
            if mask >> j & 1:
                opened[j] += tilted
                continue
            cost = sum(i % 2 == 0 and 1 << i in cc for i in (u, v))
            merge = int(not any(c >> u & c >> v & 1 for c in cc))
            derivative[j] += tilted * F(4, 7) ** cost / q ** merge
        if 1 in cc:
            d = F(1)
            for c in cc:
                if c == 1:
                    continue
                r = prod(1 + weights.get((0, v), 0)
                         for v in range(1, n) if c >> v & 1)
                d *= 1 + (r-1)/q
            z0 += d * mass
    assert z == z0
    for j, b in enumerate(e):
        r = derivative[j] / (zt - opened[j])
        assert opened[j]/(weights[b]*zt) == r/(1+weights[b]*r)
    return len(e)


count = diff = trials = 0
for q in (F(1, 4), F(3, 5), F(9, 10)):
    for n, e, red in [(5, list(combinations(range(5), 2)), 15),
                      (6, [(i, j) for i in range(3) for j in range(3, 6)], 27)]:
        count += coloring(n, e, red, q)
        diff += checks(n, e, q)
        trials += 1
assert (count, diff, trials) == (240, 57, 6)
print("red subgraphs", count, "derivative checks", diff, "cavity checks", trials)
