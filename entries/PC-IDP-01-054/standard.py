"""Test the halving formula and the composite two-block argument using exact integers."""
from itertools import combinations
from math import gcd, comb
from collections import Counter

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def folded_lists(N, n):
    """Every signed set comes from a unique strictly increasing folded list."""
    def grow(seq, bits, first):
        if len(seq) == n:
            yield tuple(seq)
            return
        for x in range(first, N // 2 + 2 - (n - len(seq))):
            new = ((bits << x) & mask) | (bits >> (N - x))
            if not (new & bits):
                yield from grow(seq + [x], bits | new, x + 1)
    mask = (1 << N) - 1
    yield from grow([], 1, 1)


def terminal(seq, M, s):
    while s and M * (1 << (s-1)) in seq:
        nmod = M * (1 << (s-1))
        seq = tuple(x % nmod for x in seq if x != nmod)
        s -= 1
    labels = [x % (1 << s) for x in seq if x % (1 << s)]
    # The surviving zero-label weights have injective sums automatically.
    return s if sorted(x & -x for x in labels) == [1 << i for i in range(s)] else -1


def tabulate(s, k, p):
    L = 1 << k
    M = L + p
    N = (1 << s) * M
    totals = Counter()
    for seq in folded_lists(N, s+k):
        count = 1 << (s+k - int(2*seq[-1] == N))
        totals[terminal(seq, M, s)] += count
    odd = sum(1 << k for _ in folded_lists(M, k))
    base = 2**comb(s, 2) * odd
    assert totals[0] == base * L**s
    for j in range(1, s+1):
        assert totals[j] == base * (M-1) * L**(s-j) * M**(j-1)
    if N <= 26:
        check = Counter()
        for seq in combinations(range(1, N), s+k):
            used = {0}
            for a in seq:
                nxt = {(x + a) % N for x in used}
                if nxt & used:
                    break
                used |= nxt
            else:
                check[terminal(seq, M, s)] += 1
        assert totals == check
    print(s, k, p, N, odd, sum(totals.values()), totals[-1])


def composite(k, u, v):
    p, M = u*v, (1 << k) + u*v
    units = [x for x in range(1, M) if gcd(x, M) == 1]
    seen = Counter()
    def fold(x):
        return min(x % M, -x % M)
    for i in range(1, k):
        if not (p < (1 << i) and 2 * (1 << i)*v < M):
            continue
        digits = [(v if j < i else 1) << j for j in range(k)]
        used = {0}
        for x in digits:
            used |= {(a+x) % M for a in used}
        assert len(used) == 1 << k
        for x in units:
            seq = tuple(sorted(fold(x*b) for b in digits))
            defect = Counter(seq)
            defect.subtract(fold(2*y) for y in seq)
            assert +defect == Counter([fold(x*v), fold(x << i)])
            assert -defect == Counter([fold((x*v) << i), fold(x*p)])
            seen[seq] += 1
    assert seen and max(seen.values()) <= 4
    print(k, u, v, len(seen), max(seen.values()))


if __name__ == "__main__":
    print("level k p modulus odd total nonstandard")
    for level, k, p in [(1,2,1),(1,2,3),(2,2,1),(1,3,3),(1,3,5),
                        (2,2,3),(2,3,1),(3,2,1),(1,4,3),(1,4,5)]:
        tabulate(level, k, p)
    print("k u v distinct_folded_lists maximum_multiplicity")
    for args in [(9,3,3),(10,3,5),(10,5,3),(11,3,9),(12,5,7)]:
        composite(*args)
