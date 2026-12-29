"""Integer polynomial identities for the module and both gluings. Python 3.10+."""
class Poly(dict):
    # A sorted string represents the product of its letters.
    def __add__(a,b):
        c=Poly(a)
        for m,x in poly(b).items():
            c[m]=c.get(m,0)+x
            if not c[m]:del c[m]
        return c
    __radd__=__add__
    def __neg__(a):
        return Poly((m,-x) for m,x in a.items())
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return (-a)+b
    def __mul__(a,b):
        c=Poly()
        for m,x in a.items():
            for n,y in poly(b).items():
                k=''.join(sorted(m+n))
                c[k]=c.get(k,0)+x*y
                if not c[k]:del c[k]
        return c
    __rmul__=__mul__
    def __pow__(a,n):
        c=poly(1)
        for _ in range(n):c=c*a
        return c

def poly(t):
    if isinstance(t,int):return Poly({'':t}) if t else Poly()
    return t
def variables(s):
    return [Poly({l:1})for l in s]
tested=[]
def check(title,diff):
    if poly(diff):raise ValueError((title,diff))
    tested.append(title)

h,c,g,k,z,G,K,Z=variables('hcgkzGKZ')
q=1-h
d=h*(c-2)
e=h*(1+(3-c)*h)
def Q(x,y,t):return c*x*y+d*(x+y)*t-e*t*t
def E(a,b):return h*(a+b)**2+c*q*a*b
a,b=g+h*z,k+h*z
x,y=G+h*Z,K+h*Z
u,v=a+b,x+y
m,n=u+q*z,v+q*Z
T=a*y+b*x
N=a*x+b*y
J=2*h*u*v+c*q*T
check('cone',E(a,b)-h*m*m-q*Q(g,k,z))
check('polarization',J**2-4*E(a,b)*E(x,y)-c*q*(4*h+c*q)*(a*y-b*x)**2)
check('mixed bound',2*T-h*(u*Z+v*z+q*z*Z)
      -2*(g*K+k*G)-h*((g+k)*Z+(G+K)*z-q*z*Z))
r=variables('r')[0]
j=(1-h*r)*m*n-(1-r)*u*v # q times joint probability
s=q*(1-r)*N+j
check('covariance',j-r*s-(1-r)*((1-h*r)*(m*n-u*v)+q*r*T))
check('vacancy ratio',(1-m*n)*(1-u)*(1-v)-(1-u*v)*(1-m)*(1-n)
      -q*(z*(1-v)*(1-n)+Z*(1-u)*(1-m)))

B=h*u*v+q*T
D=1-h*m*n
M=m+n-(1+h)*m*n # numerator
P=(1-v)*m+(1-u)*n
L=(1-v)*a+(1-u)*x
R=(1-v)*b+(1-u)*y
check('parallel sum',1-B-(L+R+q*N)-(1-u)*(1-v))
check('parallel residual',D*(P+q*N)-(1-B)*M
      -D*(m-u)*(n-v)+(B-h*m*n)*(D-M))
check('parallel gap',E(L,R)-h*P*P-q*((1-v)**2*Q(g,k,z)
      +(1-u)**2*Q(G,K,Z))-(1-u)*(1-v)*(J-2*h*m*n))
t=variables('t')[0]
check('scaled parallel',((t*m+t*n-(1+h)*t*t*m*n)*D
      -t*M*(1-h*t*t*m*n))-t*(1-t)*m*n*
      (1+h-h*(1+t)*(m+n)+h*t*(1+h)*m*n))

w=(1+h)*(1-y)
gp,kp,zp=g+G*k+w*z,K*k,Z*k+y*z
f=(c+2*h)*K*(1-y)+d*(w*Z+G*y)-2*e*y*Z
l=(d*(1+h)+e)*y*(1-y)-e*h*Z
check('series',Q(gp,kp,zp)-K*Q(g,k,z)-k*k*Q(G,K,Z)
      -d*Z*g*b-f*k*z-l*z*z)
check('beta',c*y*(1-y)-(2*h+q*(c*y-h*Z))*Z
      -Q(G,K,Z)-(1-n)*(c*y-2*h*Z))
check('cross term',c*f-(c+2*h)*(c*y*(1-y)-2*h*Z)
      -c*d*G*y-h*h*(c-2)*(c-2+c*y)*Z)
check('square term',c*l-(d*(1+h)+e)*(c*y*(1-y)-2*h*Z)
      -h*h*(c-2)*(1+(c-1)*h)*Z)
check('series strong',gp+kp-q*zp-g-(G+K-q*Z)*k-(1+h-2*y)*z)
check('strong residual',q*(G+K-q*Z)+1+h-2*y
      -(1+h)*(1-n)-2*G-2*h*Z)
print('exact polynomial identities',len(tested))
