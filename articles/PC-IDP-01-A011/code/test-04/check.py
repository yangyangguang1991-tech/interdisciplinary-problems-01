"""Independent checks of the two substitutions. Rational arithmetic."""
from fractions import Fraction as Q
from itertools import product

def parts(n):
    if not n:
        yield []
        return
    for a in parts(n-1):
        yield a+[[n-1]]
        for j,b in enumerate(a):
            yield a[:j]+[b+[n-1]]+a[j+1:]

def det(m):
    if not m:
        return 1
    return sum((-1)**j*c*det([r[:j]+r[j+1:] for r in m[1:]])
               for j,c in enumerate(m[0]) if c)

def measure(p,x,y,r,double):
    def weight(i,j):
        if not double:
            return (x,y,0,0)[i] if i==j else 0
        return Q(x if i<2 and j<2 else
                 y if i>=2 and j>=2 else r,2)
    h,k = (1,-1,0,0),(0,0,1,-1)
    def val(a,b):
        def mat(i,j):
            return weight(i,j)+a*h[i]*h[j]+b*k[i]*k[j]
        return det([[int(t==s)+sum(mat(i,j) for i in t for j in s)
                     for t in p] for s in p])
    A,B,C,D = [val(i,j) for i,j in [(0,0),(1,0),(0,1),(1,1)]]
    return A,B-A,C-A,D-B-C+A

def check(actual,target):
    if actual!=target:
        raise ValueError((actual,target))

def partitions():
    count = 0
    for p in parts(4):
        def together(i,j):
            return int(any(i in a and j in a for a in p))
        A,B = 1-together(0,1),1-together(2,3)
        d = int(len(p)==4)
        z,w = (1-A)*(len(p)==3),(1-B)*(len(p)==3)
        u = d+A*B*int(len(p)==3)
        v = u-d
        i = v*(together(0,2)+together(0,3))
        j = v-i
        for x,y in product((0,1),repeat=2):
            check(measure(p,x,y,0,False),(
                1+x+y+A*x*y,A*(2+x+y),
                2*B+(B+d+z+j)*x+(B+d+z+i)*y+(u+d)*x*y,
                3*u+d+(u+d)*(x+y)))
        r = -2
        for x,y in [(-2,-1),(-1,-2)]:
            L = 1+2*(x+y+2*r)
            check(measure(p,x,y,r,True),(
                L-A*(x+r)-B*(y+r)
                -r*(Q(u+3*d,4)+w+z),
                A*(L+1)+(2*w-Q(v,2))*y-(u+d)*r,
                B*(L+1)+(2*z-Q(v,2))*x-(u+d)*r,
                (u+d)*L+2*u-4*d*r))
        count += 1
    check(count,15)
    print('partitions',count,'diagonal',4*count,'coupled',2*count)

def first():
    count = 0
    for u,q,W,z,E,e in product(range(2,9),range(3),range(3),
                               range(2),range(2),range(2)):
        v = u-1
        i,j = Q(v*(1+q),2),Q(v*(1-q),2)
        B = u*(1+z)+i*j+E
        x,y = Q(-2-W-W*q,2),Q(-2-W+W*q,2)
        R = (1+x+y)*B*(1+e)/u+x*y
        Rh = 2+x+y
        Rk = 2*B+(B+1+z+j)*x+(B+1+z+i)*y+(u+1)*x*y
        Rhk = 3*u+1+(u+1)*(x+y)
        L = (u+1)*W**2+2*W-v
        T = W**2-2*v*W
        right = v*B+Q(v*(T-4*u),4)-Q(T*v*q*q,4)
        right -= (W**2+2*W)*E+e*L*B
        check(u*(Rh*Rk-R*Rhk),right)
        count += 1
    print('first identity',count)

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


def per_partition():
    for p in parts(4):
        def same(i,j):
            return int(any(i in a and j in a for a in p))
        d=int(len(p)==4)
        A,B=1-same(0,1),1-same(2,3)
        v=A*B*int(len(p)==3)
        u=d+v
        z,w=(1-A)*(len(p)==3),(1-B)*(len(p)==3)
        P=(1-A)*(1-B)*int(len(p)==2)
        S=A*B*int(len(p)==2)
        T=Q(9,5)
        check(measure(p,-T,-T,-T,True),(
            1-8*T+T*(3*(A+B)+4*P-2*S-v+2*(w+z)),
            (2-8*T)*A+T*(Q(5*u+3*d,2)+2*w),
            (2-8*T)*B+T*(Q(5*u+3*d,2)+2*z),
            (3-8*T)*u+d))
    print('new rank-one formula: 15 partitions')

def direct():
    from polys36 import certify
    u=Poly([0,1])
    v=u-1
    rows=[(Poly(0),Poly(0),Poly(1))]
    for k in [3,4,8]:
        W=k*u
        q=W*(W-4*v)
        rows.append((v*(256*v-((u+1)*W*W+4*W-4*v)),16*v*v*(q-16*u),-64*q))
    polys=[]
    for i,j in combinations(range(4),2):
        a,b,c=rows[i]
        e,f,g=rows[j]
        d,x,y=b*g-c*f,c*e-a*g,a*f-b*e
        if (i,j)==(0,2):
            check(d,Poly(0))
            continue
        if (i,j)==(1,3):
            V=d*sum(s*t for s,t in zip(rows[2],(d,x,y)))
        else:
            # Substitute 4u times the normalized pair weight directly.
            m=4*d+4*y-(u+1)**2*x
            h=-124*u*d+9*(5*u+3)*u*x+9*m
            V=16*h*h+(57*u-5)*(-4355*u*d*d+
                144*(24*u*u*x*d-4*v*u*u*x*x+m*m+4*m*x*u))
        check(len(V)<=19,True)
        polys.append(V)
    for l,h in [(8,11),(11,15)]:
        maxima=[]
        for V in polys:
            C=sum(b*Poly([l,h])**i*Poly([6,6])**(18-i) for i,b in enumerate(V))
            check(len(C),19)
            check(max(C)<0,True)
            maxima.append(max(C))
        check(maxima,certify(l,h,6,18))
    # Check the Hessian after clearing denominators.
    for x,y in [(1,0),(0,1),(1,1)]:
        m=4*y-(u+1)**2*x
        h=9*((5*u+3)*u*x+m)
        V=16*h*h+(57*u-5)*144*(-4*v*u*u*x*x+m*m+4*m*x*u)
        R=9*((4*u*u+u-1)*x+4*y)**2
        R+=(57*u-5)*((4*y-(u*u+1)*x)**2-4*u**3*x*x)
        check(V,144*R)
        z=57*u+4
        M=9*(4*u*u+u-1)-(57*u-5)*(u*u+1)
        check(z*R,(4*z*y+M*x)**2+(57*u-5)*u**2*(-3*u*u+74*u+9)*x*x)
    print('PASS 190 integer coefficients and quadratic form identities')

if __name__=='__main__':
    partitions()
    first()
    per_partition()
    direct()
