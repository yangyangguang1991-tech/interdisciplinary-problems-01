"""Independent labelled count and direct spot checks. No generator imports."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import struct
import sys

T = range(4)
V = range(4, 10)
pairs = ((0, 2), (0, 3), (1, 2), (1, 3))
tags = [p for p in permutations(T) if (p[0]^p[1]) == 1]
swaps = list(permutations(V))


def valid(cnt, n):
    return n <= 14 and sum(max(0, 2-c) for c in cnt) <= 28-2*n


@lru_cache(None)
def tagcodes(cnt, n):
    return tuple(i for i in range(81)
                 if tagcheck(cnt, n, [p for j, p in enumerate(pairs) if i//3**j % 3]))


def tagcheck(cnt, n, extra):
    x = list(cnt)
    for a, b in extra:
        x[a] += 1
        x[b] += 1
    return valid(x, n + len(extra))


@lru_cache(None)
def count(degs, term, core):
    # No isomorphism pruning. Reorder the four counts only for the DP
    # of rows (the extension count for a row is computed separately).
    k = sum(term)
    if k + 2*core > 20 or k+core > 14:
        return 0
    if not degs:
        return int(valid(term, core + k))
    total = 0
    for m in range(max(0, 3-degs[0]), 5):
        for subset in combinations(T, m):
            v = tuple(sorted(x+(j in subset) for j, x in enumerate(term)))
            total += count(degs[1:], v, core)
    return total


def labelled():
    hist = Counter()
    for k in range(16):
        for E in combinations(combinations(V, 2), k):
            ds = tuple(sorted(sum(i in e for e in E) for i in V))
            hist[ds, k] += 1
    return sum(v*count(ds, (0,)*4, k) for (ds, k), v in hist.items())


@lru_cache(None)
def canon(core):
    images = {}
    for p in swaps:
        C = tuple(sorted(tuple(sorted((p[a-4], p[b-4]))) for a, b in core))
        images.setdefault(C, []).append(p)
    c = min(images)
    return c, images[c]


def audit(row, seen):
    n = row[0]
    E = [divmod(k, 10) for k in row[1:n+1]]
    assert len(set(E)) == n and all(0 <= a < b < 10 and b >= 4 for a, b in E)
    deg = [sum(i in e for e in E) for i in range(10)]
    assert min(deg[4:]) >= 3 and sum(deg[4:]) <= 20
    codes = tagcodes(tuple(deg[:4]), n)
    assert codes and tuple(sorted(row[n+1:])) == codes and 0 in codes
    c, P = canon(tuple(sorted((a, b) for a, b in E if a >= 4)))
    arms = [(a, b-4) for a, b in E if a < 4]
    images = {sum(1 << (6*t[a]+p[b]-4) for a, b in arms) for p in P for t in tags}
    key = c, min(images)
    assert key not in seen
    seen.add(key)
    return len(images)*(720//len(P))


def sample(E):
    # Explicit union of component bit sets. No types or shared state.
    cl = [1 << i for i in range(10)]
    for i, j in E:
        A = cl[i] | cl[j]
        for k in range(10):
            if A >> k & 1:
                cl[k] = A
    x, y = cl[0] == cl[1], cl[2] == cl[3]
    j = not x and set(cl[:2]) == set(cl[2:4])
    return int(x), int(y), int(j), len(set(cl))


def direct(row):
    n = row[0]
    code = row[n+1]
    fixed = [e for i, e in enumerate(pairs) if code//3**i % 3 == 2]
    ed = [divmod(k, 10) for k in row[1:n+1]]
    ed += [e for i, e in enumerate(pairs) if code//3**i % 3 == 1]
    coef = [[0]*4 for _ in range(22)]
    vals = Counter()
    for colors in product((0, 1), repeat=len(ed)):
        A, B = [sample(fixed + [e for e, c in zip(ed, colors) if c == i]) for i in (0, 1)]
        vals[A, B] += 1
    for ((X, Y, I, k), (xx, yy, ii, kk)), num in vals.items():
        d = 20-k-kk
        for j in range(d+1):
            f = 2*num*comb(d, j)
            for i, (a, b, bb) in enumerate(((X, Y, yy), (Y, X, xx))):
                coef[j][i] += f*a*(b-bb-ii)
                coef[j][2+i] += f*2*I
                coef[j+1][2+i] += f*(2*I-a*(b-bb+ii))
    assert min(map(min, coef)) >= 0
    return b''.join(struct.pack('<4q', *r) for r in coef)


def main():
    assert __debug__, 'Do not disable assertions.'
    rows = [list(map(int, r.split())) for r in Path(sys.argv[1] if len(sys.argv)>1
             else Path(__file__).with_name('all45.txt')).read_text('ascii').splitlines()]
    seen = set()
    mass = sum(audit(r, seen) for r in rows)
    total = labelled()
    print('unique', len(seen), 'orbit sum', mass, 'labelled DP', total, flush=True)
    assert mass == total
    subset = []
    for i, row in enumerate(rows[::347]):
        n = row[0]
        opts = sorted(row[n+1:], key=lambda c: (sum(c//3**k % 3 == 1 for k in T), c))
        subset.append(row[:n+1]+[opts[-1-i%min(3, len(opts))]])
    if len(sys.argv)>2:
        Path(sys.argv[2]).write_bytes((''.join(' '.join(map(str, r))+'\n' for r in subset)).encode())
    digest = sha256(b''.join(map(direct, subset))).hexdigest()
    assert digest == '0830c8b8341ff8259611603f84ae0719261a5fd40e1caacec3e56b778adb4e4c'
    print('direct samples', len(subset), 'sha256', digest)


if __name__ == '__main__':
    main()
