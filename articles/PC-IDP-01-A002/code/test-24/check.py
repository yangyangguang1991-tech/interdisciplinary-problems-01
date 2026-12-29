"""Rational witnesses for the four-site comparison at p=7,11,13,17,19.
All error bounds use rational inequalities, no floating-point operation."""
from fractions import Fraction as R
from math import factorial
from functools import lru_cache
def atan(k):
    a=sum(R((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(22))
    return a,a+R(1,45*k**45)
a,b=atan(5)
c,d=atan(239)
pi=R(314159265358979323846,10**20)
assert pi <16*a-4*d <16*b-4*c < pi+R(1,10**20)
unit=10**13
def down(x):
    return R(x*unit//1,unit)
@lru_cache(None)
def cos(p,k):
    # True error <1e-13 from flooring plus <1e-17 from Taylor and pi
    k=min(k%p,(-k)%p)
    x=2*pi*k/p
    assert x**34/factorial(34)<R(1,10**17)
    return down(sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(17)))
@lru_cache(None)
def ln0(x):
    assert 1<=x<=2
    y=(x-1)/(x+1)
    lo=2*sum(y**(2*i+1)/(2*i+1) for i in range(17))
    err=2*y**35/(35*(1-y*y))
    return down(lo),down(lo+err)+R(1,unit)
def ln(x):
    assert x>0
    k=0
    while x<1:
        x*=2;k-=1
    while x>2:
        x/=2;k+=1
    a,b=ln0(x)
    c,d=ln0(R(2))
    return a+min(k*c,k*d),b+max(k*c,k*d)
@lru_cache(None)
def xlogx(z):
    # z is a product expression in cos; uniform bound 1e−10 is deliberately loose.
    eps=R(1,10**10)
    l=down(z)-2*eps
    h=down(z)+2*eps
    assert l>0
    a,b=ln(l)[0],ln(h)[1]
    return min(l*a,h*a),max(l*b,h*b)
for p in [7,11,13,17,19]:
    u,v=ln(R(2))
    for j in range(1,p):
        x,y=xlogx(1-cos(p,j))
        u+=x;v+=y
        for a in range(p):
            z=1-(cos(p,2*j)+cos(p,4*j))/2-(cos(p,j)-cos(p,3*j))*cos(p,a)
            x,y=xlogx(z)
            u-=y/p;v-=x/p
    print(p,'scaled bounds in millionths',int(u*10**6//1),int(v*10**6//1)+1)
    assert u<v<R(-1,125)
h1024=sum(R(1,k) for k in range(1,1025))
assert h1024-10*ln(R(2))[0]<R(578,1000)
assert 1-ln(R(2))[0]+R(3,23*(23**2-1))<R(308,1000)
assert ln(R(23,2))[1]<R(2443,1000)
print('Harmonic and log inequalities for primes >=23 passed')
