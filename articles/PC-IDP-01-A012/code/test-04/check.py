"""Independent vertex search, direct colour enumeration, and witness checks."""
from fractions import Fraction as Q
import itertools as it
from math import comb
from collections import Counter
from functools import lru_cache
import random
import proof40 as ref

def vertices():
    # Columns of the 3 by 9 incidence matrix, singleton columns twice.
    C=[(0,1),(0,2),(0,3),(1,4),(2,4),(3,4),(1,2),(1,3),(2,3)]
    R={1,2,3}
    V=set()
    for k in (1,2,3):
        P=[(p,(-1)**sum(u>v for i,u in enumerate(p) for v in p[i+1:]))
           for p in it.permutations(range(k))]
        for cols in it.combinations(C,k):
            for rows in it.combinations(R,k):
                def det(replace):
                    return sum(sign for p,sign in P if all(
                        p[j]==replace or i in cols[p[j]] for j,i in enumerate(rows)))
                d=det(-1)
                if not d:continue
                w=[Q(det(j),d) for j in range(k)]
                if min(w)>0 and all(sum(v for c,v in zip(cols,w) if i in c)>=1 for i in R):
                    V.add(tuple(sorted(zip(cols,w))))
    normalize=lambda n,L:tuple(sorted((tuple(sorted(c)),Q(1,n)) for c in L))
    assert len(V)==18 and V=={normalize(n,L)for n,L in ref.covers()}
    assert sorted([i for i in V if any(a.denominator>1 for c,a in i)])==[
        (((1,2),Q(1,2)),((1,3),Q(1,2)),((2,3),Q(1,2)))]
    print('exact cover vertices',len(V),flush=True)

def matrix(j,simple):
    # entries (red code, blue code, exponent of t, exponent of b)
    v=[]
    def add(u,w,h=0,k=0):
        v.append((u,w,h,k))
        if u!=w:v.append((w,u,h,k))
    p=[(i,m)for i in range(5)for m in range(i,5)if (i,m)!=(0,4)]
    if j<14:
        x,y=p[j];add(x,y)
        if 0<x<y<4:add(0,4)
    elif simple:
        add(0,4)
        for i in (1,2,3):
            if j==14:add(i,4)
            else:add(0,i,0,1)
    else:
        d,L=list(ref.covers())[j-14];e=int(any(4 in c for c in L))
        for _ in range(d):add(0,4,0,e)
        for x,y in L:
            add(x,y,1,e-int(4 in (x,y)))
            if {x,y}<={1,2,3}:add(0,4,1,e)
    return v

def check(n,F,kind,indices,small=()):
    @lru_cache(None)
    def part(seq):
        c=[{i} for i in range(n)]
        for f,r in zip(F,seq):
            if r:
                U={v for k,v in enumerate(f,1)if k!=r}
                c0=[z for z in c if z.isdisjoint(U)]
                c=c0+[set.union(*(z for z in c if not z.isdisjoint(U)))]
        a,d,e=[any({i,j}<=s for s in c) for i,j in [(1,2),(0,2),(0,1)]]
        typ=4 if a and d else int(a)+2*d+3*e
        m=any({2,3}<=s for s in c)
        cross=any(s&set(range(4)) in ({0,2},{0,3})for s in c) and any(
              s&set(range(4)) in ({1,3},{1,2})for s in c)
        return n-len(c),typ,e,m,cross
    co=Counter()
    for z in it.product(*(matrix(v,k in small)for k,v in enumerate(indices))):
        a,d,h,k=zip(*z);p,i,x,u,y=part(a);q,j,X,U,Y=part(d)
        e=sum(h);l=sum(k)+p+q
        def put(m,u=0,v=0):
            if m:co[e+u,l+v]+=m
        if kind in ('D','F1'):
            l-=int(i!=0)+int(j!=0)+int(i==4)+int(j==4)
            D=int(i==0 and j==4)-int(0<i<j<4)
            if kind=='D':put(D)
            else:
                put(-D,1)
                if (i,j) in ((0,1),(1,2),(1,3)):put(1)
                if (i,j)==(1,4):put(1,0,1)
        else:
            l-=2
            if kind=='L':put(x*(u-U-Y))
            else:
                put(2*y,0,1)
                put(-x*(u-U+Y),1)
    digits=[0]*24
    for (h,k),m in co.items():
        assert k>=0
        for j in range(k+1):digits[h+j]+=2*m*comb(k,j)
    while digits and digits[-1]==0:digits.pop()
    return digits

def main():
    vertices()
    rng=random.Random(173920)
    jobs=list(ref.cases());assert len(jobs)==108
    jobs.append((4,((1,2,3),(0,2,3)),'H'))
    matches=0
    for a,(n,F,h) in enumerate(jobs):
        z=ref.tensor(n,F,h)
        paths=[(tuple(rng.randrange(32)for f in F),())for _ in range(5)]
        if a==85:
            paths.append(((5,14,14,14),()))
            for S in it.combinations(range(4),2):
                paths.append((tuple((14+k%2 if k in S else 31)for k in range(4)),S))
        if h=='H':paths.append(((14,14),()))
        for ix,S in paths:
            v=z
            for k,i in enumerate(ix):v=ref.trans(v,k in S)[...,i]
            e=ref.unpack(int(v))
            r=check(n,F,h,ix,S)
            assert r==e,(a,ix,e,r)
            matches+=1
            if any(x<0 for x in e):assert a in (85,108) and not S
    print('polynomials cross-checked',matches)
    print('special L',check(6,jobs[85][1],'L',(5,14,14,14)))
    print('two-face H',check(4,jobs[108][1],'H',(14,14)))
if __name__=='__main__':
    main()
