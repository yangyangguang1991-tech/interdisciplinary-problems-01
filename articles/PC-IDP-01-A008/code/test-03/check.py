"""Finite regression tests. No third-party dependencies, Python 3.10+."""
from math import gcd
from collections import Counter
from itertools import product, combinations
def check(ok):
    if not ok:raise AssertionError()

def dilations():
    total=0
    for n in range(2,13):
        for h in range(2,n+1):
            if n%h:continue
            for A in combinations(range(n),h):
                if A[0]:break
                for B in combinations(range(n),n//h):
                    if B[0]:break
                    if len({(a+b)%n for a in A for b in B})!=n:continue
                    for k in range(1,n*h+1):
                        if gcd(k,h)!=1:continue
                        check(len({(k*a+b)%n for a in A for b in B})==n)
                        total+=1
    print('cyclic dilation tests',total)

def characters():
    count=0
    for p,rmax in [(3,5),(5,4),(7,3)]:
        for r in range(1,rmax+1):
            tests=list(product([1,2],repeat=r))
            for u in product(range(p),repeat=r):
                if not any(u):continue
                check(any(sum(x*y for x,y in zip(u,t))%p for t in tests))
                count+=1
    print('odd nonzero vectors',count)
    for r in range(1,8):
        ok=survive=0
        for a,b in product(range(1,1<<r),repeat=2):
            def weight(q):
                return q.bit_count()+((q&a).bit_count()%2)+((q&b).bit_count()%2)
            if max(weight(q) for q in range(1<<r))>r:continue
            ok+=1
            check(not (a&b) and a.bit_count()%2==b.bit_count()%2==0)
            if min(weight(q) for q in range(1,1<<r))==1:survive+=1
        if r<=4:check(survive==0)
        print('binary rank, pass weight, singleton',r,ok,survive)

def lines():
    n=total=0
    for p in [2,3,5,7]:
        for a,b in product(range(1,5),repeat=2):
            W=[(i+t*a*p,j+t*b*p) for i,j,t in product(range(p),repeat=3)]
            check(len(set(W))==p**3)
            for axis in range(2):
                check(set(Counter(w[axis] for w in W).values())=={p})
            for x,y in product(range(-4,5),repeat=2):
                if gcd(x,y)!=1:continue
                d=Counter(i*y-j*x for i,j in W)
                m=p if not x*y or a*y==b*x else 1
                check(gcd(*d.values())==m==min(d.values()))
                total+=1
            n+=1
    print('point sets, line tests',n,total)

def boundary():
    X=[0,2,3,4,6]
    def g(i,j):
        if i<0:return 0
        if j==-9:return [4,3,1,0,1,3][i%6]
        return int(j>=0 and i%5==j%5==0)
    def D(b,i,j):
        return sum(g(i+b*x,j+b*y) for x in X for y in range(5))
    for i,j in product(range(30),repeat=2):
        check(all(D(b,i,j)==1 for b in [1,2,3,4,6,7]))
    for i in range(-16,31):
        for j in range(-10,31):check(D(1,i,j)==D(1,min(i,0),min(j,0)))
    wave=[D(2,x,-9) for x in range(30)]
    check({D(1,x,-9) for x in range(30)}=={10})
    check(wave==[14,12,8,6,8,12]*5)
    print('boundary',wave[:6])
if __name__=='__main__':
    dilations()
    characters()
    lines()
    boundary()
    print('PASS finite comparisons only')
