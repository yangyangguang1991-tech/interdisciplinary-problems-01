"""Exact determinant tables and graphic mask lists."""
assert __debug__
def cross(mask,x,y):
 v=list(range(7))
 for i,e in enumerate("04 02 56 46 36 14 26 16 34".split()):
  if mask>>i&1:
   a,b=[v[int(t)]for t in e]
   v=[a if u==b else u for u in v]
 def pair(w):return {v[int(t)] for t in w}
 return len(pair(x))==2 and pair(x)==pair(y)
left=[a for a in range(256)if cross(a,'05','34')and cross(255-a,'13','34')]
right=[[a for a in range(256)if cross(a+i,'05','13')]for i in (0,256)]
assert left==[21,23,53,55,85,117,149,151,213]
assert right==[[53,55,117],[133,135,197]]
print('Left',left)
print('Right',right)
cells=[[0]*5 for _ in range(4)]
for mask in range(256):
 s={0}
 for i,b in enumerate([1,2,4,8,3,5,9,14]):
  if mask>>i&1:s|={t^b for t in s}
 r=len(s).bit_length()-1
 assert 1<<r==len(s)
 h=4+mask.bit_count()-2*r
 assert 0<=h<=4
 cells[(mask&1)+2*(mask>>7)][h]+=1
def product(a,b):
 z=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return z
A,B,C,D=cells
Q=[16,-16,-68,-48,-11,-1]
R=[x-y for x,y in zip(product(A,D),product(B,C))]
assert R==product([1,1,-1,-1],Q)
assert cells==[[12,26,19,6,1],[8,24,24,8,0],[16,30,16,2,0],[12,26,19,6,1]]
print('Cells',cells)
print('Determinant',R)
for a in [34809158,34809159]:
 n=sum(t*a**i*10**(8*(5-i))for i,t in enumerate(Q))
 assert (1 if a==34809158 else -1)*n>0
 print('Endpoint',a,n)
