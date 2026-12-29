"""An exact example from hexagon:2611.01368v1. Pure integer evaluation."""
from fractions import Fraction as F
from math import gcd

def check(x):
    if not x:raise ArithmeticError('example')
def join(p,a,b):
    return tuple(p[a] if u==p[b] else u for u in p)
def example():
    # Guo's eight-vertex example. The distinguished edges are absent.
    # 0,1,2 form U. 3,4,5 form W. 6,7 are the two apex vertices.
    E=[(i,j,1)for i in range(3)for j in range(3,6)]
    E+=[(6,2,1),(6,0,2),(6,1,2)]+[(7,j,2)for j in range(3,6)]
    Z=P=R=J=Y=0
    for a in range(1<<15):
        p=tuple(range(8));d=0
        for i,(v,w,b) in enumerate(E):
            if a>>i&1:p=join(p,v,w);d+=b
        z=100**(52-d-4*len(set(p)))
        x=p[0]==p[1];u=p[6]==p[7]
        Z+=z;P+=x*z;R+=u*z;J+=x*u*z
        if not x and p[6:8] in (p[:2],p[1::-1]):Y+=z
    h=F(10**8-1,10**8)
    g=Z*J-P*R
    D=Z*Y-h*g
    m=Y*(Z-h*F(P));n=Y*(Z-h*F(R))
    check(-min(m,n)<D<0)
    T=D/(Z*Y);Q=D**2/(m*n)
    check(-311<10**14*T<-310)
    check(Q<F(65,10**8)**2)
    g0=gcd(Z,P,R,J,Y)
    print('scaled sums',Z//g0,P//g0,R//g0,J//g0,Y//g0)
    print('D/p',T)
    print('rho squared',Q)
    x,u,w,y=F(P,Z),F(R,Z),F(J,Z),F(Y,Z)
    x0,u0,p0,a0=x,u,y,T*y
    # Reuse the second module in the same orientation.
    for length in range(1,7):
        check(0<(-1)**length*(a0/p0)<F(65,10**8)**length)
        J0=1-h*u0*x
        x0,u0,p0,a0=x0+x*a0/J0,u+u0*T*y/J0,p0*y/J0,a0*T*y/(J0*J0)
    print('PASS all 32768 configurations and six chain lengths')
if __name__=='__main__':example()
