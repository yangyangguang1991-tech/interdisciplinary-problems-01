"""Integer IFR passage times. Compare static lengths with time-layer gates."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import prod

def floyd(n, arcs, lengths, directed, sources, deadlines):
    d = [10**5]*n
    for i, t in sources:
        d[i] = min(d[i], t)
    for _ in range(n):
        for (i,j), t in zip(arcs,lengths):
            d[j] = min(d[j],d[i]+t)
            if not directed:
                d[i] = min(d[i],d[j]+t)
    return all(d[j] >= t for j,t in deadlines)

def rates(ds):
    h = [F(w,sum(ds[i:])) for i,w in enumerate(ds)]
    assert h == sorted(h) and h[-1] == 1
    return h

def static(n, edges, laws, directed, src, tgt):
    num = 0
    for val in product(*(range(len(ls)) for ls in laws)):
        if floyd(n,edges,val,directed,src,tgt):
            num += prod(ls[i] for ls,i in zip(laws,val))
    return F(num,prod(map(sum,laws)))

def temporal(n, edges, laws, directed, src, tgt):
    arcs = list(edges)
    h = list(map(rates,laws))
    if not directed:
        arcs.extend((j,i) for i,j in edges)
        h += list(h)
    first = min(t for i,t in src)
    end = max(t for j,t in tgt)
    if first >= end:
        return F(1)
    miss = end+1
    table = {(miss,)*n: F(1)}
    for clock in range(first, end):
        nxt = defaultdict(F)
        for t,mass in table.items():
            t = list(t)
            for i,b in src:
                if b==clock:
                    t[i] = min(t[i],clock)
            # Sample one gate even for each arc not yet reached.
            # Before reaching its tail it has no effect.
            tests = []
            for (i,j),hs in zip(arcs,h):
                if t[j] < clock:
                    tests.append(F(0))
                else:
                    tests.append(hs[min(max(0,clock-t[i]),len(hs)-1)])
            opts = [[(z,w) for z,w in [(0,1-p),(1,p)] if w] for p in tests]
            for bits in product(*opts):
                a = list(t)
                for _ in range(n):
                    for (i,j),(z,w) in zip(arcs,bits):
                        if z and a[i]<=clock<a[j]:
                            a[j] = clock
                if all(a[j]>=u for j,u in tgt):
                    nxt[tuple(a)] += mass*prod(w for z,w in bits)
        table = nxt
    return sum(table.values(),F(0))

def test(n,edges,laws,directed,src,tgt,alphabet):
    vals = {}
    for point in product(alphabet, repeat=len(src)+len(tgt)):
        S = list(zip(src,point))
        T = list(zip(tgt,point[len(src):]))
        a = static(n,edges,laws,directed,S,T)
        vals[point] = a
        assert a==temporal(n,edges,laws,directed,S,T)
    cnt = strict = mid = 0
    for i,x in enumerate(vals):
        for y in list(vals)[:i]:
            a = vals[x]*vals[y]
            b = vals[tuple(map(min,x,y))]*vals[tuple(map(max,x,y))]
            d = vals[tuple((v+w)//2 for v,w in zip(x,y))]
            d *= vals[tuple((v+w+1)//2 for v,w in zip(x,y))]
            assert a<=b and a<=d
            cnt+=1
            strict+=a<b
            mid+=a<d
    return len(vals),cnt,strict,mid

if __name__=='__main__':
    A,B,C,D,E = [1,1],[1,2,2],[2,1,1],[0,2,1],[3,2]
    records = [
        (3,[(0,1),(1,2),(2,0)],[A,C,B],True,[0,1],[1,2],range(4)),
        (4,[(0,1),(0,2),(1,2),(1,3),(2,3)],[D,C,A,E,B],
         True,[0,2],[1,3],range(4)),
        (4,[(0,1),(1,2),(2,3),(3,0)],[D,C,B,E],
         False,[0,1],[2,3],range(4)),
        (3,[(0,1),(1,2),(2,0)],[B,C,D],False,[0,2],[1],range(5)),
    ]
    out=[test(*r) for r in records]
    for i,t in enumerate(out,1):
        print('network',i,t)
    print('vectors, pairs, strict lattice, strict midpoint',tuple(map(sum,zip(*out))))
    print('non-IFR failure: tails 1, 1/2, 1/2')
    assert F(1,2)**2 < F(1,2)
