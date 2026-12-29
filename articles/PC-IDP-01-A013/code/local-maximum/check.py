"""Exact first and second derivatives of the two-probe determinant."""
from itertools import product
from math import prod, gcd
groups=[list(product((0,1),(3,4,5))), [(2,i) for i in (3,4,5)],[(6,0),(6,1)],[(6,2)],[(7,i) for i in (3,4,5)]]
edges=[(e,i) for i,v in enumerate(groups) for e in v]
def subsets():
    for mask in range(32768):
        comp=list(range(8))
        def union(a,b):
            x,y=comp[a],comp[b]
            for i in range(8):
                if comp[i]==x:comp[i]=y
        sel=[j for j in range(15) if mask>>j&1]
        for j in sel:union(*edges[j][0])
        h=len(set(comp))-1
        t=h-int(comp[6]!=comp[7])
        union(0,1)
        s=len(set(comp))-1
        u=s-int(comp[6]!=comp[7])
        yield sel,(h,s,t,u)

def jet(point, den, table, n):
    # Entry 0 is a bookkeeping index for values. The last is q.
    # For each monomial, log differentiation multiplies by exponents.
    # Subtract first derivatives on the diagonal to get ordinary derivatives
    # in the coordinate multipliers. All products have denominator den**44.
    m=n+1
    f=[[0]*m for i in range(4)]
    g=[[[0]*m for _ in range(m)] for i in range(4)]
    for (ix,powers),cnt in table:
        w=cnt*prod(point[j] for j in ix)*den**(15-len(ix))
        inds=[0,*[j+1 for j in ix]]
        for row,degree in enumerate(powers):
            val=w*point[-1]**degree*den**(7-degree)
            for j in inds:
                f[row][j]+=val
                for k in inds:g[row][j][k]+=val
                g[row][j][-1]+=degree*val
                g[row][-1][j]+=degree*val
            f[row][-1]+=degree*val
            g[row][-1][-1]+=degree*degree*val
    def combine(i,j,r,s):
        return g[i][r][s]*f[j][0]+g[j][r][s]*f[i][0]+f[i][r]*f[j][s]+f[i][s]*f[j][r]
    H=[[combine(1,2,r,s)-combine(0,3,r,s)for s in range(m)]for r in range(m)]
    for i in range(m):
        H[i][0]//=2
        H[0][i]//=2
    for i in range(1,m):H[i][i]-=H[0][i]
    return H, f[0][0]*f[3][0]+f[1][0]*f[2][0]

base=(
    33614465914836256300134787475277872732557753593545814885613,
    78296897532411693214894503646381736211475516844414557534245,
    535832704078625425074724326043784942997505175409875535617,
    15311663888535274817547071413011987695972792443042198907014,
    1192598373591151447045168479110504724630759850540234573906,
    11207554721383137849521847106919680349533455339566168156
)
def definite(A):
    # Fraction-free elimination. Dividing the strictly positive pivots by
    # the previous pivot implements the leading-minor recurrence.
    prev=1
    while A:
        pivot=A[0][0]
        assert pivot>0
        def value(i,j):
            b=A[i][j]*pivot-A[i][0]*A[0][j]
            q,r=divmod(b,prev)
            assert not r
            return q
        n=len(A)
        A=[[value(i,j) for j in range(1,n)] for i in range(1,n)]
        prev=pivot

def main():
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    point=[base[i] for _,i in edges]+[base[-1]]
    D=10**60
    items=(( (a,p),1) for a,p in subsets())
    h,S=jet(point,D,items,16)
    assert S>0
    assert all(abs(h[0][j])*10**60 < S for j in range(16))
    assert 4*S < 10**7*h[0][16] < 5*S
    vals=range(1,16)
    B=[[10**8*h[i][j]-(4*S if i==j else 0) for j in vals] for i in vals]
    common=gcd(*(v for row in B for v in row))
    definite([[t//common for t in row] for row in B])
    old=(33614465914836266,78296897532411714,535832704078626,
         15311663888535275,1192598373591152)
    assert all(abs(y*10**42-x)*10**14<x for x,y in zip(base,old))
    for n in (12,46):
        assert (10**n+1)**44-(10**n)**44 < 45*10**(43*n)
    assert 15*2*45 < 2*10**4
    assert 14*45 < 10**5
    q0=base[-1]
    a=q0*(10**46-1)//10**56
    b=(q0*(10**46+1)+10**56-1)//10**56
    assert b-a<=2
    print("32768 subsets and 15 positive leading minors")
    print("Relative activity radius 1e-12. Relative q radius 1e-46.")
    print("Strict bounds on 10^50 times the local maximum:", a,b)
    print("PASS rational center and curvature checks")
if __name__=="__main__":main()
