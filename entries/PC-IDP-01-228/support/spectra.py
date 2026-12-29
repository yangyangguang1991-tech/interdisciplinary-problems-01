"""Refinement transforms and an independent test of the ordered state weights."""
from itertools import product, combinations
from math import prod
from collections import Counter
import marked as work

def blocks(a):
    return frozenset(frozenset(i for i in range(4) if a[i]==v) for v in set(a))

def finer(a,b):
    return all(any(e<=f for f in b) for e in a)

def union(p,edges):
    p=set(p)
    for x,y in edges:
        b=next(b for b in p if x in b)
        c=next(c for c in p if y in c)
        p.difference_update([b,c])
        p.add(b|c)
    return frozenset(p)

def equal(a,s):
    return any(set(s)<=b for b in a)

def subsets(s):
    for i in range(len(s)+1):
        yield from combinations(s,i)

def members(m):
    return [i for i in range(4) if (1<<i)&m]

def diagonal(p,r,m):
    hubs=members(m)
    if len(hubs)==2:
        return int(equal(p,hubs))+int(equal(r,hubs))
    good=[len(v) for v in subsets(hubs) if equal(p,v) and equal(r,set(hubs)-set(v))]
    b=good.count(0)+good.count(len(hubs))
    return (len(good)-b,b)

def signals(p,s):
    a,b,c,d=s
    # Use the induced equivalence relation on the four query labels.
    groups=frozenset(frozenset(i for i,v in enumerate(s) if v in g) for g in p)-{frozenset()}
    pair=lambda a,b:any({a,b}<=t for t in groups)
    I=int(len(groups)==2 and all(len(t)==2 for t in groups) and not pair(0,1))
    return int(pair(0,1)),int(pair(2,3)),I

def parts(p,s):
    a,b,c,d=s
    assert a==c
    # N,A,B,C,D
    one=int(equal(p,[a,b]))
    two=int(equal(p,[a,d]))
    other=int(equal(p,[b,d]))
    return (int(one+two+other==0),one*(1-two),two*(1-one),other*(1-one),one*two)

def factors(p,r,s):
    x,u,i=signals(p,s)
    w,v,j=signals(r,s)
    out=[x*u-x*v,i,i*w,i*v]
    if s[0]==s[2]:
        n,a,b,c,d=parts(p,s)
        N,A,B,C,D=parts(r,s)
        out.extend([a*(N+A+B),a*(C+D),b*(N+A+B),b*(C+D),d*N-c*(A+B),a*A+b*B])
    return out

def main():
    if not __debug__:
        raise SystemExit('Enable assertions.')
    pairs=[(blocks(p),blocks(r)) for p,r in work.STATES]
    assert len(set(pairs))==225
    ix={s:k for k,s in enumerate(pairs)}
    X=work.X
    # Verify all observations, including both orders of each margin.
    assert len(work.FORM)==15
    for s,w in work.FORM.items():
        data=[factors(p,r,s) for p,r in pairs]
        assert w==[[(j,v) for j,v in enumerate(row) if v] for row in zip(*data)]
    print('state and query comparisons',len(work.FORM)*len(pairs))
    for m in work.PAIRS:
        a,b=members(m)
        for (p,r),(j,k) in zip(pairs,work.operators(m),strict=True):
            assert (j,k)==(ix[union(p,[(a,b)]),r],ix[p,union(r,[(a,b)])])
    print('edge and state comparisons',len(work.PAIRS)*len(pairs))
    for i,(p,r) in enumerate(pairs):
        assert work.FACTORS[work.RANK[i]]==X**(len(p)+len(r)-2)*(X+1)**(8-len(p)-len(r))
    sub=[[j for j,(a,b) in enumerate(pairs) if finer(a,p) and finer(b,r)] for p,r in pairs]
    tables=[]
    for m in work.STARS:
        diag=[diagonal(p,r,m) for p,r in pairs]
        poles=sorted(set(diag))
        print('mask',m,'diagonal',poles)
        assert poles==work.operators(m)[0]
        # Compute the exact eigenpolynomials using a separate enumeration.
        table=[]
        for j in range(len(poles)):
            table.append([prod((a-c)*(X+1)+(b-d)*X for c,d in poles[:j]) for a,b in diag])
        tables.append(table)
    seen=set()
    initial=frozenset(frozenset([i]) for i in range(4))
    for indices,col in work.columns({ix[initial,initial]:1}):
        assert indices not in seen
        seen.add(indices)
        eig=[row[j] for row,j in zip(tables,indices)]
        for k,family in enumerate(sub):
            cumulative=sum(col.get(j,0) for j in family)
            assert cumulative==prod(row[k] for row in eig),(indices,k)
    assert seen=={s for s in product(range(9),*(range(6) for j in range(4))) if list(s[1:])==sorted(s[1:])}
    print('columns',len(seen),'cumulative polynomial comparisons',len(seen)*len(pairs))
    # Mixed-sign test covering endpoints of the digit interval.
    coeffs=[0,1,X//2-1,-X//2+1,-1,0]
    for ds in product(coeffs,repeat=4):
        v=sum(c*X**k for k,c in enumerate(ds))
        assert work.check(v,3)==(min(ds)>=0)
        assert work.positive(v,3)==sum(max(c,0)*X**k for k,c in enumerate(ds))
    print('signed digit comparisons',2*len(coeffs)**4)

if __name__=='__main__':
    main()
