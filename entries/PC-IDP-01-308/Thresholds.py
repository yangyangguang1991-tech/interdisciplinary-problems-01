"""Independent integer checks for the one-edge and fifteen-edge thresholds.

Run with Python 3.11 or later, assertions enabled. The graph and the
positive-covariance mechanism are due to Heng Guo, Hexagon 2611.01368v1.
The determinant orientation below is opposite to the covariance sign.
"""
from collections import defaultdict
from itertools import accumulate
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run without -O")

# Keep every edge mask even when grouping by equal exponents. Mixed partial
# derivatives depend on which two edges, not just how many, were selected.
groups = [[(i, j) for i in (0, 1) for j in (3, 4, 5)],
          [(2, 3), (2, 4), (2, 5)], [(0, 6), (1, 6)], [(2, 6)],
          [(3, 7), (4, 7), (5, 7)]]
edges = sum(groups, [])
masks = [sum(1 << edges.index(e) for e in g) for g in groups]
rows = [defaultdict(list) for _ in range(4)]
for mask in range(1 << len(edges)):
    # Compute transitive closure of the unforced subgraph by bit sets.
    reach = [1 << i for i in range(8)]
    for i, (u, v) in enumerate(edges):
        if mask & (1 << i):
            reach[u] |= 1 << v
            reach[v] |= 1 << u
    for j in range(8):
        for i in range(8):
            if reach[i] & (1 << j):
                reach[i] |= reach[j]
    d = len(set(reach)) - 1
    a = {reach[0], reach[1]}
    b = {reach[6], reach[7]}
    x, y = len(a)-1, len(b)-1
    counts = tuple((mask & m).bit_count() for m in masks)
    for row, k in zip(rows, (d, d-x, d-y, d-x-y+int(a == b and x == 1))):
        assert 0 <= k <= 7
        row[k, counts].append(mask)
assert list(map(len, rows)) == [900, 860, 956, 895]
assert all(sum(map(len, row.values())) == 32768 for row in rows)


def weight(p, den, powers):
    return den**(15-sum(powers)) * prod(x**i for x, i in zip(p, powers))


def cumulative(p, den):
    z = [[0]*8 for _ in rows]
    for r, row in enumerate(rows):
        for (k, powers), members in row.items():
            z[r][k] += len(members)*weight(p, den, powers)

    def terms(i, j):
        out = [0]*15
        for a in range(8):
            for b in range(8):
                out[a+b] += z[i][a]*z[j][b]
        return list(accumulate(out))

    a, b = terms(1, 2), terms(0, 3)
    assert a[-1] == b[-1]
    return a[:-1], b[:-1]


def signs(a):
    return "".join("+" if t > 0 else "-" if t < 0 else "0" for t in a)


def evaluate(p, t):
    return sum(v*t**i*(10**21)**(13-i) for i, v in enumerate(p))


def line(y):
    a, b = cumulative((3361440, 7829674, 53583, y, 119260), 10**8)
    return [u-v for u, v in zip(a, b)]


