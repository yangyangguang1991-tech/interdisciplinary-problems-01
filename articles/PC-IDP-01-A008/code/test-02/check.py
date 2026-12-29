"""24 terms. Python 3.9+. All equations are homogeneous, over Q.
False = fourth slot in the majority parent, True = outside.
Digits are tested only after eliminating free variables.
The arithmetic reduction to these tests is in the accompanying paper.
"""
from itertools import product,combinations,permutations
from functools import lru_cache
from math import gcd
def add(*terms):
    a={}
    for m,t in terms:
        if isinstance(t,str):a[t]=a.get(t,0)+m
        else:
            for j,x in t.items():a[j]=a.get(j,0)+m*x
    return {k:v for k,v in a.items() if v}
def sub(*terms):return add(*[(1,t) if j==0 else (-1,t) for j,t in enumerate(terms)])
def sm(terms):return add(*[(1,t) for t in terms])
def norm(t):
    if not t:return t
    d=gcd(*t.values())*(1 if t[min(t)]>0 else -1)
    return {k:v//d for k,v in t.items()}
def red(t,sp):
    # Eliminate in insertion order. Multipliers are nonzero integers.
    if type(t)==str:t={t:1}
    for j,a in sp.items():
        if t.get(j):
            v=t[j]
            t={i:a[j]*x for i,x in t.items()}
            for i,x in a.items():
                t[i]=t.get(i,0)-v*x
                if not t[i]:del t[i]
            if not t:break
    return norm(t)
def span(terms,sp={}):
    d=sp.copy()
    for t in terms:
        z=red(t,d)
        if z:d[min(z)]=z
    return d
def signs(t):
    # The three unordered 2+2 partitions of slots 0,1,2,3.
    return ((0,0,1,1),(0,1,0,1),(0,1,1,0))[t]
@lru_cache(None)
def match(sign):
    a=[i for i in range(4) if sign[i]==0]
    b=[i for i in range(4) if sign[i]==1]
    return [tuple(zip(a,p)) for p in permutations(b)]



def compatible(E,values,p):
    # Only equations involving variables in 'values' have prescribed digits.
    sp={}
    for r in E:
        q=red(r,sp)
        if not q:continue
        untested=set(q)-set(values)
        if untested:j=min(untested)
        else:
            if sum(v*values[i] for i,v in q.items())%p:return False
            j=min(i for i,v in q.items() if v%p)
        sp[j]=q
    return True
def digitcheck(E,y,v,t,u):
    # side origins are free
    Es=[add((1,z),(sum(z.get(i,0) for i in y),'C'),(sum(z.get(i,0) for i in v),'F')) for z in E]
    prescribed={}
    if t is not None:prescribed.update(zip(y,signs(t)))
    if u is not None:prescribed.update(zip(v,signs(u)))
    return compatible(Es,prescribed,2)

def grid(k,side,mix=0,pure=0):
    # Grid indexed first by ternary colour and then by row slot.
    G=[]
    for i in range(3):
        if i<k:
            x=side+str(i)
            row=[x,x,x,'d'+str(i)]
            swap=(mix>>i)&1
        else:
            row=[c+str(i) for c in 'abcd']
            swap=(pure>>(i-k))&1
        if swap:row[2],row[3]=row[3],row[2]
        G.append(tuple(row))
    return G

def height(side,n=1):
    return ['y'+side+str(n)+str(j) for j in range(4)]

def at(X,s,e,i,j):
    return X[(i+(s,-s,0,e)[j])%3][j]

def one(X,y,s,e,t,a):
    L=[]
    for i in range(3):
        for j,r in match(signs(t))[a>>i&1]:
            L.append(sub(sub(at(X,s,e,i,j),y[j]),sub(at(X,s,e,i,r),y[r])))
    return L

def neq(X,y):
    # x-coordinates from different colours (or parents) are different.
    ans=[sub(y[i],y[j]) for i,j in combinations(range(4),2) if i<2]
    ans.extend(sub(i,j) for a,b in combinations(X,2) for i in sorted(set(a)) for j in sorted(set(b)))
    ans.extend(sub(r[0],i) for r in X if r[0]==r[1] for i in r[2:] if i!=r[0])
    return ans

def ok(sp,ne):
    return all(red(t,sp) for t in ne)

def halves(k,outside):
    y,v=height('L'),height('L',2)
    for mix in range(1 if outside else 1<<(k-1)):
        X=grid(k,'L',2*mix)
        for s,e in ([(1,i) for i in range(3)] if outside else [(1,0),(-1,0)]):
            for t,u,a,b in product(range(3),range(3),range(8),range(8)):
                if t==u:
                    if t!=0 or outside:continue
                elif any(signs(t)[i]!=signs(t)[j] for z in range(3)
                         for i,j in match(signs(u))[b>>z&1]):continue
                E=one(X,y,1,0,t,a)+one(X,v,s,e,u,b)
                ne=neq(X,y)+neq(X,v)
                if t==u:
                    for q in [y,v]:E.append(sub(sm(q[:2]),sm(q[2:])))
                    ne.extend(sub(sub(y[i],y[j]),sub(v[i],v[j]))
                              for i,j in combinations(range(4),2) if i<2)
                else:ne.extend(sub(q[2],q[3]) for q in [y,v])
                if ok(span(E),ne):yield (s,e,t==u),E,ne

def rename(rows,mapper):
    return [{mapper.get(j,j):v for j,v in r.items()} for r in rows]

def join(k,outside):
    data=list(halves(k,outside))
    cnt=[len(data),0,0,0]
    for perm in range(1 if outside else 1<<(3-k)):
        D={'L'+str(i):'R'+str(i) for i in range(k)}
        for i in range(k,3):
            if (perm>>(i-k))&1:
                D['c'+str(i)]='d'+str(i)
                D['d'+str(i)]='c'+str(i)
        for n in (1,2):D.update(zip(height('L',n),height('R',n)))
        for (p,E,ne),(q,F,nf) in product(data,repeat=2):
            if p!=q:continue
            cnt[1]+=1
            sp=span(E+rename(F,D))
            if not ok(sp,ne+rename(nf,D)):continue
            cnt[2]+=1
            if any(red(sub(i,j),sp) for i,j in list(D.items())[:k]):
                cnt[3]+=1
    print('two inner',k,outside,cnt,flush=True)
    if cnt[-1] or (outside and k==3 and cnt[0]):raise ValueError(cnt)

def first(k,outside,cnt):
    y,v=height('L'),height('R')
    M=range(1 if outside else 1<<(k-1))
    for l,r,perm in product(M,M,range(1 if outside else 1<<(3-k))):
        X=grid(k,'L',2*l)
        Z=grid(k,'R',2*r,perm)
        for t,u,a,b in product(range(3),range(3),range(8),range(8)):
            E=one(X,y,1,0,t,a)+one(Z,v,1,0,u,b)
            E.extend([sub(sm(y),sm(v)),sub(sm(x[0] for x in X[:k]),sm(x[0] for x in Z[:k]))])
            sp=span(E)
            ne=neq(X,y)+neq(Z,v)+[sub(i,j) for i in y for j in v]
            if not ok(sp,ne):continue
            if all(not red(sub(X[j][0],Z[j][0]),sp) for j in range(k)):continue
            cnt[0]+=1
            if not digitcheck(E,y,v,None if a in (0,7) else t,
                              None if b in (0,7) else u):continue
            yield X,Z,sp,ne,t,u,a,b

def closure(sp,blocks):
    # Transfer homogeneous relations between nonzero scalar multiples.
    while True:
        n=len(sp)
        for A in blocks:
            V=set(A)
            E={}
            for z in sp.values():
                r=red(z,E)
                if r:E[min(set(r)-V or set(r))]=r
            R=[r for r in E.values() if set(r)<=V]
            for B in blocks:
                if A!=B:sp=span(rename(R,dict(zip(A,B))),sp)
        if len(sp)==n:return sp
def search(g,sp,ne,i,cur):
    if i==3:
        yield cur,sp
        return
    for eq,p in g[i]:
        nxt=span(eq,sp)
        if ok(nxt,ne):
            yield from search(g,nxt,ne,i+1,cur+[p])
def cross(k,outside):
    y,v=height('L'),height('R')
    h,w=height('L',3),height('R',3)
    D=dict(zip(y+v,h+w))
    cnt=[0]*5
    for X,Z,sp,ne,t,u,a,b in first(k,outside,cnt):
        cnt[1]+=1
        N=rename([r for r in sp.values() if set(r)<=set(D)],D)
        sp=span(N,sp)
        H=[sub(i,j) for i in h for j in w]+ne+rename(ne,D)
        H.extend(sub(sub(y[i],v[j]),sub(h[i],w[j])) for i,j in product(range(4),repeat=2))
        if k==2:H.extend(sub(X[i][0],Z[i][0]) for i in range(2))
        # Each branch below chooses one cross direction.
        for s,e in ([(1,i) for i in range(3)] if outside else [(1,0),(-1,0)]):
            groups=[]
            for i in range(3):
                G=[]
                for p in permutations(range(4)):
                    T=[sub(sub(at(X,s,e,i,j),h[j]),sub(at(Z,s,e,i,r),w[r]))
                       for j,r in enumerate(p)]
                    tmp=span(T,sp)
                    if ok(tmp,H):G.append((T,p))
                groups.append(G)
                if not G:break
            if not G:continue
            cnt[2]+=1
            for b0,tmp in search(groups,sp,H,0,[]):
                cnt[3]+=1
                if not any(red(sub(X[i][0],Z[i][0]),tmp) for i in range(k)):
                    continue
                tmp=closure(tmp,[y+v,h+w])
                if ok(tmp,H):
                    cnt[4]+=1
                    # For the remaining pattern the cross/inner slope
                    # ratio must be both -2 and 2.
                    C=add((1,sub(h[3],h[0])),(2,sub(y[3],y[0])))
                    D2=add((1,sub(w[0],h[0])),(-2,sub(v[0],y[0])))
                    if red(C,tmp) or red(D2,tmp):raise ValueError('ratios')
                    print('single',k,outside,X,Z,t,u,a,b,s,e,b0,flush=True)
    print('two cross',k,outside,cnt,flush=True)
    if cnt[-1]>=2:raise ValueError(cnt)

if __name__=='__main__':
    for k in (3,2,1):
        for o in [True,False]:
            if k>=2:cross(k,o)
            join(k,o)
    print('PASS finite pairing exclusions only')
