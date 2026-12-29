"""Exact constructions on the six-by-six support. Python 3.11+."""
from collections import Counter
from itertools import product
from math import lcm


def valuation(x, p):
    v = 0
    assert x > 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def conditions(a,b,c):
    return (valuation(c,2) >= max(valuation(a,2),valuation(b,2)) and
            valuation(c,3) <= max(valuation(a,3),valuation(b,3)))


def construct(a,b,c):
    assert conditions(a,b,c)
    h = lcm(a,b,c)
    if valuation(a,3) < valuation(b,3):
        return {(y,x) for x,y in construct(b,a,c)}
    if valuation(a,3) == valuation(b,3):
        A = (0,3,1,-2,-4,-7)
        B = (0,-3,1,4,-10,-7)
        return {(h*A[i],h*B[2*j+((i^(10>>(3*(i//2)+j)))&1)])
                for i in range(6) for j in range(3)}
    return {(h*(u*k+v*e),b*j-h*v*e)
            for j,(u,v) in enumerate(((2,1),(2,1),(1,3)))
            for k in range(3) for e in range(2)}


def check(a,b,c,S):
    assert len(S)==18
    X = {x for x,y in S}
    Y = {y for x,y in S}
    assert len(X)==len(Y)==6
    for x in X:
        assert sorted(y%(3*b) for i,y in S if x==i)==[0,b,2*b]
    for y in Y:
        assert sorted(x%(3*a) for x,j in S if y==j)==[0,a,2*a]
    for d in {x+y for x,y in S}:
        Xd = [x for x,y in S if x+y==d]
        assert Counter(i%(2*c) for i in Xd)==Counter((i+c)%(2*c) for i in Xd)
    seen = {min(X)}
    while True:
        adj = {j for i,j in S if i in seen}
        more = {i for i,j in S if j in adj}
        if more == seen:
            break
        seen = more
    assert seen == X


if __name__=="__main__":
    counts = Counter()
    for a,b,c in product(range(1,25),repeat=3):
        if conditions(a,b,c):
            check(a,b,c,construct(a,b,c))
            counts[valuation(a,3)==valuation(b,3)] += 1
    print("Realizations with equal ternary valuations",counts[True])
    print("Realizations with unequal ternary valuations",counts[False])
    print("Total constructed",sum(counts.values()))
    print("The impossibility outside the criterion uses the proof.")
