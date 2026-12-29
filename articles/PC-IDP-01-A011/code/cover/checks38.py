"""Independent finite checks. Python 3.10+, standard library."""
from itertools import combinations,combinations_with_replacement,product,permutations
from math import prod
from collections import Counter
from fractions import Fraction as F
from random import Random
from pathlib import Path
d=Path(__file__).resolve().parent
def chk(b):
    if not b: raise ValueError("failed independent check")
def connect(p,i,j):
    if p[i]==p[j]:return
    return tuple(p[i] if x==p[j] else x for x in p)
def count(x):
    return bin(x).count('1')

def neg():
    # Squarefree labeling of the nine-vertex counterexample.
    E=[(3,4),(0,5),(1,5),(3,5),(0,6),(2,6),(3,6),
       (0,7),(1,7),(4,7),(0,8),(2,8),(4,8)]
    def state(S):
        p=tuple(range(9))
        for i,(a,b) in enumerate(E):
            if S>>i&1:
                p=connect(p,a,b)
                if not p:return -1
        return sum((p[a]==p[b])<<i for i,(a,b) in
                   enumerate([(0,1),(0,2),(1,2)]))
    x=[state(i) for i in range(8192)]
    h=Counter((i,j) for i,j in zip(x,reversed(x)) if i>=0 and j>=0)
    Z=tuple(h[t] for t in [(0,7),(1,2),(1,4),(2,4),(0,4),(4,4)])
    chk(Z==(310,228,28,28,24,4))
    D=Z[0]-sum(Z[1:4])
    chk(D==26 and h[0,4]-D==-2)
    chk(min(count(q) for q in range(512)
            if all((q>>a|q>>b)&1 for a,b in E))==5)
    print("negative test",len(x),Z,"defect",D,"upper",-2)

def markings(k,m):
    # Sort the k incidence columns rather than permuting the k cover vertices.
    perms=[p for p in permutations(range(m))
           if (p[0]==0 if m==3 else set(p[:2]) in ({0,1},{2,3}))]
    maps=[[sum(((j>>p[i])&1)<<i for i in range(m)) for j in range(1<<m)]
          for p in perms]
    res=Counter()
    for x in combinations_with_replacement(range(1<<m),k):
        r=[tuple(j for j,t in enumerate(x) if (t>>i)&1) for i in range(m)]
        if min(map(len,r))==0:continue
        y=[a for a in r if len(a)==1]
        if len(y)!=len(set(y)):continue
        cost=sum(max(len(a)-2,0) for a in r)
        if cost>2*k-4:continue
        if all(x<=tuple(sorted(t[i] for i in x)) for t in maps):
            res[cost]+=1
    return [res[i] for i in range(2*k-3)]

def audit():
    for k in (4,5):
        t=(d/'Cover38.log').read_text().split(
            'PASS connectivity coefficients on cover '+str(k))[0].split(
            'PASS connectivity coefficients on cover 4')[-1]
        for m in (3,4):
            a=t.split('query size '+str(m))[-1].split('query size')[0]
            rows=[list(map(int,z.split())) for z in a.splitlines()
                  if z[:1].isdigit()]
            chk([z[2] for z in rows]==markings(k,m))
            chk(sum(z[7] for z in rows)==0)
            chk(sum(z[11] for z in rows)==29*(k==5 and m==3))
            print("marking audit k, size, orbits, tests",k,m,
                  sum(z[2] for z in rows),sum(z[3] for z in rows))
    lg=(d/'Ports38.log').read_text()
    for k in (5,6):
        t=lg.split('k '+str(k)+' Bell ')[-1].split('PASS')[0]
        a=[list(map(int,s.split())) for s in t.splitlines()[1:] if s[:1].isdigit()]
        z=[sum(t) for t in zip(*a)]
        chk(len(a)==2*k-3)
        if k==5:
            v=(d/'Cover38.log').read_text().split('core totals ')[-1].splitlines()[0]
            chk(list(map(int,v.split()))==[z[j] for j in (4,8,9,10)])
        print('all inside',k,'orbits, labeled, tests',z[1],z[2],z[4])

def num(p):
    vals=[]
    for a in p:
        if a not in vals:vals.append(a)
    return tuple(vals.index(a) for a in p)
