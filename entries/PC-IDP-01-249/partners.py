"""Exact finite checks for composition at three terminals. Python 3.10+."""

from fractions import Fraction as Q
from itertools import product


def coordinates(m, a, b, q):
    return 1 + q * a / (1 - a - b), 1 + q * b / (1 - a - b), 1 + q * m / (1 - m)


def join(p, r, q):
    x, y, t = [a * b for a, b in zip(p, r)]
    return (t - 1) / (t - 1 + q), (x - 1) / (x + y - 2 + q), (y - 1) / (x + y - 2 + q)


def check(triple, q, K):
    m, a, b = triple
    return (1 - q) * (m**2 - (a + b)**2) <= K * q * a * b


def graph(n, edges, q):
    """Enumerate ordinary edge sets and identify vertices for the wired law."""
    z, a, b, m, t = (Q(0),) * 5
    for bits in product((0, 1), repeat=len(edges)):
        weight = Q(1)
        labels = list(range(n))

        def merge(i, j):
            x, y = labels[i], labels[j]
            labels[:] = [x if k == y else k for k in labels]

        for bit, (i, j, activity) in zip(bits, edges):
            if bit:
                merge(i, j)
                weight *= activity
        if labels[0] != labels[1]:
            mass = weight * q**len(set(labels))
            z += mass
            a += mass * (labels[0] == labels[2])
            b += mass * (labels[1] == labels[2])
        merge(0, 1)
        mass = weight * q**len(set(labels))
        t += mass
        m += mass * (labels[0] == labels[2])
    return m / t, a / z, b / z


def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    graphs = tested = insufficient = violated = 0
    for q in (Q(1, 100), Q(1, 5), Q(1, 2), Q(4, 5), Q(99, 100)):
        h = 1 - q
        L = 1 + h
        modules = []
        for mask in range(16):
            edges = [(0, 3, Q(1, 4)), (1, 3, Q(2)), (2, 3, Q(3, 2)), (0, 2, Q(3, 5))]
            edges = [edge for i, edge in enumerate(edges) if mask >> i & 1]
            modules.append((edges, coordinates(*graph(4, edges, q), q)))
        for (e1, p1), (e2, p2) in product(modules, repeat=2):
            new = e1 + [(i, j if j != 3 else 4, v) for i, j, v in e2]
            assert graph(5, new, q) == join(p1, p2, q)
            graphs += 1
        triples = []
        for i, j, l in product(range(5), repeat=3):
            if i + j + l > 4:
                continue
            g, k, z = Q(i, 5), Q(j, 5), Q(l, 5) / L
            triples.append((g + k + L * z, g + h * z, k + h * z))
        for i, j in product((0, 1, 2), repeat=2):
            z = (1 - Q(1 + i + j, 10**8)) / L
            g, k = Q(i, 10**8), Q(j, 10**8)
            triples.append((g + k + L * z, g + h * z, k + h * z))
        coords = [coordinates(*triple, q) for triple in triples]
        for triple, p in zip(triples, coords):
            A, B, T = p
            assert T >= A + B - 1
            v, w = A - 1, B - 1
            outcomes = [join(p, r, q) for r in coords]
            for K in (Q(2), Q(5, 2), Q(3), Q(7, 2), Q(4), Q(5)):
                corner = K * L**2 * v * w + h * (K - 2) * L * (v + w) >= h * (1 + (3 - K) * h)
                corner_triple = Q(1), (A * L - 1) / ((A + B - 1) * L), (B * L - 1) / ((A + B - 1) * L)
                assert check(corner_triple, q, K) == corner
                if not check(triple, q, K) or not corner:
                    insufficient += 1
                    violated += int(any(not check(r, q, K) for r in outcomes))
                    continue
                for r in outcomes:
                    assert check(r, q, K)
                    tested += 1
    print(f"Independent graph compositions: {graphs}")
    print(f"Guaranteed relaxed comparisons tested: {tested}")
    print(f"Failed joint criteria: {insufficient}")
    print(f"Failures with a finite relaxed witness in the grid: {violated}")
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
