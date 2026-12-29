"""Compare the rank-minor certificate with exact two-replica polynomials."""
from itertools import combinations
from collections import Counter


def xor_rank(values):
    span = {0}
    for x in values:
        span |= {x ^ y for y in span}
    return len(span).bit_length() - 1


def examples():
    for n, r in ((4, 2), (5, 2), (6, 3)):
        yield f'U{r},{n}', n, lambda A: min(r, len(A))
    yield 'Fano', 7, lambda A: xor_rank([a+1 for a in A])
    G = [(1 << i) | (1 << j) for i, j in combinations(range(4), 2)]
    yield 'K4', 6, lambda A: xor_rank([G[a] for a in A])
    bad = [frozenset((2*i, 2*i+1, 2*j, 2*j+1))
           for i, j in combinations(range(4), 2) if (i, j) != (2, 3)]
    yield 'Vamos', 8, lambda A: min(len(A), 4) - (A in bad)


def subsets(s):
    v = s
    while True:
        yield v
        if not v:
            return
        v = (v-1) & s


def check(n, rank, a, d):
    m = n-2
    E = (1 << m)-1
    masks = range(E+1)
    powers = [a**i * d**(m-i) for i in range(m+1)]
    corners = minimal = mixed = 0
    for e, f in combinations(range(n), 2):
        host = [i for i in range(n) if i not in (e, f)]
        R = []
        X, Y, I = [], [], []
        for s in masks:
            A = frozenset(x for j, x in enumerate(host) if s >> j & 1)
            k = rank(A)
            R.append(k)
            X.append(int(rank(A | {e}) == k))
            Y.append(int(rank(A | {f}) == k))
            I.append(int(not (X[-1] or Y[-1]) and rank(A | {e, f}) == k+1))
        nu = [s.bit_count()-R[s] for s in masks]
        z = [powers[r] for r in nu]
        N, P = Counter(), Counter()
        # Ternary exponents encoded as (twice, once).
        for s in masks:
            for t in masks:
                key = s & t, s ^ t
                N[key] += z[s]*z[t]*X[s]*(Y[s]-Y[t])
                P[key] += z[s]*z[t]*I[s]
        D = {k: d*P[k] - (d-a)*N[k] for k in N}
        for S in masks:
            corners += 1
            active = [any(I[(S & ~J) | k] for k in subsets(J)) for J in masks]
            span = [active[J] and X[S | J] and Y[S | J] for J in masks]
            for label, poly, ok in (('N', N, span), ('P', P, active), ('D', D, active)):
                actual = set()
                for (twice, once), value in poly.items():
                    if value:
                        supp = (S ^ twice) | once
                        assert ok[supp]
                        actual.add(supp)
                mins = {J for J in masks if ok[J] and
                        all(not ok[J ^ i] for i in [1 << j for j in range(m)] if J & i)}
                found = {J for J in actual if not any(K != J and K in actual for K in subsets(J))}
                assert mins == found
                for J in mins:
                    minimal += 1
                    B, A0 = J & S, S & ~J
                    b = B.bit_count()
                    k = R[S] - R[A0]
                    if b:
                        mixed += 1
                        assert 1 <= k <= b
                        assert all(not active[J ^ (1 << j)] for j in range(m) if J >> j & 1)
                        assert span[J]
                    vals = [0] if not b else {'N': range(b-k, b), 'P': [b-k], 'D': [b]}[label]
                    expect = sum(a**(2*nu[A0]+v)*d**(2*m-2*nu[A0]-v) for v in vals)
                    if label == 'D':
                        expect *= d
                    assert poly[A0, J] == expect
    return corners, minimal, mixed


if __name__ == '__main__':
    assert __debug__, 'Do not disable assertions.'
    counts = Counter()
    for name, n, rank in examples():
        for a, d in ((2, 5), (3, 4)):
            c, l, m = check(n, rank, a, d)
            print(name, a, d, 'corners', c, 'terms', l, 'mixed', m)
            counts.update(corners=c, terms=l, mixed=m)
    print('OK', dict(counts))
    assert counts==Counter(corners=6096,terms=65684,mixed=32784)
