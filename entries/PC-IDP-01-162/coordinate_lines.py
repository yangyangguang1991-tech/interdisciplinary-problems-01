"""Finite verifications for the six-crossing theorem in PC-IDP-01-162.

Copyright (c) Yang-Guang Yang
SPDX-License-Identifier: MIT
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product


def rank(rows):
    matrix = [list(map(Q, row)) for row in rows]
    k = 0
    for col in range(len(matrix[0])):
        p = next((i for i in range(k, len(matrix)) if matrix[i][col]), None)
        if p is None:
            continue
        matrix[p], matrix[k] = matrix[k], matrix[p]
        for j in range(k+1, len(matrix)):
            q = matrix[j][col]/matrix[k][col]
            matrix[j] = [a-q*b for a, b in zip(matrix[j], matrix[k])]
        k += 1
    return k


def row(i, r):
    return [int(k == i)-int(k == r+3) for k in range(6)]


def patterns():
    # Coordinates are (row, group). For two active lines the cost is at most
    # five. Each cell on an active line contributes half its crossing degree.
    points = set(product(range(3), repeat=2))
    cases = set()
    for a, b in [(0, 1), (1, 0), (1, 1), (1, 2)]:
        lines = [sorted((i, r) for i, r in points if (a*i+b*r) % 3 == c)
                 for c in range(3)]
        options = []
        for line in lines:
            choices = [(0, frozenset())]
            for degree in product(range(3), repeat=3):
                cost = sum(degree)
                if cost and cost <= 5 and 2*max(degree) <= cost:
                    choices.append((cost, frozenset(t for t, v in zip(line, degree) if v)))
            options.append(choices)
        for triple in product(*options):
            cost = sum(t for t, unused in triple)
            if cost > 5:
                continue
            active = sum(t > 0 for t, unused in triple)
            missing = frozenset().union(*(s for unused, s in triple))
            cases.add((active, cost, missing))

    answers = Counter()
    for active, cost, missing in cases:
        mat = [[1, 1, 1, -1, -1, -1]]+[row(*p) for p in sorted(points-missing)]
        n = rank(mat)
        if n == 5:
            answers['constant'] += 1
            continue
        assert active == 2
        implied = {p for p in missing if rank(mat+[row(*p)]) == n}
        if implied:
            answers['replaceable'] += 1
            continue
        assert cost == 4 and len(missing) == 4
        assert any(missing == {(i, r) for i, r in points if (i == u) != (r == v)}
                   for u, v in points)
        answers['two classes'] += 1
    assert answers['two classes'] == 9
    for k in sorted(answers):
        print('Line supports by cost and activity, '+k, answers[k])


def side_cases():
    # Normalize nonzero D to one. For a diagonal to have magnitude one
    # z/D must equal 2 or -2, since z cannot be zero.
    for z in (-2, 2):
        points = [0, z, 1, z+1]
        other = set()
        for i, j, k, l in permutations(range(4)):
            if points[i]-points[j] == 1:
                other.add(points[k]-points[l])
        assert other == {-3, -1, 1, 3}
        # The center constraint and equal valuations give z0 = -z.
        assert 1-2*z not in {Q(1+d, 2) for d in other}
    print('Exceptional side ratios', 2)
    # Rational root test for eta^2 - eta plus or minus one.
    for c in [-1, 1]:
        assert all(t*t-t+c for t in (-1, 1))
    print('Monic quadratic exclusions', 2)


def signed_endpoint_table():
    # Twice the centered coordinates, in units of z.
    t = (-3, -1, 1, 3)
    counted = 0
    for pair in combinations(range(4), 2):
        if sum(t[i] for i in pair):
            continue
        s = tuple(1 if i in pair else -1 for i in range(4))
        x = tuple(a+b for a, b in zip(s, t))
        assert sorted(x) != sorted(-v for v in x)
        odd = [v for v, n in Counter(x).items() if n % 2]
        assert len(odd) == 2
        shift = -Q(sum(odd), 2)
        assert abs(shift) == 2
        inv = [a+b for a, b in zip(s, x)]
        same = [(i,j) for i,j in combinations(range(4),2) if inv[i] == inv[j]]
        assert len(same) == 1
        assert s[same[0][0]] != s[same[0][1]]
        free_sum = sum(v for k, v in enumerate(inv) if k not in same[0])
        assert free_sum == -shift
        counted += 1
    assert counted == 2
    print('Signed assignments with equal means', counted)


def affine():
    # After a0 = b0 = 0 the equality is linear in u, v. Check on a basis.
    for u,v in ((1,0),(0,1)):
        b1, b2 = v-u, u-v
        e, f = b1-u, u+b2
        assert e == -f
        assert (b1-Q(e,2))-(2*u+b2-Q(f,2)) == e
    print('Affine basis vectors', 2)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without optimization.')
    patterns()
    side_cases()
    signed_endpoint_table()
    affine()
