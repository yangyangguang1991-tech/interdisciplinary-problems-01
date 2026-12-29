from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json,sys
def require(x):
 if not x:raise ValueError("bad")
G=10**8; D=10**10; q=F(5983195,10**7); target=F(180655025,10**8);B=F(271,2*10**6)
rho0=F(60,100);rho1=F(46,100)
W0=F(38,10**6);W1=F(245,10**6)
def mean(c,e):
 return (c[0]+2*c[1]*q+c[2]*q*q+2*c[3]*e+2*c[4]*q*e+c[5]*e*e)
def read():
 L,H=json.loads(Path(__file__).with_name("ordered.json").read_text("utf8"))
 lo=[];hi=[]
 for l,r,*row in L:
  c=[F(x,D) for x in row[:6]]
  a,b,d,f=[F(x,D) for x in row[6:]]
  vals=[mean(c,e)+2*(a+b*q+d*e)*z+f*z*z-(target+B)*e for e in [F(1,4000),F(366,1000)] for z in [F(l,G),F(r,G)]]
  lo.append((l,r,vals))
 for l,r,*row in H:
   c=[F(x,D) for x in row]
   for a,b in [(580,605),(470,490)]:
    require(r<=a or l>=b or a<=l<r<=b)
   L=F(l,1000);R=F(r,1000)
   def charge(e):
    return sum([rho*wt*e if r<=ll else wt*(F(rr,1000)-e) if l<rr else F(0) for (rho,wt,ll,rr) in [(rho0,W0,580,605),(rho1,W1,470,490)]])
   vals=[mean(c,e)-(target)*e-charge(e) for e in [L,R]]
   hi.append((l,r,vals))
 return lo,hi
if __name__=='__main__':
 lo,hi=read()
 require(len(lo)==25 and len(hi)==34)
 low=[(z/e,l,r,e) for l,r,v in lo for z,e in zip(v,[F(1,4000)]*2+[F(366,1000)]*2)]
 high=[(z/F(e,1000),l,r,e) for l,r,v,*_ in hi for z,e in zip(v,[l,r])]
 print("low",len(low),min(low))
 print("high",len(high),min(high))
 slack=min(min(low)[0],min(high)[0],F(5803,31250000))
 require(slack==F(637329019338173,800000000000000000000))
 frequency=(1-q)*(target+B+slack)/(target+B-F(1,4000000))
 print("threshold",frequency)
 require(frequency>F(40168073,10**8))
 print("floor of 10^15 times threshold",int(frequency*10**15))
 print("PASS endpoint audit only, conditional on Long's pointwise bounds")
