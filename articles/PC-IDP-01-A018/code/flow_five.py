"""Count the five-coordinate cases in the odds-coefficient proof. No dependencies."""
from itertools import combinations


def subsets(collection):
    for n in range(len(collection) + 1):
        for sub in combinations(collection, n):
            yield frozenset(sub)


def check(a):
    universe = frozenset(range(5))
    singles = frozenset(range(a))
    pairs = tuple(map(frozenset, combinations(singles, 2)))
    triples = tuple(map(frozenset, combinations(universe, 3)))
    count = 0
    for edges in subsets(pairs):
        triangles = sum(sum(e <= t for e in edges) == 3 for t in triples)
        candidates = []
        for i in sorted(singles):
            q = universe - {i}
            if all(any(j in e and e <= q for e in edges) for j in singles & q):
                candidates.append(q)
        for quads in subsets(candidates):
            lower = 0
            for e in edges:
                other = universe - e
                if any(p <= other for p in edges) or any(other <= q for q in quads):
                    lower += 2
            upper = triangles + len(quads)
            if upper > max(2, lower):
                raise ArithmeticError((singles, edges, quads, lower, upper))
            count += 1
    return count


if __name__ == "__main__":
    values = [check(a) for a in range(3, 6)]
    if values != [27, 378, 14917]:
        raise ArithmeticError(values)
    print("singleton counts: 3 4 5")
    print("families checked:", *values)
    print("violations: 0")
