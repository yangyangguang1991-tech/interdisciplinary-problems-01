"""Independent finite checks for the discrete norm estimate. Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


def primes(n):
    for p in range(5, n + 1, 2):
        if all(p % k for k in range(3, isqrt(p) + 1, 2)):
            yield p


def parameters(p):
    t = F(p*p - 1, 4*(p - 2))
    c = 2*(t//2)
    return t, c, F(c, p-1-c)


def check_algebra(p):
    P = p-1
    R = (p+1)//2
    T, c, theta = parameters(p)
    if p < 11:
        assert c == 2 and F(p-3, 2*p*P) >= F(1, 21)
        assert min((r-1)*(r-R-1) for r in range(p+1)) == -(p-3)
    else:
        h = T/(P-T)
        rstar = F(3*P, 2*(p-2))
        assert c <= F(3*P, 11) and T-c <= F(11, 6)
        assert (P-c)*(p-3)*7 >= 4*p*P
        assert 2*(p-2)*(P-c) >= p*P and 2*(p-3)**2 >= p*P
        assert p*(h-theta) <= F(9, 2) and 1+2*theta <= F(7, 4)
        assert 30*R + p <= 18*p
    for r in range(2, p+1):
        v = min(p, 2*r-3)
        g = r*(r-1)
        b = P*v - g
        if r <= R:
            assert g <= T*v
            if p >= 11:
                assert T-F(g,v) >= F(R-r, 3)
                assert h*b-g == (1+h)*(R-r)*(r-rstar)
                assert b-(p-3)*(r-1) == (r-2)*(p-r)
                assert h-F(g,b) >= F(4*(R-r),9*p)
        elif p >= 11 and 5*r < 3*p:
            assert b*5 >= 3*p*p and b >= (p-3)*(r-1)
            assert F(g,b)-h <= F(3*(r-R),p)


def check_line(p):
    """All subsets through p=17. Count ordered pairs without a sumset routine."""
    t, c, _ = parameters(p)
    R = (p+1)//2
    tested = 0
    for r in range(p+1):
        for points in combinations(range(p), r):
            occupied = [0]*p
            for x, y in combinations(points, 2):
                occupied[((x+y)*R) % p] += 2
            assert sum(occupied) == r*(r-1)
            assert max(occupied) <= p-1
            V = sum(u != 0 for u in occupied)
            assert V >= min(p, 2*r-3)
            if 2 <= r <= R:
                assert sum(occupied) <= V*t
                assert any(0 < u <= c for u in occupied)
                if p >= 11:
                    # The lower chord expression is affine in gamma.
                    for gamma in [F(3,16), F(1,2)]:
                        slack = V*(1+gamma*c) - gamma*sum(occupied)
                        assert slack >= F((r-1)*(1+R-r),16)
            tested += 1
    return tested


def check_plane(p):
    """Count line incidences on explicit subsets of the affine plane."""
    q = p*p
    R = (p+1)//2
    pts = [(i,j) for i in range(p) for j in range(p)]
    masks = [
        lambda x,y: x*p+y, lambda x,y: (x+y*y) % p,
        lambda x,y: (x*x+y*y) % p, lambda x,y: (x*y+x+y) % p,
        lambda x,y: (x**3+y**3+x*y) % p
    ]
    for key in masks:
        selected = sorted(pts, key=lambda xy:key(*xy))[:(q+1)//2]
        sizes = []
        for slope in range(p+1):
            tally = [0]*p
            for x,y in selected:
                tally[x if slope == p else (y-slope*x) % p] += 1
            sizes.extend(tally)
        N = len(sizes)
        mu = F(sum(sizes),N)
        assert mu == F(p*(q+1), 2*q)
        assert F(sum(r*(r-1) for r in sizes),N) == (p-1)*mu/2
        assert F(sum((r-1)*(R-r) for r in sizes),N) == mu-R
        if p < 11:
            assert 2*sum(2<=r<=R for r in sizes) >= N
    return len(masks)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    assert F(28*61*56*3,120*2) < 1200
    assert F(28*3*24*3,5*2) < 1200
    assert F(28*3*21*9,4*4) < 1200
    cases = list(primes(1000))
    for p in cases:
        check_algebra(p)
    print("Characteristics checked algebraically:",len(cases))
    lines = sum(check_line(p) for p in primes(17))
    planes = sum(check_plane(p) for p in primes(43))
    print("Prime-line subsets checked:",lines)
    print("Plane subsets checked:",planes)
    print("Prime, even cutoff, denominator exponent")
    for p in primes(37):
        _,c,h = parameters(p)
        print(p,c,1+2*h)
