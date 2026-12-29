"""Enumerate the stable words and test both shortened constructions."""
from bisect import bisect_right
from collections import Counter
from pathlib import Path


def cores(bound, i=0, cost=0, fixed=()):
    # A change at position i is an integral multiple of twice its binary weight.
    value = 1 << i
    if 2*value > bound:
        yield cost, fixed
        return
    for delta in range(0, bound-cost+1, 2*value):
        yield from cores(bound, i+1, cost+delta, fixed+(value+delta,))


def words(bound):
    for cost, weights in cores(bound):
        # A target is at most cost-1. Higher unmodified binary weights cannot enter.
        bits = 1
        for x in weights:
            bits |= bits << x
            bits |= bits << x
        allowed = [s for s in range(bound-cost+1)
                   if s >= cost or ((bits >> (cost-1-s)) & 1) == 0]
        assert allowed[0] == 0

        def tails(excess, ds):
            yield cost+excess, weights, ds
            stop = bisect_right(allowed, bound-cost-2*excess)
            for s in allowed[int(not ds):stop]:
                yield from tails(2*excess+s, ds+(excess+s,))
        yield from tails(0, ())


def image(n, h, weights, ds):
    b = n-len(ds)
    assert b >= 2 and all(x == 1 << i for i, x in enumerate(weights) if i >= b)
    head = sorted(weights[i] if i < len(weights) else 1 << i for i in range(b))
    tail = [(1 << (b+i))+d for i, d in enumerate(ds)]
    xs = tuple(head+tail)
    assert all(x < y for x, y in zip(xs, xs[1:]))
    assert sum(xs) == (1 << n)-1+h
    bits = 1
    for x in xs:
        new = bits << x
        assert not bits & new
        bits |= new
    assert bits.bit_count() == 1 << n
    return xs, head[-1] >= 1 << b


def check(r):
    bound = 1 << r
    counts = Counter()
    sizes = Counter()
    oversize = []
    seen = set()
    for h, weights, ds in words(bound):
        counts[h] += 1
        if h <= bound//2:
            continue
        for n in (2*r-2, 2*r-3):
            if n == 2*r-3 and h >= 3*bound//4:
                continue
            xs, big = image(n, h, weights, ds)
            # Every integer fits into two bytes in the tested dimensions.
            key = b''.join(x.to_bytes(2, 'little') for x in xs)
            assert key not in seen
            seen.add(key)
            sizes[n] += 1
            if big:
                oversize.append((n,h,xs))
    assert len(oversize) == 1 and oversize[0][:2] == (2*r-2,bound)
    assert oversize[0][2][r-2] == bound//2+1
    assert len(seen) == sum(sizes.values())
    print('Block', r, 'core count', sum(1 for _ in cores(bound)))
    print('Stable counts from', bound//2+1, 'through', bound)
    print(*(counts[h] for h in range(bound//2+1, bound+1)))
    print('Distinct images', sorted(sizes.items()))
    print('Oversized block', *oversize[0])
    return [counts[h] for h in range(33)]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    ref = Path(__file__).with_name('pointwise.txt').read_text('utf-8').splitlines()
    table, = [line.split()[2:] for line in ref if line.startswith('Dimension 10 ')]
    assert len(table) == 33
    assert check(6) == check(7) == list(map(int, table))
    print('Small coefficients agree with the dimension-ten counts')
