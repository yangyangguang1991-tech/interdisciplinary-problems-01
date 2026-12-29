"""Exact symmetry reduction of the connected eighteen-point systems.
Use Python 3.11 or later, alongside eighteen.py and with assertions enabled.
The output is independent of the order of the back-substitution basis.
"""
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import permutations,product

def rref(rows):
    rows=[list(map(F,v)) for v in rows]
    h=0
    for j in range(12):
        p=next((i for i in range(h,len(rows)) if rows[i][j]),None)
        if p is None:
            continue
        rows[p],rows[h]=rows[h],rows[p]
        rows[h]=[x/rows[h][j] for x in rows[h]]
        for i,v in enumerate(rows):
            if i!=h and v[j]:
                rows[i]=[x-v[j]*y for x,y in zip(v,rows[h])]
        h+=1
    return tuple(tuple(v)for v in rows[:h])

pattern={(i,2*j+((i^(10>>(3*(i//2)+j)))&1))
         for i in range(6) for j in range(3)}
maps=[tuple(2*p[i//2]+((i^(e>>(i//2)))&1) for i in range(6))
      for p in permutations(range(3)) for e in range(8)]
aut=[(p,q,d) for p,q in product(maps,repeat=2)
     if {(p[i],q[j])for i,j in pattern}==pattern for d in (0,1)]

def trans(space,T):
    p,q,d=T
    rows=[]
    for v in space:
        a=[v[i]-v[p[0]]for i in p]
        b=[v[j+6]-v[q[0]+6]for j in q]
        rows.append(b+a if d else a+b)
    return rref(rows)

def canonical(w):
    return tuple(sorted(tuple(sorted(edge)) for edge in w))

def trword(w,T):
    p,q,d=T
    def point(i,j):
        x=p.index(i)
        y=q.index(j)
        return (y,x) if d else (x,y)
    return canonical([(point(*a),point(*b)) for a,b in w])

from itertools import product
from math import lcm

def exhibit(V,w):
    rows=[]
    for row in V:
        m=lcm(*(v.denominator for v in row))
        rows.append(tuple(int(v*m) for v in row))
    for u in product([0,1,-1,2,-2,3,-3,4,-4,5,-5,6,-6],repeat=len(rows)):
        v=tuple(sum(a*x for a,x in zip(u,col)) for col in zip(*rows))
        if any(len(set(z))<6 or tuple(t%3 for t in z)
               not in [(0,0,1,1,2,2),(0,0,2,2,1,1)] for z in (v[:6],v[6:])):
            continue
        if all((v[a]-v[c])%2 for (a,b),(c,d) in w):
            print('Witness',*v)
            return
    raise AssertionError('Missing witness')

def analyze(S):
    print("automorphisms",len(aut))
    print("raw matchings",len(set(canonical((tuple(a),tuple(b))for a,b in w)for m,k,w,R in S)))
    print("matching orbits",len(set(min(trword(w,T)for T in aut)for m,k,w,R in S)))
    sub=defaultdict(list)
    for m,k,w,R in S:
        space=rref(R)
        sub[space].append(w)
    print("raw spaces",Counter(map(len,sub)))
    orb={}
    words=defaultdict(set)
    for V,ww in sub.items():
        ops=[(trans(V,T),T)for T in aut]
        rep=min(ops)[0]
        orb[rep]={v for v,t in ops}
        for w in ww:
            for v,t in ops:
                if v==rep:
                    words[rep].add(trword(w,t))
    print("spaces up to symmetry",Counter(map(len,orb)))
    print("orbits before inclusion",len(orb))
    def pairlabel(x):
        return ''.join(map(str,x))
    reps=sorted(orb,key=lambda u:(-len(u),u))
    assert len(aut)==24
    assert len(set(canonical((tuple(a),tuple(b))for a,b in w)for m,k,w,R in S))==107
    assert len(set(min(trword(w,T)for T in aut)for m,k,w,R in S))==27
    assert Counter(map(len,sub))=={2:63,3:27,4:3}
    assert Counter(map(len,orb))=={2:10,3:8,4:2}
    maximal=[]
    for i,V in enumerate(reps):
        sup=[j for j,U in enumerate(reps)if len(U)>len(V)
             and any(len(rref(W+V))==len(W)for W in orb[U])]
        print("Space",i,"dimension",len(V),"images",len(orb[V]),"in larger classes",sup)
        if not sup:
            maximal.append(i)
            for row in V:
                print(" ", " ".join(map(str,row)))
            print("One matching", ' '.join(pairlabel(a)+pairlabel(b)for a,b in min(words[V])))
            exhibit(V,min(words[V]))
            for u in words[V]:
                assert {t for pair in u for t in pair}==pattern
                assert all(v[x]+v[6+y]==v[r]+v[6+s]
                           for (x,y),(r,s) in u for v in V)
    assert maximal==[0,1,4,5,8,9,10,15]
    print("Maximal representatives",maximal)


if __name__=="__main__":
    import eighteen
    S=[]
    for j in (7,21,37):
        eighteen.analyze(6,10,j,S)
    assert len(S)==124 and all(m==10 for m,k,w,b in S)
    analyze(S)
