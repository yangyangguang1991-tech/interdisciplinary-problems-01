"""Exact checks for horizontal masks and all candidate vectors."""
from itertools import product
from collections import Counter


def divides(mask, step):
    dx, dy = step
    assert dx or dy
    h = set()
    for x, y in sorted(mask, key=lambda z: z[0]*dx+z[1]*dy):
        if (x-dx, y-dy) in h:
            continue
        if (x+dx, y+dy) not in mask:
            return False
        h.add((x, y))
    assert len(h)*2 == len(mask)
    assert mask == h | {(x+dx, y+dy) for x, y in h}
    return True


def direct(items, step):
    if not items:
        return True
    x = next(iter(items))
    for y in (x+step, x-step):
        if y in items and direct(items-{x, y}, step):
            return True
    return False


def run():
    checks = 0
    for bits in range(1, 1 << 10):
        row = {j for j in range(10) if bits >> j & 1}
        for d in range(1, 11):
            assert direct(row, d) == divides({(x, 0) for x in row}, (d, 0))
            checks += 1
    print("Short binary rows and steps:", checks)
    for p in (3, 5, 7):
        points = {(x, y) for y in range(p*p)
                  for x in (range(4) if y else (-12, -3, 6, 15))}
        residues = Counter((x % 4, y % (p*p)) for x, y in points)
        assert residues == Counter(product(range(4), range(p*p)))
        for j in range(p*p):
            row = [x for x, y in points if y == j]
            assert len(row) == 4 and sum(row) == 6
            assert sorted(x % 4 for x in row) == list(range(4))
        steps = {(a-x, b-y) for a, b in points for x, y in points
                 if (a, b) != (x, y)}
        assert not any(divides(points, u) for u in steps)
        print("Prime", p, "points", len(points), "distinct vectors", len(steps),
              "binary translations", 0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    run()
