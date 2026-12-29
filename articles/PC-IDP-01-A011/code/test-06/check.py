"""Exact tests of the colored rooted-forest theorem. No dependencies."""
from fractions import Fraction as Q
from itertools import combinations,product
from random import Random
from math import prod

def check(x):
    if not x:
        raise ValueError('identity mismatch')

def det(m):
    if not m:
        return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in m[1:]])
               for j,x in enumerate(m[0]) if x)

def sub(m,I,J):
    return [[m[i][j] for j in J] for i in I]

def subsets(I):
    return [a for r in range(len(I)+1) for a in combinations(I,r)]

def mat(W,x,I):
    return [[x[i]+sum(W[i][k] for k in I) if i==j else -W[i][j]
             for j in I] for i in I]

def green(m,I,n):
    G = [[0]*n for _ in range(n)]
    Z = det(m)
    for i,r in enumerate(I):
        for j,s in enumerate(I):
            minor = [v[:i]+v[i+1:] for k,v in enumerate(m) if k!=j]
            G[r][s] = Q((-1)**(i+j)*det(minor),Z)
    return G

def app(G,b):
    return [sum(v*w for v,w in zip(r,b)) for r in G]

def law(W,x,z,I):
    n = len(W)
    for A in subsets(I):
        R = mat(W,x,A)
        B = mat(W,z,[i for i in I if i not in A])
        mass = det(R)*det(B)
        if mass:
            yield A,mass,green(R,A,n)

def mean(rows,w):
    return sum(a*b for a,b in zip(rows,w))/sum(w,Q(0))

def run(W,x,z,b):
    n = len(W)
    I = range(n)
    reach = [[i==j or W[i][j]>0 for j in I] for i in I]
    for k,i,j in product(I,repeat=3):
        reach[i][j] |= reach[i][k] and reach[k][j]
    U = mat(W,[x[i]+z[i] for i in I],I)
    G = green(U,I,n)
    h = app(G,b)
    data = list(law(W,x,z,I))
    check(sum(t[1] for t in data)==det(U))
    mu = [Q(t[1],det(U)) for t in data]
    # Independent off-diagonal perturbation, even at singular red sets.
    M = [[(3*i+5*j+i*j+2)%11-5 for j in I] for i in I]
    def shift(K,S):
        return [[K[r][c]+M[a][d] for c,d in enumerate(S)]
                for r,a in enumerate(S)]
    check(sum(det(shift(mat(W,x,A),A))*
              det(mat(W,z,[i for i in I if i not in A]))
              for A in subsets(I))==det(shift(U,I)))
    R = [i for i in I if x[i]]
    # All expected minors in the columns with nonzero red grounding.
    for C in subsets(R):
        for A in combinations(I,len(C)):
            check(sum(p*det(sub(t[2],A,C)) for t,p in zip(data,mu))
                  ==det(sub(G,A,C)))
    HH = [app(t[2],b) for t in data]
    cov = [[sum(p*(v[i]-h[i])*(v[j]-h[j]) for v,p in zip(HH,mu))
            for j in I] for i in I]
    for i,j in product(I,repeat=2):
        check(cov[i][j]>=0)
        check((cov[i][j]>0)==any(b[k] and reach[i][k] and reach[j][k]
                                for k in I))
        # Strict positive definiteness on common reachable source columns.
        T = [k for k in R if reach[i][k] and reach[j][k]]
        def form(k,l):
            return sum(p*(g[i][k]-G[i][k])*(g[j][l]-G[j][l])
                       for (_,_,g),p in zip(data,mu))
        F = [[form(k,l) for l in R] for k in R]
        for k,l in product(R,repeat=2):
            check(form(k,l)==form(l,k))
            if k not in T or l not in T:
                check(form(k,l)==0)
        for k in range(1,len(T)+1):
            check(det(subform(F,R,T[:k]))>0)
    for u in I:
        J = [i for i in I if i!=u]
        c = [W[i][u] for i in I]
        a = W[u]
        xx = [x[i]+c[i] for i in I]
        bb = [b[i]+c[i]*h[u] for i in I]
        inner = list(law(W,xx,z,J))
        Z = sum(t[1] for t in inner)
        check(Q(Z,det(U))==G[u][u])
        for s in J:
            terms = []
            for A,_,g in inner:
                o,H = app(g,c),app(g,bb)
                d = x[u]+sum(a[i]*(1-o[i]) for i in A)
                r = b[u]-x[u]*h[u]+sum(a[i]*(H[i]-h[u]) for i in A)
                check(d>0 or d==r==0)
                recur = sum(a[i]*(H[i]-h[i])*(H[s]-h[s]) for i in J)
                slack = h[u]**2*o[s]*(z[u]+sum(a[i] for i in J if i not in A))
                terms.append(recur+slack+(o[s]*Q(r*r,d) if d else 0))
            check(G[u][u]*mean(terms,[t[1] for t in inner])==cov[u][s])

def subform(F,R,T):
    return sub(F,[R.index(t) for t in T],[R.index(t) for t in T])

if __name__=='__main__':
    count = 0
    for mask in range(64):
        W = [[0]*3 for _ in range(3)]
        for k,(i,j) in enumerate((i,j) for i,j in product(range(3),repeat=2)
                                 if i!=j):
            W[i][j] = ((mask>>k)&1)*(k%3+1)
        for x in product([0,2],repeat=3):
            run(W,x,[3,1,2],[x[0],-x[1]*2,x[2]*3])
            count += 1
    print('directed graphs on three vertices, with red masks:',count)
    rand = Random(261202155)
    for n in (4,5):
        for _ in range(12):
            W = [[rand.randrange(4) if i!=j else 0 for j in range(n)]
                 for i in range(n)]
            x = [rand.randrange(4) for _ in range(n)]
            z = [rand.randrange(1,6) for _ in range(n)]
            run(W,x,z,[a*rand.randrange(-5,6) for a in x])
    print('larger directed samples: 24')
    print('PASS minor, covariance, support, rank and recursion checks')
