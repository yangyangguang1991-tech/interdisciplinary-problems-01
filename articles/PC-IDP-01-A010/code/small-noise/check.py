"""Exact integer checks for the small-noise comparison. No external packages."""
from itertools import product


def boundary_check():
    # Test the finite Takagi formula against the edge boundary of every
    # initial binary interval. The maximum size with I < 1 is checked as well.
    count = 0
    for n in range(2, 17):
        size = 1 << n
        edge = 0
        large = 0
        for k in range(1, size//2 + 1):
            edge += n - 2*(k-1).bit_count()
            d = 0
            for j in range(n):
                w = 1 << (n-j)
                y = k % w
                d += min(y, w-y)
            assert edge == d
            if 2*edge < size:
                large = k
            count += 1
        assert large == size//6
    print("Initial interval boundaries", count)


def kernel(n, b):
    # The flip probability is 1 / (2*b). Denominator of every row is (2*b)^n.
    d = 2*b
    row = [(d-1)**(n-x.bit_count()) for x in range(1 << n)]
    assert sum(row) == d**n
    return row, d**n


def first_above(n, b, minority):
    # Multiply the centered objective by |cube| times a common denominator.
    w, scale = kernel(n, b)
    size = 1 << n
    probabilities = [sum(w[x ^ y] for y in range(minority)) for x in range(size)]
    assert sum(probabilities) == scale*minority
    def sign(q):
        def val(x):
            return x**q + (scale-x)**q
        return sum(val(u) for u in probabilities) - size*(
            val(scale*minority//size) + val(scale//(2*b)) - val(scale//2))
    lo, hi = 3, 8
    assert sign(lo) < 0
    while sign(hi) <= 0:
        lo, hi = hi, hi*2
        assert hi <= 8192
    while hi > lo+1:
        mid = (lo+hi)//2
        if sign(mid) > 0:
            hi = mid
        else:
            lo = mid
    assert sign(lo) <= 0 < sign(hi)
    return hi


def all_four(b, q):
    # Evaluate the exact objective on all four-bit functions in Gray order.
    # Store only the noisy probabilities of 16 outputs. Check the full
    # winning orbit, including complement and coordinate symmetries.
    n = 4
    size = 1 << n
    row, scale = kernel(n, b)
    from functools import lru_cache
    @lru_cache(None)
    def val(x):
        return x**q + (scale-x)**q
    noisy = [0]*size
    last = 0
    winners = set()
    best = -1
    for step in range(1 << size):
        mask = step ^ (step >> 1)
        if step:
            diff = mask ^ last
            z = diff.bit_length()-1
            e = 1 if mask & diff else -1
            for x in range(size):
                noisy[x] += e*row[x ^ z]
        last = mask
        f = sum(val(x) for x in noisy) - size*val(scale*mask.bit_count()//size)
        if f > best:
            best, winners = f, {mask}
        elif f == best:
            winners.add(mask)
    dictator = {sum(1 << x for x in range(size) if x >> j & 1 == v)
                for j, v in product(range(n), range(2))}
    pairs = {u & v for u in dictator for v in dictator if (u & v).bit_count() == 4}
    pairs.update({((1 << size)-1) ^ v for v in pairs})
    assert len(dictator) == 8 and len(pairs) == 48
    assert winners == (dictator if q == 3 else pairs)
    print("Four-bit functions", 1 << size, "order", q, "maximizers", len(winners))


if __name__ == "__main__":
    boundary_check()
    # Use a moderate correlation for the exhaustive test and a much
    # smaller flip probability for the asymptotically close competitors.
    b = 64
    q = first_above(4, b, 4)
    all_four(b, 3)
    all_four(b, q)
    for n in range(5, 9):
        b = 1 << 50
        size = 1 << n
        a = first_above(n, b, size//4)
        c = first_above(n, b, size//6)
        assert c < a
        print("Dimension", n, "first strict integer wins, interval and two-bit", c, a)


def orbit_checks():
    # Compute complete orbits by generators rather than assuming uniqueness.
    for n in range(1, 5):
        size = 1 << n
        perms = [[x ^ (1 << j) for x in range(size)] for j in range(n)]
        for j in range(n-1):
            perms.append([x ^ ((3 << j) if ((x >> j) & 3) in (1, 2) else 0)
                          for x in range(size)])
        opt = [set() for k in range(size+1)]
        high = [-1]*(size+1)
        links = [sum(1 << (x ^ (1 << j)) for j in range(n)) for x in range(size)]
        for a in range(1 << size):
            k = a.bit_count()
            edges = sum((a & links[x]).bit_count() for x in range(size) if a >> x & 1)//2
            if edges > high[k]:
                opt[k].clear()
                high[k] = edges
            if edges == high[k]:
                opt[k].add(a)
        for k, items in enumerate(opt):
            start = (1 << k)-1
            seen, queue = {start}, [start]
            for a in queue:
                for perm in perms:
                    image = sum(1 << perm[x] for x in range(size) if a >> x & 1)
                    if image not in seen:
                        seen.add(image)
                        queue.append(image)
            assert seen == items
        print("All optimal boundary orbits", n, len(opt), sum(map(len, opt)))


def scale_checks():
    # Use the exact binary edge counts at dyadic minority proportions.
    # D(4d) is evaluated by a second call at p'=4p-1/2.
    from fractions import Fraction as F
    count = 0
    for n in range(5, 17):
        size = 1 << n
        deficit = [size]
        for k in range(1, size//2+1):
            deficit.append(deficit[-1]-2*n+4*(k-1).bit_count())
        for k in range(size//8, size//6+1):
            d = F(1, 6)-F(k, size)
            value = F(deficit[k], size)
            assert 2*d <= value <= 6*d
            e = 24*d
            while e < 1:
                e *= 4
            assert (e == 1) == (value == 6*d)
            if 96*d <= 1:
                assert deficit[4*k-size//2] == 4*deficit[k]
            count += 1
    print("Dyadic boundary profile points", count)


if __name__ == "__main__":
    orbit_checks()
    scale_checks()
