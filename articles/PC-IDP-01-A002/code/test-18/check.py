"""Exact twice-odd enumeration and independent checks. Python 3.10+."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from math import comb, factorial, gcd


def clean(pairs):
    out = []
    for c,b in pairs:
        if c < 0 or (c == 0 and b):
            return None
        if c:
            out.append((c,b))
    return tuple(sorted(out))


@cache
def edges(state):
    S,post,seen = state
    p = sum(c for c,b in S)
    assert all(0 < c <= p for c,b in S)
    cap = min(c for c,b in S if c%2)
    choices = []
    for d in range(1,cap+1,2):
        for e in range(1 if post else 2):
            T = clean(((c+sgn*(c%2)*d)//2,b^(e*(c%2)))
                      for c,b in S for sgn in (-1,1))
            if T is not None:
                choices.append((((d,e),), (T,post,seen or bool(e))))
    if seen and not post:
        for A in range(1,p+1,2):
            for B in range(1,p+1,2):
                T = clean(((c+(i-(i^b^(c%2)))*A+(j-(j^b))*B)//2,0)
                    for c,b in S for i in (0,1) for j in (0,1))
                if T is not None:
                    choices.append((((A,0),(B,1)), (T,True,True)))
    return choices


def endings(state):
    S,post,seen = state
    if post:
        yield 0
    elif seen:
        yield from range(1,1+min(c for c,b in S if b))


def start(p):
    return (((p,0),),False,False)


def letter(weights):
    return next((d for d,e in weights if not e),0)


def paths(p,h):
    def visit(state,left,prefix):
        if not left:
            for B in endings(state):
                yield prefix,B
            return
        for weights,new in edges(state):
            yield from visit(new,left-1,prefix+(weights,))
    yield from visit(start(p),h,())


def runstep(last,run,v,m):
    n = min(run+1,m) if last == v and v else int(v != 0)
    return v,n,int(n < m)


def contracted(p,m,odd=False):
    # (base word length, number of unbounded loops, lost marks) -> count
    @cache
    def visit(state,last,run):
        result = Counter()
        stops = len(list(endings(state)))
        if stops:
            loss,x,y = 0,last,run
            for _ in range(m):
                x,y,bad = runstep(x,y,1,m)
                loss += bad
            result[m,0,loss] += stops
        loop = 0
        for weights,new in edges(state):
            x,y,bad = runstep(last,run,letter(weights),m)
            if (new,x,y)==(state,last,run):
                assert not bad
                loop += 1
            else:
                for (N,r,loss),count in visit(new,x,y).items():
                    result[N+1,r,loss+bad] += count
        assert loop <= 1
        return {(N,r+loop,loss):cnt for (N,r,loss),cnt in result.items()}
    return visit((((p,0),),True,True) if odd else start(p),p,m-1)


def polynomial(p,m,odd=False):
    data = contracted(p,m,odd)
    numer = defaultdict(Counter)
    for (N,r,loss),cnt in data.items():
        if not r:
            continue
        # count * binomial(k-N+r-1, r-1)
        coeff = [F(cnt,factorial(r-1))]
        for j in range(1,r):
            coeff = [(j-N)*a+b for a,b in zip(coeff+[0],[0]+coeff)]
        for j,c in enumerate(coeff):
            numer[loss][j] += c
    ans = Counter()
    for loss,cs in numer.items():
        for i in range(max(cs),0,-1):
            ans[i-1] += cs[i]
            cs[i-1] += loss*cs[i]
        assert cs[0] == 0,(p,m,loss,cs[0])
    return tuple(ans[j] for j in range(1+max(ans,default=-1))),data


def physical(p,m,words,B):
    h = len(words)
    D,M = 2**h,2**(h+m)+p
    def lift(a,b):
        x = a*pow(D,-1,M)%M
        return x + ((x%2)^b)*M
    A = [lift(d<<i,e) for i,w in enumerate(words) for d,e in w]
    A += [lift(D<<i,0) for i in range(m)]
    if B:
        A.append(lift(D*B,1))
    return tuple(sorted(min(x,2*M-x) for x in A))


def fold(a,m):
    return min(a%m,-a%m)


def legal(A,N):
    mask,bits = (1<<N)-1,1
    for x in A:
        moved = ((bits<<x)&mask) | (bits>>(N-x))
        if moved & bits:
            return False
        bits |= moved
    return True


def marks(A,M,m):
    E = {fold(a,M) for a in A if not a%2}
    return sum(gcd(x,M)==1 and all(fold(x<<i,M) in E for i in range(m))
               for x in E)


def check(p,m,h):
    k = m+h
    M = 2**k+p
    output = set()
    hist = Counter()
    for word,B in paths(p,h):
        A = physical(p,m,word,B)
        assert len(A)==k+1 and M not in A and legal(A,2*M)
        assert sum(a%2 for a in A)>=2 and A not in output
        output.add(A)
        loss,x,y = 0,p,m-1
        for v in [letter(w) for w in word]+[1]*m:
            x,y,bad = runstep(x,y,v,m)
            loss += bad
        assert marks(A,M,m)==k-loss
        hist[loss] += 1
    expected = Counter()
    for (N,r,loss),cnt in contracted(p,m).items():
        if k>=N:
            expected[loss] += cnt*(comb(k-N+r-1,r-1) if r else int(k==N))
    assert expected==hist
    # Re-mark every list from each eligible unit, preserving parity.
    for A in output:
        E = {fold(a,M) for a in A if not a%2}
        images = set()
        for x in E:
            if gcd(x,M)>1 or not all(fold(x<<i,M) in E for i in range(m)):
                continue
            inv = pow(x,-1,M)
            inv += M*(1-inv%2)
            B = tuple(sorted(fold(a*inv,2*M) for a in A))
            assert B in output
            images.add(B)
        assert len(images)==marks(A,M,m)
    return output


def direct(p,m,h):
    # Unordered folded residues with the marked even run, no carry criterion.
    M = (1<<(m+h))+p
    N = 2*M
    fixed = tuple([M-1]+[1<<i for i in range(1,m)])
    mask = (1<<N)-1
    def add(bits,x):
        shift = ((bits<<x)&mask) | (bits>>(N-x))
        return 0 if shift&bits else bits|shift
    # Every same-parity difference is a forward distance j*2**m+q, q<=p.
    # Each twice-odd value is a sum of two such distances using another odd.
    gaps = {(j<<m)+q for j in range(1<<h) for q in range(p+1)}
    pairs = {(x+y)%M for x in gaps for y in gaps}
    candidates = [x for x in range(1,M) if
                  (2*x%M in pairs if x%2 else x in gaps)]
    def visit(bits,lo,rest):
        if len(rest)==h+1:
            if sum(x%2 for x in rest)>=2:
                yield tuple(sorted(rest+fixed))
            return
        for x in candidates:
            if x < lo:
                continue
            more = add(bits,x)
            if more:
                yield from visit(more,x+1,rest+(x,))
    bits = 1
    for x in fixed:
        bits = add(bits,x)
    return set(visit(bits,1,()))


def check_leading(p,P,Q):
    primes = Counter()
    a = p
    for q in range(3,p+1,2):
        while a%q==0:
            primes[q] += 1
            a //= q
    c,z = F(1),F(0)
    for q,e in primes.items():
        m = (100*q).bit_length()
        cq, = polynomial(q,m,True)[0]
        zq, = polynomial(q,m)[0]
        c *= cq**e/factorial(e)
        z += e*zq/cq
    assert len(P)==len(Q)==sum(primes.values())
    assert P[-1]==c and Q[-1]==c*z
    for k in (80,101):
        for odd,poly in [(False,Q),(True,P)]:
            data = contracted(p,(100*p).bit_length(),odd)
            assert all(k > N for N,r,b in data)
            value = sum(F(cnt*comb(k-N+r-1,r-1),k-b)
                        for (N,r,b),cnt in data.items() if r)
            assert value == sum(c*k**i for i,c in enumerate(poly))
            if not odd:
                assert value.denominator == 1


if __name__ == '__main__':
    for p in [1,3,5,7,9,11,13,15,17,19,21,25,27]:
        m = (100*p).bit_length()
        if p > 1:
            P,_ = polynomial(p,m,True)
            assert P==polynomial(p,m+1,True)[0]
            print('p',p,'P ascending',list(map(str,P)),flush=True)
        coeff,table = polynomial(p,m)
        assert coeff == polynomial(p,m+1)[0]
        if p > 1:
            check_leading(p,P,coeff)
        print('p',p,'m',m,'Q ascending',list(map(str,coeff)),
              'terms',len(table),'max base',max((z[0] for z in table),default=0),
              flush=True)
    for p,m,h in [(3,9,1),(5,9,1),(7,10,1),(3,9,2),(5,9,2),(7,10,2),(9,10,2),(3,9,3),(5,9,3)]:
        run = check(p,m,h)
        assert run==direct(p,m,h)
        print('direct',p,m,h,len(run),flush=True)
    for p in [3,5,7,9,11,15]:
        m = (100*p).bit_length()
        print('subset sums',p,m,[len(check(p,m,h)) for h in [3,4]],flush=True)
    print('PASS')
