"""Exact counting at fixed modular shifts. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from math import factorial, gcd
from itertools import product
from math import comb


def starts(s,p):
    assert s>=0 and p>=1 and p%2
    R=1<<s
    # r, c, allowed to take B, multiset of necessary translations
    for c in range(0,R,2):
        yield R,c,R==1,((p*R,0),)


def advance(state):
    r,c,ok,S=state
    choices=[]
    if ok and r>1:
        choices.append(('B',r//2,c%(r//2)))
    if not c%2:
        choices.append(('A0',r,c//2))
        if r>1:
            choices.append(('A1',r,(c+r)//2))
    for kind,rr,cc in choices:
        B=(kind=='B')
        def hit(x,b):
            return b%2 if B else ((x-2*cc*b)//r)%2
        active=[x for x,b in S if hit(x,b)]
        if not active:continue
        for b in range(r):
            for u in range(c*b%r,min(active)+1,r):
                if not hit(u,b) or (not u and not 0<2*b<r):
                    continue
                T=[]
                for x,z in S:
                    flip=hit(x,z)
                    for sign in (-1,1):
                        y=x+sign*flip*u
                        a=(z+sign*flip*b)%r
                        assert y>=0 and y%2==0
                        if B:
                            assert a%2==0
                            a//=2
                        assert (y//2-cc*a)%rr==0
                        if y or a:T.append((y//2,a))
                if any(y==0 for y,a in T):continue
                assert sum(x for x,b in S)==sum(y for y,a in T)
                allow=bool(B or rr==1 or (kind=='A0' and b%2))
                child=(rr,cc,allow,tuple(sorted(T)))
                digit=None if B else (0 if b else u//r)
                yield (kind,u,b,digit),child


def graph(s,p):
    roots=tuple(starts(s,p))
    edges={}
    visiting=set()
    def visit(v):
        if v in edges:return
        assert v not in visiting,('nontrivial cycle',v)
        visiting.add(v)
        E=[]
        for w,y in advance(v):
            if y!=v:
                visit(y)
            else:
                assert w[0]=='A0' and w[2]==0 and p%w[3]==0
            E.append((w,y))
        assert sum(y==v for w,y in E)<=1
        visiting.remove(v)
        edges[v]=tuple(E)
    for v in roots:visit(v)
    return roots,edges


def feed(a,t,d,m):
    t=min(t+1,m) if a==d and d else int(d!=0)
    return d,t,int(t<m)


def pending(Q,w,r,R,alpha,rr):
    # Outstanding partners at the current length scale, with original labels.
    if alpha==1:return ()
    kind,u,b,d=w
    b*=R//r
    a=b*alpha%R
    if not u:a=min(a,-a%R)
    wait=set(Q)
    if (u,b) in wait:
        wait.remove((u,b))
    elif a!=b:
        wait.add((u,a))
    if any(x%2 or a%(R//rr) for x,a in wait):return None
    return tuple(sorted((x//2,a) for x,a in wait))


def contracted(s,p,m,alpha=1):
    roots,edges=graph(s,p)
    @cache
    def visit(v,a,t,Q):
        out=Counter()
        if v[0]==1 and not Q:
            x,z,loss=a,t,0
            for _ in range(m):
                x,z,flag=feed(x,z,1,m)
                loss+=flag
            out[m,0,loss]=1
        loop=0
        for w,y in edges[v]:
            kind,u,b,d=w
            q=pending(Q,w,v[0],1<<s,alpha,y[0])
            if q is None:continue
            x,z,loss=(a,t,0) if d is None else feed(a,t,d,m)
            if (y,x,z,q)==(v,a,t,Q):
                assert not loss
                loop+=1
            else:
                for (K,g,l),num in visit(y,x,z,q).items():
                    out[K+int(d is not None),g,l+loss]+=num
        assert loop<=1
        return {(K,g+loop,l):num for (K,g,l),num in out.items()}
    data=Counter()
    for v in roots:data.update(visit(v,p,m-1,()))
    return data,len(edges),visit.cache_info().currsize


def polynomial(s,p,m=None,alpha=1):
    """Ascending coefficients. s=0,p>1 gives the normalized odd count."""
    if not s and p==1:raise ValueError('P_1(k)=1/k')
    if m is None:m=(100*(4**s)*p).bit_length()
    assert 2**m>100*(4**s)*p
    assert alpha%2 and (alpha*alpha-1)%(1<<s)==0
    data,v,w=contracted(s,p,m,alpha)
    numer=defaultdict(Counter)
    for (K,g,b),num in data.items():
        if not g:continue
        poly=[F(num,factorial(g-1))]
        for j in range(1,g):
            poly=[x+(j-K)*y for x,y in zip([0]+poly,poly+[0])]
        for j,x in enumerate(poly):numer[b][j]+=x
    ans=Counter()
    for b,poly in numer.items():
        for j in range(max(poly),0,-1):
            ans[j-1]+=poly[j]
            poly[j-1]+=b*poly[j]
        assert poly[0]==0,(s,p,m,b,poly[0])
    while ans and not ans[max(ans)]:del ans[max(ans)]
    return tuple(ans[i] for i in range(1+max(ans,default=-1))),data,(v,w)


def words(s,p,h):
    """All normalized marked data, not just data in the stable range."""
    roots,edges=graph(s,p)
    def visit(v,i,pairs):
        if i==s+h:
            if v[0]==1:yield tuple(sorted(pairs))
            return
        for (kind,u,b,d),y in edges[v]:
            yield from visit(y,i+1,pairs+[(u<<i,b*((1<<s)//v[0]))])
    for v in roots:yield from visit(v,0,[])


def involutions(s):
    R=1<<s
    return [a for a in range(1,R,2) if a*a%R==1]


def add(*lists):
    return tuple(sum((a[i] for a in lists if i<len(a)),F(0))
                 for i in range(max(map(len,lists))))


def orbits(s,p,m=None):
    by={a:polynomial(s,p,m,a)[0] for a in involutions(s)}
    return by,tuple(x/(1<<(s-1)) for x in add(*by.values()))


def show(c):
    return ','.join(map(str,c)) or '0'


def run():
    for s,p in [(1,3),(1,9),(2,1),(2,3),(2,5),(2,7),(2,9),(2,15),
                (3,1),(3,3),(3,5),(4,1),(5,1)]:
        E,C=orbits(s,p)
        print(s,p,' '.join(f'{a}={show(E[a])}' for a in E),
              'classes',show(C),flush=True)
    print('PASS')


if __name__=='__main__':run()
