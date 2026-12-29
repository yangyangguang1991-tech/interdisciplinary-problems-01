"""Exact coefficient test for the twelve-edge flow comparison.

Run python twelve.py with NumPy. No external data and no floating point.
"""
from itertools import product
from math import comb, isqrt, prod

import numpy as np


def binomial():
    # R = odds polynomial for Y*T with the initial z^3 removed.
    r = [comb(12, k + 3) for k in range(10)] + [0]
    for k in range(10, 0, -1):
        r[k] += 12 * r[k - 1]
    q = [0] + r + [0] * 9
    s = [0] * 21
    for i, a in enumerate(r):
        for j, b in enumerate(r):
            s[i + j] += a * b
    slack = [6 * s[k] - 66 ** 3 * comb(12, k) - 4 * 66 ** 2 * q[k]
             for k in range(21)]
    assert min(slack) > 0
    print("Binomial slack at degrees 0 to 20:", *slack)


def primes():
    # Each transform length is 5, 9 or 13.
    step = 5 * 9 * 13
    a = 10**7 // step
    while True:
        p = step * a + 1
        if all(p % d for d in range(2, isqrt(p) + 1)):
            yield p
        a += 1


def matrix(n, p, inverse):
    for g in range(2, p):
        w = pow(g, (p - 1) // n, p)
        if all(pow(w, i, p) != 1 for i in range(1, n)):
            break
    else:
        raise AssertionError("No primitive root")
    assert pow(w, n, p) == 1
    if inverse:
        w = pow(w, -1, p)
    a = pow(n, -1, p) if inverse else 1
    return np.array([[a * pow(w, i * j, p) % p for i in range(n)]
                     for j in range(n)], dtype=np.int64)


def transform(arr, p, inverse=False):
    for axis, n in enumerate(arr.shape):
        m = matrix(n, p, inverse)
        x = np.moveaxis(arr, axis, -1)
        arr = np.moveaxis((x @ m) % p, -1, axis)
    return arr


def coefficients(groups, p):
    """Use integer arithmetic modulo p. Each transform axis is zero padded."""
    edges = [(0, 1), (0, 2), (3, 5), (4, 5),
             (1, 3), (1, 4), (2, 3), (2, 4)]
    cuts = [[int(i in side and j not in side) for i, j in edges]
            for pick in product((0, 1), repeat=4)
            for side in [{0} | {i + 1 for i, x in enumerate(pick) if x}]]
    shape = tuple(4 * n + 1 for n in groups)
    a = np.zeros((3,) + shape, dtype=np.int64)
    for b in product(*(range(n + 1) for n in groups)):
        v = min(sum(x * y for x, y in zip(b, cut)) for cut in cuts)
        pos = 0 if v <= 1 else 1 if v == 2 else 2
        a[(pos,) + b] = prod(comb(n, j) for n, j in zip(groups, b))
    assert a.sum() == 4096
    t, d, y = (transform(h, p) for h in a)
    b = (y * t) % p
    return transform(((d * d % p) * ((d * (d + y + t) + 4 * b) % p)
                      - 6 * b * b) % p, p, True)


def exact(groups):
    ps = primes()
    p, q = next(ps), next(ps)
    # Upper bounds on every elementary operation and on reconstructed coefficients.
    assert 20 * q * q < 2**63
    bound = 11 * prod(comb(4 * n, 2 * n) for n in groups)
    assert 2 * bound < p * q
    a = coefficients(groups, p)
    b = coefficients(groups, q)
    c = a + p * (((b - a) * pow(p, -1, q)) % q)
    c[c > p * q // 2] -= p * q
    assert np.max(np.abs(c)) <= bound
    return c


def verify(bundles):
    c = exact(bundles + (1,) * 4)
    negatives = sorted(map(tuple, np.argwhere(c < 0)), key=lambda i: (int(c[i]), i))
    print("Bundles", bundles, "coefficients", c.size, "negative", len(negatives))
    for i in negatives:
        intervals = [[0, 1, -1] if 0 < a < n - 1 else [0]
                     for a, n in zip(i, c.shape)]
        shifts = sorted(product(*intervals), key=lambda x: sum(map(abs, x)))
        m = -int(c[i])
        for delta in shifts[1:]:
            u = tuple(a + b for a, b in zip(i, delta))
            v = tuple(a - b for a, b in zip(i, delta))
            r = min(int(c[u]), (m + 1) // 2)
            if r <= 0:
                continue
            s = (m * m + 4 * r - 1) // (4 * r)
            if c[v] < s:
                continue
            assert 4 * r * s >= m * m
            c[u] -= r
            c[v] -= s
            c[i] += m
            break
        else:
            raise AssertionError(i)
    assert c.min() >= 0
    print("Remaining negative coefficients", int((c < 0).sum()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    binomial()
    for case in ((2, 2, 2, 2), (3, 1, 2, 2), (3, 1, 3, 1)):
        verify(case)
