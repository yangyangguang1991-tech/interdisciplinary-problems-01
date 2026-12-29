"""Four exposed vertices and no probe-edge enumeration. Standard library."""
from collections import Counter
from math import comb, prod
from hashlib import sha256

def combine(x,indices):
    if not indices:return x
    hit={x[i]for i in indices}
    return tuple(min(hit)if s in hit else s for s in x)

def projection():
    # Terminal order 0,1,2,7. Keep 3,4,5 only through their attached subsets.
    f=Counter({((0,1,2,3),0,0,0,0):1})
    for _ in range(3):
        g=Counter()
        for (x,z,a,b,e),n in f.items():
            for mask in range(16):
                S=[i for i in range(4) if mask>>i&1]
                y=combine(x,S)
                g[y,z+int(not S),a+(0 not in S)+(1 not in S),
                  b+(2 not in S),e+(3 not in S)]+=n
        f=g
    Z,R,S,J,T=[Counter() for _ in range(5)]
    for (x,z,a,b,e),n in f.items():
        for mask in range(8):
            I=[i for i in range(3) if mask>>i&1]
            A,B,_,Y,X=y=combine(x+(4,),I+[4])
            k=(z+len(set(y))-1,a,b,(0 not in I)+(1 not in I),int(2 not in I),e)
            Z[k]+=n
            if A==B:R[k]+=n
            if X==Y:S[k]+=n
            if A==B and X==Y:J[k]+=n
            if A!=B and {A,B}=={X,Y}:T[k]+=n
    assert sum(Z.values())==2**15
    return Z,R,S,J,T

def mul(a,b):
    r=Counter()
    for (i,A,B,C,D,E),s in a.items():
        for (j,F,G,H,I,J),t in b.items():
            r[i+j,A+F,B+G,C+H,D+I,E+J]+=s*t
    return r

def check_cover(data):
    from math import isqrt
    import json
    from pathlib import Path
    rows=json.loads(Path(__file__).with_name('cover43.json').read_text('utf8'))
    assert len(rows)==64
    assert all(i<2 or c>0 for c,i,e in data)
    for r,steps in enumerate(rows):
        mask,j=divmod(r,2)
        budget=Counter()
        for c,i,e in data:
            if i==j+1:budget[e]+=2*i*c*10**8
            if i==j:
                for k in range(5):
                    if mask & (1<<k):
                        u=e[:k]+(e[k]+1,)+e[k+1:]
                        budget[u]+=e[k]*c*10**8
        negatives={e for e in budget if budget[e]<0}
        for E,U,x,y in steps:
            assert len(E)==len(U)==5 and all(type(v) is int for v in E+U+[x,y])
            e,u=tuple(E),tuple(U)
            assert min(x,y)>=0
            v=tuple(2*i-z for i,z in zip(e,u))
            assert e in negatives and u not in negatives and v not in negatives
            budget[u]-=x
            budget[v]-=y
            budget[e]+=isqrt(4*x*y)
        assert min(budget.values())>=0 and sum(budget.values())>0
    print('replayed',len(rows),'rows',sum(map(len,rows)),'pairs')

def verify():
    Z,R,S,J,T=projection()
    p=mul(Z,T)
    c=mul(Z,J)
    c.subtract(mul(R,S))
    for k,v in c.items():
        p[k]-=v
        p[(k[0]+1,)+k[1:]]+=v
    assert all(not v or k[0]>=2 for k,v in p.items())
    data=sorted((v,k[0]-2,k[1:]) for k,v in p.items() if v)
    print('polynomial hash',sha256(str(data).encode()).hexdigest())
    print('number of terms',len(data))
    check_cover(data)
    nums=[3361440,7829674,53583,1531163,119260]
    from fractions import Fraction
    q=Fraction(112075,10**10)
    X=[Fraction(10**8,i) for i in nums]
    def direct(H):
        return sum(v*q**k[0]*prod(x**i for x,i in zip(X,k[1:]))
                   for k,v in H.items())
    z,r,s,j,t=map(direct,[Z,R,S,J,T])
    assert z*t < (1-q)*(z*j-r*s)
    print('fixed weights: negative')
    # Bound the unsubtracted four masses from truncated binomial expansions.
    L=[30,13,1847,65,835]
    d=10**13
    for n in [0,112040668,112040671]:
        low=[];high=[]
        for l in L:
            assert l*n*2<d
            values=[comb(l,i+1)*n**i*d**(14-i) for i in range(15)]
            low.append(sum(values))
            high.append(sum(values)+values[-1])
        def weights(X):
            return {k:n**k[0]*d**(7-k[0]+14*(15-sum(k[1:])))*
                    prod(x**j for x,j in zip(X,k[1:])) for k in Z}
        def mass(X):
            w=weights(X)
            return [sum(v*w[k] for k,v in H.items()) for H in (Z,R,S,J,T)]
        z,r,s,j,t=mass(low)
        U,V,W,K,B=mass(high)
        lo=d*z*t-(d-n)*(U*K-r*s)
        hi=d*U*B-(d-n)*(z*j-V*W)
        if n:
            assert lo<=hi and (hi<0 if n==112040668 else lo>0)
            print('numerator',n,'direct determinant sign',1 if lo>0 else -1)
        else:
            # With zero cluster weight the q^2 factor must be removed.
            assert lo==hi==0
            c0=sum(v*prod(x**a for x,a in zip(L,e))for v,i,e in data if i==0)
            assert c0<0
            print('connected limit',c0)

if __name__=='__main__':
    if not __debug__:raise ValueError('enable assertions')
    verify()
