"""Independent rational test of the inherited two-list proposition.

One slope ca belongs to {-1, 0, 1, 2} by the elementary gap argument.
The other is an arbitrary rational slope different from ca. All labeled
assignments and both internal edge choices are tested over the rationals.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import isqrt
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions.")

labels = list(product((-1, 1), repeat=2))
edges = list(combinations(range(4), 2))

def columns(perm, b):
    # The columns store twice the centered coordinates.
    s = [ca*e + f*b for e, f in labels]
    t = [(1-ca)*labels[k][0] + (1-b)*labels[k][1] for k in perm]
    return s, [i+j for i,j in zip(s,t)]

def diff(v, edge):
    i, j = edge
    return v[i] - v[j]

def poly(f0, f1, f2):
    # Coefficients for a polynomial of degree at most two.
    twice = f2 - 2*f1 + f0
    assert twice % 2 == 0
    a = twice // 2
    return (a, f1 - f0 - a, f0)

@lru_cache(None)
def roots(abc):
    a, b, c = abc
    if not a:
        if b:
            return (Q(-c, b),)
        if c:
            return ()
        raise ValueError("No constraint")
    disc = b*b - 4*a*c
    if disc < 0 or isqrt(disc)**2 != disc:
        return ()
    return tuple({Q(-b + k*isqrt(disc), 2*a) for k in (-1, 1)})

def acceptable(v):
    return v != ca

zero = (0, 0, 0)
def binary_unit(value):
    return value != 0 and value.numerator % 2 and value.denominator % 2

slopes = set()
equal_scale = set()
total = 0
zeros = 0
for ca in (-1,0,1,2):
    winners=set();freecases=[]
    cases = families = survivors = 0
    for perm in permutations(range(4)):
        data = [(b, *columns(perm, b)) for b in range(3)]
        for pair in edges:
            other = tuple(i for i in range(4) if i not in pair)
            repeated = poly(*(diff(x, pair) for b,s,x in data))
            for sign in (-1, 1):
                gap = poly(*(diff(x,other)-4*sign for b,s,x in data))
                for e1,e2 in product(edges, repeat=2):
                    cases += 1
                    first = poly(*(diff(s,e1)-ca*diff(x,e1) for b,s,x in data))
                    second = poly(*(diff(s,e2)-b*diff(x,e2) for b,s,x in data))
                    constraints = [f for f in (repeated,gap,first,second) if f != zero]
                    if not constraints:
                        # A family is harmless only when one of the three
                        # required nonzero linear functions is identically zero.
                        families += 1
                        forbidden = [poly(*(x[pair[0]] for b,s,x in data))]
                        for e in (e1,e2):
                            forbidden.append(poly(*(diff(x,e) for b,s,x in data)))
                        if not zero in forbidden: freecases.append((perm,pair,other,e1,e2))
                        continue
                    for v in roots(constraints[0]):
                        if not acceptable(v):
                            continue
                        s, x = columns(perm, v)
                        if not x[pair[0]] or not diff(x,e1) or not diff(x,e2):
                            continue
                        if (diff(x,pair)==0 and diff(x,other)==4*sign
                                and diff(s,e1)==ca*diff(x,e1)
                                and diff(s,e2)==v*diff(x,e2)):
                            survivors += 1
                            winners.add(v)
                            directions = tuple(sorted((Q(ca),v)))
                            slopes.add(directions)
                            ratio = abs(diff(s,pair))/(2*abs(ca-v))
                            if binary_unit(ratio): equal_scale.add(directions)
    
    assert not freecases and cases==10368
    total += cases
    zeros += families
    print('First slope',ca,'possible partners',', '.join(map(str,sorted(winners))))
assert total==41472
assert slopes=={(-1,0),(-1,Q(1,3)),(-1,1),(0,2),(Q(2,3),2),(1,2)}
assert equal_scale=={(-1,0),(1,2)}
def fmt(a):
    return ' '.join('('+str(k)+','+str(v)+')' for k,v in sorted(a))
print('Labeled assignments',total)
print('Identical equations with a forbidden zero',zeros)
print('Unordered slope pairs',fmt(slopes))
print('Unordered pairs after equal finite binary valuation',fmt(equal_scale))
assert not any(a*b*(1-a)*(1-b) != 0 for a,b in equal_scale)
print('PASS no pair with all coordinate projections nonzero')
