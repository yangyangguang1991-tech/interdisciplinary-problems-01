"""Independent verification by enumerating all six vertex indicators."""
from collections import defaultdict
from itertools import combinations,product
from pathlib import Path
import sys

def both(T):
    return any(i!=r and j!=s for (i,j),(r,s) in combinations(T,2))

def convolution(a,b):
    c=defaultdict(int)
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            c[i+k,j+l]+=v*w
    return c

def cycle():
    E=[(i,j) for i in range(3) for j in range(3) if i!=j]
    A=defaultdict(int)
    B=defaultdict(int)
    C=defaultdict(int)
    for bits in product((0,1),repeat=6):
        t=[(i,j) for i,j in E if bits[i] and bits[j+3]]
        key=sum(bits[:3]),sum(bits[3:])
        A[key]+=1
        B[key]+=int(not t)
        C[key]+=1+3*int(not t)-int(both(t))
        assert both(t)==(min(key)>=2)
    lhs=convolution(convolution(C,C),convolution(C,C))
    rhs=convolution(convolution(A,B),convolution(B,B))
    table=[]
    for i in range(13):
        row=[lhs[i,j]-256*rhs[i,j] for j in range(13)]
        assert min(row)>=0
        table.append(row)
    assert sum(v>0 for row in table for v in row)==81
    return table

def dense_graphs():
    edges=list(product(range(3),repeat=2))
    n=0
    for m in range(512):
        E=[e for r,e in enumerate(edges) if m>>r&1]
        if min(sum(edge[i]==j for edge in E) for i,j in product(range(2),range(3)))<2:
            continue
        n+=1
        for bits in product((0,1),repeat=6):
            usable=[(i,j) for i,j in E if bits[i] and bits[3+j]]
            assert both(usable)==(min(sum(bits[:3]),sum(bits[3:]))>=2)
    assert n==34
    return n

def stationary():
    # Check the two substitutions and their elimination as identities
    # in a,b,d,alpha. The degree in each variable is at most four.
    n=0
    for a,b,d,k in product(range(5),repeat=4):
        e=b+k*(d-a)
        H=k*a-b
        U=a*a*(1+d)+2*a*d
        V=b*b*(1+e)+2*b*e
        first=2*a*(e+(1+a)*k)-(2*b+V+2*a*b)
        second=2*b*(d*k+1+b)-k*(2*a+U+2*a*b)
        assert first==2*(1+a)*H-2*(b-a)*e-b*b*(1+e)
        assert -second==2*(1+b)*H-2*(b-a)*k*d+k*a*a*(1+d)
        assert -second-first==k*a*a*(1+d)+b*b*(1+e)
        n+=1
    return n

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    a=cycle()
    print("Dense adjacency matrices",dense_graphs())
    print("Stationarity grid",stationary())
    print("Coefficient rows",len(a))
    p=Path(__file__).with_name("cycle-table.txt")
    if len(sys.argv)>1 and sys.argv[1]=="--compare":
        assert p.is_file()
        rows=[[int(v) for v in r.split()] for r in p.read_text("ascii").splitlines()[:13]]
        assert [row[0] for row in rows]==list(range(13))
        assert a==[row[1:] for row in rows]
        print("Both coefficient tables agree.")
