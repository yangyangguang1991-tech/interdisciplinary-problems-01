"""Independent count by the component of vertex zero and its complement."""
from functools import lru_cache
from itertools import combinations,permutations
from pathlib import Path
from math import comb

@lru_cache(None)
def all_graphs(seq):
    if not seq:
        return 1
    seq=tuple(sorted(seq,reverse=True))
    k=seq[0]
    if k>=len(seq) or min(seq)<0 or sum(seq)%2:
        return 0
    return sum(all_graphs(tuple(sorted(seq[i]-(i in nb) for i in range(1,len(seq)))))
               for nb in combinations(range(1,len(seq)),k))

def missing(seq):
    if 1 not in seq:
        return all_graphs(tuple(sorted(seq.values())))
    ds=list(seq.values())
    ds[0]-=1
    ds[1]-=1
    return all_graphs(tuple(sorted(seq.values())))-all_graphs(tuple(sorted(ds)))+(
        all_graphs(tuple(sorted([0,0]+ds[2:]))) if ds[0]>=1 and ds[1]>=1 else 0)

@lru_cache(None)
def count(s):
    seq={i:(2 if i<3 else 3)for i in s}
    v=missing(seq)
    for k in range(len(s)-1):
        for t in combinations(s[1:],k):
            rest=tuple(sorted(seq[i] for i in s[1:] if i not in t))
            v-=count((0,)+t)*all_graphs(rest)
    return v

def main():
    lines=Path('graphs.txt').read_text('ascii').splitlines()
    for n in (5,7,9):
        full=set()
        for row in lines:
            order,copies,*d=map(int,row.split())
            if order!=n:
                continue
            if len(d)!=3*(n-1) or not all(d.count(i)==(2 if i<3 else 3) for i in range(n)):
                raise ValueError('degrees')
            graph=set(zip(d[::2],d[1::2]))
            if len(graph)*2!=len(d) or (0,1) in graph or any(i>=j for i,j in graph):
                raise ValueError('simple graph')
            labels=list(range(n))
            for a,b in graph:
                x,y=labels[a],labels[b]
                labels=[x if z==y else z for z in labels]
            if len(set(labels))!=1:
                raise ValueError('components')
            codes=set()
            for t in permutations(range(3,n)):
                for p in ((1,0,2)+t,(0,1,2)+t):
                    codes.add(sum(1<<(n*max(p[i],p[j])+min(p[i],p[j])) for i,j in graph))
            if not codes.isdisjoint(full) or len(codes)!=copies:
                raise ValueError('orbit')
            full.update(codes)
        if len(full)!=count(tuple(range(n))):
            raise ValueError('total')
        print('Vertices',n,'connected labeled count and orbit total',len(full))
if __name__=='__main__':
    main()
