# Independent checks of scalar coefficients. No downloaded code is executed.
from fractions import Fraction as f
from math import pi, cos, log, sqrt
from collections import Counter
from itertools import combinations
a=f(2-30,30)+f(14*112,3*275)
b=f(2*111+30,30)
c=f(4*111+120+112*30-900,900)
assert a==f(266,275) and b*b==21*c and b/21==f(2,5)
gamma=(a-b/21)/112
assert gamma==f(39,7700)
assert f(1,5)-(2*gamma-f(2,275))*42==f(2,25)
delta=112**2-56**2+2*(30**2-56**2)
assert delta==4936 and (4*f(229,275))**2 > f(200*delta,900**2)
print('McLaughlin local spectrum and inequalities OK',a,b,c,gamma,delta)
for n in range(8,17):
    M=2**(n-3)
    N=8*M+12
    upper=[3*M+4,2*M+3,4*M+5]
    ss=sorted(sum(x)%N for k in range(4) for x in combinations(upper,k))
    assert [v-i*M for i,v in enumerate(ss)]==[0,0,3,4,5,7,8,9]
    counts=Counter((v+j)%N for v in ss for j in range(M))
    assert len(counts)==2**n and max(counts.values())==1
print('Johnson t=12 direct distinct subset sums OK at n=8,...,16')
def ulog(x): return x*log(x) if x>0 else 0.0
def h(a): return -ulog(a)-ulog(1-a)
def ent(q,p,r,t):
    delta=q/p*sum(ulog(1-r*cos(t+j*2*pi/p)) for j in range(p))
    return h((1+sqrt(max(0,1-r*r)))/2)+q*log(q)-delta
for p,q in [(3,3),(5,5),(7,7),(3,9),(11,11),(5,25),(3,27),(7,49)]:
    minimum=ent(q,p,1,0)
    for i in range(51):
        r=i/50
        for j in range(71):
            t=2*pi*j/70
            bound=minimum+(q/4-log(2))*(1-r*r)+q*2**(1-p)/(p*(p-1))*r**p*(1-cos(p*t))
            assert ent(q,p,r,t)>=bound-1e-10
    if q==5:
        assert abs(minimum/log(2)-6-5*h((5+sqrt(5))/10)/log(2))<1e-12
    print('Two-site uncertainty stability grid q=',q,'minimum bits',round(minimum/log(2),12))
print('samples above are floating point consistency checks only')
