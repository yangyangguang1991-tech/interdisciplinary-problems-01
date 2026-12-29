"""Exhaust the fair-bit certificates on five vertices and sample three-terminal activities."""
from itertools import combinations
from fractions import Fraction as F

edges = list(combinations(range(5), 2))
all_masks = range(1 << len(edges))


def components(mask):
    parts = list(range(5))
    for k, (u, v) in enumerate(edges):
        if mask >> k & 1:
            a, b = parts[u], parts[v]
            parts = [a if v == b else v for v in parts]
    return parts


sets = [components(i) for i in all_masks]
rank = [5-len(set(a)) for a in sets]


def subsets(s):
    x = s
    while True:
        yield x
        if x == 0:
            break
        x = (x-1) & s


def test_four():
    # One representative of each orbit of two unordered nonconstant tests.
    strict = 0
    for u, v in ((0, 1), (0, 2), (2, 3)):
        x = [a[0] == a[1] for a in sets]
        y = [a[u] == a[v] for a in sets]
        cross = [a[0] != a[1] and {a[0], a[1]} == {a[u], a[v]} for a in sets]
        for s in all_masks:
            den = 1 << s.bit_count()
            sub = list(subsets(s))
            J = sum(cross[a] for a in sub)
            vals = [int(x[a])*(int(y[a])-int(y[s ^ a])) for a in sub]
            C = sum(vals)
            assert C >= 0
            common = 0
            for j in range(10):
                e = 1 << j
                if s & e:
                    ix = sum(x[a | e]-x[a] for a in sub)
                    iy = sum(y[a | e]-y[a] for a in sub)
                    assert C*den >= 2*ix*iy
                    common += int(ix*iy > 0)
            assert bool(C) == bool(common)
            for a0 in sub:
                # Opposite differences force a missing connection in each color.
                b0 = s ^ a0
                if (x[a0]-x[b0])*(y[a0]-y[b0]) < 0 and rank[s] == 4:
                    excess = rank[a0]+rank[b0]-rank[s]
                    assert 0 <= excess <= min(2, s.bit_count()-rank[s])
            if common:
                strict += 1
                assert J*(1 << 11) >= den
            else:
                by_rank = [0]*9
                for a, v1 in zip(sub, vals):
                    by_rank[rank[a]+rank[s ^ a]] += v1
                assert not any(by_rank)
    print("Four-terminal graph and test choices", 3*len(all_masks))
    print("Strict at independence", strict)


def state(p):
    a, b, c = p[:3]
    return 4 if a == b == c else 3 if a == b else 2 if b == c else 1 if a == c else 0


def test_three():
    count = 0
    unequal = 0
    types = [state(a) for a in sets]
    for q in map(F, ("1/8", "1/2", "7/8", "2047/2048", "4095/4096")):
        h = 1-q
        weights = [q**(5-k) for k in rank]
        for s in all_masks:
            parts = [F(0)]*5
            for a in subsets(s):
                parts[types[a]] += weights[a]
            N, A, B, C, D = parts
            S = N+A+B
            T = S+q*(C+D)
            E = D*N-C*(A+B)
            assert 0 <= h*E <= min(A, B)*T
            z, u, v = E/(S*T), (A+B)/S, min(A, B)/S
            d = 2*min(4, s.bit_count()-rank[s])+1
            assert z <= 4*d*v+u/q
            for alpha in (F(1, 8), F(1, 2), F(2, 3)):
                assert q*z*(1-alpha) <= d*v/alpha+alpha*u
            assert q*q*z*z <= 32*d*d*v*v+8*d*u*v
            if 0 < 2*v < u and h*(16*d*d*v+4*d*u) <= q*(u-2*v):
                assert h*(2*u*z+q*z*z) <= F(4*A*B, S**2)
                unequal += 1
            if h*8*d*d <= 1:
                assert z <= 2*d*d*v
                assert h*(2*u*z+q*z*z) <= F(4*A*B, S**2)
            if h*16*d*d <= 1:
                assert h*(2*u*z+q*z*z) <= F(2*A*B, S**2)
            count += 1
    print("Unequal attachment criterion applied", unequal)
    assert unequal
    print("Unit-activity three-terminal evaluations", count)



