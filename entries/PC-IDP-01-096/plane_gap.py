"""Independent finite incidence checks for the plane improvement."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt

if not __debug__:
    raise SystemExit("Assertions must be enabled.")


def parameters(p):
    P = p - 1
    R = (p + 1) // 2
    M = (p*p + 1) // 2
    c = 2 * ((p*p-1)//(8*(p-2)))
    theta = Q(c, P-c)
    if p % 8 != 7:
        assert 4*c <= P
        return False
    assert p >= 23
    assert 4*c == p + 1
    assert Q(12*p, (p-4)**2) <= Q(4, 5)
    assert 4*p*p >= 10*R**2
    assert M % R == 1 and (M-p) % R == 2
    assert 3*R - 4 > p-1
    assert Q(p-1, 8*p) >= Q(1, 9)
    theta2 = Q(c-2, P-c+2)
    lam = Q(p+1, 4*P)
    assert theta2 == Q(p-7, 3*(p+1))
    assert 1+2*theta == Q(5,3)+Q(16, 3*(3*p-5)) <= Q(5,3)+Q(2,p)
    assert (1-lam)*theta + lam*theta2 == Q(1, 3)
    for r in range(2, R):
        assert r*(r-1) < c*(2*r-3)
    for d in range(1, R-1):
        assert d+(R+d)*(R-1-d) == R*(R-1)-d*d >= 3*R-4
    for n in (2,3,5,10,35):
        q = p**n
        m = (q+1)//2
        nu = Q(p*p*m, q)
        second = Q(p*p*(p*p-1)*m*(m-1), q*(q-1))
        variance = nu + second - nu*nu
        assert variance == nu*(1-Q(m,q))*Q(q-p*p,q-1)
        assert (nu-Q(p*p,4))*(M+1-nu)-variance >= Q(p*p, 9)
        assert Q(m, q-1) <= Q(265,528)
    return True


def lines(p):
    for s in range(p):
        for b in range(p):
            yield [(x, (s*x + b) % p) for x in range(p)]
    for x in range(p):
        yield [(x, y) for y in range(p)]


def check_plane(p, selected):
    R = (p+1)//2
    w = len(selected)
    M = (p*p+1)//2
    cnt = Counter()
    for points in lines(p):
        indices = [x for x, point in enumerate(points) if point in selected]
        r = len(indices)
        cnt[r] += 1
        if 2 <= r < R:
            # Each unordered pair counts two internal ordered pairs.
            sums = Counter((i+j) % p for i,j in combinations(indices, 2))
            assert len(sums) >= 2*r-3
            assert 2*min(sums.values()) <= (p+1)//4 - 2
    assert sum(cnt.values()) == p*(p+1)
    assert sum(r*n for r,n in cnt.items()) == (p+1)*w
    assert sum(r*(r-1)*n for r,n in cnt.items()) == w*(w-1)
    assert sum((r*p-w)**2*n for r,n in cnt.items()) == w*p*(p*p-w)
    good = sum(n for r,n in cnt.items() if 2 <= r < R)
    assert 4*good*p*p >= (4*w-p*p)*(M+1-w)
    if w == M:
        assert good > 0
    return good


def examples(p):
    pts = list(product(range(p), repeat=2))
    M = (p*p+1)//2
    keys = [lambda x,y: x*p+y,
            lambda x,y: (x*x+y**2) % p,
            lambda x,y: (x**2+y) % p,
            lambda x,y: (x*y+x+y) % p,
            lambda x,y: ((x + y**3) % p, (x*x-y) % p),
            lambda x,y: (pow(x, (p-1)//2, p), pow(y, (p-1)//2, p)),
            lambda x,y: ((x**3+x*y+y**5) % p, x+2*y)]
    results = []
    for key in keys:
        order = sorted(pts, key=lambda a: key(*a))
        for w in [p, p*p//4+1, p*p//3, M-p, M-1, M, M+1]:
            results.append(check_plane(p, set(order[:w])))
    print("Plane examples", p, len(results), "minimum at the central size", min(results[5::7]))
    return len(results)


def main():
    assert 28*12*Q(265,528)*Q(4,3) < 225
    assert Q(3,2)**2 < Q(4,3)**3
    pp = [p for p in range(11,2001,2) if all(p % d for d in range(3,isqrt(p)+1,2))]
    print("Prime characteristics", len(pp), "in the improved class", sum(map(parameters, pp)))
    print("Total plane examples", sum(map(examples, (23,31,47))))
    print("All checks passed.")


if __name__ == "__main__":
    main()
