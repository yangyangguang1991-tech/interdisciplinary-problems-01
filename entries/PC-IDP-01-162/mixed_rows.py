"""Mixed rows after the slope and modulus-nine reductions. Python 3.11+."""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import gcd, isqrt

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

SIGNS = list(product((-1, 1), repeat=2))
TYPES = list(product((0, 1), repeat=2))
DIV3 = (0, 3, 6)


def modular_rows(h, i, j, r, d, origin):
    """Yield allowed second-coordinate lists, retaining repeated entries."""
    for a, b, f, g, k in product(DIV3, DIV3, (0,) if origin else DIV3, DIV3, DIV3):
        m, n = a+i, b+j
        raw = []
        sums = []
        for z, centre in enumerate((f, 1+g, 2+k)):
            u, v = (1, r) if z == h else (r, 1)
            for x, y in SIGNS:
                t = (centre+x*u*m+y*v*n) % 9
                raw.append(t)
                sums.append((t+d*(x*m+y*n)) % 9)
        if any(c % 2 for c in Counter(sums).values()):
            continue
        # Some exact collision is needed. In the same quadrilateral
        # only opposite vertices can coincide in the sum projection.
        if any(sums[t] == sums[s] and (t//4 != s//4 or (t ^ s) == 3)
               for t in range(12) for s in range(t)):
            yield tuple(raw)


def bijections(left, right):
    """All p with left[p[t]] == right[t]."""
    groups = []
    for x in sorted(set(left)):
        source = [i for i, y in enumerate(left) if y == x]
        dest = [i for i, y in enumerate(right) if y == x]
        assert len(source) == len(dest)
        groups.append([list(zip(dest, perm)) for perm in permutations(source)])
    for choices in product(*groups):
        p = [None]*12
        for choice in choices:
            for k, i in choice:
                p[k] = i
        yield tuple(p)


def reduce_modulo_nine():
    candidates = {h: set() for h in (0, 1)}
    steps = 0
    # Once equal sorted lists have been paired, only p and h matter.
    # Different modular parameters inducing the same (h,p) are merged.
    for r, d in product((1, 4, 7), DIV3):
        first = defaultdict(set)
        for j in (0, 1):
            for t in modular_rows(0, 1, j, r, d, True):
                first[tuple(sorted(t))].add(t)
        for h in (0, 1):
            for i, j in TYPES:
                steps += 2 * 24**3
                for t in modular_rows(h, i, j, r, d, False):
                    for left in first.get(tuple(sorted(t)), ()):
                        candidates[h].update(bijections(left, t))
    assert steps == 9 * 221184
    return candidates


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def twice(a):
    return tuple(x+x for x in a)


def base_rows(u, v):
    # At r=u/v each of these coefficient rows has been multiplied by v.
    return [(v*(z == 1), v*(z == 2), x*(u if z else v), y*(v if z else u))
            for z in range(3) for x, y in SIGNS]


def system(p, h, u, v):
    """Seven rows of the linear system and a list of impossible identities."""
    F = base_rows(u, v)
    equations = []
    x, y, centre = [], [], []
    for j in range(3):
        z = (h+j) % 3
        a, b, c, d = (F[i] for i in p[4*z:4*z+4])
        equations.append(sub(add(a, d), add(b, c)))
        x.append(sub(c, a))
        y.append(sub(b, a))
        centre.append(add(a, d))
    equations.extend([sub(x[1], x[2]), sub(y[1], y[2]),
                      tuple(v*t-u*s for t, s in zip(x[1], x[0])),
                      tuple(v*t-u*s for t, s in zip(y[0], y[1]))])
    m = (0, 0, 2*v, 0)
    n = (0, 0, 0, 2*v)
    m2, n2 = x[0], y[1]
    tests = [(w,) for a, b in [(m, n), (m2, n2)]
             for w in (a, b, sub(a, b), add(a, b))]
    tests.append(((v, v, 0, 0), sub(add(centre[1], centre[2]), twice(centre[0]))))
    if not h:
        c0, c1, c2 = centre
        for s, t in product((sub, add), repeat=2):
            tests.append((c0, sub(c1, (2*v, 0, 0, 0)), sub(c2, (0, 2*v, 0, 0)),
                          s(m2, m), t(n2, n)))
    return equations, tests


def pivots(a):
    """Exact integer elimination, returning original row and column indices."""
    rows = []
    piv = []
    for j, row in enumerate(a):
        for k, fixed in rows:
            w = row[k]
            if w:
                t = fixed[k]
                row = tuple(t*x-w*y for x, y in zip(row, fixed))
        if any(row):
            k = next(i for i in range(4) if row[i])
            rows.append((k, row))
            piv.append((j, k))
        if len(rows) == 4:
            break
    return piv, rows


def implied(rows, test):
    for row in test:
        for k, fixed in rows:
            w = row[k]
            if w:
                t = fixed[k]
                row = tuple(t*x-w*y for x, y in zip(row, fixed))
        if any(row):
            return False
    return True


def determinant(matrix):
    if not matrix:
        return 1
    if len(matrix) == 1:
        return matrix[0][0]
    value = 0
    for j, x in enumerate(matrix[0]):
        if x:
            value += (-1 if j % 2 else 1)*x*determinant(
                [r[:j]+r[j+1:] for r in matrix[1:]])
    return value


def minor(rows, piv):
    return determinant([[rows[i][j] for _, j in piv] for i, _ in piv])


def coefficients(y):
    # Interpolate on 0, 1, -1, 2, -2. Degree is at most four.
    a, b, c, d, e = y
    odd, odd2 = (b-c)//2, (d-e)//4
    even, even2 = (b+c)//2-a, (d+e-2*a)//8
    q = [a, (4*odd-odd2)//3, (4*even-even2)//3,
         (odd2-odd)//3, (even2-even)//3]
    assert [sum(z*r**j for j, z in enumerate(q)) for r in (0, 1, -1, 2, -2)] == y
    while q[-1] == 0:
        q.pop()
    while q[0] == 0:
        q.pop(0)
    g = gcd(*q)
    return tuple(x//g for x in q)


def divisors(x):
    x = abs(x)
    return {d for a in range(1, isqrt(x)+1) if x % a == 0 for d in (a, x//a)}


def rational_roots(q):
    out = []
    for a, b in product(divisors(q[0]), divisors(q[-1])):
        if not (a % 3 and b % 3) or gcd(a, b) != 1 or a == b:
            continue
        u = a if (a-b) % 3 == 0 else -a
        if sum(x*u**j*b**(len(q)-1-j) for j, x in enumerate(q)) == 0:
            out.append((u, b))
    return sorted(out)


def reason(i):
    if i < 8:
        return "degenerate"
    return "symmetric" if i == 8 else "identical"


def check(candidates):
    roots = {}
    ordinary, exceptional, ratios = Counter(), Counter(), Counter()
    params = (0, 1, -1, 2, -2)
    for h in (0, 1):
        print("Permutations with exceptional index", h, len(candidates[h]), flush=True)
        for p in sorted(candidates[h]):
            A, tests = system(p, h, 17, 1)
            piv, rows = pivots(A)
            values = [system(p, h, r, 1) for r in params]
            if len(piv) == 4:
                ordinary["full rank"] += 1
            else:
                # Verify the same row-space implication at five distinct
                # specializations where the pivot minor is nonzero.
                assert minor(A, piv)
                options = [i for i,t in enumerate(tests) if implied(rows, t)]
                count = 1
                for r in range(18, 26):
                    B, probes = system(p, h, r, 1)
                    if not minor(B, piv):
                        continue
                    _, basis = pivots([B[i] for i, _ in piv])
                    options = [j for j in options if implied(basis, probes[j])]
                    count += 1
                    if count == 5:
                        break
                assert count == 5 and options, (h, p, piv)
                ordinary[reason(options[0])] += 1
            q = coefficients([minor(B, piv) for B, _ in values])
            if q not in roots:
                roots[q] = rational_roots(q)
            for u, v in roots[q]:
                ratios[u,v] += 1
                A, tests = system(p, h, u, v)
                piv2, rows2 = pivots(A)
                if len(piv2) == 4:
                    exceptional["full rank"] += 1
                else:
                    options = [i for i,t in enumerate(tests) if implied(rows2, t)]
                    assert options, (h, p, u, v)
                    exceptional[reason(options[0])] += 1
    assert [len(candidates[h]) for h in (0, 1)] == [34239, 26304]
    assert ordinary == {"degenerate": 12066, "full rank": 47926,
                         "identical": 452, "symmetric": 99}
    assert exceptional == {"degenerate": 35012, "full rank": 672,
                            "identical": 44, "symmetric": 96}
    print("Ordinary cases", sum(ordinary.values()), sorted(ordinary.items()))
    print("Exceptional cases", sum(exceptional.values()), sorted(exceptional.items()))
    print("Exceptional ratios", sorted(ratios.items()))


if __name__ == "__main__":
    check(reduce_modulo_nine())
