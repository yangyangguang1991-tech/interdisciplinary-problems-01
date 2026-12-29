"""Exact tests for five and seven terms. Run with Python 3.10 or later."""
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd

if not __debug__:
    raise SystemExit("Enable assertions.")


def monic_quotient(p, q):
    assert q[-1] == 1
    rem = list(p)
    out = [0] * (len(p) - len(q) + 1)
    for i in reversed(range(len(out))):
        out[i] = rem[i+len(q)-1]
        for j, x in enumerate(q):
            rem[i+j] -= out[i]*x
    assert not any(rem)
    return tuple(out)


@cache
def phi(n):
    p = (-1,)+(0,)*(n-1)+(1,)
    for k in range(1, n):
        if n % k == 0:
            p = monic_quotient(p, phi(k))
    return p


def powers(n):
    f = phi(n)
    seq = [(1,)+(0,)*(len(f)-2)]
    for _ in range(n):
        u = seq[-1]
        seq.append(tuple(x-u[-1]*y for x, y in zip((0,)+u[:-1], f[:-1])))
    assert seq.pop() == seq[0]
    return seq


def gram(n, word):
    p = powers(n)
    rows = [tuple(x-y for x, y in zip(p[v], p[-v])) for v in word]
    rows = [x for x in rows if any(x)]
    g = [[sum(a*b for a, b in zip(r, s)) for s in rows] for r in rows]
    total = 0
    for perm in permutations(range(len(g))):
        t = 1
        for j, x in enumerate(perm):
            t *= g[j][x]*(-1)**sum(y > x for y in perm[:j])
        total += t
    return total


def isolated(n, dimension):
    p = powers(n)
    half = n//2
    values = [tuple(x+y for x, y in zip(p[v], p[-v])) for v in range(half+1)]
    lookup = {v: i for i, v in enumerate(values)}
    assert len(lookup) == half+1
    roots = {}
    for head in combinations_with_replacement(range(half+1), dimension-1):
        goal = tuple(-x-sum(y) for x, *y in zip(p[0], *(values[t] for t in head)))
        k = lookup.get(goal, -1)
        if k < head[-1]:
            continue
        w = list(head)+[k]
        if dimension == 3 and n//3 in w:
            left = w.copy()
            left.remove(n//3)
            if sum(left) == half or abs(left[0]-left[1]) == half:
                continue
        div = gcd(n, *w)
        order, word = n//div, tuple(t//div for t in w)
        det = gram(order, word)
        assert det > 0
        roots[order, word] = det
    return dict(sorted(roots.items()))


def shift_masks():
    pairs = isolated(60, 2)
    assert set(pairs) == {(5, (1, 2)), (6, (1, 3)), (12, (3, 4))}
    print("Five terms", pairs)
    triples = isolated(420, 3)
    assert triples == {(7, (1, 2, 3)): 36, (10, (1, 3, 5)): 14,
                       (12, (2, 3, 6)): 20, (20, (4, 5, 8)): 56,
                       (30, (1, 11, 12)): 57, (30, (6, 7, 13)): 91}
    print("Seven terms off the lines", triples)


def support(s):
    c = max(s)
    return sorted([c] + [c+sign*x for x in s for sign in [-1, 1]])


def verify_factors(s, factors):
    exps = support(s)
    p = tuple(int(i in exps) for i in range(2*max(s)+1))
    for m in factors:
        p = monic_quotient(p, phi(m))
    assert p == (1,)


def enumerate_cases():
    for s, factors in [((1, 2), [5]), ((1, 3), [5, 6]), ((3, 4), [5, 12])]:
        verify_factors(s, factors)
    cases = {(1, 2, 3): (7,), (1, 2, 4): (6, 7), (1, 3, 5): (7, 10),
             (1, 4, 5): (7, 12), (2, 3, 6): (6, 7, 12), (4, 5, 6): (7, 18),
             (4, 5, 8): (6, 7, 20), (3, 8, 9): (7, 12, 24),
             (6, 9, 10): (6, 7, 12, 30)}
    found = set()
    count = primitive = distinct = 0
    for a, b, c in combinations(range(1, 187), 3):
        count += 1
        if gcd(a, b, c) != 1:
            continue
        primitive += 1
        if len({min(t % 7, -t % 7) for t in (0, a, b, c)}) != 4:
            continue
        distinct += 1
        exps = support((a, b, c))
        den = sum(1 << x for x in exps)
        if sum(pow(2, 379*x, den) for x in exps) % den == 0:
            found.add((a, b, c))
    print("All, primitive, distinct modulo seven", count, primitive, distinct)
    assert (count, primitive, distinct) == (1055240, 882025, 126399)
    assert found == set(cases)
    for s, factors in sorted(cases.items()):
        verify_factors(s, factors)
        print("Coefficients verified", s, factors)
    return found


def interval_gaps(word):
    k = len(word)
    scale = 1 << k
    q = [sum(x for i, x in enumerate(word) if (j >> i) & 1) for j in range(scale)] + [7]
    assert all(a <= b for a, b in zip(q, q[1:]))
    assert scale*(sum(word)-8) % 2 == 0
    holes = sorted(-7*(j+1) + scale*r - scale*(sum(word)-8)//2
                   for j in range(scale) for r in range(q[j], q[j+1]))
    assert len(set(holes)) == 7 and holes == [-x for x in reversed(holes)]
    return tuple(holes[4:])


if __name__ == "__main__":
    shift_masks()
    candidates = enumerate_cases()
    realized = set()
    for word in [(), (1,), (2,), (1, 1), (1, 2), (2, 2), (1, 1, 2)]:
        shape = interval_gaps(word)
        realized.add(shape)
        print("Perturbation", word, "gives", shape)
    assert len(realized) == 7 and realized < candidates
    assert candidates - realized == {(4, 5, 6), (6, 9, 10)}
    print("Excluded by reconstruction", sorted(candidates - realized))
