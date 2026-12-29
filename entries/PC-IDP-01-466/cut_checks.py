"""Small exact tests of the minimum-cut and three-bit packing arguments."""
from itertools import combinations,product
from fractions import Fraction as F
def check(cap,opts):
    def crosses(e,s):
        a,b=e
        if a>b:
            return int((a in s)!=(b in s))
        return int(a in s and b not in s)
    cuts=[]
    for bits in range(4):
        s={0}|{i+1 for i in range(2) if bits>>i&1}
        cuts.append((sum(w*crosses(e,s) for e,w in cap),tuple(crosses(e,s) for e in opts)))
    def flow(y):
        return min(b+sum(i*j for i,j in zip(I,y)) for b,I in cuts)
    base=flow((0,0,0))
    if flow((2,2,2))>base:
        masks=[I for b,I in cuts if b==base]
        if not any(all(I[i] for I in masks) for i in range(3)):
            j=next(I.index(1) for I in masks if sum(I)==1)
            for y in product(range(3),repeat=3):
                a=list(y)
                a[j]=2
                assert flow(y)-base==min(y[j],flow(a)-base)
    p=(F(1,3),F(1,2),F(3,4))
    s=[F(0)]*5
    for y in product(range(2),repeat=3):
        m=F(1)
        for i,t in enumerate(y):
            m*=p[i] if t else 1-p[i]
        val=flow(y)-base
        for k in range(val+1):s[k]+=m
        if val>=2:
            assert any(flow(a)>base and flow(tuple(x-z for x,z in zip(y,a)))>base
                       for a in product(*(range(t+1) for t in y)))
    assert all(s[k]**2>=s[k-1]*s[k+1] for k in range(1,4))
edges=list(combinations(range(4),2))
n=0
for opts in combinations(edges,3):
    fixed=[e for e in edges if e not in opts]
    for orientation in product(range(2),repeat=3):
        # Ordered increasing pairs are directed. Reversed pairs are undirected.
        uncertain=[e[::-1] if bit else e for bit,e in zip(orientation,opts)]
        for weights in product(range(3),repeat=3):
            check(list(zip(fixed,weights)),uncertain)
            n+=1
print("Four vertices, three variable edges, directed or undirected",n)
assert n==4320
