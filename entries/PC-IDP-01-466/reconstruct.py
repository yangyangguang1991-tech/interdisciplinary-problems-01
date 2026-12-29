"""Independent direct coefficient and support check for the three directed graphs."""
from itertools import product
from collections import Counter
import numpy as np
import twelve

if not __debug__:
    raise SystemExit("Assertions must be enabled.")


def original(g):
    # Read all twelve bits, counting each assignment separately.
    a, b, c, d = g[:4]
    states = [Counter(), Counter(), Counter()]
    strides = np.cumprod([1] + [4*i+1 for i in g[:-1]], dtype=np.int64)
    active_sets = sorted(product((0, 1), repeat=4), key=sum, reverse=True)
    for bits in product((0, 1), repeat=12):
        x = sum(bits[:a])
        y = sum(bits[a:4])
        z = sum(bits[4:4+c])
        w = sum(bits[4+c:8])
        for i, j, k, l in active_sets:
            if (i <= bits[8] and j <= bits[9] and k <= bits[10] and l <= bits[11]
                    and i + j <= x and k + l <= y and i + k <= z and j + l <= w):
                val = i + j + k + l
                break
        pos = strides @ np.array((x, y, z, w) + bits[8:])
        states[0 if val < 2 else 1 if val == 2 else 2][pos] += 1
    return states


def pair(a, b):
    r = Counter()
    for x, i in a.items():
        for y, j in b.items():
            r[x+y] += i*j
    return r


def add(r, a, b, sign):
    ids = np.array(list(b), dtype=np.int64)
    values = np.array(list(b.values()), dtype=np.int64)
    for x, m in a.items():
        r[x + ids] += (m * sign)*values


def run(g):
    expected = twelve.exact(g).ravel(order="F")
    t, d, y = original(g)
    c = np.zeros_like(expected)
    B = pair(y, t)
    H = pair(d, t + d + y)
    H.update({i:4*x for i,x in B.items()})
    add(c, pair(d, d), H, 1)
    add(c, B, B, -6)
    assert np.array_equal(c, expected)
    print(g, "term classes", *(sum(x.values()) for x in (t, d, y)),
          "equal", len(c), "negative", int(np.sum(c < 0)), flush=True)


for case in ((2, 2, 2, 2), (3, 1, 2, 2), (3, 1, 3, 1)):
    run(case + (1,) * 4)
