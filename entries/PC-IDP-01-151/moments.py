"""Direct sums and projected root data, Python 3.11 or later."""
from collections import Counter
from itertools import combinations
from math import isqrt

def splits(a):
    # Choose the smaller normalized factor. The other is forced greedily.
    s = {x-min(a) for x in a}
    n = len(s)
    for d in range(2, isqrt(n)+1):
        if n % d:
            continue
        for tail in combinations(sorted(s-{0}),d-1):
            f = {0,*tail}
            left = s.copy()
            while left:
                y = min(left)
                block = {y+t for t in f}
                if not block <= left:
                    break
                left -= block
            else:
                return True
    return False

def cyclotomic():
    tested = boundary = 0
    for m in range(4,101):
        if all(m % d for d in range(2,isqrt(m)+1)):
            continue
        I = set(range(m))
        j = m-2 if m % 6 == 2 else m-1
        J = (I-{j}) | {m+j}
        assert j % 6 != 1 and {x % m for x in J} == I
        c = Counter(I)
        c.subtract(x+j for x in I)
        c.update(x+j+1 for x in I)
        assert c == Counter(J)
        x,y = sorted(J)[-2:]
        assert 2*(y-x) >= y
        boundary += 2*(y-x) == y
        tested += 1
        if m <= 16:
            assert splits(I) and not splits(J)
    print("Composite sizes and gap equalities",tested,boundary)

def moments():
    tests = exhaust = 0
    for r in range(2,9):
        for L in (1,6,20,35,60):
            E,O = {0},set()
            for i in range(r):
                w = L*3**i
                E,O = E | {w+x for x in O}, O | {w+x for x in E}
            D = max(E|O)
            T = 3*D+1
            a = E | {x+T for x in E}
            b = O | {x+T for x in E}
            assert len(a) == len(b) == 2**r
            for m in range(1,L+1):
                if L % m:
                    continue
                for h in range(r):
                    xsum,ysum = Counter(),Counter()
                    for x in a:
                        xsum[x % m] += x**h
                    for y in b:
                        ysum[y % m] += y**h
                    assert xsum == ysum
                    tests += 1
            assert sum(x**r for x in a) != sum(x**r for x in b)
            if r <= 4:
                assert splits(a) and not splits(b)
                exhaust += 1
    print("Power comparisons and direct searches",tests,exhaust)
if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    cyclotomic()
    moments()
