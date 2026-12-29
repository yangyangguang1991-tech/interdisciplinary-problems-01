"""Exact finite checks for strictness and the return-arc identity. Python 3.11+."""
from itertools import combinations, permutations, product
from functools import lru_cache

V = range(4)
s, t = 0, 3
pairs = list(combinations(V, 2))
dirs = list(permutations(V, 2))
cuts = [frozenset(i for i in V if mask >> i & 1) for mask in range(1 << 3)]
st = [u for u in cuts if s in u]


def cut(A, u):
    return sum(i in u and j not in u for i,j in A)


def check_tails(data):
    assert data[0] > 0 and all(x >= y >= 0 for x,y in zip(data, data[1:]))
    for a,b,c in zip(data, data[1:], data[2:]):
        assert b*b >= a*c
        assert (b*b == a*c) == (b == 0 or c == data[0])


def all_digraphs():
    # A subset code gives the random arcs; all others have fixed states.
    # Absence, presence and biased randomization are tested for each arc.
    full = (1 << len(dirs)) - 1
    counts = 0
    rows = {}
    for mask in range(full+1):
        arcs = [a for i,a in enumerate(dirs) if mask >> i & 1]
        k = min(cut(arcs,u) for u in st)
        rows[0,mask] = tuple(int(k >= j) for j in range(5))
        check_tails(rows[0,mask])
        counts += 1
    # Split at the lowest random bit. Its probability is i/(i+1), i one-based.
    # Iterate random masks in increasing order so both children are available.
    for bits in range(1,full+1):
        bit = bits & -bits
        i = bit.bit_length()
        mask = full ^ bits
        parent = bits ^ bit
        while True:
            a = rows[parent, mask]
            b = rows[parent, mask | bit]
            z = tuple(u+i*v for u,v in zip(a,b))
            check_tails(z)
            rows[bits,mask] = z
            counts += 1
            if not mask:
                break
            mask = (mask-1) & (full ^ bits)
    assert counts == 3**12
    print("Directed four-vertex laws", counts, "interior comparisons", 3*counts)


def principal_minor(A,I):
    result = 0
    for p in permutations(I):
        inv = sum(i>j for i,j in combinations(p,2))
        z = (-1)**inv
        for i,j in zip(I,p):
            z *= A[i][j]
        result += z
    return result


def matrices():
    # Flows from all possible extra starts are checked by all cuts excluding t.
    # Use integer weights; dividing a matrix by its total weight gives probabilities.
    families = identities = 0
    for k in (1,2,3):
        @lru_cache(None)
        def model(heads):
            if -1 in heads:
                index = heads.index(-1)
                left = model(heads[:index]+(0,)+heads[index+1:])
                right = model(heads[:index]+(1,)+heads[index+1:])
                w = index+1
                return tuple(tuple(left[i][j]+w*right[i][j] for j in V) for i in V)
            arcs = [(p[1-b],p[b]) for p,b in zip(pairs,heads)]
            original = min(cut(arcs,u) for u in st)
            arcs.extend((i,s) for i in V if i != s for _ in range(2))
            assert original == min(cut(arcs,u) for u in st)
            slack = [cut(arcs,u)-(k-1)*(s in u) for u in cuts]
            def feasible(i,j):
                return int(all(l >= (i in u)+(j in u) for l,u in zip(slack,cuts)))
            B = tuple(tuple(feasible(i,j) for j in V) for i in V)
            assert [B[t][t], B[s][t], B[s][s]] == [int(original >= h) for h in (k-1,k,k+1)]
            return B

        for heads in product((-1,0,1),repeat=6):
            A = model(heads)
            assert min(min(r) for r in A) >= A[s][s]
            for size in (2,3,4):
                for I in combinations(V,size):
                    assert (-1)**(size-1)*principal_minor(A,I) >= 0
            families += 1
            for idx,state in enumerate(heads):
                if state != -1:
                    continue
                u,v = pairs[idx]
                for flag,h in enumerate((u,v)):
                    B = model(heads[:idx]+(flag,)+heads[idx+1:])
                    # The parent's mass is (idx+2) times the child's mass.
                    for i in V:
                        assert B[i][u]+(idx+1)*B[i][v] == A[i][h]
                    if A[s][s]:
                        assert B[u][u]+2*(idx+1)*B[u][v]+(idx+1)**2*B[v][v] > 0
                    identities += 1
    print("Return-arc Hessians",families,"conditioned matrix identities",identities)


if __name__ == "__main__":
    assert __debug__
    all_digraphs()
    matrices()
