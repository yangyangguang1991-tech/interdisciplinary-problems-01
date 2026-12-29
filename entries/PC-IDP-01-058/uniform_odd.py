"""Exact checks for the modular counting identities and integer row argument."""
from fractions import Fraction
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Run without optimization.")


def enumerate_counts(k, p, j):
    M = 2**k + p
    N = M << j
    size = k + j
    mask = (1 << N) - 1
    f = e = 0
    for subset in combinations(range(1, N), size):
        current = 1
        for w in subset:
            shifted = ((current << w) & mask) | (current >> (N-w))
            if current & shifted:
                break
            current |= shifted
        else:
            f += 1
            e += j > 0 and N//2 not in subset and sum(x % 2 for x in subset) != 1
    return f, e


def test_counts(k, p, s):
    M = 2**k + p
    r = Fraction(2**k, M)
    def S(j):
        return sum(r**i for i in range(j))
    data = [enumerate_counts(k, p, j) for j in range(s+1)]
    def normalize(j):
        return 2**comb(j,2) * M**j * data[0][0]
    assert data[0][0] > 0
    for l, (f, _) in enumerate(data):
        B = 1 + (r-Fraction(1,M))*S(l)
        correction = sum(Fraction(data[j][1], normalize(j))*S(l-j+1)
                         for j in range(1,l+1))
        assert Fraction(f, normalize(l)) == B + correction
    print("k p levels", k, p, s, "counts and residuals", data)


def add(u, v, R):
    return (u[0]+v[0], (u[1]+v[1]) % R)


def subtract(u, v, R):
    return (u[0]-v[0], (u[1]-v[1]) % R)


def test_mark(p, j, h):
    R = 1 << j
    t = R*p
    assert t > 2
    m = 1 + (100*R*R*p-1).bit_length()
    k = m+h
    n = k+j
    M, D, W = 2**k+p, 2**h, 2**m
    N = R*M
    # This original set is superincreasing, and its sum is less than N.
    coins = [2**i for i in range(n-1)] + [2**(n-1)+1]
    assert all(x > sum(coins[:i]) for i,x in enumerate(coins))
    assert sum(coins) < N and N//2 not in coins and sum(x%2 for x in coins) == 2
    inverse = pow(R,-1,M)
    marks = coins[j:j+m]
    assert [(x*inverse % M,x % R) for x in marks] == [(2**i,0) for i in range(m)]
    rest = coins[:j]+coins[j+m:]
    period = R*D
    weights = []
    for x in rest:
        v, label = (period*inverse*x) % M, x % R
        if v > M//2 or (v == 0 and 2*label > R):
            v, label = (-v) % M, (-label) % R
        assert v or 0 < 2*label < R
        weights.append((v,label))
    assert sum(v for v,b in weights) <= 3*R*R*p*D
    sums = [(0,0)]
    for w in weights:
        sums += [add(s,w,R) for s in sums]
    assert len(sums) == len(set(sums)) == period
    c = next(v % R for v,b in sums if b == 1)
    for row in range(R):
        values = [v for v,b in sums if b == row]
        starts = sorted(v*pow(period,-1,M) % M for v in values)
        gaps = [b-a for a,b in zip(starts, starts[1:]+[starts[0]+M])]
        assert len(values) == D and min(gaps) >= W
        assert sum(z-W for z in gaps) == p
        assert sorted(x%period for x in values) == list(range((c*row)%R,period,R))
        for v in values:
            assert any((v+t-z)%period == 0 and v+t >= z for z in values)
    # Each suffix forms the index-two subgroup after removing one weight.
    def residue(u):
        return (u[0]%period,u[1])
    def support(ws):
        S = {(0,0)}
        for w in ws:
            S |= {residue(add(u,w,R)) for u in S}
        return S
    def subgroup(S):
        return all(residue(add(u,v,R)) in S for u in S for v in S)
    assert subgroup(support(weights))
    requirements = [(t,0)]
    choices = 0
    bit_flips = 0
    for i in range(len(rest)):
        for w in weights:
            tail = weights.copy()
            tail.remove(w)
            K = support(tail)
            if subgroup(K):
                break
        else:
            raise AssertionError("No index-two subgroup")
        assert residue(w) not in K and len(K) == period >> (i+1)
        assert w[0] % (1<<i) == 0 and 0 <= w[0] >> i <= t
        labels = {b for v,b in K}
        r = len(labels)
        assert labels == set(range(0,R,R//r))
        assert all(v % (1 << (i+1)) == 0 for v,b in K)
        assert any(all(((v >> (i+1))-coef*(b//(R//r))) % r == 0
                       for v,b in K) for coef in range(r))
        children = []
        active = 0
        for u in requirements:
            if residue(u) in K:
                children.extend((u,u))
            else:
                children.extend((add(u,w,R),subtract(u,w,R)))
                active += 1
        assert active > 0
        bit_flips += active
        children = [u for u in children if u != (0,0)]
        assert all(v > 0 and residue((v,b)) in K for v,b in children)
        assert sum(v for v,b in children) == (t << (i+1))
        assert len(children) >= len(requirements)
        if len(children) == len(requirements):
            assert all(u == w for u in requirements)
        else:
            choices += 1
        weights,requirements = tail,children
    assert choices < t and all(v % period == 0 and b == 0 for v,b in requirements)
    return choices, bit_flips


def main():
    for k,p,s in ((1,1,3),(2,1,3),(2,3,2),(3,1,2),(3,3,1),(3,5,1),(4,1,1)):
        test_counts(k,p,s)
    checks = [test_mark(p,j,h) for p,j,h in product((1,3,5,7,9), range(1,5), range(1,5))
              if (p,j) != (1,1)]
    print("Marked systems", len(checks))
    print("Steps increasing the translation count", sum(c for c,b in checks))
    print("Active translations", sum(b for c,b in checks))
    print("All checks passed.")


if __name__ == "__main__":
    main()

