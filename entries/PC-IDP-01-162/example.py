"""Check the local parity implication for two cells. All x coordinates are doubled."""
from itertools import combinations, permutations, product
from collections import Counter


def val(n):
    if not n:
        return None
    return (abs(n) & -abs(n)).bit_length() - 1


def cell(d, g):
    # Second coordinate is twice the centered invariant, scaled to c=1.
    return [(i*d, i*d+j*g) for i, j in product((-1, 1), repeat=2)]


def choices(a, size):
    for ix in combinations(range(4), size):
        left = [j for j in range(4) if j not in ix]
        if left:
            l, r = left
            if a[l][0] == a[r][0] or a[l][1] != a[r][1]:
                continue
        yield ix, [a[j][0] for j in left]


def main():
    matched = Counter()
    for d, f in product(range(1, 9), repeat=2):
        if val(d) != val(f):
            continue
        for g, j in product(range(9), repeat=2):
            a, b = cell(d, g), cell(f, j)
            for size in (2, 4):
                for ia, ra in choices(a, size):
                    for ib, rb in choices(b, size):
                        for order in permutations(ib):
                            pairs = list(zip(ia, order))
                            shifts = {a[i][1]-b[k][1] for i, k in pairs}
                            if len(shifts) != 1:
                                continue
                            assert shifts == {0}
                            for dx in range(-20, 21):
                                gaps = [dx+b[k][0]-a[i][0] for i, k in pairs]
                                if size == 2:
                                    gaps.extend([ra[0]-ra[1], rb[0]-rb[1]])
                                levels = {val(v) for v in gaps}
                                if len(levels) == 1 and None not in levels:
                                    assert val(dx) in levels
                                    matched[size, d == f] += 1
    for key in sorted(matched):
        print("Crossing ends, same width, cases", *key, matched[key])
    assert all(matched[k] for k in ((2, True), (4, True), (4, False)))
    for a, b, c in combinations(range(-20, 21), 3):
        assert len({val(a-b), val(b-c), val(a-c)}) > 1
    print("No local exceptions in the specified integer window.")


if __name__ == "__main__":
    main()


def cubic_identity():
    from fractions import Fraction as F
    def invariant(w):
        a, b, c, d = w
        return (a+b-c-d)*(a-b+c-d)*(a-b-c+d)
    slopes = [F(-2), F(-1, 2), F(1, 3), F(1, 2), F(3, 2), F(4)]
    count = 0
    for h in slopes:
        for x in product(range(-1, 3), repeat=4):
            for a, b in product(range(-2, 3), repeat=2):
                s = [a, a+h*(x[1]-x[0]), b, b+h*(x[3]-x[2])]
                t = [i-j for i, j in zip(x, s)]
                assert invariant(x) == invariant(s)/h**2 + invariant(t)/(1-h)**2
                if x[2] == x[3]:
                    assert invariant(x) == (x[0]-x[1])**2*(x[0]+x[1]-2*x[2])
                count += 1
    print("Four-position cubic identities", count)


def width_checks():
    from fractions import Fraction as F
    # Test the two opposite off-diagonal cells, not just one.
    count = varied = 0
    for h in {F(i, j) for i in range(-9, 13) for j in range(1, 7)}-{0, 1, F(1, 2)}:
        a, b = abs(h), abs(1-h)
        for x in range(1, 13):
            for y in range(x+1, 13):
                if val(x) != val(y):
                    continue
                k = F(x*y, 2)
                def options(i, j):
                    return {i, k/(a*i)} & {j, k/(b*j)}
                count += 1
                if options(x, y) and options(y, x):
                    assert h in (F(-1, 2), F(3, 2))
                    assert (2*h-1)*(x-y)/4 % (1 << val(x)) == 0
                    varied += 1
    print("Opposite width tests, admissible switches", count, varied)
    assert varied


if __name__ == "__main__":
    cubic_identity()
    width_checks()
