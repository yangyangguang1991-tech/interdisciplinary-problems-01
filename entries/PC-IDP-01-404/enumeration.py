"""Exact minors, maximal doubly spanned flats, encoding and an obstruction."""
from itertools import combinations
from collections import Counter
from functools import lru_cache
from math import factorial


def elements(s):
    while s:
        b = s & -s
        yield b
        s ^= b


def subsets(s):
    a = s
    while True:
        yield a
        if not a:
            return
        a = (a-1) & s


def binary(values):
    def rank(s):
        span = {0}
        for i in elements(s):
            span |= {v ^ values[i.bit_length()-1] for v in span}
        return len(span).bit_length()-1
    return rank


def graph(edges):
    return binary([(1 << a) | (1 << b) for a,b in edges])


def cases():
    yield 'U25', 5, lambda s:min(2,s.bit_count()), None
    yield 'U36', 6, lambda s:min(3,s.bit_count()), None
    yield 'Fano', 7, binary(list(range(1,8))), None
    bad = {(3 << (2*a)) | (3 << (2*b)) for a,b in combinations(range(4),2) if (a,b)!=(2,3)}
    yield 'Vamos', 8, lambda s:min(s.bit_count(),4)-(s in bad), None
    yield 'K4', 6, graph(combinations(range(4),2)), None
    yield 'K5', 10, graph(combinations(range(5),2)), [(0,1),(0,7)]
    yield 'parallel', 8, binary([1,1,2,2,3,3,4,7]), None


def check(name,n,rk,pairs):
    out=Counter()
    rank=[rk(s) for s in range(1<<n)]
    allbits=(1<<n)-1
    cl=[s | sum(i for i in elements(allbits^s) if rank[s|i]==rank[s]) for s in range(1<<n)]
    for i,j in (pairs or combinations(range(n),2)):
        e,f=1<<i,1<<j
        base=allbits^e^f
        def X(s):return int(bool(cl[s]&e))
        def Y(s):return int(bool(cl[s]&f))
        def hit(s):return not X(s) and not Y(s) and Y(s|e)
        for D in subsets(base):
            for E in subsets(base^D):
                # D = twice, E = once. Other ordinary elements are deleted.
                m=E.bit_count()
                r=rank[D|E|e|f]-rank[D]
                flags=set()
                def closure(v):return E & cl[D|v]
                good=[a for a in subsets(E) if hit(D|a)]
                @lru_cache(None)
                def ext(a):return any(not (a&~b) for b in good)
                @lru_cache(None)
                def unsafe(a):
                    classes=sorted({closure(a|h) for h in elements(E^closure(a))
                                    if not ext(a|h)})
                    assert len(classes)<=r-(rank[D|a]-rank[D])
                    return classes
                def chain(v,H,R):
                    if v==H:return []
                    w=closure(H|(R&v))
                    if w==v:w=closure(H|((E^R)&v))
                    assert w!=v
                    while rank[D|w]+1<rank[D|v]:
                        w=closure(w|next(elements(v^w)))
                    layer=v^w
                    assert (layer & R) in (0,layer)
                    return chain(w,H,R)+[(next(elements(layer)),int(bool(layer&R)))]
                def encode(H,R):
                    path=chain(E,H,R)
                    a=H;hist=[]
                    for y,b in path:
                        if ext(a|y):
                            hist.append((1,y,b));a|=y
                        else:
                            hist.append((0,unsafe(a).index(closure(a|y)),b))
                    T=max((u for u in good if not (a&~u)),key=int.bit_count)
                    assert closure(T)==T and rank[T|D]==rank[D]+r-1
                    # Recover all colours outside H from the code.
                    a=v=H;blue=0
                    for safe,idx,col in hist:
                        if safe:
                            assert T&idx
                            a|=idx;y=idx
                        else:
                            y=next(elements(unsafe(a)[idx]^closure(a)))
                        z=closure(v|y)
                        assert z!=v
                        if not col:blue|=z^v
                        v=z
                    assert v==E and blue==((E^R)&~H)
                    flags.add((H,T,tuple(hist)))
                cancel=Counter()
                num=active=0
                seen=set()
                for a in subsets(E):
                    b=E^a
                    g=X(a|D)*(Y(a|D)-Y(b|D))
                    num+=g
                    H=E
                    while True:
                        z=H & closure(H&a) & closure(H&b)
                        if H==z:break
                        H=z
                    assert closure(H)==H
                    if not ext(H):
                        cancel[H,rank[D|a]+rank[D|b]]+=g
                    else:
                        active+=1
                        key=(H,a&~H)
                        if key not in seen:
                            encode(H,a)
                            seen.add(key)
                assert len(flags)==len(seen)
                assert not any(cancel.values())
                assert 0<=num<=2**max(0,r-1)*len(good)
                assert active<=6*14**r*factorial(r)*len(good)
                out.update(coeffs=1,pairs=2**m,active=active,codes=len(flags),cancel_buckets=len(cancel))
    print(name,*out.values())
    return out


def obstacle():
    E=[(0,4),(0,2),(5,6),(4,6),(3,6),(1,4),(2,6),(1,6)]
    r=graph(E+[(0,5),(1,3),(3,4)])
    e,f,i=256,512,1024
    def parallel(a,x,y):
        return r(a)+1==r(a|x)==r(a|y)==r(a|x|y)
    left=sum(parallel(a,e,i) and parallel(255^a,f,i) for a in range(256))
    right=sum(int(parallel(a,e,f))+int(parallel(a|i,e,f)) for a in range(256))
    print('triangle coefficient',left,right)
    assert 2*left==3*right>0



def sharpness():
    M=(1,2,4,8,3,5,9,14)
    rk=binary(M)
    a=[[0]*5 for _ in range(4)]
    for v in range(256):
        i=(v&1)+2*(v>>7)
        k=4+v.bit_count()-2*rk(v)
        a[i][k]+=1
    assert rk(126)==4
    p=[0]*9
    for i,j in ((x,y) for x in range(5) for y in range(5)):
        p[i+j]+=a[0][i]*a[3][j]-a[1][i]*a[2][j]
    print('binary columns',M,'counts',a)
    print('determinant',p)
    for sign in (-1,1,1):
        for j in range(1,len(p)):
            p[j]-=sign*p[j-1]
        assert p.pop()==0
    assert p==[16,-16,-68,-48,-11,-1]
    den=10**8
    def value(n):
        return sum(z*n**j*den**(5-j) for j,z in enumerate(p))
    lo,hi=0,den
    while hi-lo>1:
        mid=(lo+hi)//2
        if value(mid)>0:lo=mid
        else:hi=mid
    assert value(lo)>0>value(hi)
    print('root times 10^8 in',lo,hi,'q times 10^16 in',lo*lo,hi*hi)

if __name__=='__main__':
    assert __debug__
    print('item coeffs pairs active codes cancel_buckets')
    total=Counter()
    for args in cases():total.update(check(*args))
    print('sum',dict(total))
    obstacle()
    sharpness()
    assert total==Counter(coeffs=61749,pairs=390272,active=224965,codes=195059,cancel_buckets=43103)
