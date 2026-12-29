"""Integer checks for the even-to-odd reduction. Run with Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, prod


def split(t):
    s = (t & -t).bit_length() - 1
    return s, t >> s


def folded_sets(n, m):
    # One representative for each independent sign orbit, including m/2.
    mask = (1 << m) - 1
    def visit(bits, A, lo):
        if len(A) == n:
            yield A
            return
        for x in range(lo, m//2 - (n-len(A)) + 2):
            shifted = ((bits << x) & mask) | (bits >> (m-x))
            if not (bits & shifted):
                yield from visit(bits | shifted, A+(x,), x+1)
    yield from visit(1, (), 1)


def standard(A, s, M):
    # Direct recognition. This routine uses no counting formula.
    while s and (M << (s-1)) in A:
        period = M << (s-1)
        A = tuple(x % period for x in A if x != period)
        A = tuple(min(x, period-x) for x in A)
        s -= 1
    if not s:
        return 0
    vals = sorted(split(x)[0] for x in A if x % (1 << s))
    if vals != list(range(s)):
        return -1
    U = [0]
    for x in A:
        if not x % (1 << s):
            U += [(a+x) % M for a in U]
    assert len(U) == len(set(U))
    return s


@lru_cache(None)
def odd_count(k, p):
    return (1 << k)*sum(1 for _ in folded_sets(k, (1 << k)+p))


def phi(m):
    return sum(gcd(i, m) == 1 for i in range(m))


def census(n, t):
    s, p = split(t)
    k = n-s
    L, M, N = 1 << k, (1 << k)+p, (1 << n)+t
    assert k >= 1
    hist = Counter()
    for A in folded_sets(n, N):
        hist[standard(A, s, M)] += 1 << (n-int(N//2 in A))
    C = odd_count(k, p)
    for j in range(s+1):
        extra = 1 if j == 0 else (1 << (j*(j-1)//2))*(M-1)*M**(j-1)
        lifts = prod(L << i for i in range(j, s))
        assert C*extra*lifts == hist[j]
    D = (1 << (s*(s-1)//2))*(L**s+(M-1)*sum(
        L**i*M**(s-1-i) for i in range(s)))
    total = sum(hist.values())
    assert total == D*C+hist[-1]
    if t == 4 and n >= 6:
        assert hist[-1] == (1 << n)*phi(M)
    if t == 6 and n >= 7:
        assert total == (1 << (n-1))*M*phi(M)
    print('census', t, n, C, D*C, hist[-1], total,
          [hist[j] for j in range(s+1)], flush=True)


def sub(A):
    U = [0]
    for x in A:
        U += [a+x for a in U]
    return U


def crt_check(k, p, s):
    # Fixed binary core. Try every ordered extra projection and all CRT lifts.
    R, M = 1 << s, (1 << k)+p
    N = R*M
    core = tuple(1 << i for i in range(k))
    holes = range(1 << k, M)
    def crt(x, b):
        return x + M*((b-x)*pow(M, -1, R) % R)
    stats = Counter()
    for y in product(range(M), repeat=s):
        projections = core+y
        for bits in product(range(R), repeat=k+s):
            stats['trials'] += 1
            A = tuple(crt(a,b) for a,b in zip(projections,bits))
            if N//2 in A:
                continue
            sums = {x % N for x in sub(A)}
            if len(sums) < 1 << (k+s):
                continue
            stats['legal'] += 1
            assert Counter(x % M for x in range(N) if x not in sums) == Counter(
                (h+e) % M for h in holes for e in sub(y))
            if not any(bits[:k]):
                assert sorted(split(x)[0] for x in bits[k:]) == list(range(s))
                stats['standard'] += 1
                continue
            # Verify the stronger collision between u=0 and some u!=0 in (24).
            v = min(split(x)[0] for x in bits[:k] if x)
            I = [a for a,b in zip(core,bits) if (b >> v) & 1]
            const = {(h+x) % M for h in holes for x in sub(I)}
            assert any(const & {(x+e) % M for x in const} for e in sub(y+y)[1:])
            stats['relation'] += 1
    assert stats['legal'] == stats['standard']+stats['relation']
    assert stats['standard'] == prod(range(1,s+1))*(1 << (s*(s-1)//2))*(M-1)*M**(s-1)
    print('lifts', k,p,s, stats['trials'],stats['legal'],stats['standard'],
          stats['relation'], flush=True)


if __name__ == '__main__':
    for t, dims in [(2,[4,5]), (4,[4,5,6]), (6,[5,6,7]), (8,[5,6]),
                    (10,[5,6]), (12,[5,6]), (18,[5,6]), (20,[5]),
                    (24,[5]), (30,[5]), (36,[5])]:
        for n in dims:
            census(n,t)
    for params in [(3,3,1),(4,9,1),(3,3,2),(3,5,2),(2,1,3)]:
        crt_check(*params)
    print('PASS')
