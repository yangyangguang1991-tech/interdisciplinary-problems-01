"""Rational inequalities for the Mellin estimate, using only the standard library."""
from fractions import Fraction as F
from math import factorial
assert __debug__
edges="04 05 16 19 28 2B 37 3A 49 4A 4B 59 5A 5B 67 68 6B 78 79 8A".split()
def partitions(s=(0,)):
 if len(s)==10:
  yield s
 else:
  for a in range(min(5,max(s)+2)):
   yield from partitions(s+(a,))
for removed in '12':
 E=[e for e in edges if '0' not in e and removed not in e]
 U=sorted(set(''.join(E)))
 assert len(U)==10 and len(E)==16
 ed=[(U.index(e[0]),U.index(e[1])) for e in E]
 mins=[17]*6
 counts=[0]*6
 for s in partitions():
  d=1+max(s)
  counts[d]+=1
  mins[d]=min(mins[d],sum(s[u]!=s[v] for u,v in ed))
 assert counts[1:]==[1,511,9330,34105,42525]
 assert mins[1:]==[0,2,4,7,9]
 print('Omitted terminal',removed,'minimum crossing counts',mins[1:])
mw=[0]*9
for m in range(256):
 S=set('12'+''.join(x for j,x in enumerate('456789AB') if (m>>j)&1))
 k=len(S)-2
 w=2*k-sum(set(e)<=S for e in edges)
 assert w>=0
 mw[k]=max(w,mw[k])
assert mw==[0,2,4,6,6,6,4,2,0]
print('Maximum radial weights',mw)
for j in range(10):
 if j==0:cost=1
 else:
  cross=15 if j==1 else 16
  keep=2*j if j<=4 else 2*j-2
  cost=15**j*10**(2*cross-keep)
 assert 2**30*F(10,9)**261*cost<2**171
print('Left boundary below 2^171')
def arctan_bounds(x):
 t=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(12))
 return t,t+x**25/25
a,b=arctan_bounds(F(1,5))
c,d=arctan_bounds(F(1,239))
lo,hi=F(31415926535,10**10),F(31415926536,10**10)
assert lo<16*a-4*d<16*b-4*c<hi
def sine(x,upper):
 assert 0<x<56
 t=lo*x/56
 approx=sum((-1)**k*t**(2*k+1)/factorial(2*k+1) for k in range(10))
 err=hi-lo
 lower=approx-err
 assert lower>0
 return approx+err+t**21/factorial(21) if upper else lower
g=F(1,18)*(lo/56/sine(10,True))**7
for j in range(1,26,2):
 if j==3:continue
 g*=(sine(abs(j-3),False)/sine(j+7,True))**(2 if j==1 else 7)
assert g*g>F(1,2**187)
assert F(56,115)<F(1,2)
assert 187*28+2*171*5==(285+17)*23
print('Cleared value squared above 2^-187')
print('Resulting exponent 285')
