"""Four-terminal random cluster checks. Python 3.10+, standard library."""
from itertools import product
from math import comb
from functools import lru_cache

def require(x,info="test failed"):
    if not x: raise ValueError(info)

def partitions(k,p=()):
    if len(p)==k:
        yield p
        return
    for a in range(2+max(p,default=-1)):
        yield from partitions(k,p+(a,))

@lru_cache(None)
def fits(a,s):
    return len({v for i,v in enumerate(a) if s>>i&1})<=1

def state(a):
    u,v,w,z=a if len(a)==4 else (a[0],a[1],a[0],a[2])
    return u==v,w==z,u!=v and ((u,v)==(w,z) or (u,v)==(z,w))

def score(a,b,side):
    x,u,y=state(a)
    X,U,Y=state(b)
    g=(x-X)*(u-U)
    f=x*Y+X*y
    if side=="lower":return (g-f,0)
    if side=="upper":return (2*(y+Y),2*(y+Y)-g-f)
    raise ValueError(side)

def poset(k):
    S=sorted(partitions(k),key=max)
    edges=[s for s in range(1<<k) if s.bit_count()==2]
    higher=[[j for j in range(i) if all(not fits(p,e) or fits(S[j],e)
                    for e in edges)] for i,p in enumerate(S)]
    return S,higher

def form(k,side):
    S,higher=poset(k)
    v={}
    for i,a in enumerate(S):
        for j,b in enumerate(S):
            c,d=score(a,b,side)
            n=2*k-2-max(a)-max(b)
            f=[c*comb(n,t)+(d*comb(n,t-1) if t else 0) for t in range(2*k)]
            for u in higher[i]+[i]:
                for w in higher[j]+[j]:
                    if (u,w)!=(i,j):
                        f=[x-y for x,y in zip(f,v[u,w])]
            v[i,j]=f
    out={}
    for (i,j),p in v.items():
        require(p==v[j,i])
        if i<=j and any(p):out[S[i],S[j]]=tuple(z*(1+(i!=j)) for z in p)
    return out

def subsets(s):
    j=s
    while True:
        yield j
        if j==0:break
        j=(j-1)&s

def star(a,b,s):
    n=sum(fits(a,r) and fits(b,s^r) for r in subsets(s) if 0<r<s)
    return n+fits(a,s)+fits(b,s),n

def edges(k):
    return [s for s in range(1<<k) if s.bit_count()==2]

def hubs(k):
    return [s for s in range(1<<k) if s.bit_count()>=3]

def diff(f,g):
    return tuple(x-y for x,y in zip(f,g))

def evalp(f,t):
    y=0
    for x in f[::-1]:y=x+t*y
    return y

def polys(k,cols):
    for s in hubs(k):
        yield (s,),[star(a,b,s)for a,b in cols]
