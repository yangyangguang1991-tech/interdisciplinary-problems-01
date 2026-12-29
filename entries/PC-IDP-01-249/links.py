"""Exact checks of direct-link identities for entry 249. Python 3.10+."""

from fractions import Fraction as Q
from itertools import product


def direct(m, a, b, q, v, w):
    h = 1 - q
    p = (1 - h * m) / q
    t = 1 + (v + w + v * w) * p
    x, y = v * (1 - h * a - b) / q, w * (1 - h * b - a) / q
    s = 1 + x + y
    return 1 - (1 - m) / t, (a + x) / s, (b + y) / s


def pars(m, a, b, q):
    h = 1 - q
    z = (m - a - b) / q
    return a - h * z, b - h * z, z


def check(triple, q, v, w):
    h = 1 - q
    m, a, b = triple
    g, k, z = pars(*triple, q)
    assert min(g, k, z, 1 - m) >= 0
    out = direct(*triple, q, v, w)
    assert out == direct(*direct(*triple, q, v, 0), q, 0, w)
    assert out == direct(*direct(*triple, q, 0, w), q, v, 0)
    m1, a1, b1 = out
    g1, k1, z1 = pars(*out, q)
    assert min(g1, k1, z1, 1 - m1) >= 0
    p = (1 - h * m) / q
    T = 1 + (v + w + v * w) * p
    S = 1 + (v + w) * p - v * k - w * g
    L = v * w * p + v * k + w * g
    assert L == T - S
    t = (1 - m) / (q * T)
    G, K, Z = S * g1, S * k1, S * z1
    assert Z == z + t * L
    assert G == (1 + v) * g + (1 + h) * v * z + t * (v * T - h * L)
    assert K == (1 + w) * k + (1 + h) * w * z + t * (w * T - h * L)
    assert G >= min((1 + h) * v, q + v) * Z
    assert K >= min((1 + h) * w, q + w) * Z
    if 0 < v * w <= Q(1, 4):
        H, J = (1 + h) * Z, h * t * L
        assert min(G / v, K / w) >= H - J
        assert G / v + K / w >= 2 * H + h * J
        assert G * K >= v * w * H**2
    four = (h + 2 * (1 + h) * v) * (h + 2 * (1 + h) * w) >= h
    two = 2 * (1 + h) * v * w >= h
    for criterion, coeff in ((four, 4), (two, 2)):
        before = h * (m**2 - (a + b)**2) <= coeff * q * a * b
        after = h * (m1**2 - (a1 + b1)**2) <= coeff * q * a1 * b1
        if criterion or before:
            assert after
        if m == 1 and g == k == 0:
            assert after == criterion
    return out


def physical(n, edges, q):
    """Compute the wired law by vertex identification and the ordinary law separately."""
    z, a, b, m, t = (Q(0),) * 5
    for bits in product((0, 1), repeat=len(edges)):
        weight = Q(1)
        labels = list(range(n))

        def join(i, j):
            x, y = labels[i], labels[j]
            labels[:] = [x if k == y else k for k in labels]

        for bit, (i, j, activity) in zip(bits, edges):
            if bit:
                join(i, j)
                weight *= activity
        if labels[0] != labels[1]:
            mass = weight * q**len(set(labels))
            z += mass
            a += mass * (labels[0] == labels[2])
            b += mass * (labels[1] == labels[2])
        join(0, 1)
        mass = weight * q**len(set(labels))
        t += mass
        m += mass * (labels[0] == labels[2])
    return m / t, a / z, b / z


def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    count = corner = graphs = 0
    for q in (Q(1, 100), Q(1, 5), Q(1, 2), Q(4, 5), Q(99, 100)):
        h = 1 - q
        cut = q / (2 * (1 + h))
        vals = (Q(0), Q(1, 100), cut, Q(1, 2), Q(2), Q(25))
        pairs = set(product(vals, repeat=2))
        for v in vals[1:]:
            pairs.add((v, h / (2 * (1 + h) * v)))
            pairs.add((v, 1 / (4 * v)))
        for i, j, l in product(range(5), repeat=3):
            if i + j + l > 4:
                continue
            g, k, z = Q(i, 4), Q(j, 4), Q(l, 4) / (1 + h)
            triple = g + k + (1 + h) * z, g + h * z, k + h * z
            for v, w in sorted(pairs):
                check(triple, q, v, w)
                count += 1
                corner += int(l == 4)
        base = [(0, 1, Q(2)), (0, 3, Q(3, 2)), (1, 3, Q(1, 3)), (2, 3, Q(2, 5)),
                (0, 2, Q(5, 2)), (1, 2, Q(1, 4))]
        for mask in range(1 << len(base)):
            edges = [edge for i, edge in enumerate(base) if mask >> i & 1]
            triple = physical(4, edges, q)
            for v, w in ((cut, Q(0)), (Q(0), cut), (Q(1, 2), h / (1 + h)), (Q(3), Q(1, 7))):
                out = check(triple, q, v, w)
                assert out == physical(4, edges + [(0, 2, v), (1, 2, w)], q)
                graphs += 1
    print(f"Relaxed updates: {count}")
    print(f"Sharpness checks included: {corner}")
    print(f"Independent four-vertex graph updates: {graphs}")
    print("All exact comparisons passed.")


if __name__ == "__main__":
    main()
