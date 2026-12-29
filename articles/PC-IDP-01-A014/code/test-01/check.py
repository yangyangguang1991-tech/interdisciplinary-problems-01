"""Finite checks for the cycle of chambers and the strip inequality."""
from collections import deque
from itertools import combinations
from fractions import Fraction as F

def build(d):
    # K4 seed, path tree 0-1-2-3. Intermediate and root blocks K_{d,d}.
    seed=[(0,1),(2,1),(2,3),(0,2),(0,3),(1,3)]
    order=8
    N=2*d*order
    w=(d+1)//2
    t=0; orientation=[]
    for i in range(4):
        t+=sum(int(v==i)-int(u==i) for u,v in seed)
        a=(w+t+1)//2
        orientation+=[(a,a-t)]*2
    assert t==0
    adj=[set()for _ in range(N)]
    def link(x,y):
        assert x!=y and y not in adj[x] and x//d%2!=y//d%2
        adj[x].add(y);adj[y].add(x)
    left=[];right=[];centers=[]
    for j in range(order):
        a,b=orientation[j-1];c,h=orientation[j]
        u=sum(2*x==j for x,y in seed)
        v=sum(2*y==j for x,y in seed)
        m=b+c+u
        assert m==a+h+v and m<=d
        cut=sum(2*x==j or 2*y==j for x,y in seed[:3])
        L=[2*j*d+i for i in range(d)]
        R=[x+d for x in L]
        missing=[(L[k],R[k])for k in range(m)]
        if cut:
            if j//2%2==0:
                centers.append(L[0])
                missing[:cut]=[(L[0],R[k])for k in range(cut)]
            else:
                centers.append(R[0])
                missing[:cut]=[(L[k],R[0])for k in range(cut)]
        for x in L:
            for y in R:
                if (x,y)not in missing:link(x,y)
        left.append(deque(x for x,y in missing))
        right.append(deque(y for x,y in missing))
    for x,y in seed:link(left[2*x].popleft(),right[2*y].popleft())
    for j,(a,b) in enumerate(orientation):
        k=(j+1)%order
        for _ in range(a):link(left[j].popleft(),right[k].popleft())
        for _ in range(b):link(right[j].popleft(),left[k].popleft())
    assert not any(left+right)
    assert all(len(x)==d for x in adj)
    assert all(centers[i]in adj[centers[i+1]]for i in range(3))
    return adj

def connectivity(adj,d):
    # Unit capacities on vertices. Check all nonadjacent pairs by augmenting.
    N=len(adj)
    links=[[]for _ in range(2*N)];cap={}
    def arc(x,y,k):
        links[x].append(y);links[y].append(x)
        cap[x,y]=k;cap[y,x]=0
    for i,s in enumerate(adj):
        arc(i,i+N,1)
        for j in s:arc(i+N,j,d)
    used=0
    for i,j in combinations(range(N),2):
        if j in adj[i]:continue
        used+=1
        s=i+N;c=cap.copy()
        for _ in range(d):
            prev={s:s};queue=deque([s])
            while queue and j not in prev:
                x=queue.popleft()
                for y in links[x]:
                    if y not in prev and c[x,y]:
                        prev[y]=x;queue.append(y)
            assert j in prev
            x=j
            while x!=s:
                y=prev[x];c[y,x]-=1;c[x,y]+=1;x=y
    return used

def strip(n,q,v):
    # n two-vertex layers between two terminals, two edges per cut.
    T=2*n+1
    cuts=[[(0,1),(0,2)]]+[[(i,i+2),(i+1,i+3)]
        for i in range(1,2*n-1,2)]+[[(T-2,T),(T-1,T)]]
    edges=sum(cuts,[])+[(i,i+1)for i in range(1,T,2)]
    A=B=good=0
    for m in range(1<<len(edges)):
        x=list(range(T+1))
        for i,(a,b) in enumerate(edges):
            if m>>i&1:
                x=[x[a]if r==x[b]else r for r in x]
        k=len(set(x))
        if x[0]==x[T]:
            wt=v**m.bit_count()*q**(k-1)
            B+=wt
            ok=[1]+[m>>i&1 for i in range(2*(n+1),len(edges))]+[1]
            good+=wt*sum(r*s for r,s in zip(ok,ok[1:]))
        else:A+=v**m.bit_count()*q**(k-2)
    p=F(v,v+max(q,1))
    assert (n+1)*p*p*B<=good<=((1+v)**2-1)*A


def partition(m,edges,q):
    from collections import Counter
    Z=Counter({tuple(range(m)):F(1)})
    for i,j,v in edges:
        H=Z.copy()
        for a,x in Z.items():
            t=min(a[i],a[j])
            key=tuple(t if z in (a[i],a[j]) else z for z in a)
            H[key]+=v*x
        Z=H
    R=Counter()
    for a,x in Z.items():
        R[a[:4]]+=q**(len(set(a))-1)*x
    S=sum(R.values())
    return {a:x/S for a,x in R.items()}

def checkstar():
    # Bundle and star reduction, using small rational activities.
    for q in (F(1,4),F(2,3),F(1)):
        for v in (F(1,10),F(1,50),F(1,100)):
            H=[(0,1,3),(0,3,4),(1,2,2),(1,3,5)]
            A=[(i,j,v) for i,j,k in H for _ in range(k)]
            B=[(i,j,(1+v)**k-1)for i,j,k in H]
            T=[(i,4,v)for i in range(4)]
            P=partition(4,B,q)
            U=partition(5,A+T,q)
            assert P==partition(4,A,q)==partition(5,B,q)
            assert U==partition(5,B+T,q)
            assert sum(abs(P.get(x,0)-U.get(x,0))for x in U.keys()|P.keys())<=8*v/q
    print('bundle and star checks',9)

if __name__=='__main__':
    if not __debug__:raise ValueError('enable assertions')
    for d in [6,7]:
        adj=build(d)
        print('degree vertices pairs',d,len(adj),connectivity(adj,d))
    for n in range(1,4):
        for q in [F(0),F(1,3),F(1),F(2)]:
            for v in [F(1,2),F(1),F(3)]:strip(n,q,v)
    print('exact strip checks',36)
    checkstar()
