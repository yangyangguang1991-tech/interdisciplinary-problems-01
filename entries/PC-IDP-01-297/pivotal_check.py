"""Exact local derivatives and coupled pivotality. No simulation."""
from itertools import combinations
from fractions import Fraction as Q

def graph(n,E):
    pairs=list(combinations(range(n),2))
    m=len(E)
    full=(1<<m)-1
    rank=[]
    spans=[]
    for a in range(full+1):
        v=list(range(n))
        for i,(x,y) in enumerate(E):
            if (a>>i)&1:
                u,w=v[x],v[y]
                v=[u if h==w else h for h in v]
        rank.append(n-len(set(v)))
        spans.append([int(v[x]==v[y]) for x,y in pairs])
    d=min(rank[-1],m-rank[-1])
    lam=[rank[j]+rank[j^full]-rank[full] for j in range(full+1)]
    assert min(lam)>=0 and max(lam)<=d
    tests=double=sharp=0
    for i,e in enumerate(E):
        bit=1<<i
        for s in range(full+1):
            if s&bit:
                continue
            t=s|bit
            for j,f in enumerate(pairs):
                a=spans[s][j]-spans[full^s][j]
                b=spans[t][j]-spans[full^t][j]
                assert a<=b
                if b-a==2 and set(e)!=set(f):
                    double+=1
                    assert min(lam[t],lam[s])>=1
                for num,den in ((1,3),(3,4),(63,64)):
                    q=Q(num,den)
                    h=1-q
                    left=q**(d-lam[t])*b-q**(d-lam[s])*a
                    if set(e)==set(f):
                        assert left>=q**d*(b-a)
                    elif d>=1:
                        c=min(q**d+h,q**(d-1)+h/2)
                        assert left>=c*(b-a)-h
                        if q**(d-1)>=Q(1,2):
                            sharp+=1
                            assert left>=(q**d+h)*(b-a)-h
                    else:
                        assert left==b-a
                    tests+=1
    return tests,double,sharp

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization.")
    K=list(combinations(range(4),2))
    tests=[(4,K),(4,K[1:]+[(2,1),(0,0)]),(4,K[:3]),(4,K[1:-1]+[(0,2)])]
    results=[graph(n,E) for n,E in tests]
    print("Weighted derivatives",sum(x for x,y,z in results))
    print("Nonparallel double jumps",sum(y for x,y,z in results))
    print("Sharpened regime",sum(z for x,y,z in results))
    assert all(sum(row)>0 for row in zip(*results))
