"""Independent reconstruction by forests, three-point interpolation and Bareiss."""
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product, permutations
from fractions import Fraction as Q

def check(test):
    if not test: raise ArithmeticError('certificate mismatch')

def select(a,b,h):
    ua,ub,ab=(a,4),(b,4),(a,b)
    return [(),(ab,),(ua,),(ub,),(ua,ub),
            (), (ua,), (ub,)][h], [(),(),(),(),(),(ab,),(ub,),(ua,)][h]

def outcomes(h,k):
    f,r=select(0,1,h)
    g,s=select(2,3,k)
    free=r+s
    for b in product((0,1),repeat=len(free)):
        label=list(range(5))
        for i,j in f+g+tuple(e for t,e in zip(b,free) if t):
            check(label[i]!=label[j])
            label=[x if x!=label[i] else label[j] for x in label]
        yield tuple(int(x==y) for x in label[:4] for y in label[:4])

I=list(range(4))
def minors(Z):
    for k in range(5):
        sets=list(combinations(I,k))
        for u in sets:
            for v in sets:
                if v<u or (u==(0,3) and v==(1,2)):continue
                t=0
                for p in permutations(v):
                    c=1
                    for i,j in combinations(p,2):
                        if i>j:c=-c
                    for i,j in zip(u,p):c*=Z[i][j]
                    t+=c
                yield t

@lru_cache(None)
def sample(S,i,j,t):
    # Apply the elementary matrix to rows and then columns.
    Z=[list(S[4*k:4*k+4])for k in I]
    Z[i]=[x+t*y for x,y in zip(Z[i],Z[j])]
    for row in Z:row[i]+=t*row[j]
    return list(minors(Z))

def construct():
    A=[]
    total=0
    for u,v in product(range(8),repeat=2):
        P=list(outcomes(u,v))
        b=sum(1-x[1] for x in P)*2//len(P)
        c=sum(1-x[11] for x in P)*2//len(P)
        check(sum((1-x[1])*(1-x[11]) for x in P)*4==b*c*len(P))
        for i,j in product(I,repeat=2):
            def vec(t):
                return [sum(l)*(4//len(P))
                        for l in zip(*(sample(x,i,j,t)for x in P))]
            f=vec(0)
            d=[(p-m)//2 for p,m in zip(vec(1),vec(-1))]
            h=[p-a-x for p,a,x in zip(vec(1),f,d)]
            check(vec(2)==[x+2*y+4*z for x,y,z in zip(f,d,h)])
            if i==j==0:
                for l,a in enumerate((4,2*b,2*c,b*c)):
                    A.append([4*z*int(r==l) for r in I for z in f]+[-4*a])
            A.append([z*t for t in (b*c,-2*c,-2*b,4)for z in d]+[0])
            total+=Q(b*c,4)*(Q(sum(x*x for x in d),16)+
                      Q(5,2)*(1+Q(sum(x*x for x in h),16))+1)
    check(total==Q(956144,128))
    return A

def run():
    A=construct()
    sha=sha256()
    for r in A:sha.update((' '.join(str(x) for x in r)+'\n').encode())
    print('independent SHA256',sha.hexdigest(),flush=True)
    check(sha.hexdigest()=='1583ca09c402f7e2c155e46254a1252d12018cadee34e4e6c321d4483cae5718')
    m=len(A[0])
    cols=[{i:t for i,t in enumerate(r) if t} for r in zip(*A)]
    M=[[0]*m for _ in range(m)]
    for j,y in enumerate(cols):
        for i,x in enumerate(cols[:j+1]):
            M[i][j]=6000*sum(x[k]*y[k] for k in x.keys()&y.keys())
        M[j][j]-=256
    last=1
    for k,r in enumerate(M):
        check(r[k]>0)
        for a in range(k+1,m):
            for b in range(a,m):
                u,v=divmod(M[a][b]*r[k]-r[a]*r[b],last)
                check(v==0)
                M[a][b]=u
        last=r[k]
    print('exact determinant: bits',last.bit_length(),'mod 1000000007',last%1000000007)
    print('PASS 169 leading principal minors')
if __name__=='__main__':run()
