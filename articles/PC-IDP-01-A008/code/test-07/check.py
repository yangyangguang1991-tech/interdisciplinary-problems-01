"""Finite checks for the window and two-block arguments. Python 3.11+."""
from collections import Counter, defaultdict
from itertools import product
from math import gcd
from functools import reduce
if not __debug__:
    raise RuntimeError("Run without -O")

def zero_mod(exponents,m,phi):
    # Reduce a sum of monomials modulo a monic factor of X**m-1.
    a=[0]*m
    for e in exponents:a[e%m]+=1
    d=len(phi)-1
    assert phi[-1]==1 and d<m
    for i in range(m-1,d-1,-1):
        if a[i]:
            c=a[i]
            for j,v in enumerate(phi):a[i-d+j]-=c*v
    return not any(a)

def blocks(p):
    for special in [False,True]:
        for a,b in [(8,8),(4,12),(16,8)]:
            if special and a!=b:continue
            if not special and (a%p==0 or b%p==0):continue
            yield special,[(a*i+e*p,-b*j+e*p*(1 if special and i==j else -1))
                     for i,j,e in product(range(p),range(p),(-1,1))]

def rows(W,f):
    D=defaultdict(list)
    for s,t in W:D[f(s,t)].append((s,t))
    return D

def valuations(p):
    # States consist of total mass and a flag for a nonzero signed difference.
    cap=4*p
    def join(states,extras):
        return {(n+m,b or d) for n,b in states for m,d in extras if n+m<cap}
    def close(extra):
        R={(0,False)}
        while True:
            T=R|join(R,extra)
            if T==R:return R
            R=T
    # beta0 > beta: both child weights are even.
    def units(step):
        return {(a+b,a!=b) for a in range(0,cap,step)
            for b in range(0,cap-a,step) if (a-b)%p==0}
    high=close(units(2))
    # beta0 < beta: the beta0 parent has two equal branches.
    ch=close(units(1))
    low=close({(2*a,b or d) for a,b in ch for c,d in ch if c==a})
    expected=[n for n in range(2*p,cap) if n%4==2]
    for R in (low,high):
        assert sorted(n for n,b in R if b)==expected
        assert all(n%4==0 for n,b in R if not b)
    return expected

def test_block(p,special,W):
    assert len(W)==len(set(W))==2*p*p
    assert set(Counter((s%p,t%p) for s,t in W).values())=={2}
    def ph(x):
        assert x%2==1
        return 1 if x%4==1 else -1
    for i in (0,1):
        M=sum(ph(w[i])*w[i] for w in W)
        N=sum(ph(w[i])*sum(w) for w in W)
        assert M==2*p**3*ph(p)
        assert N==(4*p*p*ph(p) if special else 0)
        for r in range(p):
            Z=[w for w in W if (w[0]+w[1])%p==r]
            assert p*Counter(w[i] for w in Z).total()==len(W)
            assert Counter(w[i] for w in Z)==Counter(w[i] for w in W if sum(w)%p==0)

def other_even(W):
    # Every direction with all even line sizes must join the first point to a second.
    s0,t0=W[0]
    dirs=set()
    for s,t in W[1:]:
        a,b=s-s0,t-t0
        g=gcd(a,b)
        if a<0 or (not a and b<0):g=-g
        dirs.add((a//g,b//g))
    return sorted((a,b) for a,b in dirs if all(n%2==0 for n in
        Counter(b*s-a*t for s,t in W).values()))

def example(p):
    E=next(W for sp,W in blocks(p) if sp)
    L=400*p+4
    W=E+[(s+L,t-L) for s,t in E]
    assert len(W)==len(set(W))==4*p*p
    for i in (0,1):
        for F in rows(W,lambda s,t:(s,t)[i]).values():
            assert zero_mod([w[1-i] for w in F],p,[1]*p)
    lines=rows(W,lambda s,t:s+t)
    sizes=[len(F) for F in lines.values()]
    assert reduce(gcd,sizes)==2 and min(sizes)==4
    phi=[0]*(2*p-1)
    for j in range(p):phi[2*j]=(-1)**j
    bad=[]
    for x,F in lines.items():
        a=[s for s,t in F]
        assert zero_mod(a,8,[1,0,0,0,1]) and zero_mod(a,4*p,phi)
        if not zero_mod(a,4,[1,0,1]):bad.append(x)
    assert sorted(bad)==[-2*p,2*p]
    assert other_even(W)==[(1,-1),(1,1)]
    # Even sizes along (1,1) do not give a common binary layer.
    levels=rows(W,lambda s,t:s-t)
    for j,gap in [(0,2*p),(8+2*p,8)]:
        y=sorted(s for s,t in levels[j])
        assert len(y)==2 and y[1]-y[0]==gap
    return len(W),len(lines),sorted(bad)

for p in (3,5,7,11,13,17,19):
    for sp,W in blocks(p):test_block(p,sp,W)
    print("p",p,"exceptional lengths below 4p",valuations(p),
          "example (points, lines, exceptions)",example(p))
print("PASS finite checks and counterexamples only")
