"""Complete exact finite search for entropy equality, standard MUBs over F_27 and F_81.
Run with Python 3. No floating point or library outside the standard library.
Element x=sum x_i t^i is encoded by sum x_i 3^i. For n=3, t^3=t+2.
For n=4, t^4=t+1. All polynomial identities use the prime field F_3.
"""
from itertools import product
from collections import Counter
from math import prod

def rref(rows,cols):
    rows=[list(row) for row in rows]
    r=0
    pivots=[]
    for j in range(cols):
        for i in range(r,len(rows)):
            if rows[i][j]%3:
                break
        else:
            continue
        rows[r],rows[i]=rows[i],rows[r]
        c=rows[r][j]%3
        rows[r]=[x*c%3 for x in rows[r]]
        for i,row in enumerate(rows):
            if i!=r and row[j]%3:
                k=row[j]
                rows[i]=[(x-k*y)%3 for x,y in zip(row,rows[r])]
        pivots.append(j)
        r+=1
    return rows[:r],pivots

def ns(rows,cols):
    rows,piv=rref(rows,cols)
    for j in range(cols):
        if j in piv: continue
        v=[0]*cols
        v[j]=1
        for i,row in zip(piv,rows):
            v[i]=-row[j]%3
        yield v

def solve(n):
    q=3**n
    m=(q+1)//2
    I=range(q)
    dig=[[i//(3**j)%3 for j in range(n)] for i in I]
    def pack(x):
        return sum((a%3)*(3**i) for i,a in enumerate(x))
    def mul(u,v):
        w=[0]*(2*n-1)
        for i,a in enumerate(dig[u]):
            for j,b in enumerate(dig[v]):
                w[i+j]+=a*b
        for i in range(2*n-2,n-1,-1):
            w[i-n+1]+=w[i]
            w[i-n]+=w[i]*(2 if n==3 else 1)
        return pack(w[:n])
    table=[[mul(a,x) for x in I] for a in I]
    assert all(sorted(table[i])==list(I) for i in range(1,q))
    def power(x,d):
        y=1
        while d:
            if d&1: y=table[x][y]
            d//=2
            x=table[x][x]
        return y
    norm=[power(x,(q-1)//2) for x in I]
    trace=[pack([sum(dig[power(x,3**i)][j] for i in range(n)) for j in range(n)]) for x in I]
    assert set(trace)==set(norm)=={0,1,2}
    tr=[[trace[table[a][x]] for x in I] for a in I]
    sq=[power(x,2) for x in I]
    W=[[1]*q]+[[tr[t][x] for x in I] for t in [3**j for j in range(n)]]+[
            [tr[t][sq[x]] for x in I] for t in [3**j for j in range(n)]]
    W2=[[(u*v)%3 for u,v in zip(a,b)] for i,a in enumerate(W) for b in W[i:]]
    # Necessary constraints on e: sum s e z^alpha=0 through degree n-2.
    Wp=W if n==3 else W2
    phi=[[ (tr[a][sq[x]]+tr[b][x])%3 for x in I] for a,b in product(I,repeat=2)]
    # All normalized sign words via Norm + trace terms + constant.
    if n==3:
        terms=[(0,0,norm)]
    else:
        ext=[x for x in I if power(x,9)==x]
        assert len(ext)==9
        x4=[power(x,4) for x in I]
        x10=[power(x,10) for x in I]
        terms=[(a,d,[(norm[x]+tr[a][x4[x]]+tr[d][x10[x]])%3 for x in I])
               for a in I for d in ext]
    dim=Counter()
    tests=0
    reps=0
    hits=Counter()
    eg={}
    orbit=[]
    for a,d,y in terms:
        for b in I:
            v=[(u+w)%3 for u,w in zip(y,tr[b])]
            for c in range(3):
                if v.count((-c)%3)!=q-m: continue
                s=[[0,1,-1][(j+c)%3] for j in v]
                S=[x for x in I if s[x]]
                assert len(S)==m
                # Set e to zero at an information set for the affine phase functions.
                _,piv=rref([[w[x] for x in S] for w in W],m)
                h=len(piv)
                assert h==2*n+1
                cols=[x for j,x in enumerate(S) if j not in piv]
                Z=list(ns([[(s[x]*w[x])%3 for x in cols] for w in Wp],len(cols)))
                dim[len(Z)]+=1
                for u in product(range(3),repeat=len(Z)):
                    reps+=1
                    e=[0]*q
                    for j,x in enumerate(cols):
                        e[x]=sum(t*k[j] for t,k in zip(u,Z))%3
                    # Exact all-frequency test: norm of the Eisenstein sum is 0 or q.
                    for row in phi:
                        r=[0,0,0]
                        for x in S:
                            r[(e[x]+row[x])%3]+=s[x]
                        i,j=r[0]-r[2],r[1]-r[2]
                        if i*i-i*j+j*j not in (0,q): break
                    else:
                        tag=(len(Z),sum(s),bool(any(e)))
                        hits[tag]+=1
                        eg.setdefault(tag,(a,d,b,c,tuple(u)))
                        orbit.append((a,d,b,c,tuple(u)))
                tests+=1
    print('n',n,'q',q,'weight m',m,'number of normalized candidates',len(terms)*q*3)
    print('weight retained',tests,'phase quotient dimensions',dict(dim),'phase representatives',reps)
    print('passing representatives',len(orbit),'histogram',dict(hits),'example (a,d,b,c,phase)',eg)
    print('all projective rays',len(orbit)*q*3**(2*n))
    print('representatives',orbit)
    if n==3:
        assert len(orbit)==13 and all(a==d==c==0 and norm[b]==1 for a,d,b,c,u in orbit)
    if n==4:
        ans={(a,c) for a,d,b,c,u in orbit}
        assert len(ans)==40 and all(d==b==0 and not u for a,d,b,c,u in orbit)
        ans2={(power(x,9),pack([dig[power(x,10)][j]+dig[power(x,30)][j] for j in range(n)]))
              for x in I if norm[x]==2}
        assert ans==ans2
        print('n=4 verified parameterization by all c with norm -1.')
    return orbit

if __name__=='__main__':
    for n in [3,4]:
        solve(n)
