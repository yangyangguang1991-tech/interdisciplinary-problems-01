"""Independent finite graph checks by summing all open subsets. Standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from collections import Counter

def measure(n, edges, q):
    # All integers before normalization. Parallel edges remain labelled.
    cnt=Counter()
    def visit(i,s,w):
        if i==len(edges):
            k=len(set(s))
            cnt[s]+=w*q.numerator**k*q.denominator**(n-k)
            return
        a,b,p=edges[i]
        visit(i+1,s,w*p.denominator)
        x,y=sorted([s[a],s[b]])
        visit(i+1,tuple(x if d==y else d for d in s),w*p.numerator)
    visit(0,tuple(range(n)),1)
    z=sum(cnt.values())
    return {s:F(w,z)for s,w in cnt.items()}

def trio(law,q,i,j,v):
    r=a=b=t=F(0)
    for s,w in law.items():
        if s[i]==s[j]:
            r+=w
            if s[i]==s[v]:t+=w
        elif s[i]==s[v]:a+=w
        elif s[j]==s[v]:b+=w
    h=1-q
    m=(a+b+q*t)/(1-h*r)
    a/=1-r
    b/=1-r
    z=(m-a-b)/q
    g,k=a-h*z,b-h*z
    assert min(g,k,z)>=0
    return a,b,m,g,k,z,r

def probs(law,i,j,v,w):
    r=s=p=t=F(0)
    for u,x in law.items():
        a,b,c,d=(u[z]for z in (i,j,v,w))
        r+=x*(a==b)
        s+=x*(c==d)
        t+=x*(a==b and c==d)
        p+=x*(a!=b and {a,b}=={c,d})
    return r,s,t-r*s,p

def Q(C,h,vec):
    a,b,m=vec[:3]
    return C*(1-h)*a*b-h*(m*m-(a+b)**2)

def case(q,left,right):
    h=1-q
    a,b,m,g,k,z,r1=I=trio(measure(5,left,q),q,0,1,2)
    def moved(ids):
        return [(ids[i],ids[j],v) for i,j,v in right]
    c,d,n,u,v,t,r2=J=trio(measure(5,right,q),q,0,1,2)
    A=a+b
    B=c+d
    T=a*d+b*c
    N=a*c+b*d
    law=measure(8,left+moved([0,1,5,6,7]),q)
    r,s,V,p=probs(law,0,1,2,5)
    assert r==1-(1-r1)*(1-r2)/(1-h*r1*r2)
    assert p==(1-r)*T
    assert q*V==(1-r)*((1-h*r)*(m*n-A*B)+q*r*T)
    assert V>=max(r,s)*p
    assert (2-h*r)*p<h*V or (2-h*s)*p>=h*V
    if s>r:assert (2-h*s)*p-h*V>=q*(1-h*r)*p/2
    assert 2*h*h*V<=(2*h+(1+h)*(1-h*max(r,s)))*p
    if A>=(1+h)*z or B>=(1+h)*t:
        assert (2-h*max(r,s))*p>=h*V
    for ids,f in [((0,2,1,5),k*u),((0,5,1,2),v*g)]:
        x,y,C,p0=probs(law,*ids)
        assert C>=max(x,y)*p0 and p0>=h*C
        assert p0-h*C==(1-r)*(1-h*r)*f

    par=measure(7,left+moved([0,1,2,5,6]),q)
    aa,bb,mm,*_=P=trio(par,q,0,1,2)
    L=1-h*A*B-q*T
    assert aa==((1-B)*a+(1-A)*c+q*a*c)/L
    assert bb==((1-B)*b+(1-A)*d+q*b*d)/L
    assert mm==(m+n-(1+h)*m*n)/(1-h*m*n)

    ser=measure(8,left+moved([0,2,5,6,7]),q)
    X,Y,M,G,K,Z,_=L=trio(ser,q,0,1,2)
    _,_,_,gg,kk,zz,_=S=trio(ser,q,0,1,5)
    assert (gg,kk,zz)==(u+G*v+(1+h)*(1-Y)*t,K*v,Z*v+Y*t)
    for C in [2, F(5,2), 3, 4, F(21,5), 3+1/h]:
        if min(Q(C,h,I),Q(C,h,J))>=0:
            assert 2*h*V<=(2*h*r+C*(1-h*r))*p
            assert Q(C,h,P)>=0
        if Q(C,h,L)>=0 and (Q(C,h,J)>=0 or Y*(C-1+h)<=(C-2)*(1+h)):
            assert Q(C,h,S)>=0
    if X+Y>=(1+h)*Z and (c+d>=(1+h)*t or 2*Y<=1+h):
        assert gg+kk>=q*zz
    if A>=(1+h)*z and B>=(1+h)*t:
        assert aa+bb>=(1+h)*P[5]
    return p>0,s>r

def main():
    rng=Random(42013)
    def graph():
        E=list(combinations(range(5),2))
        E.remove((0,1))
        return [(i,j,F(rng.randrange(1,10),rng.randrange(1,15)))
                for i,j in rng.sample(E,rng.randrange(1,7))]
    counts=Counter()
    for q in (F(1,1000),F(1,9),F(1,2),F(7,9),F(99,100)):
        for j in range(60):
            a,b=graph(),graph()
            counts[case(q,a,b if j%4 else a)]+=1
    print('graph pairs',sum(counts.values()),'self pairs',75)
    print('counts by (p>0,s>r)',sorted(counts.items()))
    assert counts[True,True] and counts[True,False]
if __name__=='__main__':
    if not __debug__:raise ValueError('enable assertions')
    main()
