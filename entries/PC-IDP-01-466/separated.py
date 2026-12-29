"""Exact bounds for the projection argument on finite product spaces.
Python 3.11 or later. Floating point only proposes the ends of a bracket.
Every accepted bracket and inequality is checked with rational arithmetic.
"""
from fractions import Fraction as Q
from math import comb


def poly(coeff, x):
    out = 0
    for c in reversed(coeff):
        out = out*x+c
    return out


def model(j):
    k = j-1
    cf = [comb(j+i-1, i) for i in range(k)]
    cg = [comb(k+i-1, i) for i in range(j)]
    ch = [comb(j+i-1, i)-(comb(j+i-1, i-1) if i else 0) for i in range(j+1)]
    assert min(ch) >= 0
    F = lambda x: poly(cf, 1-x)
    G = lambda x: poly(cg, 1-x)
    H = lambda x: poly(ch, 1-x)

    def bound(tj, target, upper):
        # z**k G(t**j z) is increasing on t**j z <= 1.
        a, b = 0, 1
        if G(tj) < target:
            return None
        # The bisection is only an accelerator. Exact endpoint signs below
        # are the sole inputs to the subsequent interval proof.
        d = 1 << 22
        x, y = float(tj), float(target)
        for _ in range(22):
            z = (a+b)*0.5
            if z**k * G(x*z) <= y:
                a = z
            else:
                b = z
        if upper:
            z = min(Q(1), Q(int(b*d)+1, d))
            if z**k * G(tj*z) < target:
                return None
        else:
            z = max(Q(0), Q(int(a*d)-1, d))
            if z**k * G(tj*z) > target:
                return None
        return z

    def certify(a, b):
        f = F(b**k)
        l, r = bound(a**j, f, False), bound(b**j, F(a**k), True)
        if l is None or r is None:
            return False
        assert 0 <= l <= r <= 1
        yl, yu = a**j*l, b**j*r
        U = (1-a**k)**k
        w = (r*(1-yl))**k
        den = (1-b**k)**k + a**k * (l*(1-yu))**k
        p0 = a**k * (l*(1-yu))**k / (U + b**k*w)
        assert den > 0 and 0 <= p0 <= 1
        gap = f - b*r*U*F(yl)/(1-yu)**k - (w/den)**j * H(p0)
        return gap > 0

    def run():
        endpoint = next(Q(i, 1024) for i in range(1, 1024)
                        if 2*Q(i, 1024)**(k*j) * F(Q(i, 1024)**k) >= 1)
        assert endpoint < 1
        stack = [(Q(0), endpoint, 0)]
        count, depth, length = 0, 0, Q(0)
        while stack:
            a, b, n = stack.pop()
            if certify(a, b):
                count += 1
                depth = max(depth, n)
                length += b-a
            else:
                assert n < 32, (j, a, b)
                mid = (a+b)/2
                stack.extend(((mid, b, n+1), (a, mid, n+1)))
        assert length == endpoint
        print(j+1, 2*j, endpoint, count, depth, flush=True)
    return run


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    print("coordinates trials endpoint intervals maximum_depth")
    for j in range(2, 8):
        model(j)()
