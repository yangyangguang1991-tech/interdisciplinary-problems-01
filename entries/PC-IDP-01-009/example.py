"""Integer certificates for the sharp maximum and the preceding dimension."""
from itertools import combinations
from math import gcd


def bits(a):
    x = 1
    for w in a:
        y = x << w
        if x & y:
            return 0
        x |= y
    return x


def cases(r, m):
    n = 2*r
    h, size = 1 << r, 1 << m
    seen = bad = 0
    for a in combinations(range(1, size//2), m):
        c = 1+sum(a)-size
        if c < 0 or c > h:
            continue
        x = bits(a)
        if not x:
            continue
        seen += 1
        pair = 0
        for j in range(x.bit_length()):
            if x >> j & 1:
                pair |= x << j
        e = 0
        while e < c and pair >> (c-1-e) & 1:
            e += 1
        if e and c+((1 << (n-m))-1)*e <= h:
            bad += 1
    print("Prefix", r, m, "survivors and violations", seen, bad)
    assert not bad
    return seen


def census(n):
    # Enumerate with a fixed total upper bound. No peeling is used.
    size = 1 << n
    answer = [0]*5
    def rec(q, total, smallest, sums):
        if not q:
            if 0 <= total-size+1 <= 4:
                answer[total-size+1] += 1
            return
        limit = (size+3-total-q*(q-1)//2)//q
        start = max(smallest, size-1-total) if q == 1 else smallest
        for w in range(start, limit+1):
            shifted = sums << w
            if not sums & shifted:
                rec(q-1, total+w, w+1, sums | shifted)
    rec(n, 0, 1, 1)
    print("Dimensions and counts", n, answer)
    assert answer == [1, 1, 3, 2, 5 if n == 3 else 7]


def signed_orbits(r):
    h = 1 << r
    m = h+1
    seen = set()
    accepted = set()
    for i in range(1, 1+h//2):
        if i in seen or gcd(i, m) > 1:
            continue
        a = []
        v = i
        for _ in range(r):
            a.append(v)
            seen.add(v)
            v = min(2*v, m-2*v)
        assert v == i and len(set(a)) == r
        if 2*sum(a) <= 3*h:
            accepted.add(min(a))
    assert accepted == ({1, 3} if r % 2 == 0 else {1})
    return len(seen)


def extra_sets(r):
    h = 1 << r
    binary = [1 << i for i in range(r-2)]
    choices = [(h, binary+[h//2, 3*h//4+1])]
    if r % 2 == 0 and r >= 6:
        choices.append((h-3, sorted([3*a for a in binary]+[h//4+1, h//2-1])))
    for goal, a in choices:
        x = bits(a)
        assert x and not x & (x << (h+1))
        full = a+[(1 << (r+j))+(1 << j) for j in range(r-1)]
        assert full == sorted(set(full))
        assert sum(full)+1 == (1 << (2*r-1))+goal
        assert bits(full)
        for k in range(2*r):
            if len(set(w & -w for w in full[:k] if (w & -w) < 1 << k)) != k:
                continue
            d = [w-(1 << j) for j, w in enumerate(full[k:], k)]
            # In the construction any possible early cut has a binary core.
            if all(j > 0 for j in d):
                assert full[:k] == [1 << j for j in range(k)]
                assert any(x < sum(d[:j]) for j, x in enumerate(d))
    return len(choices)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for j in range(3, 7):
        census(j)
    assert [cases(r, m) for r in (3, 4) for m in (r+1, r+2)] == [1, 0, 7, 0]
    print("Least residues in the orbit check", sum(signed_orbits(r) for r in range(6, 19)))
    print("Strict excess witnesses", sum(extra_sets(r) for r in range(3, 12)))
