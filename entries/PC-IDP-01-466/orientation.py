"""Exact finite checks for the orientation proof. Use Python 3.11+ without -O."""
from collections import Counter
from itertools import combinations, product
from math import prod

DEN = 7


def alter(d, i, n):
    return d[:i] + (d[i]+n,) + d[i+1:]


def move(d, i, j, n=1):
    return alter(alter(d, i, n), j, -n)


def all_sides(n):
    # Source 0 and sink 1 throughout.
    return [{0} | {u+2 for u in range(n-2) if bits >> u & 1}
            for bits in range(1 << (n-2))]


def tails(mass, m):
    return [sum(c for k, c in mass.items() if k >= j) for j in range(m+2)]


def verify_orientation(n, edges):
    # Each triple (u,v,p) gives head v with probability p/7.
    basis = {(0,)*n}
    for u, v, _ in edges:
        basis = {alter(d, w, 1) for d in basis for w in (u,v)}
    exchanges = 0
    for a, b in product(basis, repeat=2):
        for i in range(n):
            if a[i] > b[i]:
                assert any(a[j] < b[j] and move(a,j,i) in basis and
                           move(b,i,j) in basis for j in range(n))
                exchanges += 1
    sides = all_sides(n)
    m = len(edges)
    mass = Counter()
    for bits in product(range(2),repeat=m):
        arcs = [(u,v) if bit else (v,u) for bit,(u,v,p) in zip(bits,edges)]
        weight = prod(p if bit else DEN-p for bit,(_,_,p) in zip(bits,edges))
        indegree = Counter(v for u,v in arcs)
        d = tuple(indegree[i] for i in range(n))
        value = min(sum(u in side and v not in side for u,v in arcs)
                    for side in sides)
        for k in range(m+2):
            assert (move(d,0,1,k) in basis) == (value >= k)
        mass[value] += weight

    # Differentiate the factorial-normalized polynomial, storing normalized
    # coefficients. The initial terms have one copy per vector, not per orientation.
    M = max(2,m+1)
    poly = Counter({alter(d,1,M):1 for d in basis})
    for u,v,p in edges:
        nxt = Counter()
        for x,w in poly.items():
            if x[u]: nxt[alter(x,u,-1)] += (DEN-p)*w
            if x[v]: nxt[alter(x,v,-1)] += p*w
        poly = nxt
    S = tails(mass,m)
    assert S[0] == DEN**m
    assert S == [poly[(k,M-k)+(0,)*(n-2)] for k in range(m+2)]
    assert all(b*b >= a*c for a,b,c in zip(S,S[1:],S[2:]))
    return exchanges, 2**m


def bond_totals(n, edges):
    # Triples with last indicator U or D appended. Compare all original cuts
    # with gadget cuts. Only the added vertices for random arcs are private.
    sides = all_sides(n)
    mass = Counter()
    for bits in product(range(2),repeat=len(edges)):
        w = prod(p if bit else DEN-p for bit,(_,_,p,_) in zip(bits,edges))
        k = min(sum(bit and ((u in x and v not in x) or
                              (kind == 'U' and v in x and u not in x))
                    for bit,(u,v,p,kind) in zip(bits,edges)) for x in sides)
        mass[k] += w
    arcs = [(u,v,p) for u,v,p,_ in edges] + [(v,u,p) for u,v,p,d in edges if d=='U']
    gm = Counter()
    m = len(arcs)
    gs = all_sides(n+2*m)
    fixed = [(u,n+2*i) for i,(u,v,p) in enumerate(arcs)]
    fixed += [(n+2*i+1,v) for i,(u,v,p) in enumerate(arcs)]
    for bits in product(range(2),repeat=m):
        w = prod(p if bit else DEN-p for bit,(_,_,p) in zip(bits,arcs))
        free = [(n+2*i+1-bit,n+2*i+bit) for i,bit in enumerate(bits)]
        k = min(sum(u in x and v not in x for u,v in fixed+free) for x in gs)
        gm[k] += w
    assert [j*DEN**(m-len(edges)) for j in tails(mass,m)] == tails(gm,m)
    return len(gs)*2**m


def main():
    simple = list(combinations(range(4),2))
    total = count = 0
    for active in product(range(2),repeat=6):
        graph = [(u,v,i+1) for i,((u,v),b) in enumerate(zip(simple,active)) if b]
        a,b = verify_orientation(4,graph)
        total += a
        count += b
    print("Simple graphs 64, orientations",count,"exchange demands",total)
    more = [(0,1,0),(0,1,7),(0,1,3),(1,2,1),(2,0,2),(0,2,4),(2,1,6)]
    a,b = verify_orientation(3,more)
    print("Multigraph orientations",b,"exchange demands",a)
    graphs = [
        (3,[(0,2,2,'U'),(2,1,6,'U')]),
        (3,[(0,1,4,'D'),(0,2,3,'U'),(2,1,5,'D')]),
        (3,[(0,1,7,'D'),(0,1,0,'D'),(1,0,1,'U')]),
        (4,[(0,2,3,'D'),(2,3,5,'U'),(3,1,1,'D')]),
        (3,[(0,1,1,'D'),(0,1,3,'U'),(0,1,6,'U')]),
    ]
    print("Gadget networks",len(graphs),"cut evaluations",
          sum(bond_totals(n,e) for n,e in graphs))
    print("Finite tests only. The proof treats unrestricted finite networks.")


if __name__ == "__main__":
    main()
