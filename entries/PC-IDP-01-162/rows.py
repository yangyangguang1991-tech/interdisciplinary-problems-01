"""Independent finite examples for row-preserving matchings."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

def level(n):
    return (abs(n)&-abs(n)).bit_length()-1

def side(a,h):
    return tuple(sorted(u+k*h for u in a for k in (0,1)))

def progress(l,h):
    return side(range(0,6*l,l),h)

def six():
    lookup={}
    hits=0
    for s,t in combinations(range(1,15),2):
        for h in range(1,15):
            c=side((0,s,t),h)
            for a,b,k in lookup.get(c,[]):
                if h==k:continue
                small,large=sorted([(h,s,t),(k,a,b)])
                l=small[0]
                assert small==(l,2*l,4*l) and large==(3*l,l,2*l)
                hits+=1
            lookup.setdefault(c,[]).append((s,t,h))
    print('six-label coincidences',hits)
    assert hits>0

def widths():
    seen={}
    for l,h in product(range(1,97),repeat=2):
        if level(h)>level(l):continue
        p=progress(l,h)
        assert p not in seen
        seen[p]=(l,h)
    print('progression factorizations',len(seen))
    assert progress(1,6)==progress(2,1)
    assert level(6)>level(1)
    print('unrestricted collision',progress(1,6))

def moments():
    # All numbers here are rational. Each row is generated from its two children.
    runs=special=0
    for u in (6,12,18,24):
        for w in range(-45,46,3):
            if not w or level(w)>=level(u):continue
            for m,n in product(range(-5,6),repeat=2):
                lam,mu=F(m,u),F(n,u)
                if not m*n or m==n or -1 in (lam,mu):continue
                e=(mu-lam)*u
                a=[(sg*u/2,sg*mu*u/2+i*2*e) for sg in (F(-1),F(1)) for i in (-1,0,1)]
                b=[(w+sg*3*u/2,lam*w+sg*mu*3*u/2+i*e) for sg in (F(-1),F(1)) for i in (-1,0,1)]
                assert sorted(t-lam*s for s,t in a)==sorted(t-lam*s for s,t in b)
                t=[v for _,v in a+b]
                mid=sum(t)/len(t)
                vv=sum((x-mid)**2 for x in t)/len(t)
                jj=sum((x-mid)**3 for x in t)/len(t)
                assert vv==F(5,3)*e**2+F(5,4)*mu**2*u**2+lam**2*w**2/4
                assert jj==F(3,2)*lam**2*w*(2*mu-lam)*u**2
                runs+=1
                if lam==2*mu and gcd(n,3)==1:
                    xs=Counter(s+t for s,t in a+b)
                    odd=sorted(v for v,h in xs.items() if h%2)
                    assert odd and odd!=sorted(odd[0]+odd[-1]-v for v in odd)
                    special+=1
    print('moment comparisons',runs)
    print('asymmetric exceptional projections',special)
    assert special>0

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    six()
    widths()
    moments()
