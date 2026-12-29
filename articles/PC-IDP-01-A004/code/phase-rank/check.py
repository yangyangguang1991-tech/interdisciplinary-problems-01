"""Finite rank check for phase restrictions in dimensions 3, 9, 27 and 81.
All ranks below are over the full indicated field."""
from itertools import product
from collections import Counter

def check(n, low):
    q = 3**n
    def digits(x):
        return [(x//3**i)%3 for i in range(n)]
    def code(u):
        return sum((t%3)*3**i for i,t in enumerate(u))
    def add(x,y):
        return code(a+b for a,b in zip(digits(x),digits(y)))
    def mul(x,y):
        c = [0]*(2*n-1)
        for i,a in enumerate(digits(x)):
            for j,b in enumerate(digits(y)):
                c[i+j] += a*b
        for i in reversed(range(n,2*n-1)):
            for j,v in enumerate(low):
                c[i-n+j] -= c[i]*v
        return code(c[:n])
    A = [[add(i,j) for j in range(q)] for i in range(q)]
    M = [[mul(i,j) for j in range(q)] for i in range(q)]
    inv = [0]+[M[j].index(1) for j in range(1,q)]
    neg = [A[j].index(0) for j in range(q)]
    T = []
    for x in range(q):
        s = [1]
        for _ in range(q-1):
            s.append(M[x][s[-1]])
        T.append(s)

    def rank(rows):
        pivots = {}
        for row in rows:
            for i in range(len(row)):
                a = row[i]
                if not a:
                    continue
                if i not in pivots:
                    pivots[i] = [M[inv[a]][e] for e in row]
                    break
                row = [A[e][M[neg[a]][b]] for e,b in zip(row,pivots[i])]
        return len(pivots)

    def value(x,c):
        a,b,d,e = 1,0,0,1
        for i in range(n):
            u,v = T[x][3**i],T[c][3**i]
            a,b,d,e = A[M[u][a]][M[v][d]],A[M[u][b]][M[v][e]],a,b
        return A[a][e]

    basis = [j for j in range(q) if digits(j).count(2)<=1]
    tests = [0]+[a*3**j for a in [1,2] for j in range(n)]
    summary = Counter()
    for c in range(1,q):
        if T[neg[c]][(q-1)//2]!=2:
            continue
        Z = [x for x in range(q) if value(x,c)==0]
        S = [x for x in range(q) if x not in Z]
        assert len(S)==(q+1)//2
        dim = len(basis)-rank([[T[x][j] for j in basis] for x in Z])
        span = rank([[T[x][j] for x in S] for j in tests])
        assert span==dim,(q,c,dim,span)
        # Full image of all trace phases on S, as an independent descent check.
        def trace(x):
            y = 0
            for j in range(n):
                y = A[y][T[x][3**j]]
            assert y in [0,1,2]
            return y
        rows = [[1]*len(S)]
        for j in range(n):
            for h in [1,2]:
                rows.append([trace(M[3**j][T[x][h]]) for x in S])
        assert rank(rows)==dim
        summary[dim] += 1
    print(q,'field modulus lower coefficients',low,'dimension counts',dict(sorted(summary.items())))
    assert sum(summary.values())==(q-1)//2
for n,coefs in [(1,[1]),(2,[1,0]),(3,[1,2,0]),(4,[2,1,0,0])]:
    check(n,coefs)
