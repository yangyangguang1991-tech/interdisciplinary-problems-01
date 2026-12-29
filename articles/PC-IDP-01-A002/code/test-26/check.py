"""Direct checks independent of marking ratios, using integer rows."""
import flags as f
from collections import Counter
from math import comb
import independent
import twelve


def rowtest(W,s,h,p):
    R=1<<s
    D=1<<h
    pairs=[(0,0)]
    for x,b in W:
        pairs+=[(y+x,(z+b)%R) for y,z in pairs]
    T={(x%(D*R),b):x for x,b in pairs}
    assert len(T)==len(pairs)==D*R
    assert all(T[((x+R*p)%(R*D),b)]<=x+R*p for x,b in pairs)
    if s:
        assert sum(b%2 for x,b in W)>=2
        assert all(0<b*2<R for x,b in W if x==0)
    return True


def checkmarks(s,p,h,m,W):
    R=1<<s
    M=(1<<(h+m))+p
    pos={x//R for x,b in W if b==0}|{1<<j for j in range(h,h+m)}
    def fold(x):
        return min(x%M,-x%M)
    good=sum(all(fold(x<<j) in pos for j in range(m)) for x in pos)
    assert good>=1
    return h+m-good


def fixed(W,a,R):
    return {(x,a*b%R if x else min(a*b%R,-a*b%R)) for x,b in W}==set(W)


def check(s,p,last):
    m=(100*(4**s)*p).bit_length()
    R=1<<s
    invol=f.involutions(s) if s else [1]
    data={}
    for a in invol:
        v,data[a],stats=f.polynomial(s,p,m,a)
        assert v==f.polynomial(s,p,m+1,a)[0]
        assert all(g<=p.bit_length()+1 for K,g,b in data[a])
    total=0
    for h in range(1,last+1):
        W=list(f.words(s,p,h))
        assert len(W)==len(set(W))
        total+=len(W)
        marks={w:checkmarks(s,p,h,m,w) for w in W}
        for w in W:
            rowtest(w,s,h,p)
        for a in invol:
            actual=Counter(marks[w] for w in W if fixed(w,a,R))
            target=Counter()
            for (K,g,b),num in data[a].items():
                if K>h+m:continue
                target[b]+=num*(comb(h+m-K+g-1,g-1) if g else int(h+m==K))
            assert target==actual,(s,p,h,a)
    print('tested s,p,h,total',s,p,last,total,flush=True)


def twelvecheck():
    g=independent.graph()
    for h in range(1,10):
        P=set(f.words(2,3,h))
        C={w for w in P if (12,0) not in w and (2<<h,0) not in w}
        assert C==independent.words(g,h)
        if h<=5:assert P==twelve.census(h,False)
        if h>=4:assert len(P)==2*h*h+49*h-65
        print('two orders h,cores,all',h,len(C),len(P),flush=True)
    assert f.orbits(2,3)==({1:(48,2),3:(6,2)},(27,2))
    assert f.orbits(3,1)[1]==(9,)
    assert f.polynomial(0,3)[0]==(1,)
    assert f.polynomial(0,5)[0]==(3,)
    print('PASS')


if __name__=='__main__':
    for s,p,h in [(0,3,6),(0,9,5),(1,3,6),(1,9,5),(2,1,6),(2,3,9),
                  (2,5,4),(2,9,3),(3,1,5),(3,3,3),(4,1,3)]:
        check(s,p,h)
    twelvecheck()
