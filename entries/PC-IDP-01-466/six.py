"""Exact certificates for the two probability lemmas in the matching paper.

Only integer and rational arithmetic is used. Each integer monomial code has
four base-17 digits, one exponent per variable. Total degree is at most 16.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import comb

X = tuple(range(16))
UNIT = tuple(17**i for i in range(4))
CODE = tuple(sum(UNIT[j] for j in range(4) if x >> j & 1) for x in X)
HALVES = (3, 5, 6)
FIBER = {k: tuple(sum(1 << z for z in X if not (z ^ x) & k)
                  for x in X) for k in range(1, 15)}
PERM = tuple(tuple(sum(((i >> j) & 1) << l for l, j in enumerate(p))
                   for i in X) for p in permutations(range(4)))


def pmul(*items):
    v = {0: 1}
    for t in items:
        z = defaultdict(int)
        for i, a in v.items():
            for j, b in t.items():
                z[i+j] += a*b
        v = dict(z)
    return v


def plus(*items):
    z = Counter()
    for d in items:
        z.update(d)
    return dict(z)


def three():
    # Substitute t = v/(1+v), clear B T^2 Z^4.
    a = {0: 1, 1: 1}
    b = {1: 1, 2: 2}
    t = {0: 1, 1: 2, 2: 2}
    y = {0: 1, 1: 2}
    d = {2: 2}
    n, k = pmul({0: 2}, b), pmul({0: 2}, a)
    z = plus(n, k)
    high = plus(pmul(n, n, n, n), pmul({0: 4}, n, n, n, k))
    low = plus(pmul(k, k, k, k), pmul({0: 4}, n, k, k, k))
    r = plus(pmul(t, t, plus(pmul(b, low), pmul(a, high))),
             pmul({0: -1}, z, z, z, z, plus(pmul(b, y, y), pmul(a, d, d))))
    assert [r.get(i, 0) for i in range(3, 12)] == [
        32, 272, 1120, 2848, 4864, 5696, 4480, 2176, 512]
    assert all(3 <= j <= 11 or v == 0 for j, v in r.items())
    print("Three variables. Polynomial from degree 3", *(r[i] for i in range(3, 12)))


def points(mask):
    return tuple(i for i in X if mask >> i & 1)


def generate():
    seen = set()
    for mask in range(1, 65536):
        if mask in seen:
            continue
        if any(not any(i >> j & 1 == a for i in points(mask))
               for j in range(4) for a in range(2)):
            continue
        blocked = [sum(1 << i for i in X if not mask & FIBER[j][i])
                   for j in (3, 5, 6, 9, 10, 12)]
        if 65535 ^ (blocked[0] | blocked[1] | blocked[2] |
                    blocked[3] | blocked[4] | blocked[5]) != mask:
            continue
        bad = ((blocked[0] & blocked[5]) | (blocked[1] & blocked[4])
               | (blocked[2] & blocked[3]))
        if not bad:
            continue
        orb = {sum(1 << (p[x] ^ r) for x in points(mask))
               for p in PERM for r in X}
        assert not (orb & seen) and min(orb) == mask
        seen |= orb
        yield mask, bad, len(orb)


def raw(mask, bad):
    t = {CODE[i]: 1 for i in X}
    a = {CODE[i]: 1 for i in points(mask)}
    d = {CODE[i]: 1+3*((mask >> i) & 1) for i in X if not (bad >> i & 1)}
    return plus(pmul(d, d, d, d), pmul({0: -256}, a, a, a, t))


def digit(i, j):
    return (i // UNIT[j]) % 17


def convert(poly, j, bound):
    z = defaultdict(int)
    for i, value in poly.items():
        if not value:
            continue
        e = digit(i, j)
        h = 4-e if bound else e
        shift = UNIT[j] if bound else UNIT[j-1]-UNIT[j]
        for k in range(h+1):
            z[i+k*shift] += comb(h, k)*value
    return z


def pay(v):
    # Spend positive monomials on an exact weighted square.
    positive = [i for i, a in v.items() if a > 0]
    tasks = []
    for i, a in v.items():
        if a >= 0:
            continue
        pairs = [j for j in positive if j < i and v.get(2*i-j, 0) > 0
                 and all(digit(j, l)+digit(2*i-j, l) == 2*digit(i, l)
                         for l in range(4))]
        pairs.sort(key=lambda j: (-min(v[j], v[2*i-j]), j))
        tasks.append((len(pairs), i, pairs))
    used = 0
    for _, i, pairs in sorted(tasks):
        for j in pairs:
            k = 2*i-j
            if not v[j] or not v[k]:
                continue
            ratio = Fraction(1)
            while v[j] > 2*ratio*ratio*v[k]:
                ratio *= 2
            while 2*v[j] < ratio*ratio*v[k]:
                ratio /= 2
            h = min(Fraction(-v[i], 2), v[j]/ratio, v[k]*ratio)
            assert h > 0 and ratio > 0
            v[j] -= h*ratio
            v[k] -= h/ratio
            v[i] += 2*h
            used += 1
            if not v[i]:
                break
    assert min(v.values()) >= 0
    return used


def sectors(mask, bad):
    poly = raw(mask, bad)
    stat = Counter()
    # Complementing any coordinates inverts the corresponding odds.
    for r in X:
        q = {sum((4-digit(i, j) if r >> j & 1 else digit(i, j))*UNIT[j]
                 for j in range(4)): c for i, c in poly.items() if c}
        for j in range(4):
            q = convert(q, j, True)
        if min(q.values()) >= 0:
            stat["direct"] += 24
            continue
        # Substitute the sorted odds parameters by their partial sums.
        for p in permutations(range(4)):
            w = {sum(digit(i, l)*UNIT[j] for j, l in enumerate(p)): c
                 for i, c in q.items() if c}
            for j in (3, 2, 1):
                w = convert(w, j, False)
            if min(w.values()) >= 0:
                stat["ordered"] += 1
            else:
                stat["squares"] += 1
                stat["terms"] += pay(w)
    assert stat["direct"]+stat["ordered"]+stat["squares"] == 384
    return stat


def four():
    count = 0
    total = 0
    stat = Counter()
    analytic = []
    for mask, bad, size in generate():
        count += 1
        total += size
        if any(all((mask & FIBER[k][i]) == 0 and
                   (mask & FIBER[15-k][i]) == 0 for i in points(bad))
               for k in HALVES):
            analytic.append(mask)
        elif mask == 399:
            assert points(mask) == (0, 1, 2, 3, 7, 8)
            assert points(bad) == (13, 14)
        else:
            print("Testing", mask, bad, flush=True)
            stat.update(sectors(mask, bad))
    print("Four variables. Closed masks", total, "symmetry classes", count)
    print("One fixed partition", *analytic)
    print("Exceptional analytic case", 399)
    print("Polynomial sectors", sorted(stat.items()))
    assert (total, count) == (2692, 22)
    assert (stat['direct'], stat['ordered'], stat['squares'], stat['terms']) == (2352, 686, 34, 246)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    three()
    four()