def paired_derivative():
    # All six bits on four labeled vertices, inactive bits integrated as well.
    flags = [i for i, (u, v) in enumerate(edges) if v < 4]
    expand = [sum(1 << flags[j] for j in range(6) if a >> j & 1) for a in range(64)]
    checks = 0
    for s in range(64):
        parts = [sets[expand[a & s]] for a in range(64)]
        x = [a[0] == a[1] for a in parts]
        for u, v in ((0, 1), (0, 2), (2, 3)):
            y = [a[u] == a[v] for a in parts]
            # Histogram indexed by the Hamming distance in the two samples.
            h = [0]*7
            rhs = [0]*6
            for i in range(64):
                for j in range(64):
                    if x[i] and y[j]:
                        h[(i ^ j).bit_count()] += 1
            for e in [1 << j for j in range(6)]:
                left = [a for a in range(64) if not a & e and x[a | e] and not x[a]]
                right = [a for a in range(64) if not a & e and y[a | e] and not y[a]]
                for i in left:
                    for j in right:
                        rhs[(i ^ j).bit_count()] += 1
            # Common denominator 4^6. Compare all six Bernstein monomials
            # (1+t)^(5-i) (1-t)^i in the derivative identity.
            assert all((6-i)*h[i] - (i+1)*h[i+1] == rhs[i] for i in range(6))
            checks += 1
    print("Exact correlation derivative identities", checks)


def essential_coordinates():
    # At q=1/2 weights multiplied by 2^5 become 2^rank times activities.
    # Use all external edges whose state is forced by the crossing.
    from math import prod
    tested = corners = mixed = 0
    x = [a[0] == a[1] for a in sets]
    y = [a[2] == a[3] for a in sets]
    p = [not x[k] and {a[0], a[1]} == {a[2], a[3]} for k, a in enumerate(sets)]
    for graph in all_masks:
        forced_in = forced_out = graph
        crossings = [s for s in subsets(graph) if p[s]]
        if not crossings:
            continue
        for s in crossings:
            forced_in &= s
            forced_out &= graph ^ s
        ext = forced_in | forced_out
        if not ext:
            continue
        mixed += int(bool(forced_in and forced_out))
        data = {s: [0]*5 for s in subsets(ext)}
        direct = [0]*5
        def mono(s):
            return prod(j+2 for j in range(10) if s >> j & 1)
        for s in subsets(graph):
            which = (s ^ forced_out) & ext
            weight = 2**rank[s]*mono(s & (graph ^ ext))
            for j, a in enumerate((1, x[s], y[s], x[s] and y[s], p[s])):
                if a:
                    data[which][j] += weight
                    direct[j] += weight*mono(which)
        def stats(row):
            n, a, b, c, d = row
            return n, F(a, n), F(b, n), F(c*n-a*b, n*n), F(d, n)
        tables = {s: stats(row) for s, row in data.items()}
        assert all(v[0] > 0 for v in tables.values())
        assert all(c == p0 == 0 for s, (_, _, _, c, p0) in tables.items() if s != ext)
        zi, _, _, ci, pi = tables[ext]
        assert pi > 0
        n, a, b, cov, cr = stats(direct)
        assert n*cr == mono(ext)*zi*pi
        val = 0
        for s, (zs, xs, ys, _, _) in tables.items():
            correction = 0
            for j in subsets(ext ^ s):
                l, x1, y1, _, _ = tables[s | j]
                m, x2, y2, _, _ = tables[ext ^ j]
                correction += l*m*(x1-x2)*(y1-y2)
            correction /= F(2*zs*zi)
            v = (ci+correction)/pi
            assert max(xs, ys) <= v <= 4-max(xs, ys)
            val += zs*mono(s)*v
            corners += 1
        assert cov*n == val*cr
        tested += 1
    assert mixed and tested and corners
    print("Essential graphs, mixed state prescriptions and corners", tested, mixed, corners)


if __name__ == "__main__":
    essential_coordinates()
    paired_derivative()
    test_four()
    test_three()
