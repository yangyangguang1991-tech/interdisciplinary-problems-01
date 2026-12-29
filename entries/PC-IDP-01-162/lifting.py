"""Lift the 60 profiles in Profiles.md, using no input files beyond profiles.py."""

from functools import lru_cache
from itertools import permutations, product

from profiles import BASE, THREE, profiles, signature


@lru_cache(maxsize=None)
def paired_cell(row, col, d, c, col_data, mark):
    """Recover the multiset of paired digits from the printed profile format."""
    y = tuple(d * k for k in BASE[row])
    z = tuple(c * k for k in BASE[col])
    possible = set()
    for p in permutations(range(4)):
        if signature(col, tuple(y[k] for k in p)) != col_data:
            continue
        pairs = tuple(sorted((y[k], z[j]) for j, k in enumerate(p)))
        odd = set()
        for x, t in pairs:
            odd.symmetric_difference_update({(x + t) % 3})
        omitted = -1 if not odd else next(iter(set(THREE) - odd))
        if omitted == mark:
            possible.add(pairs)
    assert len(possible) == 1
    return possible.pop()


def paired_grid(rows, cols, d, c, u, marks, data):
    def cell(i, j):
        z = marks[(i + j) % 3]
        if z != -1:
            z = (z - int(i + j >= 3) - u * j) % 3
        return paired_cell(rows[i], cols[j], d, c, data[i][j], z)
    return tuple(tuple(cell(i, j) for j in THREE) for i in THREE)


def transpose(grid):
    return tuple(tuple(tuple(sorted((z, y) for y, z in grid[i][j]))
                       for i in THREE) for j in THREE)


