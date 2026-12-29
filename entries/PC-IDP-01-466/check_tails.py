"""Integer checks for the first binomial tail comparison. Run with assertions."""
from itertools import combinations, product
from math import prod


def check(total, zero, single, shared, m):
    # 1/q <= prod_i (1+u_i/q) (1+v/(m q))**m.
    if zero == 0:
        return
    assert m or not shared
    assert zero + sum(single) + shared <= total
    assert total * zero**(len(single)+m-1) * m**m <= (
        prod(zero+a for a in single) * (m*zero+shared)**m)


def paths(vertices, arcs, starts):
    answers = set()
    def visit(v, used):
        if v == vertices-1:
            answers.add(used)
        for u, w, bit in arcs:
            if v == u:
                visit(w, used | bit)
    for v in starts:
        visit(v, 0)
    return answers


def networks():
    count = 0
    for assignments in product(range(3), repeat=6):
        arcs, weights = [], []
        for k, ((u, v), a) in enumerate(zip(combinations(range(4), 2), assignments)):
            if a:
                arcs.append((u, v, (1 << len(weights)) if a == 2 else 0))
                if a == 2:
                    weights.append((1 + k % 4, 1 + (k+2) % 5))
        m = len(weights)
        for labels in [((0,), (0,)), ((0,), (1,)), ((0, 2), (1,), (0, 1)), ((0,), (1,), (2,))]:
            words = [paths(4, arcs, z) for z in labels]
            zero = total = shared = 0
            single = [0]*len(labels)
            for state in range(1 << m):
                mass = prod(pair[(state >> i) & 1] for i, pair in enumerate(weights))
                total += mass
                possible = [[w for w in row if w & state == w] for row in words]
                hits = [i for i, row in enumerate(possible) if row]
                if not hits:
                    zero += mass
                elif len(hits) == 1:
                    single[hits[0]] += mass
                elif not any(a & b == 0 for i, j in combinations(hits, 2)
                             for a in possible[i] for b in possible[j]):
                    shared += mass
            check(total, zero, single, shared, m)
            count += 1
    return count


def choices(rows, cols):
    total = zero = one = 0
    active, double = set(), set()
    for state in product(*rows, *cols):
        mass = prod(w for mask, w in state)
        if not mass:
            continue
        total += mass
        edges = [(i, j) for i, (a, _) in enumerate(state[:len(rows)])
                 for j, (b, _) in enumerate(state[len(rows):])
                 if a >> j & 1 and b >> i & 1]
        if not edges:
            zero += mass
            continue
        active.update(i for i, j in edges)
        double.update(j for (i, j), (k, l) in combinations(edges, 2) if j == l)
        if not any(i != k and j != l for (i, j), (k, l) in combinations(edges, 2)):
            one += mass
    n = len(active)+len(double)
    if n:
        check(total, zero, [], one, n)
    else:
        assert total == zero


def matching():
    count = 0
    for mask in range(512):
        for weights in [(1, 2, 3, 4, 5, 6), (0, 1, 7, 7, 3, 1), (4, 4, 4, 4, 4, 4)]:
            rows = [[(0, 7-w), ((mask >> (3*i)) & 7, w)] for i, w in enumerate(weights[:3])]
            cols = [[(0, 7-w), (7, w)] for w in weights[3:]]
            choices(rows, cols)
            count += 1
    print("Vertex activation laws:", count)
    count = 0
    for k in range(20):
        laws = [[((a+k+i) % 8, 1 + (a*k+i) % 5) for a in (0, 1, 3, 5)] for i in range(6)]
        choices(laws[:3], laws[3:])
        count += 1
    print("Two-sided selection laws:", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    print("Acyclic network and label systems:", networks())
    matching()
