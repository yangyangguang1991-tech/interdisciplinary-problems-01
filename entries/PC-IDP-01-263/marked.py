"""A finite sign calculation for four hubs containing the marks."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product


# Evaluate a polynomial at X after multiplying by a power of Y=1+X.
# Ordinary integer operations implement addition and convolution exactly.
BITS = 320
X = 1 << BITS
Y = X+1
D = (0,1,2,3)
PAIRS = (3,5,6,9,10,12)
STARS = (15,7,11,13,14)

def merge(p,m):
    touched = {p[i] for i in range(4) if m >> i & 1}
    return tuple(min(touched) if i in touched else i for i in p)

def partitions():
    states = {D}
    for mask in PAIRS:
        states.update(merge(p,mask) for p in list(states))
    assert len(states)==15
    return sorted(states)

PARTS = partitions()
STATES = list(product(PARTS,repeat=2))
INDEX = {s:i for i,s in enumerate(STATES)}
RANK = [8-len(set(p))-len(set(r)) for p,r in STATES]
FACTORS = [X**(6-r)*Y**r for r in range(7)]

@cache
def operators(m):
    poles = set()
    rows = []
    for k,(p,r) in enumerate(STATES):
        if m in PAIRS:
            terms = [(merge(p,m),r,0),(p,merge(r,m),0)]
        else:
            terms = [(merge(p,s),merge(r,s^m),int(s==0 or s==m))
                     for s in range(16) if s & ~m == 0]
        a = b = 0
        off = Counter()
        for u,v,e in terms:
            j = INDEX[u,v]
            if k==j:
                a += 1-e
                b += e
            else:
                off[j,e] += 1
        rows.append(((a,b),off))
        poles.add((a,b))
    if m in PAIRS:
        return [tuple(INDEX[u,v] for u,v in ((merge(p,m),r),(p,merge(r,m))))
                for p,r in STATES]
    order = sorted(poles)
    assert all(a<=c and b<=d for (a,b),(c,d) in zip(order,order[1:]))
    assert all(rows[k][0]<rows[j][0] for k,(diag,off) in enumerate(rows) for j,e in off)
    return order,rows

def advance(t,rows,pole):
    u = defaultdict(int)
    for i,w in t.items():
        (a,b),off = rows[i]
        assert a >= pole[0] and b >= pole[1]
        q = w << BITS
        y = q+w
        if (a,b)!=pole:
            u[i] += (a-pole[0])*y+(b-pole[1])*q
        for (j,e),k in off.items():
            u[j] += k*(q if e else y)
    return u

def columns(t,ix=()):
    if len(ix)==len(STARS):
        yield ix,t
        return
    order,rows = operators(STARS[len(ix)])
    # Hub permutations act as the full symmetric group on the four triples.
    for j,pole in enumerate(order):
        if len(ix)<2 or ix[-1]<=j:
            yield from columns(t,ix+(j,))
        t = advance(t,rows,pole)
    assert not t

def edges(t,mask=0,start=0):
    yield mask,t
    for j in range(start,6):
        op = operators(PAIRS[j])
        row = defaultdict(int)
        for i,w in t.items():
            a,b = op[i]
            row[a] += w
            row[b] += w
        yield from edges(row,mask+(1<<j),j+1)

def places():
    for b in (1,2,3):
        c,d = (x for x in (1,2,3) if x!=b)
        yield (0,b,c,d)
    for a in range(4):
        for b,d in combinations([x for x in range(4) if x!=a],2):
            yield (a,b,a,d)

def signals(p,s):
    a,b,c,d = [p[k] for k in s]
    return int(a==b),int(c==d),int(a!=b and ((a==c and b==d) or (a==d and b==c)))

def formulas(s):
    a,b,c,d = s
    for p,r in STATES:
        x,u,i = signals(p,s)
        w,v,j = signals(r,s)
        cov = x*(u-v)
        # cov, crossing, crossing times each of the two marginals
        t = [cov,i,i*w,i*v]
        if a==c:
            A,B = x*(1-u),u*(1-x)
            C,F,N = w*(1-v),v*(1-w),(1-w)*(1-v)-j
            t.extend((A*(1-j-w*v),A*(j+w*v),B*(1-j-w*v),B*(j+w*v),
                      x*u*N-i*(C+F),A*C+B*F))
        yield t

FORM = {}
for s in places():
    vectors = list(formulas(s))
    FORM[s] = [[(j,c) for j,c in enumerate(t) if c] for t in zip(*vectors)]

@cache
def guard(d):
    return (X**(d+1)-1)//(X-1)*(X>>1)

def check(v,d):
    g = guard(d)
    u = v+g
    return u & g == g and 0 <= u and u.bit_length() <= BITS*(d+1)

def positive(v,d):
    # Discard negative digits in the signed base-X expansion.
    g = guard(d)
    u = v+g
    mask = ((u & g) >> (BITS-1))*(X//2-1)
    return u & mask

def tests(data,triple,d):
    c,i,w,v = data[:4]
    yield c-w,d
    yield c-v,d
    yield Y*(2*i)-c-w,d+1
    yield Y*(2*i)-c-v,d+1
    if triple:
        a,b,e,k,z,f = data[4:]
        p,r = Y*a+X*b,Y*e+X*k
        m = p+r-Y*f
        yield z,d
        yield p-z,d+1
        yield r-z,d+1
        disc = m*m-z*(2*m+X*z)
        for y in (p,r):
            g = positive(m-2*y,d+1)
            yield disc-g*g,2*d+2

def run():
    if not __debug__:
        raise SystemExit('Enable assertions.')
    stats = Counter()
    for ix,t in columns({INDEX[D,D]:1}):
        stats['columns'] += 1
        d = sum(ix)+6
        for mask,u in edges(t):
            stats['graphs'] += 1
            vals = [0]*225
            for j,w in u.items():
                vals[j] = w*FACTORS[RANK[j]]
            for s,patterns in FORM.items():
                rr = [sum(vals[j]*c for j,c in ans) for ans in patterns]
                triple = s[0]==s[2]
                for h,(value,degree) in enumerate(tests(rr,triple,d)):
                    if not check(value,degree):
                        raise ArithmeticError((ix,mask,s,h,degree))
                    key = 'allocation' if h>=4 else ('triple' if triple else 'quad')
                    stats[key] += 1
                    if value:
                        stats[key+' nonzero'] += 1
        if stats['columns']%100==0:print('blocks',stats['columns'],flush=True)
    for k in sorted(stats):
        print(k,stats[k])

if __name__ == '__main__':
    run()
