"""Check the separated-event recurrence by integer bisection and rational bounds."""
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise SystemExit("Assertions must be enabled.")

# A second integer bisection with rational coefficients. Brackets use 14 bits.
def proof(j):
 k=j-1
 # Verify waiting-polynomial coefficients against the binomial-tail basis
 def coeff(n,h):
  r=n-h
  v=[0]*(r+1)
  for t in range(r+1):
   for i in range(t+1):
    v[r-t+i]+=comb(n,h+t)*comb(t,i)*(-1)**i
  assert v==[comb(h+i-1,i) for i in range(r+1)]
  return v
 A=coeff(2*k,j);B=coeff(2*k,k);C=coeff(2*j,j);E=coeff(2*j,j+1)
 H=[C[0]]+[l-r for l,r in zip(C[1:],E)]
 assert min(H)>=0
 def poly(x,cs):
  z=0
  for c in reversed(cs):z=z*(1-x)+c
  return z
 def find(t,goal,upper):
  Z=1<<14
  q,r=t.numerator,t.denominator
  M=r*Z;cut=goal.numerator*M**(len(B)-1)*Z**k
  coeffs=[a*M**i for i,a in enumerate(reversed(B))]
  def cmp(z):
   tot=0
   for b in coeffs:tot=tot*(M-q*z)+b
   return tot*z**k*goal.denominator>=cut
  if not cmp(Z):return None
  lo,hi=0,Z
  while hi-lo>1:
   mid=(hi+lo)//2
   if cmp(mid):hi=mid
   else:lo=mid
  z=F(hi if upper else lo,Z)
  assert (z**k*poly(t*z,B)>=goal)==upper
  return z
 end=next(F(i,1024) for i in range(1025) if 2*F(i,1024)**(k*j)*poly(F(i,1024)**k,A)>=1)
 intervals=[(F(0),end,0)]
 total=F(0);count=0;min_slack=None
 while intervals:
  a,b,dep=intervals.pop()
  target=poly(b**k,A)
  low=find(a**j,target,False)
  high=find(b**j,poly(a**k,A),True)
  if low!=None and high!=None:
   assert low<=high
   v=low*a**j;V=high*b**j
   w=(low*(1-V))**k;W=(high*(1-v))**k
   U=(1-a**k)**k;den=(1-b**k)**k+a**k*w
   pmin=a**k*w/(U+b**k*W)
   cost1=U*b*high*poly(v,A)/(1-V)**k
   cost2=W**j*poly(pmin,H)/den**j
   if target>cost1+cost2:
    total+=b-a;count+=1
    slack=target-cost1-cost2
    if min_slack is None or min_slack>slack:min_slack=slack
    continue
  assert dep<30,(j,dep)
  c=(a+b)/2
  intervals.extend([(a,c,dep+1),(c,b,dep+1)])
 assert total==end
 return (j+1, count, str(total), int(min_slack*10**9//1))


if __name__ == "__main__":
    print("Coordinates,Intervals,Endpoint,Minimum margin lower bound in billionths")
    for j in range(2,8):
        print(*proof(j), sep=",", flush=True)
