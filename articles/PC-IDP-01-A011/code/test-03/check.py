"""Short integer certificate for the factor 65/64."""
from itertools import combinations
from math import comb
from fractions import Fraction as Q

def cross(a,b):
    return [a[i]*b[j]-a[j]*b[i] for i,j in [(1,2),(2,0),(0,1)]]

def table(u):
    v=u-1
    rows=[(0,0,1)]
    for k in (3,4,8):
        s=k*u
        q=s*s-4*s*v
        L=(u+1)*s*s+4*s-4*v
        rows.append((v*(256*v-L),16*v*v*(q-16*u),-64*q))
    out=[]
    for i,j in combinations(range(4),2):
        d,x,y=cross(rows[i],rows[j])
        if (i,j)==(0,2):
            assert d==0
            continue
        if (i,j)==(1,3):
            out.append(d*sum(a*b for a,b in zip(rows[2],(d,x,y))))
        else:
            m=4*(d+y)-(u+1)**2*x
            h=-124*u*d+9*u*(5*u+3)*x+9*m
            p=4*u*u*(6*x*d-v*x*x)+m*m+4*u*x*m
            out.append(16*h*h+(57*u-5)*(144*p-4355*u*d*d))
    return out

def coeff(samples):
    # Newton interpolation in the variable Z at Z=0,...,n.
    b=[Q(0)]*len(samples)
    a=[Q(1)]
    for k in range(len(b)):
        for l,t in enumerate(a):
            b[l]+=samples[0]*t
        samples=[z-y for y,z in zip(samples,samples[1:])]
        a=[(t-k*y)/(k+1) for t,y in zip([0]+a,a+[0])]
    return b

def certify(l,h,d,n):
    polys=zip(*[[(d+d*z)**n*t for t in table(Q(l+h*z,d+d*z))]
                for z in range(n+1)])
    return [max(coeff(list(p))) for p in polys]

if __name__=='__main__':
    for a,b in [(8,11),(11,15)]:
        C=certify(a,b,6,18)
        if any(t>=0 or t.denominator!=1 for t in C):
            raise ArithmeticError('invalid certificate')
        print(a,b,[int(t) for t in C])
    print('PASS sign certificate for 65/64')
