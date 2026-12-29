"""Verify thinning and finite versions of the external-edge sum."""
from fractions import Fraction as F
from itertools import product
from math import prod


def conn(n, edges):
    a = list(range(n))
    for i, j in edges:
        x, y = a[i], a[j]
        a = [x if z == y else z for z in a]
    return tuple(a)


def obs(a):
    i, j, k, l = a
    return (int(i == j), int(k == l), int(i == j and k == l),
            int(i != j and ((i == k and j == l) or (i == l and j == k))))


def test(q, t):
    p = [a for a in product(range(4), repeat=4)
         if all(x <= 1+max(a[:j], default=-1) for j, x in enumerate(a))]
    assert len(p) == 15
    z = sum(range(1, 16))
    base = [F(0)]*4
    thin = base[:]
    for i, a in enumerate(p, 1):
        h = F(i, z)
        v = obs(a)
        base = [x+h*y for x, y in zip(base, v)]
        for mask in product([0, 1], repeat=4):
            w = prod(t if b else 1-t for b in mask)
            b = tuple(x if mask[j] else 4+j for j, x in enumerate(a))
            thin = [x+w*h*y for x, y in zip(thin, obs(b))]
        cross = q ** (len(set(conn(4, [(0, 1), (2, 3)] +
                      [(u, a.index(a[u])) for u in range(4)]))) - len(set(a)))
        assert cross == ((1-(1-q)*v[0])*(1-(1-q)*v[1])-(1-q)*v[3])/q**2
    def measure(r):
        x, y, j, s = r
        return j-x*y, ((1-q)**2*(j-x*y) - (1-q)*s)/q**2
    assert measure(thin) == tuple(t**4*x for x in measure(base))


def pairgroups(q, w):
    major = [(0, 1)]*3 + [(1, 2)]*2 + [(0, 2)]*2
    extra = [(0, 3), (1, 4), (5, 6)]
    e = major + extra
    mass = {}
    for bits in product([0, 1], repeat=len(e)):
        a = conn(7, [b for bit, b in zip(bits, e) if bit])
        v = w**sum(bits) * q**(len(set(a))-7)
        key = tuple(a[i] == a[j] for i, j in [(0, 1), (1, 2), (0, 2)])
        mass[key] = mass.get(key, 0) + v
    expected = {}
    macro = sorted(set(major))
    for bits in product([0, 1], repeat=len(macro)):
        s = [b for bit, b in zip(bits, macro) if bit]
        a = conn(3, s)
        weight = prod((1+w)**major.count(b)-1 for b in s)
        v = weight * q**(len(set(a))-3) * (1+w/q)**len(extra)
        key = (a[0] == a[1], a[1] == a[2], a[0] == a[2])
        expected[key] = expected.get(key, 0) + v
    assert expected == mass and len(mass) == 5
    return 1 << len(e)


total = checks = 0
for q in [F(1, 5), F(2, 3), F(4, 5)]:
    for t in [F(1, 8), F(3, 5), F(4, 7)]:
        test(q, t)
        total += pairgroups(q, t)
        checks += 1
assert (checks, total) == (9, 9216)
print("parameter pairs", checks, "partition-mask cases", 15*16*checks)
print("external sets", total, "connection classes per pair", 5)
