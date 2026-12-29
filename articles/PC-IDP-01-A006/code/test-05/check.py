"""Exact corner verifier, Python 3.9+. Run: python verify.py"""
import sys,json,hashlib,base64,itertools
from functools import lru_cache
D=10**16
S=10**12
Q=10**24
def check(ok):
    if not ok: raise ArithmeticError("invalid certificate")
def log12(x,y):
    check(y<=x<=2*y)
    a=(x-y)*Q//(x+y)
    v=a
    r=0
    for j in range(1,59,2):
        r+=2*(v//j)
        v=v*a*a//(Q*Q)
    return r,r+1000
l2,h2=log12(2,1)
@lru_cache(None)
def neglog(x,y):
    if not x:return 0,0
    check(0<x<=y)
    n=0
    while x<y:
        x*=2
        n+=1
    a,b=log12(x,y)
    return max(0,n*l2-b),n*h2-a
def verify(case,cert,left,right,m):
    sub,depth=cert['sub'],cert['depth']
    check(sub in (1,2,4) and type(sub) is int and type(depth) is int and 0<=depth<=24)
    step=1<<depth
    H=D*step
    V=S*step
    X=case['nodes']
    records=case['records']
    check(all(type(x) is int for x in X))
    for i in range(sub.bit_length()-1):
        check(all((a+b)%2==0 for a,b in zip(X,X[1:])))
        X=[u for a,b in zip(X,X[1:]) for u in (a,(a+b)//2)]+X[-1:]
    W=cert['cols']
    n=len(X)-1
    check(X[0]==0 and X[-1]==D and all(i<j for i,j in zip(X,X[1:])))
    check(len(W)==n+1 and all(len(r)==3 and all(type(i) is int and i>=0 for i in r)
          and 2*r[1]<=5*S for r in W))
    check(0<len(records)<255)
    costs=[]
    for s,a,u,g,*vec in records:
        check(0<s<D and 0<a<D and 0<=2*u<=s and u<=2*(D-s))
        shift=cert.get('shift',[0]*len(vec))
        check(len(shift)==len(vec) and all(type(h) is int for h in shift))
        adj=g*(Q//D)+sum(2*h*b-h*h*10**8 for h,b in zip(shift,vec))
        costs.append([adj-6*neglog(z,D*D)[1] for z in (s*a,s*(D-a),D*(D-s))])
    def weights(x):
        e=x*neglog(x,H)[0]+(H-x)*neglog(H-x,H)[0]
        return (x-m*(H//10**6))*Q,e-left*(H//10**6)*Q,right*(H//10**6)*Q-e,e
    @lru_cache(None)
    def point(i):
        a=min(i//step,n-1)
        t=i-step*a
        def blend(u,v):
            return (step-t)*u+t*v
        x=blend(X[a],X[a+1])
        return x,weights(x),tuple(map(blend,W[a],W[a+1]))
    def gap(i,j,score):
        x,(p,q,r,h),(k,l,w)=point(i)
        y,(a,b,c,e),(f,g,t)=point(j)
        u,v,z=score
        value=(h+e)*5*(H//2)+x*(H-y)*u+y*(H-x)*v+(H-x)*(H-y)*z
        return value*V-H*(p*f+q*g+r*t+a*k+b*l+c*w)
    cells=[(j*step,i*step) for i,j in itertools.combinations_with_replacement(range(n),2)]
    if cert['tree']:
        tree=base64.b64decode(cert['tree'],validate=True)
    else:
        check(depth==0)
        tree=case['indices']
    pos=leaves=splits=0
    margin=H*H*Q*V
    size=step
    while cells:
        split=[]
        for i,j in cells:
            k=tree[pos];pos+=1
            if k==255:
                check(size>=2)
                split.append((i,j))
                splits+=1
                continue
            check(0<=k<len(records))
            leaves+=1
            for u,v in itertools.product((i,i+size),(j,j+size)):
                margin=min(margin,gap(u,v,costs[k]))
        size//=2
        cells=split+[(i+size,j) for i,j in split]+[(i+size,j+size) for i,j in split]+[(i,j+size) for i,j in split if i!=j]
    check(pos==len(tree) and margin>0)
    return 4*leaves,splits,margin*10**12//(H*H*Q*V)
def load(file):
    return json.loads(open(file,encoding="utf-8-sig").read())
if __name__=="__main__":
    raw=open("r23-tables.json","rb").read()
    check(hashlib.sha256(raw).hexdigest()=="dc3b8fd5578d5348d27acc2fb1c7de2642c016f8bdfdafd09a1e23f04d3716eb")
    original=json.loads(raw)[:9]
    low=load("low.json")
    high=load("high.json")
    check(all(type(k) is int and 0<=k<9 for k,l,r,z in low))
    check(all(z["tree"] and "shift" not in z for l,r,row,z in high))
    bands=sorted(low,key=lambda t:t[1])+[[9+i,l,r,z] for i,(l,r,row,z) in enumerate(high)]
    tables=original+[row for l,r,row,z in high]
    current=200
    corners=splits=0
    worst=10**12
    for k,left,right,cert in bands:
        check(type(left) is int and type(right) is int and left==current and right>left)
        check((k<9 and right<=350000) or (k>=9 and left>=350000))
        a,b,c=verify(tables[k],cert,left,right,597000 if k<9 else 598900)
        print(k,left,right,a,b,c)
        current=right;corners+=a;splits+=b;worst=min(c,worst)
    check(current==700000 and worst>0)
    print("PASS threshold / 1e6",401100,"corners",corners,"splits",splits,"gap x 1e12 >=",worst)
    print("K x 1e12 <=",max(z[0] for k,l,r,c in bands for z in c["cols"]))
