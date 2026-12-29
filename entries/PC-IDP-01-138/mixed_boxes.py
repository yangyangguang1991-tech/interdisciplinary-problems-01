"""Bounded exact checks for mixed projected boxes, Python 3.10 or later."""

from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import gcd


def valuation(n, p):
    assert n > 0
    t = 0
    while n % p == 0:
        n //= p
        t += 1
    return t


def boxes(limit):
    groups = defaultdict(list)
    for d in range(1, limit):
        for q in range(2, limit - d + 1):
            for p in range(1, q):
                s = valuation(p, 3)
                if valuation(q, 3) != s or valuation(q-p, 3) != s:
                    continue
                values = (0, p, q, d, p+d, q+d)
                groups[d+q, valuation(d, 2), s].append(
                    (d, tuple(sorted(values)), Counter(values)))
    return groups


def check_projections(limit):
    groups = boxes(limit)
    print("Maximum span", limit)
    print("Boxes", sum(map(len, groups.values())))
    for m in [2, 3]:
        tried = accepted = collisions = exchange = 0
        for group in groups.values():
            for sample in combinations_with_replacement(group, m):
                tried += 1
                mult = Counter()
                for _, _, counts in sample:
                    mult.update(counts)
                if any(count % m for count in mult.values()):
                    continue
                accepted += 1
                assert len({p for _, p, _ in sample}) == 1
                collides = len(mult) < 6
                collisions += int(collides)
                lengths = {d for d, _, _ in sample}
                if len(lengths) > 1:
                    exchange += 1
                    d = min(lengths)
                    assert lengths == {d, 3*d}
                    assert sorted(mult) == [j*d for j in range(6)]
        print("Boxes per sample", m, "tested", tried, "integral averages",
              accepted, "with collisions", collisions, "with exchange", exchange)


def check_line_balance(points, dx, dy, prime):
    # Test cosets of the exact step, including nonprimitive steps.
    remaining = set(points)
    while remaining:
        x0, y0 = next(iter(remaining))
        line = {}
        for x, y in remaining:
            n, rem = divmod(x-x0, dx) if dx else divmod(y-y0, dy)
            if not rem and (x-x0, y-y0) == (n*dx, n*dy):
                line[x,y] = n
        remaining.difference_update(line)
        c = Counter(t % prime for t in line.values())
        assert len(c) == prime and len(set(c.values())) == 1


def check_line_summands(points):
    possible = set()
    x0, y0 = min(points)
    for x, y in points - {(x0,y0)}:
        a, b = x-x0, y-y0
        g = gcd(a,b)
        possible.add((a//g, b//g))
    for a, b in possible:
        lines = defaultdict(list)
        for x,y in points:
            lines[a*y-b*x].append(x if a else y)
        size = gcd(*(len(l) for l in lines.values()))
        if size == 1:
            continue
        assert size in [2, 3]
        shapes = {tuple(sorted(j-min(l) for j in l)) for l in lines.values()
                  if len(l) == size}
        assert len(shapes) > 1


def check_examples():
    count = 0
    for m in [2, 3]:
        for L in range(m, 11*m, m):
            points = {(j, t+L*(j%2)) for j in range(6) for t in range(m-1)}
            points.update((j, m-1+3*L*(j//3)) for j in range(6))
            assert len(points) == 6*m
            assert len({y % L for x,y in points}) == m
            check_line_balance(points, 1, L, 2)
            check_line_balance(points, 1, 0, 3)
            check_line_balance(points, 0, 1, m)
            check_line_summands(points)
            count += 1
    print("Examples verified", count)
    print("All checks are finite.")


if __name__ == "__main__":
    check_projections(36)
    check_examples()
