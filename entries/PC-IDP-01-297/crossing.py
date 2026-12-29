"""Four query endpoints in arms attached to one or two central triangles."""
from itertools import product, combinations_with_replacement

R = 1 << 64
b = 1 + R
top_bits = sum((R//2) * R**j for j in range(24))
slots = list(combinations_with_replacement(range(5), 2))
lookup = {(i,j):slots.index(tuple(sorted((i,j)))) for i,j in product(range(5),repeat=2)}

def rays():
    # The raw AC slot is transformed into D after computing the scores.
    for n,k in enumerate(slots):
        if k != (0,4):
            yield [(n,1)]
    for i in (1,2,3):
        j,k = sorted({1,2,3}-{i})
        def cost(j,r,pair):
            if pair:
                return lookup[i,j], b*r
            if i==1:
                return lookup[j,4], r
            return lookup[0,j], b*r
        for a,c in ((b,R),(R,b)):
            for x,y in product(range(2), repeat=2):
                yield [(lookup[0,4],b),
                       (lookup[i,4],b) if i==1 else (lookup[0,i],b*b),
                       cost(j,a,x),cost(k,c,y)]

def joins(arms, link):
    for st in product(range(5),repeat=len(arms)):
        P=list(range(8))
        rank=0
        merges = [(4,5)] if link else []
        for (i,j,k),s in zip(arms,st):
            merges += ([],[(j,k)],[(i,k)],[(i,j)],[(i,j),(j,k)])[s]
        for a,c in merges:
            x,y=P[a],P[c]
            if x!=y:
                rank+=1
                P=[x if l==y else l for l in P]
        a,c,u,v=P[:4]
        yield st,rank,int(a==c),int(u==v),int(a!=c and {a,c}=={u,v})

def scores(arms, shared):
    raw={}
    data=list(joins(arms,False))
    second=list(joins(arms,True)) if shared else data
    powb=[b**j for j in range(15)]
    for a,i,x,y,p in data:
        for c,j,X,Y,P in second:
            cov=(x-X)*(y-Y)
            e=x*P+X*p
            high=2*b*(p+P)-R*(cov+e)
            low=cov-e
            if not (low or high):
                continue
            key=tuple(lookup[v] for v in zip(a,c))
            r=raw.setdefault(key,[0,0])
            r[0]+=low*powb[i+j]
            r[1]+=high*powb[i+j]
    # Add the AC column to each distinct B_i B_j column, once on each axis.
    for j in range(len(arms)):
        for key,(f,g) in list(raw.items()):
            if slots[key[j]]!=(0,4):
                continue
            for i in ((1,2),(1,3),(2,3)):
                k=key[:j]+(lookup[i],)+key[j+1:]
                t=raw.setdefault(k,[0,0])
                t[0]+=f
                t[1]+=g
    return raw

def sign(x):
    return x>=0 and x.bit_length()<=64*24 and not (x&top_bits)

def evaluate(row):
    # First the fourteen free slots, then the 24 normalized tables times b.
    for j in range(15):
        if j!=4:
            yield row[j]
    for i in (1,2,3):
        j,k=sorted({1,2,3}-{i})
        base = b*(row[4]+(row[lookup[i,4]] if i==1 else b*row[lookup[0,i]]))
        def options(j):
            return (row[lookup[j,4]] if i==1 else b*row[lookup[0,j]], b*row[lookup[i,j]])
        for a,c in ((b,R),(R,b)):
            for x in options(j):
                for y in options(k):
                    yield base+a*x+c*y

def check(raw, side):
    n=4
    W={k:v[side] for k,v in raw.items() if v[side]}
    for r in range(n):
        # All other axes use nonnegative polynomials. Stop once every
        # remaining coefficient is nonnegative.
        if all(sign(v) for v in W.values()):
            return r
        rows={}
        for key,z in W.items():
            rows.setdefault(key[:-1],[0]*15)[key[-1]]=z
        W={}
        for k,line in rows.items():
            if r==n-1:
                if all(sign(z) for z in line):
                    continue
                for i,u in enumerate(evaluate(line)):
                    if not sign(u):
                        raise ValueError((k,i,u))
            else:
                for i,u in enumerate(evaluate(line)):
                    if u:
                        W[(i,)+k]=u
    return n

def main():
    G=list(rays())
    if len(G)!=38:
        raise AssertionError
    for i in range(15):
        line=[int(i==j) for j in range(15)]
        if list(evaluate(line))!=[dict(g).get(i,0) for g in G]:
            raise AssertionError
    A=((0,4,6),(2,5,6))
    for name,B in [('triangle',((1,4,5),(3,4,5))),
                   ('aligned',((1,4,7),(3,5,7))),
                   ('reversed',((1,5,7),(3,4,7)))]:
        for link in ([False] if name=='triangle' else [False,True]):
            raw=scores(A+B,link)
            for j in (0,1):
                r=check(raw,j)
                print(name,int(link),'LH'[j],r,38**4,flush=True)

if __name__=='__main__':
    main()
