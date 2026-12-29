"""Enumerate all signs from the necessary moments and all surviving phases."""
from itertools import combinations,product
F=list(product(range(3),repeat=2))
def mul(x,y):return ((x[0]*y[0]-x[1]*y[1])%3,(x[0]*y[1]+x[1]*y[0])%3)
def tr(x,y):return -mul(x,y)[0]%3
def phase(a,b,x):return (tr(a,mul(x,x))+tr(b,x))%3
def square(x):return mul(x,x)
def zero(xs):return all(sum(t)%3==0 for t in zip(*xs))
def check(sa):
 for a,b in product(F,repeat=2):
  vals=[0,0,0]
  for x,(s,e) in sa.items():vals[(phase(a,b,x)+e)%3]+=s
  A,B,C=vals
  assert A*A+B*B+C*C-A*B-A*C-B*C in (0,9)
assert __debug__
center=(0,0)
sets=[]
for A in combinations(F[1:],4):
 if not zero(A) or not zero(map(square,A)):continue
 sets.append(A)
 phases={tuple(phase(a,b,x) for x in A) for a,b in product(F,repeat=2)}
 assert phases=={e for e in product(range(3),repeat=4) if sum(e)%3==0}
 for e in phases:check({center:(-1,0),**{x:(1,t) for x,t in zip(A,e)}})
 assert len(phases)==27
assert len(sets)==2
print('Translated supports:',sets)
print('Norm tests:',2*27*81)
print('Projective rays:',len(F)*len(sets)*27)
for n in (3,4,5):
 q=3**n
 for b in [q-1]:
  if n==5:
   from math import gcd
   assert gcd(117,b)==gcd(111,b)==1
   assert 3+240//5+2==53
   assert 53*q**3*3==2281476213
   assert (3*242+48*1210+242+1)==q*q
 print(q,'rays',(q-1)*q**3//2)
