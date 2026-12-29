"""Exact auxiliary checks for the four-arc middle layer."""
from fractions import Fraction as F
from math import comb
from itertools import product
from collections import Counter

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def evaluate(coeffs, x):
    return sum(a*x**k for k, a in enumerate(coeffs))


def con(f, g, k):
    return sum(f[i]*g[k-i] for i in range(k+1))


def algebra():
    small = [(64,40,4),(48,32,4),(336,72,6),(928,160,10),(1824,296,16)]
    rows = [(300,77,5),(5928,3048,473,23),(262,1929,661,77,3),
            (2790,11391,2468,137),(1053840,912084,232847,23736,853)]
    for n in range(10,21):
        x, b = n-10, n-2
        C = [comb(n,j)*F(2,b)**j for j in range(13)]
        A = [0,0]+C[2:]
        B = [0,0,0]+C[3:]
        H = [A[j]-B[j+1] for j in range(12)]
        factors = [F(2*n*(n-1),9*b**4), F(2*n*(n-1),45*b**5),
                   F(4*n*(n-1),15*b**6),F(4*n*(n-1)*(n-3),945*b**6),
                   F(2*n*(n-1)*(n-3)*(n-4),4725*b**8)]
        for j in range(9):
            lhs = (6*B[j] - (4*A[j-1] if j>=1 else 0)
                   + (A[j-2] if j>=2 else 0))
            if j < 4:
                assert lhs == 0
            else:
                assert lhs*j*(j-1)*b*b/C[j-2] == evaluate(small[j-4],x)
        for j in range(11):
            k = j-2
            coefficient = (con(B,C,k)+con(B,C,k-1)-2*con(H,B,k)
                           + con(H,H,k)+con(H,H,k-1)-2*con(H,C,k-1))
            assert coefficient == (0 if j<6 else factors[j-6]*evaluate(rows[j-6],x))
        # Check the identity for the multiplier of D after separating D^2.
        d = [-2,F(-2*(3*n-2),b),F(-(5*n*n-12),b*b),
             F(-(3*n*n+4),b*b),F(2*n,b*b),-C[2]]
        for t in range(1,7):
            def numerator(D):
                a = D-1-C[1]*t
                u = a-C[2]*t*t
                h = a-u/t
                return t*t*((1+t)*u*D-2*h*u+(1+t)*h*h-2*t*h*D)
            assert numerator(1)-numerator(0) == (1+t)+evaluate(d,t)
            assert numerator(2)-2*numerator(1)+numerator(0) == 2*(1+t)
    print("Polynomial tables verified at 11 interpolation nodes.")


class Poly(Counter):
    """Nonnegative polynomial in ten variables with four bits per exponent."""

    def __add__(self, other):
        result = self.copy()
        result.update(other)
        return result

    def __mul__(self, other):
        result = Poly()
        for m, x in self.items():
            for n, y in other.items():
                result[m+n] += x*y
        return result


def matching():
    one = Poly({0: 1})
    x,y,z,w,i,j,k,l,u,v = (Poly({1 << (4*r): 1}) for r in range(10))
    A,B,C,D = (one+t+s for t,s in zip((x,y,z,w),(i,j,k,l)))
    Q, R = one+u, one+v
    L = Q*R*A*B*C*D
    H = L + u*R*(B*C*D*y+A*B*D*w) + v*Q*(A*C*D*x+A*B*C*z)
    F = u*B*D + v*A*C + u*v*(one+x+i+y+j)*(one+z+k+w+l)
    left = H*H*H
    right = F*F*(one+x)*(one+y)*(one+z)*(one+w)*L
    assert (len(left), len(right)) == (351104,139749)
    assert all(left[m] >= a for m,a in right.items())
    print("Matching comparison, monomials on each side", len(left), len(right))


def trial(left, right, matrix, top_budget=None):
    m, l = len(left),len(right)
    sink = m+l+1
    edges = ([(0,1+i) for i,r in enumerate(left) for _ in range(r)]
             + [(1+i,m+1+j) for i,j in matrix]
             + [(m+1+j,sink) for j,r in enumerate(right) for _ in range(r)])
    n=len(edges)
    cuts=[]
    for state in product((False,True), repeat=sink-1):
        inside=(True,*state,False)
        cuts.append(sum(1<<k for k,(u,v) in enumerate(edges)
                        if inside[u] and not inside[v]))
    # Individual probabilities with denominator seven, allowing repetitions.
    numer=[(3*i*i+5*i+1)%6+1 for i in range(n)]
    counts=[0]*(len(matrix)+1)
    for mask in range(1<<n):
        value=min((cut & mask).bit_count() for cut in cuts)
        weight=1
        for j,x in enumerate(numer):
            weight *= x if (mask>>j)&1 else 7-x
        counts[value]+=weight
    assert sum(counts)==7**n
    def compare(k,budget):
        U, V = sum(counts[k:]),sum(counts[k+1:])
        if V==0:
            return
        # Find a rational parameter whose upper tail k lies below U
        # and whose upper tail k+1 lies above V.
        lo,hi=0,1<<60
        def tail(j,x):
            return sum(comb(budget,i)*x**i*((1<<60)-x)**(budget-i)
                       for i in range(j,budget+1))
        scale=1<<(60*budget)
        while hi-lo>1:
            p=(lo+hi)//2
            if tail(k,p)*7**n <= U*scale:
                lo=p
            else:
                hi=p
        assert tail(k,lo)*7**n <= U*scale
        assert tail(k+1,lo)*7**n >= V*scale
    if top_budget is None:
        for k in range(1,len(matrix)):
            compare(k,n)
    else:
        compare(len(matrix)-1,top_budget)
    print("Arcs",n,"middle",len(matrix),"states",1<<n,"budget",top_budget or n)


if __name__=="__main__":
    matching()
    algebra()
    full=list(product(range(2),repeat=2))
    trial((2,2),(3,3),full)
    trial((4,1),(2,3),full)
    trial((2,3),(3,2),full)
    trial((2,3),(3,2),full[1:])
    trial((2,2),(2,3),full,5)
    trial((3,1),(2,2),[(0,0),(0,0),(0,1),(1,1)],4)

