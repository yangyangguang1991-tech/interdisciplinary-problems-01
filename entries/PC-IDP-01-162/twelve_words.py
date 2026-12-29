"""Exhaustive formal word check for the mass-twelve classification."""
from itertools import combinations, product


def words(k):
    for ones in combinations(range(2*k), k):
        yield tuple(int(i in ones) for i in range(2*k))


def shift(points, dx, dy):
    return sorted((x+dx, y+dy) for x,y in points)


def classify(k, pos, neg):
    lists = [[] for _ in range(4)]
    x = y = 0
    for p,n in zip(pos, neg, strict=True):
        lists[3*p].append((x,y))
        x += 1-n-p
        y += n-p
        lists[1+n].append((x,y))
    assert (x,y) == (0,0) and all(len(t)==k for t in lists)
    if any(len(set(t)) != k for t in lists):
        return 0
    a,b,c,d = map(sorted, lists)
    if b == d == shift(a,1,0) and a == c:
        return 1
    if c == d == shift(a,0,1) and a == b:
        return 2
    diffs = {(x-i,y-j) for row in lists for (x,y),(i,j) in product(row, repeat=2)}
    assert {(1,0),(0,1),(1,1),(1,-1)} <= diffs
    return 3


def main():
    expected = {1:[0,2,2,0],2:[20,8,8,0],3:[316,36,36,12]}
    print("k total discarded first second valuation-obstruction")
    for k in (1,2,3):
        counts = [0]*4
        for p,n in product(words(k), repeat=2):
            counts[classify(k,p,n)] += 1
        assert counts == expected[k]
        print(k, sum(counts), *counts)


if __name__ == "__main__":
    main()
