"""Integer Fourier check of twisted transfer matrix construction.
Usage: python -X utf8 transfer.py 3 4 5 6 7
Only the standard library is used; there is no complex or floating arithmetic."""
from collections import Counter
from sys import argv

def field(n):
    q=3**n
    I=range(q)
    digits=[[x//(3**i)%3 for i in range(n)] for x in I]
    weights=[3**i for i in range(n)]
    def plus(x,y):
        return sum(k*((a+b)%3) for k,a,b in zip(weights,digits[x],digits[y]))
    # Find first primitive modulus t^n=C(t) by cycling through all nonzero vectors.
    for C in range(1,q):
        if C%3==0: continue
        minusC=plus(C,C)
        coeff=[0,C,minusC]
        x=1; L=[-1]*q; E=[]
        for j in range(q-1):
            if x==0 or L[x]>=0: break
            E.append(x);L[x]=j
            shift=x*3
            x=plus(shift%q,coeff[shift//q]) if shift>=q else shift
        if len(E)==q-1 and x==1: break
    assert len(E)==q-1 and x==1
    E+=E
    def times(x,y):
        return E[L[x]+L[y]] if x and y else 0
    cube=[E[(L[x]*3)%(q-1)] if x else 0 for x in I]
    assert E[(q-1)//2]==2
    c=1 if n%2 else 3
    def sign(x):
        a,b,d,e=1,0,0,1
        y=c
        for _ in range(n):
            a,b,d,e=plus(times(a,x),b),times(a,y),plus(times(d,x),e),times(d,y)
            x=cube[x];y=cube[y]
        return (0,1,-1)[plus(a,e)]
    s=[sign(x) for x in I]
    return C,c,s,[times(x,x) for x in I],digits

def check(n):
    C,c,s,sq,digits=field(n)
    q=3**n
    S=[x for x in range(q) if s[x]!=0]
    print('n',n,'C',C,'c',c,'support',len(S),flush=True)
    assert len(S)==(q+1)//2
    # All linear forms in x and x^2, in arbitrary dual coordinates.
    rows=[bytes(q)]
    for i in range(n):
        w=[digits[t][i] for t in sq]
        rows=rows+[bytes((r+t)%3 for r,t in zip(row,w)) for row in rows]+[
            bytes((r-t)%3 for r,t in zip(row,w)) for row in rows]
    # Use exact Eisenstein coordinates r+t*w, where w^2=-1-w.
    U=(1,0,-1)
    V=(0,1,-1)
    hist=Counter()
    for j,row in enumerate(rows):
        R=[U[v]*z for v,z in zip(row,s)]
        T=[V[v]*z for v,z in zip(row,s)]
        h=1
        while h<q:
            for k in range(0,q,3*h):
                for i in range(k,k+h):
                    ib=i+h;ic=i+2*h
                    a,b,d,e,f,g=R[i],T[i],R[ib],T[ib],R[ic],T[ic]
                    R[i]=a+d+f
                    T[i]=b+e+g
                    R[ib]=a-e-f+g
                    T[ib]=b+d-e-f
                    R[ic]=a-d+e-g
                    T[ic]=b-d+f-g
            h*=3
        H=Counter(r*r-r*t+t*t for r,t in zip(R,T))
        if H!={0:(q-1)//2,q:(q+1)//2}:
            print('failed at row',j,dict(H),flush=True)
            return False
        hist.update(H)
    print('all frequencies',q*q,'norm histogram',dict(hist),flush=True)
    return True
if __name__=='__main__':
    for n in (list(map(int,argv[1:])) or [3,4,5,6,7]):
        assert check(n)
