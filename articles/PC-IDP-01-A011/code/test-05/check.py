"""Enumerate actual forests, then compute response mixtures separately."""
from verify36 import Q, check, det, sub, mat, subsets, green
from itertools import combinations, product
from random import Random

def zero(n):
    return [[0]*n for _ in range(n)]

def add(A,B,c=1):
    for r,t in zip(A,B):
        for j,b in enumerate(t):
            r[j]+=c*b

def partitions(V,edges):
    for E in subsets(edges):
        b={v:v for v in V}
        mass=1
        for i,j,w in E:
            if b[i]==b[j]:
                break
            mass*=w
            r,s=b[i],b[j]
            for v in b:
                if b[v]==s:
                    b[v]=r
        else:
            yield b,mass

def subset_edges(V,E):
    return [(i,j,t) for i,j,t in E if i in V and j in V]

def psd(A):
    A=[row[:] for row in A]
    for i,r in enumerate(A):
        check(r[i]>=0)
        for j in range(i+1,len(A)):
            check(A[j][i]==r[j])
            if r[i]==0:
                check(r[j]==0)
            else:
                for k in range(i+1,len(A)):
                    A[j][k]-=Q(r[j]*r[k],r[i])

def run(n,m,E):
    V,T,I=range(n),range(m),range(m,n)
    W=zero(n)
    for i,j,w in E:
        W[i][j]+=w
        W[j][i]+=w
    dist={}
    for b,t in partitions(V,E):
        p=tuple(sorted(tuple(j for j in T if b[j]==u)
                       for u in set(b[i] for i in T)))
        dist[p]=dist.get(p,0)+t
    D=dist[tuple((i,) for i in T)]
    mix=[]
    for S in subsets(I):
        H=tuple(T)+S
        M=mat(W,[0]*n,H)
        K=sub(M,range(m,len(H)),range(m,len(H)))
        d=det(K)
        if d==0:
            continue
        J=set(I)-set(S)
        phi=sum(t for b,t in partitions(J,subset_edges(J,E)))
        G=green(K,S,n)
        L=[[M[i][j]-sum(W[i][a]*G[a][b]*W[b][j]
                         for a,b in product(S,repeat=2)) for j in T] for i in T]
        mix.append((d*phi,L))
    check(sum(t for t,L in mix)==D)
    mean=zero(m)
    for t,L in mix:
        add(mean,L,Q(t,D))
    for k in range(1,m):
        C=list(combinations(T,k))
        A=zero(len(C))
        for p,t in dist.items():
            if m-len(p)!=k:
                continue
            columns=[[int(i==U[0])-int(i==v) for i in T]
                     for U in p for v in U[1:]]
            r=[det(sub(columns,range(k),J)) for J in C]
            add(A,[[a*b for a in r] for b in r],Q(t,D))
        B=zero(len(C))
        def compound(L):
            return [[det(sub(L,r,s)) for s in C] for r in C]
        for t,L in mix:
            add(B,compound(L),Q(t,D))
        check(A==B)
        add(B,compound(mean),-1)
        psd(B)
        if k==1:
            check(B==zero(len(C)))
    # B here is the last compound difference.
    verts=[{i} for i in I]
    for i,j,t in subset_edges(I,E):
        a,b=[next(S for S in verts if l in S) for l in (i,j)]
        if a!=b:
            a.update(b)
            verts.remove(b)
    many=any(sum(any(W[i][j] for j in S) for i in T)>=3 for S in verts)
    check((B[0][0]>0)==(many and (tuple(T),) in dist))

if __name__=='__main__':
    cases=0
    for m in (3,4):
        n=m+2
        pairs=[(i,j,i+j+1) for i,j in combinations(range(n),2) if j>=m]
        for E in subsets(pairs):
            run(n,m,E)
            cases+=1
    print('terminal to interior edges and one internal edge:',cases)
    rand=Random(35281558)
    for m in (4,5):
        for _ in range(15):
            n=m+3
            E=[(i,j,rand.randrange(1,6)) for i,j in
               rand.sample(list(combinations(range(n),2)),10)]
            run(n,m,E)
    print('PASS forest partitions, Schur complements, PSD, equality; 30 more graphs')
