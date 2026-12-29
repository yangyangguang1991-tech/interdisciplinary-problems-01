"""Generate the residual cases for the two continuous bounds in article II."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys, hashlib
T = tuple(range(4))
U = tuple(range(6))
cross = ((0,2),(0,3),(1,2),(1,3))
sym = [p for p in permutations(T) if (p[0]//2 == p[1]//2)]
CE = tuple(combinations(U,2))


def cores():
    done = set()
    for mask in range(1<<15):
        if mask in done or not 4 <= mask.bit_count() <= 10:
            continue
        ed = [e for i,e in enumerate(CE) if mask>>i & 1]
        ds = [sum(i in e for e in ed) for i in U]
        if ds != sorted(ds) or sum(max(0,d-3) for d in ds)>2:
            continue
        G = []
        for p in permutations(U):
            if any(ds[p[i]]!=ds[i] for i in U):
                continue
            k = sum(1<<CE.index(tuple(sorted((p[i],p[j])))) for i,j in ed)
            done.add(k)
            if k==mask:
                G.append(p)
        yield ed,ds,G

options = [[sum(1<<a for a in s) for s in combinations(T,k)] for k in range(5)]
moves = [[sum(1<<p[i] for i in T if a>>i&1) for a in range(16)] for p in sym]

def feasible(arms,extra,ncore,lim=14):
    lb = ncore + sum(arms) + sum(extra)
    if lb>lim:
        return False
    vals = [arms[i]+sum(b for b,e in zip(extra,cross) if i in e) for i in T]
    need = sum(max(2-k,0) for k in vals)
    return need <= 2*(lim-lb)


def groups():
    for ed,ds,G in cores():
        floor = sum(max(3,d) for d in ds)
        if floor>20 or floor-len(ed)>14:
            continue
        choices = [sum(options[max(0,3-d):min(4,5-d)+1],[]) for d in ds]
        # Prune using internal symmetries and then images of the first arm.
        prev = [[]for _ in U]
        for i in U:
            for j in range(i):
                if any(p[i]==j and p[j]==i and all(p[k]==k for k in U if k not in (i,j)) for p in G):
                    prev[i].append(j)
        a = []
        def grow(d=0,ct=0,extra=0):
            if d==6:
                x=tuple(a)
                for b in moves:
                    y=tuple(b[v] for v in a)
                    if y<x:return
                    if y[0]>max(a) and min(y)>x[0]:continue
                    for p in G:
                        if y[p[0]]<=x[0] and tuple(y[i] for i in p)<x:return
                arms=[sum((t>>i)&1 for t in x) for i in T]
                if not feasible(arms,[0]*4,len(ed)):return
                E=[(4+i,4+j)for i,j in ed]+[(i,4+j) for j,s in enumerate(x)for i in T if s>>i&1]
                yield E,arms,len(ed)
                return
            for v in choices[d]:
                if d==0 and any(b[v]<v for b in moves):continue
                if any(a[j]>v for j in prev[d]):continue
                c=ct+v.bit_count()
                y=extra+max(0,ds[d]+v.bit_count()-3)
                if y>2 or c+len(ed)>14:continue
                a.append(v)
                yield from grow(d+1,c,y)
                a.pop()
        yield from grow()


def allrows(limit):
    for E,arms,k in groups():
        records=[]
        for t in product(range(3),repeat=4):
            f=[int(x!=0) for x in t]
            if feasible(arms,f,k,limit):
                code=sum(v*3**i for i,v in enumerate(t))
                records.append(code)
        if records:
            yield E,records

if __name__=='__main__':
    lim=int(sys.argv[1])
    stats=Counter()
    tasks=0
    effort=0
    out=[]
    for E,R in allrows(lim):
        stats[len(E)]+=1
        tasks+=len(R)
        effort+=len(R)*2**len(E)
        out.append(' '.join(map(str,[len(E)]+[10*i+j for i,j in E]+R)))
    raw=('\n'.join(out)+'\n').encode('ascii')
    print('limit',lim,'graphs',len(out),'groups',sorted(stats.items()))
    print('targets',tasks,'naive pairs',effort,'bytes',len(raw),'sha256',hashlib.sha256(raw).hexdigest())
    if len(sys.argv)>2:
        Path(sys.argv[2]).write_bytes(raw)
