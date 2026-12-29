"""Exact folded census by unit incidences, Python 3, no input or dependencies."""
from collections import Counter
from fractions import Fraction
from math import gcd


def census(k, s):
    n, N = k+s, (1 << (k+s))+(1 << s)
    mask = (1 << N)-1
    reps = list(range(1, N//2+1))
    unit = [gcd(i, N) == 1 for i in range(N//2+1)]
    U = sum(unit)
    total = [0, 0, 0]  # half-period, single odd without half, remainder

    def search(candidates, fixed, direct=False):
        hist = Counter()

        def visit(i, bits, left, odds, n_units):
            for j in range(i, len(candidates)-left+1):
                x = candidates[j]
                moved = (bits << x & mask) | (bits >> (N-x))
                if bits & moved:
                    continue
                o, u = odds+(x & 1), n_units+unit[x]
                if left > 1:
                    visit(j+1, bits | moved, left-1, o, u)
                else:
                    # If there is a half-period it is the last entry.
                    half = (2*x == N)
                    branch = 0 if half else 1 if s and o == 1 else 2
                    hist[branch, u] += 1 << (n-half)

        visit(0, 3 if fixed else 1, n-fixed, fixed, fixed)
        for (branch, u), count in hist.items():
            # Units permute each branch transitively on the marked unit.
            # count sums all independent sign choices with folded unit 1 present.
            weight = Fraction(U, u) if fixed else 1
            assert direct or (u > 0) == bool(fixed)
            total[branch] += count*weight

    # For odd N there is only one category, placed in the last column.
    search(reps[1:], 1)
    search([x for x in reps if not unit[x]], 0)
    assert all(x == int(x) for x in total)
    if k == 3:
        # Independent of the incidence weighting, visit every folded set.
        ref = total
        total = [0, 0, 0]
        search(reps, 0, True)
        assert total == ref
    return tuple(map(int, total))


def report(k):
    L = 1 << k
    phi = sum(gcd(x, L+1) == 1 for x in range(1, L+1))
    assert L*phi % (2*k) == 0
    F0 = L*phi//(2*k)
    F1 = 2*L*F0
    F2 = (6*L*L+2*L)*F0+4*L*phi
    F3 = (8*L+4)*F2-8*L*(L+1)*F1+112*L*phi
    F = []
    for s, predicted in enumerate([F0, F1, F2, F3]):
        counts = census(k, s)
        actual = sum(counts)
        F.append(actual)
        if s:
            half = (L << (s-1))*F[s-1]
            one = ((L+1) << (s-1))*F[s-1]
            if s == 1:
                one -= F[0]  # half-period itself is odd
            else:
                one -= ((L+1) << (s-1))*(L << (s-2))*F[s-2]
            assert counts[:2] == (half, one)
        recurrence = (sum(counts[:2])+[0, 0, 4, 112][s]*L*phi
                      if s else F0)
        print(k, s, ((L+1) << s), *counts, actual, predicted,
              actual-predicted, recurrence, actual-recurrence, flush=True)


def orbit_check():
    N = 72
    fold = lambda x: min(x % N, -x % N)
    units = [u for u in range(1, N//2) if gcd(u, N) == 1]
    seen = set()
    for j, (x, y, z) in enumerate([
            (8,16,33), (8,16,35), (8,17,33), (8,17,34), (8,17,35),
            (8,18,35), (9,17,34), (9,17,35), (9,18,35),
            (23,25,27), (23,25,33)]):
        A = ((1,2,4) if j < 9 else (1,6,12)) + (x,y,z)
        sums = [0]
        for a in A:
            sums += [(s+a) % N for s in sums]
        assert len(set(sums)) == 64 and sum(v % 2 for v in A) >= 2
        assert any(u in A and fold(2*u) in A and fold(4*u) in A
                   for u in units) == (j < 9)
        orbit = {tuple(sorted(fold(a*u) for a in A)) for u in units}
        assert seen.isdisjoint(orbit)
        if j >= 9:
            assert len(orbit) == 4
        seen.update(orbit)
    assert len(seen)*64 == census(3,3)[2] == 5888


if __name__ == '__main__':
    orbit_check()
    print('k s N half single_nohalf other total formula delta local local_delta')
    for k in [3, 4]:
        report(k)
