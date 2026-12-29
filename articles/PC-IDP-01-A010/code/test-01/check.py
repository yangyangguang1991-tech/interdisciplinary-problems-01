"""Exact arithmetic for the critical expansion. Python 3 standard library."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
if not __debug__:raise RuntimeError("Keep assertions enabled")
def logbox(z):
    # log z = 2 atanh(t) for z>1.
    t=(z-1)/(z+1)
    assert 0<t<1
    N=24
    x=sum(2*t**(2*i+1)/(2*i+1) for i in range(N))
    return x,x+2*t**(2*N+1)/(1-t*t)
def expbox(x):
    assert 0<x<3
    N=36
    v=sum(x**k/factorial(k) for k in range(N))
    return v,v+x**(N+1)/factorial(N+1)/(1-x/(N+2))
def logs(z):
    l,u=logbox(z)
    # Enlarge outward to simpler denominators.
    D=10**22
    return Q(int(l*D),D),Q(int(u*D)+1,D)
def constants():
    assert Q(3,2)**27>Q(391,100)**8 and 2**27<11**8
    L,U=logs(Q(3,2))
    l,u=logs(Q(2))
    a,b=Q('3.35814859847148'),Q('3.35814859847149')
    assert expbox(a*U)[1]+1/expbox(a*l)[0]<4
    assert expbox(b*L)[0]+1/expbox(b*u)[1]>4
    x,y=1/expbox(b*u)[1],1/expbox(a*l)[0]
    # B'(1/2), B''(1/2) at the root: 2^-a in [x,y].
    d=4*a*(1-y)/3
    D=4*b*(1-x)/3
    e=a*(a-1)*((4-y)*Q(4,9)+4*x)/2
    E=b*(b-1)*((4-x)*Q(4,9)+4*y)/2
    assert Q(7,2)<d<D<Q(104,25)
    low=Q(1,4)-D/8+e/48-b*(b-1)/24
    high=Q(1,4)-d/8+E/48-a*(a-1)/24
    g=((4-y)*L-y*u)/8
    G=((4-x)*U-x*l)/8
    assert 0<g<G and low<high<0
    assert Q('2.16445095315') < -high/G < -low/g < Q('2.16445095316')
    print('5.35814859847148 < q* < 5.35814859847149')
    print('2.16445095315 < kappa < 2.16445095316')
def check_cube():
    X=list(product((-1,1),repeat=2))
    def avg(t):return Q(sum(t),4)
    A=[(1+x+y-x*y)//2 for x,y in X]
    L=[Q(x+y,2) for x,y in X]
    P=[-Q(x*y,2) for x,y in X]
    assert avg(A)==avg(t*t for t in L)==avg(t**4 for t in L)==Q(1,2)
    assert avg(t*t for t in P)==-avg(s*s*t for s,t in zip(L,P))==Q(1,4)
    rho=Q(1,100)
    for q in (5,6):
        def K(t):return ((1+t)**q+(1-t)**q-2)/(2*q*(q-1))
        def obj(f):
            def smooth(x,y):
                return avg(a*(1+rho*x*u)*(1+rho*y*v) for (u,v),a in zip(X,f))
            return avg(K(smooth(x,y)) for x,y in X)-K(avg(f))
        vals=[obj(f) for f in product((-1,1),repeat=4)]
        top=max(vals)
        if q==5:assert top==K(rho)>obj(A) and vals.count(top)==4
        else:assert top==obj(A)>K(rho) and vals.count(top)==8
        print('2 bits, rho=1/100, order',q,'maximizers',vals.count(top))
constants()
check_cube()
print('PASS finite checks only')
