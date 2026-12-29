"""Nine-cell array. Exclude a matching internal to the cells and fixing s.
Requires Python 3.11+ with assertions. Uses exact integer and rational arithmetic.
"""
from collections import Counter
from fractions import Fraction as Rat
from itertools import product, combinations
from math import gcd, isqrt
from functools import lru_cache

I = range(3)


def add(*vs):
    return tuple(map(sum, zip(*vs)))


def times(k, v):
    return tuple(k*x for x in v)


def diff(u, v):
    return tuple(x-y for x,y in zip(u,v))


def eye(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))


def primitive(v):
    g = gcd(*v)
    if not g:
        return tuple(v)
    if next(x for x in v if x) < 0:
        g = -g
    return tuple(x//g for x in v)


def lower(v, k):
    # For equation v.z=0 eliminate z[k]. This common scalar is a unit at 3.
    m = len(v)
    return tuple(tuple((v[k] if j==i else -v[j] if k==i else 0)
                       for j in range(m) if j != k) for i in range(m))


def project(row, basis):
    return tuple(sum(x*y for x,y in zip(row,col) if x)
                 for col in zip(*basis))


def intersection(m, eqs):
    # Columns span the rational kernel and a 3-adically saturated lattice.
    b = eye(m)
    for row in eqs:
        v = primitive(project(row,b))
        if not any(v):
            continue
        if len(v)==1:
            return None
        k = next(i for i,x in enumerate(v) if x%3)
        h = lower(v,k)
        b = tuple(project(t,h) for t in b)
        g = gcd(*(x for t in b for x in t))
        assert g%3
        if g>1:
            b = tuple(tuple(x//g for x in t) for t in b)
    return b


def residue_test(a,b):
    rows = tuple(diff(x,y[0]) for y in (a,b) for x in y[1:])
    return any(all((sum(t*z for t,z in zip(row,w))-c)%3==0
                   for row,c in zip(rows,(2,1,2,1)))
               for w in product(I,repeat=len(a[0])))


def charts(four,sign,stats):
    n = 6 if four else 7
    units = eye(n)
    d,delta = units[:3],units[3]
    e = (1,1,sign) if four else (sign,1,1)
    l = [times(v,delta) for v in e]
    if four:
        l[0] = units[4]
    zero = times(0,delta)
    def z(r,j):
        return times(e[r],diff(d[(r-j)%3],l[r]))
    # Column j has two remaining contrasts, up to simultaneous negation and swap.
    options = []
    for j in I:
        q = units[5 if four else 4+j]
        entry = []
        for s,t in product(range(4),repeat=2):
            eq = []
            qs = [q]
            for r,k in enumerate((s,t),1):
                x,y = q,z(0,j)
                if k&2:
                    x,y = y,x
                if k&1:
                    x,y = times(-1,x),times(-1,y)
                qs.append(x)
                eq.append(diff(z(r,j),y))
            entry.append((tuple(qs),tuple(eq)))
        options.append(entry)
    for ix in product(range(16),repeat=3):
        stats['choices'] += 1
        v,rows = zip(*(options[j][ix[j]] for j in I))
        # v[j][r] is the remaining vertical contrast. Q is zero in a four-polygon group.
        def q(r,j):
            return zero if four and r==0 else v[j][r]
        lines = [add(*(q((i+2*j)%3,j) for j in I)) for i in I]
        base = intersection(n, sum(rows,())+tuple(diff(x,lines[0]) for x in lines[1:]))
        if not base:
            continue
        def f(x):
            return project(x,base)
        den,num = f(add(*d)),f(add(*l))
        if not all(map(any,(*base[:3],den,num,diff(den,num)))):
            continue
        a = [f(add(*(q((i+j)%3,j) for j in I))) for i in I]
        b = [f(add(*(q(r,j) for r in I))) for j in I]
        if not residue_test(a,b):
            continue
        stats['residues'] += 1
        assert 1 <=len(den)<=3
        points = []
        required = [*base[:3],den,num,diff(den,num),f(delta)]
        for r,j in product(I,repeat=2):
            i = (r-j)%3
            for color in (1,-1):
                gap = f(diff(v[j][r],times(color,delta if four and r==0 else l[r])))
                required.append(gap)
                for orient in (1,-1):
                    x6 = add(a[i],b[j],times(3*color,f(l[r])),times(3*orient,gap))
                    s6 = add(a[i],times(3*color,base[i]))
                    points.append((i,r,color,x6,s6))
        if not all(map(any,required)):
            continue
        stats['viable'] += 1
        stats['rank'+str(len(den))]+=1
        yield ix,(a,b,required,points,den,num)


# Affine polynomial rows are pairs (u,v), representing u-Xv.
def evaluate(row,x):
    u,v = row
    return diff(times(x.denominator,u),times(x.numerator,v))


def edge(left,right):
    return diff(left[3],right[3]),diff(left[4],right[4])


def det(rows,cols):
    if not rows:
        return (1,)
    out = [0]*(len(rows)+1)
    u,v = rows[0]
    for i,c in enumerate(cols):
        if not u[c] and not v[c]:
            continue
        m = det(rows[1:],cols[:i]+cols[i+1:])
        sign = (-1)**i
        for k,z in enumerate(m):
            out[k]+=sign*u[c]*z
            out[k+1]-=sign*v[c]*z
    return tuple(out)


@lru_cache(maxsize=50000)
def witness(rows):
    for indices in combinations(range(len(rows[0][0])),len(rows)):
        d = det(rows,indices)
        if any(d):
            return primitive(d)
    return ()


def divisors(n):
    assert n>0
    for i in range(1,isqrt(n)+1):
        if n%i==0:
            yield i
            if i*i<n:
                yield n//i


@lru_cache(maxsize=15000)
def roots(poly):
    p=list(poly)
    while p and not p[-1]:
        p.pop()
    while p and not p[0]:
        p.pop(0)     # the zero slope is impossible
    assert p
    if len(p)==1:
        return ()
    if len(p)==2:
        return (Rat(-p[0],p[1]),)
    if len(p)==3:
        a,b,c = p
        h = b*b-4*a*c
        if h<0 or isqrt(h)**2!=h:
            return ()
        return tuple({Rat(-b+k*isqrt(h),2*c) for k in (1,-1)})
    assert len(p)==4
    return tuple(Rat(x,y) for y in divisors(abs(p[3]))
                 for a in divisors(abs(p[0])) for x in (a,-a)
                 if p[0]*y**3+p[1]*x*y*y+p[2]*x*x*y+p[3]*x**3==0)


def split(points,c):
    bins = {(j,k):[] for j in I for k in (1,-1)}
    for point in points:
        i,r,k = point[:3]
        bins[((r-c*i)%3,k)].append(point)
    return [(bins[j,1],bins[j,-1]) for j in I]


def surplus(groups,equal):
    # Equality of the two projections on the current kernel is an equivalence
    # relation. A surplus class must have an edge going out of that class.
    best = None
    for plus,minus in groups:
        for p in plus:
            count = sum(equal(edge(p,q)) for q in plus)
            other = [edge(p,q) for q in minus if not equal(edge(p,q))]
            if count>len(minus)-len(other):
                if best is None or len(other)<len(best):
                    best = other
    return best


def slopes(chart,c):
    a,b,required,points,den,num=chart
    groups=split(points,c)
    dim=len(den)
    exceptional=set()
    generic=[]
    def go(mat):
        m = witness(mat)
        assert m
        exceptional.update(roots(m))
        if len(mat)==dim:
            return
        def zero(row):
            return not witness(mat+(row,))
        if any(zero((u,times(0,u))) for u in required):
            return
        edges=surplus(groups,zero)
        if edges is None:
            generic.append(mat)
        else:
            for row in set(edges):
                go(mat+(row,))
    go(((num,den),))
    return sorted(x for x in exceptional if x and x!=1 and x.denominator%3
                  and (x.numerator-c*x.denominator)%3==0),generic


def fixed(chart,x,c):
    a,b,required,pts,den,num=chart
    groups=split(pts,c)
    found=[]
    def go(eqs):
        base=intersection(len(den),eqs)
        if base is None:
            return
        proj=lambda u:project(u,base)
        if any(not any(proj(r))for r in required):
            return
        edges=surplus(groups,lambda row:not any(proj(evaluate(row,x))))
        if edges is None:
            found.append(base)
            return
        for eq in set(primitive(evaluate(row,x)) for row in edges):
            go(eqs+(eq,))
    go((evaluate((num,den),x),))
    return found


def search(four,sign):
    stats=Counter()
    for ix,chart in charts(four,sign,stats):
        for c in I:
            candidates,generic=slopes(chart,c)
            code = sum(((v//4)+4*(v%4))*16**j for j,v in enumerate(ix))
            key = f"{int(four)},{sign},{code},{c}"
            trace[key] = sorted(f"{x.numerator},{x.denominator}" for x in candidates)
            if audit is not None:
                assert set(trace[key]) <= set(audit[key])
                for pair in audit[key]:
                    val=Rat(*map(int,pair.split(',')))
                    assert val.denominator%3 and (val.numerator-c*val.denominator)%3==0
                    assert not fixed(chart,val,c)
            if generic:
                stats['generic']+=1
                if stats['generic']<7: print('generic',ix,c,generic[:1],chart[4:])
            for x in candidates:
                stats['tested']+=1
                ff=fixed(chart,x,c)
                if ff:
                    stats['fixed']+=1
                    if stats['fixed']<3: print('candidate',ix,x,ff[:1])
    print(four,sign,dict(stats),flush=True)
    return stats


trace, audit = {}, None

if __name__=='__main__':
    import sys, json
    if len(sys.argv)>1:
        with open(sys.argv[1], encoding='ascii') as inp:
            audit=json.load(inp)
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    expected = {(True,-1):(24,0,0), (True,1):(6,6,6),
                (False,-1):(48,48,435), (False,1):(18,18,34)}
    for four in (True,False):
        for sign in (-1,1):
            result = search(four,sign)
            assert result['choices'] == 4096
            assert (result['residues'], result['viable'], result['tested']) == expected[four,sign]
            assert result['generic'] == result['fixed'] == 0
    print('PASS: 72 cases, 475 rational specializations, no compatible matching.')

    if audit is not None:
        assert set(audit)==set(trace)
        print('Union cases verified:',sum(map(len,audit.values())))
    if '--trace' in sys.argv[2:]:
        print(json.dumps(trace,sort_keys=True))
