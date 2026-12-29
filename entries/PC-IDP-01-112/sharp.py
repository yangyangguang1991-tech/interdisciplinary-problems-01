"""Check two-site optima by parity masks and independent spin sums."""
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import prod

def check(n, links):
    edges = [(a,b,F(1+i%3,4+i%2)) for i,(a,b) in enumerate(links)]
    @cache
    def corr(a,b,removed):
        if a in removed or b in removed:
            return F(0)
        num = den = 0
        for s in product((-1,1),repeat=n):
            wt = prod(1+t*s[u]*s[v] for u,v,t in edges if u not in removed and v not in removed)
            num += wt*s[a]*s[b]
            den += wt
        return F(num,den)
    def group(a,present):
        seen = {a}
        for _ in range(n):
            for i,(u,v,t) in enumerate(edges):
                if present>>i & 1 and (u in seen or v in seen):
                    seen.update((u,v))
        return frozenset(seen)
    nmask = 1 << len(edges)
    masks = {}
    for state in range(nmask):
        boundary,wt = 0,F(1)
        for j,(u,v,t) in enumerate(edges):
            if state >> j & 1:
                boundary ^= (1<<u) ^ (1<<v)
                wt *= t
        masks.setdefault(boundary,[]).append((state,wt))
    vacuum = sum(x for s,x in masks[0])
    p = [corr(j,0,()) for j in range(n)]
    r = [corr(j,1,()) for j in range(n)]
    g = p[1]
    assert 0<g<1
    M = {}
    for a,d in product(range(n),repeat=2):
        value = loss = total = F(0)
        for odd,x in masks.get((1 << a) ^ (1 << d),()):
            for even,y in masks[0]:
                support = odd | even
                rest = (nmask-1)^support
                extra = rest
                while True:
                    # On a doubly even edge, presence has probability tanh(K)^2.
                    weight = x*y / vacuum**2
                    for j,(u,v,t) in enumerate(edges):
                        if rest >> j & 1:
                            weight *= t*t if extra >> j & 1 else 1-t*t
                    C = group(a,support | extra)
                    total += weight
                    if 0 in C and 1 in C:
                        value += weight
                    if C.isdisjoint((0,1)):
                        loss += weight*(g-corr(0,1,C))**2
                    if extra == 0:
                        break
                    extra = (extra-1)&rest
        assert total == corr(a,d,())
        M[a,d] = value
        assert (1-g*g)*value+loss == g*(p[a]*r[d]+r[a]*p[d])-g*g*(p[a]*p[d]+r[a]*r[d])
        if a in (0,1) or d in (0,1):
            assert loss == 0
    for z,w in [(0,1),(1,0)]:
        available = sum(1<<j for j,(a,b,t) in enumerate(edges) if a!=z and b!=z)
        for a in range(n):
            assert (corr(a,w,())==g*corr(a,z,())) == (a==z or w not in group(a,available))
    # Express a row in terms of its two nonnegative endpoint weights.
    for x,y,u,v in product(range(4),repeat=4):
        P,R,A,B = x+g*y,g*x+y,u+g*v,g*u+v
        assert ((P-g*R)/(1-g*g),(R-g*P)/(1-g*g)) == (x,y)
        peak = (g*(P*B+R*A)-g*g*(P*A+R*B))/(1-g*g)
        assert peak == x*u*M[0,0]+x*v*M[0,1]+y*u*M[1,0]+y*v*M[1,1]
    pairs = ((0,1,2,3),(0,2,1,3),(0,3,1,2))
    t = (1-g)/(1+g)
    best = (g/(1+g))**2*(3+2*t+3*t*t)/(3+2*t*t+3*t**4)
    H = {(a,b):p[a]*r[b]+p[b]*r[a] for a in range(n) for b in range(n)}
    equal = 0
    choices = [a for a in range(n) if p[a]>0]
    for marks in product(choices,repeat=4):
        terms = [(marks[a],marks[b],marks[c],marks[d]) for a,b,c,d in pairs]
        num = sum(M[a,b]*M[c,d] for a,b,c,d in terms)
        den = sum(H[a,b]*H[c,d] for a,b,c,d in terms)
        assert num <= best*den and den>0
        balanced = sum(r[j]==g*p[j] for j in marks)==sum(p[j]==g*r[j] for j in marks)==2
        assert (num==best*den) == balanced
        equal += int(balanced)
    print('sites',n,'edges',len(edges),'g',g,'source pairs',n*n,
          'quadruples',len(choices)**4,'maximizers',equal,'endpoint tests',4**4)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    check(2,[(0,1)])
    check(6,[(0,1),(0,2),(0,3),(1,4),(1,5)])
    check(5,[(0,2),(0,3),(1,2),(1,3),(2,3)])
    check(5,[(0,1),(0,2),(0,3),(2,3),(1,4)])
