"""Independent exact cut checks. Requires Python 3.10 or later."""
from itertools import product
from math import prod
from random import Random


def cut_values(edges, n, a, b):
    cuts = set()
    for x in range(1 << n):
        if x >> a & 1 and not (x >> b & 1):
            cuts.add(sum(1 << i for i, (u, v) in enumerate(edges)
                         if (x >> u ^ x >> v) & 1))
    return [min((x & c).bit_count() for c in cuts)
            for x in range(1 << len(edges))]


def numerators(p, base=12):
    return [prod(t if (x >> i) & 1 else base-t for i, t in enumerate(p))
            for x in range(1 << len(p))]


def tails(weights, values):
    hist = [0]*4
    for w, v in zip(weights, values, strict=True):
        hist[v] += w
    return [sum(hist[i:]) for i in range(4)]


def check(s):
    assert s[1]**2 >= s[0]*s[2]
    assert s[2]**2 >= s[1]*s[3]


def first_index(s):
    z = s[0]-s[1]
    one = s[1]-s[2]
    assert (3*z+one)**3 >= 27*z*z*s[0]


def poisson_first(s):
    from fractions import Fraction as F
    z = s[0]-s[1]
    if z == 0:
        return
    # Check one-mass >= -p0 log p0 by an upper bound on log(1/p0).
    # Reduce to [1,2) and use the odd series with a geometric remainder.
    def log_upper(v):
        x = (v-1)/(v+1)
        y = x*x
        a = x
        b = F(0)
        for k in range(31):
            b += a/(2*k+1)
            a *= y
        return 2*(b+a/(63*(1-y)))
    v = F(s[0],z)
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    assert s[1]-s[2] >= z*(k*log_upper(F(2))+log_upper(v))


def main():
    # Five possible connectivity partitions on the three hubs.
    edges = [(a, j) for a in (3, 4) for j in range(3)]
    hub_edges = [(0, 1), (1, 2), (2, 0)]
    parts = (0, 1, 2, 4, 7)
    values = cut_values(edges + hub_edges, 5, 3, 4)
    direct = []
    for x in range(64):
        a, b = x & 7, x >> 3
        u = (a & b).bit_count()
        direct.append(u)
        for h in parts:
            gain = any((h >> j & 1) and ((a & ~b) >> i & 1) and
                       ((b & ~a) >> k & 1)
                       for j, e in enumerate(hub_edges) for i, k in (e, e[::-1]))
            assert u + gain == values[x + (h << 6)]
    print("Residual matching and minimum cut agree on", 64*len(parts), "cases")
    rng = Random(34187)
    for _ in range(300):
        p = [rng.randrange(13) for _ in range(6)]
        w = numerators(p)
        h = [rng.randrange(1, 14) for _ in parts]
        den = sum(h)
        v = [tails(w, values[i << 6:(i+1) << 6]) for i in parts]
        s = [sum(t[j]*m for t, m in zip(v, h)) for j in range(4)]
        t = [u*den for u in tails(w, direct)]
        a = [p[i]*(12-p[i+3]) for i in range(3)]
        b = [(12-p[i])*p[i+3] for i in range(3)]
        d = [p[i]*p[i+3] for i in range(3)]
        m1 = m2 = 0
        for l, (i, j) in enumerate(hub_edges):
            r = (h[l+1]+h[4])*(a[i]*b[j]+a[j]*b[i])
            m1 += r*(144-d[3-i-j])
            m2 += r*d[3-i-j]
        assert 0 <= s[1]-t[1] <= m1 and s[2]-t[2] == m2 and s[3] == t[3]
        first_index(s)
        assert (s[2]+2*s[3])**3 >= 27*s[3]**2*s[0]
        assert s[2]**2 >= s[1]*s[3]
        # Arbitrary partition mixtures need not be independent edge measures.
    print("First and second three-trial comparisons passed on 300 mixtures")
    edges = list(product(range(3), range(3, 7)))
    cuts = [cut_values(edges, 7, a, b) for a, b in ((0, 3), (3, 4))]
    for _ in range(36):
        w = numerators([rng.randrange(13) for _ in edges])
        for v in cuts:
            s = tails(w, v)
            check(s)
            if v is cuts[1]:
                first_index(s)
            else:
                poisson_first(s)
                z = tails(w, [v[x & ~1] for x in range(len(v))])
                assert z[3] == 0
                poisson_first(z)
    print("K(3,4) independent edge laws passed", 2*36, "checks over 4096 masks each, including first-index tests")


if __name__ == "__main__":
    main()