c0, f1, f2, fixed = map(line, [0, 1, 2, 1531163])
twice = [u-2*v+w for u, v, w in zip(f2, f1, c0)]
assert not any(t % 2 for t in twice)
c2 = [t//2 for t in twice]
c1 = [u-v-w for u, v, w in zip(f1, c0, c2)]
assert list(map(signs, (c2, c1, c0, fixed))) == [
    "++++++++000000", "-++++++++00000", "++++++++++0000", "-+++++++++0000"]
assert fixed == [x*1531163**2+y*1531163+z for x, y, z in zip(c2, c1, c0)]
assert evaluate(fixed, 11207554721195722) < 0 < evaluate(fixed, 11207554721195723)
line_hi = 11207554721208726
for t, s in [(line_hi-1, -1), (line_hi, 1)]:
    a, b, c = [evaluate(p, t) for p in (c2, c1, c0)]
    assert a > 0 and c > 0 and b < 0 and s*(4*a*c-b*b) > 0

coarse = (33614465914836266, 78296897532411714, 535832704078626,
          15311663888535275, 1192598373591152)
a, b = cumulative(coarse, 10**18)
lo = 11207554721383137
assert lo-line_hi == 174411
assert signs([u-v for u, v in zip(a, b)]) == "-+++++++++0000"
for r in [10**10, 10**25]:
    low = [(r-1)**30*u-(r+1)**30*v for u, v in zip(a, b)]
    high = [(r+1)**30*u-(r-1)**30*v for u, v in zip(a, b)]
    assert high[0] < 0 < sum(low)
    assert min(accumulate(i*low[i] for i in range(1, 14))) > 0
    if r == 10**25:
        assert evaluate(high, lo) < 0 < evaluate(low, lo+1)
print("Fixed, one-edge and grouped thresholds checked. Scaled gap exceeds", lo-line_hi)

p = (33614465914836256300134787475277872732557753593545814885613,
     78296897532411693214894503646381736211475516844414557534245,
     535832704078625425074724326043784942997505175409875535617,
     15311663888535274817547071413011987695972792443042198907014,
     1192598373591151447045168479110504724630759850540234573906)
q = 11207554721383137849521847106919680349533455339566168156
den = 10**60
assert all(abs(x-y*10**42)*10**14 < x for x, y in zip(p, coarse))


def derivatives(row):
    # Direct ordinary relative derivatives. Each individual row is
    # multiaffine, so its pure second coordinate derivatives vanish.
    val = dy = 0
    grad = [0]*15
    hess = [[0]*15 for _ in grad]
    for (k, powers), members in row.items():
        w = weight(p, den, powers) * q**k * den**(7-k)
        val += w*len(members)
        dy += k*w*len(members)
        bits = [0]*15
        for pos, mask in enumerate(members):
            while mask:
                bit = mask & -mask
                bits[bit.bit_length()-1] |= 1 << pos
                mask ^= bit
        for i, bi in enumerate(bits):
            grad[i] += bi.bit_count()*w
            for j in range(i):
                hess[i][j] += (bi & bits[j]).bit_count()*w
    return val, dy, grad, hess


jets = list(map(derivatives, rows))


def multiply(r, t):
    x, u, a, g = jets[r]
    y, v, b, h = jets[t]
    d = [ai*y+bi*x for ai, bi in zip(a, b)]
    def mixed(i, j):
        return g[i][j]*y+h[i][j]*x+a[i]*b[j]+b[i]*a[j]
    return x*y, x*v+y*u, d, [[mixed(max(i,j), min(i,j)) for j in range(15)]
                              for i in range(15)]


x, u, a, g = multiply(1, 2)
y, v, b, h = multiply(0, 3)
S = x+y
assert abs(x-y)*den < S
assert all(abs(i-j)*den < S for i, j in zip(a, b))
assert 4*S < (u-v)*10**7 < 5*S
B = [[(g[i][j]-h[i][j])*10**8-4*S*(i == j) for j in range(15)] for i in range(15)]
scale = gcd(*(x for row in B for x in row))
B = [[x//scale for x in row] for row in B]
prev = 1
for k in range(15):
    pivot = B[k][k]
    assert pivot > 0
    for i in range(k+1, 15):
        for j in range(k+1, i+1):
            B[i][j], rem = divmod(B[i][j]*pivot-B[i][k]*B[j][k], prev)
            assert rem == 0
    prev = pivot
assert 15*4*45 < 3*10**3
assert 14*45 < 10**4
assert 44*10**11 < 45*(10**11-44)
assert 15*(1+2*45*3*10**6)**2 < (2*10**9)**2
assert 3*39-100 == 17
N = 112075547213831378495218471069196803495334553395661681
assert q == 100*N+56 and 3*q < 34*10**54
assert N*100*10**54 < q*(10**54-3) < q*(10**54+3) < (N+1)*100*10**54
print("All 15 pivots positive. Enlarged box radius 1e-11.")
print("Strict bracket at scale 10^58", N, N+1)
