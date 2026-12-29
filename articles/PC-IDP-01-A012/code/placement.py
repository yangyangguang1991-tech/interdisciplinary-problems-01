"""Exact coefficient census on K5 without edge 01. Run with Python and NumPy."""
from collections import Counter
from itertools import combinations, product
from math import comb

import numpy as np

EDGES = tuple(e for e in combinations(range(5), 2) if e != (0, 1))
N = 3 ** len(EDGES)
MASKS = range(1 << len(EDGES))
CASES = (
    ((0, 2), (0, 3), (191060, 57511, 4104516)),
    ((0, 2), (1, 2), (412084, 0, 0)),
    ((0, 2), (1, 3), (506677, 29545, 1771843)),
    ((0, 2), (2, 3), (242068, 24891, 1358375)),
    ((0, 2), (3, 4), (343859, 38556, 2056289)),
    ((2, 3), (2, 4), (171854, 31614, 2209670)),
)


def components(mask, wire):
    adj = [set() for _ in range(5)]
    if wire:
        adj[0].add(1)
        adj[1].add(0)
    for bit, (u, v) in enumerate(EDGES):
        if (mask >> bit) & 1:
            adj[u].add(v)
            adj[v].add(u)
    labels = [-1] * 5
    for root in range(5):
        if labels[root] >= 0:
            continue
        stack = [root]
        while stack:
            u = stack.pop()
            if labels[u] < 0:
                labels[u] = root
                stack.extend(adj[u])
    return tuple(labels)


def score(labels, s, t):
    def marked(pair):
        a, b = (labels[v] for v in pair)
        return (({a}, [(2, 0)]), ({b}, [(0, 1)]), ({a, b}, [(1, 0), (1, 1)]))

    left, right = marked(s), marked(t)
    poly = Counter()
    for (u, terms), (v, other) in product(left, right):
        if u & v:
            for (a, i), (b, j) in product(terms, other):
                poly[a, b, i + j] += 1
    if left[2][0] == right[2][0] and len(left[2][0]) == 2:
        poly[1, 1, 1] += 1
        poly[1, 1, 2] += 1
    return poly


def edge_code(mask):
    return sum(3**j for j in range(9) if (mask >> j) & 1)


def census(s, t, wired, free, bins):
    cache = {p: score(p, s, t) for p in set(wired + free)}
    totals = [0, 0, 0]
    for a, b in product(range(3), repeat=2):
        result = np.zeros((N, 12), dtype=np.int64)
        for u in range(3):
            key = (a, b, u)
            coeff = {p: poly[key] for p, poly in cache.items()}
            if len(set(coeff.values())) == 1:
                continue
            raw = np.zeros((N, 8), dtype=np.int64)
            # Group the signed differences by ternary edge word and block count.
            w = np.array([coeff[p] for p in wired], dtype=np.int64)
            f = np.array([coeff[p] for p in free], dtype=np.int64)
            np.add.at(raw.ravel(), bins, (w[:, None] - f).ravel())
            for k in range(8):
                d = 11 - k - u - a * (s[0] == 0) - b * (t[0] == 0)
                if d < 0:
                    assert not raw[:, k].any()
                    continue
                for j in range(d + 1):
                    result[:, k + j] += comb(d, j) * raw[:, k]
        if a == b == 0:
            r, v = s[1], t[1]
            if r == v:
                assert not result.any()
            else:
                code = sum(3**j for j, e in enumerate(EDGES)
                           if e[0] in (0, 1) and e[1] in (r, v))
                assert result[code].tolist() == [0, 0, 0, -2, -9, -14, -6, 6, 7, 2, 0, 0]
        totals[0] += int(np.count_nonzero(result > 0))
        totals[1] += int(np.count_nonzero(result < 0))
        totals[2] -= int(result[result < 0].sum())
    return tuple(totals)


def main():
    w = [components(m, True) for m in MASKS]
    f = [components(m, False) for m in MASKS]
    code = [edge_code(m) for m in MASKS]
    indices = np.add.outer(code, code) * 8
    indices += np.add.outer([len(set(p)) - 1 for p in w], [len(set(p)) - 1 for p in f])
    print("s r t v positive negative negative_mass")
    for s, t, expected in CASES:
        counts = census(s, t, w, f, indices.ravel())
        assert counts == expected, (s, t, counts)
        print(*s, *t, *counts)


if __name__ == "__main__":
    main()
