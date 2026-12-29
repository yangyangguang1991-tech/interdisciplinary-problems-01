"""Independent decimal arithmetic checker. Run: python crosscheck.py"""
import base64, hashlib, itertools, json, sys
from decimal import Decimal as D, Inexact, getcontext, localcontext
from functools import lru_cache
from pathlib import Path

def require(ok):
    if not ok: raise ArithmeticError('invalid data or inequality')
getcontext().prec = 260
getcontext().traps[Inexact] = True   # all operations outside logarithms are exact
half = D('0.5')
m = D('0.597')
require(D('0.59')<=m<D('0.6'))
def log(x, upper=False):
    require(0 < x <= 1)
    if x==1:return D(0)
    with localcontext() as c:
        c.prec = 70
        c.traps[Inexact] = False
        r = x.ln()                    # correctly rounded to nearest
        return r.next_plus() if upper else r.next_minus()
@lru_cache(None)
def h(x):
    return sum(-t*log(t,True) for t in (x,1-x) if t)
def d(p,q):
    return half*(p[0]+q[0])+sum(u*v for u,v in zip(p[1],q[1]))
def halves(interval):
    a,b = interval
    c = tuple((u+v)*half for u,v in zip(a,b))
    return (a,c),(c,b)
def gap(u,v,record,lo,hi):
    x,k,l,r = u
    y,K,L,R = v
    g,a,b,c = record
    cost = (D('2.5')-L+R)*h(x)+(D('2.5')-l+r)*h(y)
    cost += lo*(l+L)-hi*(r+R)-(x-m)*K-(y-m)*k
    return cost+(1-x*y)*g+6*(x*(1-y)*a+y*(1-x)*b+(1-x)*(1-y)*c)
def test(table,cert,lo,hi):
    shift = [D(z)*D('1e-8') for z in cert.get('shift',[])]
    before,after,records = [],[],[]
    for raw in table['records']:
        s,a,u,g,*v = (D(z)*D('1e-16') for z in raw)
        require(0<s<1 and 0<a<1 and 0<=u<=min(s/2,2-2*s))
        w = shift if 'shift' in cert else [D(0)]*len(v)
        require(len(v)==len(w))
        vv = [x-y for x,y in zip(v,w)]
        gg = g+sum(x*x-y*y for x,y in zip(v,vv))
        before.append((g,v)); after.append((gg,vv))
        records.append((gg,log(s*a),log(s*(1-a)),log(1-s)))
    pairs=0
    for i in range(len(records)):
        for j in range(i+1):
            require(d(before[i],before[j])==d(after[i],after[j]))
            pairs+=1
    xs=table['nodes']
    require(cert['sub'] in (1,2,4) and type(cert['sub']) is int)
    for _ in range(cert['sub'].bit_length()-1):
        require(all((x+y)%2==0 for x,y in zip(xs,xs[1:])))
        xs=[u for x,y in zip(xs,xs[1:]) for u in (x,(x+y)//2)]+xs[-1:]
    require(len(xs)==len(cert['cols']))
    nodes=[]
    for x,col in zip(xs,cert['cols']):
        k,l,r = (D(y)*D('1e-12') for y in col)
        require(min(k,l,r)>=0 and l<=D('2.5'))
        nodes.append((D(x)*D('1e-16'),k,l,r))
    require(nodes[0][0]==0 and nodes[-1][0]==1)
    intervals=list(zip(nodes,nodes[1:]))
    require(all(a[0]<b[0] for a,b in intervals))
    cells=[(b,a) for a,b in itertools.combinations_with_replacement(intervals,2)]
    tree=base64.b64decode(cert['tree'],validate=True) if cert['tree'] else table['indices']
    depth=pos=leaves=splits=0
    area=diag=D(0); worst=D('Infinity')
    while cells:
        require(depth<=cert['depth'])
        groups=[[] for _ in range(4)]
        for X,Y in cells:
            code=tree[pos];pos+=1
            require(X==Y or X[0][0]>=Y[1][0])
            if code==255:
                splits+=1
                a,b=halves(X); c,e=halves(Y)
                groups[0].append((a,c)); groups[1].append((b,c))
                groups[2].append((b,e))
                if X!=Y: groups[3].append((a,e))
                continue
            require(0<=code<len(records))
            leaves+=1
            dx=X[1][0]-X[0][0]; dy=Y[1][0]-Y[0][0]
            area+=dx*dy*(half if X==Y else 1)
            if X==Y:diag+=dx
            for p in X:
                for q in Y:
                    worst=min(worst,gap(p,q,records[code],lo,hi))
        cells=sum(groups,[]); depth+=1
    require(pos==len(tree) and area==half and diag==1 and worst>0)
    return 4*leaves,splits,pairs,worst

raw=Path('r23-tables.json').read_bytes()
require(hashlib.sha256(raw).hexdigest()=='dc3b8fd5578d5348d27acc2fb1c7de2642c016f8bdfdafd09a1e23f04d3716eb')
tables=json.loads(raw)[:9]
certs=json.loads(Path('low.json').read_text(encoding='utf-8-sig'))
for l,r,row,z in json.loads(Path("high.json").read_bytes()):
    certs.append([len(tables),l,r,z])
    tables.append(row)
current=200; checks=branches=pairtests=0
minimum=D('Infinity'); unique={}
for i,a,b,cert in sorted(certs,key=lambda t:t[1]):
    m=D("0.597") if i<9 else D("0.5989")
    require(0<=i<len(tables) and a==current and b>a)
    n,t,p,z=test(tables[i],cert,D(a)*D('1e-6'),D(b)*D('1e-6'))
    checks+=n;branches+=t;pairtests+=p;unique[i]=p
    current=b;minimum=min(minimum,z)
    print(i,a,b,n,t,p,int(z*10**12))
require(current==700000 and set(unique)==set(range(len(tables))) and sum(unique[i] for i in range(9))==57056)
print('PASS combined',1-m,'bands, corners, splits, shifted pair tests, unique pairs, floor(1e12 gap)')
print(len(certs),checks,branches,pairtests,sum(unique.values()),int(minimum*10**12))
