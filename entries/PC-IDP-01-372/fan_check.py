"""Check the full two-probe identity by independent graph enumeration."""
from itertools import combinations_with_replacement
from collections import Counter
from math import prod, comb

def rank(edges,n):
    comps=list(range(n))
    for i,j in edges:
        a,b=comps[i],comps[j]
        if a!=b:
            comps=[b if k==a else k for k in comps]
    return n-len(set(comps))

def states(length,positions):
    hub=length+1
    ordinary=[(i,i+1) for i in range(length)]+[(hub,i) for i in positions]
    e,f=(hub,0),(hub,length)
    ans=[]
    for u in range(1<<len(ordinary)):
        S=[ed for j,ed in enumerate(ordinary) if u>>j&1]
        r=rank(S,hub+1)
        a=rank(S+[e],hub+1)
        b=rank(S+[f],hub+1)
        c=rank(S+[e,f],hub+1)
        ans.append((len(S)-r,int(a==r),int(b==r),int(a==b==c==r+1)))
    return ans

def coeffs(length,positions):
    table=states(length,positions)
    P,N,D=Counter(),Counter(),Counter()
    for (r,x,y,i),(s,_,z,_) in zip(table,reversed(table)):
        term=x*(y-z)
        P[r+s]+=i
        N[r+s]+=term
        D[r+s]+=i-term
        D[r+s+1]+=term
    b=len(positions)
    k=len(set(positions))
    norm=lambda c:{d:a for d,a in c.items() if a}
    assert norm(P)=={b-k:1}
    assert norm(D)=={b:1}
    assert norm(N)=={d:1 for d in range(b-k,b)}
    # An additional check of the entire polynomial at heterogeneous integer
    # weights, clearing powers of three. The coefficient check above uses
    # symbolic q and does not depend on the following numerical check.
    m=length+b
    weights=[i+2 for i in range(m)]
    den=3**m
    for num in (1,2):
        Z=X=Y=XY=I=0
        for u,(r,x,y,i) in enumerate(table):
            z=num**r*3**(m-r)*prod(w for j,w in enumerate(weights) if u>>j&1)
            Z+=z
            X+=x*z
            Y+=y*z
            XY+=x*y*z
            I+=i*z
        lhs=3*I*Z-(3-num)*(XY*Z-X*Y)
        rhs=(3*den*den//3**b)*prod(w*(1+w) for w in weights[:length])*prod(3+num*w for w in weights[length:])
        assert lhs==rhs,(length,positions,num,lhs,rhs)
    return len(table)

def check():
    if not __debug__:
        raise SystemExit("Run without optimization so assertions are enabled.")
    cases=samples=0
    for m in range(9):
        for length in range(m+1):
            for pos in combinations_with_replacement(range(length+1),m-length):
                samples+=coeffs(length,pos)
                cases+=1
    # With l rim edges and b spokes there are binom(l+b,b) multisets.
    assert cases==sum(comb(m,l) for m in range(9) for l in range(m+1))==511
    assert samples==sum(4**m for m in range(9))==87381
    print("Fan instances",cases)
    print("Complementary sample pairs",samples)
    print("Integer evaluations",cases*2)

if __name__=="__main__":
    check()
