"""Two-copy transfer on a three-vertex cover. Only Python 3.11+ is needed."""
from itertools import permutations, product
from collections import Counter
from functools import cache
from math import comb
from hashlib import sha256

# A state is the partition of the hubs, using their minimum representatives.
D = (0,1,2)
PAIRS = (3,5,6)
FULL = 7
HUBS = tuple(permutations(range(3)))

@cache
def attach(p, mask):
    touched = set(p[i] for i in range(3) if mask >> i & 1)
    if not touched:
        return p, 0
    z = min(touched)
    return tuple(z if c in touched else c for c in p), mask.bit_count()-len(touched)

@cache
def step(p,r,mask):
    # mask=7 means a new unmarked star. A two-bit mask means one hub edge.
    choices = PAIRS + (7,) if mask == 7 else (mask,)
    ans = []
    for m in choices:
        j,d = attach(p,m)
        k,e = attach(r,m)
        ans.extend([(j,r,d),(p,k,e)])
    return ans

# Diagonal values are a*q+b*q^2.
DIAG = ((0,0),(1,0),(2,0),(3,1),(4,1),(6,2))
def advance(tbl,mask=7,sub=(0,0)):
    out = Counter()
    for (p,r,d),v in tbl.items():
        for j,k,e in step(p,r,mask):
            out[j,k,d+e] += v
        for i,c in enumerate(sub,1):
            out[p,r,d+i] -= c*v
    assert min(out.values(),default=0) >= 0
    return +out

def transfer():
    rows = {}
    tbl = Counter({(D,D,0):1})
    for i,sub in enumerate(DIAG):
        for edges in range(8):
            row = tbl
            for j,mask in enumerate(PAIRS):
                if edges >> j & 1:
                    row = advance(row,mask)
            rows[edges,i] = row
        tbl = advance(tbl,7,sub)
    assert not tbl
    return rows

# Positive symbols specify neighborhoods, negative symbols designate hubs.
def representatives(t):
    actions = ((0,1,2),(0,2,1)) if t==3 else (
        (0,1,2,3),(0,1,3,2),(1,0,2,3),(1,0,3,2),
        (2,3,0,1),(2,3,1,0),(3,2,0,1),(3,2,1,0))
    seen = set()
    for pat in product((-3,-2,-1,0,1,2,3,4,5,6,7),repeat=t):
        fixed = [i for i in pat if i < 0]
        if len(fixed) != len(set(fixed)) or pat in seen:
            continue
        yield pat
        for sig in HUBS:
            x = [-1-sig[-j-1] if j<0 else sum(1 << sig[k] for k in range(3) if j >> k & 1) for j in pat]
            seen.update(tuple(x[i] for i in a) for a in actions)

@cache
def extensions(p,r,z):
    if z<0:
        return ((p,r,0,-1-z,-1-z),)
    ans = []
    for m in range(8):
        if m & ~z:
            continue
        n = z ^ m
        j,d = attach(p,m)
        k,e = attach(r,n)
        ans.append((j,k,d+e,(m&-m).bit_length()-1,(n&-n).bit_length()-1))
    return ans

def signals(p,lst):
    labels = [p[m] if m>=0 else 3+i for i,m in enumerate(lst)]
    if len(lst)==3:
        a,b,d = labels
        c = a
    else:
        a,b,c,d = labels
    return int(a==b),int(c==d),int(a!=b and ((a==c and b==d) or (a==d and b==c)))

def gadget(p,r,pat):
    out = Counter()
    def visit(i,p,r,d,a,b):
        if i < len(pat):
            for j,k,e,c,f in extensions(p,r,pat[i]):
                visit(i+1,j,k,d+e,a+(c,),b+(f,))
            return
        X,U,I = signals(p,a)
        Y,V,J = signals(r,b)
        c = X*(U-V)
        for j,k in enumerate((Y,V)):
            out[j,d] += c-I*k
            out[2+j,d] += 2*I-c-I*k
            out[2+j,d+1] += c+I*k
        if i == 3:
            A,B = X*(1-U), (1-X)*U
            N1,A1,B1 = (1-Y)*(1-V)-J, Y*(1-V), (1-Y)*V
            out[4,d] += A*(1-J-Y*V)
            out[4,d+1] += A*(J+Y*V)
            out[5,d] += B*(1-J-Y*V)
            out[5,d+1] += B*(J+Y*V)
            out[6,d] += X*U*N1-I*(A1+B1)
            out[7,d] += A*A1+B*B1
    visit(0,p,r,0,(),())
    return [(j,i,k) for (j,i),k in out.items() if k]

def sub(p,q):
    assert len(p)==len(q)
    return [a-b for a,b in zip(p,q)]

def add(p,q):
    assert len(p)==len(q)
    return [a+b for a,b in zip(p,q)]

def twice(p):
    return [2*x for x in p]

def mul(p,q):
    out = [0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        if a:
            for j,b in enumerate(q):
                out[i+j] += a*b
    return out

def allocation(p,b,z,e):
    assert z[-1]==0
    qz = [0]+z[:-1]
    m = sub(add(p,b),e)
    hz = sub(z,qz)
    disc = sub(mul(m,m),mul(hz,add(twice(m),qz)))
    yield z
    for x in (p,b):
        yield sub(x,hz)
        upper = [max(v,0) for v in sub(m,twice(x))]
        yield sub(disc,mul(upper,upper))

def transform(poly):
    a = list(poly)
    while len(a)>1 and a[-1]==0:
        a.pop()
    n = len(a)-1
    return [sum(a[i]*comb(n-i,k-i) for i in range(k+1)) for k in range(n+1)]

def tests(t):
    rows = transfer()
    allstates = sorted({(p,r) for row in rows.values() for p,r,d in row})
    assert len(allstates)==25
    digest = sha256()
    stats = Counter()
    patterns = list(representatives(t))
    for pat in patterns:
        values = {(p,r):gadget(p,r,pat) for p,r in allstates}
        for (edges,h),row in rows.items():
            ary = [[0]*24 for _ in range(8 if t==3 else 4)]
            for (p,r,d),v in row.items():
                for j,e,c in values[p,r]:
                    ary[j][d+e] += v*c
            for poly in ary:
                digest.update((' '.join(map(str,poly))+'\n').encode('ascii'))
            todo = ary[:4]
            if t==3:
                todo.extend(allocation(*ary[4:]))
            for j,poly in enumerate(todo):
                g = transform(poly)
                assert min(g)>=0,(t,pat,edges,h,j,poly,g)
                kind = 'margins' if j<4 else 'allocation'
                stats[kind,h,0] += 1
                stats[kind,h,1] += int(any(g))
                stats[kind,h,2] += sum(x>0 for x in g)
                stats[kind,h,3] += sum(g)
                stats[kind,h,4] = max(stats[kind,h,4],max(g))
    print('Labels',t,'orbits',len(patterns))
    print('Coefficient SHA-256',digest.hexdigest())
    print('Type order polynomials nonzero positive_entries sum maximum')
    for k in ('margins','allocation'):
        if k=='allocation' and t==4:
            continue
        for h in range(6):
            print(k,h,*(stats[k,h,j] for j in range(5)))

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    tests(3)
    tests(4)
