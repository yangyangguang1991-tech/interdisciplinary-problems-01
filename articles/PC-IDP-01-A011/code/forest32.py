"""Check the full square-free coefficient for the five-edge forest example."""
from itertools import combinations
edges=[(0,3),(0,4),(1,3),(1,4),(2,4)]
def parts(mask):
    comp=list(range(5))
    for i,(s,t) in enumerate(edges):
        if mask>>i & 1:
            a,b=comp[s],comp[t]
            if a==b:
                return None
            comp=[a if j==b else j for j in comp]
    a,b,c,d=comp[:4]
    return [1,int(a==b),int(c==d),int(a==b and c==d),
            int(a==c and b==d and a!=b),int(a==d and b==c and a!=b)]
tables=[parts(m) or [0]*6 for m in range(32)]
def coeff(i,j):
    return sum(tables[m][i]*tables[31-m][j] for m in range(32))
zy=coeff(0,4)+coeff(0,5)
zj=coeff(0,3)
pr=coeff(1,2)
square=coeff(4,4)+coeff(5,5)-2*coeff(4,5)
assert (zy,zj,pr,square)==(2,4,0,0)
print("ZY ZJ PR square residual",zy,zj,pr,square,zy-zj+pr-square)
