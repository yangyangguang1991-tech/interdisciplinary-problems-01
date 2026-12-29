"""Thirty terms: exact checks. Python >=3.10, standard library.
A row is a linear form on common free parameters. Two origins are fixed.
No floating point tests, numerical bounds on coordinates or external data.
"""
from itertools import product, permutations, combinations
from fractions import Fraction
from math import gcd
from collections import Counter
if not __debug__:raise RuntimeError('Run without -O')

P=range(5)
J=range(3)
D=range(6)                    # slots 2*j+b
perms=list(permutations(J))
def choices(k):
    U=set(range(k))
    # Every k-subset is affine-equivalent to U.
    images={frozenset((a*i+c)%5 for i in U) for a in range(1,5) for c in P}
    assert images=={frozenset(x) for x in combinations(P,k)}
    units={a for a in range(1,5) for c in P if {(a*i+c)%5 for i in U}==U}
    seen=set()
    for rest in product(P,repeat=5):
        t=(0,)+rest
        if t in seen: continue
        for j in perms:
            for b in (0,1):
                v=[t[2*h+(s^b)] for h in j for s in (0,1)]
                for a in units:
                    seen.add(tuple(a*(x-v[0])%5 for x in v))
        yield t
    assert len(seen)==5**5

def table(k):
    # names 0..5 are Y. Repeated x names encode the T-fibres.
    return [[6+2*i+s%2 if i<k else 6+2*k+3*(i-k)+s//2
             for i in P] for s in D]
def unit(n):
    # First y and first x are zero. Both translations preserve the equations.
    free=[j for j in range(n) if j not in (0,6)]
    return tuple(tuple(int(i==j) for j in free) for i in range(n))
def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))
def linear(a,u,b,v):
    return tuple(a*x+b*y for x,y in zip(u,v))
def total(rows):
    return tuple(map(sum,zip(*rows)))
