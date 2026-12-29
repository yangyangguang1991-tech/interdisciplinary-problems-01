"""Rational collision test for a reflected twelve-cycle."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

def terms():
    # Projected coordinate is L*(a+b*r) +/- (c+d*r), up to translation.
    X = [1,-1,-1,-1,1,1]
    Y = [1,-1,1,-1,-1,1]
    A = B = 0
    rows = []
    for j in range(6):
        rows += [(A+X[j],B,X[j],0),(A,B+Y[j],0,Y[j])]
        A -= 2*X[(j+1)%6]
        B += 2*Y[j]
    assert A == B == 0
    return rows

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))
def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))
def odd(seq):
    return [x for x,n in Counter(seq).items() if n%2]
def roots(poly):
    a,b,c = poly
    assert a or b or c
    if not c:
        return {F(-a,b)} if b else set()
    D = b*b-4*a*c
    if D < 0 or isqrt(D)**2 != D:
        return set()
    return {F(-b+sgn*isqrt(D),2*c) for sgn in (-1,1)}
def val(x,p):
    assert x != 0
    a,b = abs(x.numerator),x.denominator
    h = 0
    while a%p == 0:
        a //= p
        h += 1
    while b%p == 0:
        b //= p
        h -= 1
    return h

def check():
    Z=terms()
    collisions=candidates=accepted=0
    results=set()
    for left,right in combinations(Z,2):
        a,b,c,d=minus(left,right)
        if not c and not d:
            # At a fixed first coordinate the three second coordinates
            # lie in different residue classes modulo three.
            continue
        # If c+d*r vanishes then r is zero or a signed unit.
        if d:
            assert F(-c,d) in (-1,0,1)
        if not a and not b:
            continue
        if (a,b) in ((c,d),(-c,-d)):
            continue
        collisions += 1
        # L = -(c+d*r)/(a+b*r). Clear the denominator in both lists.
        def ls(sign):
            return odd((sign*C*a-A*c, sign*(C*b+D*a)-A*d-B*c, sign*D*b-B*d)
                       for A,B,C,D in Z)
        P,Q = ls(1),ls(-1)
        pool=set()
        # If the first term of P vanishes in the parity support, it
        # collided with another member of P. Otherwise its image fixes
        # the translation among the terms of Q.
        if not P or not Q:
            continue
        for h in P[1:]:
            pool.update(roots(minus(P[0],h)))
        for g in Q:
            shift=minus(P[0],g)
            left_over=odd(P+[plus(h,shift) for h in Q])
            if not left_over:
                raise AssertionError(('formal translation',a,b,c,d,shift))
            for h in left_over[1:]:
                pool.update(roots(minus(left_over[0],h)))
        candidates += len(pool)
        for r in pool:
            if not r or not a+b*r or val(r,3)<1 or not val(r,2):
                continue
            L = -(c+d*r)/(a+b*r)
            if not L or abs(L)==1 or val(L,3)>=0:
                continue
            accepted += 1
            print('candidate',r,L)
            def support(sign):
                return sorted(odd(L*(A+B*r)+sign*(C+D*r) for A,B,C,D in Z))
            S,T=support(1),support(-1)
            if S and T:
                h=S[0]-T[0]
                if h and S==[v+h for v in T]:
                    results.add((r,L,h))
    print('cases, rational candidates, admissible parameters',collisions,candidates,accepted)
    print('nonzero translations',sorted(results))
    assert (collisions,candidates,accepted) == (34,428,2)
    assert not results
if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check()
