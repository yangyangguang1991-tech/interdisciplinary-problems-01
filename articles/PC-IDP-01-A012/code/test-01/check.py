"""Checks independent of the two interior enumeration programs."""
from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
from math import comb
from pathlib import Path
from random import Random
from struct import unpack
import sys
from spec39 import form,state,score,partitions,star,hubs,fits
from polar39 import relation
def check(x,detail="cross-check"):
    if not x:raise ArithmeticError(detail)

def graph(k,d,e,s):
    a=sorted((1<<i)+(1<<j)for i,j in combinations(range(d),2))
    E=[tuple(k+i for i in range(d) if r>>i&1)for j,r in enumerate(a)if e>>j&1]
    return E+[(i,k+j)for i in range(k) for j in range(d)if s>>(i+j*k)&1]

def join(p,a,b):
    if p[a]==p[b]:return p
    return tuple(p[a] if u==p[b] else u for u in p)
def raw(k,d,E):
    # Enumerate individual edge choices, without grouping by interior partition.
    masks=[3,5,6,9,10,12]
    def walk(a):
        p=tuple(range(k+d))
        while a:
            i=a&-a
            p=join(p,*E[i.bit_length()-1])
            a-=i
        t=sum(1<<masks.index((1<<i)+(1<<j))for i,j in combinations(range(k),2)
              if p[i]==p[j])
        return t,len(set(p)-set(p[:k]))
    states=[walk(a)for a in range(1<<len(E))]
    pad=d-len({i for edge in E for i in edge if i>=k})
    return Counter((a,b,x+y-2*pad)for (a,x),(b,y)in zip(states,reversed(states)))

