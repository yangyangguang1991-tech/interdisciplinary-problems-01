"""First two 3-adic layers for complementary directions in the nine-cell array.

Run with plain Python 3.11 or later.  The residual tags M,S,H,K,D
and column slot order -+,--,++,+- for D are defined in Profiles.md.
"""

from functools import lru_cache
from itertools import permutations, product


# For each line put its two outgoing positions first.
BASE = {
    "M": (1, 1, -1, -1),
    "S": (-1, 0, 0, 1),
    "H": (0, 0, 0, 0),
    "K": (0, 0, 0, 0),
    "D": (1, -1, 1, -1),
}
THREE = range(3)


def signature(tag, transverse):
    if tag == "D":
        return transverse
    left, low, high, right = transverse
    if tag in ("M", "H"):
        return ((high + right - left - low) % 3,)
    return (left, right)


def options(a, b, d, c):
    ys = tuple((d or 1) * x for x in BASE[a])
    yt = tuple((c or 1) * x for x in BASE[b])
    result = set()
    for perm in permutations(range(4)):
        tr = tuple(yt[k] for k in perm)
        sr = tuple(ys[perm.index(k)] for k in range(4))
        odd = set()
        for x, y in zip(ys, tr):
            odd.symmetric_difference_update({(x + y) % 3})
        assert len(odd) in (0, 2)
        omitted = -1 if not odd else next(iter(set(THREE) - odd))
        result.add((signature(a, tr), signature(b, sr), omitted))
    return sorted(result)


@lru_cache(maxsize=None)
def compatible(tag, line):
    if tag == "D":
        for k in (0, 1):
            values = {(line[(j + 1) % 3][2 + k] - line[j][k] - int(j == 2)) % 3
                      for j in THREE}
            if len(values) != 1:
                return False
        return True
    if tag in ("M", "H"):
        return line[0][0] == (line[1][0] + 1) % 3 == line[2][0]
    return len({(line[j][0] + line[(j + 1) % 3][1] + j) % 3
                for j in THREE}) == 1


def profiles(d, c):
    row_types = "MS" if d else "HKD"
    col_types = "MS" if c else "HKD"
    choices = {(a, b): options(a, b, d, c) for a in row_types for b in col_types}

    @lru_cache(maxsize=None)
    def candidates(a, cols):
        return tuple(w for w in product(*(choices[a, b] for b in cols))
                     if compatible(a, tuple(item[0] for item in w)))

    @lru_cache(maxsize=None)
    def grouped(a, cols, i, u):
        result = {}
        for w in candidates(a, cols):
            key = []
            for g in THREE:
                j = (g - i) % 3
                z = w[j][2]
                key.append(-1 if z == -1 else (z + int(i + j >= 3) + u * j) % 3)
            result.setdefault(tuple(key), []).append(tuple(item[1] for item in w))
        return result

    for rows in product(row_types, repeat=3):
        for cols in product(col_types, repeat=3):
            for u in THREE:
                groups = [grouped(a, cols, i, u) for i, a in enumerate(rows)]
                keys = set.intersection(*(set(g) for g in groups))
                for key in sorted(keys):
                    for grid in product(*(g[key] for g in groups)):
                        if all(compatible(cols[j], tuple(r[j] for r in grid))
                               for j in THREE):
                            yield "".join(rows), "".join(cols), u, key, grid


def add(basis, row, rhs):
    """Extend a consistent triangular system over F_3.  Return False on conflict."""
    values = [x % 3 for x in row] + [rhs % 3]
    for k in range(12):
        lead = values[k]
        if not lead:
            continue
        if k not in basis:
            # Each nonzero residue is its own inverse.
            basis[k] = [(lead * x) % 3 for x in values]
            return True
        values = [(a - lead * b) % 3 for a, b in zip(values, basis[k])]
    return values[-1] == 0


def lifts(candidate):
    rows, cols, u, key, grid = candidate
    assert (rows, cols, u, key) == ("SSS", "DDD", 0, (-1, -1, 0))
    initial = [i + 3 * v for i in THREE for v in (1, 0, 0, -1)]
    count = [0] * 5
    for bits in product((0, 1), repeat=6):
        def slot(i, j, k):
            cell = grid[i][j]
            if cell[k]:
                return 4 * i + (0 if cell[k] == 1 else 3)
            switch = 0 if j == 0 else bits[2 * i + j - 1]
            return 4 * i + 1 + (cell[:k].count(0) ^ switch)

        # Differences in s along a fixed column pair are constant.
        base = {}
        valid = True
        for j, k, i in product(THREE, range(2), (1, 2)):
            row = [0] * 12
            row[slot((i + 1) % 3, j, k + 2)] += 1
            row[slot(i, j, k)] -= 1
            row[slot(1, j, k + 2)] -= 1
            row[slot(0, j, k)] += 1
            rhs = -sum(a * b for a, b in zip(row, initial))
            assert rhs % 9 == 0
            if not add(base, row, rhs // 9):
                valid = False
                break
        if not valid:
            continue
        count[0] += 1

        def extend(i, h, system):
            count[i + 1] += 1
            if i == 3:
                return
            for signs in product((0, 1), repeat=3):
                # Pick the outgoing middle position at each cell.
                cur = system.copy()
                good = True
                for j in THREE:
                    nxt = (j + 1) % 3
                    origin, target = grid[i][j], grid[i][nxt]
                    left = origin.index(1)
                    right = target.index(-1)
                    out = [k for k in range(4) if origin[k] == 0][signs[j]]
                    inc = [k for k in range(4) if target[k] == 0][1 - signs[nxt]]
                    for p, q in ((left, inc), (out, right)):
                        a, b = slot(i, j, p), slot(i, nxt, q)
                        delta_t = nxt - j + 3 * (BASE["D"][q] - BASE["D"][p])
                        rhs = (-3 + 9 * h) * delta_t - (initial[b] - initial[a])
                        assert rhs % 9 == 0
                        row = [0] * 12
                        row[a] -= 1
                        row[b] += 1
                        if not add(cur, row, rhs // 9):
                            good = False
                            break
                    if not good:
                        break
                if good:
                    extend(i + 1, h, cur)

        for h in THREE:
            extend(0, h, base)
    return count


def main():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    cases = {}
    print("d c profiles")
    for d, c in product((1, -1, 0), repeat=2):
        cases[d, c] = found = list(profiles(d, c))
        print(d, c, len(found))
        if d and c:
            for rows, cols, u, key, grid in found:
                assert "S" in rows and "S" in cols
    assert not cases[0, 0] and not cases[0, 1] and not cases[1, 0]
    assert len(cases[-1, 0]) == len(cases[0, -1]) == 1
    # It suffices to lift one orientation by exchanging coordinates.
    unique = cases[-1, 0][0]
    print("Column signatures for d = -1 and c = 0")
    for line in unique[4]:
        print(*line)
    counts = lifts(unique)
    print("Assignments passing the column equations:", counts[0], "of 64")
    print("With slope digit and 0 to 3 rows:", *counts[1:])
    assert counts[-1] == 0
    print("Remaining first-layer profiles:", sum(len(cases[d, c])
                                                for d, c in cases if d and c))


if __name__ == "__main__":
    main()

