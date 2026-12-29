"""Exact small-graph checks for Ising §§6-8. Python 3.10+. No downloads."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from collections import Counter

def check(x):
    if not x:
        raise ArithmeticError("small-graph comparison failed")

V=range(4)
F=15
edges=list(combinations(V,2))
def bit(a):
    return 1<<a
def pair(a,b):
    return bit(a)^bit(b)
def mask(*xs):
    s=0
    for x in xs:
        s^=bit(x)
    return s

@lru_cache(None)
def partition(S):
    # With cosh factors removed. For component laws use the pair current
    # recurrence below, with the cosh factors restored after squaring.
    v=Counter({0:Q(1)})
    sq=Q(1)
    for (a,b),t in zip(edges,couplings):
        if (pair(a,b)&S)==pair(a,b):
            old=v.copy()
            for k,y in old.items():
                v[k^pair(a,b)]+=t*y
            sq/=1-t*t
    return v,sq

@lru_cache(None)
def moment(S,*xs):
    if any(not S&bit(i) for i in xs):
        return Q()
    v,_=partition(S)
    return v[mask(*xs)]/v[0]
def G(*xs):
    return moment(F,*xs)
def pairs(a,b,c,d):
    return ((a,b,c,d),(a,c,b,d),(a,d,b,c))
@lru_cache(None)
def J(S,a,b,c,d):
    return (sum(moment(S,i,j)*moment(S,k,l) for i,j,k,l in pairs(a,b,c,d))
            -moment(S,a,b,c,d))/2

def both(S,a,b):
    v,sq=partition(S)
    return sq*v[0]*v[pair(a,b)]
@lru_cache(None)
def conn(S,a,b):
    # Weight for all vertices of S in the marked component.
    z=both(S,a,b)
    for U in range(S):
        if U&S==U and U&bit(a) and U&bit(b):
            z-=conn(U,a,b)*both(S^U,0,0)
    check(z>=0)
    return z
@lru_cache(None)
def law(a,b):
    # Return the *remaining* vertex set after deleting the marked component.
    L=[(F^U,conn(U,a,b)*both(F^U,0,0)/both(F,a,b)) for U in range(16)
       if U&bit(a) and U&bit(b)]
    check(sum(p for S,p in L)==1)
    return L
def D(S,i,l):
    return G(i,l)-moment(S,i,l)
def derivative(u,v,*xs):
    return G(u,v,*xs)-G(u,v)*G(*xs)
def dj(u,v,a,b,c,d):
    return (sum(derivative(u,v,i,j)*G(k,l)+G(i,j)*derivative(u,v,k,l)
       for i,j,k,l in pairs(a,b,c,d))-derivative(u,v,a,b,c,d))/2
def current_tests():
    for a,b,i,l in product(V,repeat=4):
        L=law(a,b)
        check(G(a,b)*sum(p for S,p in L if not S&bit(i))==G(a,i)*G(i,b))
        check(G(a,b)*sum(p*D(S,i,l) for S,p in L)==J(F,a,b,i,l))
        check(G(a,b)*sum(p*((not S&(bit(i)|bit(l)))+D(S,i,l)**2) for S,p in L)
              ==G(i,l)*(G(a,i)*G(b,l)+G(a,l)*G(b,i)))
    for u,v in edges:
        for a,z,w in product(V,repeat=3):
            L=[(d,S,G(c,a)*p) for c,d in [(u,v),(v,u)] for S,p in law(c,a)]
            check(sum(t*moment(S,d,z) for d,S,t in L)==derivative(u,v,a,z))
            check(sum(t*(moment(S,d,z)*D(S,z,w)+moment(S,d,w)*(not S&bit(z)))
                    for d,S,t in L)==G(a,z)*derivative(u,v,z,w))
            for b in V:
                rhs=sum(t*(J(S,d,z,w,b)+sum(moment(S,d,h)*D(S,i,j)
                        for _,h,i,j in pairs(d,z,w,b))) for d,S,t in L)
                check(rhs==dj(u,v,a,z,w,b) and rhs>=0)
    for i,l in product(V,repeat=2):
        val=sum(p*sum(D(S,i,y) for y in V)**2 for S,p in law(l,l))
        check(val==sum(G(a,b)*sum(p*D(S,i,l)**2 for S,p in law(a,b))
                       for a,b in product(V,repeat=2)))
        check(val<=G(i,l)*sum(J(F,i,l,a,b) for a,b in product(V,repeat=2)))
    def H(i,j,u,w):
        return G(i,u)*G(j,w)+G(i,w)*G(j,u)
    for A in combinations_with_replacement(V,4):
        a,b,c,d=A
        for law2 in (((0,0,1),(1,2,3),(3,2,2)),((1,3,1),(2,0,4))):
            lhs=sum(p*G(a,u)*G(d,v)*J(F,b,u,c,v) for u,v,p in law2)**2
            rhs=J(F,*A)*sum(p*q*G(u,w)*G(v,z)*H(i,j,u,w)*H(k,l,v,z)
              for u,v,p in law2 for w,z,q in law2 for i,j,k,l in pairs(*A)[:2])
            check(lhs<=rhs)
    print("visits 256; derivatives 1536; deletion 16; observations 70")

def colors():
    cases=0
    for e in product(range(3),repeat=6):
        m=[pair(a,b) for (a,b),n in zip(edges,e) for _ in range(n)]
        parity=0
        for x in m:
            parity^=x
        if parity!=F:
            continue
        ways=Counter({0:1})
        for x in m:
            tmp=Counter()
            for s,v in ways.items():
                for j in range(4):
                    tmp[s^(x<<(4*j))]+=v
            ways=tmp
        l=ways[F]
        r=[ways[pair(i,j)|(pair(k,h)<<4)] for i,j,k,h in pairs(*V)]
        t,rem=divmod(sum(r)-l,2)
        check(rem==0 and 0<=t<=min(r) and l*l<=sum(x*x for x in r))
        check(all(x*y<=t*(x+y) for x,y in combinations(r,2)))
        cases+=1
    print("four-color graphs",cases)

if __name__=="__main__":
    colors()
    for couplings in ([Q(1,2)]*6,[Q(i,i+3) for i in range(1,7)],
                      [Q(1,3),Q(0),Q(1,4),Q(3,5),Q(0),Q(2,3)]):
        for fun in (partition,moment,J,conn,law):
            fun.cache_clear()
        current_tests()
    print("PASS finite Ising comparisons")
