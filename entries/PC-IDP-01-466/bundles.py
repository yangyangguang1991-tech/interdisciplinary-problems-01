"""Exact cut enumeration for hub and branch conditions. Requires Python 3.11 or later."""
from collections import defaultdict
from itertools import product

S, T = -1, -2
H = range(3)
X = range(3, 6)

def cuts(arcs,n=6):
    # The bits correspond to the possible source sides of a cut.
    sides = [{S} | {i for i in range(n) if m >> i & 1} for m in range(1 << n)]
    return [sum(1 << j for j, A in enumerate(sides)
                if (u in A and v not in A) or (k == 'u' and v in A and u not in A))
            for u,v,k in arcs]

def weights(m, trial):
    for j in range(m):
        if trial == 0:
            yield 1, 1
        elif trial == 1:
            yield 1+(7*j+2)%5, 1+(3*j+1)%7
        else:
            yield 1+j%3, 1+j*j%4

def distribution(arcs, trial,n=6):
    # Empty graph. Every cut has capacity zero.
    law = {((1 << (1 << n))-1, 0):1}
    total = 1
    for mask,(b,a) in zip(cuts(arcs,n), weights(len(arcs),trial), strict=True):
        nxt = defaultdict(int)
        for (zero,one), w in law.items():
            nxt[zero,one] += w*b
            nxt[zero & ~mask,(one & ~mask) | (zero & mask)] += w*a
        law = nxt
        total *= a+b
        assert sum(law.values()) == total
        assert all(not (z & o) for z,o in law)
    return (sum(w for (z,o),w in law.items() if z),
            sum(w for (z,o),w in law.items() if not z and o),
            total)

def by_paths(arcs, trial):
    # An independent check of the cut computation on small networks.
    # Encode each simple path by the physical edges used in either direction.
    paths = set()
    def visit(vertex,seen,mask):
        if vertex == T:
            paths.add(mask)
            return
        for j,(a,b,k) in enumerate(arcs):
            if k == 'u' and b == vertex:
                a,b = b,a
            if a == vertex and b not in seen:
                visit(b, seen | {b}, mask | (1 << j))
    visit(S,{S},0)
    m = len(arcs)
    flow = bytearray(1 << m)
    for x in paths:
        flow[x] |= 1
        for y in paths:
            if not (x & y):
                flow[x | y] |= 2
    w = [1]
    for j,(b,a) in enumerate(weights(m,trial)):
        w = [b*x for x in w] + [a*x for x in w]
        for x in range(1 << m):
            if x >> j & 1:
                flow[x] |= flow[x ^ (1 << j)]
    assert 2 not in flow
    return (sum(x for x,k in zip(w,flow) if k == 0),
            sum(x for x,k in zip(w,flow) if k == 1), sum(w))

def component(neighbors, start, forbidden):
    seen = {start}
    todo = [start]
    while todo:
        v = todo.pop()
        for w in neighbors[v] - forbidden - seen:
            seen.add(w)
            todo.append(w)
    return seen

def branch_edges(neighbors):
    # Follow each incident chain to its next branch vertex.
    edges = set()
    branch = {x for x in neighbors if len(neighbors[x]) >= 3}
    for x in branch:
        for y in neighbors[x]:
            a,b = x,y
            while len(neighbors[b]) == 2:
                a,b = b,next(iter(neighbors[b] - {a}))
            if b in branch and x < b:
                edges.add(frozenset((x,b)))
    return edges

