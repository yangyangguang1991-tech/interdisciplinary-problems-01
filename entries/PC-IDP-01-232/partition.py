"""Exhaustive checks for the two rank parameters on graphs with up to five vertices."""
from itertools import combinations
from math import comb


def submasks(x):
    y = x
    while True:
        yield y
        if not y:
            break
        y = (y-1) & x


def table(n):
    edges = list(combinations(range(n), 2))
    size = 1 << len(edges)
    incident = [sum(1 << i for i, e in enumerate(edges) if a in e) for a in range(n)]
    ranks, parts = [], []
    for F in range(size):
        c = list(range(n))
        for i, (a, b) in enumerate(edges):
            if F & (1 << i):
                p, q = c[a], c[b]
                c = [p if j == q else j for j in c]
        ranks.append(n-len(set(c)))
        parts.append(c)
    return edges, incident, ranks, parts


def find_paths(G, terminals, edges, parts):
    a, b, c, d = terminals
    best = None
    for F in submasks(G):
        p = parts[F]
        if p[a] == p[b] or {p[a], p[b]} != {p[c], p[d]}:
            continue
        length = F.bit_count()
        if best is not None and best[0] <= length:
            continue
        side = {v for v in range(len(p)) if p[v] == p[a]}
        cut = sum(1 << i for i, (x, y) in enumerate(edges) if (x in side) != (y in side))
        assert not (cut & F)
        best = length, F, cut & G
    return best


def verify(n):
    edges, incident, rank, part = table(n)
    pairs = [(0, 1, 0, 1)]
    if n >= 3:
        pairs.append((0, 1, 0, 2))
    if n >= 4:
        pairs.append((0, 1, 2, 3))
    count = minor = intervals = crossing = 0
    for G in range(len(rank)):
        high = min(rank[G], G.bit_count()-rank[G])
        both = max(rank[A]+rank[G ^ A]-rank[G] for A in submasks(G))
        for X in submasks(G):
            count += 1
            Y = G ^ X
            R = rank[X]
            J = R+Y.bit_count()-rank[Y]
            M = 2*R+Y.bit_count()-rank[G]
            assert 0 <= J <= M and both <= M
            high = min(high, M)
            e = G
            while e:
                bit = e & -e
                e -= bit
                deletion = 2*rank[X & ~bit]+(Y & ~bit).bit_count()-rank[G ^ bit]
                contraction = 2*(rank[X | bit]-1)+(Y & ~bit).bit_count()-(rank[G]-1)
                assert 0 <= deletion <= M and 0 <= contraction <= M
                minor += 2
            lo, hi = R, 0
            for A in submasks(G):
                gamma = R-rank[A]+(A & Y).bit_count()
                lo, hi = min(lo, gamma), max(hi, gamma)
                intervals += 1
            assert lo == 0 and hi == J
        if rank[G] != n-1:
            continue
        for terminals in pairs:
            if any((G & incident[i]).bit_count() < 3 for i in range(n) if i not in terminals):
                continue
            for bit in [0]+[1 << j for j in range(len(edges)) if G & (1 << j)]:
                available = G ^ bit
                best = find_paths(available, terminals, edges, part)
                if best is None:
                    continue
                _, opened, closed = best
                assert (opened | closed).bit_count() <= 3*high+5
                a, b, c, d = terminals
                for optional in submasks(available & ~(opened | closed)):
                    p = part[opened | optional]
                    assert p[a] != p[b] and {p[a],p[b]} == {p[c],p[d]}
                crossing += 1
    assert count == 3**comb(n, 2)
    assert intervals == 5**comb(n, 2)
    print(n, count, minor, intervals, crossing)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    print("Vertices partitions minor_checks exponent_checks certificates")
    for n in range(2, 6):
        verify(n)
