"""Exact triangular transfer. Requires proof40.py and NumPy. Python 3.10+."""
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import permutations, product
import gc
import sys
import numpy as np
import proof40 as p

K, t, b = p.K, p.t, p.b
plain, one = p.plain, p.one
old_root = p.root

def oriented_cases():
    # In F1 the first terminal is distinguished. In P12 it is the third.
    for n,fs,tag in p.cases():
        if tag=='F1':
            perm=[2,0,1]+list(range(3,n))
            fs=p.relabel(fs,perm)
        yield n,fs,tag

def score(x, y, kind):
    if kind != 'P':
        return old_root(x, y, kind)
    i,j = sorted((p.state(x), p.state(y)))
    ranks = (0,1,1,1,2)
    r = 2*len(x)-len(set(x))-len(set(y))-ranks[i]-ranks[j]
    return (old_root(x,y,'F1')+old_root(x,y,'F2')-old_root(x,y,'D')
            -int((i,j)==(1,2))*b**r)
p.root = score

def small(x):
    # Basis b U except for U_i4, which has no b. Only 17 covers used.
    w = {ij:x[j] for j,ij in enumerate(p.pairs)}
    h = w[0,4]
    for ij in [(1,2),(1,3),(2,3)]:
        w[ij] = w[ij]+h
    for i,j in plain:
        if j != 4:
            w[i,j] = b*w[i,j]
    z = [w[ij] for ij in plain]
    for a,L in list(p.covers())[:-1]:
        assert a == 1
        z.append(b*h+t*sum(w[min(i,j),max(i,j)] for i,j in L))
    return np.stack(z,axis=-1)

def upgrades():
    # Each entry is a list of pairs (old index, nonnegative multiplier).
    for i in range(14):
        yield ((i,1),)
    U = lambda i,x:plain.index(tuple(sorted((i,x))))
    W = lambda i:U(*[j for j in one if j!=i])
    canon = lambda L:sorted(tuple(sorted(e)) for e in L)
    lookup = [canon(L) for _,L in p.covers()]
    S = lambda i,x:14+lookup.index(canon([(i,x),tuple(j for j in one if j!=i)]))
    for i,j in permutations(one,2):
        k=6-i-j
        yield ((14+lookup.index(canon([(k,i),(k,j)])),1),(W(j),1))
    for i in one:
        for x in [0,4]:
            yield ((S(i,x),1),(W(i),b))
    for i,j in permutations(one,2):
        for x,y in product((0,4),repeat=2):
            yield ((S(j,y),1),(U(i,x),t),(W(j),1))
            yield ((S(j,y),1),(U(i,x),b),(U(j,y),1))
    for d,x in enumerate(product((0,4),repeat=3)):
        z=14+d
        for i in one:
            yield ((z,1),(W(i),1))
            yield ((z,1),)+tuple((U(j,x[j-1]),1) for j in one if j!=i)
        yield ((z,2),)+tuple((U(j,x[j-1]),1) for j in one)

Q=list(upgrades())
assert len(Q)==130
assert all(0<=i<31 and c in (1,2,t,b) for L in Q for i,c in L)
# Identical free matrices keep labels 0..13.
# Label j+31 denotes upgraded matrix j for 14<=j<130.
reach=[tuple(31+j if j>=14 else j for j,L in enumerate(Q)
             if any(c==i for c,_ in L)) for i in range(31)]
options=[sum(1<<k for k in L) for L in reach]
Y=[[(k,1 if c==1 else 2 if c==2 else 3 if c==t else 4)
    for k,c in L] for L in Q]
MASK=sum(1<<(K*i+K-1) for i in range(24))

def neg(x):
    return x<0 or bool(x & MASK)

def compute(job):
    n,fs,h = list(oriented_cases())[job]
    assert h=='F1'
    z=p.tensor(n,fs,'P')
    for f in fs:
        z=small(z)
    D=np.argwhere(np.frompyfunc(neg,1,1)(z).astype(bool))
    order=sorted(range(len(fs)),key=lambda u:sum(len(reach[k]) for k in D[:,u]))
    z=z.transpose(order)
    r=len(fs)
    bad=[tuple(k) for k in D[:,order].tolist()]
    log=[len(bad)]
    work=[31**r]
    for i in range(r):
        if not bad:break
        # W groups the possibly negative outputs by the other axes.
        W={}
        for k in bad:
            m=k[:i]+k[i+1:]
            W[m]=W.get(m,0)|options[k[i]]
        bad=[]
        count=0
        @lru_cache(90000)
        def get(ids):
            # Recompute from the complete old tensor, including positive terms.
            for j in range(i-1,-1,-1):
                if ids[j]>=31:
                    A=ids[:j]
                    B=ids[j+1:]
                    s=0
                    for h,c in Y[ids[j]-31]:
                        v=get(A+(h,)+B)
                        if c==1:s+=v
                        elif c==2:s+=v+v
                        elif c==3:s+=v<<K
                        else:s+=v+(v<<K)
                    return s
            return z[ids]
        for key,mask in W.items():
            A,R=key[:i],key[i:]
            row=[None]*31
            count+=mask.bit_count()
            while mask:
                v=mask&-mask
                h=v.bit_length()-1
                mask-=v
                s=0
                for j,c in Y[h-31 if h>=31 else h]:
                    x=row[j]
                    if x is None:
                        x=row[j]=get(A+(j,)+R)
                    if c==1:s+=x
                    elif c==2:s+=x+x
                    elif c==3:s+=x<<K
                    else:s+=x+(x<<K)
                if neg(s):
                    bad.append(A+(h,)+R)
                    if i==r-1:
                        raise ValueError((job,order,bad[-1],p.unpack(s)))
        get.cache_clear()
        work.append(count)
        log.append(len(bad))
        del W
    del z
    assert not bad
    gc.collect()
    return job,order,work,log

if __name__=='__main__':
    if not __debug__:raise ValueError('enable Python assertions')
    jobs=[j for j,(_,_,h) in enumerate(p.cases()) if h=='F1']
    assert len(jobs)==41
    cap=int(sys.argv[1]) if len(sys.argv)>1 else 1
    if len(sys.argv)>2:
        jobs=[int(j) for j in sys.argv[2:]]
    with ProcessPoolExecutor(max_workers=cap) as pool:
        rows=[]
        for row in pool.map(compute,jobs):
            print(row,flush=True)
            rows.append(row)
    print('jobs',len(rows),'tested',sum(sum(w) for _,_,w,_ in rows),
          'covered',sum(130**len(o) for _,o,_,_ in rows))
