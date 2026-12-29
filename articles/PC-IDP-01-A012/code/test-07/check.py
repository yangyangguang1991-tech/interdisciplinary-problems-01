"""Check two-face formulae by polarization and verify the sharp double star."""
from itertools import combinations_with_replacement,product
from collections import Counter

def glue(V,W,b):
    def join(i,h):
        return [(),(1,h),(0,h),(0,1),(0,1,h)][i]
    z=r=s=c=p=0
    for i,j in product(range(5),repeat=2):
        if not V[i]*W[j]:continue
        g=[{i} for i in range(4)]
        for e in (join(i,2),join(j,3)):
            if e:
                u=set(e)
                g=[k for k in g if not k&u]+[set.union(*(k for k in g if k&u))]
        u=any({0,1}<=k for k in g)
        v=any({2,3}<=k for k in g)
        y=not u and not v and len(g)==2
        m=V[i]*W[j]*b**(4-len(g))
        z+=m
        r+=u*m
        s+=v*m
        c+=u*v*m
        p+=y*m
    return z,r,s,c,p

def check(V,W,b):
    t=b-1
    def side(M):
        A,X,Y,Z,C=M
        D=A*C-X*Y-Z*(X+Y)
        G=D+X*Y
        U=A+b*(X+Y)
        H=U+Z+b*C
        L=X*H-t*G
        K=Y*H-t*G
        F=(X+Y)*(A+Z+b*C)+2*X*Y-2*t*D
        return X,Y,U,H,D,G,L,K,F,X*X+Y*Y
    x,y,u,h,d,g,l,k,f,m=side(V)
    X,Y,U,H,D,G,L,K,F,M=side(W)
    z,r,s,c,p=glue(V,W,b)
    T=x*Y+y*X
    assert z==b*h*H-t*u*U and r==b*(h*H-u*U)
    assert s==c+b*b*(x*X+y*Y) and p==b*b*T
    assert c==b**3*((x+y+V[4])*(X+Y+W[4])-(x+y)*(X+Y))
    assert (r-c)%b==0
    for a,e in [(r,b*(m*G+M*g)),(s,b*(m*D+M*d)+T*((r-c)//b))]:
        num=c*z-r*s
        assert num-a*p==b**3*((1+4*t)*g*G+f*G+F*g+e)
        assert 2*b*z*p-t*(num+a*p)==b**3*(2*(l*K+k*L)+t*(f*G+F*g-g*G+e))

def double():
    table=Counter()
    E=[(i,j)for i in range(3)for j in (3,4)]
    def code(a):
        c=list(range(5))
        for h,(u,v) in enumerate(E):
            if a>>h&1:c=[c[u] if z==c[v] else z for z in c]
        x,y,z=c[:3]
        k=4 if x==y==z else 1 if y==z else 2 if x==z else 3 if x==y else 0
        return k,5-len(set(c))-[0,1,1,1,2][k]
    for a in range(64):
        i,k=code(a)
        j,h=code(63-a)
        if i<=j:table[i,j,k+h]+=1
    for b in range(1,8):
        def v(i,j):
            return sum(c*b**k for (r,s,k),c in table.items() if (r,s)==(i,j))
        d=v(0,4)-v(1,2)-v(1,3)-v(2,3)
        assert d==b*b+6*b**3 and v(1,2)==2*b**4
        assert v(0,1)+v(1,2)+v(1,3)+b*v(1,4)-(b-1)*d==b*b+5*b**3+b**4
    print('double star: 64 complementary colourings verified')
def main():
    # Diagonals and sums of pairs determine any homogeneous quadratic.
    A=[tuple(int(i==u or i==v) for i in range(5))
       for u,v in combinations_with_replacement(range(5),2)]
    for b,V,W in product(range(1,12),A,A):
        check(V,W,b)
    print('two-face identities:',11*len(A)**2,'integer evaluations')
    double()
if __name__=='__main__':
    if not __debug__:raise ValueError('enable Python assertions')
    main()
