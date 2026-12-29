"""Verify exact binomial comparison by a rational separator for random terminal arcs."""
from itertools import product
from math import comb


def ranks(cap):
    # Vertices 0,1,2 are internal. Vertex 3 is the sink.
    arcs = [(a, b) for a in range(3) for b in range(4) if a != b]
    cuts = []
    for mask in range(8):
        inside = {j for j in range(3) if mask >> j & 1}
        c = sum(w for w, (a, b) in zip(cap, arcs) if a in inside and b not in inside)
        crossing = sum(1 << j for j in range(6) if j % 3 not in inside)
        cuts.append((c, crossing))
    return [min(c + (x & e).bit_count() for c, e in cuts) for x in range(64)]


def verify(f):
    assert f[0] == 0
    for a, b in product(range(64), repeat=2):
        assert f[a]+f[b] >= f[a & b]+f[a | b]
    for a, j in product(range(64), range(6)):
        assert f[a | 1 << j]-f[a] in (0, 1)


def tails(f, nums, den):
    w = [1]*64
    for a, j in product(range(64), range(6)):
        w[a] *= nums[j] if a >> j & 1 else den-nums[j]
    assert sum(w) == den**6
    return tuple(sum(w[a] for a in range(64) if f[a] >= k) for k in range(8))


def certificate(x, y, total, k, trials=6):
    if not y or x == total:
        return
    # Find p with T_k(p) <= x/total and T_(k+1)(p) >= y/total.
    den = 1 << 48
    lo, hi = 0, den
    while lo+1 < hi:
        a = (lo+hi)//2
        u = sum(comb(trials, j)*a**j*(den-a)**(trials-j) for j in range(k, trials+1))
        if total*u <= x*den**trials:
            lo = a
        else:
            hi = a
    u = sum(comb(trials, j)*lo**j*(den-lo)**(trials-j) for j in range(k, trials+1))
    v = u-comb(trials, k)*lo**k*(den-lo)**(trials-k)
    assert total*u <= x*den**trials and total*v >= y*den**trials



def layered_forests():
    forests = checks = 0
    universe = [(i, j) for i in range(3) for j in range(3, 6)]
    for include in product(range(2), repeat=9):
        edges = [e for e, a in zip(universe, include) if a]
        color = list(range(6))
        for a, b in edges:
            i, j = color[a], color[b]
            if i == j:
                break
            color = [i if v == j else v for v in color]
        else:
            forests += 1
            n = len(edges)
            w = [0]*(n+2)
            for x in range(1 << n):
                mass = 1
                for j in range(n):
                    mass *= (j+1) if x >> j & 1 else (6-j)
                y, best = x, 0
                while y:
                    vertices = [a for j, e in enumerate(edges) if y >> j & 1 for a in e]
                    if len(set(vertices)) == len(vertices):
                        best = max(best, y.bit_count())
                    y = (y-1) & x
                w[best] += mass
            assert sum(w) == 7**n
            for k in range(1, n+1):
                certificate(sum(w[k:]), sum(w[k+1:]), 7**n, k, n)
                checks += 1
    print("Bipartite forests and comparisons", forests, checks)


def two_bundles(f):
    # Positions 0 and 3 form one bundle, positions 1 and 4 the other.
    # The last two ordinary trials occupy positions 2 and 5.
    wt = [0]*8
    for x in range(64):
        a = (x & 1) + (x >> 3 & 1)
        b = (x >> 1 & 1) + (x >> 4 & 1)
        # Clip the first binomial below and the second above.
        a, b = max(1, a), min(1, b)
        z = (x & 36) | 1 | (int(a == 2) << 3) | (b << 1)
        prob = 1
        for j, num in enumerate((2, 5, 1, 2, 5, 6)):
            prob *= num if x >> j & 1 else 7-num
        wt[f[z]] += prob
    assert sum(wt) == 7**6
    for k in range(1, 7):
        certificate(sum(wt[k:]), sum(wt[k+1:]), 7**6, k)


def bin_tail(m, k, p, den=7):
    return sum(comb(m, j)*p**j*(den-p)**(m-j) for j in range(k, m+1))


def mixture():
    # Test the sharp branch bounds before using any particular network.
    # All masses below have denominator 7**n, with multiplier 7 for r.
    counts = [0, 0]
    for n in range(1, 7):
        for k in range(1, n+1):
            for p, q in product(range(1, 7), repeat=2):
                a = bin_tail(n, k, p)
                b = bin_tail(n, k-1, q)
                if b < a:
                    continue
                c = bin_tail(n, k+1, p)
                d = min(a, bin_tail(n, k, q))
                for r in (1, 3, 5):
                    left, right = (7-r)*a+r*b, (7-r)*c+r*d
                    if (k == 1 or q == p) and r == p:
                        # The first tail then matches exactly, so check the other directly.
                        assert left == bin_tail(n+1, k, p) and right <= bin_tail(n+1, k+1, p)
                    else:
                        certificate(left, right, 7**(n+1), k, n+1)
                    counts[int(b < bin_tail(n, k-1, p))] += 1
    assert min(counts) > 0
    print("Branch bounds at or above and below the matching tail", *counts)


