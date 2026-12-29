"""Verify the finite geometry of the sixty-point mask."""
from collections import defaultdict
from math import gcd

if not __debug__:
    raise SystemExit("Enable assertions.")

base = {(20+33*t+a-2*b, 10+22*t+a-b) for t in range(5)
        for a in ((0, 5) if t % 2 else (0, 15))
        for b in ((0, 10, 20) if t % 2 else (0, 5, 10))}
assert len(base) == len({x % 30 for x, y in base}) == 30
assert min(base) == (0, 0) and min(y for x, y in base) == 0
assert max(base) == (167, 113) and max(y for x, y in base) == 113
mask = base | {(x, y+202) for x, y in base}
assert len(mask) == 60 and max(mask) == (167, 315)
print("Base in increasing order", sorted(base))
dirs = {(x//gcd(x, y), y//gcd(x, y)) for x, y in mask if x or y}
counts = {}
for u, v in sorted(dirs):
    rows = defaultdict(list)
    for x, y in mask:
        rows[u*y-v*x].append(x if u else y)
    sizes = {len(row) for row in rows.values()}
    if min(sizes) == 1:
        continue
    assert len(sizes) == 1
    counts[u, v] = min(sizes)
    profiles = {tuple((a-min(row))//(u or v) for a in sorted(row)) for row in rows.values()}
    print("Direction", u, v, "rows", len(rows), "patterns", sorted(profiles))
assert counts == {(0, 1): 2, (1, 1): 2, (2, 1): 3, (3, 2): 5}
print("Every occupied line has at least two points in exactly", len(counts), "directions.")
