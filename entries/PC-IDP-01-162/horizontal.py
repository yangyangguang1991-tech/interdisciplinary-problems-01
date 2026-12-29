"""Exclusion of the horizontal case in the nine-cell model.

Use Python 3.12 without optimization. No packages, input files or saved
linear systems are used. All vector arithmetic is integral or rational.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, lcm

rows = range(3)
slots = range(4)
zero = (0,) * 10

def plus(*vs):
    return tuple(map(sum, zip(*vs)))

def minus(a, b):
    return tuple(x-y for x,y in zip(a,b))

def times(t, v):
    return tuple(t*x for x in v)

# First subtract s[0,-] from every first coordinate. The other five
# entries in order are 0+, 1-, 1+, 2-, 2+. Last five are h times these.
S = [zero] + [tuple(int(i == j) for i in range(10)) for j in range(5)]
def swap(v):
    return v[5:]+v[:5]

def primitive(v):
    g = gcd(*v)
    if g == 0:
        return zero
    if next(x for x in v if x) < 0:
        g = -g
    return tuple(x//g for x in v)

def pivot(v):
    return next(i for i,x in enumerate(v) if x)

def impossible(v):
    # Test the first five coordinates at 3. At 2, h is a unit.
    return (v[1]+v[2]-v[3]-v[4]) % 3 or (v[0]+v[2]+v[4]+v[5]+v[7]+v[9]) % 2

def clear(v, u, i):
    return primitive([x*u[i]-y*v[i] for x,y in zip(v,u)])

def eliminate(old, new, reverse=False):
    """Fraction-free Gauss-Jordan, returning None on a residue obstruction."""
    order = (5,6,7,8,9,0,1,2,3,4) if reverse else range(10)
    piv = {pivot(v):v for v in old}
    assert not (old and reverse)
    for v in new:
        while any(v):
            if impossible(v):
                return None
            i = next(k for k in order if v[k])
            if i not in piv:
                piv[i] = primitive(v)
                break
            v = clear(v,piv[i],i)
    for j in reversed(order):
        if j not in piv:
            continue
        for i in piv:
            if i != j and piv[i][j]:
                piv[i] = clear(piv[i],piv[j],j)
            if impossible(piv[i]):
                return None
    return tuple(piv[i] for i in order if i in piv)

@lru_cache(None)
def close(W):
    # Transfer pure relations in either direction since T=hS, h nonzero.
    while W is not None:
        R = eliminate((),W,True)
        if R is None:
            return None
        extra = [swap(v) for v in W if not any(v[:5])]
        extra += [swap(v) for v in R if not any(v[5:])]
        updated = eliminate(W,extra)
        if updated == W:
            return W
        W = updated
    return None

def reduce_form(W, v):
    """Represent a value by its numerator vector and positive denominator."""
    d = 1
    for u in W:
        j = pivot(u)
        if v[j]:
            d *= u[j]
            v = tuple(x*u[j]-y*v[j] for x,y in zip(v,u))
    g = gcd(d,*v)
    return tuple(x//g for x in v),d//g

def equality(L, R):
    a,b = L
    c,d = R
    return primitive([x*d-y*b for x,y in zip(a,c)])

def blue():
    # Choose two slots on each binary side. The bijection that occurs
    # twice can always be called 0->2,1->3. Its exceptional fiber is m.
    for b,c,d,m in product(rows, repeat=4):
        k = (0,b,c,d)
        edges = []
        for g,a in product(rows,range(2)):
            t = 2+(a ^ int(g == m))
            edges.append((((g+k[a])%3,a),((g+k[t])%3,t)))
        for signs in product((0,1), repeat=6):
            eps = {}
            for (u,v),e in zip(edges,signs):
                eps[u],eps[v] = e,1-e
            if any(sum(eps[i,t] for t in slots) != 2 for i in rows):
                continue
            val = {(i,t):S[2*i+eps[i,t]] for i,t in product(rows,slots)}
            gaps = {(a,t):swap(minus(val[j,t],val[i,a])) for (i,a),(j,t) in edges}
            # Use a spanning tree of the slot graph to express t-t_0.
            T = (zero,minus(gaps[0,3],gaps[1,3]),gaps[0,2],gaps[0,3])
            eq = [minus(minus(T[t],T[a]),swap(minus(val[j,t],val[i,a])))
                  for (i,a),(j,t) in edges]
            W = close(eliminate((),eq))
            if W is not None:
                X = {(i,t):plus(v,T[t]) for (i,t),v in val.items()}
                yield W,eps,X

def options():
    # Each key records constraints and the three twice-signed means.
    # The tag k specifies the omitted group in the midpoint equality.
    result = [defaultdict(set) for j in (0,1)]
    total = 0
    for W,eps,X in blue():
        total += 1
        delta = [plus(*(times(2*eps[i,t]-1,X[i,t]) for t in slots)) for i in rows]
        pairs = [[(a,b) for a in (0,1) for b in (2,3) if eps[i,a]!=eps[i,b]]
                 for i in rows]
        for j in (0,1):
            i0,i1,i2 = [ (r-j)%3 for r in rows ]
            for (a,b),(c,d) in product(pairs[i1],pairs[i2]):
                eq = [minus(X[i1,a],X[i1,b]),minus(X[i2,c],X[i2,d])]
                w = close(eliminate(W,eq))
                if w is None:
                    continue
                Y = tuple(reduce_form(w,delta[i]) for i in (i0,i1,i2))
                # Four times a midpoint, or four times the full cell mean.
                M = (plus(*(X[i0,t] for t in slots)),
                     times(2,plus(X[i1,1-a],X[i1,5-b])),
                     times(2,plus(X[i2,1-c],X[i2,5-d])))
                for k,(r,u) in enumerate(((1,2),(0,2),(0,1))):
                    if not any(Y[r][0]) or not any(Y[u][0]):
                        continue
                    result[j][w,Y].add((k,reduce_form(w,minus(M[r],M[u]))))
    print('Consistent slot and sign patterns before pair tests:',total)
    for j,t in enumerate(result):
        print('Column',j,'keys',len(t),'midpoint choices',sum(map(len,t.values())))
    assert total==924
    assert [len(t) for t in result]==[813,804]
    return result

def candidates(left,right):
    hist = Counter()
    answer = set()
    for (w,y),(v,z) in product(left,right):
        A = eliminate(w,v)
        if A is None:
            continue
        hist['rows'] += 1
        A = eliminate(A,[equality(a,b) for a,b in zip(y,z)])
        if A is None:
            continue
        hist['deltas'] += 1
        for (k,x),(l,t) in product(left[w,y],right[v,z]):
            if k != l:
                continue
            eq = [equality(x,t)]
            if k:
                eq.append(y[k][0])
            B = close(eliminate(A,eq))
            if B is None:
                continue
            Y = []
            for a,d in y:
                v0,b = reduce_form(B,a)
                Y.append(tuple(Q(i,b*d) for i in v0))
            if any(not any(Y[i]) for i in rows if i!=k):
                continue
            if Y[0] == Y[1] == Y[2]:
                continue
            hist['nonconstant'] += 1
            # A rank-nine system in ten variables has one free coordinate.
            assert len(B)==9
            free, = set(range(10))-{pivot(v) for v in B}
            val = [Q(1)]*10
            for u in B:
                val[pivot(u)] = -Q(u[free],u[pivot(u)])
            assert all(sum(x*y for x,y in zip(u,val))==0 for u in B)
            if not val[0]:
                continue
            h = val[5]/val[0]
            if h.numerator%3 != 0 or h.numerator%9 == 0 or h.denominator%3 == 0:
                continue
            if h.numerator%2==0 or h.denominator%2==0:
                continue
            if any(a*h!=b for a,b in zip(val,val[5:])):
                continue
            D = val[0]+val[2]-val[1]+val[4]-val[3]
            if not D:
                continue
            s = (Q(0),)+tuple(t/D for t in val[:5])
            delta = tuple(a[free]/(2*D) for a in Y)
            assert sum(delta) == 1+h
            answer.add((h,s,delta))
    print('After row constraints:',hist['rows'])
    print('After signed means:',hist['deltas'])
    print('Nonconstant systems counted with multiplicity:',hist['nonconstant'])
    print('Distinct normalized candidates:',len(answer))
    assert (hist['rows'],hist['deltas'],hist['nonconstant'])==(4255,370,24)
    return answer

def classify(ans):
    types = Counter()
    for h,s,delta in ans:
        d = [s[2*i+1]-s[2*i] for i in rows]
        a = [(s[2*i+1]+s[2*i])/2 for i in rows]
        e, = [i for i in rows if delta.count(delta[i])==1]
        L = delta[(e+1)%3]
        K = delta[e]-L
        if K.denominator%3 == 0 or (K.numerator-K.denominator)%3:
            types['column residue'] += 1
            continue
        assert h in (-3,3) and L==h/3 and K==1
        assert sorted(d)==[-1,1,1]
        k = d.index(-1)
        assert sorted(t-a[k] for t in a) == [Q(-1,3),0,Q(1,3)]
        types[str(h)] += 1
    assert len(ans) == 18 and types == {'column residue':10, '3':6, '-3':2}, types
    for tag in sorted(types):
        print('Class',tag,types[tag])

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable Python assertions.')
    classify(candidates(*options()))
