"""Integer and rational checks for the moment argument and the two-box construction."""
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd, prod


def arctan(q):
    v = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(16))
    return v, v + F(1, 33*q**33)


a, b = arctan(5)
c, d = arctan(239)
pi_low, pi_high = 16*a-4*d, 16*b-4*c
assert 3 < pi_low < pi_high < F(22, 7)


def series(x, terms):
    return sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(terms))


def absolute_cosine(x):
    """Enclose 2 |cos(pi*x)|, using symmetry about the nearest integer."""
    y = min(x % 1, (-x) % 1)
    assert 0 <= y <= F(1, 2)
    return 2*series(pi_high*y, 10), 2*series(pi_low*y, 11)


def f(x):
    return absolute_cosine((1-x)/3)


def moments():
    eps = F(1, 4096)
    assert all((1 << j)*(11-j) <= 512 for j in range(8))
    assert F(512*32, 15) < 1095 and 3289-3*1095 > 3
    factors = [f(F(1, 2**i))[0] for i in range(1, 9)]
    assert prod(factors[:6]) > F('3.598') and prod(factors) > F('3.675')
    for x, y, r in [('3/4','1/4','1.366'), ('1/2','1/8','1.42'),
                    ('3/8','1/8','1.12'), ('3/16','1/16','1.12'),
                    ('3/20','1/32','1.12')]:
        assert f(F(x))[0] > F(r)*f(F(y))[1]
    base = F('3.675')*(1-8*F('2.1')*eps)
    assert base > F('3.659') and base*F('1.366') > F('4.998')
    assert 8*F('4.2')*eps < F('0.009')
    assert F('3.659')**2 > 3*F('4.009')
    assert 7*F('7.009')/2 < F('4.96')**2 < (F('1.42')*F('3.659'))**2
    assert 2*F('3.598')*(1-8*F('8.4')*eps) > 7
    assert F('4.998')*F('1.42') > 7 and F('1.733')**2 > 3
    assert (1+F('4.2')*eps)*(F('1.733')+F('4.2')*eps) < F('1.74')
    assert 3*F('5.74') < F('4.998')**2
    assert 7*F('8.74')/2 < F('5.54')**2 < (F('1.12')*F('4.998'))**2
    assert F('3/20') + eps < F(2, 13)
    early = [f(13*F(z))[0] for z in ('1/2', '3/4', '1/8', '1/16')]
    assert min(early) > 1 and prod(early) > 10
    assert 10*(1-4*F('27.3')*eps) > 7
    assert absolute_cosine(F(5, 16))[0] > F('1.1') and F('1.1')**22 > 8
    print("Moment bounds verified for dimensions at least 3290.")


def cyclic(B, r):
    q = B-1
    M = B**r + (q-2)*q**(r-1)
    z = [(B**r + q**r)//(B+q)]
    assert gcd(z[0], M) == 1
    for _ in range(1, r):
        x = M-B*z[-1]
        assert x % q == 0
        z.append(x//q)
    assert B*z[-1]+(q-2)*z[0] == M
    for d in z:
        assert d > 0 and gcd(d, M) == 1
        assert abs(F(B*d, M)-F(B, B+q)) <= F(2, B)
        assert F(B*d, 2*M) < F(1, 4)+F(2, B)
    return M, z


def intervals(B, r, ell, t):
    M, z = cyclic(B, r)
    D, F0 = B**r, 2**ell
    N = D*F0+t
    rounded = [(2*N*d+M)//(2*M) for d in z]
    assert all(2*abs(M*x-N*d) <= M for d, x in zip(z, rounded))
    starts = [0]
    for x in rounded:
        starts = [(p+x*u) % N for u in range(B) for p in starts]
    starts.sort()
    gaps = [b-a for a, b in zip(starts, starts[1:]+[starts[0]+N])]
    covered = sum(min(F0, g) for g in gaps)
    bound = min(F0, N//M-r*(B-1))
    assert min(gaps) >= bound > 0 and covered >= D*bound
    return covered


def mixed():
    """Exhaust a collection of unequal lengths, all unit dilations, and all wraps."""
    checked = 0
    for lengths in product(range(1, 4), repeat=3):
        sizes = [1 << k for k in lengths]
        D = prod(sizes)
        for odd in product((1, 3, 5), repeat=3):
            Q = prod(odd)
            if Q >= D:
                continue
            M = D+Q
            b = [prod(sizes[:i])*prod(odd[i+1:]) for i in range(3)]
            for v in range(1, M):
                if gcd(v, M) != 1:
                    continue
                dist = lambda x: min(x % M, -x % M)
                top = max(dist(v*b[i]*2**j) for i in range(3) for j in range(lengths[i]))
                assert 4*top > M
                if 3*top < M:
                    eta = F(M-2*top, 2*top)
                    assert Q >= D*eta**3
                    marks = [i for i in range(3) if 2*sizes[i]*dist(v*b[i]) > M]
                    assert marks
                    for a, b1 in zip(marks, marks[1:]+[marks[0]+3]):
                        ids = [l % 3 for l in range(a+1, b1+1)]
                        ratio = prod(F(odd[l], sizes[l]) for l in ids)
                        assert ratio >= eta
                        if ratio < 1:
                            assert F(1, prod(sizes[l] for l in ids)) <= 1-eta
                checked += 1
    print("Unequal and equal block cases including unit dilations", checked)



def four_holes():
    for k in (5, 6, 7):
        M = 2**k + 1
        tested = 0
        for v in range(1, M//2+1):
            if gcd(v, M) != 1:
                continue
            x = v
            lower = 1
            for _ in range(k):
                assert 0 < 2*x < M and 3*x != M
                w = M+x if 3*x < M else M-x
                lower *= absolute_cosine(F(w, 4*M))[0]
                x = min(2*x, M-2*x)
            assert x == v and lower > 4
            tested += 1
        print("Four holes, orbit length", k, "starting points", tested)
    for n in range(3, 7):
        N = 2**n + 4
        def visit(start, left, sums):
            if not left:
                raise AssertionError((n, sums))
            for a in range(start, (N-1)//3-left+2):
                new = {(x+a) % N for x in sums}
                if sums.isdisjoint(new):
                    visit(a+1, left-1, sums | new)
        visit(1, n, {0})
        print("Four holes, dimension", n, "violations 0")

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    moments()
    four_holes()
    mixed()
    for B, r in ((16, 3), (32, 3), (64, 3)):
        for t in (-9, 0, 7):
            print("Coverage", B, r, 12, t, intervals(B, r, 12, t))
    for B in (16, 32, 128):
        for r in (3, 7, 23, 101, 501):
            cyclic(B, r)
    print("Integral cyclic systems", 15)
