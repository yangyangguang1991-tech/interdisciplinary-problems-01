"""Rational enclosures of the two roots, and the first nine stable counts."""
from fractions import Fraction as Q
from math import factorial
from itertools import product

if not __debug__:
    raise SystemExit("Run without optimization.")


def inverse_power(x, s):
    # Enclose (1/x)**s with 1 <= x <= 4.
    y = (x-1)/(x+1)
    assert Q(0) <= y < 1 and 1 <= x <= 4 and 0 < s < 1
    lo = 2*sum(y**(2*i+1)/(2*i+1) for i in range(34))
    hi = lo+2*y**69/(69*(1-y*y))
    lower = sum((s*lo)**i/factorial(i) for i in range(19))
    upper = sum((s*hi)**i/factorial(i) for i in range(19))
    assert s*hi < 1
    upper += (s*hi)**19/factorial(19)*Q(20, 19)
    scale = 10**17
    return Q(scale//upper, scale), Q(scale//lower+1, scale)


def primitive(a, s):
    # Twice the integral from a to infinity.
    r = 2/(2+a)
    lo, hi = inverse_power(2+a, s)
    n = 100
    z = sum(r**i/(s+i) for i in range(n))
    return lo*z, hi*(z+r**n/((s+n)*(1-r)))


def compare(s, kind):
    if kind == "lower":
        a, b = primitive(Q(3, 4), s)
        c, d = primitive(Q(1), s)
        e, f = primitive(Q(2), s)
        assert 0 < a-f <= b-e < 2 and 0 < c-f and 0 < e <= f < 2
        # det(I-M), multiplied by 4.
        return ((2-b+e)*(2-f)-f*(d-e), (2-a+f)*(2-e)-e*(c-f))
    a, b = primitive(Q(1), s)
    return 8*s*s-1-s*b, 8*s*s-1-s*a


def stable(h):
    # Enumerate all low words, padding by ordinary digits.
    m = (h+1).bit_length()
    ans = 0
    for u in product(*(range(1+h//(2 << i)) for i in range(m))):
        c = sum(v*(2 << i) for i, v in enumerate(u))
        if c > h:
            continue
        low = {0}
        for i, v in enumerate(u):
            low |= {a+((2*v+1) << i) for a in low}
        twice = {a+b for a in low for b in low}
        allowed = [s for s in range(1+h-c) if c-1-s not in twice]
        ways = [1]+[0]*(h-c)
        for j in range(m):
            ways = [sum(ways[a-(s << j)] for s in allowed if (s << j) <= a)
                    for a in range(1+h-c)]
        ans += ways[-1]
    return ans


if __name__ == "__main__":
    for kind, left in [("lower", 43226), ("upper", 47733)]:
        good = []
        for x in (left, left+1):
            lo, hi = compare(Q(x, 100000), kind)
            assert lo <= hi
            good.append(hi < 0 if x == left else lo > 0)
        assert all(good)
        print(kind, "root bracket in hundred-thousandths", left, left+1)
    counts = [stable(i) for i in range(9)]
    assert counts == [1, 1, 3, 2, 7, 5, 11, 7, 21]
    print("Excesses 0 through 8", *counts)
