"""Independent count by partition recurrence on vertex subsets, no edge enumeration."""
from math import prod
from fractions import Fraction as F

# Path labels are repeated here in a different order.
def graph(y=1531163,subdivision=False):
    for i in range(7):
        for j in range(i+1,8):
            pair=(i,j)
            if pair in [(0,1),(6,7)]:continue
            if j==7 and i in (3,4,5):v,l=119260,265
            elif j==6 and i==2:v,l=y,39
            elif j==6 and i in (0,1):v,l=53583,909
            elif i==2 and j in (3,4,5):v,l=7829674,10
            elif i in (0,1) and j in (3,4,5):v,l=3361440,26
            else:continue
            yield (1<<i)|(1<<j),F(1,l) if subdivision else F(v,10**8)

def partitions(edges):
    # Connected weight on each induced subgraph via the least vertex.
    edges=list(edges)
    allsets=[prod([F(1)+v for e,v in edges if e&S==e]) for S in range(256)]
    conn=[F(0)]*256
    for S in range(1,256):
        a=S&-S
        conn[S]=allsets[S]
        U=(S-1)&S
        while U:
            if a&U:conn[S]-=conn[U]*allsets[S^U]
            U=(U-1)&S
    A,B,C,T,P=([F(0)]*9 for _ in range(5))
    count=0
    def visit(S,blocks,wt):
        nonlocal count
        if not S:
            count+=1
            i,j,k,l=[next(b for b in blocks if b>>v&1) for v in (0,1,6,7)]
            t=[A,B,C,T][(i==j)+2*(k==l)]
            if i!=j and {i,j}=={k,l}:t=P
            t[len(blocks)]+=wt
            return
        U=S
        while U:
            if (S&-S)&U:visit(S^U,blocks+[U],wt*conn[U])
            U=(U-1)&S
    visit(255,[],F(1))
    assert count==4140
    return A,B,C,T,P

def val(C,q):
    s=F(0)
    for x in C[::-1]:s=q*s+x
    return s

def main():
    den=10**21
    # Compute the full conditional covariance numerator on partitions of H.
    for y in [0,1,2,1531163]:
        A,B,C,T,P=partitions(graph(y))
        coeff=[F(0)]*18
        for i in range(1,9):
            for j in range(1,9):
                c=T[i]*(A[j]+P[j])-B[i]*C[j]
                coeff[i+j]+=P[i]*(A[j]+P[j]+B[j]+C[j]+T[j])-c
                coeff[i+j+1]+=c
        assert not any(coeff[:4]+coeff[14:])
        v=[int(c*10**240) for c in coeff[4:14]]
        assert all(c*10**240==x for c,x in zip(coeff[4:14],v))
        if y==0:c0=v
        if y==1:c1=[u-t for u,t in zip(v,c0)]
        if y==2:
            c2=[(w-z-2*b)//2 for w,z,b in zip(v,c0,c1)]
            c1=[a-b for a,b in zip(c1,c2)]
        if y==1531163:
            assert v==[a+b*y+c*y*y for a,b,c in zip(c0,c1,c2)]
            fixed=v
    signature=lambda L:''.join('+' if n>0 else '-' if n<0 else '0' for n in L)
    assert list(map(signature,[c0,c1,c2,fixed]))==[
        '++++++++++','-++++++++0','++++++++00','-+++++++++']
    for k in [11207554721195722,11207554721208725]:
        for j in [0,1]:
            q=F(k+j,den)
            a,b,c=[val(v,q) for v in [c0,c1,c2]]
            assert b<0
            f=val(fixed,q) if k==11207554721195722 else 4*a*c-b*b
            assert f*(2*j-1)>0
    print('partition recurrence: 4140 partitions per input; signs and endpoints OK')
    A,B,C,T,P=partitions(graph(subdivision=True))
    weight=26**6*10**3*909**2*39*265**3
    sizes=[T[1],T[1]+C[2]+P[2],T[1]+B[2]+P[2],
           T[1]+B[2]+C[2]+P[2]+A[3]]
    sizes=[x*weight for x in sizes]
    assert sizes==[2745995003438988821,48532505376895461077,
                   350363554127435316515,6192298626368348601635]
    print('uniform connected counts verified',*[int(x)for x in sizes])

if __name__=='__main__':
    if not __debug__:raise ValueError('enable assertions')
    main()
