"""Finite integer checks for the fixed-defect counting manuscript (Python 3)."""
from collections import Counter
from itertools import product
from math import gcd


def fold(x, m):
    return min(x % m, -x % m)


def legal(A, m):
    bits, mask = 1, (1 << m) - 1
    for a in A:
        a %= m
        shifted = (bits << a & mask) | (bits >> (m-a))
        if bits & shifted:
            return False
        bits |= shifted
    return True


def census(n):
    M, N = 2**(n-1)+3, 2**n+6
    mask = (1 << N)-1
    units = [u for u in range(1, M) if gcd(u, N) == 1]

    def orbit(A):
        return {tuple(sorted(fold(x*u, N) for x in A)) for u in units}

    seen = set()
    count = Counter()

    def search(bits, first, odds, A):
        if len(A) == n:
            if odds >= 2:
                count[odds] += 1
                seen.add(A)
            return
        for x in range(first, M-(n-len(A))+1):
            moved = (bits << x & mask) | (bits >> (N-x))
            if not bits & moved:
                search(bits | moved, x+1, odds+(x % 2), A+(x,))

    if n <= 6:
        search(1, 1, 0, ())
        all_sets = seen
    else:
        # M prime: any odd weight in this branch normalizes to 1.
        assert all(gcd(i, M) == 1 for i in range(1, M))
        search(3, 2, 1, (1,))
        all_sets = set().union(*(orbit(A) for A in seen))
        assert {A for A in all_sets if 1 in A} == seen
    expected = set()
    for increment in [1, 2]:
        A = [2**i for i in range(n)]
        A[-2] += 1
        A[-1] += increment
        assert legal(A, N)
        expected.update(orbit(A))
    if n == 6:
        extra = [1, 2, 12, 21, 25, 29]
        assert legal(extra, N) and len(orbit(extra)) == 6
        assert not expected.intersection(orbit(extra))
        expected.update(orbit(extra))
    assert expected == all_sets
    assert all(legal(A, N) for A in all_sets)
    hist = Counter(sum(x % 2 for x in A) for A in all_sets)
    print(n, "searched", sorted(count.items()), "folded", sorted(hist.items()))
    return [hist[i] for i in (2, 3, 4)]


def lift_test():
    # N = 2^14+36, M = 4105, two length-7 segments.
    M = 4105
    L = 128
    starts = (1, L)
    W = ((1, 128), (32, -9))
    assert W[0][0]*W[1][1]-W[1][0]*W[0][1] == -M
    for row, lam in zip(W, [1, 32]):
        assert all((w-lam*c) % M == 0 for w, c in zip(row, starts))
    assert max(Counter((x+L*y) % M for x in range(L)
                       for y in range(L)).values()) == 4
    assert 4*3*sum(abs(w) for row in W for w in row) < M
    assert len({tuple(u*x+v*y for u, v in W)
                for x in range(4) for y in range(4)}) == 16
    # Equation (13) as an exact Gaussian-integer group ring product.
    # All real and imaginary parts are integers of modulus at most 16384.
    # The four low digits vary; the other ten CRT coordinates stay fixed.
    seen = set()
    for digits in product(range(4), repeat=4):
        b = list(digits[:2])+[2, 3, 0, 1, 2]+list(digits[2:])+[1, 2, 3, 0, 2]
        coef = [1]+[0]*(M-1)
        for i, bi in enumerate(b):
            a = (1 << i) % M
            phase = (1, 1j, -1, -1j)[bi]
            coef = [x+phase*y for x, y in zip(coef, coef[-a:]+coef[:-a])]
        key = tuple(coef)
        assert key not in seen
        seen.add(key)
    assert len(seen) == 256
    print("group ring", len(seen))


def composite_test():
    tests = 0
    for u, v in [(3, 3), (5, 3), (3, 5), (7, 7)]:
        for k in range(12, 21):
            M = (1 << k)+u*v
            for j in range((k+3)//4, k//3+1):
                A = [(v if i < j else 1) << i for i in range(k)]
                assert legal(A, M)
                S = {fold(x, M) for x in A}
                assert len(S) == k
                assert all(gcd(x, M) == 1 for x in S)
                ends = {x for x in S if fold(2*x, M) not in S}
                assert ends == {v << (j-1), 1 << (k-1)}
                tests += 1
    print("composite cuts", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    assert [census(n) for n in range(3, 8)] == [
        [3, 1, 0], [5, 5, 0], [9, 9, 0], [12, 12, 6], [33, 33, 0]]
    lift_test()
    composite_test()
    print("PASS")
