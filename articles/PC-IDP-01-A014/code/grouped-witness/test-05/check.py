"""Check the two-probe formula directly on the 15-edge eight-vertex base."""
from fractions import Fraction as F

groups = [([0, 1], [3, 4, 5]), ([2], [3, 4, 5]), ([6], [0, 1]),
          ([6], [2]), ([7], [3, 4, 5])]
values = [3361440, 7829674, 53583, 1531163, 119260]
e = [(i, j, v) for (x, y), v in zip(groups, values) for i in x for j in y]
assert len(e) == 15


def merge(a, i, j):
    x, y = a[i], a[j]
    return tuple(x if k == y else k for k in a)


def rows(a, k, w):
    if k == len(e):
        yield a, w
        return
    i, j, v = e[k]
    yield from rows(a, k+1, w*10**8)
    yield from rows(merge(a, i, j), k+1, w*v)


for num in (100000, 112075):
    den = 10**10
    q = F(num, den)
    z = [0]*4
    pa = pb = both = cross = count = 0
    scale = [num**k * den**(8-k) for k in range(9)]
    for a, w in rows(tuple(range(8)), 0, 1):
        count += 1
        b = merge(a, 0, 1)
        c = merge(a, 6, 7)
        d = merge(b, 6, 7)
        for j, t in enumerate((a, b, c, d)):
            z[j] += w*scale[len(set(t))]
        v = w*scale[len(set(a))]
        i, j, k, l = a[0], a[1], a[6], a[7]
        pa += v*(i == j)
        pb += v*(k == l)
        both += v*(i == j and k == l)
        cross += v*(i != j and {i, j} == {k, l})
    assert count == 32768
    K = F(both*z[0]-pa*pb, z[0]**2)
    X = F(cross, z[0])
    D = ((1-q)**2*K-(1-q)*X)/q**2
    assert D == F(z[3]*z[0]-z[1]*z[2], z[0]**2) > 0
    print("q", q, "states", count, "K", float(K), "cross", float(X))
    print("D", D.numerator, "/", D.denominator)
    for x, y in [(F(1), F(1)), (F(3, 17), F(2, 5)), (F(1, 1000), F(1, 1000))]:
        Z = z[0]+x*z[1]+y*z[2]+x*y*z[3]
        cov = x*y*z[3]/Z-(x*z[1]+x*y*z[3])*(y*z[2]+x*y*z[3])/Z**2
        assert cov == x*y*D/(Z/z[0])**2 > 0
    print("edge covariance identities", 3, "D approx", float(D))
