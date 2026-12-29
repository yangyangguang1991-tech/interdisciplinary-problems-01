"""Integer checks for four covering vertices and at most one external site.

Run alongside marked.py. Use Python 3.11 or later with assertions enabled.
"""
from itertools import combinations, permutations
from collections import Counter
from functools import cache
from marked import (PAIRS, STARS, STATES, D, INDEX, RANK, X, Y, merge,
                    columns, edges, signals, check, operators)


def placements():
    for b in range(4):
        for c, d in combinations([i for i in range(4) if i != b], 2):
            yield (4, b, c, d)
    for c, d in combinations(range(4), 2):
        yield (4, c, 4, d)
    for a in range(4):
        for d in range(4):
            if a != d:
                yield (a, 4, a, d)


@cache
def join(p, mask):
    touched = {p[i] for i in range(4) if mask >> i & 1}
    u = merge(p, mask) + (min(touched, default=4),)
    return u, mask.bit_count() - len(touched)


def scores(p, r, s):
    # Pairs (a,b) mean a*Y+b*X, with X=t, Y=1+t.
    x, u, i = signals(p, s)
    w, v, j = signals(r, s)
    c = x*(u-v)
    yield c-i*w, 0
    yield c-i*v, 0
    yield 2*i-c-i*w, c+i*w
    yield 2*i-c-i*v, c+i*v
    if s[0] == s[2]:
        A, B = x*(1-u), u*(1-x)
        C, F = w*(1-v), v*(1-w)
        z = x*u*((1-w)*(1-v)-j) - i*(C+F)
        v1 = j+w*v
        v0 = 1-v1
        yield z, 0
        yield A*v0-z, A*v1+z
        yield B*v0-z, B*v1+z
        yield (A+B)*v0-(A*C+B*F)-2*z, (A+B)*v1+z


def columns_for_queries():
    # Pair red and blue orders. For diagonal hub states use only one copy.
    total = 0
    for m in range(1,16):
        for s in placements():
            length = 8 if s[0] == s[2] else 4
            total += 1
            negatives = [0]*length
            vec = [[] for _ in range(length)]
            for k, (p,r) in enumerate(STATES):
                if p > r:
                    continue
                rows = [[0]*5 for _ in range(length)]
                for a in range(16):
                    if a & ~m:
                        continue
                    h1, e1 = join(p, a)
                    h2, e2 = join(r, m^a)
                    e = e1+e2
                    assert e <= 3
                    orders = [(h1,h2)] if p==r else [(h1,h2),(h2,h1)]
                    for x,y in orders:
                        for row,(a0,b0) in zip(rows,scores(x,y,s),strict=True):
                            row[e] += a0
                            row[e+1] += b0
                for j,row in enumerate(rows):
                    if min(row) < 0:
                        negatives[j] |= 1 << k
                    for e,num in enumerate(row):
                        if num:
                            vec[j].append((k*5+e,num))
            for j,row in enumerate(vec):
                yield m,s,j,negatives[j],row
    assert total == 450


def permute(mask, pp):
    return sum(1<<pp[j] for j in range(4) if mask>>j & 1)


def permutations_of_edges():
    triples = STARS[1:]
    for pp in permutations(range(4)):
        tr = [triples.index(permute(m,pp)) for m in triples]
        pos = [PAIRS.index(permute(m,pp)) for m in PAIRS]
        masks = [sum(1<<pos[i] for i in range(6) if m>>i & 1)
                 for m in range(64)]
        yield tr,masks


@cache
def factors(rank):
    return [X**(6-rank+e)*Y**(rank+4-e) for e in range(5)]


def exam():
    table = list(columns_for_queries())
    perm = list(permutations_of_edges())
    # Collect the groups by the support of the hub vector.
    groups = {}
    cols = []
    for ix,t in columns({INDEX[D,D]:1}):
        cols.append((ix,t))
        u = ix[1:]
        sym = [masks for tr,masks in perm if tuple(u[k] for k in tr)==u]
        for mask,vals in edges(t):
            if any(op[mask]<mask for op in sym):
                continue
            assert all(vals[INDEX[STATES[k][::-1]]]==w for k,w in vals.items())
            support = sum(1<<k for k in vals if STATES[k][0]<=STATES[k][1])
            groups.setdefault(support,[]).append((len(cols)-1,mask))
    print("Columns",len(cols),"direct-edge orbits",sum(map(len,groups.values())),
          "supports",len(groups),flush=True)
    print("Tests per orbit",len(table),flush=True)
    stats = Counter()
    for ni,(support,collection) in enumerate(groups.items(),1):
        # Terms in each state have the indicated nonnegative basis weights.
        # If no state carries a negative coefficient, the sign follows directly.
        ops = []
        for m,s,j,negatives,row in table:
            if negatives & support:
                key = 'allocation' if j>=4 else 'triple' if s[0]==s[2] else 'quad'
                ops.append((m,s,j,key,[(i,num) for i,num in row if support>>(i//5)&1]))
        stats["direct sign"] += (len(table)-len(ops))*len(collection)
        if not ops:
            continue
        for col,mask in collection:
            ix,t = cols[col]
            u = t
            for j in range(6):
                if mask>>j & 1:
                    v = Counter()
                    op = operators(PAIRS[j])
                    for k,w in u.items():
                        a,b = op[k]
                        v[a] += w
                        v[b] += w
                    u = v
            vals = [0]*(5*len(STATES))
            for k,w in u.items():
                if support>>k & 1:
                    vals[5*k:5*k+5] = [w*h for h in factors(RANK[k])]
            d = sum(ix)+10
            for m,s,j,key,row in ops:
                value = sum(vals[k]*c for k,c in row)
                if not check(value,d):
                    raise ArithmeticError((ix,mask,m,s,j,d))
                stats[key] += 1
        if ni%100==0:
            print("Group",ni,flush=True)
    assert sum(stats.values()) == sum(map(len,groups.values()))*len(table)
    for category in sorted(stats):
        print(category,stats[category])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    exam()
