"""Internal graphs for the 15-edge proof. No nonstandard packages."""
from itertools import permutations, combinations, product
from functools import lru_cache
from collections import Counter
from math import factorial, comb
from pathlib import Path
import sys, hashlib


def degrees(mask, n, inc):
    return tuple((mask & b).bit_count() for b in inc)


def setup(n):
    es = tuple(combinations(range(n), 2))
    inc = [sum(1 << i for i, e in enumerate(es) if j in e) for j in range(n)]
    return es, inc


@lru_cache(None)
def trans(d):
    groups = [tuple(i for i, k in enumerate(d) if k == b) for b in sorted(set(d))]
    return [sum(p, ()) for p in product(*(permutations(g) for g in groups))]


def cores(n):
    es, inc = setup(n)
    seen = set()
    for m in range(1 << len(es)):
        k = m.bit_count()
        if k < 3*n-15 or k > 11 or m in seen:
            continue
        ds = degrees(m, n, inc)
        if ds != tuple(sorted(ds)) or sum(max(3, x) for x in ds) > min(22, 15+k):
            continue
        choose = [e for i, e in enumerate(es) if m >> i & 1]
        aut = []
        for p in trans(ds):
            bit = sum(1 << es.index(tuple(sorted((p[a], p[b])))) for a, b in choose)
            seen.add(bit)
            if bit == m:
                aut.append(p)
        yield m, ds, aut


def make():
    out = []
    for n in (6, 7):
        count = 0
        core_mass = 0
        for m, d, ps in cores(n):
            row = [n, m, len(ps)] + [sum(v << (3*i) for i, v in enumerate(p)) for p in ps]
            out.append(' '.join(map(str, row))+'\n')
            count += 1
            core_mass += factorial(n)//len(ps)
        print('internal', n, 'types', count, 'labelled', core_mass)
    b = ''.join(out).encode()
    print('sha256', hashlib.sha256(b).hexdigest())
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_bytes(b)


if __name__ == '__main__':
    make()
