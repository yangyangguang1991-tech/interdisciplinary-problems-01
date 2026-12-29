"""Exact interpolation for five identities involving two tested connections."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement

def values(a,h):
    # Both, first only, second only, exact crossing, and the rest.
    b,f,s,i,r=a
    z=sum(a)
    x,u=b+f,b+s
    cov=b*z-x*u
    return cov-x*i,cov-u*i,2*i*z-h*(cov+x*i),2*i*z-h*(cov+u*i),z*i-h*cov

def check():
    total=0
    for k,l in combinations_with_replacement(range(5),2):
        a=tuple(int(j==k)+int(j==l) for j in range(5))
        b,f,s,i,r=a
        for q in map(lambda j:Q(j,5),range(1,5)):
            h=1-q
            old=values(a,h)
            for t in range(3):
                joined=q*b+s+i,q*f+r,0,0,0
                new=tuple(x+t*y for x,y in zip(a,joined))
                extra=t*i*(r+q*s)
                predicted=tuple((1+q*t)*x+d for x,d in zip(old,(0,extra,0,h*extra,0)))
                assert values(new,h)==predicted
                total+=1
    assert total==180
    print('Mass vectors and parameter pairs:',total)
    print('Identities checked:',5*total)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without optimization.')
    check()
