"""Exact two-color terminal scores. Run with Python 3.10 or later."""
from itertools import combinations, product
from functools import lru_cache
from collections import Counter
from math import comb

def table(items):
    for (i, j), t, b in items:
        yield i, j, t, b
        if i != j:
            yield j, i, t, b

def unit(pair):
    i, j = pair
    return [pair, (0, 4)] if 1 <= i < j <= 3 else [pair]

def generator(cover):
    a = 2 if all(i > 0 and j < 4 for i, j in cover) and len(cover) == 3 else 1
    e = int(any(j == 4 for i, j in cover))
    items = [((0, 4), 0, e)] * a
    for i, j in cover:
        items.extend((u, 1, e - int(j == 4)) for u in unit((i, j)))
    return tuple(table(items))

def free(pair):
    return tuple(table((u, 0, 0) for u in unit(pair)))

P = (1, 2, 3)
pairs = list(combinations(P, 2))
all_tables = [free((i, j)) for i in range(5) for j in range(i, 5) if (i, j) != (0, 4)]
all_tables += [generator(ss) for ss in product(*[((0, i), (i, 4)) for i in P])]
all_tables += [generator([edge, col]) for edge in pairs for i in P if i not in edge
               for col in ((0, i), (i, 4))]
all_tables += [generator(ss) for ss in combinations(pairs, 2)]
all_tables.append(generator(pairs))
assert len(set(all_tables)) == 32

@lru_cache(None)
def join(triples, states):
    labels = list(range(max(max(s) for s in triples) + 1))
    for triple, state in zip(triples, states):
        if not state:
            continue
        group = [v for j, v in enumerate(triple, 1) if j != state]
        for u in group[1:]:
            a, b = labels[group[0]], labels[u]
            labels = [a if x == b else x for x in labels]
    a, b, c, d = labels[:4]
    return len(labels) - len(set(labels)), int(a == b), int(c == d), int(a != b and {a, b} == {c, d})

def polynomial(triples, tables, upper):
    terms = Counter()
    for choice in product(*tables):
        left, right, t, b = zip(*choice)
        r, x, u, i = join(triples, left)
        s, y, v, j = join(triples, right)
        d, h = sum(t), sum(b) + r + s - 2
        delta = (x-y)*(u-v)
        cross = x*j + y*i
        if upper:
            terms[d, h+1] += 2*(i+j)
            terms[d+1, h] -= delta + cross
        else:
            terms[d, h] += delta - cross
    result = Counter()
    for (d, h), coefficient in terms.items():
        if coefficient:
            assert h >= 0
            for e in range(h+1):
                result[d+e] += coefficient*comb(h, e)
    return {j: result[j] for j in sorted(result) if result[j]}

V = generator([(0, 1), (0, 2), (0, 3)])
small = ((1, 2, 3), (0, 2, 3))
large = ((0, 1, 4), (0, 1, 5), (2, 3, 4), (2, 3, 5))
print("Two triples, upper score", polynomial(small, (V, V), True))
print("Four triples, lower score", polynomial(large, (free((1, 2)), V, V, V), False))
scores = [polynomial(small, x, True) for x in product(all_tables, repeat=2)]
bad = sum(any(c < 0 for c in s.values()) for s in scores)
print("Ordered pairs", len(scores), "with a negative coefficient", bad)

assert polynomial(small, (V, V), True) == {1:-2, 2:-2}
assert polynomial(large, (free((1,2)), V, V, V), False) == {1:-2, 2:-6, 3:-6, 4:-2}
assert len(scores) == 1024 and bad == 324

def star(mask):
    labels = [0,1,2,3]
    for bit,(i,j) in enumerate(((0,1),(0,2),(0,3),(1,2))):
        if mask & (1 << bit):
            a,b = labels[i],labels[j]
            labels = [a if x == b else x for x in labels]
    triple = labels[1:]
    rank = 3-len(set(triple))
    state = 0 if rank == 0 else 4 if rank == 2 else next(i for i,v in enumerate(triple,1) if triple.count(v)==1)
    return state,4-len(set(labels))-rank

slots = Counter()
for mask in range(16):
    i,r = star(mask)
    j,s = star(15-mask)
    if i<=j:
        slots[i,j,r+s] += 1
print("Star with link 12, ordered slots (i,j,power of b)", sorted(slots.items()))
assert slots[0,4,1] == 1 and slots[0,4,2] == 2 and slots[1,3,2] == slots[2,3,2] == 1
assert all((i,j) not in ((0,1),(0,2),(1,4),(2,4)) for i,j,e in slots)
