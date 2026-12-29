"""Exact depth counts for distinct subset sums, Python 3.11+."""
from collections import Counter
from fractions import Fraction
from math import comb

def admissible(n, m):
    """Enumerate in increasing order, testing every new subset sum."""
    def extend(start, remain, chosen, seen):
        if remain == 0:
            yield chosen
            return
        for x in range(start, m - remain + 1):
            other = {(v+x) % m for v in seen}
            if seen.isdisjoint(other):
                yield from extend(x+1, remain-1, chosen+(x,), seen | other)
    yield from extend(1, n, (), {0})

def half(xs, m):
    return tuple(sorted(x % (m//2) for x in xs if x != m//2))

def odd(xs):
    return tuple(x//2 for x in xs if x%2 == 0)

def depth(xs, m, s, tally):
    a = b = 0
    while s:
        h = m//2 in xs
        o = sum(x%2 for x in xs) == 1
        if h and o:
            if s > 1:
                assert odd(half(xs, m)) == half(odd(xs), m//2)
                tally['squares'] += 1
            else:
                assert half(xs, m) == tuple(sorted(2*x % (m//2) for x in odd(xs)))
                tally['last'] += 1
        if h:
            assert b == 0
            a += 1
            xs = half(xs, m)
        elif o:
            b += 1
            xs = odd(xs)
        else:
            break
        s -= 1
        m //= 2
    return (s, a, b)

def check(k, p, limit):
    M = 2**k + p
    rho = Fraction(2**k, M)
    def S(n): return sum((rho**i for i in range(n)), Fraction(0))
    tally = Counter()
    errors = {}
    B = lambda s: 1 + Fraction(2**k - 1, M)*S(s)
    previous = Fraction(0)
    for s in range(limit+1):
        m = (2**s)*M
        obs = Counter(depth(xs,m,s,tally) for xs in admissible(k+s,m))
        if s == 0:
            base = obs.total()
        factor = 2**comb(s,2)*M**s*base
        if s:
            errors[s] = Fraction(obs[s,0,0],factor)
        predicted = {}
        for j in range(s+1):
            for a in range(s-j+1):
                b = s-j-a
                weight = errors[j] if j else (Fraction(M-1,M) if b else 1)
                value = factor * rho**a * weight
                assert value.denominator == 1
                if value:
                    predicted[j,a,b] = int(value)
        assert dict(obs) == predicted
        eta = Fraction(obs.total(),factor*B(s)) - 1
        assert eta >= previous
        previous = eta
        nbad = sum(c for (j,a,b),c in obs.items() if j)
        assert Fraction(nbad, obs.total()) == eta/(1+eta)
        tally['valid'] += obs.total()
        tally['bad'] += nbad
        tally['cells'] += len(predicted)
    return tally

if __name__ == '__main__':
    if not __debug__: raise SystemExit('Enable assertions.')
    cases = [(1,1,4),(2,1,3),(2,3,3),(3,1,2),(3,3,2),(3,5,2),(3,7,2),(4,1,1)]
    total = Counter()
    for case in cases:
        t = check(*case)
        print(*case, *[t[j] for j in ('valid','bad','cells','squares','last')])
        total.update(t)
    print('All counts agree.', dict(sorted(total.items())))
