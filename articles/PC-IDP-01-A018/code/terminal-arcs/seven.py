"""Exact four-block certificate. Python 3.11+, standard library, assertions on."""
from itertools import permutations
from collections import defaultdict
from math import comb

BITS = (1, 2, 4, 8)
P = (3, 5, 6, 9, 10, 12)
ALL = (1 << 16) - 1
IDS = range(16)
BALL = [sum(1 << (i ^ j) for j in (0, *BITS)) for i in IDS]
FLAT = [[sum(1 << x for x in IDS if not ((i ^ x) & j)) for j in P] for i in IDS]


def compatible(b):
    return sum(1 << i for i in IDS if not b & BALL[i]
               and any(not b & t for t in FLAT[i]))


def members(mask):
    return (i for i in IDS if mask >> i & 1)


def representatives():
    maps = [[1 << (h ^ sum(p[k] for k in range(4) if (i >> k) & 1))
             for i in IDS] for p in permutations(BITS) for h in IDS]
    seen = set()
    for b in range(1, ALL):
        if b in seen:
            continue
        a = compatible(b)
        if not a:
            continue
        if any(compatible(b | 1 << i) == a for i in members(ALL ^ b)):
            continue
        orbit = {sum(p[i] for i in members(b)) for p in maps}
        assert b == min(orbit)
        seen.update(orbit)
        yield b, a, any(all(not b & FLAT[i][j] for i in members(a))
                        for j in range(6))


def prod2(u, v):
    ans = defaultdict(int)
    for i, a in u.items():
        for j, b in v.items():
            ans[i + j] += a * b
    return ans


def times(*v):
    ans = v[0]
    for w in v[1:]:
        ans = prod2(ans, w)
    return ans


def combine(*pairs):
    ans = defaultdict(int)
    for k, poly in pairs:
        for i, a in poly.items():
            ans[i] += k * a
    return ans


def singleton():
    lhs = times(*([{0:1, 1:6}]*3 + [{0:1, 1:1}]*6))
    rhs = times(*[{0:4, 1:24, 2:15}]*4)
    diff = combine((256,lhs), (-1,rhs))
    assert min(diff.values()) >= 0 and max(diff) == 9
    print('Singleton polynomial', *(diff[i] for i in range(10)))


def certificate(a, b):
    # One hexadecimal digit per exponent. Total degree per coordinate <= 8.
    def weight(mask):
        return {sum(16**j for j in range(4) if i>>j & 1):1 for i in members(mask)}
    u, v, w = map(weight, (a, b, ALL ^ a ^ b))
    h = combine((1000, times(w,w,v,v)), (288, times(w,w,w,v)), (42, times(w,w,w,w)))
    return combine((3200000, times(w,w,w,v,v,v,v,v)),
                   (3, times(h,h)), (-27000000, times(u,u,v,v,v,v,v,v)))


def sector(poly, mask):
    # Reflect the low-odds variables and translate each variable by one.
    for w in BITS:
        power = 16**(w.bit_length()-1)
        out = defaultdict(int)
        for i, a in poly.items():
            e = (i//power)%16
            assert e <= 8
            n = e if mask & w else 8-e
            for j in range(n+1):
                out[i + (j-e)*power] += a*comb(n,j)
        poly = out
    return poly


def check():
    singleton()
    cases = list(representatives())
    special = [(b,a) for b,a,single in cases if not single]
    print('Maximal classes', len(cases), 'common pair', len(cases)-len(special))
    print('Other representatives', *(b for b,a in special))
    assert len(cases)==25 and [b for b,a in special]==[1,22,279,384,386,390,407,1633]
    passed = squares = 0
    for b,a in special:
        if b in (1,279):
            if b==1:
                assert a==sum(1<<i for i in IDS if i.bit_count()>=2)
            else:
                assert b==sum(1<<i for i in IDS if i.bit_count()<=1)
                assert a==sum(1<<i for i in IDS if i.bit_count()>=3)
            continue
        poly = certificate(a,b)
        for mask in IDS:
            d = sector(poly,mask)
            bad = sorted(i for i,t in d.items() if t<0)
            if bad:
                assert (b,mask)==(407,0)
                assert bad == [0x6668,0x6677,0x6686,0x6767,0x6776,0x6866]
                for i in bad:
                    t = -d[i]
                    power = next(v for v in (1,16,256) if (i//v)%16 in (6,7)
                                 and (i//v)%16==(6 if t==7800000 else 7))
                    diff = 4096-power
                    assert t in (6000000,7800000)
                    for k in [i+diff,i-diff]:
                        assert d[k]>=t//2
                        d[k]-=t//2
                    d[i]=0
                    squares+=1
                    print('Square',hex(i),hex(i+diff),hex(i-diff),t//2)
            assert min(d.values())>=0
            passed+=1
    assert passed==96 and squares==6
    print('Sectors',passed,'squares',squares)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    check()
