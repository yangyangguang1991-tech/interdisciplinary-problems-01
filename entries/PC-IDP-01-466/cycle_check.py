"""Integer certificate for the uniform sides of the six-cycle."""
from collections import Counter
from math import comb

def product(a,b):
    c=Counter()
    for (i,j),value in a.items():
        for (r,s),weight in b.items():
            c[i+r,j+s]+=value*weight
    return c

def power(a,n):
    c={(0,0):1}
    for _ in range(n):
        c=product(c,a)
    return c

def certificate():
    A={}
    B={}
    C={}
    for i in range(4):
        for j in range(4):
            a=comb(3,i)*comb(3,j)
            b=a if not i or not j else 3*int(i==j==1)
            d=a if min(i,j)>=2 else 0
            A[i,j]=a
            B[i,j]=b
            C[i,j]=a+3*b-d
    lhs=power(C,4)
    rhs=product(A,power(B,3))
    # Subtract explicitly. Counter subtraction would discard negative entries.
    assert all(0<=i<=12 and 0<=j<=12 for i,j in set(lhs)|set(rhs))
    Delta={(i,j):lhs[i,j]-256*rhs[i,j] for i in range(13) for j in range(13)}
    assert min(Delta.values())==0
    assert sum(v>0 for v in Delta.values())==81
    assert all(Delta[i,j]==Delta[j,i] for i,j in Delta)
    for i in range(13):
        print(i,*[Delta[i,j] for j in range(13)])
    print("Positive",sum(v>0 for v in Delta.values()),"zero",sum(v==0 for v in Delta.values()))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    certificate()
