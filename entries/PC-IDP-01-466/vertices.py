"""Check unit flow laws by enumerating cut masks. Standard library only."""

from collections import Counter
from fractions import Fraction
from math import prod


def distribution(n, edges, split):
    arcs = []
    for a, b, und, num, den in edges:
        if split and und:
            arcs.extend(((a, b, False, num, den), (b, a, False, num, den)))
        else:
            arcs.append((a, b, und, num, den))
    cuts = set()
    for interior in range(1 << n):
        side = 1 | (interior << 1)
        mask = 0
        for j, (a, b, und, _, _) in enumerate(arcs):
            left, right = (side >> a) & 1, (side >> b) & 1
            if (left and not right) or (und and right and not left):
                mask |= 1 << j
        cuts.add(mask)
    cuts = [C for C in cuts if not any(B != C and B & C == B for B in cuts)]
    total = prod(e[-1] for e in arcs)
    hist = Counter()
    for mask in range(1 << len(arcs)):
        wt = prod(num if mask >> i & 1 else den-num
                  for i, (_, _, _, num, den) in enumerate(arcs))
        hist[min((C & mask).bit_count() for C in cuts)] += wt
    assert sum(hist.values()) == total
    return {k: Fraction(v, total) for k, v in hist.items() if v}


def check(name, n, directed, undirected, biased=False):
    arcs = [(a, b, False) for a, b in directed] + [(a, b, True) for a, b in undirected]
    edges = [(a, b, typ, 1+(j % 3) if biased else 1, 5 if biased else 2)
             for j, (a, b, typ) in enumerate(arcs)]
    hist = distribution(n, edges, False)
    if undirected:
        assert hist == distribution(n, edges, True)
    m = len(edges)
    q, r = hist[0], hist.get(1, 0)
    assert q*(r+m*q)**m >= (m*q)**m
    print(name, 'm', m, 'K=0 upwards', *(str(hist.get(j, 0)) for j in range(max(hist)+1)))


if __name__ == '__main__':
    tournament = [(a+1, (a+k) % 5+1) for a in range(5) for k in (1, 2)]
    check('Tournament', 5, tournament + [(0, 1), (0, 3), (2, 6), (4, 6)], [], True)
    check('Parallel', 5, [(0, 1), (0, 4), (1, 2), (1, 2), (4, 5),
                          (3, 6), (5, 6), (5, 6)],
          [(1, 3), (2, 3), (2, 4), (1, 5), (3, 4)], True)
    check('Dense', 5, [(0, 1), (0, 2), (3, 6), (5, 6), (1, 4), (1, 5),
                       (2, 4), (3, 5), (2, 5)],
          [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)])
    check('Downstream', 7, [(0, 1), (0, 3), (1, 2), (2, 3), (3, 1),
                            (3, 4), (4, 5), (5, 2), (5, 6), (4, 7),
                            (6, 8), (7, 8)], [(1, 5), (6, 7)])
    check('Equality', 1, [(0, 2)]*6, [])
