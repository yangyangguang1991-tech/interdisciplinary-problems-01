"""Direct evaluation of paired-coset counts and cyclic extremal layers."""
from itertools import product, combinations
from math import gcd, comb
def block(dim):
    pts = list(product(range(3), repeat=dim))
    base = [(0,), (1,), (2,)] if dim == 1 else [(0,0), (1,0), (0,1)]
    def idx(v, y):
        return pts.index(tuple((a-b)%3 for a,b in zip(v,y)))
    loc = [[idx(v,y) for v in base] for y in pts]
    out = [0]*3
    for g in product(range(3),repeat=len(pts)):
        for s in range(3):
            ways = 1
            for a,b,c in loc:
                ways *= 3 - len({(-g[a])%3, (-g[b])%3, (s-g[c])%3})
            out[s] += ways
    return out
def phi(n):
    return sum(gcd(j,n)==1 for j in range(1,n))
def predicted(n):
    m = (n-3)//2
    triples = sum(sum(t)==m for t in combinations(range(1,m),3))
    ans = n*phi(n)*(triples-(m%3==0))
    if n%3==0:
        q = n//3
        v = q*(q-4)*(q+1) if q%3 else q*q*(q-3)
        ans += phi(q)*v//2
    return ans
def layer(n):
    mask = (1<<n)-1
    ans = 0
    for t in combinations(range(n),(n-3)//2):
        a = sum(1<<j for j in t)
        ss = dd = 0
        for j in t:
            ss |= (a<<j)|(a>>(n-j))
            dd |= (a>>j)|(a<<(n-j))
            if (dd & mask)==mask:
                break
        ans += (ss&mask).bit_count()>(dd&mask).bit_count()
    return ans
for j,expected in [(1,[42,18,18]),(2,[15306]*3)]:
    ans = block(j)
    assert ans == expected
    print('dimension',j,ans)
for n in range(15,22,2):
    ans = layer(n)
    assert ans == predicted(n), (n,ans,predicted(n))
    print('order',n,'sets examined',comb(n,(n-3)//2),'passing',ans)
for n in range(18,102):
    if n%2:
        if n < 23:
            continue
        a = {0,3,5,7}|set(range(10,n-2,2))
    else:
        a = (set(range(n//2))-{3})|{n//2+3}
    sums = {(i+j)%n for i in a for j in a if i!=j}
    diffs = {(i-j)%n for i in a for j in a}
    assert len(a)==(n-3)//2 if n%2 else len(a)==n//2
    assert len(sums)>len(diffs)
    assert set(range(n))-sums==({6} if n%2 else set())
print('PASS restricted constructions through order 101')
