"""Exact block and direct-edge checks. Standard library only."""
from fractions import Fraction as F
from itertools import combinations
def stats(n,edges,test,q):
    a,b,c,d=test
    z=x=u=w=p=0
    for state in range(1<<len(edges)):
        comp=list(range(n))
        wt=1
        for j,(s,t,v)in enumerate(edges):
            if state>>j&1:
                wt*=v
                s,t=comp[s],comp[t]
                comp=[s if i==t else i for i in comp]
        nc=len(set(comp))
        wt*=q.numerator**nc*q.denominator**(n-nc)
        X=comp[a]==comp[b]
        U=comp[c]==comp[d]
        I=not X and not U and {comp[a],comp[b]}=={comp[c],comp[d]}
        z+=wt
        x+=wt*X
        u+=wt*U
        w+=wt*X*U
        p+=wt*I
    x,u,w,p=(F(i,z)for i in (x,u,w,p))
    return x,u,w,w-x*u,p

def block(n,s):
    return [(i+s,j+s,1+(i+3*j+s)%4)for i,j in combinations(range(n),2)]
checks=joins=0
for q in map(F,['1/4','2/3','127/128','1']):
    h=1-q
    for s in [(0,1,2,3),(0,1,0,2),(0,1,1,0)]:
        for cut in [0,1,4]:
            edges=block(4,0)[cut:]
            x,u,w,c,p=stats(4,edges,s,q)
            v=3
            xp,up,wp,cp,pp=stats(4,edges+[(0,1,v)],s,q)
            d=1+v/q*(1-h*x)
            assert pp*d==p and (1-xp)*d==1-x
            assert cp*d*d==(1+v)*c+v/q*(1-x)*p
            assert (pp-h*cp)*d*d==(1+v)*(p-h*c)
            checks+=1
    a,b=block(3,0),block(3,2)
    g=a+b+[(4,5,2),(4,6,3)]
    for left in [1,0]:
        for right in [3,4]:
            x1,u1,w1,c1,p1=stats(3,a,(0,2,left,2),q)
            x2,u2,w2,c2,p2=stats(5,b,(2,4,2,right),q)
            x,u,w,c,p=stats(7,g,(0,5,left,6 if right==4 else 3),q)
            f=2/(q+2)
            l=3/(q+3)if right==4 else 1
            assert x==f*x1*x2 and u==l*u1*u2 and w==f*l*w1*w2
            assert p>=f*l*(p1*w2+w1*p2)
            assert 0<=c<=f*l*(c1*w2+w1*c2) and h*c<=p
            joins+=1
print('Direct insertions',checks,'shared routes',joins)
print('PASS exact identities on the indicated weighted examples')
