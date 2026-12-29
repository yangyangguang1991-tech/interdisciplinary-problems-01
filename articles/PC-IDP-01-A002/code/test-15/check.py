"""Integer checks for the even-defect paper. Run with Python 3.10 or later."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, gcd


def fold(x, modulus):
    x %= modulus
    return min(x, modulus - x)


def signed(values, modulus):
    return tuple(sorted(fold(x, modulus) for x in values))


def extend(bits, x, modulus, mask):
    x %= modulus
    translated = (bits << x & mask) | (bits >> (modulus - x))
    return 0 if translated & bits else bits | translated


def legal(weights, modulus):
    mask = (1 << modulus) - 1
    bits = 1
    for x in weights:
        bits = extend(bits, x, modulus, mask)
        if not bits:
            return False
    return True


def odd_lift(x, modulus):
    x %= modulus
    return x if x % 2 else x + modulus


def word_list(p):
    height = 1 + (p * p - 1).bit_length()
    result = []
    def visit(word, shifts):
        if 1 in shifts or len(word) == height:
            result.append(tuple(word[:next((j + 1 for j in range(len(word) - 1, -1, -1)
                                             if word[j] != 1), 0)]))
            return
        maximum = min(x for x in shifts if x % 2) if word else p - 2
        for digit in range(1, maximum + 1, 2):
            following = set()
            for value in shifts:
                if value % 2:
                    following.update(((value - digit) // 2, (value + digit) // 2))
                else:
                    following.add(value // 2)
            visit(word + [digit], following - {0})
    visit([], {p})
    assert len(set(result)) == len(result)
    return result


def count_profile_edges(p):
    words = word_list(p)
    height = max(map(len, words))
    padded = [w + (1,) * (height - len(w)) for w in words]
    pairs = 0
    for i in range(height):
        buckets = Counter(w[:i] + w[i + 1:] for w in padded)
        pairs += sum(comb(count, 2) for count in buckets.values())
    assert all(w[1:] in words for w in words)
    if p <= 17:
        assert pairs == sum(sum(x != y for x, y in zip(a, b)) == 1
                            for a, b in combinations(padded, 2))
    return len(words), pairs, len(words) + pairs


def signed_solutions(modulus, length, two_odd=False):
    mask = (1 << modulus) - 1
    limit = (modulus - 1) // 2
    def visit(first, current, bits, odd):
        remaining = length - len(current)
        if two_odd and (odd > 2 or odd + remaining < 2):
            return
        if not remaining:
            yield current
            return
        for x in range(first, limit - remaining + 2):
            used = extend(bits, x, modulus, mask)
            if used:
                yield from visit(x + 1, current + (x,), used, odd + x % 2)
    return set(visit(1, (), 1, 0))


def deletion_index(vertices):
    buckets = defaultdict(list)
    for vertex in vertices:
        for j, item in enumerate(vertex):
            buckets[vertex[:j] + vertex[j+1:]].append(item)
    return buckets


def lifted_edge(core, x, y, modulus):
    odds = (odd_lift(x + y, modulus), odd_lift(x - y, modulus))
    return signed(tuple(2 * c for c in core) + odds, 2 * modulus)


def exact_slice(p, n):
    modulus = 2 ** (n - 1) + p
    vertices = signed_solutions(modulus, n - 1)
    direct = signed_solutions(2 * modulus, n, two_odd=True)
    reconstructed = set()
    for core, ends in deletion_index(vertices).items():
        for x, y in combinations(ends, 2):
            a = lifted_edge(core, x, y, modulus)
            assert a not in reconstructed
            reconstructed.add(a)
    assert reconstructed == direct
    return len(vertices), len(direct)


def actual_profile_graph(p, k):
    modulus = 2**k + p
    units = [u for u in range(1, (modulus + 1)//2) if gcd(u, modulus) == 1]
    vertices = set()
    for w in word_list(p):
        weights = [2**i * (w[i] if i < len(w) else 1) for i in range(k)]
        assert legal(weights, modulus)
        for unit in units:
            vertices.add(signed((unit * a for a in weights), modulus))
    assert len(vertices) == len(units) * len(word_list(p))
    edges = sum(comb(len(ends), 2) for ends in deletion_index(vertices).values())
    assert edges == len(units) * count_profile_edges(p)[2]
    return len(vertices), edges


def counterexample(t, n):
    L, m = 2 ** (n - 3), t // 2
    a, b, c = m - 2, 5 if m == 7 else 3, m - 1
    return [2**j for j in range(n-3)] + [2*L+b, 3*L+a, 4*L+c]


def is_top_form(items, t):
    total = 0
    for j, value in enumerate(sorted(items)):
        error = value - 2**j
        if error < total or error >= t // 2:
            return False
        total += error
    return True


def verify_family():
    cases, all_units = 0, 0
    for t in range(12, 257, 2):
        for n in range(8, 15):
            if 2 ** (n - 3) <= 2 * t:
                continue
            modulus = 2**n + t
            weights = counterexample(t, n)
            assert legal(weights, modulus)
            assert modulus//2 not in weights
            assert sum(x % 2 for x in weights) == 3
            # A top-form representative contains 1 in this dimension range.
            candidates = [pow(x, -1, modulus) for x in weights if gcd(x, modulus) == 1]
            for u in candidates:
                assert not is_top_form(signed((u*a for a in weights), modulus), t)
            if t <= 40 and n <= 11:
                for u in range(1, modulus//2):
                    if gcd(u, modulus) == 1:
                        assert not is_top_form(signed((u*a for a in weights), modulus), t)
                        all_units += 1
            cases += 1
    return cases, all_units


def fourier_moments(steps, degree, modulus=None):
    # Coefficients of P^j in the group algebra, with exact frequency averaging.
    values = {(0,) * len(steps[0]): 1}
    moments = [1]
    for j in range(1, 2 * degree + 1):
        new = Counter()
        for a, count in values.items():
            for b in steps:
                c = tuple(x+y for x, y in zip(a, b))
                if modulus:
                    c = tuple(x % modulus for x in c)
                new[c] += count
        values = new
        if not j % 2:
            moments.append(values[(0,) * len(steps[0])])
    return moments


def truncation_offset(moments, p):
    # The rational difference log(p) - integral S_J.
    return sum(Fraction(1, 2*j) *
               sum(Fraction((-1)**k * comb(j,k) * moments[k], p**(2*k))
                   for k in range(j+1)) for j in range(1, len(moments)))


def check_moments():
    steps = [(0,0), (1,0), (-1,0), (0,1), (0,-1)]
    ambient = fourier_moments(steps, 5)
    integer = [(a+12*b,) for a,b in steps]
    assert ambient == fourier_moments(integer, 5)
    assert ambient == fourier_moments(integer, 5, 251)
    assert ambient != fourier_moments([(a+2*b,) for a,b in steps], 5)
    assert truncation_offset(ambient, 5) > 0
    return ambient, truncation_offset(ambient, 5)


def two_odd_examples():
    rows = [(3, 1, 3, (), 2, 4, (1,2)),
            (5, 2, 6, (1,), 4, 4, (2,3)),
            (5, 1, 3, (), 2, 4, (3,4)),
            (5, 1, 5, (), 2, 4, (1,4)),
            (5, 1, 5, (6,), 4, 4, (1,2)),
            (5, 3, 5, (), 2, 8, (1,2,4))]
    for n in range(8, 17):
        for p, x, y, low, start, z, target in rows:
            m = 2**(n-1) + p
            core = (*low, *(2**j for j in range(n-1) if 2**j >= start))
            actual = lifted_edge(core, x, y, m)
            unit = pow(m-z, -1, 2*m)
            top = signed((unit*a for a in actual), 2*m)
            assert tuple(v-2**j for j, v in enumerate(top)) == (0,)*(n-len(target)) + target
            assert legal(actual, 2*m) and is_top_form(top, 2*p)
        for p in range(7, 34, 2):
            m = 2**(n-1) + p
            if p == 7:
                core = (3, *(2**j for j in range(2, n-1)))
                actual = lifted_edge(core, 2, 10, m)
            else:
                core = tuple(2**j for j in range(1, n-1))
                actual = lifted_edge(core, 3, 9, m)
            assert legal(actual, 2*m) and sum(a%2 for a in actual) == 2
            for a in actual:
                if gcd(a, 2*m) == 1:
                    unit = pow(a, -1, 2*m)
                    assert not is_top_form(signed((unit*x for x in actual), 2*m), 2*p)


def trace_floor_examples():
    m, r = 8, Fraction(1, 2)
    for b, expected in [(Fraction(1, 3), Fraction(1)), (Fraction(2, 5), Fraction(11, 25))]:
        second = 1 + m*r**2 - 2*m*b**2
        assert 0 < b < r < 1 and 2*b**6 < r**6 and second > 0
        assert min(1, second) == expected
        for j in range(3, 41):
            sign = (0, -2, 0, 2)[(j - 1) % 4]
            assert 1 + m*r**j + sign*m*b**j > 1
    assert (1 + m*r)**2 / Fraction(11, 25) == Fraction(625, 11)


if __name__ == "__main__":
    totals = [1, 5, 16, 86, 171, 521, 847, 2022, 6015, 8284]
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    for prime, total in zip(primes,totals):
        row = count_profile_edges(prime)
        assert row[2] == total
        print("profile graph", prime, row, flush=True)
    for prime in [3,5,7,11,13]:
        for n in range(3,7):
            print("exact signed slice", prime, n, exact_slice(prime, n), flush=True)
    for p, k in [(3,8),(5,8),(7,9),(11,9),(13,9)]:
        print("actual profile graph", p, k, actual_profile_graph(p,k), flush=True)
    print("counterexamples and all-unit checks", verify_family(), flush=True)
    print("Fourier moments and truncation", check_moments(), flush=True)
    two_odd_examples()
    trace_floor_examples()
    print("All  integer checks passed.", flush=True)
