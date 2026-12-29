"""Exact checks of the two resistance comparisons."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from collections import Counter, defaultdict

if not __debug__:
    raise SystemExit("Enable assertions.")


def det(a):
    value = Q(1)
    for k, row in enumerate(a):
        assert row[k] > 0
        value *= row[k]
        for b in a[k+1:]:
            r = b[k] / row[k]
            for j in range(k, len(a)):
                b[j] -= r * row[j]
    return value


def resistance(n, edges, w, i, j):
    m = [[Q(0) for _ in range(n)] for _ in range(n)]
    for (r, s), v in zip(edges, w, strict=True):
        m[r][r] += v
        m[s][s] += v
        m[r][s] -= v
        m[s][r] -= v

    def minor(removed):
        rows = [k for k in range(n) if k not in removed]
        return det([[m[r][s] for s in rows] for r in rows])
    return minor({i, j}) / minor({j})


def run(n, edges, v, totals):
    c = Q(0)
    parts = defaultdict(Q)
    for mask in range(1 << len(edges)):
        sub = [k for k in range(len(edges)) if mask >> k & 1]
        lab = list(range(n))
        for k in sub:
            x, y = edges[k]
            lab = [lab[x] if r == lab[y] else r for r in lab]
        if len(set(lab)) > 2:
            continue
        mass = prod((v[k] for k in sub), start=Q(1))
        if len(set(lab)) == 1:
            c += mass
        else:
            parts[tuple(k == lab[0] for k in lab)] += mass
    if not c:
        return
    totals['connected inputs'] += 1
    for i, j in combinations(range(n), 2):
        d = l = Q(0)
        w = [None] * len(edges)
        for side, mass in parts.items():
            if side[i] == side[j]:
                continue
            d += mass
            cut = [k for k, (a, b) in enumerate(edges) if side[a] != side[b]]
            beta = 1 - prod(1/(1+v[k]) for k in cut)
            l += beta * mass
            for k in cut:
                bound = v[k] * prod(1+v[b]/n for b in cut if b != k)/beta
                w[k] = bound if w[k] is None else min(w[k], bound)
        w = [v[k] if a is None else a for k, a in enumerate(w)]
        rv, rw = (resistance(n, edges, weights, i, j) for weights in (v, w))
        assert 0 < l/c <= d/c <= rv
        assert l/c <= rw <= rv
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def paths(u, used):
            if u == j:
                return 1
            return sum(paths(x, used | {x}) for x in adj[u] if x not in used)
        unique = paths(i, {i}) == 1
        assert (d/c == rv) == unique
        if unique:
            assert l/c == rw
        totals['site pairs'] += 1
        totals['unique paths'] += int(unique)
        totals['strict ratio bounds'] += int(d/c < rv)
        totals['improved over D/C'] += int(rw < d/c)


def main():
    t = Counter()
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            edges = [e for k, e in enumerate(pairs) if mask >> k & 1]
            if len(edges) < n - 1:
                continue
            v = [Q(1 + (s+2*r+mask) % 7, 1 + (r+3*s) % 5) for r, s in edges]
            run(n, edges, v, t)
    assert t['connected inputs'] == 1+4+38+728
    for n in range(2, 7):
        edges = [(k, k+1) for k in range(n-1)] + [(0, 1), (0, n-1)]
        for seed in range(6):
            v = [Q(1+(k+seed) % 5, 1+(2*k+seed) % 3) for k in range(len(edges))]
            run(n, edges, v, t)
    for label in sorted(t):
        print(label, t[label])
    print("All exact comparisons passed.")


if __name__ == "__main__":
    main()
