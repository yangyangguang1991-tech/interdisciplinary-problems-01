"""Rational enumeration of all affine vertices and the 943 transitions."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
import refine41 as r

def solve(M):
    M=[list(map(F,row)) for row in M]
    for i in range(6):
        j=next((j for j in range(i,6) if M[j][i]),None)
        if j is None:return
        M[j],M[i]=M[i],M[j]
        M[i]=[x/M[i][i] for x in M[i]]
        for j in range(6):
            if i!=j and M[j][i]:
                M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    return tuple(row[6]for row in M),tuple(row[7]for row in M)

def vertices():
    # u_1,u_2,u_3,w_1,w_2,w_3 followed by constant and slope of demand.
    I=[tuple(int(i==j)for j in range(6)) for i in range(6)]
    G=[x+(0,0) for x in I]
    for i in range(3):
        J=tuple(int(i!=j) for j in range(3))
        G.append(I[i][:3]+J+(0,1))
        G.append(J+(1,1,1)+(1,2))
    seen=set()
    rank=0
    for M in combinations(G,6):
        sol=solve(M)
        if not sol:continue
        rank+=1
        A,B=sol
        lo,hi=F(0),None
        for row in G:
            c=sum(x*y for x,y in zip(row,A))-row[6]
            d=sum(x*y for x,y in zip(row,B))-row[7]
            if d==0 and c<0:break
            if d>0:lo=max(lo,-c/d)
            if d<0:hi=-c/d if hi is None else min(hi,-c/d)
        else:
            if hi is not None and (hi<=0 or hi<lo):continue
            assert lo==0 and hi is None,(A,B,lo,hi)
            seen.add(sol)
    print('bases',924,'full rank',rank,'feasible vertices',len(seen))
    return seen

cols=[(0,i) for i in r.one]+[(i,4)for i in r.one]+[(2,3),(1,3),(1,2)]
def coded():
    def unpack(i):
        if i<14:return [(r.plain[i],1)]
        a,L=list(r.p.covers())[i-14]
        assert a==1
        return [(tuple(sorted(e)),r.t)for e in L]
    L=[]
    for row in r.Q[14:]:
        sums=Counter()
        d=0
        for i,c in row:
            if i>=14:d+=c
            for e,v in unpack(i):sums[e]+=c*v
        assert set(sums)<=set(cols) and d in (1,2)
        A=tuple(F(sums[e]%r.t,d)for e in cols)
        B=tuple(F(sums[e]//r.t,d)for e in cols)
        L.append((A,B))
    return L

def split(V):
    for a,b in V:
        U=[i for i in range(3) if a[i] or b[i]]
        for bits in product([0,1],repeat=len(U)):
            def place(e):
                v=[F(0)]*6
                for i,h in zip(U,bits):v[i+3*h]=e[i]
                return tuple(v)+e[3:]
            yield place(a),place(b)

def main():
    V=vertices()
    L=coded()
    assert len(V)==28 and len(set(L))==116 and set(L)==set(split(V))
    A=sorted({a for a,c in L})
    B=sorted({c for a,c in L})
    def transition(a,d):
        for m in [1,2]:
            for c in [y for x,y in L if x==a]:
                for E in combinations_with_replacement([x for x,y in L if y==d],m):
                    if all(z+sum(e)<=m*x+y for x,y,z,*e in zip(a,d,c,*E)):
                        return m
        raise ValueError((a,d))
    hist=Counter(transition(a,d) for a,d in product(A,B))
    print('oriented',len(L),'endpoints',len(A),len(B),'transitions',hist[1],hist[2])
    assert (len(A),len(B),hist[1],hist[2])==(23,41,623,320)
if __name__=='__main__':
    if not __debug__:raise ValueError('enable Python assertions')
    main()
