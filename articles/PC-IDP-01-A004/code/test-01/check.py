"""Exact enumeration with Eisenstein integers, standard F9 mutually unbiased bases."""
from itertools import combinations, product
from collections import Counter
from math import comb
def mul(a,b):
    u,v=a%3,a//3
    x,y=b%3,b//3
    return (u*x-v*y)%3+3*((v*x+u*y)%3)
def phi(a,b,j):
    return (mul(a,mul(j,j))+mul(b,j))%3
def base(a):
    return [[phi(a,b,j) for j in range(9)] for b in range(9)]
M=list(map(base,range(9)))
def scaled_prob(row,S,F):
    r=[0,0,0]
    for j,e in zip(S,F):
        r[(e-row[j])%3]+=1 if e<3 else -1
    x,y=r[0]-r[2],r[1]-r[2]
    return x*x-x*y+y*y
def passes(B,S,F):
    return all(scaled_prob(row,S,F) in (0,9) for row in B)
special=((2,3,4,5,8),(0,1,0,5,1))
for a,B in enumerate(M):
    Z=[scaled_prob(row,*special) for row in B]
    assert sorted(Z)==[0]*4+[9]*5
    print('a=',a,'support=',[b for b,t in enumerate(Z) if t])
checked=0
count=Counter()
survive=Counter()
solution=set()
for S in combinations(range(9),5):
    for tails in product(range(6),repeat=4):
        F=(0,)+tails
        checked+=1
        for a,B in enumerate(M):
            if not passes(B,S,F): break
            survive[a]+=1
        else:
            count[S]+=1
            solution.add((S,F))
assert checked==comb(9,5)*6**4 and special in solution
print('checked',checked,'survival by basis',dict(survive))
print('solutions',len(solution),'supports',len(count),'multiplicity distribution',Counter(count.values()))
def shift(j,t):
    return (j%3+t%3)%3+3*((j//3+t//3)%3)
def transform(S,F,r,t,a,b):
    pairs=sorted((shift(mul(j,r),t),e) for j,e in zip(S,F))
    S=tuple(j for j,e in pairs)
    E=[(e%3+phi(a,b,j))%3+3*(e//3) for j,e in pairs]
    F=tuple((e-E[0])%3+3*((e//3-E[0]//3)%2) for e in E)
    return (S,F)
orbit={transform(*special,r,t,a,b) for r in range(1,9) for t,a,b in product(range(9),repeat=3)}
print('affine and chirp orbit',len(orbit),'contained?',orbit<=solution,'full?',orbit==solution)
print('example smaller supports',list(count)[:3])
def is_line(X):
    return any({a,shift(a,t),shift(a,mul(2,t))}<=set(X) for a in X for t in range(1,9))
print('complements with lines',sum(is_line(set(range(9))-set(S)) for S in count))
print('cap complements',sum(not is_line(set(range(9))-set(S)) for S in combinations(range(9),5)))