def cut(V,e):
    # Impose e = 0. Write free coordinates other than j as a times new ones.
    if not any(e): return V
    g=gcd(*e)
    j=min((i for i,x in enumerate(e) if x),key=lambda i:abs(e[i]))
    a=e[j]//g
    d=tuple(x//g for x in e[:j]+e[j+1:])
    def elim(v):
        h=v[:j]+v[j+1:]
        return h if a==1 and not v[j] else linear(a,h,-v[j],d)
    return tuple(elim(v) for v in V)

def digits(vectors,dig,p):
    # Carry a prescribed digit by the SAME row operations as on the form.
    # A pivot of minimum p-order makes the multiplier of every target a unit.
    R=list(zip(vectors,dig))
    for j in range(len(vectors[0])):
        if not any(v[j] for v,c in R): continue
        q=1
        while all(v[j]%(q*p)==0 for v,c in R): q*=p
        i=next(i for i,(v,c) in enumerate(R) if v[j]%(q*p))
        w,b=R.pop(i)
        a=w[j]//q
        R=[(linear(a,v,-(v[j]//q),w),(a*c-(v[j]//q)*b)%p)
           if v[j] else (v,c) for v,c in R]
    return all(not any(v) and c%p==0 for v,c in R)

def allowed(V,X,k,slots):
    Y=[V[s] for s in slots]
    if len(set(Y))!=len(Y): return False
    if not digits(Y,[s%2 for s in slots],2): return False
    if not digits(Y,[s//2 for s in slots],3): return False
    L={X[s][i]:i for s in slots for i in P}
    if not digits([V[x] for x in L],list(L.values()),5): return False
    if len(slots)==6:
        if all(V[X[0][i]]==V[X[1][i]] for i in range(k)): return False
        if all(V[X[0][i]]==V[X[s][i]] for i in range(k,5) for s in (2,4)):
            return False
    return True

def bmatch(X,t,j):
    choices=[]
    for c in P:
        pairs=[]
        for z in (0,1):
            E=[]
            for b in (0,1):
                s=2*j+(b^z)
                x,y=X[b][(c+t[b])%5],X[s][(c+t[s])%5]
                if x==y: break
                E.append((x,y,b,s))
            if len(E)==2: pairs.append(E)
        choices.append(pairs)
    for g in product(*choices): yield sum(g,[])
def apply_b(V,E):
    for x,y,b,s in E:
        V=cut(V,minus(minus(V[x],V[y]),minus(V[b],V[s])))
        if not V[0] or V[b]==V[s]: return None
    return V
def columns(k,X,C):
    start=unit(max(sum(X,[]))+1)
    for t in choices(k):
        C[0]+=1
        left=[]
        for r in bmatch(X,t,1):
            U=apply_b(start,r)
            if U and allowed(U,X,k,[0,1,2,3]): left.append(U)
        C[1]+=len(left)
        if not left: continue
        for s in bmatch(X,t,2):
            R=apply_b(start,s)
            if not R or not allowed(R,X,k,[0,1,4,5]):continue
            for U in left:
                C[2]+=1
                V=apply_b(U,s)
                if V and allowed(V,X,k,D):
                    C[3]+=1
                    yield V

def sides(V,X,b):
    return {t:[total([V[X[2*j+b][(i+t[j])%5]] for j in J]) for i in P]
            for t in product(*([P]*3 if b else [(0,),P,P]))}
def impose(V,F):
    # Update V and the yet-unused forms in a common basis.
    while F:
        v=F.pop()
        if not any(v): continue
        if len(v)==1:return None
        A=cut(V+tuple(F),v)
        F=list(A[len(V):])
        V=A[:len(V)]
    return V
def has_match(V,X,t,z,i,k):
    # A single projected colour. Each permutation matches three pairs.
    for perm in perms:
        E=[]
        for j,h in enumerate(perm):
            a,b=2*j,2*h+1
            x,y=X[a][(i+t[a])%5],X[b][(i+t[b])%5]
            E.append(linear(z.denominator,minus(V[x],V[y]),
                            -z.numerator,minus(V[a],V[b])))
        W=impose(V,E)
        if W and allowed(W,X,k,D):return True
    return False
def check(V,X,k,C,H):
    right=sides(V,X,1)
    for u,L in sides(V,X,0).items():
        for v,R in right.items():
            h=[minus(a,b) for a,b in zip(L,R)]
            W=impose(V,[minus(a,h[0]) for a in h[1:]])
            if not W or not allowed(W,X,k,D): continue
            t=tuple(x for pair in zip(u,v) for x in pair)
            N=total([minus(W[X[2*j][t[2*j]]],W[X[2*j+1][t[2*j+1]]]) for j in J])
            if not any(N): continue
            C[4]+=1
            T=total([minus(W[2*j],W[2*j+1]) for j in J])
            q=next(i for i,x in enumerate(T) if x)
            z=Fraction(N[q],T[q])
            assert z and all(x==z*y for x,y in zip(N,T))
            H[z]+=1
            if z==1: C[5]+=1; continue
            if all(has_match(W,X,t,z,i,k) for i in P): C[6]+=1

def example():
    Y=[28,43,14,29,0,15]
    X=[[-25,16,17,18,4],[5,16,17,18,4],
       [-25,-24,2,3,4],[5,-24,2,3,4],
       [-25,-24,-38,-12,-11],[5,-24,-38,-12,-11]]
    assert all(v%5==i for r in X for i,v in enumerate(r))
    lines={}
    for s in D:
        for x in X[s]:lines.setdefault(x,[]).append(Y[s])
    assert {2,3}<=set(map(len,lines.values()))
    for ys in lines.values():
        # Coefficients in the basis 1, zeta_6.
        roots=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
        assert total([roots[y%6] for y in ys])==(0,0)
    assert len({tuple(sorted(x-Y[s] for s in (2*j,2*j+1) for x in X[s]))
                for j in J})==1
    assert all(y%3==(s//2+1)%3 for s,y in enumerate(Y))
    t=Fraction(sum((-1)**s*sum(X[s]) for s in D),
               5*sum((-1)**s*Y[s] for s in D))
    assert t==Fraction(2,5)
    m=[min(5*x-2*Y[s] for s in range(b,6,2) for x in X[s]) for b in (0,1)]
    assert m==[-190,-220]
    print('example slope',t,'minima',*m)

if __name__=='__main__':
    example()
    H=Counter()
    for k in range(1,5):
        X=table(k)
        C=[0]*7
        cases=list(columns(k,X,C))
        print('U',k,'first four',C[:4],flush=True)
        for V in cases: check(V,X,k,C,H)
        print('U',k,'all',C,flush=True)
        assert C[6]==0 and C[3:6]==[[1,4,0],[29,226,0],[34,244,192],[0,0,0]][k-1]
    print('slopes', ' '.join('%s:%d'%(z,H[z]) for z in sorted(H)))
    assert sum(H.values())==474 and H[1]==192
    print('PASS finite exclusion only')
