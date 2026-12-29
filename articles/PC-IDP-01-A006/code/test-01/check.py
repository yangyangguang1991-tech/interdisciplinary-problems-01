"""Read data on stdin. Verify the corner constraints with integer log enclosures.
No external code executed. Pair inequalities are an explicit premise."""
import sys,json,hashlib
from itertools import combinations_with_replacement,product
from functools import cache
D=10**16
Q=10**24
def series(x,y):
    a=(x-y)*Q//(x+y)
    v=a
    r=0
    for j in range(1,59,2):
        r+=2*(v//j)
        v=v*a*a//(Q*Q)
    return r,r+1000
l2,h2=series(2,1)
@cache
def neglog(x,y):
    if not x: return 0,0
    assert 0<x<=y
    j=0
    while x<y:
        x*=2
        j+=1
    a,b=series(x,y)
    return max(0,j*l2-b),j*h2-a
data=sys.stdin.buffer.read()
print('SHA-256',hashlib.sha256(data).hexdigest())
assert hashlib.sha256(data).hexdigest()=='dc3b8fd5578d5348d27acc2fb1c7de2642c016f8bdfdafd09a1e23f04d3716eb'
rows=json.loads(data)
low=200
total=0; limit=10**12
for case in rows:
    high=case['end'];X=case['nodes']; cols=case['columns']; recs=case['records']
    assert X[0]==0 and X[-1]==D and all(x<y for x,y in zip(X,X[1:]))
    assert all(min(k,l,r)>=0 and l<=5*D//2 for k,l,r in cols)
    E=[sum(t*neglog(t,D)[0] for t in [x,D-x]) for x in X]
    A=low*D*Q//10**6; B=high*D*Q//10**6
    def I(i,j):
        k,l,r=cols[j]
        return (X[i]-3*D//5)*Q*k+(E[i]-A)*l+(B-E[i])*r
    mul=max(c[0] for c in [cols[0],cols[-1]])
    h=max((max(c[0]-mul,0)*Q*10**8+e-1)//e for c,e in zip(cols,E) if e)
    bound=mul+(h*high*D+10**14-1)//10**14
    assert all(k*Q*10**8<=mul*Q*10**8+h*e for (k,l,r),e in zip(cols,E))
    minimum=Q*D*D
    assert len(case['indices'])==len(X)*(len(X)-1)//2
    for (i,j),idx in zip(combinations_with_replacement(range(len(X)-1),2),case['indices']):
        s,a,u,g,*v=recs[idx]
        assert 0<s<D and 0<a<D and 0<=2*u<=s and u<=2*(D-s)
        logs=[neglog(z,D*D)[1] for z in [s*a,s*(D-a),D*(D-s)]]
        for b,c in product([j,j+1],[i,i+1]):
            x,y=X[b],X[c]
            P=[x*(D-y),y*(D-x),(D-x)*(D-y)]
            t=(E[b]+E[c])*5*(D//2)+(D*D-x*y)*g*(Q//D)-6*sum(z*l for z,l in zip(P,logs))
            minimum=min(minimum,t-I(b,c)-I(c,b))
            total+=1
    val=minimum*10**12//(2*bound*D*Q)
    print(low,high,'gap x 1e15',minimum*10**15//(Q*D*D),'EK x 1e9',bound*10**9//D+1,'delta x 1e12',val)
    limit=min(limit,val)
    low=high
print('Checked',total,'corners; delta x 1e12',limit)
assert low==700000 and total==76044 and limit>668000
