"""Compare integer residue enumeration and simultaneous CRT label constraints."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def direct(s, k, p):
    n, N = k+s, (1 << s)*((1 << k)+p)
    ans = Counter()
    for weights in combinations(range(1, N), n):
        sums = {0}
        for a in weights:
            extra = {(b+a) % N for b in sums}
            if not sums.isdisjoint(extra):
                break
            sums.update(extra)
        else:
            ans[N//2 in weights, sum(a % 2 for a in weights) == 1] += 1
    return ans


def labels(s, k, p):
    n, M, L = k+s, (1 << k)+p, 1 << s
    ans = Counter()
    vec = [d for d in product((-1, 0, 1), repeat=n) if next((v for v in d if v), 0) > 0]
    for row in combinations_with_replacement(range(M), n):
        constraints = [[(j, v) for j, v in enumerate(d) if v] for d in vec
                       if sum(x*y for x, y in zip(row, d)) % M == 0]
        # Strict order within a fiber implements division by the multiplicity factorial.
        repeated = [j for j in range(1, n) if row[j] == row[j-1]]
        for y in product(range(L), repeat=n):
            if any(y[j-1] >= y[j] for j in repeated):
                continue
            if any(sum(y[j]*v for j, v in c) % L == 0 for c in constraints):
                continue
            has_half = any(b == 0 and x == L//2 for b, x in zip(row, y))
            ans[has_half, sum(x % 2 for x in y) == 1] += 1
    return ans


if __name__ == "__main__":
    for j, k, p in ((1, 2, 1), (2, 2, 1), (3, 1, 1), (2, 2, 3), (2, 1, 3)):
        a = direct(j, k, p)
        assert a == labels(j, k, p)
        print("s, k, p, total, neither, half only, odd only, both",
              j, k, p, sum(a.values()), a[False, False], a[True, False],
              a[False, True], a[True, True])
