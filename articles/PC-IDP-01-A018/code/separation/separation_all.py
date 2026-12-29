"""Exact algebra tests for separated events on product spaces.

Each identity in a,k below is a polynomial after clearing denominators.
A grid with more points on each axis than the corresponding degree
therefore checks each identity. The order inequalities are proved in
the manuscript. The grid of dimensions is an additional finite test.
"""
from fractions import Fraction as F
from math import comb


def algebra(k, a):
    b = 1-a
    c = b-a
    w = a*b
    X = a+w/k
    C, V, J = k+c, k-a, k+b
    K = k*C
    N, D = a*(K*V+b), b*K*J
    A = a/b*((1-X)/(C*w)+(1-2*X)/X)
    assert 1-A == N/D
    assert D+N == k*C*C+w
    Y0 = N/(D+N)
    rational = Y0*(1-Y0)-X*(1-X)*(k-c)/C
    expansion = (V*k*k*C**3*c*c+k*C**2*b*(k**2-2*a*V*(k-c))
                 - V*(k-c)*w*w)
    assert rational*k*k*C*(D+N)**2 == expansion*w*J
    assert k*k-2*a*V*(k-c) == c*k*k+2*a*(b*k-a*c)
    assert 0 < 3*a*k/4 <= k*k-2*a*V*(k-c)
    assert expansion > 0 and 0 < Y0 < 1


def mass(k, x):
    # Threshold k+1 from 2k independent trials.
    p, q = x.numerator, x.denominator
    return F(sum(comb(2*k,i)*p**i*(q-p)**(2*k-i)
                 for i in range(k+1,2*k+1)),q**(2*k))


def check(k, x):
    # Given u=R(x) <= 1/2, bound y by bracketing U(y)=u.
    u = mass(k,x)
    assert 0 < u < F(1,2)
    lo, hi = F(0), x
    for _ in range(42):
        mid = (lo+hi)/2
        if 1-mass(k,1-mid) < u:
            lo = mid
        else:
            hi = mid
    assert 1-mass(k,1-lo) <= u <= 1-mass(k,1-hi)
    wl = lo*(1-lo)
    wh = hi*(1-hi)
    wx = x*(1-x)
    pl = wl**k/(wl**k+wx**k)
    ph = wh**k/(wh**k+wx**k)
    assert lo <= hi <= F(1,2)
    assert x <= pl+pl*(1-pl)/k
    assert pl*u-(1-pl)*mass(k,hi) >= ph*(1-mass(k+1,1-ph))-(1-ph)*mass(k+1,pl)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    # After substitution, the cleared identities have degree below 16
    # in each variable. For instance the left side of the largest one
    # simplifies to k**2*C*N*D - w*J*V*(k-c)*(D+N)**2.
    for n in range(1,21):
        for i in range(1,21):
            algebra(n,F(i,40))
    print("Algebra grid",20*20)
    for n in [1,2,3,4,5,7,8,9,11,16,27,40,64]:
        for numerator in [1,5,15,25,36,45,50]:
            check(n,F(numerator,100))
    print("Independent binomial brackets",13*7)
