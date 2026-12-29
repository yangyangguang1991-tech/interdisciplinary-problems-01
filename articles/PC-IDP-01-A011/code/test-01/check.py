"""Exact polynomial certificate for 61/60. Python 3.9+, no packages."""
from itertools import combinations
from math import comb

# Coefficients in order of increasing degree.
class Poly(tuple):
    def __new__(cls, p):
        if isinstance(p, int):
            p = [p]
        p = list(p)
        while len(p) > 1 and not p[-1]:
            p.pop()
        return tuple.__new__(cls, p)

    def __add__(x,y):
        y = Poly(y)
        z = [0]*max(len(x),len(y))
        for p in (x,y):
            for i,c in enumerate(p):
                z[i] += c
        return Poly(z)
    __radd__ = __add__

    def __neg__(x):
        return Poly(-c for c in x)

    def __sub__(x,y):
        return x + (-y)

    def __rsub__(x,y):
        return -x + y

    def __mul__(x,y):
        y = Poly(y)
        z = [0]*(len(x)+len(y)-1)
        for i,c in enumerate(x):
            for j,b in enumerate(y):
                z[i+j] += c*b
        return Poly(z)
    __rmul__ = __mul__

    def __pow__(x,k):
        z = Poly(1)
        for _ in range(k):
            z = z*x
        return z

def upper(poly,l,h,d):
    # (d+d*z)^n poly((l+h*z)/(d+d*z)), expanded by Horner
    q = Poly(poly[-1])
    for i,c in enumerate(reversed(poly[:-1]),1):
        q = q*Poly([l,h]) + Poly(c*d**i*comb(i,j) for j in range(i+1))
    return max(q)

u = Poly([0,1])
v = u-1
P = 13*u**4+22*u**3-2*u**2-2*u+1
J = 4*(2*u+1)*(3*u-1)
K = 7*u**3+7*u**2+14*u+4
N = 8*(9*u+2)
C30 = -83*u**2+355*u+480

def line(k):
    # W = k*u/2. Row multiplied by 240.
    s = k*u
    q = s*s-4*v*s
    L = (u+1)*s*s+4*s-4*v
    return v*(240*v-L),15*v*v*(q-16*u),-60*q

def cross(i,j):
    a,b,c = i
    d,e,f = j
    return b*f-c*e,c*d-a*f,a*e-b*d

def prove():
    rows = [(Poly(0),Poly(0),Poly(1))]+[line(k) for k in (3,4,6)]
    for i,j in combinations(range(4),2):
        d,x,y = cross(rows[i],rows[j])
        if (i,j)==(0,2):
            if d!=(0,):
                raise ValueError('not parallel')
            print(i,j,'parallel')
            continue
        if (i,j)==(1,3):
            a,b,c = rows[2]
            val = d*(a*d+b*x+c*y)
        else:
            val = 30*(P*x*x+2*J*x*y-2*K*x*d+16*y*y+2*N*y*d)+C30*d*d
        m = upper(val,4,7,3)
        print(i,j,'degree',len(val)-1,'max',m)
        if m>=0:
            raise ValueError('sign test failed')
    print('PASS polynomial certificate for 61/60')

if __name__=='__main__':
    prove()
