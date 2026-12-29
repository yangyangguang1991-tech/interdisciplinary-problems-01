"""Check all increasing Boolean functions on four inputs with fixed trial profiles."""
from functools import lru_cache
from itertools import product
from math import comb
@lru_cache(None)
def tails(n,a,b):
    """All left tails with common denominator b**n."""
    out=[0]
    for j in range(n+1):
        out.append(out[-1]+comb(n,j)*a**j*(b-a)**(n-j))
    assert out[-1]==b**n
    return tuple(out)

def verify(weights,n):
    d=sum(weights)
    f=0
    active=0
    for k in range(1,n):
        f+=weights[k-1]
        g=f+weights[k]
        if f==0 or g==d:continue
        active+=1
        # Exhibit t with A(n,k,t) >= f/d and A(n,k+1,t) <= g/d.
        # The first inequality puts t below the matching parameter.
        a,b=1,2
        for _ in range(64):
            z=tails(n,a,b)
            if z[k]*d>=f*z[-1] and z[k+1]*d<=g*z[-1]:break
            if z[k]*d>=f*z[-1]:a,b=2*a+1,2*b
            else:a,b=2*a-1,2*b
        else:raise AssertionError((weights,n,k))
    return active


def upsets():
    # Value zero at the empty set and one at the full set.
    for mask in range(1 << 15, 1 << 16, 2):
        won = tuple(i for i in range(16) if (mask >> i) & 1)
        if all((mask >> (i | (1 << j))) & 1 for i in won for j in range(4)):
            yield won

def joint(v):
    # Each component has three trials. Use denominator 64 in each marginal.
    totals = []
    for k in range(1,4):
        weights = [1]
        for profile in v:
            left = tails(3,profile[k-1],4)[k]
            weights = [w*left for w in weights]+[w*(64-left) for w in weights]
        assert sum(weights)==64**4
        totals.append(weights)
    return totals

rules = list(upsets())
assert len(rules)==len(set(rules))==166
profiles = [(4,2,1),(3,3,3),(2,2,1),(4,4,0),(1,1,1)]
tested = 0
bounds = 0
for v in product(profiles, repeat=4):
    measures = joint(v)
    for rule in rules:
        right = [64**4]+[sum(q[i] for i in rule) for q in measures]+[0]
        mass = tuple(s-t for s,t in zip(right,right[1:]))
        assert min(mass)>=0
        tested += 1
        bounds += verify(mass,3)
print("Nonconstant increasing rules",len(rules))
print("Ordered input tuples",len(profiles)**4,"output laws tested",tested)
print("Nontrivial bounds",bounds)
print("PASS exact rational comparisons")
