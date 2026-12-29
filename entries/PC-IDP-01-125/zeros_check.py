"""Exact finite-graph checks for characteristic functions and their first zeros."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt
from collections import Counter

if not __debug__:
    raise SystemExit('Enable assertions.')

stats=Counter()
nodes=range(4)
edges=list(combinations(nodes,2))
bit=[1<<i for i in nodes]

def multiply(p,q):
    a,b=p
    c,d=q
    return a*c-b*d,a*d+b*c

def characteristic(data,angles):
    # At each site the sine and cosine share the same omitted denominator.
    # All mixed derivatives then have one common positive scaling factor.
    ab=[0]*16
    for signs,w in data:
        z=(w,0)
        for sign,(c,b) in zip(signs,angles):
            z=multiply(z,(c,sign*b))
        negative=sum(1<<i for i,s in enumerate(signs) if s<0)
        for m in range(16):
            ab[m]+=(-1)**((m&negative).bit_count())*z[m.bit_count()%2]
    x=ab[0]
    first=[-ab[i] for i in bit]
    second=[[-ab[i^j] for j in bit] for i in bit]
    delta=[[first[i]*first[j]-x*second[i][j] for j in nodes] for i in nodes]
    for i,j in product(nodes,repeat=2):
        assert delta[i][j]>=0
        stats['nonnegative discriminants']+=1
        if not x:
            continue
        for k in nodes:
            third=ab[bit[i]^bit[j]^bit[k]]
            deriv=x*(second[i][k]*first[j]+first[i]*second[j][k]
                     -first[k]*second[i][j]-x*third)-2*first[k]*delta[i][j]
            assert deriv**2<=4*delta[i][j]*delta[i][k]*delta[j][k]
            stats['third derivative tests']+=1
    if x==0:
        stats['zero arguments']+=1

def series(data):
    total=sum(w for s,w in data)
    m=[F(sum(w*sum(s)**(2*i) for s,w in data),total) for i in range(11)]
    cumul=[0]
    moments=[0]
    for j in range(1,11):
        k=m[j]-sum(comb(2*j-1,2*i-1)*cumul[i]*m[j-i] for i in range(1,j))
        cumul.append(k)
        value=F((-1)**(j-1)*j,factorial(2*j))*k
        assert value>0
        moments.append(value)
        if j>=3:
            assert value*moments[1]**(j-2)>=moments[2]**(j-1)
            stats['reciprocal Jensen bounds']+=1
    return moments[1:]

def first_zero(data):
    # y=cos(2t) reduces the uniform four-spin polynomial to degree two.
    freq=Counter()
    for s,w in data:
        freq[abs(sum(s))]+=w
    a=2*freq[4]
    b=freq[2]
    c=freq[0]-freq[4]
    assert a>0 and b*b-4*a*c>=0
    assert -2*a+b<=0 and a-b+c>=0 and a+b+c>0
    total=sum(freq.values())
    scale=10**6
    def lower_sqrt(i,j):
        q=sum(w*s[i]*s[j] for s,w in data)
        assert 0<=q<=total
        return F(isqrt(q*scale**2//total),scale)
    row=max(sum(lower_sqrt(i,j) for j in nodes) for i in nodes)
    assert row>=1
    z=2/row
    # For 0<=z<=2 the omitted alternating cosine tail is nonnegative.
    low=1-z*z/2+z**4/24-z**6/720
    assert 2*a*low+b>0 and a*low**2+b*low+c>0
    stats['first zero bounds']+=1

def main():
    for pattern in ((2,)*6,(2,3,4,2,3,5)):
        archive=[]
        for graph in range(64):
            counts=[]
            for s in product((1,-1),repeat=4):
                w=1
                for e,(i,j) in enumerate(edges):
                    if graph>>e&1 and s[i]==s[j]:
                        w*=pattern[e]**2
                counts.append((s,w))
            for angles in product(((1,0),(0,1),(3,4),(5,-12)),repeat=4):
                characteristic(counts,angles)
            first_zero(counts)
            archive.append(series(counts))
        for graph in range(64):
            for k in range(6):
                if graph>>k&1:
                    continue
                for a,b in zip(archive[graph],archive[graph|(1<<k)]):
                    assert a<=b
                    stats['edge addition tests']+=1
    for key,count in sorted(stats.items()):
        print(key,count)
    print('All 64 labeled four-site graphs passed at each of two coupling profiles.')
    print('Each present coupling is the natural logarithm of the assigned integer.')
    print('These checks do not address infinite-volume or uniform scaling limits.')

if __name__=='__main__':
    main()
