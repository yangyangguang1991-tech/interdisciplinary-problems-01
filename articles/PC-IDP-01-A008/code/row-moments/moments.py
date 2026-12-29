"""Independent finite examples for the internal coordinate matching argument.

Test the translation, central symmetry and second-moment identities in the
article. This is not an exhaustive census of residual arrays.
"""
from fractions import Fraction as F
from itertools import permutations, product

def valuation(v):
    if not v:
        return 99
    return (abs(v) & -abs(v)).bit_length()-1

def symmetric(v):
    a,b,c,d = sorted(v)
    return a+d == b+c

def check_columns():
    count = 0
    for gap, x, y, t in product(range(-5,6),repeat=4):
        if not gap or not (x-y) or x==t or y==t:
            continue
        vals = [t-gap,x-gap,t,y]
        assert symmetric(vals) == (x-y==2*gap or x+y==2*t)
        count += 1
    print("Four-position symmetry tests",count)
    count = 0
    for d,g in product(range(-9,10), repeat=2):
        if not d or not g:
            continue
        rectangle = (0,d,g,d+g)
        ordered = sorted(rectangle)
        assert sorted(x-ordered[0] for x in ordered[1:3]) == sorted([abs(d),abs(g)])
        for a,b,c,e in permutations(rectangle):
            if valuation(a-b)!=valuation(g) or valuation(c-e)!=valuation(g):
                continue
            if valuation(g)<valuation(d):
                assert F(a+b-c-e,2) in (0,d,-d)
            if valuation(g)<=valuation(d) and a+c==b+e:
                assert valuation(a-c)!=valuation(d)
            count += 1
    print("Labeled vertical pairings", count)

def check_lines():
    cases = 0
    for d,e,h,b in product(range(-7,8,2),range(-7,8,2),(1,2,3),(1,2,4)):
        if d==e:
            continue
        delta = d-e
        lam = F(delta, 2*d+e)
        av = [0,b,-b]
        gaps = [e,d,d]
        for k in range(3):
            terms = F(0)
            for i in range(3):
                j = (2*k-i)%3
                contrast = (delta if i==j else 0) - lam*gaps[i]
                center = (1-lam)*av[i]-av[j]
                for sign,side in product((-1,1),repeat=2):
                    y = center+(sign*contrast+side*h)/2
                    terms += sign*y*y
            assert terms==0
            assert sum(gaps[i]*av[(2*k-i)%3] for i in range(3))==delta*av[k]
        # Test the two multisets of cosh frequencies without floating point.
        if e == -d:
            assert lam==2
        else:
            assert sorted((abs(d),abs(lam*d))) != sorted((abs(e),2*abs(2-lam)*b))
        cases += 1
    print("Signed row profiles",cases)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    check_columns()
    check_lines()
