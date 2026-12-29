"""Exact checks for the first flow comparison with a path between two terminals' neighborhoods."""
from collections import Counter
from fractions import Fraction
from itertools import product


def distribution(edges):
    # Vertices 1,...,4 form the interior. Source 0 and sink 5 are fixed.
    masks = []
    for part in product((0, 1), repeat=4):
        left = (1,)+part+(0,)
        masks.append(sum(1 << j for j, (a, b, undirected, _) in enumerate(edges)
                         if (left[a] != left[b] if undirected else left[a] > left[b])))
    dist = Counter()
    denom = 1
    weights = [1]
    for _, _, _, p in edges:
        a, b = p.numerator, p.denominator
        weights = [w*(b-a) for w in weights]+[w*a for w in weights]
        denom *= b
    for mask, weight in enumerate(weights):
        value = min((mask & cut).bit_count() for cut in masks)
        dist[value] += weight
    assert sum(dist.values()) == denom
    return tuple(Fraction(dist[k], denom) for k in range(5))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    pairs = [(0, a) for a in range(1, 5)]+[(a, 5) for a in range(1, 5)]
    pairs += [(a, a+1) for a in range(1, 4)]
    m = len(pairs)
    for law in ([Fraction(1, 2)]*m, [Fraction((5*j+2) % 12+1, 13) for j in range(m)],
                [Fraction(1, 7)]*8+[Fraction(6, 7)]*3):
        edges = [(a, b, True, p) for (a, b), p in zip(pairs, law)]
        directed = [(a, b, False, p) for a, b, _, p in edges]
        directed += [(b, a, False, p) for a, b, _, p in edges[8:]]
        counts = distribution(edges)
        assert distribution(directed) == counts
        q, r = counts[:2]
        assert q*(r+m*q)**m >= (m*q)**m
        print("Flow masses", *(str(a) for a in counts))
    print("Three laws agree for both representations and pass the first comparison.")
