"""Exact signs in the second comparison with arbitrary bundle sizes."""
from math import comb
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

class Poly(Counter):
    def __add__(self, other):
        ans = Poly(self)
        ans.update(other if isinstance(other, Poly) else {(0,0):other})
        return ans
    __radd__ = __add__
    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly({k:other*v for k,v in self.items()})
        ans = Poly()
        for (i,j), u in self.items():
            for (a,b), v in other.items():
                ans[i+a,j+b] += u*v
        return ans
    __rmul__ = __mul__
    def __sub__(self, other):
        return self+(-1)*other
    def __rsub__(self, other):
        return (-1)*self+other

def check(x,y):
    p=x*y
    C=165-177*p
    d=2*(x+y)-4*p
    def A(z):
        return z*(3*p+d)*C
    def B(z):
        return z*(3*p*C+d*(3*C+200*p))
    for k,f in enumerate((B(x)+(A(y)-6*p*C)*(3-x),
                          B(x)*(3-y)+B(y)*(3-x)-6*p*C*(3-x)*(3-y))):
        rows=[(i-2,j,v) for (i,j),v in f.items() if v]
        assert all(0<=i<=4 and 0<=j<=4 for i,j,v in rows)
        values=[sum(v*comb(17-i,a-i)*comb(17-j,b-j)
                    for i,j,v in rows if i<=a and j<=b)
                for a in range(18) for b in range(18)]
        print("P",k+1,"tested",len(values),"minimum",min(values))
        assert min(values)==(36,144)[k]

u=Poly({(1,0):1})
v=Poly({(0,1):1})
check(u,u*v)
check(u*v,u)
for j in range(4,8):
    n=u+14
    f=36*(n-j+2)*(n-j+1)-14*j*(n-j+2)*(n-2)+2*j*(j-1)*(n-2)*(n-2)
    assert all(c>=0 for c in f.values())
    print("Degree",j,"quadratic",*[f[i,0] for i in range(3)])
