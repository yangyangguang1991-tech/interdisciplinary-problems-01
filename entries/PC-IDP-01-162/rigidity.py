"""Lift the terminal word table modulo 81 and check the exact integer array.
Python 3.11+, standard library only. No imported search data.
"""
from collections import Counter
from itertools import product

I = range(3)
K = range(4)
NAMES = "LUVF"
OFFSETS = (-3, 0, -9, -6)
# A point is a pair of indices in these 24 coordinate slots.
BASE = tuple(i + a for i in I for a in OFFSETS) * 2
TABLE = ("VULF", "UVFL", "*", "FLUV", "*", "UVFL", "*", "FLUV", "LFVU")


def point_sum(p):
    return BASE[p[0]] + BASE[p[1]]


def array(choices):
    it = iter(choices)
    words = [next(it) if w == "*" else w for w in TABLE]
    return tuple(tuple(
        tuple((4*i + k, 12 + 4*j + NAMES.index(words[3*i+j][k])) for k in K)
        for j in I) for i in I)


def partitions(cells):
    """Use the first remaining point to avoid counting orders of the blocks."""
    if not any(cells):
        yield ()
        return
    i = next(i for i in I if cells[i])
    x = cells[i][0]
    def allowed(y):
        return (point_sum(x) - point_sum(y)) % 27 == 0
    blocks = [(x, y) for y in cells[i][1:] if allowed(y)]
    blocks += [(x, y, z) for y in cells[(i+1) % 3] for z in cells[(i+2) % 3]
               if allowed(y) and allowed(z)]
    for block in blocks:
        rest = tuple(tuple(p for p in cell if p not in block) for cell in cells)
        for tail in partitions(rest):
            yield (block,) + tail


def matchings(grid, axis):
    # For axis=1 transpose the grid and order each cell by its second slot.
    lines = [[sorted(grid[j][i] if axis else grid[i][j], key=lambda p: p[axis])
              for j in I] for i in I]

    def choices(i, slope):
        for out in product((1, 2), repeat=3):
            edges = []
            for j in I:
                n = (j + 1) % 3
                edges.append((lines[i][j][0], lines[i][n][3-out[n]]))
                edges.append((lines[i][j][out[j]], lines[i][n][3]))
            if all((BASE[y[axis]] - BASE[x[axis]]
                    - slope*(BASE[y[1-axis]] - BASE[x[1-axis]])) % 27 == 0
                   for x, y in edges):
                yield tuple(edges)
    for m in (3, 12, 21):
        for lineset in product(*(choices(i, m) for i in I)):
            yield m, sum(lineset, ())


def system(slopes, edges, blocks):
    # Slots 0..23, two slope digits 24 and 25, right side 26.
    matrix = []
    for a, elist in enumerate(edges):
        assert len(elist) == 18 and len(set(sum(elist, ()))) == 36
        for x, y in elist:
            delta = BASE[y[1-a]] - BASE[x[1-a]]
            residual = BASE[y[a]] - BASE[x[a]] - slopes[a]*delta
            assert residual % 27 == 0
            eq = [0]*27
            eq[x[a]] -= 1
            eq[y[a]] += 1
            eq[24+a] = -delta
            eq[26] = -residual//27
            matrix.append(eq)
    assert len(sum(blocks, ())) == len(set(sum(blocks, ()))) == 36
    for block in blocks:
        x = block[0]
        for y in block[1:]:
            eq = [0]*27
            for k in x:
                eq[k] -= 1
            for k in y:
                eq[k] += 1
            residual = point_sum(y) - point_sum(x)
            assert residual % 27 == 0
            eq[26] = -residual//27
            matrix.append(eq)
    for j in (1, 13, 5):
        eq = [0]*27
        eq[j] = 1
        matrix.append(eq)
    return matrix


def rank(matrix, width):
    a = [[v % 3 for v in row[:width]] for row in matrix]
    r = 0
    for j in range(width):
        k = next((i for i in range(r, len(a)) if a[i][j]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        pivot = [(v*a[r][j]) % 3 for v in a[r]]
        for i in range(r+1, len(a)):
            a[i] = [(v - a[i][j]*w) % 3 for v, w in zip(a[i], pivot)]
        r += 1
    return r


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("choices  partitions  rows  columns  rank pairs and counts")
    totals = Counter()
    for word_bits in product((0, 1), repeat=3):
        grid = array(tuple(("LUVF", "LVUF")[k] for k in word_bits))
        p = [tuple(partitions(tuple(grid[i][(g-i) % 3] for i in I))) for g in I]
        row = tuple(matchings(grid, 0))
        col = tuple(matchings(grid, 1))
        counts = Counter()
        for (r, R), (s, S), blocks in product(row, col, product(*p)):
            mat = system((r, s), (R, S), sum(blocks, ()))
            z = rank(mat, 26), rank(mat, 27)
            counts[z] += 1
            if z[0] == z[1]:
                assert word_bits == (0, 0, 0) and r == s == 3
                assert z == (26, 26)
                # The integer residuals must vanish exactly.
                assert all(eq[26] == 0 for eq in mat)
                for a, elist in enumerate((R, S)):
                    gaps = {abs(BASE[y[a]] - BASE[x[a]]) for x, y in elist}
                    assert 3 in gaps and 6 in gaps
        print("".join(map(str, word_bits)), tuple(map(len, p)), len(row), len(col),
              sorted(counts.items()))
        totals.update(counts)
    assert sum(totals.values()) == 864
    assert sum(v for (x, y), v in totals.items() if x == y) == 144
    print("Total", sorted(totals.items()))


if __name__ == "__main__":
    main()
