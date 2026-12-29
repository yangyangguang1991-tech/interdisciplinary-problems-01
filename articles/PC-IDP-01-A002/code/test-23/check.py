"""Exact complete standard MUB checks for real cyclic signed vectors in odd degree.
Run python cycle.py 3 5 7 9.  Optional --limit N samples only
the first N representatives of the chirp coefficient under +/- Frobenius.
Only NumPy is required.  All transforms and norms use integer arithmetic.
"""
import argparse
import numpy as np

# z^n = encode(u) with least significant ternary digit the constant term.
PRIMITIVE = {3: 5, 5: 5, 7: 11, 9: 41, 11: 11, 13: 5}


def add(a, b, n):
    c = a * 0
    for j in range(n):
        c = c + ((a % 3 + b % 3) % 3) * 3**j
        a, b = a // 3, b // 3
    return c


def make_field(n):
    q, u = 3**n, PRIMITIVE[n]
    t = np.arange(q, dtype=np.int64)
    correction = (0, u, add(u, u, n))
    xtimes = 3*t % q
    for k in (1, 2):
        sl = slice(k*(q//3), (k+1)*(q//3))
        xtimes[sl] = add(xtimes[sl], correction[k], n)
    E = np.empty(q-1, dtype=np.int64)
    x = 1
    for i in range(q-1):
        E[i], x = x, xtimes[x]
    assert x == 1 and np.array_equal(np.sort(E), t[1:])
    L = np.zeros(q, dtype=np.int64)
    L[E] = t[:-1]
    def mul(a, b):
        return np.where((a == 0) | (b == 0), 0, E[(L[a] + L[b]) % (q-1)])
    trace = t * 0
    for i in range(n):
        v = 0
        for j in range(n):
            v = add(v, int(E[(i * 3**j) % (q-1)]), n)
        assert 0 <= v <= 2
        trace += (t // 3**i % 3) * v
    return t, E, mul, trace % 3


def cyclic_g(t, n, mul):
    a = d = np.ones_like(t)
    b = c = np.zeros_like(t)
    for _ in range(n):
        a, b, c, d = add(mul(a, t), b, n), a, add(mul(c, t), d, n), c
        t = mul(t, mul(t, t))
    g = add(a, d, n)
    assert g.max() <= 2
    return np.where(g == 2, -1, g)


def fft_norm(A, B, n):
    # Each entry is A+B*omega, omega^2=-1-omega.
    for _ in range(n):
        a, b, c = A.reshape(-1, 3).T
        u, v, w = B.reshape(-1, 3).T
        A = np.stack((a+b+c, a-v-c+w, a-b+v-w)).reshape(-1)
        B = np.stack((u+v+w, u+b-v-c, u-b+c-w)).reshape(-1)
    return A*A - A*B + B*B


def check(n, limit=None):
    t, E, mul, trace = make_field(n)
    q, K = len(t), (len(t)+1)//2
    g = cyclic_g(t, n, mul)
    assert np.count_nonzero(g) == K
    assert (g[mul(t, mul(t, t))] == g).all()
    assert (g[mul(2, t)] == -g).all()
    # x -> x^3 and complex conjugation preserve the distribution of norms.
    seen = np.zeros(q, dtype=bool)
    X2 = mul(t, t)
    reps = 0
    for a in range(q):
        if seen[a]:
            continue
        if limit is not None and reps >= limit:
            break
        phase = trace[mul(a, X2)]
        A = np.where(phase == 0, g, np.where(phase == 2, -g, 0))
        B = np.where(phase == 1, g, np.where(phase == 2, -g, 0))
        norms = fft_norm(A, B, n)
        if not (((norms == 0) | (norms == q)).all() and np.count_nonzero(norms) == K):
            raise ArithmeticError((n, a, np.unique(norms, return_counts=True)))
        reps += 1
        z = a
        for _ in range(n):
            seen[z] = seen[mul(2, z)] = True
            z = mul(mul(z, z), z)
    total = np.count_nonzero(seen)
    if limit is None:
        assert total == q
    print(f"n={n} q={q} support={K} primitive={PRIMITIVE[n]} "
          f"representatives={reps} checked_bases={total+1}/{q+1} "
          f"status={'complete' if total == q else 'partial'}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", nargs="*", type=int, default=[3, 5, 7, 9])
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    for n in args.n:
        check(n, args.limit)
