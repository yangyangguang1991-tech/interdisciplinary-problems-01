"""Independent prefix test, sign and unit orbits, and a three-odd-weight family."""
from itertools import combinations
from math import gcd

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def normal(p):
    cap = 1+(p*p-1).bit_length()
    good = set()
    def recurse(word, sums):
        if not word or word[-1] != 1:
            good.add(word)
        if len(word) == cap:
            return
        base = len(sums)
        for d in range(1, p+1, 2):
            if not word and d == p:
                continue
            nxt = sums+tuple(a+base*d for a in sums)
            index = {x % (2*base): x for x in nxt}
            assert len(index) == 2*base
            if all(index[(x+p) % (2*base)] <= x+p for x in nxt):
                recurse(word+(d,), nxt)
    recurse((), (0,))
    return sorted(good)


def injective(mod, weights):
    residues = {0}
    for w in weights:
        ext = {(x+w) % mod for x in residues}
        if residues & ext:
            return False
        residues.update(ext)
    return True


def samples():
    units = [x for x in range(1, 39) if gcd(x, 39) == 1]
    fold = lambda x: min(x % 39, -x % 39)
    reps = set()
    for seq in combinations(range(1, 20), 5):
        if injective(39, seq):
            reps.add(min(tuple(sorted(fold(x*u) for x in seq)) for u in units))
    assert len(reps) == 8
    for row in sorted(reps):
        print("mod 39", *row)
    counts = []
    for p in (3, 5, 7, 11, 13):
        forms = normal(p)
        counts.append(len(forms))
        print("normal forms", p, len(forms))
        if p <= 7:
            print(forms)
    assert counts == [1, 3, 7, 25, 43]
    for n in range(3, 14):
        L = 1 << (n-3)
        for shift in range(4, 102, 2):
            mod = 8*L+shift
            seq = [1 << i for i in range(1, n-2)] + [mod-1, 2*L+1, 4*L+1]
            assert len(seq) == n and sum(x % 2 for x in seq) == 3
            assert mod//2 not in seq and injective(mod, seq)
    print("three odd weights", 11*49)



def census(k):
    mod = 8*((1 << k)+1)
    units = [x for x in range(1, mod//2) if gcd(x, mod) == 1]
    fold = lambda x: min(x % mod, -x % mod)
    full = (1 << mod)-1
    ans = {}
    def rec(seq, mask):
        if len(seq) == k+3:
            if sum(x%2 for x in seq) == 1:
                return
            orbit = {tuple(sorted(fold(x*u) for x in seq)) for u in units}
            rep = min(orbit)
            if rep not in ans:
                ans[rep] = len(orbit)
            return
        for a in range(seq[-1]+1 if seq else 1, mod//2):
            other = (mask << a) & full | (mask >> (mod-a))
            if not mask & other:
                rec(seq+(a,), mask | other)
    rec((), 1)
    print("exceptional orbits", k, len(ans), "signed", 2**(k+3)*sum(ans.values()))
    for word, size in sorted(ans.items()):
        print(k, "stabilizer", len(units)//size, "representative", *word)

if __name__ == "__main__":
    samples()

    for k in [2, 3, 4]:
        census(k)
