"""Exact tests of the block and single-current estimates on finite graphs."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import product


def test(name, count, edge_list):
    all_sites = (1 << count) - 1
    bits = tuple(1 << i for i in range(count))
    # Edge data (i,j,k) set tanh(J_ij/2) to 1/k. After multiplication
    # by k*k-1 the weights for zero, positive even and odd are as below.
    edges = [(bits[i] | bits[j], (k*k-1, 2, 2*k)) for i,j,k in edge_list]

    @lru_cache(None)
    def currents(sites):
        active = [(e, ws) for e,ws in edges if e & sites == e]
        out = defaultdict(lambda: defaultdict(int))
        for pattern in product(range(3),repeat=len(active)):
            occupied = boundary = 0
            weight = 1
            for j,(e,ws) in zip(pattern,active):
                weight *= ws[j]
                if j:
                    occupied |= 1 << edges.index((e,ws))
                if j == 2:
                    boundary ^= e
            out[boundary][occupied] += weight
        return out

    @lru_cache(None)
    def component(b, occupied):
        while True:
            old = b
            for j,(e,_) in enumerate(edges):
                if occupied & (1 << j) and b & e:
                    b |= e
            if old == b:
                return b

    @lru_cache(None)
    def spin(sites, parity):
        a = currents(sites)
        return F(sum(a[parity].values()),sum(a[0].values()))

    def pair(i,j,sites=all_sites):
        if not (sites & i and sites & j):
            return F(0)
        return spin(sites, i ^ j)

    current = currents(all_sites)
    vac = current[0]
    Z = sum(vac.values())
    two_vac = defaultdict(int)
    for s,weight in vac.items():
        for t,weight2 in vac.items():
            two_vac[s | t] += weight*weight2

    @lru_cache(None)
    def hits(v,T):
        return F(sum(w for s,w in two_vac.items() if component(v,s) & T),Z**2)

    for v,z,w in product(bits,repeat=3):
        both = sum(weight for s,weight in two_vac.items()
                   if component(v,s) & z and component(v,s) & w)
        assert hits(v,z) == pair(v,z)**2
        assert F(both,Z**2) <= 2*pair(v,z)*pair(v,w)*pair(z,w)

    checked = 0
    for u in product(range(3),repeat=count):
        if not sum(u):
            continue
        # Homogeneous estimates allow arbitrary nonnegative block weights.
        f = dict(zip(bits,u))
        h = {v:sum(f[z]*pair(v,z) for z in bits) for v in bits}

        def a(sites):
            return sum(f[i]*f[j]*pair(i,j,sites) for i,j in product(bits,repeat=2))

        aa = a(all_sites)
        fourth = sum(f[i]*f[j]*f[k]*f[l]*spin(all_sites,i^j^k^l)
                     for i,j,k,l in product(bits,repeat=4))
        block = defaultdict(int)
        for i,j in product(bits,repeat=2):
            for s,weight in current[i^j].items():
                block[component(i,s)] += weight*f[i]*f[j]
        assert sum(block.values()) == aa*Z
        loss = sum(w*(aa-a(all_sites ^ T)) for T,w in block.items())/Z
        assert 0 <= 3*aa*aa-fourth <= 3*loss
        for v in bits:
            visits = sum(w*hits(v,T) for T,w in block.items())/Z
            assert visits <= 2*h[v]*h[v]
        checked += 1
    print(name, "blocks",checked, "vacuum triples",count**3, "passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    test("Triangle",3,[(0,1,2),(1,2,3),(2,0,5)])
    test("Path",4,[(0,1,2),(1,2,3),(2,3,4)])
    test("Disconnected",4,[(0,1,2),(2,3,7)])
    test("Tetrahedron",4,[(0,1,2),(1,2,3),(2,3,4),(3,0,2),(1,3,5),(0,2,7)])
