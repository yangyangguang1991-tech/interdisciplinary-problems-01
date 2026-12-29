"""36 terms. Exact elimination for the (6,3,2) configuration.
Standard library only. Finite tests, no formalization of the reduction.
"""
from itertools import product, permutations
from math import gcd
from collections import Counter
if not __debug__:raise RuntimeError('Run without -O')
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
J=range(3)
S=range(6)
def make(r):
    n=6
    X=[[[] for j in J] for i in J]
    for i,t in enumerate(r):
        for j in J:
            X[i][j]=[([n+e*t+k for k in range(t)]+[n+2*t+j*(2-t)+k for k in range(2-t)]) for e in range(2)]
        n+=2*t+3*(2-t)
    return X,n
def ok(V,X,r,finished=False):
    if not V or len(set(V[:6]))<6:return False
    if not digits(V[:6],[s//2 for s in S],3) or not digits(V[:6],[s%2 for s in S],2):return False
    for i in J:
        for j in J:
            for a,b in X[i][j]:
                if V[a]==V[b]:return False
    if finished:
        if all(Counter(V[q] for q in X[i][0][0][:r[i]])==Counter(V[q] for q in X[i][0][1][:r[i]]) for i in J):return False
        if all(Counter(V[q] for q in X[i][j][0][r[i]:])==Counter(V[q] for q in X[i][0][0][r[i]:]) for i in J for j in (1,2)):return False
    return True
def coord(X,i,j):
    return [(x,2*j+e) for e in range(2) for x in X[i][j][e]]
def go(V,X,r,k,C):
    if k==6:yield V;return
    a,j=k//2,k%2+1
    W=coord(X,a,0)
    i=(j+a)%3
    Z=coord(X,i,j)
    unique=set()
    for perm in permutations(range(4)):
        if r[i]==0 and perm.index(0)>perm.index(1):continue
        if r[i]==2 and a==0 and (perm.index(0)>perm.index(1) or perm.index(2)>perm.index(3)):continue
        eq=[minus(minus(V[x],V[s]),minus(V[Z[l][0]],V[Z[l][1]])) for (x,s),l in zip(W,perm)]
        U=impose(V,eq)
        if not U or U in unique:continue
        unique.add(U)
        if not ok(U,X,r,k==5):continue
        C[k]+=1
        yield from go(U,X,r,k+1,C)
def test(V,X):
    if not V:return False
    for j in J:
        for b in [0,1]:
            row=[V[x] for i in J for x in X[i][j][b]]
            if len(set(row))<6:return False
    return True
def simp(V):
    # canonically represent a linear solution space by pivot rows
    d=len(V[0])
    if not d:return V
    A=[tuple(z) for z in zip(*V)]
    i=0
    piv=[]
    for j in range(len(V)):
        k=next((k for k in range(i,d) if A[k][j]),-1)
        if k<0:continue
        A[k],A[i]=A[i],A[k]
        R=A[i]
        for l in range(d):
            if i!=l and A[l][j]:
                z=linear(R[j],A[l],-A[l][j],R)
                g=gcd(*z)
                A[l]=tuple(t//g for t in z)
        piv.append(j)
        i+=1
        if i==d:break
    return tuple(zip(*(a if a[j]>0 else tuple(-z for z in a) for j,a in zip(piv,A))))
def valid(H):
    return len(set(H))==6 and digits(H,[s//2 for s in S],3) and digits(H,[s%2 for s in S],2)
def prop(V,r,X):
    while V and V[0]:
        a=len(V[0])
        if not test(V,X) or not ok(V,X,r,True):return None
        Y,Z=V[:6],V[-6:]
        T=tuple(map(minus,Z,Y))
        if not valid(Z) or not valid(T):return None
        F=[]
        for Q,R in [(Y,Z),(Z,Y),(T,Y)]:
            A=list(zip(Q,R))
            for j in range(a):
                k=next((i for i,(x,y) in enumerate(A) if x[j]),-1)
                if k<0:continue
                x,y=A.pop(k)
                A=[(linear(x[j],w,-w[j],x),linear(x[j],z,-w[j],y)) if w[j] else (w,z) for w,z in A]
            F.extend(v for u,v in A if any(v))
            if F:break
        if not F:return V
        V=impose(V,F)
    return None
def lift(V,X,r):
    s=len(V[0])
    L=total([minus(V[2*j],V[2*j+1]) for j in J])
    M=total([minus(V[x],V[z]) for i in J for x,z in zip(X[i][0][0][:r[i]],X[i][0][1][:r[i]])])
    if not any(M) or not any(L):return None
    i=next(i for i,t in enumerate(L) if t)
    a,b=M[i],2*L[i]
    if all(b*u==2*a*v for u,v in zip(M,L)):
        if a==b:return None
        return tuple(tuple(b*t for t in w) for w in V)+tuple(tuple(a*t for t in w) for w in V[:6])
    W=tuple(x+(0,)*s for x in V)+tuple((0,)*s+y for y in V[:6])
    return prop(cut(W,M+tuple(-2*t for t in L)),r,X)
def search(V,X,r,A,B,C):
    if not V:return False
    C[len(V[0])]+=1
    # Cancel any exact left-right equalities.
    R={};L={}
    for D,E in [(A,L),(B,R)]:
        for x,s in D:
            u=minus(V[x],V[s-6])
            E.setdefault(u,[]).append((x,s))
    for u in list(L):
        while L[u] and R.get(u):
            L[u].pop();R[u].pop()
    A=sum(L.values(),[]);B=sum(R.values(),[])
    if not A:return True
    if len(V[0])<=1:return False
    x,s=A[0]
    used=set()
    for i,(y,t) in enumerate(B):
        if x==y:continue
        eq=minus(minus(V[x],V[y]),minus(V[s-6],V[t-6]))
        if eq in used:continue
        used.add(eq)
        U=prop(cut(V,eq),r,X)
        if U and search(U,X,r,A[1:],B[:i]+B[i+1:],C):return True
    return False
def run(r):
    X,n=make(r)
    W=unit(n)
    F=[]
    for k in J:
        def sums(j):
            return total([minus(W[x],W[y]) for x,y in coord(X,(j+k)%3,j)])
        F.extend([minus(sums(j),sums(0)) for j in (1,2)])
    W=impose(W,F)
    if not W or not ok(W,X,r):
        print(r,'moments fail',flush=True);return
    C=[0]*6
    H=Counter();D=Counter()
    A,B=([ (x,2*j+b) for j in J for i in J for x in X[i][j][b] ] for b in range(2))
    seen=set()
    for V in go(W,X,r,0,C):
        if not test(V,X):continue
        V=simp(V)
        if V in seen:continue
        seen.add(V)
        H[len(V[0])]+=1
        U=lift(V,X,r)
        if not U:continue
        if search(U,X,r,A,B,D):
            raise AssertionError((r,V))
    print(r,C,sorted(H.items()),'ZERO',flush=True)

if __name__=='__main__':
    for key in ('221','220','211','210','200','111','110','100'):
        run(tuple(map(int,key)))
    print('PASS matching exclusion only')
