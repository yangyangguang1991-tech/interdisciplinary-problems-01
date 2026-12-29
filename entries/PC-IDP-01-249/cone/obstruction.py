"""A nine-vertex test of a stronger individual subtraction."""
from fractions import Fraction
from itertools import product

edges = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 7), (4, 7),
         (2, 6), (3, 8), (5, 8), (3, 6), (4, 6), (5, 6)]
n = 9
root, other, mark = 6, 8, 7


def partition(mask, color):
    neighbors = [set() for _ in range(n)]
    for (a, b), c in zip(edges, mask):
        if c == color:
            neighbors[a].add(b)
            neighbors[b].add(a)
    blocks = [-1]*n
    count = 0
    for a in range(n):
        if blocks[a] >= 0:
            continue
        stack = [a]
        blocks[a] = count
        while stack:
            for b in neighbors[stack.pop()]:
                if blocks[b] == -1:
                    blocks[b] = count
                    stack.append(b)
        count += 1
    i, j, k = (blocks[a] for a in (root, other, mark))
    if i == j:
        return count, "D" if i == k else "C"
    return count, "A" if i == k else ("B" if j == k else "N")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    table = {k: [0]*7 for k in ("P", "Q", "R", "AA", "BB", "AB")}
    for mask in product(range(2), repeat=len(edges)):
        c, u = partition(mask, 1)
        d, v = partition(mask, 0)
        power = c+d-(2*n-len(edges))
        assert 0 <= power <= 5
        if u in "AB":
            table["P" if u == "A" else "Q"][power+(v in "CD")] += 1
        if u+v in table:
            table[u+v][power] += 1
        if u+v == "DN":
            table["R"][power] += 1
        if u+v in ("CA", "CB"):
            table["R"][power] -= 1
    for k, v in table.items():
        print(k, *v)
    a = [b+c for b, c in zip(table["R"], table["BB"])]
    p = [w-x+y for w, x, y in zip(table["Q"], a, [0]+a)]
    value = sum(c*Fraction(1, 100)**i for i, c in enumerate(p))
    print("Q - h(BB + R)", *p)
    print("At q = 1/100:", value)
    assert p[0] == -2 and value < 0
