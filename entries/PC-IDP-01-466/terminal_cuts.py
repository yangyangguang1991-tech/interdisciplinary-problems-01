"""Exact checks for terminal thinning and the eleven-edge theorem. Python 3.11+."""
from fractions import Fraction as F
from math import comb, factorial, prod


def scalar():
    exact = []
    for h in range(3, 20):
        k = h//2
        u, v = h*(h+1), (h-1)**2
        a = h**h * factorial(2*h-1)*u**h*v**(h-1)
        b = factorial(h-1)*comb(h,k)*(h-1)*(h*v+u)**(2*h-1)
        assert 16*a <= 15*b
        exact.append(F(a,b))
    assert exact[0] == max(exact) == F(15,16)
    checks = 0
    for h in range(3, 27):
        C = factorial(h//2)*factorial(h-h//2)
        for n in range(2*h-1, 2*h+10):
            for i in range(1, 32):
                den = 32**n
                mass = [comb(n,k)*i**k*(32-i)**(n-k) for k in range(h)]
                y = den-sum(mass)
                x = y+mass[-1]
                a, b = (n-h+1)*i, (h-1)*(32-i)
                H = x*a-y*b
                assert H <= y*a or H**h*C <= y**(h-1)*den*a**h
                checks += 1
    print("Cleared endpoint tests", len(exact), "maximum", max(exact))
    print("Scalar tangent tests", checks)


def precompute(n, arcs):
    # One bit per realized edge, terminals 0 and 1. A third field
    # of 1 denotes an undirected, shared unit of capacity.
    cuts = set()
    for side in range(1, 1<<n, 4):
        cut = 0
        for j,(v,w,both) in enumerate(arcs):
            if (side>>v ^ side>>w)&1 and (both or side>>v&1):
                cut |= 1<<j
        cuts.add(cut)
    return [min((mask&c).bit_count() for c in cuts) for mask in range(1<<len(arcs))]


def supply():
    checked = 0
    for h in (3,4,5,6):
        labels = [(0,2+i%3,0) for i in range(h)]
        other = [(2,3,1),(3,4,0),(4,2,1),(3,5,1),
                 (4,5,0),(2,1,0),(3,1,0),(4,1,0),(5,1,0),(2,1,0),(5,1,0)]
        flow = precompute(6,labels+other)
        full = (1<<h)-1
        for trial in range(5):
            p = [1+(i+2*trial)%6 for i in range(len(other))]
            weights = [prod(x if r>>i&1 else 7-x for i,x in enumerate(p))
                       for r in range(1<<len(other))]
            den = 7**len(other)
            def tail(s,k):
                return F(sum(w for r,w in enumerate(weights)
                             if flow[(r<<h)+s]>=k),den)
            D=tail(full,h)
            a=[tail(full^(1<<i),h-1) for i in range(h)]
            assert prod(a)*factorial(h//2)*factorial(h-h//2) >= D**(h-1)
            retain = [F(1+(i+trial)%4,4) for i in range(h)]
            def probs(ps):
                return [prod(x if s>>i&1 else 1-x for i,x in enumerate(ps))
                        for s in range(1<<h)]
            def averaged(ps,k):
                return sum(w*tail(s,k) for s,w in enumerate(probs(ps)) if s.bit_count()>=k)
            y = averaged(retain,h)
            x = averaged(retain,h-1)
            b = sum(a[i]*prod(retain)/retain[i] for i in range(h))
            for t in (F(1,4),F(2,3),F(1)):
                thin=[t*l for l in retain]
                assert averaged(thin,h)==t**h*y
                assert averaged(thin,h-1)==t**h*x+t**(h-1)*(1-t)*b
                checked+=1
    print("Supply and thinning tests",checked)

def eleven():
    # A closed rational bracket on the fitted binomial parameter.
    def T(k,p):
        return 1-sum(comb(11,j)*p**j*(1-p)**(11-j) for j in range(k))
    def check(x,y,k):
        if not y or x==1:
            return
        lo,hi=F(0),F(1)
        for _ in range(96):
            mid=(lo+hi)/2
            if T(k,mid)<=x:
                lo=mid
            else:
                hi=mid
            if T(k+1,lo)>=y:
                return
        raise AssertionError((x,y,k))
    families = [
        ([2,2,3],[4,4,5],[(2,4),(2,5),(3,4),(3,5),(2,4)]),
        ([2,2,3],[4,4,5],[(2,4),(2,5),(3,4),(2,3),(4,5)]),
        ([2,2,3],[4,4,5],[(2,4),(2,5),(3,4),(2,6),(6,5)]),
        ([2,2,3],[4,4,5,5],[(2,4),(2,5),(3,4),(3,5)]),
        ([2,2,3,3],[4,4,5,5],[(2,4),(2,5),(3,4)]),
        ([2,3,4],[4,5,6],[(2,5),(2,4),(3,6),(4,6),(5,4)])]
    checks=0
    events=0
    for left,right,edges in families:
        for t in range(4):
            arcs=[(0,v,0) for v in left]+[(w,1,0) for w in right]
            offset=len(arcs)
            for j,(v,w) in enumerate(edges):
                if j>=3 and t==2:
                    v,w=w,v
                arcs.append((v,w,(j+t)%2))
            assert len(arcs)==11
            n=1+max(max(v,w) for v,w,_ in arcs)
            flow=precompute(n,arcs)
            if len(left)==3 and not set(left)&set(right):
                dirs=arcs[:]
                dirs[offset]=(arcs[offset][0],arcs[offset][1],0)
                directed=precompute(n,dirs)
                for q,r in zip(flow,directed):
                    assert r<=q and (q>=3)==(r>=3)
                    events+=1
            for mode in range(5):
                p=[1+((3*i+mode+t)%6) for i in range(11)]
                if mode==0:
                    p[0]=7
                hist=[0]*12
                for mask,v in enumerate(flow):
                    hist[v]+=prod(x if (mask>>i)&1 else 7-x for i,x in enumerate(p))
                assert sum(hist)==7**11
                for k in range(1,max(flow)):
                    check(F(sum(hist[k:]),7**11),F(sum(hist[k+1:]),7**11),k)
                    checks+=1
    print("Orientation event comparisons", events)
    print("Eleven-edge fitted comparisons",checks)


if __name__ == "__main__":
    scalar()
    supply()
    eleven()
