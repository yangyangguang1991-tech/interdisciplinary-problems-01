"""Independent finite verification for the two middle indices. Python 3.11+."""
from itertools import combinations, permutations
from collections import Counter
from math import factorial

if not __debug__:
    raise RuntimeError("Run without optimization.")
D = 63
subsets = tuple(range(64))
levels = [[x for x in subsets if x.bit_count() == k] for k in range(7)]
bits = levels[1]
perms = [tuple(sum(perm[i] for i in range(6) if x >> i & 1)
               for x in subsets) for perm in permutations(bits)]
below = [{s for s in subsets if s & t == s} for t in subsets]
above = [{s for s in subsets if s & t == t} for t in subsets]
delete = [{x ^ bit for bit in bits if bit & x} for x in subsets]
counts = Counter()


def visit(B, n):
    counts['orbits'] += 1
    counts['labelled'] += n
    L = len(B.intersection({D ^ x for x in B}))
    if not 0 < L < 41:
        return
    upper = {x for size in (1, 2, 3) for x in levels[size] if delete[D ^ x] <= B}
    if len(upper) <= L:
        return
    counts['corners'] += 1
    # The three bundles can also be found by coloring the elements.
    def packs(c):
        good = {v for v in below[c] if v and c ^ v in B}
        return any(not i & j and (c ^ i ^ j) in good for i, j in combinations(good, 2))
    upper = {x for x in upper if packs(D ^ x)}
    if len(upper) <= L:
        return
    # At positive h outside B, list disjoint pairs of minimal additions.
    required = set().union(*(delete[x] for x in B)) - B
    minimal = [x for x in B if not delete[x].intersection(B)]
    def allowed(h):
        if h in B:
            return upper
        additions = {v & ~h for v in minimal}
        unions = {v | w for v, w in combinations(additions, 2) if not v & w}
        return {x for x in upper if any(not x & z for z in unions)}
    viable = set(upper)
    for h in required:
        viable.intersection_update(allowed(h))
        if len(viable) <= L:
            return
    possible = {h: allowed(h) for h in viable}
    viable = {h for h in viable if h in possible[h]}
    if len(viable) <= L:
        return
    # Remove any vertex with fewer than L possible partners.
    neighbours = {h: {x for x in viable - {h}
                      if x in possible[h] and h in possible[x]
                      and (L != 2 or (x & h) not in (x, h))}
                  for h in viable}
    while len(viable) > L:
        keep = {x for x in viable if len(neighbours[x] & viable) >= L}
        if keep == viable:
            break
        viable = keep
    if len(viable) <= L:
        return
    counts['cores'] += 1
    for group in combinations(viable, L + 1):
        if not all(y in neighbours[x] for x, y in combinations(group, 2)):
            continue
        assert not set(levels[2]).intersection(B), (B, L, group)
        counts['groups'] += 1
        U = sum(x for x in group if x in bits)
        if U in B:
            continue
        assert U.bit_count() == 3 and all((U | t) in B for t in bits if not t & U)
        counts['bottlenecks'] += 1


def enumerate_families(k, B, group):
    if k == 7:
        assert factorial(6) % len(group) == 0
        visit(B, factorial(6) // len(group))
        return
    free = [x for x in levels[k] if x not in B]
    # The current group fixes every previous level as a set.
    # Mark each orbit on subsets of the next free level exactly once.
    for size in range(len(free) + 1):
        seen = set()
        for chosen in combinations(free, size):
            if chosen in seen:
                continue
            if len(group) == 1 or not size or size == len(free):
                stabilizer = group
            else:
                stabilizer = []
                for p in group:
                    image = tuple(sorted(p[x] for x in chosen))
                    if image == chosen:
                        stabilizer.append(p)
                    seen.add(image)
            enumerate_families(k + 1, B.union(*(above[x] for x in chosen)), stabilizer)


def rank_check():
    # Give each dual a nonloop support and partition just that support.
    def partitions(s):
        if not s:
            yield ()
            return
        i = min(s)
        for blocks in partitions(s - {i}):
            yield (i,) + blocks
            for a, b in enumerate(blocks):
                yield blocks[:a] + (b | i,) + blocks[a + 1:]
    families = []
    for support in subsets:
        for blocks in partitions(set(bits).intersection(below[support])):
            target = min(len(blocks), 2)
            spanning = {x for x in subsets if sum(bool(x & b) for b in blocks) >= target}
            both = {x for x in spanning if D ^ x in spanning}
            families.append((both.intersection(levels[2]), both.intersection(levels[3])))
    assert len(families) == 877
    tests = active = 0
    for a, b in families:
        for c, d in families:
            tests += 1
            if a & c:
                active += 1
                assert len(b & d) > len(a & c)
    return tests, active


if __name__ == '__main__':
    enumerate_families(2, set(), perms)
    assert counts['labelled'] == 7785062
    print('Threshold two', dict(sorted(counts.items())))
    print('Threshold three, ordered tests and positive right side', rank_check())
