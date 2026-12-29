"""Exact verification on bags. Python >=3.10, NumPy for object arrays only."""
import itertools as it
import numpy as np
from functools import lru_cache
import sys
K=40
t=1<<K
b=1+t
one=(1,2,3)
pairs=list(it.combinations_with_replacement(range(5),2))
plain=[ij for ij in pairs if ij!=(0,4)]
def covers():
    for ends in it.product((0,4),repeat=3):
        yield 1,list(zip(ends,one))
    for i in one:
        j,k=[u for u in one if u!=i]
        yield 1,[(i,0),(j,k)]
        yield 1,[(i,4),(j,k)]
        yield 1,[(i,j),(i,k)]
    yield 2,[(1,2),(1,3),(2,3)]
def trans(x,simple=False): # first axis: 15 elementary symmetric matrices
    w={ij:x[j] for j,ij in enumerate(pairs)}
    h=w[0,4]
    for ij in it.combinations(one,2):
        w[ij]=w[ij]+h
    z=[w[ij] for ij in plain]
    if simple:
        z.append(h+w[1,4]+w[2,4]+w[3,4])
        z.append(h+b*(w[0,1]+w[0,2]+w[0,3]))
        return np.stack(z,axis=-1)
    for n,L in covers():
        # clear denominators with 1+t only when needed
        d=b if any(4 in s for s in L) else 1
        a=n*d*h
        for u,v in L:
            a=a+(t if max(u,v)==4 else t*d)*w[min(u,v),max(u,v)]
        z.append(a)
    return np.stack(z,axis=-1)
@lru_cache(None)
def add(x,e):
    if not e:return x
    g={x[v] for v in e}
    return tuple(min(g) if a in g else a for a in x)
def edge(f,i):
    if not i:return ()
    return tuple(v for k,v in enumerate(f,1) if i!=k)
def state(x):
    a,d,c=x[:3]
    return 4 if a==d==c else 1 if d==c else 2 if a==c else 3 if a==d else 0
def root(x,y,test):
    if test[0] in 'DF':
        i,j=sorted((state(x),state(y)))
        rank=[0,1,1,1,2]
        r=2*len(x)-len(set(x))-len(set(y))-rank[i]-rank[j]
        D=int((i,j)==(0,4))-int(1<=i<j<=3)
        if test=='D':return D*b**r
        k=int(test[1])
        f=int(i<j and k in (i,j))*(b if j==4 else 1)
        return (f-t*D)*b**r
    r=2*len(x)-len(set(x))-len(set(y))-2
    def flag(p):
        a,c,d,e=p[:4]
        return a==c,d==e,a!=c and ((a==d and c==e)or(a==e and c==d))
    X,U,I=flag(x);Y,V,J=flag(y)
    d=(X-Y)*(U-V);p=I+J;g=X*J+Y*I
    s={'L':d-g,'H':2*b*p-t*(d+g),'R':b*p-t*d,'C':d}[test]
    if not s:return 0
    assert r>=0
    return s*b**r
def tensor(n,faces,test):
    # tables of pairs of partitions, axes keep local elementary matrices
    @lru_cache(None)
    def ev(j,x,y):
        if j==len(faces):return root(x,y,test)
        f=faces[j];a=[add(x,edge(f,i))for i in range(5)];c=[add(y,edge(f,i))for i in range(5)]
        L=[]
        for u,v in pairs:
            v0=ev(j+1,a[u],c[v])
            if u!=v:v0=v0+ev(j+1,a[v],c[u])
            L.append(v0)
        return np.array(L,dtype=object)
    z=ev(0,tuple(range(n)),tuple(range(n)))
    ev.cache_clear()
    return z
def unpack(s):
    out=[]
    while s:
        u=s%t
        if u>=t//2:u-=t
        out.append(u)
        s=(s-u)>>K
    return out
def verify(n,faces,test,small=(),expected=None):
    z=tensor(n,faces,test)
    for j in range(len(faces)):z=trans(z,j in small)
    low=top=nz=active=fail=0;ex=None
    cache={}
    for k,s in enumerate(z.flat):
        if s==0:continue
        active+=1
        if s not in cache:
            a=unpack(s)
            cache[s]=min(a),max(a),sum(v!=0 for v in a)
        m,M,v=cache[s];nz+=v
        if m<0:
            fail+=1
            if ex is None:ex=(tuple(map(int,np.unravel_index(k,z.shape))),unpack(s))
        low=min(low,m);top=max(top,M)
    print(' '.join(''.join(map(str,f)) for f in faces),test,z.size,active,nz,low,top,fail,ex or '',flush=True)
    if expected is None:
        if fail:raise RuntimeError("negative digit")
    elif ex!=expected:raise RuntimeError(("unexpected obstruction",ex))
    return z.size,active,nz,top

def relabel(fs,p):
    return tuple(sorted(tuple(sorted(p[i] for i in f)) for f in fs))
def bags(n):
    V=range(n)
    U={f for f in it.combinations(it.combinations(V,3),4)
       if all(sum(i in h for h in f)>=2 for i in V)}
    while U:
        f=min(U)
        U.difference_update(relabel(f,p) for p in it.permutations(V))
        yield f
def cases():
    yield 3,((0,1,2),)*2,'D'
    yield 3,((0,1,2),)*2,'F1'
    for n in (4,5,6):
        for f in bags(n):
            P=list(it.permutations(range(n)))
            G=[p for p in P if relabel(f,p)==f]
            for test in ['D','F1','L']:
                seen=set()
                for a in P:
                    def code(p):
                        x,y,z,w=[p[i] for i in a[:4]]
                        if test=='D':return tuple(sorted((x,y,z)))
                        if test=='F1':return (x,)+tuple(sorted((y,z)))
                        return tuple(sorted((x,y)))+tuple(sorted((z,w)))
                    key=min(map(code,G))
                    if key in seen:continue
                    seen.add(key)
                    yield n,relabel(f,[a.index(v) for v in range(n)]),test
if __name__=='__main__':
    # Optional case numbers, counted from zero.
    keep=set(map(int,sys.argv[1:]))
    for j,(n,F,h) in enumerate(cases()):
        if not keep or j in keep:
            print(j,end=' ')
            if j!=85:verify(n,F,h)
            else:
                assert F==((0,1,4),(0,1,5),(2,3,4),(2,3,5)) and h=='L'
                verify(n,F,h,expected=((5,14,14,14),[0,-2,-6,-6,-2]))
                for p,q in it.combinations(range(4),2):
                    print('85.'+str(p)+str(q),end=' ')
                    verify(n,F,h,(p,q))
    if not keep:
        print('H',end=' ')
        verify(4,((1,2,3),(0,2,3)),'H',expected=((14,14),[0,-2,-2]))
