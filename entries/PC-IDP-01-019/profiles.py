"""Decide convergence of the ratio for two fixed odd-part lists."""
from fractions import Fraction as F
from itertools import product
import sys


def core(word):
    if any(v < 1 or v % 2 == 0 for v in word):
        raise ValueError("Odd parts must be positive odd integers")
    c = sum((v-1) << j for j,v in enumerate(word))
    starts = {0}
    for j,v in enumerate(word):
        starts |= {s+(v<<j) for s in starts}
    step = 1 << len(word)
    assert len(starts) == step and len({s%step for s in starts}) == step
    small = {x for s in starts for x in range(s,c,step)}
    gaps = [j for j in range(c) if any(j+x<c and j+x not in small for x in small)]
    r = [1]+[0]*c
    for g in gaps:
        r[g] -= 1
        r[g+1] += 1
    assert r[0] == r[-1] == 1 and c == 2*(c-len(small))
    return r, len(gaps) == c//2


def solve(rows,n):
    pivot = {}
    for row in rows:
        row = list(map(F,row))
        for j,v in pivot.items():
            if row[j]:
                row = [a-row[j]*b for a,b in zip(row,v)]
        i = next((j for j in range(n) if row[j]),None)
        if i is None:
            if row[-1]:
                return None
        else:
            pivot[i] = [x/row[i] for x in row]
    x = [F(0)]*n
    for j,row in reversed(list(pivot.items())):
        x[j] = row[-1]-sum(a*b for a,b in zip(row,x))
    return x


def mul(*polys):
    ans = [1]
    for p in polys:
        out = [0]*(len(ans)+len(p)-1)
        for i,s in enumerate(ans):
            for j,t in enumerate(p):
                out[i+j] += s*t
        ans = out
    while len(ans)>1 and not ans[-1]:
        ans.pop()
    return ans


def double(p):
    return [x for a in p for x in (a,0)]


def endpoint(p):
    order = 0
    while not sum(p):
        assert len(p)>1
        q = [p[0]]
        for k in p[1:-1]:
            q.append(q[-1]+k)
        p = q
        order += 1
    return order,sum(p)


def ratio(first,second):
    u,v = core(first)[0],core(second)[0]
    d = max(len(u),len(v))-1  # a valid degree bound even without cancellation
    h = [F(1)]
    for k in range(1,2*d+1):
        h.append(sum(u[i]*h[(k-i)//2] for i in range(k%2,min(k+1,len(u)),2))
                 -sum(v[i]*h[k-i] for i in range(1,min(k+1,len(v)))))
    tail = solve([[h[k-j] for j in range(1,d+1)]+[-h[k]]
                  for k in range(d+1,2*d+1)],d)
    if tail is None:
        return None
    q = [F(1)]+tail
    p = [sum(h[k-i]*q[i] for i in range(k+1)) for k in range(d+1)]
    if mul(u,q,double(p))!=mul(v,p,double(q)):
        return None
    kp,a = endpoint(p)
    kq,b = endpoint(q)
    if kp!=kq or a*b<=0:
        return None
    return F(a)/F(b)


def tests():
    from math import prod
    words=[()]+[w for n in range(1,4) for w in product((1,3,5,7),repeat=n)
                if w[-1]!=1 and sum((v-1)<<j for j,v in enumerate(w))<=12]
    same=0
    for word in words:
        expected = F(1,prod(word)) if core(word)[1] else None
        assert ratio(word,()) == expected
    for x,y in product(words,repeat=2):
        a,b=ratio(x,y),ratio(y,x)
        assert (a is None)==(b is None)
        if a is not None:
            assert a*b==1
            same+=1
        if x==y:
            assert a==1
    print('Words',len(words),'ordered pairs',len(words)**2,'convergent',same)
    for w in [(3,), (1,3),(3,3),(5,3)]:
        print(w,ratio(w,()))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    if len(sys.argv)==1:
        tests()
    elif len(sys.argv)==3:
        def parse(s):
            return () if s=='-' else tuple(map(int,s.split(',')))
        val = ratio(parse(sys.argv[1]),parse(sys.argv[2]))
        print(val if val is not None else 'No limit')
    else:
        raise SystemExit("Supply two comma-separated lists, or - for the empty word.")