def sample(k,d,path):
    with path.open('rb') as f:
        def word():return unpack('<i',f.read(4))[0]
        n=word()
        keys=[word()for _ in range(n)]
        seen=set();m=0
        while len(seen)<10:
            e=word()
            if e<0:break
            s=word();o=word();nz=word();size=6 if d==5 else 5
            if e in seen or (s.bit_count()+e.bit_count()>13):
                f.seek(nz*(size if d==5 else 8),1);continue
            seen.add(e)
            D=Counter()
            for i in range(nz):
                a=unpack('<H',f.read(2))[0] if d==5 else word()
                x,y=keys[a//size//n],keys[a//size%n]
                D[x,y,a%size]=word()
                if d==5:D[y,x,a%size]=D[x,y,a%size]
            E=graph(k,d,e,s)
            check(raw(k,d,E)==D,(k,d,e,s))
            m+=1<<len(E)
        check(len(seen)>=8)
        print('interior sample',k,d,len(seen),m)

def poset_tests():
    cases=0
    for k in (3,4):
        S=list(partitions(k))
        a0=[(1<<i)+(1<<j) for i,j in combinations(range(k),2)]
        for side in ('lower','upper'):
            v=form(k,side)
            for a,b in product(S,repeat=2):
                def below(p,q):return all(not fits(p,e) or fits(q,e) for e in a0)
                z=[0]*(2*k)
                for (p,q),l in v.items():
                    r=int(below(a,p)and below(b,q))+int(below(a,q)and below(b,p))
                    for j,u in enumerate(l):z[j]+=r*u
                c,d=score(a,b,side)
                j=2*k-len(set(a))-len(set(b))
                check(z==[2*(c*comb(j,i)+(d*comb(j,i-1) if i else 0))for i in range(2*k)])
                cases+=1
        for t in hubs(k):
            C=raw(k,1,graph(k,1,0,t))
            for a,b in product(S,repeat=2):
                m,n=star(a,b,t)
                for x in (0,3):
                    check(m+n*x==sum(v*(1+x)**(1-j) for (i,l,j),v in C.items()
                          if i&~relation(a)==0 and l&~relation(b)==0))
                cases+=1
    print('inversion and individual star evaluations',cases)
def counterexample():
    E=[(0,1),(0,2),(1,4),(2,4),(3,4)]
    def st(a):
        p=tuple(range(5))
        for i,(u,v) in enumerate(E):
            if a>>i&1:
                if p[u]==p[v]:return (0,)*6
                p=join(p,u,v)
        w=(p[0],p[3],p[1],p[2])
        x,y,j=state(w)
        return 1,int(x),int(y),int(x*y),int(j),int(j)*(1 if w[0]==w[2] else -1)
    s=list(map(st,range(32)))
    m=lambda i,j:sum(a[i]*b[j]for a,b in zip(s,reversed(s)))
    v=m(0,4)-m(0,3)+m(1,2)
    check((v,m(5,5))==(-2,0))
    print('square obstruction',v,m(5,5))
def chain():
    rng=Random(4500)
    S=[(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,0,1)]
    def randlaw():
        D=[rng.randrange(1,9)for _ in S]
        return [F(t,sum(D)) for t in D]
    def data(T,h):
        x,u,w,p=[sum(a*b for a,b in zip(T,t))for t in
                 ([0,1,0,1,0],[0,0,1,1,0],[0,0,0,1,0],[0,0,0,0,1])]
        z=p-h*(w-x*u)
        return x,u,p,z,p*(1-h*x),p*(1-h*u)
    for i in range(90):
        h=F(1+i%9,10)
        A,B=randlaw(),randlaw()
        x,u,p,a,r,s=data(A,h)
        v,y,l,b,t,f=data(B,h)
        Z=1-h*u*v
        C=Counter()
        for j,(X,U,P) in enumerate(S):
            for k,(V,Y,L) in enumerate(S):
                C[max(X,P*V),max(Y,L*U),P*L]+=A[j]*B[k]*(1-h*U*V)/Z
        check(sum(C.values())==1)
        X,Y,J,D,M,N=data([C[q]for q in S],h)
        check(X==x+v*a/Z and Y==y+u*b/Z and J==p*l/Z and D==a*b/Z**2)
        check(M*Z**2==r*t+h*p*l*v*(A[0]+(1-h)*A[1]))
        check(N*Z**2==f*s+h*p*l*u*(B[0]+(1-h)*B[2]))
    print("rational gluing tests",90)
def small():
    # Direct expansion after q=1/b, b=1+t, without either padding or division.
    ct=colors=0
    for k in (3,4):
        pairs=list(combinations(range(k),2))
        for d in (0,1):
            n=k+d
            for edges in range(1<<len(pairs)):
                E=[p for i,p in enumerate(pairs) if edges>>i&1]
                for arms in (hubs(k) if d else [0]):
                    graph0=E+[(k,i) for i in range(k) if arms>>i&1]
                    rows=[[0]*(2*n+1) for r in range(2)]
                    for a in range(1<<len(graph0)):
                        R=S=tuple(range(n))
                        for i,(v,w) in enumerate(graph0):
                            if a>>i&1:R=join(R,v,w)
                            else:S=join(S,v,w)
                        x,u,p=state(R[:k]);y,v,r=state(S[:k])
                        j=2*n-2-len(set(R))-len(set(S))
                        for i,(coeff,e,shift) in enumerate([(x*(u-v-r),j,0),
                             (2*p,j+1,0),(-x*(u-v+r),j,1)]):
                            if not coeff:continue
                            check(e>=0)
                            for h in range(e+1):
                                rows[min(1,i)][h+shift]+=coeff*comb(e,h)
                        colors+=1
                    check(min(map(min,rows))>=0,(k,d,edges,arms,rows))
                    ct+=1
    print('direct checks with zero or one internal vertex',ct,colors)
if __name__=="__main__":
    counterexample();poset_tests();chain();small()
    if '--quick' not in sys.argv:
        base=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parent
        for d,p in [(4,'in39-'),(5,'five39-')]:
            for k in (3,4):sample(k,d,base/(p+str(k)+'.bin'))
    print('PASS requested independent checks')
