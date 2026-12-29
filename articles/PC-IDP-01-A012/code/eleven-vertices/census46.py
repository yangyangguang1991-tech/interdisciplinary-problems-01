"""Independent labelled counts for the two 15-edge tables."""
from itertools import permutations, combinations
from math import factorial
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys

terminals = range(4)
extra = tuple(combinations(terminals, 2))


def histogram(n):
    # Assign labelled degrees by exposing all neighbours of the first vertex.
    # Equal remainders are interchangeable; labelled multiplicities are retained.
    counts = Counter({(0,)*n: 1})
    for size in range(n, 0, -1):
        new = Counter()
        for state, mult in counts.items():
            fixed, free = state[:n-size], state[n-size:]
            for mask in range(1 << (size-1)):
                tail = tuple(sorted(x+((mask>>j)&1) for j, x in enumerate(free[1:])))
                head = tuple(sorted(fixed+(free[0]+mask.bit_count(),)))
                if sum(max(3, v) for v in head+tail) <= 22:
                    new[head+tail] += mult
        counts = new
    return {d:k for d,k in counts.items() if sum(max(3,x) for x in d) <= 15 + sum(d)//2}


def verify(recs, n):
    edge = tuple(combinations(range(n), 2))
    images = set()
    counts = Counter()
    for mask, enc in recs:
        E = [e for j, e in enumerate(edge) if mask >> j & 1]
        d = tuple(sorted(sum(i in e for e in E) for i in range(n)))
        assert mask == sum(1 << edge.index(e) for e in E)
        pos = {e:1 << j for j,e in enumerate(edge)}
        move = [[0 if a==b else pos[min(a,b),max(a,b)] for a in range(n)] for b in range(n)]
        aut = []
        ident = 1 << len(edge)
        for p in permutations(range(n)):
            value = sum(move[p[i]][p[j]] for i,j in E)
            ident = min(ident,value)
            if value == mask:
                aut.append(sum(z*8**j for j,z in enumerate(p)))
        assert ident not in images and sorted(enc) == sorted(aut)
        images.add(ident)
        counts[d] += factorial(n)//len(aut)
    assert dict(counts) == histogram(n)
    return counts


@lru_cache(None)
def finish(m, deg):
    if sum(max(0, 2-x) for x in deg) > 2*(15-m):
        return 0, 0
    ways = 0
    for k in range(1+min(6, 15-m)):
        for edges in combinations(extra, k):
            deficits = sum(max(0,2-deg[i]-sum(i in e for e in edges)) for i in terminals)
            if deficits <= 2*(15-m-k):
                ways += 2**k
    return 1, ways


@lru_cache(None)
def attach(ds, k, cnt):
    m = k+sum(cnt)
    if m > 15 or 2*k+sum(cnt) > 22:
        return 0, 0
    if not ds:
        return finish(m, cnt)
    g = t = 0
    for N in range(16):
        if ds[0]+N.bit_count() >= 3:
            a, b = attach(ds[1:], k, tuple(sorted(v+((N>>i)&1) for i,v in enumerate(cnt))))
            g += a
            t += b
    return g,t


def main():
    assert __debug__
    file = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('cores46.txt')
    rows = [list(map(int,line.split())) for line in file.read_text('ascii').splitlines()]
    assert all(n in (6,7) and k==len(a) for n,m,k,*a in rows)
    for n, target in [(6,(1018881414,9744137498)),(7,(562672600,2285606680))]:
        recs = [(m,a) for t,m,k,*a in rows if n==t]
        counts = verify(recs,n)
        small = total = 0
        for ds,v in counts.items():
            a,b = attach(ds,sum(ds)//2,(0,)*4)
            small += a*v
            total += b*v
        print('interior', n, 'classes', len(recs), 'labelled cores', sum(counts.values()))
        print('labelled graphs', small, 'labelled exponent patterns', total)
        assert (small,total)==target


if __name__=='__main__':
    main()
