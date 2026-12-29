"""Exact pair tests, Python 3.9+. No external packages.
Usage: python r24eight-pairs.py high.json
   or: python r24eight-pairs.py file1.json file2.json ...
Read the first 9 groups from the sibling file r23-tables.json.
Each high input is [lo,hi,row,cert] or a list of these.
Verifies the supplied records, not entropy coverage or the corner tests.
"""
import sys, json, math, hashlib, itertools
from pathlib import Path
from decimal import Decimal, localcontext

D = 10**16
L = 10**105

def require(ok):
    if not ok: raise ArithmeticError("invalid pair data or failed test")

def trial(p):
    # This part can only suggest positive rational tangent parameters.
    a,b,c,d = (x/p[4] for x in p[:4])
    i,j,k,l = a,b,c,d
    for step in range(85):
        f = i*j+k*l+(i+j)*(k+l)
        g = i*j*(k+l)+k*l*(i+j)
        h = i*j*k*l
        t = max(f,math.sqrt(g),h**(1/3))
        for _ in range(12):
            vt=g/t; wt=h/(t*t)
            delta=(f+vt+wt-t)/(1+(vt+2*wt)/t)
            t+=delta
            if abs(delta)<1e-15*t: break
        ii=a*((t+i)/(1+j+k+l))**(1/3)
        jj=b*((t+j)/(1+i+k+l))**(1/3)
        kk=c*((t+k)/(1+i+j+l))**(1/3)
        ll=d*((t+l)/(1+i+j+k))**(1/3)
        if abs(i-ii)<2e-15*i and abs(j-jj)<2e-15*j and abs(k-kk)<2e-15*k and abs(l-ll)<2e-15*l:break
        i,j,k,l=ii,jj,kk,ll
    return [round(x*L) for x in (i,j,k,l)],round(t*L)

def retry(p):
    # More accurate fallback. Final comparisons are still always integers.
    with localcontext() as ctx:
        ctx.prec=72
        a=[Decimal(x)/p[4] for x in p[:4]]
        b=a[:]
        def cb(x):
            y=Decimal(float(x)**(1/3))
            for _ in range(4):y=(2*y+x/(y*y))/3
            return y
        for _ in range(235):
            i,j,k,l=b
            f=i*j+k*l+(i+j)*(k+l)
            g=i*j*(k+l)+k*l*(i+j)
            h=i*j*k*l
            t=max(f,g.sqrt(),cb(h))
            for _ in range(12):
                v=g/t;w=h/(t*t)
                t+=(f+v+w-t)/(1+(v+2*w)/t)
            y=[x*cb((t+z)/(1+sum(b[:q])+sum(b[q+1:]))) for q,(x,z) in enumerate(zip(a,b))]
            if all(abs(u-v)<Decimal('1e-39')*u for u,v in zip(b,y)):break
            b=y
        return [round(x*L) for x in b],round(t*L)

def certify(p,price,suggest):
    nums,base=suggest(p)
    if base<=0 or min(nums)<=0:return False
    r=base**4
    den=math.prod(base+n for n in nums)-r
    m=[n*base**3 for n in nums]
    m.append(den-sum(m))
    if min(m)<=0:return False
    # exp(price / D^2) <= (1 - price/(D^2 * 2^100))^(-2^100).
    S=10**80
    delta=(D*D)<<100
    require(delta>price)
    E=(delta*S+delta-price-1)//(delta-price)
    for _ in range(100):E=(E*E+S-1)//S
    H=math.prod(den-q for q in m[:4])
    inv=(r+den)*S*D**12
    common=E*H
    for k in range(4):
        if common*p[k]**3*(r+m[k])>inv*m[k]**3*(den-m[k]):return False
    return common*p[4]**3<=inv*m[4]**3

def exact(i,j):
    a,b,c,d,*u=i
    w,x,y,z,*v=j
    t=a*w+c*y
    p=[t*h*g for h in (b,D-b) for g in (x,D-x)]
    p.append(D**4-sum(p))
    require(min(p)>0)
    price=(d+z)*(D//2)+sum(r*s for r,s in zip(u,v))
    if certify(p,price,trial):return 0
    if certify(p,price,retry):return 1
    return -1

def main():
    raw=Path(__file__).with_name('r23-tables.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest()=='dc3b8fd5578d5348d27acc2fb1c7de2642c016f8bdfdafd09a1e23f04d3716eb')
    low=json.loads(raw)[:9]
    extra=[]
    for path in sys.argv[1:] or [Path(__file__).with_name('high.json')]:
        s=json.loads(Path(path).read_text(encoding='utf-8-sig'))
        if len(s)==4 and not isinstance(s[0],list):s=[s]
        extra.extend(s)
    require(len(extra)>0)
    total=bad=refined=0
    for name,row in [((a,b),row) for a,b,row,cert in extra]+[('low '+str(k),row) for k,row in enumerate(low)]:
        rec=row['records']
        require(rec and len({len(x) for x in rec})==1)
        for x in rec:
            require(len(x)>=4 and all(type(t) is int for t in x))
            s,a,u=x[:3]
            require(0<s<D and 0<a<D and 0<=2*u<=s and u<=2*(D-s))
        old=total
        for i,j in itertools.combinations_with_replacement(range(len(rec)),2):
            result=exact(rec[i],rec[j])
            if result<0:
                bad+=1
                if bad<=15:print("UNVERIFIED",name,i,j,flush=True)
            refined+=int(result!=0);total+=1
        print(name,'records',len(rec),'pairs',total-old,'cumulative',total,'refined',refined,'unverified',bad,flush=True)
    require(bad==0)
    print('PAIR CERTIFICATE PASSED',total)
if __name__=='__main__':main()
