"""Pointwise tests for the new estimates. All comparisons use exact arithmetic."""
from itertools import product,combinations
from fractions import Fraction as Q
assert __debug__
cases=0
for d in range(8):
 for q in [Q(1,10),Q(2,3),Q(31,32),Q(1,1)]:
  h=1-q
  for a,b in product(range(d+1),repeat=2):
   if abs(a-b)>1:continue
   for x,y in product([-1,0,1],repeat=2):
    if x>y:continue
    assert q**b*y-q**a*x >= (q**d+h/2)*(y-x)-h
    cases+=1
print('Oriented differences',cases)
def partition(E):
 v=list(range(4))
 for i,j in E:
  a,b=v[i],v[j]
  v=[t if t!=b else a for t in v]
 return len(set(v)),(v[0]==v[2])+2*(v[1]==v[2])+4*(v[0]==v[1])
edges=list(combinations(range(4),2))
states=[partition(e for n,e in enumerate(edges) if i>>n&1) for i in range(64)]
tests=0
for weights in product([0,1,3],repeat=6):
 for t in [Q(1,8),Q(1,2),Q(9,10),Q(1023,1024)]:
  mass=[Q(0)]*8
  for mask,(k,state) in enumerate(states):
   W=t**k
   for j,w in enumerate(weights):
    if mask>>j&1:W*=w
   mass[state]+=W
  N,A,B,C,D=map(mass.__getitem__,[0,1,2,4,7])
  Z=sum(mass);U=A+B;S=N+U;T=S+t*(C+D)
  P=(U+t*D)*S
  Q0=U*T
  assert P-Q0==t*(D*N-C*U)
  assert 0<=(1-t)*(P-Q0)<=t*min(A,B)*T
  assert ((U+D)/Z-(U+t*D)/T)*Z*T==(1-t)*(D*N-C*U)
  assert (1-t)*(P**2-Q0**2)<=2*t*A*B*T**2
  tests+=1
print('Three-terminal evaluations',tests)
