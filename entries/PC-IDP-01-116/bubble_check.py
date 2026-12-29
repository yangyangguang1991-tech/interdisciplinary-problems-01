"""Finite checks for the block-cumulant argument, with exact rational weights."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from functools import lru_cache

if not __debug__:
    raise RuntimeError('Enable assertions.')

V=range(4)
full=15
pairs=list(combinations(V,2))
bits=[1<<i for i in V]
masks=range(16)

def subsets(T):
    s=T
    while True:
        yield s
        if not s:
            break
        s=(s-1)&T

@lru_cache(None)
def component(edges,v):
    s=bits[v]
    while True:
        old=s
        for i,(a,b) in enumerate(pairs):
            ab=bits[a]|bits[b]
            if edges>>i&1 and ab&s:
                s|=ab
        if s==old:
            return s

def restrict(g,T):
    return sum(1<<i for i,(a,b) in enumerate(pairs)
               if g>>i&1 and not (bits[a]|bits[b])&T)

def enumerate_currents(g):
    # At J=log(2), the zero, odd, positive even sums times four are 4,3,1.
    out=[Counter() for _ in masks]
    edges=[i for i in range(6) if g>>i&1]
    for colors in product((0,1,2),repeat=len(edges)):
        weight=1
        occupied=0
        boundary=0
        for i,c in zip(edges,colors):
            a,b=pairs[i]
            weight*=(4,3,1)[c]
            if c:
                occupied|=1<<i
            if c==1:
                boundary^=bits[a]|bits[b]
        out[boundary][occupied]+=weight
    return out

def spin_weights(g):
    # The spin sum is computed independently from the current expansion.
    out=[]
    for sign in product((1,-1),repeat=4):
        same=sum(sign[a]==sign[b] for i,(a,b) in enumerate(pairs) if g>>i&1)
        out.append((sign,4**same))
    return out

def dot(u,v):
    return sum(x*y for x,y in zip(u,v))

def solve(A,y):
    aug=[row+[t] for row,t in zip(A,y)]
    for i,row in enumerate(aug):
        assert row[i]>0
        cur=aug[i]=[v/row[i] for v in row]
        for j,r in enumerate(aug):
            if j!=i:
                aug[j]=[x-r[i]*z for x,z in zip(r,cur)]
    return [r[-1] for r in aug]

def cone(G,h,T):
    # The support of a nonnegative optimum satisfies ordinary normal equations.
    best=F(0)
    for subset in subsets(T):
        I=[i for i in V if bits[i]&subset]
        b=[h[i] for i in I]
        x=solve([[G[i][j] for j in I] for i in I],b)
        if all(z>=0 for z in x):
            best=max(best,dot(x,b))
    return best

def moments(g):
    weights=spin_weights(g)
    Z=sum(w for s,w in weights)
    G=[[F(sum(s[i]*s[j]*w for s,w in weights),Z) for j in V] for i in V]
    return G,weights,Z

def main():
    stats=Counter()
    currents=[enumerate_currents(g) for g in range(64)]
    data=[moments(g) for g in range(64)]
    Z=[sum(curr[0].values()) for curr in currents]
    for g in range(64):
        G,spins,S=data[g]
        J=currents[g]
        for i,j in product(V,repeat=2):
            assert F(sum(J[bits[i]^bits[j]].values()),Z[g])==G[i][j]
            stats['pair correlations']+=1
        law=[Counter() for v in V]
        for l,w in J[0].items():
            for r,z in J[0].items():
                for v in V:
                    law[v][component(l|r,v)]+=w*z
        exterior=[]
        jumps=[]
        for T in masks:
            g0=restrict(g,T)
            B=data[g0][0]
            exterior.append([[0 if T&(bits[i]|bits[j]) else B[i][j]
                              for j in V] for i in V])
            Q=[]
            for v in V:
                miss=F(sum(w for c,w in law[v].items() if not c&T),Z[g]**2)
                mixed=F(sum(w*z for l,w in currents[g0][0].items() for r,z in J[0].items()
                            if not component(l|r,v)&T),Z[g0]*Z[g])
                assert mixed**2<=miss
                assert 1-miss<=2*(1-mixed)
                Q.append(1-miss)
                stats['mixed-current misses']+=1
            jumps.append(Q)
        for v,i,j in product(V,repeat=3):
            hit=F(sum(w for c,w in law[v].items() if c&bits[i] and c&bits[j]),Z[g]**2)
            loss=sum(w*(G[i][j]-exterior[c][i][j])**2 for c,w in law[v].items())/Z[g]**2
            assert hit==2*G[i][j]*G[v][i]*G[v][j]-loss
            stats['vacuum second moments']+=1
        for U in ((1,1,1,1),(1,0,0,0),(0,1,2,4)):
            h=[dot(row,U) for row in G]
            a=dot(h,U)
            moment4=F(sum(dot(s,U)**4*w for s,w in spins),S)
            twocumulant=3*a*a-moment4
            masses=Counter()
            for x,y in product(V,repeat=2):
                for e,w in J[bits[x]^bits[y]].items():
                    masses[component(e,x)]+=F(U[x]*U[y]*w,Z[g])
            assert sum(masses.values())==a
            losses=[]
            for T,B in enumerate(exterior):
                loss=a-dot([dot(row,U) for row in B],U)
                assert 0<=loss<=cone(G,h,T)
                losses.append(loss)
                stats['positive predictions']+=1
            assert 0<=twocumulant<=3*sum(w*losses[c] for c,w in masses.items())
            stats['first block inequalities']+=1
            for v in V:
                assert sum(w*jumps[c][v] for c,w in masses.items())<=2*h[v]**2
                assert sum(w for c,w in masses.items() if c&bits[v])<=h[v]**2
                stats['visit inequalities']+=1
    for key,value in sorted(stats.items()):
        print(key,value)
    print('All 64 labeled simple graphs on four vertices passed.')
    print('Each present bond has coupling log(2).')
    print('These rational checks apply to finite graphs only.')

if __name__=='__main__':
    main()
