"""Exact checks for the separating-cut and bridge estimates, Python 3.11+."""
from fractions import Fraction as F
from math import prod
from itertools import combinations
from functools import cache
from collections import Counter


def cases(n):
    pairs = list(combinations(range(n), 2))
    codes = range(1 << len(pairs)) if n <= 4 else [
        15, 29, 31, 58, 67, 86, 127, 385, 499, 631, 701, 831, 947, 1023]
    for code in codes:
        g = {e: 1 + (k + code) % 4 for k, e in enumerate(pairs) if code >> k & 1}
        yield g


def subsets(a):
    a = tuple(a)
    for k in range(len(a)+1):
        for x in combinations(a, k):
            yield frozenset(x)


def partitions(a):
    if not a:
        yield ()
        return
    i = min(a)
    for b in subsets(a - {i}):
        for p in partitions(a - b - {i}):
            yield (b | {i},) + p


def components(s, a):
    p = {i: i for i in s}
    for i, j in a:
        r, t = p[i], p[j]
        if r != t:
            p = {u: (r if v == t else v) for u, v in p.items()}
    return p


def check(n, g, q, counts):
    h = 1-q
    v = frozenset(range(n))
    t = {e: F(1, 1+w) for e, w in g.items()}
    i, j = 0, 1

    @cache
    def cross(u, w):
        return prod(r for (a,b), r in t.items()
                    if (a in u and b in w) or (a in w and b in u))

    @cache
    def internal(s):
        return frozenset(e for e in g if s.issuperset(e))

    @cache
    def connected(s):
        return [a for a in subsets(internal(s)) if len(a) >= len(s)-1
                and len(set(components(s, a).values())) == 1]

    @cache
    def c(s):
        return sum(prod(g[e] for e in a) for a in connected(s))

    @cache
    def k(s):
        return prod(t[e] for e in internal(s)) * sum(
            prod(g[e] for e in a) * sum(
                (-h)**(len(set(components(s, b).values()))-1)
                * prod(1+g[e] for e in b) for b in subsets(a))
            for a in connected(s))

    @cache
    def weight(s, r):
        return k(s) * sum(prod(h*c(u)*(1-cross(u, s)) for u in p)
                          for p in partitions(r-s))

    bounds = {}
    for r in subsets(v-{i}):
        r = r | {i}
        assert sum(weight(s | {i}, r) for s in subsets(r-{i})) == c(r)
        counts["normalizations"] += 1
        if j not in r or not c(r):
            continue
        good = sum(weight(s | {i,j}, r) for s in subsets(r-{i,j}))/c(r)
        ell = F(0)
        for u in subsets(r-{i,j}):
            u = u | {j}
            ell += F(c(u)*c(r-u), c(r))*(1-cross(u, r-u))
        bridges = F(0)
        for a in connected(r):
            for e in a:
                p = components(r, a-{e})
                if p[i] != p[j]:
                    bridges += F(prod(g[d] for d in a), c(r))*t[e]
        assert 0 <= 1-good <= h*ell <= h*bridges
        if (i,j) in g:
            assert ell <= F(1, g[i,j])
        bounds[r] = good, ell, bridges
        counts["separating tests"] += 1
    graph = {**g, **{(vtx, n): 1+(vtx*3+n)%4 for vtx in v}}
    prob = Counter()
    for a in subsets(graph):
        p = components(v | {n}, a)
        f = prod(graph[e] for e in a) * q**len(set(p.values()))
        prob["Z"] += f
        if p[i] == p[n]:
            prob["x"] += f
        if p[j] == p[n]:
            prob["y"] += f
        if p[i] == p[j] == p[n]:
            prob["d"] += f
        if p[i] == p[j] != p[n]:
            r = frozenset(x for x in v if p[x] == p[i])
            prob["p"] += f
            for l, b in enumerate(bounds[r]):
                prob[l] += f*b
    if prob["p"]:
        x, y, d, p = (prob[name]/prob["Z"] for name in ("x","y","d","p"))
        rho = (p-h*(d-x*y))/((1-h*x)*p)
        good, ell, br = (prob[l]/prob["p"] for l in range(3))
        assert 1 >= rho >= good >= 1-h*ell >= 1-h*br
        counts["probability tests"] += 1
    counts["laws"] += 1


if __name__ == "__main__":
    totals = Counter()
    for order in (2, 3, 4, 5):
        for graph in cases(order):
            for q in (F(1, 3), F(1, 2), F(9, 10)):
                check(order, graph, q, totals)
    for key, value in sorted(totals.items()):
        print(key, value)
    print("Finite tests only.")
