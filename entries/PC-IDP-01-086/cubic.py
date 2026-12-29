"""Independent census in dimension 27. Use Python 3.12 without optimization."""
from itertools import product
from collections import Counter

I=range(27)
digits=[(i%3,(i//3)%3,i//9) for i in I]
def pack(v):
    return sum((x%3)*3**i for i,x in enumerate(v))
def mul(x,y):
    # X^3+X^2+2 has no root in F_3, and X^3 = 1-X^2.
    a=[0]*5
    for i,j in product(range(3),repeat=2):
        a[i+j]+=digits[x][i]*digits[y][j]
    for i in (4,3):
        a[i-3]+=a[i]
        a[i-1]-=a[i]
    return pack(a[:3])
def power(x,n):
    y=1
    for i in range(n):
        y=mul(x,y)
    return y
def rank(vectors):
    basis={}
    for v in vectors:
        v=[x%3 for x in v]
        while any(v):
            i=next(i for i,x in enumerate(v) if x)
            if i not in basis:
                basis[i]=[x*v[i]%3 for x in v]
                break
            v=[(x-v[i]*z)%3 for x,z in zip(v,basis[i])]
    return len(basis)

def solve():
    for x in I[1:]:
        assert len({mul(x,y) for y in I})==27
    trace=[]
    for x in I:
        terms=[digits[power(x,n)] for n in (1,3,9)]
        trace.append(pack(map(sum,zip(*terms))))
    norm=[power(x,13) for x in I]
    sq=[mul(x,x) for x in I]
    assert set(trace)==set(norm)=={0,1,2}
    tr=[[trace[mul(a,b)] for b in I] for a in I]
    basis=[(1,)+digits[x]+digits[sq[x]] for x in I]
    labels=[]
    tests=0
    for b,c in product(I,range(3)):
        sign=[(norm[x]+tr[b][x]+c+1)%3-1 for x in I]
        S=[x for x in I if sign[x]]
        if len(S)!=14:
            continue
        tests+=1
        assert rank([basis[x] for x in S])==7
        moment=[[sign[x]*basis[x][i] for x in S] for i in range(7)]
        action=[[basis[x][i] for x in S] for i in range(7)]
        assert rank(moment)==rank(action)==7
        assert not any(sum(u*v for u,v in zip(m,a))%3 for m,a in product(moment,action))
        # The kernel equals the phase space. The zero phase suffices.
        hist=Counter()
        for a,y in product(I,repeat=2):
            s=[0,0,0]
            for x in S:
                s[(tr[a][sq[x]]+tr[y][x])%3]+=sign[x]
            # Each pair appears once in the sum of squared differences.
            hist[sum((s[i]-s[i-1])**2 for i in range(3))]+=1
        if hist=={0:27*13,54:27*14}:
            labels.append((b,c))
    assert tests==15 and labels==[(x,0) for x in I if norm[x]==1]
    assert len(labels)==13
    print('Sign words:',81)
    print('Weight-14 words:',tests)
    print('Squared norms:',tests*27*27)
    print('Passing (b,c):',labels)
    print('Rays:',len(labels)*27**3)
if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable Python assertions.')
    solve()
