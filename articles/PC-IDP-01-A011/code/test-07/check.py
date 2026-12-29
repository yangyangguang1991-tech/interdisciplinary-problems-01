"""Exact Gram certificate for the four-terminal obstruction. Python 3.9+."""
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from hashlib import sha256
I = tuple(range(4))
def indices():
    for k in range(5):
        for p in combinations_with_replacement(combinations(I,k),2):
            if p!=((0,3),(1,2)):
                yield p
B = list(indices())
def check(x):
    if not x:
        raise ValueError('certificate failed')

# The five local states in order are 0, pair, left-center, right-center, all.
arms = [(i,) for i in range(5)]+[(0,1),(2,4),(3,4)]
def partition(i,j):
    # center is 4. Only equalities of labels matter.
    def local(t,x,y):
        return [(x,y),(x,x),(4,y),(x,4),(4,4)][t]
    return local(i,0,1)+local(j,2,3)

def minor(p,r,c):
    # Minors of the equivalence relation matrix are 0 or a sign.
    x,y = [tuple(p[i] for i in a) for a in (r,c)]
    if len(set(x))<len(x) or sorted(x)!=sorted(y):
        return 0
    u = [y.index(i) for i in x]
    return (-1)**sum(i>j for i,j in combinations(u,2))

@lru_cache(None)
def triple(p,i,j):
    # Elementary congruence M=(I+t E_ij) S (I+t E_ij)^T
    def replace(r):
        return tuple(j if a==i else a for a in r)
    w,d,h=[],[],[]
    for r,c in B:
        w.append(minor(p,r,c))
        d.append((i in r)*minor(p,replace(r),c)+
                 (i in c)*minor(p,r,replace(c)))
        h.append((i in r and i in c)*minor(p,replace(r),replace(c)))
    return w,d,h

def data():
    # Average multiplied by 4. The two separation probabilities are b/2,c/2.
    def twice(X):
        return (2//len(X))*sum(k in (0,2,3) for k in X)
    for X,Y in product(arms,repeat=2):
        m=4//(len(X)*len(Y))
        P=[partition(x,y) for x,y in product(X,Y)]
        for i,j in product(I,repeat=2):
            rows=(triple(p,i,j) for p in P)
            w,d,h=([m*sum(r) for r in zip(*t)] for t in zip(*rows))
            yield twice(X),twice(Y),i,j,w,d,h

def equations():
    # Output order (1,e,f,ef), with a final homogenizing coordinate.
    for b,c,i,j,w,d,h in data():
        if i==j==0:
            for k,t in enumerate([4,2*b,2*c,b*c]):
                row=[0]*168
                row[k*42:(k+1)*42]=w
                yield [4*r for r in row]+[-4*t]
        yield [t*r for t in (b*c,-2*c,-2*b,4) for r in d]+[0]

def gram(A):
    # Store upper triangle.
    G=[[0]*169 for _ in range(169)]
    for r in A:
        v=[(i,t) for i,t in enumerate(r) if t]
        for i,t in v:
            for j,u in v:
                if i<=j:
                    G[i][j]+=t*u
    return G

def certificate():
    check(len(B)==42)
    A=list(equations())
    check(len(A)==1280 and all(len(r)==169 for r in A))
    text=''.join(' '.join(map(str,r))+'\n' for r in A)
    print('16 A, row-major SHA256',sha256(text.encode()).hexdigest())
    # Norm bound for perturbed directional rows using 2 |h| <= 1 + |h|^2
    q=lambda x:sum(i*i for i in x)
    V=sum(b*c*(2*q(d)+5*q(h)+112) for b,c,i,j,w,d,h in data())
    print('128 times weighted sum',V)
    check(V==956144 and V<128*7500)
    G=gram(A)
    # 6000 G - 256 I. Fixed-point Schur elimination rounded down
    # in Loewner order. All pivots are rigorously positive.
    scale=10**16
    for i in range(169):
        for j in range(i,169):
            G[i][j]*=6000*scale
        G[i][i]-=256*scale
    piv=[]
    for k in range(169):
        R=G[k]
        check(R[k]>0)
        piv.append(R[k])
        for i in range(k+1,169):
            for j in range(i,169):
                G[i][j]-=R[i]*R[j]//R[k]
            G[i][i]-=168-k
    check(min(piv)==7899483016614483595)
    print('minimum scaled pivot',min(piv))
    print('PASS 1280 rows, 169 positive pivots')
if __name__=='__main__':
    certificate()
