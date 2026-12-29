"""Exact tests for the partition inequality and its coefficient-four corollary.

The mark is vertex 2, and the roots are 0 and 1. Each state is classified
directly by component labels. Zero activities are implemented by deletion.
"""
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache

@lru_cache(maxsize=None)
def partition(edges):
    c = list(range(4))
    for i, j in edges:
        x, y = c[i], c[j]
        c = [x if a == y else a for a in c]
    i, j, w = c[:3]
    index = 4 if i == j == w else 3 if i == j else 2 if j == w else 1 if i == w else 0
    return len(set(c)), index

def law(graph, q):
    # Unnormalised weights have a common denominator. The scaled convention
    # uses activity q times an integer, so an open set contributes q^(k+|F|).
    edges = tuple(graph)
    weights = [0] * 5
    for m in range(len(edges)+1):
        for e in combinations(edges, m):
            k, idx = partition(e)
            t = q.numerator**(k+m) * q.denominator**(4+len(edges)-k-m)
            for edge in e:
                t *= graph[edge]
            weights[idx] += t
    return weights

def ratios(values, q):
    n, a, b, c, z = values
    s = n+a+b
    t = s+q*(c+z)
    return F(a,s), F(b,s), (a+b+q*z)/t

def test():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    edges = tuple(combinations(range(4),2))
    eligible = balanced = examples = zero = 0
    for activities in product((0,1,7), repeat=6):
        graph = {e:t for e,t in zip(edges,activities) if t}
        rank = len(graph)-4+partition(tuple(graph))[0]
        d = 2*min(3,rank)+1
        full = law(graph,F(1))
        n, a, b, c, z = [F(x,sum(full)) for x in full]
        for x,y,r in ((a,b,c),(b,a,c),(c,b,a)):
            assert n+(n+x)**2 >= n*n/(n+y)+n*n/(n+r)
        sig = n+a+b
        aa, bb, mm = ratios(full,F(1))
        assert mm <= 2*(aa+bb)+min(aa,bb)/sig
        examples += 1
        if d < 4:
            continue
        eligible += 1
        eta = min(F(1,40*d),sig**2/2)
        for scale in (1,2):
            q = 1/(1+eta/scale)
            a,b,m = ratios(law(graph,q),q)
            u = a+b
            assert m <= q**(-d)*(2*u+min(a,b)/sig)
            assert (1-q)*(m*m-u*u) <= 4*q*a*b
            zero += (u == 0)
            balanced += (d*min(a,b) > u)
    print("Independent activity assignments", examples)
    print("Assignments with d at least four", eligible)
    print("Positive transfer parameters", 2*eligible)
    print("Parameters with smaller attachment above u/d", balanced)
    print("Parameters with zero hit probability", zero)

if __name__ == "__main__":
    test()
