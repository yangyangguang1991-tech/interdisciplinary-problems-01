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

def second():
    count = 0
    for u,a,b,f,g,e in product(range(1,8),*([range(2)]*5)):
        v,tau = u-1,Q((u+1)**2,4)
        wa,zb = (1-f-tau*a)/u,(1-g-tau*b)/u
        r = -2
        S = 0
        for x,y in [(-2,-1),(-1,-2)]:
            L = 1+2*(x+y+2*r)
            D = (u+1)*L+2*u-4*r
            R = Q((1+e)*L,u)-b*(x+r)-a*(y+r)
            R -= r*(Q(u+3,4)*a*b+wa*b+zb*a)
            Rh = L+1+(2*wa-Q(v*a,2))*y-(u+1)*r*a
            Rk = L+1+(2*zb-Q(v*b,2))*x-(u+1)*r*b
            S += Rh*Rk-R*D
        P = 13*u**4+22*u**3-2*u**2-2*u+1
        J = 4*(2*u+1)*(3*u-1)
        K = 7*u**3+7*u**2+14*u+4
        N = 8*(9*u+2)
        C = Q(-83*u**2+355*u+480,30)
        F = P*a*b-J*(a*g+b*f)-K*(a+b)+16*f*g-N*(f+g)+C
        check(u*u*S,F-26*u*(11*u+5)*(e-Q(1,60)))
        count += 1
    print('second identity',count)

def counterexample():
    def mass(p):
        if len(p)==4:
            return Q(1)
        if len(p)==3:
            return Q(3,8) if [0,1] in p or [2,3] in p else Q(1,4)
        if len(p)==2:
            return Q(5,16) if max(map(len,p))==3 else Q(0)
        return Q(109,200)
    def diff(x,y,r,double):
        data = [(mass(p),measure(p,x,y,r,double)) for p in parts(4)]
        a,b,c,d = [sum(w*z[i] for w,z in data) for i in range(4)]
        return b*c-a*d
    check(sum(mass(p) for p in parts(4)),Q(909,200))
    for x,y in product(range(3),repeat=2):
        W = -2-x-y
        check(Q(2,9)*diff(x,y,0,False),
              Q(16*W*W-56*W+103,300)+Q((x-y)**2,6))
    for x,y in [(-2,-1),(-1,-2)]:
        check(Q(8,9)*diff(x,y,-2,True),Q(466,225))
    print('abstract partition law, not a graph counterexample: PASS')

def independently():
    # At 17 distinct u, build the original constraints then interpolate B.
    # Degree <= 16: deg d,x <= 6; deg y <= 8.
    from math import comb
    def value(u,i,j):
        v = u-1
        rows = [(0,0,1)]
        for W in (3*u/2,2*u,3*u):
            T = W*W-2*v*W
            L = (u+1)*W*W+2*W-v
            rows.append((240*v*(v-L/60),60*v*v*(T-4*u),-240*T))
        a,b,c = rows[i]
        e,f,g = rows[j]
        d,x,y = b*g-c*f,c*e-a*g,a*f-b*e
        if (i,j)==(1,3):
            return d*sum(s*t for s,t in zip(rows[2],(d,x,y)))
        P = 13*u**4+22*u**3-2*u**2-2*u+1
        J = 4*(2*u+1)*(3*u-1)
        K = 7*u**3+7*u**2+14*u+4
        N = 8*(9*u+2)
        return 30*(P*x*x+2*J*x*y-2*K*x*d+16*y*y+2*N*y*d)+(
                      -83*u*u+355*u+480)*d*d
    cases = [(0,1,12,-15979330080),(0,3,12,-153760096800),
             (1,2,16,-2655334063669248000),(1,3,14,-31310311587840000),
             (2,3,16,-21813995495227392000)]
    for i,j,n,top in cases:
        b = [Q(0)]*17
        a = [Q(1)]
        samples = [value(Q(k),i,j) for k in range(17)]
        for k in range(17):
            for l,t in enumerate(a):
                b[l] += samples[0]*t
            samples = [z-y for y,z in zip(samples,samples[1:])]
            a = [(t-k*y)/(k+1) for t,y in zip([0]+a,a+[0])]
        check(max(l for l,t in enumerate(b) if t),n)
        co = [sum(b[l]*3**(n-l)*comb(l,h)*4**(l-h)*7**h*comb(n-l,m-h)
                  for l in range(n+1) for h in range(min(l,m)+1))
              for m in range(n+1)]
        check(max(co),top)
    print('independent coefficient check: PASS')

if __name__=='__main__':
    partitions()
    first()
    second()
    counterexample()
    independently()
    print('PASS rational identities')
