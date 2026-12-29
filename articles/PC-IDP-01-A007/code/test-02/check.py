"""Integer checks of (E1), (E2) and a three-point bound on induced boxes.
No external modules. Fields are i arctan(1/q)."""
from itertools import product
from functools import lru_cache

def require(ok):
    if not ok:raise ArithmeticError("identity failed")

def subsets(s):
    t=s
    while t:
        yield t
        t=(t-1)&s

def vertices(s):
    return [1<<i for i in range(s.bit_length()) if s>>i&1]

def run(n,edges,q):
    # A vertex mask denotes the product of its spins, multiplication is xor.
    V=(1<<n)-1
    d0=q*q+1
    @lru_cache(None)
    def stats(s):
        ed=[e for e in edges if e[0]&s and e[1]&s]
        L=vertices(s)
        rr=[0]*(V+1);ii=rr.copy();zz=rr.copy()
        for neg in [0]+list(subsets(s)):
            val=1
            for x,y,a,b in ed:
                val*=b+a if bool(neg&x)==bool(neg&y) else b-a
            re,im=val,0
            for x in L:
                sign=-1 if neg&x else 1
                re,im=q*re-sign*im,q*im+sign*re
            rr[neg]=re;ii[neg]=im;zz[neg]=val
        for a in (rr,ii,zz):
            for x in L:
                for u in [0]+list(subsets(s^x)):
                    a[u],a[u|x]=a[u]+a[u|x],a[u]-a[u|x]
        require(rr[0]>0 and zz[0]>0)
        return rr,ii,zz
    @lru_cache(None)
    def cross(u,v):
        a0=1
        for x,y,a,b in edges:
            if (x&u and y&v) or (x&v and y&u):
                a0*=b*b-a*a
        return a0
    @lru_cache(None)
    def conn(s,x,y):
        # Multiply away 4^|s| times product of (b^2-a^2) on s-edges.
        z=stats(s)[2]
        v=z[0]*z[x^y]
        for u in subsets(s):
            if u!=s and u&x and u&y:
                v-=conn(u,x,y)*cross(u,s^u)*stats(s^u)[2][0]**2
        require(v>=0)
        return v
    h=e=p=k=0;equal=0
    for s in subsets(V):
        r,i,z=stats(s)
        L=vertices(s)
        def C(x,y):
            return r[x^y]*r[0]+i[x]*i[y]
        for u in subsets(s):
            rem=s^u
            r0,_,z0=stats(rem)
            require(r0[0]**2*z[0]**2*d0**u.bit_count()>=r[0]**2*z0[0]**2)
            h+=1
        for x,y in product(L,repeat=2):
            b=0
            for u in subsets(s):
                if u&x and u&y:
                    b+=conn(u,x,y)*cross(u,s^u)*stats(s^u)[0][0]**2*d0**u.bit_count()
            require(b==C(x,y) and b>=0)
            p+=1
        for x,y,w in product(L,repeat=3):
            d=i[x^y^w]*r[0]-i[x]*r[y^w]
            top=i[y]*C(x,w)+i[w]*C(x,y)
            require(0<=d*r[0]<=top)
            t=top-d*r[0]
            require(t<=2*min(i[x]*C(y,w),i[y]*C(x,w),i[w]*C(x,y)))
            disc=4*C(x,y)*C(x,w)*C(y,w)-t*t
            require(disc>=0)
            equal+=int(disc==0)
            k+=1
            if any({u,v}=={y,w} for u,v,_,_ in edges):e+=1
    print(n,len(edges),q,"cuts",h,"edge derivatives (ordered)",e,
          "covariances",p,"triples",k,"zero discriminant",equal)

if __name__=="__main__":
    for dim in [2,3]:
        n=2**dim
        pairs=[(1<<i,1<<j) for i in range(n) for j in range(i+1,n)
               if (i^j).bit_count()==1]
        run(n,[(x,y,1,4) for x,y in pairs],16)
        run(n,[(x,y,j%4,6) for j,(x,y) in enumerate(pairs)],9)
    print("PASS integer identities")
