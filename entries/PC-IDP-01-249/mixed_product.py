"""Exact checks of mixed scaling on finite graphs, including a loop and a parallel edge."""
from math import prod

def states(n,edges):
    rows=[]
    for a in range(1<<len(edges)):
        comp=list(range(n))
        for i,(x,y) in enumerate(edges):
            if a>>i&1:
                u,v=comp[x],comp[y]
                comp=[u if z==v else z for z in comp]
        x,y,z=comp[:3]
        typ=4 if x==y==z else 3 if x==y else 2 if z==y else 1 if z==x else 0
        rows.append((n-len(set(comp)),typ))
    return rows

def check(n,edges):
    table=states(n,edges)
    full=len(table)-1
    r=[x for x,y in table]
    assert r[full]==n-1
    m=len(edges)
    tests=pointwise=0
    for X in range(full+1):
        Y=full^X
        j0=r[X]+Y.bit_count()-r[Y]
        loss=r[X]+r[Y]-r[full]
        j=j0+loss
        L=[r[X]+(a&Y).bit_count()-r[a] for a in range(full+1)]
        assert min(L)==0 and max(L)==j0
        for a in range(full+1):
            u,v=a&X,a&Y
            delta=L[u|Y]+L[v]-L[a]-j0
            assert 0<=delta<=loss
            assert delta==r[Y]-r[u|Y]+r[a]-r[v]
        for num,den in ((2,3),(4,5),(11,12),(5,6)):
            w=[num**z*den**(j-z) for z in L]
            m0=[0]*5
            mt=[0]*5
            G=H=0
            for a,(rank,kind) in enumerate(table):
                mass=prod(2+i%3 if a>>i&1 else 1+i%2 for i in range(m))
                m0[kind]+=mass
                mt[kind]+=mass*w[a]
                G+=mass*w[(a&X)|Y]
                H+=mass*w[a&Y]
            Z=sum(m0)
            Zt=sum(mt)
            unit=den**j
            assert G*H>=num**j*Zt*Z
            # D(t)N(t)/Z(t) >= t^j D(1)N(1)/Z(1)
            assert mt[4]*mt[0]*Z>=num**j*Zt*m0[4]*m0[0]
            N,A,B,C,D=mt
            Tden=den*(N+A+B)+num*(C+D)
            assert 0<=(den-num)*(D*N-C*(A+B))<=min(A,B)*Tden
            assert mt[4]*Z>=G*m0[4] and mt[0]*Z>=H*m0[0]
            if max(j0,2)<=num<j and G*H>=num**num*den**(j-num)*Zt*Z:
                pointwise+=1
            tests+=1
    return tests,pointwise

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    clique=[(i,j) for i in range(4) for j in range(i)]
    graphs=[
        (3,[(0,1),(0,2),(1,2)]),
        (4,clique),
        (4,clique+[(1,0),(3,3)]),
        (6,clique+[(1,4),(4,5),(5,2)])]
    results=[check(n,edges) for n,edges in graphs]
    print("Partition and parameter tests",sum(x for x,y in results))
    assert sum(y for x,y in results)>0
    print("Strict degree savings at the tested points",sum(y for x,y in results))
