"""Exact wired-edge identities for the three-terminal comparison."""
from fractions import Fraction as Q
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run without optimization")


def states(n, edges, k):
    """The cluster weight is 1/k. Every unnormalized mass has scale k^n."""
    out = []
    for mask in range(1 << len(edges)):
        labels = list(range(n))
        mass = 1
        for j, (u, v, w) in enumerate(edges):
            if mask >> j & 1:
                a, b = labels[u], labels[v]
                labels = [a if h == b else h for h in labels]
                mass *= w
        d = labels[0] == labels[1]
        m = labels[2] in labels[:2]
        components = len(set(labels)) - int(not d)
        out.append((mask, int(d), int(m), mass * k ** (n - components)))
    return out


def check(n, edges, k):
    data = states(n, edges, k)
    total = sum(w for _, _, _, w in data)

    def mean(test):
        return Q(sum(w for b, d, m, w in data if test(b, d, m)), total)

    d = mean(lambda b, d, m: d)
    m = mean(lambda b, d, m: m)
    assert d < 1
    stats = []
    for j, (u, v, _) in enumerate(edges):
        y = mean(lambda b, d, m: b >> j & 1)
        xd = mean(lambda b, d, m: d and b >> j & 1)
        xm = mean(lambda b, d, m: m and b >> j & 1)
        var = y * (1-y)
        x = (y-xd) / (1-d)
        assert 0 < x < 1 and 0 < y < 1
        cd = xd - y*d
        cm = xm - y*m
        assert (y-x) * (xm/y - (m-xm)/(1-y)) == cd*cm / ((1-d)*var)
        if min(u, v) <= 2:
            assert cm >= 0
        if min(u, v) <= 1:
            assert cd >= 0
        stats.append((y, var, cd, cm))
    stars = 0
    for center in [0, *range(2, n)]:
        star = [j for j, (u, v, _) in enumerate(edges)
                if center in (u, v) or (center == 0 and 1 in (u, v))]
        for i, j in combinations(star, 2):
            both = mean(lambda b, d, m: (b >> i & 1) and (b >> j & 1))
            assert both <= stats[i][0] * stats[j][0]
        for s in [-1, 1]:
            group = [stats[i] for i in star if s*stats[i][2] > 0 and s*stats[i][3] > 0]
            assert sum(a*a/var for _, var, a, _ in group) <= d*(1-d)
            assert sum(a*a/var for _, var, _, a in group) <= m*(1-m)
            assert sum(a*b/var for _, var, a, b in group)**2 <= d*(1-d)*m*(1-m)
        stars += 1
    return 1, len(data), len(edges), stars


totals = [0]*4
for n in [4, 5]:
    all_edges = [(u, v, 1+(7*u+5*v) % 4)
                 for u, v in combinations(range(n), 2) if (u, v) != (0, 1)]
    for mask in range(1 << len(all_edges)):
        chosen = [e for j, e in enumerate(all_edges) if mask >> j & 1]
        for k in [2, 3, 7]:
            for j, count in enumerate(check(n, chosen, k)):
                totals[j] += count
print("Networks with parameters, states, edge tests, star tests")
print(*totals)
