"""Finite tests, not a formal verification of the unbounded theorem."""
from itertools import product,combinations,permutations
from collections import Counter
from math import gcd
if not __debug__:raise RuntimeError('Run without -O')

def vp(n,p):
    assert n
    b=0
    while n%p==0:n//=p;b+=1
    return b
def balanced(X,p,b):
    step=p**b
    c=Counter(t%(p*step) for t in X)
    return all(c[x]==c[(x+step)%(p*step)] for x in range(p*step))
def supports(p,S,D):
    # Exhaustive nonnegative sets in [0,D], up to translation.
    n=p**len(S)
    return [(0,)+x for x in combinations(range(1,D+1),n-1)
            if all(balanced((0,)+x,p,b) for b in S)]
def products(p,levels,width):
    assert len(set().union(*levels))==sum(map(len,levels))
    pools=[supports(p,S,width) for S in levels]
    seen={}
    for family in product(*pools):
        vals=tuple(sorted(map(sum,product(*family))))
        assert vals not in seen or family==seen[vals]
        seen[vals]=family
    assert seen
    print('p',p,'layers',levels,'counts',list(map(len,pools)),'products',len(seen))
def relations(p):
    # u is the unique lowest step under projection to the first coordinate.
    total=0
    for a,b,c,d in product(range(1,13),repeat=4):
        if a%p or c%p or vp(a,p)==vp(c,p) or vp(b,p)!=vp(d,p):continue
        if a*d==b*c:continue
        # u=(1,0), v=(a,b), w=(c,d)
        A,B,C=b*c-a*d,d,-b
        g=gcd(A,B,C)
        A,B,C=A//g,B//g,C//g
        assert A+a*B+c*C==b*B+d*C==0
        assert A%p==0 and B%p and C%p
        t=(-B*pow(C,-1,p))%p
        assert t and (A+B+C*t)%p==0
        total+=1
    assert total
    print('p',p,'projected coincidences with primitive relation',total)
def example():
    u,v,w=(1,0),(0,2),(2,2)
    def panel(shift,r,s):
        return {(shift+y,y+z) for y in (0,2*s) for z in (0,2*r)}
    X=panel(0,1,3)|panel(1,3,1)
    assert len(X)==8
    H=sorted({b for a,b in X})
    gap=[]
    for h in H:
        a,b=sorted(t for t,y in X if y==h)
        gap.append(b-a)
    assert gap==[1,3,5,3]
    def change(x,y):return x+2*y,x+4*y
    steps=[change(*t) for t in [u,v,w]]
    Y={change(*t) for t in X}
    for axis in zip(*steps):
        assert len({vp(t,2) for t in axis})==3
    def divides(Y,s):
        # D_Y=(1+X^s)Q, integer Laurent polynomial quotient.
        c=Counter(Y)
        hi=max(x for x,y in Y)
        while c:
            x,y=min(c)
            if x>hi:return False
            n=c.pop((x,y))
            e=x+s[0],y+s[1]
            c[e]-=n
            if not c[e]:del c[e]
        return True
    assert all(divides(Y,s) for s in steps)
    print('eight points, transformed steps',steps,'gaps',gap)
def partitions(n,k=2):
    if not n:yield ();return
    for t in range(k,n+1):
        for rest in partitions(n-t,t):yield (t,)+rest
def planar():
    coarse=list(partitions(12,6))
    coarse=[x for x in coarse if all(t%3==0 for t in x)]
    assert coarse==[(6,6),(12,)]
    fine={x for c in coarse for n in c for x in partitions(n//3)}
    assert fine=={(2,),(2,2),(4,)}
    lengths={y for part in fine for n in part for line in partitions(n) for y in line}
    assert lengths=={2,4}
    print('36 unequal levels',coarse,sorted(fine),sorted(lengths))
def spatial():
    lower=sorted({2*a*b*(c+d-1) for a,b,c,d in permutations((2,2,3,3))})
    assert lower==[40,48,54]
    totals=[x for x in partitions(36,6) if len(x)==5 and all(t%3==0 for t in x)]
    assert totals==[(6,6,6,6,12),(6,6,6,9,9)]
    def rows(n):
        # Five columns, at least three in use. Each lifted row-line has 3 points.
        return [s for s in partitions(n) if 3<=len(s)<=5 and max(s)<=n//3]
    assert rows(6)==[(2,2,2)]
    assert rows(9)==[(2,2,2,3),(3,3,3)]
    assert [s for s in rows(12) if sum(t!=2 for t in s)<=1]==[(2,2,2,2,4)]
    print('36 planes',lower,'totals',totals,'weight-nine rows',rows(9))
if __name__=='__main__':
    products(2,[(0,2),(1,3)],19)
    products(2,[(0,),(2,),(1,3)],21)
    products(2,[(0,3),(1,),(2,)],22)
    products(3,[(0,),(1,)],22)
    products(3,[(0,),(1,),(2,)],21)
    for p in (2,3):relations(p)
    example()
    planar()
    spatial()
    print('PASS finite checks only')
