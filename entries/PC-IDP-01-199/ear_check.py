"""Independent check of the mixed-term reduction on every five-site partition."""
from fractions import Fraction as Q
from itertools import product

def parts(n):
    if n==0:
        yield ()
        return
    for p in parts(n-1):
        for j in range(2+max(p,default=-1)):
            yield p+(j,)

def cross(a,b,c,d):
    return int(a!=b and {a,b}=={c,d})

def reduced(p):
    a,s,t,b,c=p
    u,v,y=int(a==s),int(a==t),int(b==c)
    i,j,o=cross(a,s,b,c),cross(a,t,b,c),cross(s,t,b,c)
    return u,v,y,i,j,o

def direct(p,state,q):
    labels=list(p)+[6]
    weight=q
    for k in (1,2):
        if state & k:
            i,j=labels[k],labels[-1]
            if i!=j:
                weight/=q
                labels=[i if x==j else x for x in labels]
    a,s,t,b,c,v=labels
    return weight,int(a==v),int(b==c),cross(a,v,b,c)

def kernel(P,S,q):
    u,v,y,i,j,o=reduced(P)
    U,V,Y,I,J,O=reduced(S)
    n=(u+v)*o
    return (2*(u+v)*(y-Y)-(2-q)*u*v*(y-Y)+n,
            2*(i+j)-(2-q)*i*j-n,
            u*J+v*I, Y*(2*(i+j)-(2-q)*i*j-n))

def check(q):
    rows=list(parts(5))
    direct_values={p:[direct(p,j,q)for j in range(4)]for p in rows}
    for P,S in product(rows,repeat=2):
        val=[0]*4
        for j in range(4):
            a,x,y,i=direct_values[P][j]
            b,X,Y,I=direct_values[S][3-j]
            for k,z in enumerate(((x-X)*(y-Y), i+I, x*I+X*i, y*I+Y*i)):
                val[k]+=a*b*z
        exact=[x+y for x,y in zip(kernel(P,S,q),kernel(S,P,q))]
        if val!=exact:
            raise ArithmeticError(P,S,val,exact)
    print(q,len(rows)**2)

if __name__=='__main__':
    check(Q(1,3))
    check(Q(2,3))
