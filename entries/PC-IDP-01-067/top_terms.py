"""Leading terms via raw paths and via the mark-sensitive polynomial.

Run with Python 3.10+ from the directory containing flags.py.
"""
from fractions import Fraction
from functools import cache
from math import factorial, prod

from flags import graph, polynomial


def prime_factors(p):
    factors = {}
    q = 3
    while p > 1:
        while p % q == 0:
            factors[q] = factors.get(q, 0) + 1
            p //= q
        q += 2
    return factors


@cache
def maximal_paths(s, p):
    roots, edges = graph(s, p)

    def select(options):
        height = max((h for h, n in options if n), default=-1)
        return height, sum(n for h, n in options if h == height)

    @cache
    def descend(v):
        options = [(0, 1)] if v[0] == 1 else []
        loops = 0
        for _, w in edges[v]:
            if v == w:
                loops += 1
            else:
                options.append(descend(w))
        h, n = select(options)
        return (h + loops, n) if n else (-1, 0)

    answer = select([descend(v) for v in roots])
    descend.cache_clear()
    edges.clear()
    return answer


def factorization(s, p):
    factors = prime_factors(p)
    n = sum(factors.values())
    aq = {q: maximal_paths(0, q)[1] for q in factors}
    a = prod((Fraction(aq[q]**m, factorial(m))
              for q, m in factors.items()), start=Fraction(1))
    if s == 0:
        return n - 1, a
    if s == 1:
        b = sum(m * Fraction(maximal_paths(1, q)[1], aq[q])
                for q, m in factors.items())
        return n - 1, a * b
    return n, a * maximal_paths(s, 1)[1]


def check(s, p):
    height, count = maximal_paths(s, p)
    if not s and p == 1:
        assert (height, count) == (1, 1)
        print('0 1 1 1 -1 1')
        return
    coefficients = polynomial(s, p)[0]
    if s == p == 1:
        assert not coefficients and height < 2
        print(s, p, height, count, 'zero', 0)
        return
    d, leading = factorization(s, p)
    assert d == len(coefficients) - 1 == height - 2
    assert leading == coefficients[-1] == Fraction(count, factorial(height - 1))
    print(s, p, height, count, d, leading, flush=True)


if __name__ == '__main__':
    print('s p loops paths exponent coefficient')
    for s, values in enumerate(((1, 3, 5, 7, 9, 11, 15, 21, 25),
                                (1, 3, 5, 7, 9, 11, 15, 21, 25),
                                (1, 3, 5, 9, 15), (1, 3, 5))):
        for p in values:
            check(s, p)
    print('PASS')