def check_chains():
    from itertools import combinations
    V = set(range(6))
    pairs = list(combinations(sorted(V),2))
    count = hits = 0
    for mask in range(1 << len(pairs)):
        nbr = {u:set() for u in V}
        for j,(u,v) in enumerate(pairs):
            if mask >> j & 1:
                nbr[u].add(v)
                nbr[v].add(u)
        heavy = {u for u in V if len(nbr[u]) >= 3}
        # Search for disjoint connected sets, each with two branch vertices.
        # Four endpoints on six vertices leave at most two other vertices.
        both = False
        if len(heavy) >= 4:
            for size in (2,3):
                for group in combinations(sorted(V),size):
                    A = set(group)
                    if min(len(A & heavy),len(heavy - A)) < 2:
                        continue
                    if component(nbr,group[0],V-A) == A and any(
                            len(component(nbr,x,A) & heavy) >= 2
                            for x in heavy-A):
                        both = True
                        break
                if both:
                    break
        edges = branch_edges(nbr)
        assert both == any(e.isdisjoint(f) for e in edges for f in edges)
        hits += int(both)
        # Walk backwards through every oriented low-degree segment.
        # Removing its far end and the inactive exit head must cut it off.
        for x in V:
            if len(nbr[x]) != 2:
                continue
            for b in nbr[x]:
                rest = {x}
                v = next(iter(nbr[x] - {b}))
                while v not in rest and v != b:
                    assert component(nbr,x,{v,b}) == rest
                    count += 1
                    if len(nbr[v]) != 2:
                        break
                    following = nbr[v] - rest
                    rest.add(v)
                    if not following:
                        break
                    v = next(iter(following))
    print('six-vertex graphs',1 << len(pairs),'disjoint branch paths',hits,
          'chain tests',count)

def triangle_examples():
    # A pair of triangles, then three triangles with a central vertex.
    pair = [(a,b,'u') for a,b in ((0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3))]
    pair += [(S,1,'d'),(S,4,'d'),(2,T,'d'),(5,T,'d'),(0,3,'d'),(3,0,'d')]
    star = []
    for a in (0,3,6):
        star += [(a,a+1,'u'),(a+1,a+2,'u'),(a+2,a,'u'),(9,a,'u')]
    star += [(S,1,'d'),(S,4,'d'),(2,T,'d'),(8,T,'d')]
    for name,arcs in [('pair',pair),('star',star)]:
        n = 1+max(max(u,v) for u,v,k in arcs)
        nbr = {i:set() for i in range(n)}
        for u,v,k in arcs:
            if min(u,v) >= 0:
                nbr[u].add(v)
                nbr[v].add(u)
        edges = branch_edges(nbr)
        assert not any(e.isdisjoint(f) for e in edges for f in edges)
        assert len(edges) == (1 if n == 6 else 3)
        m = len(arcs)
        for trial in range(3):
            z,r,total = distribution(arcs,trial,n)
            assert (z,r,total) == by_paths(arcs,trial)
            assert 0 < z < z+r < total
            assert z*(m*z+r)**m > total*(m*z)**m
            print(name,m,trial,z,r,total,'strict')
    print('additional cut and path comparisons',6)

def main():
    if not __debug__:
        raise SystemExit('Enable assertions.')
    interior = [(a,b,'u') for a,b in product(H,X)]
    terms = [(S,h,'d') for h in H]+[(x,T,'d') for x in X]
    repeat = [(i,i+3,'d') for i in H]
    reverse = [(i+3,i,'d') for i in H]
    models = [
        ('simple',interior+terms),
        ('two repeated tails',interior+repeat[:2]+terms),
        ('three repeated tails',interior+repeat+terms),
        ('both directions',interior+repeat+reverse+terms),
        ('mixed terminals',interior+repeat*2+reverse+terms+[(S,4,'u'),(1,T,'d')]),
        ('parallel throughout',3*interior+2*terms),
        ('unequal bundles',interior+repeat[:1]*3+repeat[:2]*4+repeat*2+reverse*3+terms*2+[(S,T,'d')])
    ]
    for label,arcs in models:
        m = len(arcs)
        assert all(u < 3 or v < 3 for u,v,k in arcs)
        print(label, 'edges',m)
        for trial in range(3):
            z,r,total = distribution(arcs,trial)
            if m <= 18:
                assert (z,r,total) == by_paths(arcs,trial)
            assert 0 < z < z+r < total
            gap = z*(m*z+r)**m-total*(m*z)**m
            assert gap > 0
            print(trial,z,r,total,'strict')
    print('models',len(models),'exact tests',len(models)*3)
    print('path comparisons',sum(3 for name,arcs in models if len(arcs)<=18))
    check_chains()
    triangle_examples()

if __name__ == '__main__':
    main()
