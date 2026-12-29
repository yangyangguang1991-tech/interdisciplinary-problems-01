"""Independent finite checks for Components.md, using Python 3.11 or later."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod


def components(vertices, links):
    labels = {u: u for u in vertices}
    for u, v, _ in links:
        a, b = labels[u], labels[v]
        if a != b:
            labels = {t: b if w == a else w for t, w in labels.items()}
    return [tuple(t for t in vertices if labels[t] == a)
            for a in sorted(set(labels.values()))]


def subsets(links):
    for bits in range(1 << len(links)):
        yield tuple(e for j, e in enumerate(links) if bits >> j & 1)


def contract(vertices, links, a, b):
    vertices = tuple(t for t in vertices if t != b)
    links = tuple((a if u == b else u, a if v == b else v, z) for u, v, z in links)
    return vertices, links


@cache
def recurrence(vertices, links, q):
    """Return R(q), R(1), R'(1) by deletion and contraction."""
    if not links:
        assert len(vertices) == 1
        return F(1), F(1), F(0)
    (a, b, v), rest = links[0], links[1:]
    if a == b:
        return tuple((2+v)*t for t in recurrence(vertices, rest, q))
    r, s, d = recurrence(*contract(vertices, rest, a, b), q)
    if len(components(vertices, rest)) > 1:
        return (q+v)*r, (1+v)*s, (1+v)*d+s
    x, y, w = recurrence(vertices, rest, q)
    return x+(1+v)*r, y+(1+v)*s, w+(1+v)*d


@cache
def local_test(vertices, links, q):
    """Compute the connected weights in two ways, omitting the common gamma."""
    v_sum = b_q = b_one = db = F(0)
    for edges in subsets(links):
        if len(components(vertices, edges)) != 1:
            continue
        v = prod(z for _, _, z in edges)
        v_sum += v
        r, s, d = recurrence(vertices, edges, q)
        coeff = [F(0)] * len(vertices)
        for sub in subsets(edges):
            degree = len(components(vertices, sub))-1
            coeff[degree] += prod(1+z for _, _, z in sub)
        assert r == sum(a*(q-1)**k for k, a in enumerate(coeff))
        assert s == coeff[0] and d == coeff[1]
        b_q += v*r
        b_one += v*s
        db += v*d
    assert b_one == v_sum * prod(1+z for _, _, z in links)
    assert b_one > 0
    ratio, count = b_q/b_one, db/b_one
    assert 1 >= ratio >= q**(len(vertices)-1)
    assert ratio >= 1-(1-q)*count and 0 <= count <= len(vertices)-1
    return ratio, count


def test(vertices, links, q):
    """Summation on the free graph and on a separately contracted graph."""
    h = 1-q
    z = x = y = both = pa = pb = F(0)
    by_component = {}
    for sub in subsets(links):
        parts = components(vertices, sub)
        w = q**len(parts)*prod(v for _, _, v in sub)
        t = next(c for c in parts if 0 in c)
        z += w
        x += w*(1 in t)
        y += w*(2 in t)
        both += w*(1 in t and 2 in t)
        if 1 not in t:
            if 2 in t:
                pa += w
            other = next(c for c in parts if 1 in c)
            if 2 in other:
                pb += w
                by_component[other] = by_component.get(other, 0)+w
    a, b = pa/(z-x), pb/(z-x)
    x, y, p, both = x/z, y/z, pb/z, both/z
    c = both-x*y
    vtx, wire = contract(vertices, links, 0, 1)
    wz = hit = F(0)
    for sub in subsets(wire):
        parts = components(vtx, sub)
        weight = q**len(parts)*prod(v for _, _, v in sub)
        wz += weight
        hit += weight*any(0 in t and 2 in t for t in parts)
    m = hit/wz
    assert p == (1-x)*b
    assert (m-y)*(1-h*x) == p-h*c
    if not p:
        assert c == 0 and m == a
        return None
    total_ratio = power = depth = active = F(0)
    for t, w in by_component.items():
        inner = tuple(e for e in links if e[0] in t and e[1] in t)
        r, l = local_test(t, inner, q)
        weight = w/pb
        total_ratio += weight*r
        power += weight*q**(len(t)-1)
        depth += weight*(len(t)-1)
        active += weight*l
    assert (p-h*c) >= (1-h*min(x, y))*p*total_ratio
    assert total_ratio >= power >= q**(len(vertices)-2)
    assert total_ratio >= 1-h*active >= 1-h*depth
    assert (p-h*c)/((1-h*x)*p) == 1-h*(m-a-b)/(q*b)
    if b > a:
        return None
    for k in (2, 4):
        for upper in (1-total_ratio, 1-power, h*active, h*depth, h*(len(vertices)-2)):
            if 4*upper + (q/h)*upper**2 <= k:
                assert h*(m*m-(a+b)**2) <= k*q*a*b
    return (4*(1-total_ratio)+(q/h)*(1-total_ratio)**2 <= 4,
            4*(1-power)+(q/h)*(1-power)**2 <= 4,
            4*h*active+q*h*active**2 <= 4,
            4*h*depth+q*h*depth**2 <= 4,
            4*h*(len(vertices)-2)+q*h*(len(vertices)-2)**2 <= 4)


def main():
    assert __debug__, "Use Python with assertions enabled"
    count = selected = 0
    hits = [0]*5
    for n in (3, 4, 5):
        vertices = tuple(range(n))
        es = tuple(combinations(vertices, 2))
        if n == 5:
            # Each labelled simple support with one nonuniform activity table.
            choices = product(range(2), repeat=len(es))
            weights = [F(1+(3*u+v) % 5, 1+(u+v) % 3) for u, v in es]
        else:
            choices = product(range(3), repeat=len(es))
            weights = [F(1, 2)]*len(es)
        for cfg in choices:
            links = tuple((*es[i], weights[i] if bit == 1 else F(3))
                          for i, bit in enumerate(cfg) if bit)
            for q in (F(1, 7), F(1, 2), F(5, 6), F(19, 20)):
                curr = test(vertices, links, q)
                count += 1
                if curr is not None:
                    selected += 1
                    hits = [x+y for x, y in zip(hits, curr)]
    print("Free and wired comparisons", count)
    print("Distinct connected component tests", local_test.cache_info().currsize)
    print("Tests with 0 < b <= a", selected)
    for tag, value in zip(("connected ratio", "component power", "bridge mean",
                           "component mean", "vertex bound"), hits):
        print("Sufficient for four by", tag, value)
    print("Exact finite checks only.")


if __name__ == "__main__":
    main()
