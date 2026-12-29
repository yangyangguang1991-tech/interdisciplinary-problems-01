"""Exact checks for the sign-indexed family in Incidence.md.

A mask lists the three positions of each of three lines in turn.
The first color uses row then column.  The second uses column then row.
A one bit indicates reversal of the other sign.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product


def flip(mask, line, place):
    return (mask >> (3 * line + place)) & 1


def selected(mask):
    return tuple(next((k for k in range(3) if not flip(mask, j, k)), None)
                 for j in range(3))


def twice_matrix(choices):
    return [[int(k == i or k == (i + 1) % 3) for k in range(3)]
            for i in choices]


@lru_cache(maxsize=None)
def preservation_check(first, second):
    r, s = map(twice_matrix, (first, second))
    rs = [[sum(r[i][k] * s[k][j] for k in range(3))
           for j in range(3)] for i in range(3)]
    # The polynomial det(4I-u(2R)(2S)) has integral coefficients.
    # Test the residue class u = 0 mod 3 by evaluating at u = 3.
    m = [[4 * int(i == j) - 3 * rs[i][j] for j in range(3)]
         for i in range(3)]
    (a, b, c), (d, e, f), (g, h, k) = m
    determinant = a * (e * k - f * h) - b * (d * k - f * g) + c * (d * h - e * g)
    assert determinant % 3 == 1


def rank(rows):
    m = [list(map(Fraction, line)) for line in rows]
    r = 0
    for i in range(len(m[0])):
        p = next((k for k in range(r, len(m)) if m[k][i]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        m[r] = [x / m[r][i] for x in m[r]]
        for k in range(r + 1, len(m)):
            if m[k][i]:
                m[k] = [x - m[k][i] * y for x, y in zip(m[k], m[r])]
        r += 1
    return r


def single_board(mask):
    # C is constant.  The seven variables are c0,c1,c2,C/mu,D0,D1,D2,
    # with Dj = Aj/mu - a.  A constant D is forbidden.
    rows = []
    for j, i in product(range(3), repeat=2):
        row = [0] * 7
        row[(i + 1) % 3] = 1
        if flip(mask, j, i):
            row[i] = -1
            row[4 + j] = -2
        else:
            row[i] = 1
            row[3] = -2
        rows.append(row)

    def constant(first):
        test = []
        for p in (first, first + 1):
            row = [0] * 7
            row[p], row[p + 1] = 1, -1
            test.append(row)
        return rank(rows + test) == base

    base = rank(rows)
    fixed_c, fixed_d = constant(0), constant(4)
    assert fixed_c or fixed_d
    return fixed_c, fixed_d


def main():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    masks = range(1 << 9)
    choices = [selected(m) for m in masks]
    checks = [single_board(m) for m in masks]
    both, by_rank, impossible = 0, 0, 0
    for first, second in product(masks, repeat=2):
        if None not in choices[first] and None not in choices[second]:
            preservation_check(choices[first], choices[second])
            both += 1
        else:
            # If a line of the first color reverses completely, C is
            # constant and the rank test uses the second board.
            # In the other case, exchange the coordinates and colors.
            fixed_c, fixed_d = checks[second if None in choices[first] else first]
            if fixed_d:
                impossible += 1
            else:
                assert fixed_c
                # With c and C constant, two preservations force
                # lambda*c = C = mu*c.  An all-reversal board is
                # impossible by nonconstancy of b and A.
                if first == 511 or second == 511:
                    impossible += 1
                else:
                    by_rank += 1
    assert both == 7**6
    assert both + by_rank + impossible == 2**18
    print("Single-board rank tests:", len(checks))
    print("Distinct pairs of averaging matrices:", preservation_check.cache_info().currsize)
    print("Zero contrasts by reduction modulo three:", both)
    print("Zero contrasts by rank and distinct slopes:", by_rank)
    print("Contradiction with varying marginal contrasts:", impossible)
    print("Total pairs of boards:", both + by_rank + impossible)


if __name__ == "__main__":
    main()

