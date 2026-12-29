"""Independent labeled count of the biconnected simple graphs in the two streams."""
from collections import Counter
from functools import lru_cache
from itertools import groupby
from math import comb, factorial, prod
from generate import canonical
import gzip
import sys

MAXE=19
MAXV=14
one=Counter({(0,0):1})

def plus(P,Q,scale=1,e=0,d=0):
    for (i,j),a in Q.items():
        if a and i+e<=MAXE:
            P[i+e,j+d]+=a*scale

def multiply(P,Q,scale=1):
    T=Counter()
    for (e,d),a in P.items():
        if a:plus(T,Q,a*scale,e,d)
    return T

def nonzero(P):
    return Counter({k:v for k,v in P.items() if v})

@lru_cache(None)
def low(u,p,d):
    # Number by edges. The u free vertices have no restrictions, the p
    # vertices have prescribed degree one and the d vertices degree two.
    if p+d==0:
        t=comb(u,2)
        return {i:comb(t,i) for i in range(min(t,MAXE)+1)}
    r=1 if p else 2
    p-=int(r==1);d-=int(r==2)
    T=Counter()
    for a in range(min(p,r)+1):
        for b in range(min(d,r-a)+1):
            f=comb(p,a)*comb(d,b)*comb(u,r-a-b)
            if not f:continue
            for i,count in low(u,p-a+b,d-b).items():
                if i+r<=MAXE:T[i+r]+=f*count
    return T

def graphs(n,root):
    # n ordinary vertices. Root choice -1 none, 0 unrestricted, 1 degree one.
    T=Counter()
    for i in range(n+1):
        for p in range(n-i+1):
            for d in range(n-i-p+1):
                u=n-i-p-d
                f=comb(n,i)*comb(n-i,p)*comb(n-i-p,d)
                for m,w in low(u+(root==0),p+(root==1),d).items():
                    for j in range(d+1):
                        T[m,j]+=f*w*comb(d,j)*(-1)**(i+p+d-j)
    T=nonzero(T)
    assert all(v>0 for v in T.values())
    return T

def independent():
    N=MAXV-1
    A=[graphs(n,-1) for n in range(N+1)]
    C=[];C1=[];H=[]
    for n in range(N+1):
        c=graphs(n,0);l=graphs(n,1)
        # Split off the connected component containing the prescribed root.
        for i in range(n):
            plus(c,multiply(C[i],A[n-i]),-comb(n,i))
            plus(l,multiply(C1[i],A[n-i]),-comb(n,i))
        C.append(nonzero(c));C1.append(nonzero(l))
        # Connected graphs at the root are sets of branches. Take the branch
        # containing the first label to invert the exponential formula.
        h=c.copy() if n else Counter()
        for i in range(1,n):
            plus(h,multiply(H[i],C[n-i]),-comb(n-1,i-1))
        H.append(nonzero(h))
    nonempty=[Counter()]+C[1:]
    # Divided powers of z store counts on labeled sets. Calculate (C-1)^j.
    powers=[[one]+[Counter() for i in range(N)]]
    for j in range(1,N+1):
        row=[]
        for n in range(N+1):
            a=Counter()
            for l in range(1,n+1):
                plus(a,multiply(nonempty[l],powers[-1][n-l]),comb(n,l))
            row.append(nonzero(a))
        powers.append(row)
    rem=[h.copy() for h in H]
    for n in range(1,N+1):
        # A bridge introduces a child root of degree at least one before
        # attachment. Before attachment degree one corresponds to a new two.
        plus(rem[n],nonempty[n-1],-n,e=1)
        plus(rem[n],C1[n-1],n,e=1)
        plus(rem[n],C1[n-1],-n,e=1,d=1)
    result={}
    assert not nonzero(rem[1])
    for k in range(2,N+1):
        b=nonzero(rem[k])
        assert all(v>0 and a<=k for (m,a),v in b.items())
        # b counts a single block with k ordinary vertices. Its exponent a
        # excludes the root. Restore the root by label symmetry.
        for m in range(k+1,MAXE+1):
            n=k+1
            nxt=factorial(k)//2 if m==n else 0
            if nxt:result[n,m,n]=nxt
            for a in range(k,-1,-1):
                val=n*b[m,a]-(a+1)*nxt
                assert val>=0 and val%(n-a)==0
                nxt=val//(n-a)
                if nxt:result[n,m,a]=nxt
        # Subtract the same block with nonempty attachments on j>0 vertices.
        for (m,a),w in b.items():
            for j in range(1,min(k,N-k)+1):
                for h in range(max(0,j-(k-a)),min(a,j)+1):
                    weight=w*comb(a,h)*comb(k-a,j-h)
                    for n in range(k+j,N+1):
                        plus(rem[n],powers[j][n-k],-weight*comb(n,k),e=m,d=a-h)
    return {k:w for k,w in result.items() if k[2]<=4 and (k[1]<=16 or k[1]-k[0]+1<=6)}

@lru_cache(None)
def actions(k,g):
    groups=tuple(dict.fromkeys(g))
    index={e:i for i,e in enumerate(groups)}
    return [tuple(index[tuple(sorted((p[a],p[b])))]for a,b in groups)for p in canonical(k,g,True)]

def automorphisms(n,d,edges):
    k=n-d
    if not k:return 2*n
    adj=[[] for _ in range(n)]
    for a,b in edges:adj[a].append(b);adj[b].append(a)
    paths=[]
    for a in range(k):
        for b in adj[a]:
            x,y,length=a,b,1
            while y>=k:
                z,t=adj[y]
                x,y=y,t if z==x else z
                length+=1
            if a<y:paths.append(((a,y),length))
    paths.sort()
    kernel=tuple(p for p,_ in paths)
    lens=tuple(tuple(v[1] for v in q)for _,q in groupby(paths,key=lambda z:z[0]))
    sym=sum(all(lens[i]==lens[j]for i,j in enumerate(p))for p in actions(k,kernel))
    return sym*prod(factorial(count) for count in Counter(paths).values())

def masses(files):
    total=Counter()
    for path in files:
        data=gzip.decompress(open(path,'rb').read())
        i=0;count=0
        while i<len(data):
            n,m,d=data[i:i+3];i+=3
            edges=[(e>>4,e&15)for e in data[i:i+m]];i+=m
            while data[i]:i+=3
            i+=1
            aut=automorphisms(n,d,edges)
            assert aut and factorial(n)%aut==0
            total[n,m,d]+=factorial(n)//aut;count+=1
        print('Unlabeled cores',count,flush=True)
    return total

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    target=independent()
    print('Nonempty cells',len(target),'labeled graphs',sum(target.values()),flush=True)
    actual=masses(sys.argv[1:])
    diffs=[(k,target.get(k,0),actual[k])for k in sorted(set(actual)|set(target))if actual[k]!=target.get(k,0)]
    if diffs:raise AssertionError((len(diffs),diffs[:4]))
    for r in range(1,11):
        row={k:w for k,w in target.items()if k[1]-k[0]+1==r}
        print(r,len(row),sum(row.values()))
    print('All labeled cells agree.')
