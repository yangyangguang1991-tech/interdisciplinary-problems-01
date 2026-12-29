"""Exact finite checks accompanying the window argument. Standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, combinations, permutations
from math import gcd, prod, comb
from pathlib import Path
import json
def check(test):
    if not test: raise AssertionError
def parts(n,a=2):
    if n==0: yield ()
    for i in range(a,n+1):
        for rest in parts(n-i,i): yield (i,)+rest
def split(n,p):
    if n%p: return
    for m in parts(n//p):
        yield tuple(i for i in m for j in range(p))
def refine(rows,p):
    for ways in product(*(list(split(x,p)) for x in rows)):
        yield tuple(sum(ways,()))
def lines(rows):
    for way in product(*(list(parts(x)) for x in rows)):
        yield tuple(sorted(sum(way,())))
# Include all intermediate classes, even when two levels are consecutive.
p16={w for x in split(16,2) for y in refine(x,2) for w in lines(y)}
check(p16=={(2,)*(8-2*i)+(4,)*i for i in range(5)})
p18={w for x in split(18,3) for w in lines(x)}
check(all(set(w)<={2,3,4,6} and (4 not in w or 2 in w) for w in p18))
check({w for x in split(18,3) for y in refine(x,3) for w in lines(y)}=={(2,)*9})
print('fiber partitions',len(p16),len(p18),sum(2 in w and 3 in w for w in p18))
# All 3 x 3 matching patterns and center/length equalities.
M=list(permutations(range(3)))
def connected(a,b):
    edges={tuple(sorted((i,j+3))) for m in (a,b) for i,j in enumerate(m)}
    reach={0}
    for j in range(6):reach |= {v for e in edges if set(e)&reach for v in e}
    return len(reach)==6
pairs=[(a,b) for a in M for b in M if all(x!=y for x,y in zip(a,b))]
check(len(pairs)==12 and all(connected(*v) for v in pairs))
def valuation(n,p):
    if not n:raise ValueError
    a=0
    while n%p==0:a+=1;n//=p
    return a
mix=0
for d in range(1,22,2):
    for a in combinations(range(0,22,2),3):
        z=[(x+(d if i else 0),y+(d if i^(x==y) else 0))
           for x,y,i in product(a,a,range(2))]
        check(len(set(z))==18 and set(z)=={(y,x) for x,y in z})
        s=defaultdict(list)
        for x,y in z:s[x+y].append(x)
        w=[s[2*a[0]+d],s[a[0]+a[1]]]
        check([len(l) for l in w]==[2,2])
        check(valuation(w[0][0]-w[0][1],2)!=valuation(w[1][0]-w[1][1],2))
        mix+=1
print('matching cycles and final mixed layouts',len(pairs),mix)
# Counterexample to naive factorization.
def mul(A,B):
    ret=Counter()
    for (x,y),a in A.items():
        for (i,j),b in B.items():ret[x+i,y+j]+=a*b
    return {k:v for k,v in ret.items() if v}
U={(i,0):1 for i in range(3)}
V={(0,i):1 for i in range(3)}
D={(0,0):1,(1,1):1}
C={(1,0):1,(0,1):1,(2,2):1,(1,1):-2}
for mask in range(8):
    A=C
    for j,f in enumerate((U,V,D)):
        if mask>>j&1:A=mul(A,f)
    if mask<7:check(A[1,3 if mask==3 else 1]<0)
check(set(A.values())=={1})
check([sorted(b for a,b in A if a==x) for x in range(6)]==
    [[1,2,3],[0,2,4],[0,1,2],[0,4,5],[1,3,5],[3,4,5]])
print('negative subproducts 7, final positive terms',len(A))
# 60 weights. A direct nonnegative factor direction must pass through (0,0).
Q=[]
for t in range(5):
    for a in ([0,5] if t%2 else [0,15]):
        for b in ([0,10,20] if t%2 else [0,5,10]):
            Q.append((20+33*t+a-2*b,10+22*t+a-b))
check(len(set(x%30 for x,y in Q))==30)
W=Q+[(x,y+202) for x,y in Q]
out={}
for x,y in W:
    if not x and not y:continue
    d=gcd(x,y);u,v=x//d,y//d
    rows=defaultdict(list)
    for a,b in W:rows[u*b-v*a].append(a if u else b)
    sizes={len(row) for row in rows.values()}
    if gcd(*sizes)>1:
        shapes={tuple((z-min(row))//(u or v) for z in sorted(row))
                for row in rows.values()}
        out[u,v]=(sizes,len(shapes)>1)
        if (u,v)!=(0,1):
            check(all(len({z%len(row) for z in row})==len(row) for row in shapes))
        else:check(shapes=={(0,202)})
check(out=={(1,1):({2},True),(2,1):({3},True),
            (3,2):({5},True),(0,1):({2},False)})
print('directions of 60 weights',sorted(out))
# A global 4-prime example with simultaneous minima and repeated directions.
E=((0,1),(0,2),(0,1,2),(0,1))
dirs=((1,2,0,0),(1,2,0,0),(0,0,1,0),(0,0,0,1))
def add(z,w):return tuple(a+b for a,b in zip(z,w))
labels=list(product(*E))
def step(a):return tuple(sum(u*v for u,v in zip(a,col)) for col in zip(*dirs))
S={a:step(a) for a in labels}
def g(z):
    x,y,i,j=z
    return int(min(z)>=0 and min(x,y//2)%4==3 and i%3==2 and j%2==1)
count=0
for z in product(range(-2,7),range(-2,10),range(-2,5),range(-2,4)):
    good=[a for a in labels if g(add(z,S[a]))]
    check(len(good)==int(min(z)>=0))
    if not good:continue
    for j in range(16):
        check(sum(g(add(z,v)) for a,v in S.items()
                  if all(a[i]==0 for i in range(4) if j>>i&1))
              ==int(all(good[0][i]==0 for i in range(4) if j>>i&1)))
    count+=1
print('multiway labels and projections',count,count*16)
# Extension step at an exact tie on primes 2 and 3, with two other minima.
# The finite thresholds and the window are synthetic.
groups=[{0,1},{0,1},{2},{3}]
def assignments(idx):
    return sorted(set(tuple(v[i] if i in idx else 0 for i in range(4))
                      for v in labels))
def positions(idx,l):
    return list(product(*(range(l) if i in idx else range(1)
                          for i in range(4))))
cnt=0
for mask in range(1,16):
    V0={i for i in range(4) if mask>>i&1};U0=set(range(4))-V0
    J={i for i,d in enumerate(groups) if d<=V0}
    if not J:continue
    R0=assignments(set(range(4))-J)
    B0=assignments(J)
    for k in positions(V0,3):
        # Choose beta using only V coordinates.
        beta=[b for b in B0 if sum(g(add(k,S[add(a,b)])) for a in R0)==1]
        check(len(beta)==1)
        for f in positions(U0,3):
            p0=add(k,f)
            check(sum(g(add(p0,S[add(a,beta[0])])) for a in R0)==1)
            cnt+=1
print('extension label tests',cnt)

# Verify the actual unit-average frequency support in prime powers.
cases=0
for p in (2,3,5,7):
    for l in range(1,4):
        M=p**l
        for t in range(M):
            r=Counter((t*u)%M for u in range(M) if u%p)
            val=M*int(t%M==0)-(M//p)*int(t%(M//p)==0)
            R=[r[i]-(val if i==0 else 0) for i in range(M)]
            check(all(R[i]==R[i%(M//p)] for i in range(M)))
            check(not val or (M//gcd(M,t))<=p)
            cases+=1
print('Ramanujan identities',cases)
# Two- and three-prime frequency averages, first using actual characters.
cases=0
for m in (1,4,6,12,20,30,36,60):
    for n in (1,3,5,7,35,63):
        if gcd(m,n)!=1:continue
        for k in range(n):

            for f in range(m):
                j=(n*f+m*k)%(m*n)
                check(gcd(j,m*n)==gcd(f,m)*gcd(k,n))
                cases+=1
        check(sum(gcd(k,n) for k in range(n))<=n*sum(n%i==0 for i in range(1,n+1)))
        for l in range(1,m+1):
            check(sum(gcd(f,m) for f in range(m) if gcd(f,m)>=l)
                  <=m*sum(m%i==0 for i in range(l,m+1)))
print('CRT frequency checks',cases)
# Small exact checks of reported public examples.
def sums(a,k,m):
    return {sum(v)%m for v in combinations(a,k)}
square={i*i%17 for i in range(1,17)}
AP={frozenset((x+j*d)%17 for j in range(8))
    for x in range(17) for d in range(1,17)}
orbits={frozenset((x+j*d)%17 for j in square)
    for x in range(17) for d in range(1,17)}
eq=set()
for a in combinations(range(17),8):
    b=sums(a,3,17)
    check(len(b)>=16)
    if len(b)==16:eq.add(frozenset(a))
check(AP|orbits==eq and not AP&orbits)
D=(0,1,2,5,6,8,9)
B={37*j for j in range(12)}|{37*j+1 for j in D}
check(sums(D,2,12)==set(range(12))-{0,4})
check(len(B)==19 and len(sums(B,2,444))==34)
check(Fraction(2609805312,6494999995)>Fraction(40181760030,10**11))
print('Z17 checked, AP, squares',comb(17,8),len(AP),len(orbits))
print('Z444 restricted sums',len(sums(B,2,444)),'frequency rounding PASS')
obs=json.loads((Path(__file__).parent/'r28update.json').read_text('utf-8-sig'))['observations']
def recorded(s):
    return next(v for v in obs if s in v['url'] and v.get('sha256'))
for s,file in [('edge/results.json','r28v7.json'),('windows/survey.json','r28v8.json')]:
    from hashlib import sha256
    check(sha256((Path(__file__).parent/file).read_bytes()).hexdigest()==recorded(s)['sha256'])
read=lambda f:json.loads((Path(__file__).parent/f).read_bytes())
a=set(map(tuple,read('r28v7.json')['survey']['remaining']))
b=set(map(tuple,read('r28v8.json')['remaining']))
check(len(a)==18 and len(b)==10 and b<a)
check(a-b=={(3,72),(5,200),(27,72),(72,243),(125,200),(5,150),(125,150),(72,108)})
print('survey v8',sorted(b))
print('PASS finite comparisons only')
