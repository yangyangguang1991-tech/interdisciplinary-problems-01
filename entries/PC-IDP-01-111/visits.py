from fractions import Fraction as F
from itertools import combinations, product
from math import prod
def kernels(weights):
 n=4;edges=list(combinations(range(n),2));m=len(edges)
 odd=[];weight=[];par=[[]for _ in range(16)]
 comps=[]
 for mask in range(64):
  marks=0;w=F(1);c=[1<<i for i in range(4)]
  for k,(i,j) in enumerate(edges):
   if mask>>k&1:
    w*=weights[k];marks^=(1<<i)^(1<<j)
    d=c[i]|c[j];c=[d if u&d else u for u in c]
  odd.append(marks);weight.append(w);par[marks].append(mask);comps.append(c)
 def corr(A,B=15):
  tot=F(0);num=F(0)
  for l in par[0]+([]if A==0 else par[A]):
   if any((l>>k)&1 and ((1<<i)|(1<<j))&B!=((1<<i)|(1<<j)) for k,(i,j)in enumerate(edges)):continue
   if odd[l]==0:tot+=weight[l]
   if odd[l]==A:num+=weight[l]
  return num/tot
 from functools import lru_cache
 @lru_cache(None)
 def g(i,j,v=15):
  if not v>>i&1 or not v>>j&1:return F(0)
  return corr((1<<i)^(1<<j),v)
 den=sum(weight[l]for l in par[0])
 visits={};count=0
 for a,d in product(range(n),repeat=2):
  masses=[F(0)]*16
  for x,y in product(par[(1<<a)^(1<<d)],par[0]):
   R=63^(x|y);t=R
   while True:
    w=weight[x]*weight[y]
    for k,z in enumerate(weights):
     if R>>k&1:w*=z*z if t>>k&1 else 1-z*z
    masses[comps[x|y|t][a]]+=w/den**2
    if not t:break
    t=(t-1)&R
  assert sum(masses)==g(a,d)
  for i,j in product(range(n),repeat=2):
   D2=sum(masses[t]*(g(i,j)-g(i,j,15^t))**2 for t in range(1,16))
   M=sum(masses[t]for t in range(1,16)if (t>>i&1)and(t>>j&1))
   assert M==g(i,j)*(g(a,i)*g(d,j)+g(a,j)*g(d,i))-D2
   assert M*(1-g(i,j)**2)<=g(i,j)*(g(a,i)*g(d,j)+g(a,j)*g(d,i))-g(i,j)**2*(g(a,i)*g(d,i)+g(a,j)*g(d,j))
   visits[a,d,i,j]=M;count+=1
 for A in product(range(4),repeat=4):
  a,b,c,d=A;pair=[(a,b,c,d),(a,c,b,d),(a,d,b,c)]
  j0=(sum(g(i,j)*g(k,l)for i,j,k,l in pair)-corr((1<<a)^(1<<b)^(1<<c)^(1<<d)))/2
  for wt in [(1,1,1,1),(-4,5,-2,3)]:
   lhs=sum(wt[z]*prod(g(x,z)for x in A) for z in range(4))**2
   rhs=j0*sum(wt[z]*wt[w]*sum(visits[i,j,z,w]*visits[k,l,z,w]for i,j,k,l in pair)for z,w in product(range(4),repeat=2))
   assert rhs>=0 and (3*lhs<=rhs or 3*(3*lhs-rhs)**2<=rhs**2)
   count+=1
 print('Two-visit checks and common-visit inequalities',count)
for vals in [(1,2,3,4,5,6),(0,2,0,4,0,0),(2,2,2,2,2,2)]:
 kernels([F(x,7) for x in vals])
print('All passed')