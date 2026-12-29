"""Two simultaneous interval certificates for fifteen independent activities.

The originally labelled graph is due to Heng Guo. This file builds its
partition polynomials directly and uses only Python integer arithmetic.
"""
from itertools import product
from math import prod
from collections import Counter
if not __debug__:
    raise RuntimeError("Enable assertions")
D = 10**18
base = (33614465914836266,78296897532411714,535832704078626,
        15311663888535275,1192598373591152)
Q = 10**21
lo = 11207554721383137
hi = lo + 1
groups = [list(product((0,1),(3,4,5))), [(2,i) for i in (3,4,5)],
          [(6,0),(6,1)],[(6,2)],[(7,i) for i in (3,4,5)]]
edges = [(e,i) for i,v in enumerate(groups) for e in v]
assert len(set(e for e,i in edges)) == len(edges) == 15

def collect():
    table=Counter()
    for m in range(1<<len(edges)):
        label=list(range(8))
        counts=[0]*5
        def join(a,b):
            u,v=label[a],label[b]
            for i,x in enumerate(label):
                if x==v:label[i]=u
        for j,((s,t),g) in enumerate(edges):
            if m>>j&1:
                join(s,t)
                counts[g]+=1
        k=len(set(label))-1
        dip=int(label[0]!=label[1])
        djp=int(label[6]!=label[7])
        join(0,1)
        both=dip+int(label[6]!=label[7])
        for i,exponent in enumerate((k,k-dip,k-djp,k-both)):
            assert 0<=exponent<=7
            table[i,exponent,tuple(counts)]+=1
    assert sum(table.values())==4*(1<<15)
    Z=[[0]*8 for _ in range(4)]
    for (i,k,powers),n in table.items():
        Z[i][k]+=n*D**(15-sum(powers))*prod(x**e for x,e in zip(base,powers))
    return Z

def cumulative(A,B):
    out=[0]*15
    for i,x in enumerate(A):
        for j,y in enumerate(B):
            out[i+j]+=x*y
    for i in range(1,len(out)):out[i]+=out[i-1]
    return out

def evaluate(x,c):
    return sum(a*x**i*Q**(len(c)-1-i) for i,a in enumerate(c))

def certify():
    Z=collect()
    A=cumulative(Z[1],Z[2])
    B=cumulative(Z[0],Z[3])
    assert A[-1]==B[-1]
    C=[a-b for a,b in zip(A[:-1],B[:-1])]
    assert C[0]<0 and min(C[1:10])>0 and not any(C[10:])
    assert evaluate(lo,C)<0<evaluate(hi,C)
    print('center',len(C),'coefficients, signs -+++++++++0000')
    for p in (10,25):
        R=10**p
        L=[a*(R-1)**30-b*(R+1)**30 for a,b in zip(A[:-1],B[:-1])]
        U=[a*(R+1)**30-b*(R-1)**30 for a,b in zip(A[:-1],B[:-1])]
        # Every summand changes by at most the factor for thirty edges.
        assert U[0]<0 and sum(L)>0
        assert all(sum(i*L[i] for i in range(1,j+1))>0 for j in range(1,len(L)))
        print('relative radius',p,'strictly increasing on [0,1]')
        if p==25:
            assert evaluate(lo,U)<0<evaluate(hi,L)
            print('uniform bracket',lo,hi,'denominator',Q)
    print('PASS unrestricted coordinates in the stated boxes')

if __name__=='__main__':
    certify()
