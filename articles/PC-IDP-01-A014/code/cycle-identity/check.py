"""Check the reduced cycle identity by summing spanning subgraphs."""
from fractions import Fraction as F
from itertools import product
from math import prod


def components(n, edges):
    lab = list(range(n))
    for x, y in edges:
        a, b = lab[x], lab[y]
        lab = [a if i == b else i for i in lab]
    return len(set(lab))


def check(r, v, q):
    n = r+3
    cycle = [(i, (i+1) % n) for i in range(n)]
    e, f = 0, r+1
    probes = [cycle[e], cycle[f]]
    middle = cycle[1:r+1]
    x = [F(i+1, n+3+i*i) for i in range(n)]
    table = {}
    for mask in range(4):
        fixed = [a for k, a in enumerate(probes) if (mask >> k) & 1]
        z = F(0)
        for m in range(1 << n):
            kept = [a for k, a in enumerate(cycle) if (m >> k) & 1]
            omitted = prod(x[k] for k in range(n) if not ((m >> k) & 1))
            for j in range(1 << r):
                internal = [a for k, a in enumerate(middle) if (j >> k) & 1]
                c = components(n, fixed+kept+internal)
                z += omitted * v**j.bit_count() * q**(c-1)
        table[mask] = z
    observed = table[0]*table[3] - table[1]*table[2]
    a = (1+q*x[-1])*prod(1+v+(v+q)*x[i] for i in range(1, r+1))
    b = prod(1+v+v*x[i] for i in range(1, r+1))
    predicted = (q-1)*a*b*x[e]*x[f]*(1+x[e])*(1+x[f])
    assert observed == predicted and all(z > 0 for z in table.values())
    return 4*(1 << (n+r))


if __name__ == "__main__":
    count = states = 0
    for r, v, q in product(range(1, 5), [F(1), F(2,3)], [F(0), F(1,3), F(1), F(5,4), F(3)]):
        states += check(r, v, q)
        count += 1
    print("PASS reduced cycle determinants", count, "tables", states, "states")
    print("Cluster weights 0, 1/3, 1, 5/4, 3. Distances 1 through 4.")
    print("Scope: contracted cycle only. No finite host search is implied.")
