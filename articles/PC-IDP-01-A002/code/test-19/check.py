"""Finite certificate for eight holes. Python 3.10+ with assertions enabled."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def fibers(b):
    A = [[] for _ in range(8)]
    for s in product((0,1),repeat=len(b)):
        A[dot(s,b)%8].append(s)
    assert all(len(f)==1<<(len(b)-3) for f in A)
    return A


def moments():
    # Signed lengths, with all odd labels normalized to 1 or 3.
    for m,r in [(3,2),(4,1),(4,2)]:
        for a in range(m//2+1):
            b = (1,)*(m-a)+(3,)*a+(2,)*r+(4,)
            V = [tuple(2*t-len(f) for t in map(sum,zip(*f)))
                 for f in fibers(b)]
            assert all(not any(v[:-2]) for v in V)
            if r==2:
                assert all(not v[-2] for v in V)
            def alt(i,j):
                return sum((-1)**t*v[i]*v[j] for t,v in enumerate(V))
            A,B,C = alt(-1,-1),alt(-1,-2),alt(-2,-2)
            if m==3:
                assert all(V[t][-1]==-V[t+4][-1] for t in range(4))
                assert sum((-1)**t*v[-1]**3 for t,v in enumerate(V))==0
            else:
                assert A>0 and B==0
                if C<0:
                    assert C==-4*A
                    for sign in [-1,1]:
                        means = [v[-2]+sign*2*v[-1] for v in V]
                        assert sorted(means[::2])==sorted(means[1::2])
            print('moments',m,r,a,A,B,C)


def pivots(rows,d):
    # Pick d independent rows and invert their matrix over Q.
    piv = []
    for row in rows:
        a = list(map(F,row))
        coeff = [F(int(j==len(piv))) for j in range(d)]
        for i,u,v in piv:
            t = a[i]
            a = [x-t*y for x,y in zip(a,u)]
            coeff = [x-t*y for x,y in zip(coeff,v)]
        if any(a):
            i = next(j for j,z in enumerate(a) if z)
            t = a[i]
            piv.append((i,[z/t for z in a],[z/t for z in coeff]))
            if len(piv)==d:
                break
    assert len(piv)==d
    inv = [None]*d
    for i,u,v in piv[::-1]:
        a = v[:]
        for t,w in zip(u,inv):
            if w is not None:
                a = [x-t*y for x,y in zip(a,w)]
        inv[i] = a
    den = lcm(*(x.denominator for v in inv for x in v))
    return den, [tuple(int(x*den) for x in v) for v in inv]


def chain(b,V,den):
    S = {(x,y) for v,t in zip(V,b) for x,y in [(v,t),(-v,(-t)%8)]}
    for x,y in S:
        if x>0 and y%2 and (2*x,2*y%8) in S and (4*x,4) in S:
            # The unit assertion needs a dyadic rational, not just a chain.
            a = F(x,den)
            if all(not (z & (z-1)) for z in [a.numerator,a.denominator]):
                return True
    return False


def enumerate_nonzero():
    total = ok = 0
    found = set()
    for m,r in [(2,1),(2,2),(3,1)]:
        for a in range(m//2+1):
            b = (1,)*(m-a)+(3,)*a+(2,)*r+(4,)
            d = len(b)
            n = 1<<(d-3)
            fibers0 = fibers(b)
            rows = []
            for f in fibers0:
                sm = tuple(map(sum,zip(*f)))
                rows += [tuple(n*x-y for x,y in zip(s,sm)) for s in f]
            den,inv = pivots(rows,d)
            hits = Counter()
            for j in ([0] if d==4 else range(1,12)):
                base = [0,1] if not j else [0,1,1<<j,1+(1<<j)]
                center = [n*x-sum(base) for x in base]
                target = [x*den for x in center]
                for y in product(center,repeat=d):
                    total += 1
                    V = tuple(dot(row,y) for row in inv)
                    if 0 in V:
                        continue
                    if not all(sorted(dot(row,V) for row in rows[t:t+n])
                               == target for t in range(0,8*n,n)):
                        continue
                    assert chain(b,V,den),(b,j,V,den)
                    key = tuple(sorted(((F(4*x,den*(1<<j)),t)
                                          for x,t in zip(V,b))))
                    for unit in (1,3,5,7):
                        found.add(normalize(key,unit))
                    ok += 1
                    hits[j] += 1
            print('nonzero',m,r,a,sorted(hits.items()))
    print('basis tuples',total,'valid',ok)
    return found


def normalize(pairs,unit=1):
    def orient(v,b):
        b = b*unit%8
        if v<0:
            v,b = -v,(-b)%8
        if not v:
            b = min(b,(-b)%8)
        return (v,b)
    return tuple(sorted(orient(x,t) for x,t in pairs if t%8))


def zero_templates():
    found = set()
    # Extra labels are searched directly. Remove b=0 positions first.
    for lengths,W in [((0,0,1,1,2,4),(1,2,4)),
                      ((0,1,1,2,4),(2,4)),
                      ((0,1,1,2,2,4),(1,2,4)),
                      ((0,1,1,1,2,4),(1,2,4))]:
        def gen(prefix):
            j = len(prefix)
            if j==len(lengths):
                if 4 in prefix and sum(x%2 for x in prefix)>1 and any(x%4==2 for x in prefix):
                    yield prefix
                return
            low = prefix[-1]+1 if j and lengths[j-1]==lengths[j] else 1
            for x in range(low,8 if lengths[j] else 4):
                if x!=4 or 4 not in prefix:
                    yield from gen(prefix+(x,))
        target = sorted(dot(e,W) for e in product((0,1),repeat=len(W)))
        for b in gen(()):
            for f in fibers(b):
                values = sorted(dot(s,lengths) for s in f)
                if [x-values[0] for x in values]!=target:
                    break
            else:
                assert chain(b,lengths,1)
                found.add(normalize(zip(lengths,b)))
    return found


def match():
    moments()
    nonzero = enumerate_nonzero()
    zero = zero_templates()
    assert nonzero.isdisjoint(zero)
    all_found = nonzero | zero
    model = set()
    for key in '001 003 011 012 013 023 033 112 113 123'.split():
        pairs = [(1,1),(2,2),(4,4)]
        pairs += [(int(x)-(1<<j),int(x)) for j,x in enumerate(key)]
        for u in (1,3,5,7):
            model.add(normalize(pairs,u))
    assert model==all_found and len(model)==28
    print('templates nonzero',len(nonzero),'zero',len(zero),'total',len(model))
    for A in sorted(model):
        print('T',' '.join(f'{x}/{t}' for x,t in A))


def verify(n):
    M = 2**(n-3)
    N = 8*M+8
    Q = N//2
    mask = (1 << N)-1

    def folded(a):
        return min(a % N, -a % N)

    def model(key):
        x, y, z = map(int, key)
        return frozenset([1 << j for j in range(n-3)] + [M+x, 2*M+y, 4*M+z])

    def prefixes(S, last, left):
        if not left:
            yield ()
            return
        for d in range(S, last+1):
            if left == 1 or S+d <= last:
                for rest in prefixes(S+d, last, left-1):
                    yield (d,) + rest

    members = {}
    for d in prefixes(0, 3, n):
        assert not any(d[:-3])
        full = tuple((1 << i)+u for i, u in enumerate(d))
        assert Q not in full
        bits = 1
        for a in full:
            assert a < Q
            shift = ((bits << a) & mask) | (bits >> (N-a))
            assert not bits & shift
            bits |= shift
        if sum(x % 2 for x in full) > 1:
            key = ''.join(map(str, d[-3:]))
            assert model(key) == frozenset(full)
            members[key] = model(key)
    assert sorted(members) == '001 003 011 012 013 023 033 112 113 123'.split()
    lookup = {v:k for k,v in members.items()}
    nontriv = {}
    # Every normalized target contains the image of 1. This short
    # list suffices; for n<=11 we also scan every unit independently.
    for key, A in members.items():
        units = range(2, Q) if n <= 11 else set.union(*(set(v) for v in members.values()))-{1}
        for u in units:
            if gcd(u, N) != 1:
                continue
            target = lookup.get(frozenset(folded(a*u) for a in A))
            if target is not None:
                nontriv[key,u] = target
    assert nontriv == {('003',Q-1):'003', ('023',Q-1):'023',
                       ('012',Q//2-1):'012', ('112',Q//2-1):'112',
                       ('013',Q-1):'033', ('033',Q-1):'013'}
    if n <= 11:
        images = {frozenset(folded(a*u) for a in A)
                  for A in members.values() for u in range(1,Q) if gcd(u,N)==1}
        assert len(images) == 7*sum(gcd(u,N)==1 for u in range(1,Q))
    print(n, N, len(members), len(nontriv), 'PASS')


if __name__ == '__main__':
    match()
    for n in range(6, 18):
        verify(n)
    print('PASS')
