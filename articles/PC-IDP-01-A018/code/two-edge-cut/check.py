"""Rational interval proof of the scalar inequality for a cut of size two.

Run with Python 3.12, without -O. Only the standard library is used.
All endpoints and all tests below use fractions, including the logarithm bounds.
"""
from fractions import Fraction as F
from functools import cache

if not __debug__:
    raise RuntimeError("This certificate requires assertions.")

Z = F(99999, 100000)
scale = 10**30


@cache
def mantissa(y):
    """Lower bound (grid integer) for log y, with error less than two grid steps."""
    assert 1 <= y <= 2
    x = (y-1)/(y+1)
    b = x*x
    term = 2*x
    sum_lo = F(0)
    for i in range(40):
        sum_lo += term/(2*i+1)
        term *= b
    assert 0 <= term / (81*(1-b)) < F(1, scale)
    return (sum_lo*scale).__floor__()


@cache
def logbounds(z):
    """Enclose -log(1-z) for rational 0 <= z < 1."""
    assert 0 <= z < 1
    y = 1/(1-z)
    k = 0
    while y >= 2:
        y /= 2
        k += 1
    a = k*mantissa(F(2)) + mantissa(y)
    return F(a, scale), F(a+2*(k+1), scale)


@cache
def gb(z):
    if not z:
        return F(1, 2), F(1, 2)
    lo, hi = logbounds(z)
    a = (z-(1-z)*hi)/(z*z)
    b = (z-(1-z)*lo)/(z*z)
    assert 0 < a <= b < 1
    return a, b


def d_lower(z, w):
    if not (z and w):
        return F(1)
    a, b = gb(z)
    c, d = gb(w)
    num = gb(z*w)[0] - b*d
    assert num > 0
    return num/((1-a)*(1-c))


def l_upper(t):
    return logbounds(t)[1]/t


def interior(x, y, u, v, depth=0):
    """Certify [x,y] times [u,v], intersected with z <= w."""
    assert depth <= 48
    if x > v:
        return 0
    upper = l_upper(y*v) - (1-gb(y)[1])*(1-gb(v)[1])/2
    if d_lower(x, u) >= upper+F(1, 10**8):
        return 1
    if y-x >= v-u:
        m = (x+y)/2
        return interior(x, m, u, v, depth+1) + interior(m, y, u, v, depth+1)
    m = (u+v)/2
    return interior(x, y, u, m, depth+1) + interior(x, y, m, v, depth+1)


def boundary(x, y, depth=0):
    """Certify Z <= z < 1 and x <= w <= y <= Z."""
    assert depth <= 32
    if x:
        a = (d_lower(Z, x)-1)/(Z*x)
    else:
        p = (logbounds(Z)[0]-Z)/(Z*Z)
        assert p > F(1, 2)
        a = (p-F(1, 2))*2/(3*Z*p)
    b = (l_upper(y)-1)/y
    if a >= b+F(1, 10**7):
        return 1
    m = (x+y)/2
    return boundary(x, m, depth+1) + boundary(m, y, depth+1)


def main():
    a = interior(F(0), Z, F(0), Z)
    b = boundary(F(0), Z)
    assert (a, b) == (376, 9)
    # Elementary endpoint bounds used for the analytic corner.
    t = F(9999, 10000)
    lo, hi = logbounds(t)
    assert 9 < lo <= hi < 10
    assert logbounds(t/(1+t))[0] > F(2, 3)
    assert (1+t)*F(2, 3) - F(3*10+100, 10000) > 1
    print("Interior rectangles:", a)
    print("Boundary intervals:", b)
    print("Analytic corner endpoint bounds: verified")
    print("PASS two-edge cut scalar inequality")


if __name__ == "__main__":
    main()
