"""Exact checks for Sharp crossing bounds on cactus graphs. Python 3.11+."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import prod

def sample(edges, tests):
    n = max(max(e) for e in edges) + 1
    result = []
    for mask in range(1 << len(edges)):
        part = list(range(n))
        for i, (s, t) in enumerate(edges):
            if mask & (1 << i):
                part = [part[s] if v == part[t] else v for v in part]
        pair = [frozenset((part[a], part[b])) for a, b in tests]
        x, y = [int(len(s) == 1) for s in pair]
        result.append((len(set(part)), x, y, int(not x and pair[0] == pair[1])))
    return result

def coefficients(edges, tests, den):
    n = max(max(e) for e in edges) + 1
    states = sample(edges, tests)
    weights = [(den-1)**k * den**(n-k) for k, x, y, j in states]
    sums = {}
    for i, (_, x, y, j) in enumerate(states):
        for t, (_, u, v, b) in enumerate(states):
            key = i & t, i ^ t
            row = sums.setdefault(key, [0, 0, 0, 0])
            w = weights[i] * weights[t]
            row[0] += w * x * (y-v)
            row[1] += w * b
            row[2] += w * x * b
            row[3] += w * y * b
    for c, p, lx, ly in sums.values():
        assert c >= max(lx, ly)
        assert den * (c + max(lx, ly)) <= (3*den-1) * p
        assert 2*den*c <= (5*den-1)*p
    assert len(sums) == 3**len(edges)
    return len(sums), sums[(0, (1 << len(edges))-1)]

def value(t, den):
    q = Fraction(den-1, den)
    parameters = [Fraction(1,t), Fraction(t), Fraction(1,t), Fraction(1,t**5)]
    v = [q / a for a in parameters]
    total = both = sx = sy = cross = 0
    for mask, (k, x, y, j) in enumerate(sample(square, ((0,2),(1,3)))):
        w = q**k * prod(z for i,z in enumerate(v) if mask >> i & 1)
        total += w
        sx += w*x
        sy += w*y
        both += w*x*y
        cross += w*j
    return (total*both-sx*sy)/(total*cross)

triangle = [(0,1),(1,2),(2,0)]
square = [(0,1),(1,2),(2,3),(3,0)]
examples = [
    (triangle, 3), (square, 4),
    (triangle + [(2,3),(3,4),(4,2)], 5),
    (square + [(3,4),(0,5)], 6),
    (square + [(1,4),(4,2)], 4),
    (square + [(0,1),(1,1)], 4),
    ([(0,1),(2,3),(2,4)], 5)
]

if __name__ == '__main__':
    assert __debug__
    cases = count = 0
    for den in [2, 3, 17]:
        q = Fraction(den-1,den)
        for edges, k in examples:
            for tests in combinations_with_replacement(combinations(range(k),2),2):
                n, row = coefficients(edges, tests, den)
                cases += 1
                count += n
                if edges == triangle and tests == ((0,1),(0,2)):
                    assert row == [den**6*q**3*x for x in [1+q,1,1,1]]
                if edges == square:
                    if tests == ((0,1),(2,3)):
                        assert row == [den**8*q**4*x for x in [1+q,1,1,1]]
                    if tests == ((0,2),(1,3)):
                        assert row == [den**8*q**4*x for x in [4+q,2,0,0]]
                        assert (den*row[1] < row[0]) == (den == 2)
        seq = [value(t,den) for t in (10,100,1000,10000)]
        assert seq == sorted(seq) and 0 < 1+q-seq[-1] < Fraction(1,1000)
    print("Graph, test and parameter cases", cases)
    print("Coefficient vectors", count)
    print("Sharpness evaluations", 12)