@lru_cache(maxsize=None)
def line_states(d, kind, cells):
    """All row records before the common slope digit and translations."""
    y = tuple(d * x for x in BASE[kind])

    def orders(cell):
        return sorted({z for z in permutations(t for _, t in cell)
                       if tuple(sorted(zip(y, z))) == cell})

    result = set()
    for z in product(*(orders(cell) for cell in cells)):
        for bits in product(range(2), repeat=3):
            equations = []
            for j in THREE:
                n = (j + 1) % 3
                if kind == "S":
                    pairs = ((0, 2 - bits[n]), (1 + bits[j], 3))
                else:
                    pairs = ((0, 2 + bits[j]), (1, 3 - bits[j]))
                for p, q in pairs:
                    r = d * (n - j) - y[q] + y[p]
                    assert r % 3 == 0
                    step = (d * (z[n][q] - z[j][p]) + r // 3) % 3
                    equations.append((p, q, step))
            for digits in product(THREE, repeat=3):
                w = (0,) + digits
                if all((w[q] - w[p]) % 3 == v for p, q, v in equations):
                    values = tuple(3 * a + 9 * b for a, b in zip(y, w))
                    result.add(tuple(tuple(sorted(zip(y, t, values))) for t in z))
    return tuple(sorted(result))


@lru_cache(maxsize=None)
def vectors(d, kind, c, cols, cells, i, h):
    # Group the line records by the data for the transverse contrasts.
    result = {}
    for label in line_states(d, kind, cells):
        values = [[s + 9 * h * y for y, _, s in pos] for pos in label]
        mean = (sum(values[0]) * 7 + i) % 27  # inverse of four modulo 27
        parts = []
        for col, pos, value in zip(cols, label, values):
            if col == "M":
                a = (-c * sum(z * s for (_, z, _), s in zip(pos, value)) * 7) % 27
                parts.append((a,))
            else:
                outer = tuple((i + s - mean) % 27 for tag in (-c, c)
                              for (_, z, _), s in zip(pos, value) if z == tag)
                assert len(outer) == 2
                parts.append(outer)
        result.setdefault((mean, tuple(parts)), []).append(label)
    return result


def side_grids(d, rows, c, cols, cells):
    for h in THREE:
        line = [vectors(d, rows[i], c, cols, cells[i], i, h) for i in THREE]
        for choice in product(*line):
            parts = tuple(record[1] for record in choice)
            means = tuple(record[0] for record in choice)
            valid = True
            for j, col in enumerate(cols):
                if col == "S":
                    tests = {(parts[i][j][0] + parts[(i + 1) % 3][j][1]
                              + 3 * means[(i + 2) % 3]) % 27 for i in THREE}
                    if len(tests) != 1:
                        valid = False
                        break
            if not valid:
                continue

            for a, b in product(THREE, repeat=2):
                shifts = (0, 9 * a, 9 * b)
                p = tuple(v + w for v, w in zip(means, shifts))
                if any(len({(parts[i][j][0] - p[(i + 2) % 3] + p[(i + 1) % 3]) % 27
                            for i in THREE}) != 1
                       for j, col in enumerate(cols) if col == "M"):
                    continue
                for labels in product(*(v[k] for v, k in zip(line, choice))):
                    yield tuple(
                        tuple(tuple((y, z, (i + shifts[i] + s + 9 * h * y) % 27)
                                    for y, z, s in cell) for cell in row)
                        for i, row in enumerate(labels))


@lru_cache(maxsize=None)
def parity_masks(left, right, u):
    answers = set()
    for p in permutations(right):
        if any((y, z) != (yy, zz) for (y, z, _), (zz, yy, _) in zip(left, p)):
            continue
        mask = 0
        for (_, _, s), (_, _, t) in zip(left, p):
            mask ^= 1 << ((s + (1 + 3 * u) * t) % 27)
        answers.add(mask)
    return answers


def matched(left, right, u):
    for g in THREE:
        sets = []
        for i in THREE:
            j = (g - i) % 3
            sets.append(parity_masks(left[i][j], right[j][i], u))
        if not set.intersection(*sets):
            return False
    return True


OFFSETS = (24, 0, 18, 21)
NAMES = "LUVF"


def normalized(side, scale):
    result = []
    for i, line in enumerate(side):
        row = []
        for cell in line:
            by_slot = {((1 + 9 * scale) * s - i) % 27: z for _, z, s in cell}
            if set(by_slot) != set(OFFSETS):
                return None
            row.append(tuple(by_slot[v] for v in OFFSETS))
        result.append(tuple(row))
    return tuple(result)


def words(left, right):
    for i in THREE:
        row = []
        for j in THREE:
            choices = []
            y = (-1, 0, 0, 1)
            for p in permutations(range(4)):
                if all(left[i][j][k] == y[p[k]] and right[j][i][p[k]] == y[k]
                       for k in range(4)):
                    choices.append("".join(NAMES[k] for k in p))
            row.append("/".join(choices))
        print(*row)


def main():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    total = 0
    survivors = []
    print("d c rows columns u left right compatible")
    for d, c in product((1, -1), repeat=2):
        for rows, cols, u, marks, data in profiles(d, c):
            total += 1
            cells = paired_grid(rows, cols, d, c, u, marks, data)
            left = list(side_grids(d, rows, c, cols, cells))
            right = list(side_grids(c, cols, d, rows, transpose(cells)))
            if not left or not right:
                continue
            pairs = [(l, r) for l, r in product(left, right) if matched(l, r, u)]
            print(d, c, rows, cols, u, len(left), len(right), len(pairs))
            for l, r in pairs:
                assert (d, c, rows, cols, u) == (1, 1, "SSS", "SSS", 0)
                reduced = [(normalized(l, b), normalized(r, b)) for b in THREE]
                representatives = [(x, y) for x, y in reduced if x and y]
                assert len(representatives) == 1
                survivors.extend(representatives)
    assert total == 60 and len(survivors) == 3 and len(set(survivors)) == 1
    print("First-layer profiles:", total)
    print("Surviving pairs before common scaling:", len(survivors))
    print("Common representative in LUVF order:")
    words(*survivors[0])


if __name__ == "__main__":
    main()

