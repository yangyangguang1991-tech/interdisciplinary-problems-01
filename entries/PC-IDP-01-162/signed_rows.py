"""Independent finite checks for the two-column and sign arguments in entry 162."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from collections import Counter


def rank(rows):
    a = [list(map(Fraction, x)) for x in rows]
    k = 0
    for j in range(len(a[0])):
        p = next((i for i in range(k, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[p], a[k] = a[k], a[p]
        for i in range(k+1, len(a)):
            scale = a[i][j] / a[k][j]
            a[i] = [u-scale*v for u, v in zip(a[i], a[k])]
        k += 1
    return k


def e(i):
    return [int(j == i) for j in range(6)]


def signed_rows():
    pairs = set(product(range(3), repeat=2))
    lines = {frozenset((i,r) for i, r in pairs if (a*i+b*r-c) % 3 == 0)
             for a,b in product(range(3), repeat=2) if (a,b) != (0,0)
             for c in range(3)}
    assert len(lines) == 12 and all(len(line) == 3 for line in lines)
    masks = {frozenset(c) for line in lines for q in range(4) for c in combinations(line,q)}
    assert len(masks) == 58
    for mask in masks:
        mat = [[1,1,1,-1,-1,-1]]
        mat.extend([x-y for x,y in zip(e(i), e(3+r))] for i,r in pairs-mask)
        assert rank(mat) == 5
    print('Admissible missing-equation sets', len(masks))


def columns():
    for j,k in combinations(range(3), 2):
        rows = [[a-b+c-d for a,b,c,d in zip(e((r-j)%3),e((r-k)%3),e(j+3),e(k+3))]
                for r in range(3)]
        assert rank(rows) == 3
        for u,v in [(0,1),(0,2),(3+j,3+k)]:
            assert rank(rows+[[a-b for a,b in zip(e(u),e(v))]]) == 3
    print('Column choices', 3)


def signs():
    cnt = Counter()
    for vals in combinations_with_replacement(range(-5,6),4):
        seen = {}
        for indices in combinations(range(4), 2):
            left = tuple(vals[k] for k in indices)
            right = tuple(vals[k] for k in range(4) if k not in indices)
            gap = sum(left)-sum(right)
            if gap:
                assert seen.setdefault(gap,left) == left
                cnt['separated'] += 1
            elif sorted(Counter(vals).values()) == [2,2]:
                assert left == right
                cnt['coincident'] += 1
    print('Nonzero signed differences', cnt['separated'])
    print('Equal means with two double values', cnt['coincident'])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without optimization.')
    signed_rows()
    columns()
    signs()
