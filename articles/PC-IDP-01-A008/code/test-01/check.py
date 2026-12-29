"""Finite integer checks only. Run beside r27edge.json with Python 3.11+."""
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import json
if not __debug__:
    raise RuntimeError('Run without -O')

@cache
def fac(n):
    out, p = {}, 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out

survey = json.loads(Path(__file__).with_name('r27edge.json').read_text('utf-8-sig'))['survey']
left = set(map(tuple, survey['remaining']))
assert len(left) == survey['count'] == len(survey['remaining']) == 18
good, cuts, checked = set(), 0, 0
for P, Q in combinations(range(2,257),2):
    a, b = fac(P), fac(Q)
    v = {p:(a.get(p,0), b.get(p,0)) for p in a.keys() | b.keys()}
    slopes = {p:Fraction(y,x) if x else 257 for p,(x,y) in v.items()}
    levels = sorted(set(slopes.values()))
    independent = all(P**i != Q**j for i in range(1,9) for j in range(1,9))
    assert independent == (len(levels)>1)
    for t in levels[:-1]:
        U = {p for p in v if slopes[p]<=t}
        V = v.keys()-U
        D, E = prod(p**a[p] for p in U), prod(p**b[p] for p in V)
        low = max(Fraction(v[p][1],a[p]) for p in U)
        high = max(Fraction(v[p][0],b[p]) for p in V)
        assert D>1 and E>1 and gcd(D,E)==1 and low*high<1
        cuts += 1
        checked += (P,Q) in left
        good.add((P,Q))
assert len(good)==32334 and left <= good
print('independent',len(good),'cuts',cuts,'remaining',len(left),'cuts',checked)

@cache
def ram(m):
    # All m-th roots minus all roots of smaller exact orders.
    proper = [ram(d) for d in range(1,m) if m%d == 0]
    return [m*(i==0)-sum(v[i%len(v)] for v in proper) for i in range(m)]

triples = 0
for m in range(1,101):
    rad = prod(fac(m))
    for k,j in product(range(m),repeat=2):
        order = m//gcd(m,j)
        D = gcd(m,rad*gcd(m,k))
        assert (ram(m)[j*k%m]!=0) == (D%order==0)
        triples += 1
print('Ramanujan tests',triples)

tested, vanish = 0, 0
for A,M,r,s in [(1,36,2,2),(2,18,3,2),(3,12,2,3),(6,6,3,3)]:
    n = A*M*2**(r-1)*3**(s-1)*2
    def kill(z):
        f = fac(z)
        return f.get(2,0)%r == f.get(3,0)%s == 0
    # Positive measure with specified frequency support, shifted by one.
    ds = [d for d in range(1,n+1) if n%d==0 and (d==1 or not kill(n//d))]
    mu = [n+1+sum(ram(d)[(x-1)%d] for d in ds) for x in range(n)]
    assert min(mu)>0
    R = ram(M)
    for k in range(M):
        count = 0
        for i,j in product(range(r),range(s)):
            T = 2**i*3**j
            u = [0]*M
            for x,mass in enumerate(mu):
                q,b = divmod((A*T*x)%n,n//M)
                if b==0:
                    u[q] += mass
            assert u[0]==sum(mu[::n//(A*T)]) and sum(u)==sum(mu[::n//(A*T*M)])
            tested += 1
            if any(n//gcd(n,A*T*l) in ds for l in range(k,n,M)):
                continue
            count += 1
            vanish += 1
            assert sum(u[x]*u[y]*R[k*(x-y)%M] for x,y in product(range(M),repeat=2))==0
        if k%(2**fac(M)[2]) and k%(3**fac(M)[3]):
            assert count==1
print('quotient tests',tested,'forced zero orbits',vanish)

runs = 0
for B,a,b,L in [(2,1,2,4),(2,3,2,4),(2,3,4,2),(3,5,2,2)]:
    sites = [2*b*j+i for j in range(L) for i in range(0,b,2)]
    exps = [x+y for x in sites for y in [0,a,b,a+b]]
    assert len(set(exps))==len(exps) and set(x%(2*b) for x in exps)==set(range(2*b))
    S = [sum(d*B**x for d,x in zip(z,sites)) for z in product(range(B),repeat=len(sites))]
    for signs in product([-1,1],repeat=4):
        W = [s*B**e for s,e in zip(signs,[0,a,b,a+b])]
        sums = {sum(x*y for x,y in zip(W,z)) for z in product(S,repeat=4)}
        assert len(sums)==len(S)**4
        step = B**a
        starts = [x for x in sums if x-step not in sums]
        assert len(starts)==step
        assert all(x+j*step in sums for x in starts for j in range(B**(2*b*L-a)))
        runs += 1
print('signed digit constructions',runs,'PASS')
