"""Rational checks for the two-forest estimate. Block from Long 2612.01992v1.
This computation uses the same block as the companion path verification.
"""
from itertools import combinations,product
from math import factorial
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Run without -O')

def edge(u,v):return tuple(sorted((u,v)))
E={edge(int(s[0],16),int(s[1],16)) for s in
   '04 05 16 19 28 2B 37 3A 49 4A 4B 59 5A 5B 67 68 6B 78 79 8A'.split()}
T=set(range(4))
I=set(range(4,12))
N={u:{v for v in T|I if edge(u,v) in E} for u in T|I}
assert len(E)==20 and all(len(N[u])==(2 if u in T else 4) for u in N)
rot=[0,2,3,1,4,5,8,6,7,11,9,10]
assert {edge(rot[u],rot[v]) for u,v in E}==E
def boundary(A):return sum((u in A)!=(v in A) for u,v in E)
def subsets(X):
    for k in range(len(X)+1):
        for r in combinations(sorted(X),k): yield set(r)
def lowercut():
    # For any gluing, the second terminal subset has the same size.
    minima={}
    weights={}
    for S in subsets(I):
        if S:assert len(set.union(*(N[u] for u in S))-S)>=4
        for T0 in subsets(T):
            key=(len(T0),len(S))
            n=boundary(S|T0)
            minima[key]=min(n,minima.get(key,n))
        w=2*len(S)-sum(u in S|{1,2} and v in S|{1,2} for u,v in E)
        assert 0<=w<=8 and ((w==0)==(len(S) in (0,8)))
        weights[frozenset(S)]=w
    for t,a,b in product(range(5),range(9),range(9)):
        if 2<=t+a+b<=18:assert minima[t,a]+minima[t,b]>=6
    return weights

def check_strip():
    # 3.1415 < pi < 3.1416 by Machin and alternating series.
    def at(n):
        terms=[Q((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(8)]
        return sum(terms),sum(terms[:-1])
    a,b=at(5);c,d=at(239)
    pi=Q(31415,10000)
    assert pi<16*a-4*d<16*b-4*c<pi+Q(1,10000)
    L=Q(897,32)
    sigma=Q(65,32)
    def sinbox(x):
        # sin(pi*x/(2L)) in an outward enclosure, by the Lipschitz bound.
        u=x/(2*L)
        assert 0<u<1
        v=pi*u
        l=v-v**3/6+v**5/120-v**7/5040
        return l-Q(1,10000),l+v**9/factorial(9)+Q(1,10000)
    lower=(pi/(2*L)/sinbox(6+2*sigma)[1])**7/18
    for j in range(1,26,2):
        if j==3:continue
        m=2 if j==1 else 7
        t=sinbox(abs(j-3))[0]/sinbox(3+2*sigma+j)[1]
        assert 0<t<1
        lower*=t**m
    assert lower>Q(1,2**94)

def forest(edges):
    c={x:x for e in edges for x in e}
    for u,v in sorted(edges):
        a,b=c[u],c[v]
        assert a!=b
        c={z:(a if w==b else w) for z,w in c.items()}
    return len(set(c.values()))
def graphcheck():
    lowercut()
    def group(s):
        return {edge(int(t[0],16),int(t[1],16)) for t in s.split()}
    for i in (1,2):
        G={e for e in E if not set(e)&{0,3-i}}
        first=group(('16 19' if i==1 else '28 2B')+' 37 49 4A 59 5B 67')
        second=group('3A 4B 5A 68 6B 78 79 8A')
        assert first|second==G and len(first)==len(second)==8 and len(G)==16
        forest(first)
        forest(second)
        found={i}
        for _ in range(10):
            for e in G:
                if found.intersection(e):found.update(e)
        assert len(found)==10
        print('i',i,'connected, two forests',len(first),len(second))
def rank_bound():
    H={18:Q(1)}
    for j in range(35,-1,-1):
        A={}
        for r in range(min(18,j)+1):
            flat=36 if r==18 else max(0,2*r-1)
            if flat<j or r+36-j<18:continue
            def V(s):
                if s not in H:return Q(0)
                if j==35:return H[s]
                assert 2*s>j+1
                return H[s]/(2*s-j-1)
            A[r]=max(z*V(r)+(36-j-z)*V(r+1) for z in (0,flat-j))
        H=A
    assert H[0]==7979151437161191787500 and H[0]<2**73
    print('rank upper bound',H[0],'< 2^73')
def check_bound():
    peak,j=max((19**j*10**min(32-j,34-2*j),j) for j in range(1,10))
    assert j==2
    assert 2**30*Q(10,9)**261*peak < 2**178
    assert 94*897+178*161-6*736==295*368
    assert Q(26)+Q(65,32)==Q(897,32)
    assert Q(1,2)/(Q(65,32)-2)==16
    print('max at',j,'strip bounds: lower > 2^-94, left < 2^178, right factor <= 2^-6, exponent 295')
if __name__=='__main__':
    graphcheck()
    W=lowercut()
    for S in W:
        if W[S]!=1 or len(S)not in (2,6):continue
        low=len(S)==2
        ends=(1,2)if low else (0,3)
        X=set(S)if low else I-set(S)
        assert tuple(sorted(X))in E
        assert sorted(len(N[t]&X)for t in ends)==[1,1]
        assert all(len(N[t]&set(ends))==1 for t in X)
    print('Boundary pairs verified')
    rank_bound()
    check_strip()
    check_bound()
    print('PASS finite checks only')
