"""An independent sieve for the primitive seven-term masks. Python 3.12."""
from itertools import combinations
from math import gcd

def divide(f,g):
    """Exact division in ascending coefficient order."""
    q=[0]*(len(f)-len(g)+1)
    r=f[:]
    assert g[-1]==1 and q
    for j in reversed(range(len(q))):
        q[j]=r[j+len(g)-1]
        for k,a in enumerate(g):
            r[k+j]-=q[j]*a
    return q if not any(r) else None

def factors(f):
    # All roots must be simple and of order at most 30 for this final list.
    # This limit is used only to certify survivors of the necessary test.
    polynomials={}
    answer=[]
    for m in range(1,31):
        g=[-1]+[0]*(m-1)+[1]
        for d in polynomials:
            if m%d==0:
                g=divide(g,polynomials[d])
                assert g
        polynomials[m]=g
        if len(f)>=len(g):
            q=divide(f,g)
            if q:
                answer.append(m)
                f=q
    assert f==[1]
    return answer

def solve():
    total=primitive=distinct=hits=0
    # 383 is prime and phi(383) exceeds the degree bound 372.
    assert all(383%p for p in range(2,20))
    for a,b,c in combinations(range(1,187),3):
        total+=1
        if gcd(a,b,c)!=1:
            continue
        primitive+=1
        J=(0,c-b,c-a,c,c+a,c+b,2*c)
        if len({x%7 for x in J})!=7:
            continue
        distinct+=1
        # Evaluate at -3 to test divisibility by a different integer.
        n=sum((-3)**i for i in J)
        assert n>1
        x=pow(-3,383,n)
        if sum(pow(x,i,n) for i in J)%n:
            continue
        hits+=1
        print((a,b,c),factors([int(i in J) for i in range(2*c+1)]))
    print('total, primitive, distinct, certified:',total,primitive,distinct,hits)
    assert (total,primitive,distinct,hits)==(1055240,882025,126399,9)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python without optimization.')
    solve()
