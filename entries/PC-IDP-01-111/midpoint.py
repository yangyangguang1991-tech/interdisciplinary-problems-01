"""Exact Ising spin sums for deletion at a common neighbour."""
from fractions import Fraction as F
from itertools import combinations, product
from functools import cache

def tanh_bound(t,r):
    return ((1+t)**r-(1-t)**r)/((1+t)**r+(1-t)**r)

def spin(n,edges,t):
    @cache
    def data(removed):
        weights=[]
        for s in product((-1,1),repeat=n):
            mass=F(1)
            for u,v in edges:
                if u!=removed and v!=removed:
                    mass*=1+t*s[u]*s[v]
            weights.append((s,mass))
        return weights,sum(w for _,w in weights)
    def corr(u,v,removed=-1):
        a,b=data(removed)
        return sum(s[u]*s[v]*w for s,w in a)/b
    def singleton(k):
        deg=sum(k in e for e in edges)
        return (1-t*t)**deg*(data(k)[1]/data(-1)[1])**2
    return corr,singleton

def run(n,edges,t):
    corr,single=spin(n,edges,t)
    maxdeg=max(sum(i in e for e in edges) for i in range(n))
    b=tanh_bound(t,maxdeg)
    h=t*t*(1-b*b)/(1+t*t*b)
    eta=(1-b*b)*h*h
    adj=[{j for e in edges if i in e for j in e if j!=i} for i in range(n)]
    count=pairs=0
    for u,v in combinations(range(n),2):
        common=adj[u]&adj[v]
        if not common:continue
        pairs+=1
        g=corr(u,v)
        loss=F(0)
        for k in sorted(common):
            gp=corr(u,v,k)
            assert 0<=gp<=b and g<1
            assert g>=(gp+t*t)/(1+t*t*gp)
            assert g-gp>=h and single(k)>=1-b*b
            loss+=single(k)*(g-gp)**2
            count+=1
        assert loss>=len(common)*eta
        assert loss<=(1-g*g)*2*g/(1+g)*sum(corr(u,j) for j in range(n))*sum(corr(v,j) for j in range(n))
    return pairs,count

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    tests=hits=paths=0
    edges=list(combinations(range(4),2))
    for mask in range(1,1<<len(edges)):
        active=[e for j,e in enumerate(edges) if mask>>j&1]
        for t in (F(1,9),F(1,3),F(2,3)):
            a,b=run(4,active,t)
            tests+=1
            hits+=a
            paths+=b
    print('weighted four-vertex graphs',tests)
    print('pairs with a common neighbour',hits)
    print('two-edge paths',paths)
    for d in (1,2,3,4):
        offsets=[tuple(s if j==i else 0 for j in range(d)) for i in range(d) for s in (-1,1)]
        mult={}
        for a,b in product(offsets,repeat=2):
            c=tuple(i+j for i,j in zip(a,b))
            if any(c):
                mult[c]=mult.get(c,0)+1
        assert len(mult)==2*d*d and sum(mult.values())==2*d*(2*d-1)
        assert list(mult.values()).count(1)==2*d and max(mult.values())<=2
        print('dimension',d,'displacements',len(mult),'paths',sum(mult.values()))
