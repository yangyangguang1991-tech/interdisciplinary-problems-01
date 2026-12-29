"""Check the two binomial comparisons and the affine bounds over rational grids."""
from fractions import Fraction as Q
from math import comb
from functools import lru_cache

@lru_cache(None)
def F(n,k,p):
    return sum((comb(n,i)*p**i*(1-p)**(n-i) for i in range(k)),Q(0))

def line(n,k,p):
    value=F(n,k,p)
    slope=Q(n-k+1,k)*p/(1-p)
    left=F(n,k-1,p)
    return lambda x: value+slope*(x-left)

def main():
    ps=[Q(i,18) for i in range(1,18)]
    total=nest=diag=0
    for n in range(2,19):
        for k in range(1,n):
            for p in ps:
                X,Y=F(n,k,p),F(n,k+1,p)
                A=line(n,k,p)
                assert A(X)==Y
                assert A(F(n+1,k,p))==F(n+1,k+1,p)
                for r in ps:
                    W=F(n-1,k,r)
                    B=line(n-1,k,r)
                    total+=1
                    assert B(X)>=Y
                    if W>=X:
                        nest+=1
                        assert B(F(n,k-1,p))>=X
                    # If the two curves are at ordered abscissae,
                    # check the same order of their ordinates.
                    if k>1 and F(n-1,k-1,r)>=X:
                        diag+=1
                        assert W>=Y
                    if W>=X:
                        assert F(n-1,k+1,r)>=Y
    print('tangents, nested thresholds, diagonals',total,nest,diag)
    # A single truncated geometric length has log-concave survival
    # 1,1/2,1/4,0 but would need log(2)<=1/2 for Poisson comparison.
    assert Q(1,2)+Q(1,8)>Q(1,2)  # first two terms of -log(1-1/2)
    # Static opening order x,a,b on A=a OR (x AND b).
    a,b,x=Q(1,4),Q(3,4),Q(1,2)
    y=1-x*a*b
    # The maximal conditional failure after optimistically closing
    # the next edge is 1 if x fails or a fails, and 1-b if both open,
    # except that the very first probe already gives 1-a.
    mean_best=(1-x)+x*(a*max(1-a,1-b)+1-a)
    assert mean_best>y
    print('bad arbitrary exploration',mean_best,y)
if __name__=='__main__':
    main()
