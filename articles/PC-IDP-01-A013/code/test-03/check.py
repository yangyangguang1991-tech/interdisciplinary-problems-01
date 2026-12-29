"""Guo graph: all five positive weight classes, exact derivative certificate."""
from collections import defaultdict, Counter
from itertools import product
from math import prod, isqrt
from fractions import Fraction
from hashlib import sha256

def edges():
    for u,v in product(range(3),range(3,6)):
        yield u,v,int(u==2)
    for u in range(3):
        yield u,6,2+int(u==2)
        yield u+3,7,4

def merge(s,u,v):
    return tuple(s[u] if x==s[v] else x for x in s)

def tables():
    H=list(edges())
    counts=[defaultdict(int) for _ in range(4)]
    def visit(i,s,t):
        if i==len(H):
            v=merge(s,0,1)
            for f,w in enumerate([s,v,merge(s,6,7),merge(v,6,7)]):
                counts[f][(len(set(w)),)+tuple(t)]+=1
            return
        u,v,k=H[i]
        visit(i+1,merge(s,u,v),t)
        t[k]+=1
        visit(i+1,s,t)
        t[k]-=1
    visit(0,tuple(range(8)),[0]*5)
    for a in counts:assert sum(a.values())==32768
    return counts

def polynomial(rows):
    data=defaultdict(lambda:[0]*17)
    for i,j,sign in [(1,2,1),(0,3,-1)]:
        for u,r in rows[i].items():
            for v,s in rows[j].items():
                power=tuple(a+b for a,b in zip(u[1:],v[1:]))
                data[power][u[0]+v[0]]+=sign*r*s
    ans=[]
    for power,coef in sorted(data.items()):
        assert coef[0:2]==[0,0]
        total=0
        for k,x in enumerate(coef[2:]):
            total+=x
            if total:ans.append((total,k,power))
        assert total==0
    return ans


def coefficient(p,mask):
    # constant and linear parts of 2*P_q + sum_{i in mask} X_i^2 P_i
    R=[Counter(),Counter()]
    for c,j,e in p:
        if j in (1,2):R[j-1][e]+=2*c*j
        if j<=1:
            for i,v in enumerate(e):
                if v and mask>>i&1:
                    u=list(e);u[i]+=1
                    R[j][tuple(u)]+=c*v
    return R

def cover(data):
    log=[];certificate.append(log)
    M=10**8
    a={e:c*M for e,c in data.items() if c>0}
    b={e:-c*M for e,c in data.items() if c<0}
    pairs={}
    for e in b:
        pairs[e]=[]
        for u in a:
            if u>=e:continue
            v=tuple(2*i-j for i,j in zip(e,u))
            if v in a:pairs[e].append((u,v))
    n=len(b);steps=0;worst=10**10
    while b:
        vals={e:2*sum(isqrt(a[u]*a[v])for u,v in pairs[e]) for e in b}
        e=min(b,key=lambda e:(Fraction(vals[e],b[e]),e))
        B,V=b.pop(e),vals[e]
        assert V>B>0
        worst=min(worst,V*10000//B)
        lower=0
        for u,v in pairs[e]:
            x,y=(a[u]*B+V-1)//V,(a[v]*B+V-1)//V
            a[u]-=x;a[v]-=y
            assert min(a[u],a[v])>=0
            lower+=2*isqrt(x*y)
            steps+=1
            log.append([e,u,x,y])
        assert lower>=B
    assert sum(a.values())>0
    return n,steps,worst

def identity_check(p):
    # Coefficient of q^j for j>=2 needs no compensation.
    assert all(c>0 for c,j,e in p if j>=2)
    for i in range(10):
        row=[c for c,j,e in p if i==j]
        print(i,len(row),sum(c<0 for c in row))
    stats=[]
    for mask in range(32):
        rows=coefficient(p,mask)
        stats.extend(cover(r) for r in rows)
    n,t,m=zip(*stats)
    print('rows, deficits, pairs, least ratio x10000',len(n),sum(n),sum(t),min(m))

def eval_box(p,ls,n,d):
    # Each inverse activity is enclosed using outward rounded integers.
    assert n>=0 and d>0
    unit=10**35
    r=[]
    for l in ls:
        if n==0:r.append((unit*l,unit*l))
        else:
            num=unit*((d+n)**l-d**l)
            den=n*d**(l-1)
            lo=num//den
            r.append((lo,lo+1))
    result=[]
    for up in (False,True):
        ans=0
        for c,j,e in p:
            terms=prod(x[int(up==(c>0))]**u for x,u in zip(r,e))
            ans+=c*terms*unit**(30-sum(e))*n**j*d**(9-j)
        result.append(ans)
    assert result[0]<=result[1]
    return result

def signs(p):
    nums=[3361440,7829674,53583,1531163,119260]
    limits=[12,6,4,2,6]
    fixed=sum(c*112075**j*10**(10*(9-j)+8*sum(e))*
              prod(x**(k-i)for x,k,i in zip(nums,limits,e))
              for c,j,e in p)
    assert fixed<0
    print('fixed weights, q=0.0000112075: negative')
    ls=[30,13,1847,65,835]
    n=sum(ls[i]for _,_,i in edges())+2
    print('homogeneous graph',n-9,n)
    for a,b in [(0,1),(112040668,10**13),(112040671,10**13),(1,1)]:
        u,v=eval_box(p,ls,a,b)
        print('q',a,b,'signs',int(u>0)-int(u<0),int(v>0)-int(v<0))
        if a in (0,112040668): assert v<0
        else: assert u>0

if __name__=='__main__':
    if not __debug__:raise ValueError('enable assertions')
    certificate=[]
    p=polynomial(tables())
    assert len(p)==11417
    print('polynomial hash',sha256(str(sorted(p)).encode()).hexdigest())
    identity_check(p)
    signs(p)
    import sys, json
    if '--write' in sys.argv:
        with open('cover43.json','x',encoding='utf8') as f:
            json.dump(certificate,f,separators=(',',':'))
