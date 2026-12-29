"""Independent quartic equality census. Python 3.12 and NumPy 2.3."""
from collections import Counter
from itertools import product
import numpy as np

# Use Phi_5 rather than a trinomial. The order of 3 modulo 5 is four.
q=81
I=np.arange(q,dtype=np.int64)
digits=I[:,None]//(3**np.arange(4))%3
def pack(x):
    return (x%3)@(3**np.arange(4))

def field():
    # Circular convolution modulo X^5-1 followed by X^4=-1-X-X^2-X^3.
    a=np.zeros((q,q,5),dtype=np.int64)
    for i,j in product(range(4),repeat=2):
        a[:,:,(i+j)%5]+=np.outer(digits[:,i],digits[:,j])
    mul=pack(a[:,:,:4]-a[:,:,4:])
    assert np.all(np.sort(mul[1:],axis=1)==I)
    p=[np.ones_like(I)]
    for _ in range(80):
        p.append(mul[p[-1],I])
    tr=pack(sum(digits[p[k]] for k in (1,3,9,27)))
    assert tr.max()==2 and p[40].max()==2
    return mul,p,tr

def echelon(matrix):
    A=matrix.copy()%3
    row=0
    piv=[]
    for i in reversed(range(A.shape[1])):
        r=np.flatnonzero(A[row:,i])
        if not r.size:
            continue
        A[[row,row+r[-1]]]=A[[row+r[-1],row]]
        v=A[row]*A[row,i]%3
        A=(A-A[:,i,None]*v)%3
        A[row]=v
        piv.append(i)
        row+=1
    return A[:row],piv

def solve():
    mul,p,tr=field()
    dset=I[p[9]==I]
    assert len(dset)==9
    # The coefficients of x,x^2 in the polynomial basis span the same
    # phase function space as trace functionals, by nondegeneracy.
    B=np.column_stack((np.ones(q,dtype=np.int64),digits,digits[p[2]])).T
    W=np.array([u*v%3 for i,u in enumerate(B) for v in B[:i+1]])
    # Actual complete measurements. The sign of the frequency runs both ways.
    freq=(tr[mul[:,p[2]]][:,None,:]+tr[mul][None,:,:]).reshape(q*q,q)%3
    assert len(np.unique(freq,axis=0))==q*q
    dist=Counter()
    signs=[]
    phases=[]
    labels=[]
    for a,d in product(I,dset):
        base=p[40]+tr[mul[a,p[4]]]+tr[mul[d,p[10]]]
        coeff=(base+tr[mul])%3
        for c in range(3):
            for b in np.flatnonzero(np.count_nonzero((coeff+c)%3,axis=1)==41):
                s=(coeff[b]+c+1)%3-1
                idx=np.flatnonzero(s)
                _,piv=echelon(B[:,idx])
                assert len(piv)==9
                # Intersect the signed moment kernel with the nine gauge
                # equations before computing a basis for this intersection.
                A=np.vstack((W[:,idx]*s[idx],np.eye(41,dtype=np.int64)[piv]))
                H,pc=echelon(A)
                free=sorted(set(range(41))-set(pc))
                dist[len(free)]+=1
                for v in product(range(3),repeat=len(free)):
                    e=np.zeros(q,dtype=np.int64)
                    e[idx[free]]=v
                    e[idx[pc]]=(-H[:,free]@np.array(v,dtype=np.int64))%3
                    assert not np.any(A@e[idx]%3)
                    labels.append((int(a),int(d),int(b),c,len(free)))
                    signs.append(s)
                    phases.append(e)
    # Compute every norm without short circuiting. Extract the real
    # and imaginary coefficients in (1,sqrt(-3)), multiplied by two.
    re=np.array([2,-1,-1])
    im=np.array([0,1,-1])
    X=np.asarray(signs)*re[phases]
    Y=np.asarray(signs)*im[phases]
    u,v=re[freq].T,im[freq].T
    # Each product has denominator four, so the squared norm denominator is 16.
    passed=[]
    for a in range(0,len(labels),48):
        x,y=X[a:a+48],Y[a:a+48]
        norms=(x@u-3*(y@v))**2+3*(x@v+y@u)**2
        ok=np.all((norms==0)|(norms==16*q),axis=1)
        for k in np.flatnonzero(ok):
            assert not np.any(phases[a+k])
            assert np.all(np.count_nonzero(norms[k].reshape(q,q),axis=1)==41)
            passed.append(labels[a+k])
    # Recover the survivor set from the norm -1 parameters.
    cvals=pack(digits[p[10]]+digits[p[30]])
    target={(int(p[9][x]),0,0,int(cvals[x]),0) for x in I[p[40]==2]}
    assert len(passed)==len(target)==40 and set(passed)==target
    assert dist=={0:1008,1:40,2:2} and len(labels)==1146
    print('Weight-41 words by quotient dimension:',sorted(dist.items()))
    print('Phase representatives:',len(labels))
    print('Exact squared norms:',q*q*len(labels))
    print('Surviving parameters (a,c):',sorted((a,c) for a,d,b,c,h in passed))
    print('Rays:',len(passed)*q**3)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python without optimization.')
    solve()
