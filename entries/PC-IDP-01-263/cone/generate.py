"""Generate the rank-six list by edge insertion, using only Python 3.11+."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import argparse, gzip, hashlib

def edge(x,y):
    return (x,y) if x<y else (y,x)

def canonical(n,g,perms=False):
    # Refine an ordered partition by neighbor multiplicities and individualize.
    N=[[] for _ in range(n)]
    for a,b in g:
        N[a].append(b)
        N[b].append(a)
    def recurse(P):
        while True:
            c=[0]*n
            for j,L in enumerate(P):
                for x in L: c[x]=j
            Q=[]
            for L in P:
                if len(L)==1:
                    Q.append(L)
                    continue
                d={}
                for x in L:
                    k=tuple(sorted(c[y] for y in N[x]))
                    d.setdefault(k,[]).append(x)
                Q.extend(d[k] for k in sorted(d))
            if len(P)==len(Q): break
            P=Q
        if len(P)==n:
            yield tuple(sorted(edge(c[x],c[y]) for x,y in g)),tuple(c)
            return
        _,i=min((len(L),i) for i,L in enumerate(P) if len(L)>1)
        for v in P[i]:
            yield from recurse(P[:i]+[[v],[w for w in P[i] if v!=w]]+P[i+1:])
    labels=recurse([list(range(n))])
    if not perms: return min(labels)[0]
    ps=[p for k,p in labels if k==g]
    assert tuple(range(n)) in ps
    return ps

def extend(K,bound=100):
    out=defaultdict(set)
    for n,g in K:
        # Old vertices, interior points on distinct edges, or one of each.
        # Two points on the same old edge give an ear parallel to its middle.
        def add(m,H):
            if m+len(H)-len(set(H))>bound: return
            h=tuple(sorted(H))
            if h in out[m]: return
            out[m].add(h)
        for u,v in combinations(range(n),2):
            add(n,g+((u,v),))
        for i,(a,b) in enumerate(g):
            h=g[:i]+g[i+1:]
            for u in range(n): add(n+1,h+((a,n),(b,n),(u,n)))
            add(n+2,h+((a,n),(b,n+1),(n,n+1),(n,n+1)))
            for j,(c,d) in enumerate(g[:i]):
                add(n+2,h[:j]+h[j+1:]+((a,n),(b,n),(c,n+1),(d,n+1),(n,n+1)))
    return [(n,g) for n in sorted(out) for g in sorted({canonical(n,h) for h in out[n]})]

@lru_cache(None)
def requests(n,d):
    # Each terminal set gives three choices: the shared vertex of a triple
    # or the partner of the smallest vertex of a quadruple.
    return tuple(S+tuple(range(n-d,n)) for a in (3,4) if d<=a<=n
                 for S in combinations(range(n-d),a-d))

def expansions(n,g,bound=100):
    # Group parallel copies by nondecreasing counts of subdivision vertices.
    m=len(g)
    A=canonical(n,g,True)
    runs=Counter(g)
    groups=[]; idx={}
    j=0
    for e,k in runs.items():
        idx[e]=tuple(range(j,j+k))
        if k>1: groups.append((j,j+k))
        j+=k
    maps=[]
    for p in A:
        perm=tuple(i for x,y in runs for i in idx[edge(p[x],p[y])])
        maps.append((p,perm))
    for d in range(m-len(runs),min(5,bound+1-n)):
        for loc in combinations_with_replacement(range(m),d):
            L=[0]*m
            for i in loc: L[i]+=1
            if any(L[a:b]!=sorted(L[a:b]) or L[a+1]==0 for a,b in groups): continue
            for p,perm in maps:
                for i,t in enumerate(perm):
                    if L[t]!=L[i]: break
                else:
                    continue
                if L[t]<L[i]: break
            else:
                h=[]; k=n
                for (a,b),r in zip(g,L):
                    s=tuple(range(k,k+r)); k+=r
                    h.extend(edge(x,y) for x,y in zip((a,)+s,s+(b,)))
                assert len(set(h))==len(h) and k==n+d
                yield k,d,h

def cycles():
    for k in (3,4):
        h=[edge(i,(i+1)%k) for i in range(k)]
        yield k,k,h

def main(path,limit):
    total=Counter()
    digest=hashlib.sha256()
    K=[]
    with gzip.open(path,'wb',compresslevel=2) as out:
        for r in range(1,limit+1):
            if r==2: K=[(2,((0,1),)*3)]
            if r>2: K=extend(K)
            cores=cycles() if r==1 else (c for n,g in K for c in expansions(n,g))
            counts=Counter()
            for n,d,h in cores:
                counts['cores']+=1
                assert n<=2*r+2 and len(h)==n+r-1
                data=bytearray([n,len(h),d])
                data.extend(x*16+y for x,y in h)
                sets=0
                for S in requests(n,d):
                    mask=7
                    counts[len(S)]+=mask.bit_count()
                    counts['sets']+=1
                    counts['work']+=1<<(len(h)-1)
                    a,b,c=S[:3];e=S[3] if len(S)==4 else 15
                    data.extend((mask,16*a+b,16*c+e));sets+=1
                data.append(0)
                digest.update(data);out.write(data)
            print(r,len(K),counts['cores'],counts[3],counts[4],counts['sets'],counts['work'],flush=True)
            total.update(counts)
    print('Cores',total['cores'],'requests',total[3]+total[4],'sets',total['sets'])
    print('Uncompressed SHA-256',digest.hexdigest())

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--limit',type=int,choices=range(1,7),default=6)
    args=parser.parse_args()
    main(args.output,args.limit)