def arbitrary_capacities():
    # Arcs v -> i have budgets four. Fixed arcs i -> sink, i -> i+1
    # and source -> v give the two classes of internal-vertex cuts.
    profiles = (((7, 2, 2, 0), (7, 4, 4, 0), (7, 7, 5, 5)),
                ((6, 5, 4, 1), (7, 6, 3, 2), (5, 5, 3, 0)))
    total = 7**12
    checks = 0
    for case in profiles:
        laws = []
        for profile in case:
            assert all(a >= b for a, b in zip(profile, profile[1:]))
            s = [7**4]+[bin_tail(4, k, p) for k, p in enumerate(profile, 1)]+[0]
            laws.append([a-b for a, b in zip(s, s[1:])])
        for dst in product((2, 4), repeat=3):
            for ring in product((0, 2), repeat=3):
                for base in (0, 1):
                    # A fixed extra unit from v to vertex 0 is optional.
                    wt = [0]*15
                    for x in product(range(5), repeat=3):
                        prob = laws[0][x[0]]*laws[1][x[1]]*laws[2][x[2]]
                        if not prob:
                            continue
                        values = []
                        for mask in range(8):
                            cut = 0
                            for i in range(3):
                                if mask >> i & 1:
                                    cut += dst[i]
                                    if not (mask >> ((i+1) % 3) & 1):
                                        cut += ring[i]
                                else:
                                    cut += x[i]+base*(i == 0)
                            values.append(cut)
                        wt[min(values)] += prob
                    assert sum(wt) == total and not sum(wt[:base])
                    for feed in (6, 9, 14):
                        tail = [sum(wt[k:]) if k <= feed else 0 for k in range(15)]
                        for k in range(1, 13+base):
                            certificate(tail[k], tail[k+1], total, k, 12+base)
                            checks += 1
    print("Three-capacity comparisons with a common internal tail", checks)


def main():
    mixture()
    arbitrary_capacities()
    seen = set()
    for cap in product(range(2), repeat=9):
        f = ranks(cap)
        verify(f)
        seen.add(tuple(f))
    checks = 0
    for f in sorted(seen):
        for nums in ((1, 2, 3, 4, 5, 6), (5, 6, 1, 2, 4, 0), (7, 0, 1, 4, 2, 3)):
            s = tails(f, nums, 7)
            for k in range(1, 7):
                certificate(s[k], s[k+1], s[0], k)
                checks += 1
    for f in sorted(seen):
        two_bundles(f)
    print("Clipped bundle comparisons", 6*len(seen))
    layered_forests()
    print("Directed networks", 512)
    print("Distinct rank tables", len(seen))
    print("Exact tail comparisons", checks)


if __name__ == "__main__":
    main()


def match_number(edge_list):
    # A direct maximum over the two choices at the lowest nonisolated vertex.
    from functools import lru_cache
    adj = [0]*10
    available = 0
    for a, b in edge_list:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
        available |= (1 << a) | (1 << b)

    @lru_cache(None)
    def solve(mask):
        if not mask:
            return 0
        j = (mask & -mask).bit_length()-1
        rest = mask ^ (1 << j)
        y = adj[j] & rest
        best = solve(rest)
        while y:
            t = y & -y
            best = max(best, 1+solve(rest ^ t))
            y ^= t
        return best
    return solve(available)


def small_matching_gain():
    from itertools import combinations
    examples = []
    # d = 3, four exposed vertices, including possible competition for
    # the same vertex, and links between forced matching edges.
    forced = [(0, 1), (2, 3), (4, 5)]
    links = [(0, 2), (1, 3), (1, 4), (3, 5)]
    arms = [(0, 6), (1, 7), (2, 6), (3, 8),
            (4, 7), (5, 9), (0, 8), (3, 9)]
    for choose in product((0, 1), repeat=len(links)):
        fixed = forced+[p for p, x in zip(links, choose) if x]
        examples.append((fixed, arms+[p for p, x in zip(links, choose) if not x]))
    # d = 2 with competing paths and examples requiring recursive queries.
    examples.extend([(forced[:2], arms[:4]+[(0, 7), (3, 9), (2, 9)]+links[:2]),
                     ([], list(combinations(range(6), 2))),
                     ([], [(i, 5+j) for i in range(5) for j in range(5)
                           if (i-j) % 5 in (0, 1, 2)])])
    states = checks = 0
    for fixed, sampled in examples:
        m = len(sampled)
        d = match_number(fixed)
        total = 11**m
        hist = [0]*(m+2)
        for mask in range(1 << m):
            graph = list(fixed)
            mass = 1
            for j, e in enumerate(sampled):
                num = 1+(7*j+1) % 10
                if mask >> j & 1:
                    graph.append(e)
                    mass *= num
                else:
                    mass *= 11-num
            gain = match_number(graph)-d
            assert 0 <= gain <= min(m, 5-d)
            if d in (2, 3):
                assert gain <= min(d, mask.bit_count()//2)
            hist[gain] += mass
            states += 1
        assert sum(hist) == total
        for k in range(1, m+1):
            certificate(sum(hist[k:]), sum(hist[k+1:]), total, k, m)
            checks += 1
        if d in (2, 3):
            # (p1+(d+1)*p0)^(d+1) >= (d+1)^(d+1) * p0^d.
            assert (hist[1]+(d+1)*hist[0])**(d+1) >= (d+1)**(d+1)*hist[0]**d*total
    print("Matching gain examples, states, comparisons", len(examples), states, checks)


if __name__ == "__main__":
    small_matching_gain()
