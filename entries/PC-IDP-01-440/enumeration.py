"""A fan of triangles, boundary potentials and independent planar capacities."""
from itertools import product
from math import prod
from collections import Counter
from random import Random

def dual(n):
    # vertices 0..n-1 and hub n.  Spokes point inward,
    # rim edges point counterclockwise. Inner sector i at side i;
    # an outer-sector value is prescribed at n+i.
    wrap = [(i,(i+1)%n) for i in range(n)]
    cross = [(n+i,i) for i in range(n)]
    for i in range(n):
        wrap.append((i,n))
        cross.append((i,(i-1)%n))
    return wrap,cross

def check(n,directed):
    arcs,dual_arcs=dual(n)
    if directed:
        for j in range(1,2*n,3):
            arcs[j]=arcs[j][::-1]
            dual_arcs[j]=dual_arcs[j][::-1]
    rng=Random(630+n+20*directed)
    laws=[rng.choice([(1,2),(2,3),(2,1),(1,2,1),(1,3,4)]) for _ in arcs]
    points=list(product(range(3),repeat=n))
    divs=[[(int(m>>i&1)) for i in range(n+1)] for m in range(1,1<<(n+1))]
    needs=[[sum((t[i-1]-t[i])*cut[i] for i in range(n))
            for cut in divs] for t in points]
    out=Counter()
    patterns=0
    for vals in product(*(range(len(ls)) for ls in laws)):
        patterns+=1
        wt=prod(ls[j] for ls,j in zip(laws,vals))
        caps=[sum(c for (u,v),c in zip(arcs,vals)
              if (cut[u]>cut[v] if directed else cut[u]!=cut[v])) for cut in divs]
        d=[[99]*(2*n) for _ in range(2*n)]
        for i in range(2*n):
            d[i][i]=0
        for (u,v),c in zip(dual_arcs,vals):
            d[u][v]=min(d[u][v],c)
            d[v][u]=min(d[v][u],0 if directed else c)
        for a in range(2*n):
            for row in d:
                for b in range(2*n):
                    row[b]=min(row[b],row[a]+d[a][b])
        for x,need in zip(points,needs):
            ok=all(a<=b for a,b in zip(need,caps))
            assert ok==all(x[j]-x[i]<=d[n+i][n+j]
                      for i in range(n) for j in range(n))
            if ok:
                out[x]+=wt
    assert out[(0,)*n]==prod(map(sum,laws))
    for x,y in product(points,repeat=2):
        lhs=out[x]*out[y]
        assert lhs<=out[tuple(map(min,x,y))]*out[tuple(map(max,x,y))]
        assert lhs<=out[tuple((a+b)//2 for a,b in zip(x,y))]*out[
            tuple((a+b+1)//2 for a,b in zip(x,y))]
    print('spokes, directed, capacities, comparisons, pairs',
          n,directed,patterns,len(points)*patterns,len(points)**2)
    return patterns*len(points)

def obstruction():
    # Two independent crossing edges on the boundary 0,1,2,3.
    # x[3]-x[0] and x[1]-x[2] must cancel.
    def feasible(x):
        b=[x[i-1]-x[i] for i in range(4)]
        return b[0]+b[2]==0 and max(map(abs,b))<=1
    a,b=(1,1,0,0),(0,1,1,0)
    assert feasible(a) and feasible(b)
    assert not feasible(tuple(map(min,a,b)))
    assert not feasible(tuple(map(max,a,b)))
    print('crossing pairs:',a,b)

if __name__=='__main__':
    print('total comparisons',sum(check(n,t) for n in (3,4) for t in (False,True)))
    obstruction()
