"""Exact finite checks of the independent sum and minimum inequalities."""
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
@lru_cache(None)
def tails(n,a,b):
    """All left tails with common denominator b**n."""
    out=[0]
    for j in range(n+1):
        out.append(out[-1]+comb(n,j)*a**j*(b-a)**(n-j))
    assert out[-1]==b**n
    return tuple(out)

def profiles(n):
    for v in combinations_with_replacement(range(5),n):
        vals=[0]+[tails(n,a,4)[j] for j,a in enumerate(v[::-1],1)]+[4**n]
        weights=tuple(y-x for x,y in zip(vals,vals[1:]))
        assert min(weights)>=0
        yield weights

def verify(weights,n):
    d=sum(weights)
    f=0
    active=0
    for k in range(1,n):
        f+=weights[k-1]
        g=f+weights[k]
        if f==0 or g==d:continue
        active+=1
        # Exhibit t with A(n,k,t) >= f/d and A(n,k+1,t) <= g/d.
        # The first inequality puts t below the matching parameter.
        a,b=1,2
        for _ in range(64):
            z=tails(n,a,b)
            if z[k]*d>=f*z[-1] and z[k+1]*d<=g*z[-1]:break
            if z[k]*d>=f*z[-1]:a,b=2*a+1,2*b
            else:a,b=2*a-1,2*b
        else:raise AssertionError((weights,n,k))
    return active

models=[v for n in range(1,5) for v in profiles(n)]
count=sums=minima=0
for x,y in combinations_with_replacement(models,2):
    n,m=len(x)-1,len(y)-1
    a=[0]*(n+m+1)
    c=[0]*(max(n,m)+1)
    for i,u in enumerate(x):
        for j,v in enumerate(y):
            a[i+j]+=u*v
            c[min(i,j)]+=u*v
    assert sum(a)==sum(c)==4**(n+m)
    sums+=verify(a,n+m)
    minima+=verify(c,max(n,m))
    count+=1
print('Profiles',len(models),'unordered pairs',count)
print('Nontrivial bounds for sums',sums,'and minima',minima)
print('PASS exact rational comparisons')
