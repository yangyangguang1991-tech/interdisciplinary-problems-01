"""Exact residue and linear tests in the diagonal direction.

Run with Python 3.12 and assertions enabled. No external dependencies.
Within a cell the two positive positions precede the two negative ones.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, lcm

I = range(3)
shapes = ((2,0,0),(0,2,2),(2,2,2),(4,0,2),(4,2,0),(4,2,2))

def choices(n, old=None):
    """All lifts of an individual coordinate by one ternary digit."""
    return range(0 if old is None else old,n,n//3)

def offsets(n, x=None):
    # Reversing an offset only permutes positions within each sign.
    if x is None:
        return range(0,n//2+1,3)
    return choices(n,x%(n//3))

def levels(n,r,kind,m,prior):
    """Yield a signed mean difference and a three-cell level table."""
    half = pow(2,-1,n)
    if kind==4 and len(set(m))!=1:
        return
    if prior:
        u0,old = prior
    else:
        u0,old = None,None
    def reduce4(w):
        return tuple(x%n for x in w)
    if kind==0:
        lists = [offsets(n,(old[j][0]-old[j][1])*half if prior else None) for j in I]
        for t in product(*lists):
            yield 0,tuple(reduce4((c+g,c-g,c+g,c-g)) for c,g in zip(m,t))
    elif kind==2:
        mids = choices(n,(old[0][0]-u0)%(n//3) if prior else r)
        for u,M in product(choices(n,u0),mids):
            yield u,tuple(reduce4((M+u,2*c-M,M-u,2*c-M)) for c in m)
    else:
        assert kind==4
        gaps = [offsets(n,(old[0][k]-old[0][k+1])*half if prior else None) for k in (0,2)]
        for u,f,g in product(choices(n,u0),*gaps):
            v,w = m[0]+half*u,m[0]-half*u
            yield u,(reduce4((v+f,v-f,w+g,w-g)),)*3

def patterns(n,shape,old=None):
    """Normalize a0=b0=0 and a1=1, then join on the column multisets."""
    if old:
        a,b,d,delta,H,X = old
        fixed = (a[2],b[1],b[2],*d,H)
        prior = [(delta[r],X[r]) for r in I]
    else:
        fixed = (2,1,2,0,0,0,2)
        prior = (None,)*3
    assert n in (9,27)
    half = pow(2,-1,n)
    for a2,b1,b2 in product(*(choices(n,x) for x in fixed[:3])):
        A,B = (0,1,a2),(0,b1,b2)
        C = [tuple((A[(r-j)%3]+B[j])%n for j in I) for r in I]
        cases = [list(levels(n,r,shape[r],C[r],prior[r])) for r in I]
        if not all(cases):
            continue
        for D in product(*(choices(n,x) for x in fixed[3:6])):
            S = [(A[i]+half*D[i],A[i]-half*D[i]) for i in I]
            index = []
            for r in I:
                box = defaultdict(list)
                for u,x in cases[r]:
                    key = []
                    for j,cell in enumerate(x):
                        s = S[(r-j)%3]
                        key.append(tuple(sorted((v-s[k//2])%n for k,v in enumerate(cell))))
                    box[tuple(key)].append((u,x))
                index.append(box)
            for key in index[0].keys() & index[1].keys() & index[2].keys():
                for trip in product(*(box[key] for box in index)):
                    U,Xnew = zip(*trip)
                    for Hnew in choices(n,fixed[6]):
                        if (sum(U)-Hnew*sum(D))%n:
                            continue
                        excess = Counter()
                        for r,j in product(I,repeat=2):
                            s = S[(r-j)%3]
                            for k,v in enumerate(Xnew[r][j]):
                                excess[(v-Hnew*s[k//2])%n] += 1 if k<2 else -1
                        if not any(excess.values()):
                            yield A,B,D,U,Hnew,Xnew

def basis(eq):
    """Rational row reduction. Each pivot row has a leading one."""
    pivots = {}
    for v in eq:
        v = list(map(Fraction,v))
        for i,w in sorted(pivots.items()):
            v = [x-v[i]*y for x,y in zip(v,w)]
        if not any(v):
            continue
        i = next(j for j,x in enumerate(v) if x)
        v = [x/v[i] for x in v]
        for j,w in pivots.items():
            pivots[j] = [x-w[i]*y for x,y in zip(w,v)]
        pivots[i] = v
    return pivots

def residue_system(shape,w):
    a,b,d,u,H,X = w
    assert not any(d+u)
    if shape[0]==4:
        # Every column separates into two distinct pairs. In a two-polygon
        # cell, the polygon positions are in the first pair of levels.
        for j in I:
            for r in I:
                L = X[r][j]
                assert sorted(L[:2])==sorted(L[2:]) and L[0]!=L[1]
        return 'split'
    active = [r for r in I if shape[r]==2]
    N = 3+len(active)
    eq = defaultdict(lambda:[0]*N)
    # Unknowns are H*d_i and 2*delta_r. For each residue of x-H*s the
    # exact signed sum is zero. A cell contributes two pairs of positions.
    for r,j in product(I,repeat=2):
        i = (r-j)%3
        assert X[r][j][:2]==X[r][j][2:]
        for k in range(2):
            row = eq[(X[r][j][k]-H*a[i])%9]
            row[i] -= 1
            if k==0 and r in active:
                row[3+active.index(r)] += 1
    R = basis(eq.values())
    for row in R.values():
        den = lcm(*(x.denominator for x in row))
        p = [int(x*den) for x in row]
        assert gcd(*p)==1
        if not any(p[3:]) and sum(p[:3])%2:
            return 'odd'
    if any(i>=3 and sum(map(bool,row))==1 for i,row in R.items()):
        return 'zero'
    assert len(R)==N-1
    free, = set(range(N))-set(R)
    y = [Fraction(1)]*N
    for i,row in R.items():
        y[i] = -row[free]
    assert all(sum(x*t for x,t in zip(row,y))==0 for row in eq.values())
    unit = sum(y[:3])
    assert unit and sorted(x/unit for x in y[:3])==[-1,1,1]
    assert len(active) in (1,2)
    assert all(x/unit==Fraction(2,len(active)) for x in y[3:])
    return 'two gaps'

def run():
    expected = ((243,0,240,0,3,0),(129,12,108,0,9,0),(99,18,72,9,0,0),
                (9,0,0,0,0,9),(9,0,0,0,0,9),(9,0,0,0,0,9))
    print('Shape | modulo nine | no lift | odd | zero | two gaps | split')
    for shape in shapes:
        data = set(patterns(9,shape))
        counts = Counter()
        for w in data:
            if any(w[2]+w[3]):
                assert next(patterns(27,shape,w),None) is None
                counts['no lift'] += 1
            else:
                counts[residue_system(shape,w)] += 1
        v = tuple(counts[t] for t in ('no lift','odd','zero','two gaps','split'))
        assert len(data)==sum(v)
        assert (len(data),*v)==expected[shapes.index(shape)]
        print(shape,len(data),*v)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without optimization.')
    run()