def direct(stars,edges):
    # Process the original edge choices at each vertex.
    M=Counter({tuple(range(4)):1})
    for star in stars:
        H=Counter()
        for p,t in M.items():
            for u in range(16):
                P=p+(4,)
                for i,w in enumerate(star):
                    if u>>i&1:
                        P=connect(P,i,4)
                        if not P:break
                if P:H[num(P[:4])]+=t*prod(w for j,w in enumerate(star) if u>>j&1)
        M=H
    for i,j,w in edges:
        for p,t in list(M.items()):
            P=connect(p,i,j)
            if P:M[num(P)]+=t*w
    Z=sum(M.values());D=M[tuple(range(4))]
    A=B=U=Y=0
    for p,t in M.items():
        a=connect(p,0,1);b=connect(p,2,3)
        if a:A+=t
        if b:B+=t
        if a and connect(a,2,3):U+=t
        elif a and b:Y+=t
    return [F(t,D) for t in (Z,A,B,U,Y)]

def formula(stars,edges):
    S=[];z=w=0
    for h in stars:
        W=1+sum(h)
        z+=F(h[0]*h[1],W);w+=F(h[2]*h[3],W)
        X=[F(h[i]*h[j],W) for i in (0,1) for j in (2,3)]
        S.append((X,F(h[2]+h[3],W),F(h[0]+h[1],W),F(1,W)))
    for i,j,q in edges:
        if (i,j)==(0,1):z+=q
        elif (i,j)==(2,3):w+=q
        else:
            X=[F(0)]*4;X[2*i+j-2]=F(q);S.append((X,0,0,1))
    x=[sum(X[i] for X,*_ in S) for i in range(4)]
    a,b,c,e=x;V=sum(x);U=1+V
    y=a*e+b*c
    E=[0,0];H=[0,0];L=-y+a*b*(c+e)+c*e*(a+b)
    corr=square=0
    for X,r,s,t in S:
        chk(X[0]*X[3]==X[1]*X[2] and r+s+t==1)
        l=X[0]*X[3];m=sum(X)
        y-=2*l;L+=2*t*l
        for i in (0,1):
            for p,q,T,scale in [(2*i,2*i+1,E,r),(i,i+2,H,s)]:
                j,h=X[p],X[q]
                if not j+h:continue
                f=scale*j*h/(j+h)
                T[i]+=f;L+=f*(x[3-p]+x[3-q])
                corr+=f*(x[3-p]+x[3-q])
                square+=scale*(j*x[3-p]-h*x[3-q])**2/(j+h)
        square+=t*sum(X[j]*(x[3-j]-X[3-j])**2 for j in range(4))
        corr+=2*t*l+s*r*l
    J=(a+c)*(b+e)+sum(E);T=(a+b)*(c+e)+sum(H)
    A=U*(1+w)+J;B=U*(1+z)+T
    Z=U*(1+w)*(1+z)+J*(1+z)+T*(1+w)+L
    pair=a*e+b*c+sum(E)*sum(H)-corr
    gap=(a*e-b*c)**2+pair+square
    chk(pair>=0 and square>=0 and gap==A*B-U*Z and (gap>0)==(y>0))
    return [Z,A,B,U,y]

def test():
    rng=Random(1087)
    edges=list(combinations(range(4),2))
    cases=[]
    for i in range(64):
        cases.append(([],[(a,b,1) for l,(a,b) in enumerate(edges) if i>>l&1]))
    for a,b in combinations_with_replacement(range(16),2):
        cases.append(([[(u>>i)&1 for i in range(4)] for u in [a,b]],[]))
    for t in range(180):
        cases.append(([[rng.randrange(8) for _ in range(4)]
                      for j in range(1+t%6)],
                      [(a,b,rng.randrange(10)) for a,b in edges if rng.randrange(2)]))
    for S,E in cases:chk(direct(S,E)==formula(S,E))
    print("graph identities and exact strictness",len(cases))

def sharp():
    total=0
    def verify(p,r,path,z,t):
        edges=[(i,j,v/(1-v)) for i,j,v in zip(path,path[1:],z)]
        Z,A,B,U,Y=direct([],edges)
        chk(Y>0 and (Z-A)/Z==p and (Z-B)/Z==r)
        chk((Z*Y-(A*B-U*Z))/(Z*Y)==t)
    for p,r in product([F(i,5) for i in range(1,5)],repeat=2):
        t=(1+max(p,r))/2
        verify(p,r,[0,2,1,3],[p/t,t,r/t],t)
        total+=1
        if p==r:continue
        t=max(p,r)
        q=min(p,r)/t
        # Two rational outer probabilities with the prescribed product.
        b=(1+q)/2
        path=[2,0,1,3] if p>r else [0,2,3,1]
        verify(p,r,path,[b,t,q/b],t)
        total+=1
    print("sharp range path tests",total)

if __name__=='__main__':
    neg();audit();test();sharp()
    print('PASS finite cross-checks and count totals')
