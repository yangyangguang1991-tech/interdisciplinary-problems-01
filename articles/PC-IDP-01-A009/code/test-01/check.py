"""Finite graph, path and strip arithmetic checks for the 18-loop paper.
Input graph: C. D. Long, Hexagon 2612.01992v1, equation for the block.
No third-party code. All comparisons are integral or rational.
"""
from itertools import combinations,permutations,product
from math import prod,factorial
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

def paths(i):
    def walk(p):
        for v in N[p[-1]]:
            if v==3:yield p+[3]
            if v in I and v not in p:yield from walk(p+[v])
    return list(walk([i]))
def integral(i,order,path,lo,hi):
    # lo,hi are one for exterior placement and zero for interior.
    r=list(order)
    r.insert(lo,i)
    r.insert(9-hi,3)
    idx={v:k for k,v in enumerate(r)}
    idx[3-i]=-1
    a=[4 if v in I else (-3 if v==i else 0) for v in r]
    for u,v in E:
        if 0 not in (u,v):a[max(idx[u],idx[v])]-=2
    for u,v in zip(path,path[1:]):
        l,h=sorted([idx[u],idx[v]])
        a[l]+=1
        a[h]-=1
    e=[sum(a[:k]) if k<=idx[3] else -sum(a[k:]) for k in range(1,10)]
    assert e[1:8]==[0]*7 and e[0] and e[-1]
    return Q(1,2**(len(path)-2)*e[0]*e[-1])
def check_paths():
    W=lowercut()
    O=[r for r in permutations(sorted(I))
       if all(W[frozenset(r[:k])]==1 for k in range(1,8))]
    assert len(O)==32
    for i in (1,2):
        paths_i=paths(i)
        assert len(paths_i)==61
        H=[Q(0)]*4
        nonzero=0
        for r in O:
            t=[Q(0)]*4
            for p in paths_i:
                if p[1:-1]!=sorted(p[1:-1],key=r.index):continue
                for k,(lo,hi) in enumerate(product((0,1),repeat=2)):
                    t[k]+=integral(i,r,p,lo,hi)
            nonzero+=bool(sum(t))
            H=[a+b for a,b in zip(t,H)]
        print('terminal',i,'orders',len(O),'paths',len(paths_i),'survive',nonzero)
        print('endpoints',*H,'total',sum(H))
        assert nonzero==8 and sum(H)==[Q(13,18),Q(7,9)][i-1]

def check_strip():
    # 3.1415 < pi < 3.1416 by Machin and alternating series.
    def at(n):
        terms=[Q((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(8)]
        return sum(terms),sum(terms[:-1])
    a,b=at(5);c,d=at(239)
    pi=Q(31415,10000)
    assert pi<16*a-4*d<16*b-4*c<pi+Q(1,10000)
    L=Q(257,8)
    sigma=Q(17,8)
    def sinbox(x):
        # sin(pi*x/(2L)) in an outward enclosure, by the Lipschitz bound.
        u=x/(2*L)
        assert 0<u<1
        v=pi*u
        l=v-v**3/6+v**5/120-v**7/5040
        return l-Q(1,10000),l+v**9/factorial(9)+Q(1,10000)
    lower=(pi/(2*L)/sinbox(6+2*sigma)[1])**7/18
    for j in range(1,30,2):
        if j==3:continue
        m=2 if j==1 else 7
        t=sinbox(abs(j-3))[0]/sinbox(3+2*sigma+j)[1]
        assert 0<t<1
        lower*=t**m
    assert lower>Q(1,2**102)
    assert factorial(36)<2**139
    assert 2**63*Q(5,4)**297*19**9*9**32<2**300
    assert -102*257 > 300*41+(-7-175)*216
    print('strip: lower > 2^-102, left < 2^300, gap > 2^-350 if analytic inputs hold')

if __name__=='__main__':
    check_paths()
    check_strip()
    print('PASS finite checks only')
