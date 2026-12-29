"""Polynomial identities for a new link between a root and the mark.

The single-role computation interpolates quadratics in five old masses.
Python 3.11 or later. All arithmetic is exact and the script reads no files.
"""
from fractions import Fraction
from itertools import combinations_with_replacement


def coeffs(s, q):
    n, a, b, c, d = s
    t = n+a+b+q*(c+d)
    return a*t, b*t, d*n-c*(a+b), a*a+b*b, a*b


def cases(s, q):
    n, a, b, c, d = s
    h = 1-q
    k = n+q*c
    g = n+q*(a+b+c)+q*q*d
    t = n+a+b+q*(c+d)
    p, w, r, e, f = coeffs(s, q)
    z = n+q*a
    y = b*k
    big = n*t+a*g
    assert g == q*t+h*k
    assert big-q*a*a-2*a*n-y == n*n+q*n*c+q*(n*d-b*c)+q*a*(b+c)+q*q*a*d
    for x in [0, 1, 2]:
        # Evaluate the state map by counting which components merge.
        linked = n, a+x*(n+q*a), b, c, d+x*(b+c+q*d)
        roots = n, a, b, c+x*(n+q*c), d+x*(a+b+q*d)
        assert coeffs(linked, q) == (
            p+x*(q*p+big)+x*x*z*g, w+x*(q*w+h*y),
            r+x*(q*r+y), e+2*x*a*z+x*x*z*z, f+x*b*z)
        assert coeffs(roots, q) == (
            (1+q*x)*p, (1+q*x)*w, (1+q*x)*r, e, f)
        # A new first root on a pendant edge. Strip the common q.
        moved = n+a+c+x*n, x*a, b+d+x*b, x*c, x*d
        mass = n+a+b+c+d
        gap = a*(c+d)
        extra = w+d*t+h*b*(c+d)
        assert coeffs(moved, q) == (
            x*(p+h*gap)+x*x*p, (b+d)*mass+x*(w+extra)+x*x*w,
            x*(r+gap)+x*x*r, (b+d)**2+2*x*b*(b+d)+x*x*e,
            x*a*(b+d)+x*x*f)
        moved_mark = n+a+b+x*n, x*a, x*b, c+d+x*c, x*d
        assert coeffs(moved_mark, q) == (
            x*(1+x)*p, x*(1+x)*w, x*(1+x)*r, x*x*e, x*x*f)


if __name__ == "__main__":
    count = 0
    for i, j in combinations_with_replacement(range(5), 2):
        point = [int(i == t)+int(j == t) for t in range(5)]
        for q0 in range(1, 5):
            cases(point, Fraction(q0, 5))
            count += 1
    print("Quadratic interpolation nodes", count)
    print("State maps", 4, "link arguments", 3, "mass identities", count*4*3*5)
