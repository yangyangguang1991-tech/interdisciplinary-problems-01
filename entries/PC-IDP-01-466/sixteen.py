"""Ten-edge candidate test and integer check of the degree-two transfer."""
from itertools import combinations, product
from collections import Counter


def candidates(k):
    # Roots 0,1 and their initial partners 2,3. Canonicalize inactive labels.
    def extend(rows, hi):
        if len(rows) == 4:
            if hi == 4+k:
                yield rows
            return
        for i in range(4, min(hi+1, 4+k)):
            for j in range(i+1, min(hi+1+(i == hi), 4+k)):
                yield from extend(rows+[(i, j)], max(hi, j+1))
    return extend([], 4)


def check(k):
    counts = Counter()
    for rows in candidates(k):
        vertices = set(range(k+4))
        edges = [(0,2), (1,3)]+[(i,j) for i, row in enumerate(rows) for j in row]
        nbr = [set() for _ in vertices]
        for i, j in edges:
            nbr[i].add(j)
            nbr[j].add(i)
        good = []
        for a,b in product(nbr[0], nbr[1]):
            active = {0,1,a,b}
            if len(active) < 4 or any(len(nbr[x]) != 3 for x in active):
                continue
            if any(len(nbr[x] & active) != 1 for x in active):
                continue
            if any(not nbr[x] <= active for x in vertices-active):
                continue
            good.append(active)
        assert 1 <= len(good) <= 2
        counts[len(good)] += 1
        if len(good) == 2:
            assert good[0] & good[1] == {0,1}
            both = vertices - good[0] - good[1]
            assert all(nbr[x] <= {0,1} for x in both)
            assert all(len(nbr[x] & both) == 1 for x in (0,1))
            for active in good:
                assert all(len(nbr[x]-active-both) == 1 for x in (0,1))
    print(k, counts[1], counts[2])


if __name__ == '__main__':
    print("Inactive vertices, one candidate, two candidates")
    for k in range(2,9):
        check(k)
    total = 0
    for n in range(2,101):
        den = 64
        for a in range(1,den):
            v = sum(a**j * den**(n-1-j) for j in range(1,n))
            z = (n-1)*den**(n-1)
            y = den**n-n*den*a**(n-1)+(n-1)*a**n
            assert (z-v)**2 * den**n <= z*z*y
            total += 1
    print('Scalar comparisons',total)
