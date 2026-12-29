"""Independent red/blue evaluation and an exhaustive two-input audit."""
import itertools as it
from functools import lru_cache
import random
from collections import Counter
from math import comb
import numpy as np
import vertices41
import refine41 as r

V=vertices41.coded()
def entries(j):
    # (red, blue, exponent of t, exponent of b, multiplier)
    data=[]
    def put(x,y,m,k,w):
        data.append((x,y,m,k,w))
        if x!=y:data.append((y,x,m,k,w))
    def unit(c,m,z):
        x,y=c
        if z:
            put(x,y,m,int(y!=4),z)
            if 1<=x<y<=3:put(0,4,m,1,z)
    if j<14:
        unit(r.plain[j],0,1)
    else:
        a,d=V[j-14]
        m=2 if any(x.denominator==2 for x in a) else 1
        put(0,4,0,1,m)
        for e,x,y in zip(vertices41.cols,a,d):
            assert int(x*m)==x*m and int(y*m)==y*m
            unit(e,0,int(m*x))
            unit(e,1,int(m*y))
    return data
ALL=[entries(j) for j in range(130)]
assert max(sum(m*2**u for _,_,_,u,m in L)for L in ALL)<=64

def direct(n,fs,ids):
    @lru_cache(None)
    def state(row):
        g=[{v} for v in range(n)]
        for f,h in zip(fs,row):
            if h==0:continue
            e=set(f)
            if h!=4:e.remove(f[h-1])
            g=[k for k in g if not k&e]+[set.union(*(k for k in g if k&e))]
        a,b,c=(any(set(e)<=s for s in g)for e in ((1,2),(2,0),(0,1)))
        i=4 if a and b else a+2*b+3*c
        return i,n-len(g)-[0,1,1,1,2][i]
    T=Counter()
    for row in it.product(*(ALL[j]for j in ids)):
        x,y,a,d,w=zip(*row)
        i,u=state(x)
        j,v=state(y)
        if i>=j:continue
        z=1
        for m in w:z*=m
        k=sum(a)
        l=sum(d)+u+v
        # u1+u2+all w - (1+2t)D
        if (i,j) in ((0,1),(0,2),(1,4),(2,4)):
            T[k,l+int(j==4)]+=z
        if (i,j)==(0,4):
            T[k,l]-=z
            T[k+1,l]-=2*z
        if 1<=i<j<=3:
            T[k,l]+=2*z
            T[k+1,l]+=2*z
    out=[0]*24
    for (k,l),z in T.items():
        for h in range(l+1):
            out[h+k]+=2*z*comb(l,h)
    while out and out[-1]==0:out.pop()
    return out

def expand(z):
    u=r.small(z)
    return np.stack([sum(c*u[...,i]for i,c in L)for L in r.Q],axis=-1)

def verify_orbits():
    # Enumerate directly with 0,1 queried as a pair and 2 distinguished.
    # No reliance on F1's choice of a representative.
    for n in (3,4,5,6):
        def canonical(fs):
            return min(tuple(sorted(tuple(sorted(z[i] for i in f))for f in fs))
                  for a in [(0,1),(1,0)]
                  for t in it.permutations(range(3,n))
                  for z in [a+(2,)+t])
        if n==3:allsets={((0,1,2),(0,1,2))}
        else:
            allsets={canonical(f) for f in it.combinations(
                     it.combinations(range(n),3),4)
                     if all(sum(v in g for g in f)>=2 for v in range(n))}
        got=[canonical(f) for k,f,h in r.oriented_cases() if k==n and h=='F1']
        assert len(allsets)==len(got) and set(got)==allsets
        print('P12 orbits',n,len(allsets))

def main():
    verify_orbits()
    rng=random.Random(517042)
    tests=0
    for j,(n,fs,what) in enumerate(r.oriented_cases()):
        if what!='F1':continue
        ref=r.p.tensor(n,fs,'P')
        if n==3:
            q=expand(expand(ref))
            assert q.shape==(130,130)
            assert all(all(i>=0 for i in r.p.unpack(x)) for x in q.flat)
            print('unpruned parallel products',q.size)
        draws=[tuple(rng.randrange(130) for _ in fs)for k in range(3)]
        draws.append(tuple(rng.choice([0,1,2,3,5,6,9,14,47,129])for _ in fs))
        for ids in draws:
            x=ref
            for i in ids:
                y=r.small(x)
                x=sum(c*y[...,k] for k,c in r.Q[i])
            digits=r.p.unpack(int(x))
            other=direct(n,fs,ids)
            assert digits==other and min(digits or [0])>=0,(j,ids,digits,other)
            tests+=1
    print('direct products',tests)
if __name__=='__main__':
    if not __debug__:raise ValueError('enable Python assertions')
    main()
