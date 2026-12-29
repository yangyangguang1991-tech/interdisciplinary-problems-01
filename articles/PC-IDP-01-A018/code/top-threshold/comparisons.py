"""Static independent lengths and the first layer of the directed exploration."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb
from random import Random

def bin_count(n,k,a,b):
    return sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k))

def bound(n,k,x,y,z):
    # F_{n,k}(p)=x/z. Find a dyadic lower bound for p and
    # compare F_{n,k+1} there with y/z. Only integers are used.
    if x==0 or y==z:
        return
    assert 0<x<z and k<n
    lo,hi=0,1<<60
    b=hi
    den=b**n
    while hi-lo>1:
        a=(hi+lo)//2
        if bin_count(n,k,a,b)*z>=x*den:
            lo=a
        else:
            hi=a
    assert bin_count(n,k,lo,b)*z>=x*den
    assert bin_count(n,k+1,lo,b)*z<=y*den

def static(n,edges,one,directed,src):
    # Edge i has probability one[i]/7 of length one.
    hist=[0]*(n+1)
    for m in range(1<<len(edges)):
        ds=[0 if src>>j&1 else n for j in range(n)]
        mass=1
        arcs=[]
        for i,(u,v) in enumerate(edges):
            t=(m>>i)&1
            mass*=one[i] if t else 7-one[i]
            arcs.append((u,v,t))
            if not directed:
                arcs.append((v,u,t))
        for _ in range(n):
            changed=False
            for u,v,t in arcs:
                if ds[u]+t<ds[v]:
                    ds[v]=ds[u]+t
                    changed=True
            if not changed:
                break
        hist[ds[-1]]+=mass
    assert sum(hist)==7**len(edges)
    return hist

def inspect(n,edges,one,directed,stats,deep=False):
    m=len(edges)
    @lru_cache(None)
    def hist(src):
        return static(n,edges,one,directed,src)
    H=hist(1)
    z=sum(H)
    stats['graphs']+=1
    stats['assignments']+=1<<m
    if H[-1]:
        assert H[-1]==z
        return
    stats['reachable']+=1
    for k in range(1,n):
        a,b,c=sum(H[k-1:]),sum(H[k:]),sum(H[k+1:])
        assert b*b>=a*c
        assert not H[k] or b*b>a*c
        if c:
            bound(m+k-1,k,z-b,z-c,z)
            stats['binomial']+=1
            if k==1 or k>=m-5:
                bound(m,k,z-b,z-c,z)
                stats['fixed_trials']+=1
    if not deep:
        return
    def next_edge(C,mask):
        reach=C
        for i,(u,v) in enumerate(edges):
            if C>>u&1 or (not directed and C>>v&1):
                reach|=1<<v
                if not directed:
                    reach|=1<<u
        for i,(u,v) in enumerate(edges):
            if mask>>i&1:
                continue
            if C>>u&1 and not C>>v&1:
                return i,v,reach
            if not directed and C>>v&1 and not C>>u&1:
                return i,u,reach
        return None,None,reach
    def walk(C,mask,k):
        i,v,S=next_edge(C,mask)
        if i is None or C>>(n-1)&1:
            X=z if C>>(n-1)&1 else sum(hist(S)[:k-1])
            Y=sum(hist(S)[:k])
            stats['leaves']+=1
            assert X<=Y
            return X,Y,Y
        A=walk(C|1<<v,mask|1<<i,k)
        B=walk(C,mask|1<<i,k)
        mn=min(A[2],B[2])
        assert mn>=max(A[0],B[0])
        stats['nodes']+=1
        ab=[a*(7-one[i])+b*one[i] for a,b in zip(A[:2],B[:2])]
        assert all(x%7==0 for x in ab)
        return ab[0]//7,ab[1]//7,mn
    for k in range(1,n):
        x,y,_=walk(1,0,k)
        assert (x,y)==(sum(H[:k]),sum(H[:k+1]))
        stats['trees']+=1

def main():
    for n,d in [(4,True),(5,False)]:
        all_e=list(permutations(range(n),2) if d else combinations(range(n),2))
        stats=Counter()
        for bits in range(1<<len(all_e)):
            E=[edge for j,edge in enumerate(all_e) if bits>>j&1]
            one=[1+(2*u+3*v+bits)%6 for u,v in E]
            inspect(n,E,one,d,stats,bits%13==0)
        print(n,d,sorted(stats.items()))
    rng=Random(308514)
    stats=Counter()
    for n in range(4,10):
        for j in range(18):
            d=bool(j%2)
            pool=list(permutations(range(n),2) if d else combinations(range(n),2))
            E=[(t,t+1) for t in range(n-1)]
            rng.shuffle(pool)
            E+=pool[:j%min(5,13-n)]
            rng.shuffle(E)
            inspect(n,E,[rng.randrange(1,7) for _ in E],d,stats,True)
    print('paths plus arcs',sorted(stats.items()))
if __name__=='__main__':
    main()
