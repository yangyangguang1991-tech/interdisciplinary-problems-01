from fractions import Fraction as Q
from itertools import combinations, product

n = 5
bits = [1 << i for i in range(n)]
pairs = list(combinations(bits, 2))
V = (1 << n) - 1
trials = strict = 0
for flags in range(1 << len(pairs)):
    edges = [e for j,e in enumerate(pairs) if flags >> j & 1]
    degree = max(sum(i in e for e in edges) for i in bits)
    ell = Q(4**degree - 1, 4**degree + 1)
    p = 1 - ell**2
    Z, G, conn, power = {}, {}, {}, {}
    for U in range(V+1):
        sites = [i for i in bits if i & U]
        E = [(i,j) for i,j in edges if i & U and j & U]
        power[U] = len(E)
        z = 0
        spin = {(i,j):0 for i in sites for j in sites}
        for signs in product((-1,1),repeat=len(sites)):
            s = dict(zip(sites, signs))
            w = 4**sum(s[i] == s[j] for i,j in E)
            z += w
            for i,j in spin:
                spin[i,j] += w*s[i]*s[j]
        Z[U] = z*z
        G[U] = {ij:Q(v,z) for ij,v in spin.items()}
        c = sum(spin.values()) * z
        T = (U - 1) & U
        while T:
            c -= conn[T]*Z[U^T]*4**(power[U]-power[T]-power[U^T])
            T = (T - 1) & U
        assert c >= 0
        conn[U] = c

    for a,b in pairs:
        g = G[V][a,b]
        h = lambda k: sum(G[V][i,k] for i in bits)
        upper = 2*g*h(a)*h(b)/(1+g)
        M = Q(sum(conn[T]*Z[V^T]*4**(power[V]-power[T]-power[V^T])
                  for T in range(V+1) if T & a and T & b), Z[V])
        H = V^a^b
        singleton = 0
        extra = 0
        for k in bits:
            if not k & H:
                continue
            loss = (g-G[V^k][a,b])**2 / (1-g*g)
            row = [G[H][i,k] for i in bits if i & H]
            singleton += p*loss
            extra = max(extra,p*p*loss*(sum(row)**2-sum(x*x for x in row)))
        assert 0 <= M <= upper - singleton - extra
        strict += int(extra > 0)
        trials += 1
print(trials, strict)
