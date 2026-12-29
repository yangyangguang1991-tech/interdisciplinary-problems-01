"""Ternary projectors, supports, and exact recovery, Python standard library."""
from collections import Counter
from itertools import combinations, product

class Field:
    def __init__(self,n):
        q=self.q=3**n
        self.n=n
        self.K=range(q)
        digs=[[x//(3**j)%3 for j in range(n)] for x in self.K]
        self.digs=digs
        C={1:2,2:4,3:5,4:4,5:5,6:4,7:11,8:28}[n]
        def plus(x,y):
            return sum(3**j*((a+b)%3) for j,(a,b) in enumerate(zip(digs[x],digs[y])))
        corr=(0,C,plus(C,C))
        neg=[plus(i,i) for i in self.K]
        if n<=5:
            table=[[plus(i,j) for j in self.K] for i in self.K]
            self.add=lambda x,y:table[x][y]
        else:self.add=plus
        x=1;L=[-1]*q;E=[]
        for _ in range(q-1):
            assert x and L[x]<0
            L[x]=len(E)
            E.append(x)
            x=plus((x*3)%q,corr[(x*3)//q])
        assert x==1
        self.log=L
        E+=E
        self.neg=neg
        self.mul=lambda x,y:E[L[x]+L[y]] if x and y else 0
        self.p=lambda x,k:E[L[x]*k%(q-1)] if x else 0
        self.eta=lambda x:0 if not x else (-1)**(L[x]%2)
        self.ns=[x for x in self.K if self.eta(x)==-1]
        self.sq=[self.p(x,2) for x in self.K]
        self.cube=[self.p(x,3) for x in self.K]
        self.trace=[]
        for x in self.K:
            y=0
            for _ in range(n):
                y=self.add(y,x)
                x=self.cube[x]
            assert y in (0,1,2)
            self.trace.append(y)

    def signs(self,D):
        # Forward product with c'=-1/D. Reverse product uses c=(c')^(1/3).
        p,A,M,C=self.p,self.add,self.mul,self.cube
        c=self.neg[p(D,-1)]
        out=[]
        for x in self.K:
            a,b,d,e=1,0,0,1
            y=c
            for _ in range(self.n):
                a,b,d,e=A(M(a,x),b),M(a,y),A(M(d,x),e),M(d,y)
                x,y=C[x],C[y]
            out.append([0,1,-1][A(a,e)])
        return out

    def support(self,D):
        p,A,M,C=self.p,self.add,self.mul,self.cube
        c=self.p(self.neg[p(D,-1)],self.q//3)
        Z={A(C[z],self.neg[M(c,p(z,-1))]) for z in range(1,self.q)}
        S=set(self.K)-Z
        assert len(S)==(self.q+1)//2
        # D v^3-v = x^2
        v={A(M(D,C[z]),self.neg[z]):z for z in self.K}
        assert len(v)==self.q
        W={x for x in self.K if (self.eta(v[self.sq[x]]) if x else self.eta(2))==1}
        assert S==W=={i for i,b in enumerate(self.signs(D)) if b}
        return tuple(sorted(S))

def check_support(n):
    f=Field(n)
    shapes={f.support(D) for D in (f.ns if n<=5 else f.ns[:3])}
    assert len(shapes)==({1:1,2:2}.get(n,len(f.ns) if n<=5 else 3))
    print('n',n,'q',f.q,'different supports tested',len(shapes),flush=True)

def tomography(n):
    f=Field(n);q=f.q
    A,M,S=f.add,f.mul,f.sq
    maps={D:f.support(D) for D in f.ns}
    def shape(u,D):
        return maps[M(f.p(u,-2),D)]
    obs=set()
    for D in f.ns:
        for b in f.K:
            a=A(D,f.neg[S[b]])
            # Q(u,v)=(D-b^2)u^2 + 2buv - v^2
            obs.add(tuple([maps[D]]+[shape(A(A(a,f.neg[M(b,t)]),f.neg[S[t]]),D) for t in f.K]))
    obs=sorted(obs)
    assert len(obs)==({1:1,2:6}.get(n,q*(q-1)//2))
    hist=Counter()
    shared=set()
    for X,Y in combinations(obs,2):
        agree=tuple(i for i in range(q+1) if X[i]==Y[i])
        hist[len(agree)]+=1
        if len(agree)==4: shared.add(agree)
    print('centered q',q,'words',len(obs),'agreements',sorted(hist.items()),flush=True)
    if n==3:
        assert set(hist)=={0,2,4} and all(any(set(pair)<=set(t) for t in shared) for pair in combinations(range(q+1),2))
    if n<=3:
        for r in range(2,6):
            bad=[];good=0
            sharedall={cc for t in shared for cc in combinations(t,r)}
            for cols in combinations(range(q+1),r):
                if n==3:
                    if cols in sharedall:bad.append(cols)
                    else:good+=1
                elif len({tuple(x[i] for i in cols) for x in obs})==len(obs):good+=1
                else:bad.append(cols)
            print('fixed',r,'good',good,'bad',len(bad),'first bad',bad[:1])
            if r==4 and n>=3:assert set(bad)==shared and len(shared)==(q+1)*q*(q-1)//24
            if not bad:break
    if n==2:
        for cols in combinations(range(10),3):
            if len({tuple(x[i] for i in cols) for x in obs})==len(obs):
                print('q=9 first identifying triple',cols)
                break
        print('q=9 rows, columns infinity then 0..8')
        for x in obs:print(''.join('1' if a==maps[f.ns[0]] else '0' for a in x))

if __name__=='__main__':
    for n in range(1,9):check_support(n)
    for n in range(1,4):tomography(n)
    print('PASS')
