"""Independent three-hub calculation by inversion on pairs of partitions."""
from itertools import product,permutations
from hashlib import sha256
from math import prod
from collections import Counter

# State codes are the sets of hub pairs connected, in order 01, 02, 12.
states = [0,1,2,4,7]
pairs = [(0,1),(0,2),(1,2)]
rank = {0:0,1:1,2:1,4:1,7:2}
deg = sorted({(i.bit_count()+j.bit_count(),int(i==7)+int(j==7))
              for i,j in product(states,repeat=2)})

def rows(h,edges):
    cumulative = {}
    output = []
    for a,b in product(states,repeat=2):
        c = a.bit_count()+b.bit_count()
        d = int(a==7)+int(b==7)
        ways = prod(bool(a & j)+bool(b & j) for j in (1,2,4) if edges & j)
        coeff = [ways]
        for i,j in deg[:h]:
            coeff = [(c-i)*x+(d-j)*y for x,y in zip(coeff+[0],[0]+coeff)]
        coeff = [0]*(edges.bit_count()+h)+coeff
        # Invert the cumulative totals in a linear extension of the refinement order.
        for (a0,b0),poly in cumulative.items():
            if a & a0 == a0 and b & b0 == b0:
                coeff = [x-y for x,y in zip(coeff,poly)]
        cumulative[a,b] = coeff
        shift = rank[a]+rank[b]
        assert not any(coeff[:shift]) and min(coeff)>=0
        for j,x in enumerate(coeff[shift:]):
            if x:
                output.append((a,b,j,x))
    return output

def orbits(t):
    # Mark zero in a triple is the shared vertex. Use only permutations
    # preserving that vertex, or the unordered set of two unordered pairs.
    actions = []
    for a in permutations(range(t)):
        if (a[0]==0 if t==3 else a[0]//2==a[1]//2):
            actions.append(a)
    todo = {x for x in product(range(-3,8),repeat=t)
            if all(x.count(j)<2 for j in (-1,-2,-3))}
    reps = []
    while todo:
        p = todo.pop()
        orbit = set()
        for sig in permutations(range(3)):
            translated = []
            for y in p:
                if y<0:
                    translated.append(-1-sig[-1-y])
                else:
                    translated.append(sum(2**sig[i] for i in range(3) if y//(2**i)%2))
            orbit.update(tuple(translated[i] for i in a) for a in actions)
        reps.append(min(orbit))
        todo.difference_update(orbit)
    return sorted(reps)

def add_link(x,y,t):
    if t[x]==t[y]:
        return 1
    mask = t[x]|t[y]
    for j in range(len(t)):
        if mask & (1<<j):
            t[j] = mask
    return 0

def wired(a):
    u = [1<<i for i in range(7)]
    for j,(x,y) in enumerate(pairs):
        if a & (1<<j):
            add_link(x,y,u)
    return u

def query(p,xy):
    a,b,c,d = [p[j] for j in xy]
    return (a==b,c==d,a!=b and {a,b}=={c,d})

def boundary(p):
    ends = [-1-x if x<0 else 3+i for i,x in enumerate(p)]
    xy = ends if len(p)==4 else [ends[0],ends[1],ends[0],ends[2]]
    ed = [(3+i,j) for i,x in enumerate(p) if x>=0 for j in range(3) if x & (1<<j)]
    mass = {}
    for r,b in product(states,repeat=2):
        vec = Counter()
        state = (wired(r),wired(b))
        # Explicit edge-by-edge two-colour recursion, including repeated marks.
        def run(k,excess):
            if k==len(ed):
                vec[excess,query(state[0],xy),query(state[1],xy)] += 1
                return
            for block in state:
                save = block.copy()
                run(k+1,excess+add_link(*ed[k],block))
                block[:] = save
        run(0,0)
        scores = Counter()
        for (d,(x,u,i),(y,v,j)),n in vec.items():
            c = x*u - x*v
            for k,val in enumerate((i*y,i*v)):
                scores[k,d] += n*(c-val)
                scores[k+2,d] += n*(2*i-c-val)
                scores[k+2,d+1] += n*(c+val)
            if len(p)==3:
                if x!=u:
                    scores[4+int(u),d+int(j or (y and v))] += n
                    scores[7,d] += n*int(x==y and u==v)
                if x and u and not (j or y or v):
                    scores[6,d] += n
                if i and y!=v:
                    scores[6,d] -= n
        mass[r,b] = [(k,d,n) for (k,d),n in scores.items() if n]
    return mass

def check(t):
    dig = sha256()
    total = 0
    base = [rows(h,m) for h in range(6) for m in range(8)]
    reps = orbits(t)
    for p in reps:
        data = boundary(p)
        for row in base:
            values = [[0]*24 for _ in range(4 if t==4 else 8)]
            for r,b,s,n in row:
                for k,d,x in data[r,b]:
                    values[k][s+d] += x*n
            for v in values:
                total += 1
                dig.update((' '.join(map(str,v))+'\n').encode('ascii'))
    print('Marks',t,'representatives',len(reps),'arrays',total,flush=True)
    print('Coefficient SHA-256',dig.hexdigest(),flush=True)

def cycle():
    # Queries are the two diagonals of the cycle 0-1-3-2-0.
    v = Counter()
    for colors in product(range(2),repeat=4):
        tag = (wired(0),wired(0))
        k = sum(add_link(*e,tag[c]) for e,c in zip([(0,1),(0,2),(1,3),(2,3)],colors))
        x,u,i = query(tag[0],(2,1,0,3))
        y,w,j = query(tag[1],(2,1,0,3))
        v[k] += i-x*(u-w)
        v[k+1] += x*(u-w)
    assert dict(v)=={0:-2,1:3,2:1},v
    print('Cycle coefficients',v[0],v[1],v[2],flush=True)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    cycle()
    check(3)
    check(4)
