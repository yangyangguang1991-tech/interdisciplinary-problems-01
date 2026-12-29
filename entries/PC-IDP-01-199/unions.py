from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb


class Poly(dict):
    """Sparse bivariate polynomial over the rationals."""

    def __init__(self, x):
        super().__init__(x if isinstance(x, dict) else {(0, 0): F(x)})

    def __add__(self, other):
        out = Poly(self)
        for m, c in Poly(other).items():
            out[m] = out.get(m, 0) + c
        return out

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        out = Poly({})
        for (i, j), c in self.items():
            for (k, l), d in Poly(other).items():
                m = (i + k, j + l)
                out[m] = out.get(m, 0) + c * d
        return out

    __rmul__ = __mul__


def certificate():
    r, s = Poly({(1, 0): F(1)}), Poly({(0, 1): F(1)})
    v = F(1, 2)*r
    u, w = 1-v, 1-r
    h = r*(2-r)*s*s
    q = 1-h
    t = F(1, 2)*r*(2-r)*s*(1+s)
    vertices = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, t),
                (r*s*(1+s), 0, 1, 0),
                (0, (2-r)*s*(1-s+2*r*s), 1, w*h),
                (h, (2-r)*s*(1-s+r*s), 1, 0)]
    print('i j degree_X degree_Y minimum positive_count sum')
    for i, j in combinations_with_replacement(range(6), 2):
        a, b, c, l = vertices[i]
        d, e, f, g = vertices[j]
        z = ((2*w+q*v)*a*d+(1-t)*(a*e+b*d)+q*v*b*e +
             q*((u-t)*(a*f+c*d)+(v-t)*(b*f+c*e)-q*t*c*f +
                l*(d+e+q*f)+g*(a+b+q*c)))
        z = {m: c for m, c in z.items() if c}
        if not z:
            print(i+1, j+1, 'zero')
            continue
        assert all(k <= 7 and l <= 6 for k, l in z)
        A, B = 7, 6
        def coefficient(x, y):
            return sum(8*c*comb(A-k, x-k)*comb(B-l, y-l)
                       for (k, l), c in z.items() if k <= x and l <= y)
        tab = [F(coefficient(x, y)) for x, y in product(range(A+1), range(B+1))]
        print(i+1, j+1, A, B, min(tab), sum(t > 0 for t in tab), sum(tab))
        assert all(t.denominator == 1 for t in tab)
        assert min(tab) >= 0

if __name__ == '__main__':
    certificate()
