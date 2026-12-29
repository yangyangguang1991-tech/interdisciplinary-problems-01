"""Certified two-atom obstruction. No floating point."""
from fractions import Fraction as F
from verify import Q,neglog,check
def nl(z,upper):
    return F(neglog(z.numerator,z.denominator)[upper],Q)
def h(z,upper):
    return z*nl(z,upper)+(1-z)*nl(1-z,upper)
m=F(5988888,10**7)
x=F(68792,10**5)
p=m/x
a=p*p*(1-x*x); b=2*p*(1-p); c=(1-p)**2
s=2*x/(1+x)
L=F(65796308717750,10**14)
U=L+F(1,10**14)
check((1+L)**3>16*L**3 and (1+U)**3<16*U**3)
def endpoint(upper):
    ln2=nl(F(1,2),upper)
    M=ln2+3*nl((1+(L if upper else U))/2,upper)
    return (5*p*h(x,upper)-6*(a*(h(s,not upper)+s*nl(F(1,2),not upper))
            +b*h(x,not upper))+a*a/(a+c)*M+b*ln2)
lo,hi=endpoint(False),endpoint(True)
check(F(-109,10**9)<lo<=hi<F(-108,10**9))
print('PASS strict interval in 1e-9 units: (-109, -108)')
