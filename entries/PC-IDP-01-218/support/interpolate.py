"""Exact checks for the union theorem. Standard library, Python 3.11+."""

from fractions import Fraction as F
from itertools import combinations_with_replacement as pairs, product
from math import factorial


def power(values):
    """Newton forward differences at consecutive integers, in the power basis."""
    out = [F(0)]*len(values)
    basis = [1]
    for k in range(len(values)):
        step = values[0]/factorial(k)
        for i, b in enumerate(basis):
            out[i] += b*step
        basis = [a-k*b for a, b in zip([0]+basis, basis+[0])]
        values = [b-a for a, b in zip(values, values[1:])]
    return out


def value(i, j, X, Y):
    r, s = F(X, X+1), F(Y, Y+1)
    v, u = r/2, 1-r/2
    h = 4*u*v*s*s
    q, w, t = 1-h, u-v, h/2+2*u*v*s
    # Use the continuous polynomial limits of the quotients at r = 0.
    first = t/u
    left = (t-w*h)/v if v else 2*s*(1-s)
    right = (t-u*h)/v if v else 2*s*(1-s)
    rays = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, t),
            (first, 0, 1, 0), (0, left, 1, w*h), (h, right, 1, 0)]
    def unpack(ray):
        a, b, c, l = ray
        assert l == max(0, t*c-u*a-v*b, w*(h*c-a))
        return a/q, b/q, a/q+b/q+c, l
    x, y, d, l = unpack(rays[i])
    X2, Y2, d2, g = unpack(rays[j])
    cross = d*d2-x*X2-y*Y2
    raw = x*d2+d*X2
    after = (x+y)*d2+d*(X2+Y2)-(2-q)*(x*X2+y*Y2)
    bound = w*raw+v*after+l*d2+d*g-t*cross
    return 8*(1+X)**7*(1+Y)**6*q*q*bound


def rays():
    print('i j degree_X degree_Y minimum positive_count sum')
    positive = zero = 0
    for i, j in pairs(range(6), 2):
        rows = [power([value(i, j, X, Y) for Y in range(7)]) for X in range(8)]
        columns = [power(list(col)) for col in zip(*rows)]
        table = [t for col in columns for t in col]
        assert len(table) == 56 and min(table) == 0
        assert all(c.denominator == 1 for c in table)
        n = sum(c > 0 for c in table)
        positive += n
        zero += table.count(0)
        print(i+1, j+1, 7, 6, min(table), n, sum(table))
        # Check an extra point off the interpolation grid.
        assert value(i, j, 11, 9) == sum(
            c*11**a*9**b for b, col in enumerate(columns)
            for a, c in enumerate(col))
    assert (positive, zero) == (956, 220)


# Encode terminal partitions as the sets of connected unordered pairs.
PARTITIONS = (0, 1, 2, 4, 7)
RANK = (0, 1, 1, 1, 2)


def merge(L, R, q):
    out = [0]*5
    for i, j in product(range(5), repeat=2):
        mask = PARTITIONS[i] | PARTITIONS[j]
        k = 4 if mask.bit_count() >= 2 else PARTITIONS.index(mask)
        out[k] += L[i]*R[j]*q**(RANK[i]+RANK[j]-RANK[k])
    return out


def factors(states, q):
    n, a, b, c, d = states
    T = n+a+b+q*(c+d)
    J, W = n+q*c, a+b+q*d
    P, Q, R = a*T, b*T, d*n-c*(a+b)
    return (P, Q, R, a*a+b*b), (n*J, n*W, a*J, b*J, q*a*W, q*b*W)


def identities(I, K, q):
    first, (s, d, x, y, g, j) = factors(I, q)
    second, (S, D, X, Y, G, J) = factors(K, q)
    total, _ = factors(merge(I, K, q), q)
    def raw(x, g, X, G):
        return (x+g)*D+d*(X+G)+q*x*X+x*G+g*X+g*G
    def sq(n):
        a, b = I[n], K[n]
        return (a*a*(K[0]**2-S)+b*b*(I[0]**2-s)+2*a*I[0]*b*K[0] +
                2*q*a*b*(a*K[0]+b*I[0])+q*q*a*a*b*b)
    expected = (raw(x, g, X, G), raw(y, j, Y, J),
                d*D-x*X-y*Y, sq(1)+sq(2))
    actual = tuple(z-a*S-b*s for z, a, b in zip(total, first, second))
    assert actual == expected
    assert d == x+y+q*first[2] and D == X+Y+q*second[2]
    # The lower bounds only need d >= x+y and D >= X+Y.
    if first[2] >= 0 and second[2] >= 0:
        L = g+j-q*first[3]
        R = G+J-q*second[3]
        m = (x+y)*D+d*(X+Y)-(2-q)*(x*X+y*Y)+L*D+d*R
        assert actual[0]+actual[1]-actual[3] >= m
        assert actual[2] >= 0


def partitions():
    samples = [[int(k == i)+int(k == j) for k in range(5)]
               for i, j in pairs(range(5), 2)]
    # The expressions are homogeneous quadratics in each mass vector.
    # The largest power of q is at most five (two joins and a factor q).
    count = 0
    for a, b, k in product(samples, samples, range(1, 7)):
        identities(a, b, F(k, 7))
        count += 1
    print('Partition join tests', count, 'with four equalities each')


if __name__ == '__main__':
    rays()
    partitions()
