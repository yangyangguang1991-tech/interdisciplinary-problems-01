"""Exhaust all 5-subsets in GF(9) and all unit phases modulo one global phase.
Pure Python 3.11+. No optional packages, tables, network or random choices.
"""
from itertools import combinations, product
from collections import Counter
from math import comb

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    F=list(product(range(3),repeat=2))
    # x=x0+x1*i, i^2=-1. Trace is twice the constant term.
    def mul(x,y):
        a,b=x
        c,d=y
        return (a*c-b*d)%3,(a*d+b*c)%3
    def tr(x):
        return 2*x[0]%3
    def diff(x,y):
        return (x[0]-y[0])%3,(x[1]-y[1])%3
    def phase(x,a,b):
        return (tr(mul(a,mul(x,x)))+tr(mul(b,x)))%3
    C={(1,0),(2,0),(0,1),(0,2)}
    cosets={frozenset(mul(d,x) for x in C) for d in F[1:]}
    assert len(cosets)==2
    # Encode sign and exponent by an integer in [0,5].
    real=[1,0,-1,-1,0,1]
    omega=[0,1,-1,0,-1,1]
    def amplitude(t,j):
        v=(t%3-j)%3+3*(t//3)
        return real[v],omega[v]
    tested=0
    passing=Counter()
    for S in combinations(F,5):
        tests=[]
        for a,b in product(F,repeat=2):
            tests.append([[amplitude(t,phase(x,a,b)) for t in range(6)] for x in S])
        for r in product(range(6),repeat=4):
            tested+=1
            seq=(0,)+r
            for basis in tests:
                A=B=0
                for X,t in zip(basis,seq):
                    u,v=X[t]
                    A+=u
                    B+=v
                if A*A-A*B+B*B not in (0,9):
                    break
            else:
                # These tests do not participate in pruning.
                s=[1 if t<3 else -1 for t in seq]
                k=s.index(1 if sum(s)<0 else -1)
                center=S[k]
                assert abs(sum(s))==3
                orbit=frozenset(diff(x,center) for x in S if x!=center)
                assert orbit in cosets
                assert sum((t-seq[k])%3 for t in seq)%3==0
                passing[center,orbit]+=1
    assert tested==comb(9,5)*6**4==163296
    assert len(passing)==18 and set(passing.values())=={27}
    assert sum(passing.values())==486
    print("Phase assignments",tested)
    print("Support classes",len(passing))
    print("Projective equality states",sum(passing.values()))

if __name__=="__main__":
    main()
