"""Produce four-terminal score tests in the ordinary partition basis."""
from spec39 import *
from math import gcd
from collections import Counter
from pathlib import Path
from struct import pack
from hashlib import sha256
root=Path(__file__).resolve().parent

def relation(p):
    return sum(1<<j for j,e in enumerate(edges(4)) if
               e<1<<len(p) and fits(p,e))

# Use 96 bit digits to multiply polynomials by evaluating at 2**96.
# An absolute majorant computed at t=1 for all terms prevents carries.
L=96;B=1<<L
def coefficients(h):
    sign=1 if h>=0 else -1
    h=abs(h)
    w=[]
    while h:
        w.append(sign*(h%B))
        h//=B
    return tuple(w)

def reduce_row(row):
    # Remove only common positive polynomial factors.
    coeff=[coefficients(x) for _,x in row]
    n=min(next(j for j,x in enumerate(a) if x) for a in coeff)
    coeff=[a[n:] for a in coeff]
    while all(len(a)>1 and evalp(a,-1)==0 for a in coeff):
        q=[]
        for a in coeff:
            f=[a[0]]
            for x in a[1:-1]:f.append(x-f[-1])
            require(f[-1]==a[-1])
            q.append(tuple(f))
        coeff=q
    d=gcd(*(x for a in coeff for x in a))
    return tuple((j,tuple(x//d for x in a)) for (j,u),a in zip(row,coeff))

def newton(k,V):
    vectors=[tuple([1]*len(V))]
    for e in edges(k):
        y=[int(fits(a,e))+int(fits(b,e)) for a,b in V]
        vectors+=[tuple(x*s for x,s in zip(row,y))for row in vectors]
    z=[tuple([1]*len(V))]
    dim=[];bound=1;degree=0
    for tag,P in polys(k,V):
        nodes=sorted(set(P));dim.append(len(nodes))
        W=[tuple([1]*len(V))]
        for c in nodes[:-1]:
            D=[diff(p,c) for p in P]
            require(all(x==0 or min(d)>=0 for x,d in zip(W[-1],D)))
            W.append(tuple(x*evalp(d,B)for x,d in zip(W[-1],D)))
            bound*=max(map(sum,D))
            degree+=1
        z=[tuple(u*v for u,v in zip(t,y)) for t in z for y in W]
    Vnorm=sum(sum(map(abs,v)) for v in V.values())
    bound*=Vnorm*(2**len(edges(k)))
    degree+=max(map(len,V.values()))-1
    require(4*bound<B and degree<=30)
    print('levels',dim,'max bits',bound.bit_length(),flush=True)
    # A color state is an unordered pair of terminal partitions.
    S,higher=poset(k)
    A=[]
    for i,a in enumerate(S):
        for b in S[i:]:
            r=[]
            for j,(p,q) in enumerate(V):
                f=lambda x,t:all(not fits(x,e) or fits(t,e) for e in edges(k))
                r.append(int(f(a,p)and f(b,q))+int(f(a,q)and f(b,p)))
            A.append(tuple(r))
    signs=[evalp(u,B) for u in V.values()]
    inputs=set()
    for p in vectors:
        for t in z:
            v=tuple((i,x*y) for i,(x,y) in enumerate(zip(p,t)) if x and y)
            if v:inputs.add(v)
    out=set()
    mask=((B**(degree+1)-1)//(B-1))*(B//2)
    primitive=0
    for v in inputs:
        row=tuple((i,x*signs[i]) for i,x in v)
        # On a symmetric raw table the unordered atom is counted twice.
        if not any(sum(s*y[i] for i,s in row if y[i])&mask for y in A):continue
        primitive+=1
        out.add(reduce_row(row))
    print('products',len(vectors)*len(z),'distinct nonzero',len(inputs),
          'need interior',primitive,'reduced',len(out),
          'entries',sum(map(len,out)),flush=True)
    return sorted(out,key=lambda v:(len(v),v))

def save(k,side):
    V=form(k,side)
    tests=newton(k,V)
    outfile=root/('tests%d%s.bin'%(k,side))
    maxval=max((abs(x) for a in tests for i,p in a for x in p),default=0)
    print('coefficient bound',maxval,
          'degree',max((len(p)-1 for a in tests for i,p in a),default=0))
    with open(outfile,'wb') as f:
        def put(a):f.write(pack('<i',a))
        put(len(V))
        for a,b in V:put(relation(a));put(relation(b))
        put(len(tests))
        for v in tests:
            put(len(v))
            for i,p in v:
                put(i);put(len(p))
                for x in p:f.write(pack('<q',x))
    print('table',outfile.name,sha256(outfile.read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    for k in (3,4):
        for side in ('lower','upper'):save(k,side)
