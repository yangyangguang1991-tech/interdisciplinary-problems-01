from collections import Counter, defaultdict
from itertools import product
from math import prod

def parity(x):
    return x.bit_count() & 1

def weight(i, p):
    return (-1)**((i == 3)+parity(i & p))

def check():
    groups = defaultdict(Counter)
    for mask in range(256):
        s = [(-1)**((mask >> j) & 1) for j in range(8)]
        w = [sum(weight(i, p)*s[p]*s[4+(p ^ h)] for p in range(4))
             for h in range(4) for i in range(4)]
        support = tuple((j, abs(x)) for j, x in enumerate(w) if x)
        signs = sum(1 << j for j, x in enumerate(w) if x < 0)
        groups[support][signs] += 1
    stat = Counter()
    for supp, law in groups.items():
        assert len(set(law.values())) == 1 and 0 in law
        assert all((x ^ y) in law for x in law for y in law)
        magnitudes = {v for i, v in supp}
        assert len(magnitudes) == 1
        stat[len(supp), min(magnitudes), len(law), law[0]] += 1
    print(sorted(stat.items()))
    assert sum(sum(g.values()) for g in groups.values()) == 256
    counts = Counter()
    for marks in product(range(4), repeat=4):
        if any(marks.count(p) % 2 for p in range(4)):
            continue
        tag = tuple(i for i in range(4) if marks[i] == marks[0])
        counts[tag] += prod(weight(i, p) for i, p in enumerate(marks))
    assert counts == {(0, 1, 2, 3): -4, (0, 1): 4, (0, 2): 4, (0, 3): 4}
    print(sorted(counts.items()))
    print("All sign laws, subgroup products and insertions checked.")

if __name__ == "__main__":
    check()
