"""Exact integer tests for the two-tail comparison. Python 3.11+."""
from itertools import combinations, product
from math import prod

def zeta(mass, width):
    """Replace each value by the sum over its submasks."""
    v = list(mass)
    for j in range(width):
        b = 1 << j
        for h in range(1 << width):
            if h & b:
                v[h] += v[h ^ b]
    return v

def odds(edges):
    # A retained arc contributes the integer odds, an absent arc contributes 1.
    return [1 + (a * 7 + b * 11) % 5 for a, b in edges]

def weights(edges):
    x = odds(edges)
    return [prod(a for i, a in enumerate(x) if h >> i & 1)
            for h in range(1 << len(x))]

def outgoing(edges, u):
    return sum(1 << j for j, (a, b) in enumerate(edges)
               if u >> a & 1 and not u >> b & 1)

def paths(edges, h):
    reach = [1 << a for a in range(4)]
    for j, (a, b) in enumerate(edges):
        if h >> j & 1:
            reach[a] |= 1 << b
    for b in range(4):
        for a in range(4):
            if reach[a] >> b & 1:
                reach[a] |= reach[b]
    return reach

def classify(starts, cap, W):
    # The cut pays one for each label with any start outside the source side.
    ok = sum(1 << i for i, s in enumerate(starts) if W & s)
    if not ok:
        return 0
    if ok.bit_count() == 1:
        return ok
    for u, c in enumerate(cap):
        if c + sum(bool(s & ~u) for s in starts) < 2:
            return 8  # multiple successes, no feasible pair
    return 16  # feasible

def transfers():
    arcs = [(a, b) for a in range(3) for b in range(4) if a != b]
    instances = samples = strict = 0
    for e in [edge for edge in arcs if edge[1] == 3]:
        a, b = e
        edges = [z for z in arcs if z != e]
        wt = weights(edges)
        cuts = [outgoing(edges, u) for u in range(8)]
        extra = [outgoing([e], u) for u in range(8)]
        cache = []
        for h in range(256):
            front = paths(edges, h)
            whole = paths(edges + [e], h | 256)
            W = sum(1 << j for j in range(4) if front[j] & 8)
            Z = sum(1 << j for j in range(4) if front[j] >> a & 1)
            W1 = sum(1 << j for j in range(4) if whole[j] & 8)
            cap = [(h & c).bit_count() for c in cuts]
            cap1 = [x + y for x, y in zip(cap, extra)]
            cache.append((W, Z, W1, cap, cap1))
        for I, X in product(range(1, 8), range(8)):
            if not I >> a & 1:
                continue
            starts = (I, X) if X else (I,)
            fresh = 1 << len(starts)
            groups = []
            for h, (W, Z, W1, cap, cap1) in enumerate(cache):
                old = classify(starts, cap, W)
                new = classify(starts + (1 << b,), cap, W)
                opened = classify(starts, cap1, W1)
                cd = bool(W >> b & 1) and not Z & X
                f = cd and old == 0
                g = cd and old == 1
                assert (new == 0) == (opened == 0)
                assert (new == fresh) == (old == 0 and W >> b & 1 == 1)
                assert new in (fresh,16)
                if f or g:
                    assert opened == 1
                if new == fresh and not f:
                    assert opened == 8
                if opened == 16:
                    assert new == 16
                groups.append([wt[h] * j for j in
                               (old == 0, old == 1, new == 0, new == 1, f, g)])
                samples += 1
            tables = [zeta(v, 8) for v in zip(*groups)]
            for q0, u0, q1, u1, f, g in zip(*tables):
                d = q0 - q1
                w = u0 - u1
                assert 0 <= f <= d and 0 <= g <= w
                assert q1 == u1 == 0
                assert g * q0 >= f * u0
                strict += int(g * q0 > f * u0)
                # The trial arc has probability 1/3. All masses are unnormalized.
                q = 2 * q0 + q1
                u = 2 * u0 + u1
                left = (q + u + f + g) * (q + d - f) - (q + u) * (q + d)
                assert left == 3 * (g*q0 - f*u0) + f*(w-g+d-f) >= 0
                instances += 1
    print('Transfer states', samples)
    print('Weighted transfer laws', instances, 'strict covariance', strict)

def networks():
    # Five vertices, terminals 3 and 4, with unrestricted interior orientations.
    edges = [(a, b) for a in range(4) for b in (0, 1, 2, 4) if a != b]
    cuts = [outgoing(edges, u | 8) for u in range(8)]
    wt = weights(edges)
    flow = [min((h & c).bit_count() for c in cuts) for h in range(len(wt))]
    q = zeta([w if k == 0 else 0 for w,k in zip(wt,flow)], len(edges))
    r = zeta([w if k == 1 else 0 for w,k in zip(wt,flow)], len(edges))
    all_mass = zeta(wt, len(edges))
    exact = 0
    for h in range(1, len(wt)):
        m = h.bit_count()
        value = q[h] * (m*q[h]+r[h])**m - all_mass[h] * (m*q[h])**m
        assert value >= 0
        exact += int(value == 0)
    print('Network supports', len(wt)-1, 'equality cases', exact)

def matchings():
    # Enumerate all simple graphs on six vertices. A and B are two disjoint
    # connected pairs. Test the external-neighbor conclusion of the proof.
    edges = list(combinations(range(6),2))
    pairs = []
    triples = []
    for idx,(a,b) in enumerate(edges):
        for j,(c,d) in enumerate(edges):
            if {a,b} & {c,d}:
                continue
            x,y = sorted(set(range(6)) - {a,b,c,d})
            bit = lambda i,j: 1 << edges.index(tuple(sorted((i,j))))
            h = (1<<idx) | (1<<j)
            triples.append(h | bit(x,y))
            pairs.append((h,bit(a,x),bit(a,y),bit(b,x),bit(b,y)))
    triples = set(triples)
    assert len(triples)==15
    graphs = checks = 0
    for mask in range(1<<15):
        if any(h & mask == h for h in triples):
            continue
        graphs += 1
        for pair,ax,ay,bx,by in pairs:
            if mask & pair != pair:
                continue
            if mask & (ax|ay) and mask & (bx|by):
                assert not (mask & (ax|bx) and mask & (ay|by))
                checks += 1
    print('Six-vertex graphs without a three-edge matching',graphs)
    print('Ordered tests with two exit tails',checks)

def bipartite():
    # K(4,4) with terminals 6,7. The interior graph is K(2,4).
    edges = [(i,j) for i in (0,1,6,7) for j in (2,3,4,5)]
    cuts = {sum(1 << j for j,(a,b) in enumerate(edges)
                if ((u >> a) ^ (u >> b)) & 1) for u in range(64,128)}
    law = [0]*5
    for mask,wt in enumerate(weights(edges)):
        k = min((mask & u).bit_count() for u in cuts)
        law[k] += wt
    q,r = law[:2]
    assert sum(law) == prod(w+1 for w in odds(edges))
    assert q * (16*q+r)**16 > sum(law) * (16*q)**16
    print('K(4,4) masses', *law)

def limitation():
    # A fresh internal label can convert a shared bottleneck into a sole success.
    edges = [(1,0),(0,3)]
    caps = [(outgoing(edges,u) & 3).bit_count() for u in range(8)]
    assert classify((1,2),caps,11) == 8
    edges.append((0,1))
    caps = [(outgoing(edges,u) & 7).bit_count() for u in range(8)]
    assert classify((1,),caps,11) == 1
    print('Fresh internal label counterexample verified')

if __name__ == '__main__':
    transfers()
    networks()
    matchings()
    bipartite()
    limitation()
