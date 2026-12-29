"""Exact rational checks of the single conditioning inequality in Stability.md."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

def check(n, edges):
    # Source 0, sink 1. Two deterministic return arcs per non-source
    # vertex make all cuts excluding 0 and 1 automatic for the extra pair.
    sides = [{0}|{i for i in range(2,n) if b >> (i-2) & 1}
             for b in range(1 << (n-2))]
    size = len(edges)
    results = []
    for bits in product((0,1), repeat=size):
        prob = prod(p if bit else 7-p for bit,(_,_,p) in zip(bits,edges))
        arcs = [(u,v) if bit else (v,u) for bit,(u,v,p) in zip(bits,edges)]
        capacities = [sum(i in side and j not in side for i,j in arcs) for side in sides]
        K = min(capacities)
        # For i,j demands we may send Kij additional source units.
        Kij = [[min(c - (i in s) - (j in s) for c,s in zip(capacities,sides))
                for j in range(n)] for i in range(n)]
        results.append((bits,prob,K,Kij))
    checked = nontrivial = 0
    for k in range(1,size+1):
        def hessian(events):
            weight = sum(p for _,p,_,_ in events)
            H = [[F(sum(p for _,p,_,M in events if M[i][j] >= k-1),weight)
                  for j in range(n)] for i in range(n)]
            for i in range(3):
                assert H[i//2][(i+1)//2] == F(sum(p for _,p,K,_ in events if K >= k+1-i), weight)
            return H
        H = hessian(results)
        a,b,c = H[1][1],H[0][1],H[0][0]
        D = b*b-a*c
        assert D >= 0
        if b and c < 1:
            assert D > 0
        if not c:
            continue
        if c < 1:
            nontrivial += 1
        r = b/a
        for h,(i,j,p) in enumerate(edges):
            if p in (0,7):continue
            total = F()
            for bit,l in enumerate((i,j)):
                Hc = hessian([row for row in results if row[0][h] == bit])
                for vertex in range(n):
                    assert Hc[vertex][i]*(7-p)+Hc[vertex][j]*p == 7*H[vertex][l]
                al,bl,cl = Hc[1][1],Hc[0][1],Hc[0][0]
                gap = bl*bl-al*cl
                assert gap >= 0
                total += F(p if bit else 7-p,7)*max(gap,(bl-r*al)**2)
            assert total*c*c <= 4*D
            checked += 1
    return nontrivial,checked

def main():
    simple = list(combinations(range(4),2))
    cases = useful = tests = 0
    for active in product(range(2),repeat=6):
        graph = [(u,v,i+1) for i,((u,v),b) in enumerate(zip(simple,active)) if b]
        a,b = check(4,graph)
        useful += a
        tests += b
        cases += 1
    for g in [[(0,1,0),(0,1,7),(0,1,3),(1,2,1),(2,0,2),(0,2,4),(2,1,6)],
              [(0,2,7),(2,3,4),(3,1,7),(0,1,1),(0,1,6)],
              [(0,1,3)]*8,[(0,1,7)]*4+[(0,1,5)]*4]:
        a,b = check(max(max(x,y) for x,y,p in g)+1,g)
        useful += a
        tests += b
        cases += 1
    print("Networks",cases,"nontrivial tail indices",useful,"one-step checks",tests)
    print("Finite checks only. The proof is independent of this computation.")


if __name__ == "__main__":
    main()
