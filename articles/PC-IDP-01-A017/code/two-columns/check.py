"""Check two-column laws, local lattice inequalities and the network reduction."""
from itertools import product, combinations_with_replacement
from collections import defaultdict
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")

def star(row):
    x,y,z=row
    return min(x,y+z),min(y,x+z)

def mincut(matrix):
    best=3*len(matrix)
    for hub in range(2):
        for side in product((0,1),repeat=len(matrix)):
            best=min(best,sum(x*(1-s)+y*s+z*(s!=hub)
                              for (x,y,z),s in zip(matrix,side)))
    return best

def direct(n):
    count=0
    for rows in product(tuple(product((0,1),repeat=3)),repeat=n):
        f=tuple(map(star,rows))
        assert min(map(sum,zip(*f)))==mincut(rows)
        count+=1
    return count

def tails(rows):
    D={(0,0):1}
    for r in rows:
        a,b,c,d=r
        assert min(r)>=0 and a*d>=b*c and sum(r)>0
        N=defaultdict(int)
        for (x,y),p in D.items():
            for u,v,w in ((0,0,a),(1,0,b),(0,1,c),(1,1,d)):
                N[x+u,y+v]+=w*p
        D=N
    n=len(rows)
    G=[[0]*(n+2)for _ in range(n+2)]
    for i in range(n,-1,-1):
        for j in range(n,-1,-1):
            G[i][j]=D.get((i,j),0)+G[i+1][j]+G[i][j+1]-G[i+1][j+1]
    def f(i,j):
        return G[min(n+1,max(0,i))][min(n+1,max(0,j))]
    for i in range(-1,n+2):
        for j in range(-1,n+2):
            assert f(i,j)*f(i+1,j+1)>=f(i+1,j)*f(i,j+1)
            assert f(i,j)*f(i,j+1)>=f(i-1,j)*f(i+1,j+1)
            assert f(i,j)*f(i+1,j)>=f(i,j-1)*f(i+1,j+1)
    h=[f(i,i) for i in range(n+2)]
    assert all(h[i]**2>=h[i-1]*h[i+1] for i in range(1,n+1))
    return h

def bound(f):
    n=len(f)-2
    def binomial(k,a,b):
        return sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k))
    checks=0
    for k in range(1,n):
        if f[k+1]==0 or f[k]==f[0]:continue
        x=f[0]-f[k]
        z=f[0]
        y=z-f[k+1]
        lo=0
        r=b=1<<100
        den=b**n
        while r-lo>1:
            mid=(r+lo)//2
            if binomial(k,mid,b)*z>=x*den:lo=mid
            else:r=mid
        assert binomial(k,lo,b)*z>=x*den
        assert binomial(k+1,lo,b)*z<=y*den
        checks+=1
    return checks

if __name__=='__main__':
    print("Star configurations",sum(direct(i)for i in range(1,5)))
    rows=[r for r in product(range(3),repeat=4) if sum(r)>0 and r[0]*r[3]>=r[1]*r[2]]
    n=0
    for G in combinations_with_replacement(rows,3):
        tails(G);n+=1
    print("Lattice tests on unordered triples",n)
    r=Random(32061)
    checked=0
    for i in range(2,10):
        for _ in range(75):
            v=[]
            for j in range(i):
                a,b,c=[r.randint(1,31)for k in range(3)]
                v.append((a,b,c,b*c//a+1+r.randrange(23)))
            checked+=bound(tails(v))
    print("Strictly associated random arrays",600,"adjacent comparisons",checked)
    print("PASS finite arithmetic")
