"""Spin sums on all 1,024 simple labelled graphs with five vertices."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import prod
from collections import Counter

V = tuple(range(5))
E = list(combinations(V, 2))
pairs = list(product(V, repeat=2))
spins = list(product((-1, 1), repeat=5))

def table(edges, t, missing):
    active = [e for e in edges if missing not in e]
    # The spin of an isolated removed site supplies a common factor two.
    w = [prod(t.denominator + t.numerator*s[i]*s[j] for i,j in active) for s in spins]
    z = sum(w)
    return {(i,j): F(sum(a*s[i]*s[j] for a,s in zip(w,spins)),z) for i,j in pairs}

def check(t):
    paths = Counter()
    totals = 0
    for mask in range(1 << len(E)):
        edges = [e for bit,e in enumerate(E) if mask >> bit & 1]
        degree = max(sum(i in e for e in edges) for i in V)
        h = ((1+t)/(1-t))**degree
        ell = (h-1)/(h+1)
        G = table(edges,t,-1)
        H = [table(edges,t,k) for k in V]
        fields = [sum(G[i,j] for j in V) for i in V]
        for a,b in E:
            totals += 1
            g = G[a,b]
            assert 0 <= g <= ell < 1
            gaps = {k:g-H[k][a,b] for k in V if k not in (a,b)}
            assert min(gaps.values()) >= 0
            loss = (1-ell**2)*sum(d*d for d in gaps.values())/(1-g*g)
            bound = (2*g*fields[a]*fields[b]/(1+g)
                     - g*g*(fields[a]-fields[b])**2/(1-g*g))
            assert 0 <= loss <= bound
            for n in range(2,5):
                for interior in permutations(gaps,n-1):
                    path = (a,) + interior + (b,)
                    if not all(tuple(sorted(e)) in edges for e in zip(path,path[1:])):
                        continue
                    paths[n] += 1
                    # sinh(K) cosh(K) = tanh(K)/(1-tanh(K)^2).
                    factor = t/(1-t*t)
                    floor = t*t*factor**(n-2)*(1-ell**2)**n/(1+t*t*ell)
                    assert floor > 0 and all(gaps[k] >= floor for k in interior)
    print("tanh K", t, "vertex pairs", totals, "simple paths of lengths 2, 3, 4",
          [paths[i] for i in (2,3,4)])
    assert [paths[i] for i in (2,3,4)] == [7680,7680,3840]

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for t in (F(1,5), F(2,3), F(9,10)):
        check(t)
