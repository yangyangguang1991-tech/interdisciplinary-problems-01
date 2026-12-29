"""Finite portions of the direction test at q=729. Pure Python 3.10+."""
from collections import Counter
from itertools import product

q, d, m = 729, 364, 365


def add(x, y):
    return sum(((x//t + y//t) % 3)*t for t in (1, 3, 9, 27, 81, 243))


# Little-endian ternary coordinates, z^6 = z + 1, z encoded by 3.
E, x = [], 1
for _ in range(q-1):
    E.append(x)
    x = add(x*3 % q, 4*(x//243))
assert x == 1 and sorted(E) == list(range(1,q))
L = [0]*q
for i, x in enumerate(E):
    L[x] = i


def mul(x, y):
    return E[(L[x]+L[y]) % (q-1)] if x and y else 0


def power(x, i):
    return E[L[x]*i % (q-1)] if x or not i else 0


def digit2(i):
    return sum(i//3**k % 3 == 2 for k in range(6))


def basis(points, h, bound):
    # Frobenius orbit basis for F3-valued functions, using subfield traces.
    seen, rows = set(), []
    for j in range(0,q,h):
        if j in seen or digit2(j) > bound:
            continue
        e, r = j, 0
        while e not in seen:
            seen.add(e)
            r += 1
            e = e*3 % (q-1)
        for i in range(r):
            a = E[i*(q-1)//(3**r-1)]
            row = []
            for x in points:
                y = mul(a,power(x,j))
                s = 0
                for _ in range(r):
                    s, y = add(s,y), power(y,3)
                assert s < 3
                row.append(s)
            rows.append(row)
    assert len(rows) == len(seen)
    return rows


def rank3(rows):
    pivots = {}
    for row in rows:
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in pivots:
                pivots[j] = row
                break
            v = pivots[j]
            c = row[j]*v[j] % 3
            row = [(x-c*y) % 3 for x,y in zip(row,v)]
    return len(pivots)


def split(h):
    points = [0]+E[:(q-1)//h]
    B = basis(points,h,0)
    A = basis(points,h,1)
    assert len(B) == 10 and len(A) == {7:34, 13:16}[h]
    assert B[0] == [1]*len(points)
    assert B[-1] == [power(x,d) for x in points]
    columns = list(zip(*A))
    counts = Counter()
    exceptional = []
    for t in product(range(3),repeat=8):
        word = [sum(a*b for a,b in zip(t,v))+last
                for *v,last in zip(*B[1:])]
        for f0 in (1,2):
            roots = [i for i,x in enumerate(word) if (x+f0)%3 == 0]
            if len(roots) != d//h:
                continue
            dim = len(A)-rank3(columns[i] for i in roots)
            counts[dim] += 1
            if dim > 1:
                assert not any(t)
                exceptional.append(f0)
    assert counts == ({1:216,4:2} if h == 7 else {1:514})
    assert exceptional == ([1,2] if h == 7 else [])
    print(f"h={h} tested={2*3**8} kernel_dimensions={dict(sorted(counts.items()))} "
          f"exceptional_constants={exceptional}")


def symbol(x, c):
    # tr(T_5 ... T_0), T_i=[[x_i,c_i],[1,0]]
    a,b,u,v = 1,0,0,1
    for _ in range(6):
        a,b,u,v = add(mul(x,a),mul(c,u)),add(mul(x,b),mul(c,v)),a,b
        x,c = power(x,3),power(c,3)
    return add(a,v)


def nonsplit():
    f = [symbol(x,3) for x in range(q)]
    assert max(f) < 3 and f.count(0) == d
    counts = Counter()
    for beta in [0]+E[::91]:
        g = [mul(beta,power(x,91)) for x in range(q)]
        tr = [add(y,power(y,3)) for y in g]
        assert max(tr) < 3
        for delta in (0,1,2):
            w = sum((x+y+delta)%3 != 0 for x,y in zip(f,tr))
            counts[w] += 1
            assert (w == m) == (beta == delta == 0)
    assert sum(counts.values()) == 27
    print(f"h=73 tested=27 support_sizes={dict(sorted(counts.items()))}")


if __name__ == '__main__':
    split(7)
    split(13)
    nonsplit()
