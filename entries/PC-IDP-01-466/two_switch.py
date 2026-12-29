"""Independent integer cut checks for the path-pair reduction. Python 3.11+."""
from itertools import product
from math import comb, prod


def counts(n, fixed, bits):
    # Vertices 0,1 are the terminals. Each directed fixed arc has capacity c.
    cuts = []
    for side in range(1, 1 << n, 4):
        def crosses(i,j):
            return bool(side >> i & 1 and not (side >> j & 1))
        cost = sum(c for i,j,c in fixed if crosses(i,j))
        mask = sum(1 << e for e,(i,j,p) in enumerate(bits) if crosses(i,j))
        cuts.append((cost,mask))
    mass = [0]*(len(bits)+1)
    d = min(c for c,m in cuts)
    values = {}
    for state in range(1 << len(bits)):
        w = prod(p if state >> e & 1 else 7-p for e,(i,j,p) in enumerate(bits))
        y = min(c+(mask & state).bit_count() for c,mask in cuts)-d
        mass[y] += w
        values[state] = y
    for i in range(0,len(bits),2):
        both = 3 << i
        for state,y in values.items():
            if not (state & both):
                assert values[state | both] == y+1
    assert sum(mass)==7**len(bits)
    return mass


def compare(mass):
    # Find a dyadic trial parameter with lower first tail and higher next tail.
    m = len(mass)-1
    scale = 1 << 48
    denom = 7**m
    for k in range(1,m):
        a = sum(mass[k:])
        b = sum(mass[k+1:])
        if not b or a == denom:
            continue
        def larger(j,num,p):
            return denom*sum(comb(m,i)*p**i*(scale-p)**(m-i)
                              for i in range(j,m+1)) >= num*scale**m
        lo,hi = 0,scale
        while hi-lo>1:
            mid = (hi+lo)//2
            if larger(k,a,mid):
                hi = mid
            else:
                lo = mid
        assert not larger(k,a,lo) and larger(k+1,b,lo)


def main():
    for h in range(4,8):
        n = h+2
        v = list(range(2,n))
        edges = []
        for i in v:
            edges += [(0,i,1+(3*i+1)%6),(i,1,1+(5*i+2)%6)]
        fixed = [(i,j,1+(i+j)%2) for i,j in zip(v,v[1:]+v[:1])]
        fixed += [(0,2,1),(v[-1],1,1),(3,v[-1],1)]
        mass = counts(n,fixed,edges)
        compare(mass)
        print("Random arcs",2*h,"states",4**h,"gain masses over",7**(2*h),mass)
    print("Exact finite checks only.")


if __name__ == "__main__":
    main()
