"""Exact tests of the complementary-sample count for binary vector lists."""
from collections import Counter
from itertools import product, combinations
from math import factorial, isqrt


def closure(vectors):
    space = {0}
    for v in vectors:
        if v not in space:
            space.update([a ^ v for a in space])
    return space


def subsets(indices):
    return [tuple(v for j, v in enumerate(indices) if z >> j & 1)
            for z in range(1 << len(indices))]


def test(E, e, f, totals):
    m = len(E)
    R = len(closure(E + (e, f))).bit_length() - 1
    K = 2 * 8**R * factorial(R)
    sets = subsets(tuple(range(m)))
    full = (1 << m) - 1
    spaces = [closure(E[i] for i in A) for A in sets]
    flats = [sum(1 << j for j, v in enumerate(E) if v in T) for T in spaces]
    ranks = [len(T).bit_length()-1 for T in spaces]
    I = [int(e not in T and (e ^ f) in T) for T in spaces]
    X = [int(e in T) for T in spaces]
    Y = [int(f in T) for T in spaces]
    J = sum(I)
    # Existence of a crossing in a superset is equivalent to a common
    # probe circuit after the indicated set has been contracted.
    can_cross = I[:]
    for j in range(m):
        for a in range(1 << m):
            can_cross[a] |= can_cross[a | (1 << j)]
    L = 0
    signed = Counter()
    crossing = Counter()
    removed = Counter()
    for a in range(1 << m):
        b = full ^ a
        t = full
        while True:
            u = flats[t & a] & flats[t & b]
            if u == t:
                break
            assert t & u == u
            t = u
        exponent = m - ranks[a] - ranks[b]
        value = X[a] * (Y[a] - Y[b])
        signed[exponent] += value
        crossing[exponent] += I[a]
        if can_cross[t]:
            L += 1
        else:
            removed[exponent] += value
    assert not any(removed.values())
    G = sum(signed.values())
    assert 0 <= G <= (1 << (R - 1))*J
    assert L <= K*J
    a = isqrt(R*K-1) + 1
    assert (a-1)**2 < R*K <= a*a
    for den in (2, a, 2*a):
        num = den - 1
        # Remove the minimum weight and multiply by num**R.
        exponent_max = max(signed)
        def evaluate(poly):
            result = 0
            for k, c in poly.items():
                j = exponent_max - k
                assert 0 <= j <= R
                result += c * den**j * num**(R-j)
            return result
        N, P = evaluate(signed), evaluate(crossing)
        assert 2*abs(2*N-(den**R+num**R)*G) <= (den**R-num**R)*L
        if den >= a:
            scaled_D = den*P - N
            assert 5*scaled_D >= 3*den*P
            # P_other is the normalized dual crossing coefficient times
            # q**(m+2-2*R) and the extra integral factor den*num.
            P_other = 0
            for z in range(1 << m):
                if not I[z]:
                    continue
                t = full ^ z
                j = exponent_max - (m-ranks[z]-ranks[t])
                gain = 2-X[t]-Y[t]-I[t]
                assert 0 <= gain <= 2
                scale = (num*num, den*num, den*den)[gain]
                P_other += den**j * num**(R-j) * scale
            assert 5*den*num*scaled_D >= 3*den*P_other
    totals['configurations'] += 1
    totals['ordered pairs'] += 1 << m
    totals['retained'] += L
    totals['crossings'] += J


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    totals = Counter()
    for E in subsets(tuple(range(1, 8))):
        for e, f in product(range(1, 8), repeat=2):
            test(E, e, f, totals)
    for E in ((), (0, 0), (0, 1, 1, 2, 3, 3), (2, 4, 8, 3, 5, 9)):
        for e, f in combinations(range(1, 16), 2):
            test(E, e, f, totals)
    assert totals["configurations"] == 128*49 + 4*105
    assert totals["ordered pairs"] == 49*3**7 + 105*(1+4+64+64)
    for label, count in sorted(totals.items()):
        print(label, count)


if __name__ == "__main__":
    main()
