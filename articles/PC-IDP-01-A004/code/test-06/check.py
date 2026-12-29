"""Symbolic audit of highest degree words used in r22audit-phase.tex.

For each input monomial, expand all choices of signs.  Exponents of t
are reduced modulo 3**n-1, then read in balanced ternary.  Each record
retains the exact exponents of all a_i and the binomial coefficient,
so no choice of c or any finite field arithmetic is needed.
Usage: python work/r22audit-check.py 5 6 7 8 9 10
"""
import collections
import sys


def audit(n):
    assert n >= 5
    modulus = 3**n-1
    powers = [3**i for i in range(n)]
    full = (1 << n)-1
    weights = [0] * (modulus + 1)
    for code in range(1, modulus+1):
        digit = (code+1) % 3 - 1
        weights[code] = weights[(code-digit)//3] + abs(digit)

    def bit(i):
        return 1 << (i % n)

    def p(i):
        return powers[i % n]

    sums = [0] * (1 << n)
    for S in range(1, 1 << n):
        b = S & -S
        sums[S] = sums[S-b]+powers[b.bit_length()-1]

    # A source is (i,S): X_i^2 times the square-free monomial indexed by S.
    # i=-1 means no square.  Characteristic-three coefficients are encoded
    # by (sign, weight), standing for sign * product a_i**weight_digit_i.
    words = collections.defaultdict(dict)
    for i in range(-1, n):
        for S in range(full+1):
            if i >= 0 and S & bit(i):
                continue
            d = S.bit_count() + (2 if i >= 0 else 0)
            if d > n:
                continue
            neg = S
            while True:
                base = 3*sums[S ^ neg] - sums[neg]
                for k in range(3 if i >= 0 else 1):
                    sq = (2-k)*p(i+1)-k*p(i) if i >= 0 else 0
                    code = (base+sq) % modulus
                    weight = weights[min(code, modulus-code)]
                    assert weight <= d
                    if weight == d and code != modulus//2:
                        assert (i,S) not in words[code], (n,i,S,code,neg,k)
                        words[code][i,S] = (-1 if k == 1 else 1, sums[neg]+k*p(i))
                if not neg:
                    break
                neg = (neg-1) & S

    count = 0

    def check(code, *sources, ignore_squarefree=False):
        nonlocal count
        rec = words[code % modulus]
        if ignore_squarefree:
            rec = {k:v for k,v in rec.items() if k[0] >= 0}
        assert set(rec) == set(sources), (n,code,rec,sources)
        count += 1
        return rec

    for S in range(full):
        check(3*sums[S], (-1,S))

    for i in range(n):
        for S in range(full+1):
            if S & bit(i) or S.bit_count()+2 >= n:
                continue
            left = right = 0
            while S & bit(i-left-1):
                left += 1
            while S & bit(i+right+1):
                right += 1
            leftmask = sum(bit(i-r) for r in range(1,left+1))
            positive = p(i)-p(i+1)
            if left and right:
                check(positive-sums[leftmask]+3*sums[S ^ leftmask], (i,S))
            elif not left and not right:
                check(positive-sums[S], (i,S), ignore_squarefree=True)
            elif left:
                E = (S ^ leftmask) | bit(i+1)
                rem = S ^ bit(i-1) ^ bit(i+1)
                cross, carry = ((i-1) % n, rem), ((i-left-1) % n, rem)
                rec = check(positive-sums[S], (i,S), cross, carry)
                if left >= 2:
                    alt = check(p(i)-sums[leftmask]+3*sums[E], cross, carry)
                    for k in (cross,carry):
                        assert rec[k] == (alt[k][0], alt[k][1]+sums[E])
                elif S & bit(i-3):
                    check(-p(i-1)-p(i)+p(i+1)+3*sums[S ^ bit(i-1)],
                          (i,S), ((i-2) % n,S))
                else:
                    for j,T in (cross,carry):
                        assert not T & (bit(j-1) | bit(j+1))
            else:
                code = 3*sums[S]+2*p(i+1)
                j = (i+right+1) % n
                rec = words[code % modulus]
                direct, = [src for src in rec if src[0] == j]
                assert direct[1] & bit(j-1)
                check(code, (i,S), direct)

        def M(i,j):
            return (i % n, full ^ bit(i) ^ bit(j))

        for left in range(2,n-2):
            _,S = M(i,i-left-1)
            V = sum(bit(i-j) for j in range(1,left+1))
            check(p(i)-p(i+1)-sums[V]+3*sums[S ^ V], (i,S))
        for r in (n-2,n-1):
            V = sum(bit(i-j) for j in range(r))
            check(sums[full]-2*sums[V], M(i,i-r), M(i-r,i), M(i+1,i-r+1))
    print(f"n={n} words={len(words)} identities={count} ok", flush=True)


if __name__ == "__main__":
    for n in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(5,11)):
        audit(n)
