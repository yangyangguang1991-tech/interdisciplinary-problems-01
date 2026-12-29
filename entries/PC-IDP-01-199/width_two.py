"""Three-terminal tables on partial 2-trees. Integer arithmetic only."""
from fractions import Fraction as Q
from itertools import product, combinations, combinations_with_replacement

def vertices():
    rows = [[int(i == j) for j in range(6)] + [0, 0] for i in range(6)]
    for i in range(3):
        unit = [int(i == j) for j in range(3)]
        rest = [1-x for x in unit]
        rows.extend([unit + rest + [0, 1], rest + [1, 1, 1, 1, 2]])
    found = set()
    nonsingular = 0
    for choice in combinations(rows,6):
        a = [list(map(Q,r)) for r in choice]
        for j in range(6):
            pos = next((k for k in range(j,6) if a[k][j]),None)
            if pos is None:
                break
            a[j],a[pos] = a[pos],a[j]
            a[j] = [v/a[j][j] for v in a[j]]
            for k in range(6):
                if k!=j and a[k][j]:
                    a[k] = [u-v*a[k][j] for u,v in zip(a[k],a[j])]
        else:
            nonsingular += 1
            x = tuple(tuple(r[-2:]) for r in a)
            lo,hi = Q(0),None
            for row in rows:
                m,n = (sum(u*v for u,v in zip(row,c))-w
                       for c,w in zip(zip(*x),row[-2:]))
                if not n and m<0:
                    break
                if n>0:
                    lo = max(lo,-m/n)
                if n<0:
                    hi = -m/n if hi is None else min(hi,-m/n)
            else:
                if hi is not None and (hi<lo or hi<=0):
                    continue
                assert lo==0 and hi is None, (lo,hi)
                x = tuple((2*m,2*n) for m,n in x)
                assert all(c in (0,1,2,4) for p in x for c in p)
                found.add(tuple((int(m),int(n)) for m,n in x))
    assert len(found)==28
    print("Nonsingular bases",nonsingular,"feasible vertex formulas",len(found))
    return sorted(found)

slots = list(combinations_with_replacement(range(5),2))
lookup = {(i,j):slots.index(tuple(sorted((i,j)))) for i,j in product(range(5),repeat=2)}
base = 2**48
b = 1+base

def generators(verts):
    for p in slots:
        if p == (0,4):
            continue
        d = {p:1}
        if 0<p[0]<p[1]<4:
            d[0,4] = 1
        yield [(slots.index(k),v) for k,v in d.items()]
    for vertex in verts:
        x = [m+base*n for m,n in vertex]
        for ends in product(*[(0,4) if u else (0,) for u in x[:3]]):
            d = {lookup[0,4]:b*(2+sum(x[3:]))}
            for i,j in enumerate(ends):
                if x[i]:
                    d[lookup[i+1,j]] = (b if j==0 else 1)*x[i]
                if x[3+i]:
                    p = tuple(sorted({1,2,3}-{i+1}))
                    d[lookup[p]] = b*x[3+i]
            yield sorted(d.items())

def values(w):
    u = [w[0][i]+b*w[i][4] for i in (1,2,3)]
    r = [w[2][3],w[1][3],w[1][2]]
    d = w[0][4]-sum(r)
    f = [u[i]+sum(r)-r[i]-base*d for i in range(3)]
    p = [sum(f)-f[i]-d-r[i] for i in range(3)]
    return [d]+f+p

def decode(n,degree):
    assert n>=0
    for _ in range(degree+1):
        n,c = divmod(n,base)
        assert c<base//2
        yield c
    assert n==0

def chain(gs):
    # A row lists nonzero (old state, multiplier) pairs for that new state.
    eye = [[(i,1)] for i in range(5)]
    add = [[],[(0,1),(1,1)],[],[],[(2,1),(3,1),(4,1)]]
    ext = [[(0,1),(2,b),(3,b)],[(1,1),(4,b)],[],[],[]]
    for label,op in (("Link",[eye,add]),("Extension",[ext,eye])):
        count = 0
        for gen in gs:
            a = dict(gen)
            for degree in range(3):
                w = [[0]*5 for _ in range(5)]
                for s,r in product(range(2),repeat=2):
                    if s+r!=degree:
                        continue
                    for i,j in product(range(5),repeat=2):
                        for v,c in op[s][i]:
                            for u,d in op[r][j]:
                                w[i][j] += c*d*a.get(lookup[v,u],0)
                for z in values(w):
                    list(decode(z,5))
                    count += 1
        print(label,"polynomials",count)

def join(triples,state):
    lab=list(range(6))
    gain=0
    for tr,v in zip(triples,state):
        merges=[] if v==0 else [(0,1),(1,2)] if v==4 else [tuple({0,1,2}-{v-1})]
        for i,j in merges:
            u,w = lab[tr[i]],lab[tr[j]]
            if u!=w:
                gain+=1
                lab=[u if x==w else x for x in lab]
    m = len(set(lab[:3]))
    out = (0 if m==3 else 4 if m==1 else
           next(i+1 for i in range(3) if lab[:3].count(lab[i])==1))
    degree = gain-(3-m)
    assert 0<=degree<=3
    return out,degree

def core(triples):
    joins = [(r,*join(triples,r)) for r in product(range(5),repeat=3)]
    weights = [[[[[0]*5 for _ in range(5)] for _ in slots] for _ in slots] for _ in slots]
    for r,i,d in joins:
        for s,j,e in joins:
            u,v,w = (lookup[p] for p in zip(r,s))
            weights[u][v][w][i][j]+=b**(d+e)
    return [[[values(w) for w in row] for row in mat] for mat in weights]

def central(gs,name,triples):
    table = core(triples)
    flags = sum((base//2)*base**i for i in range(14))
    for code in (0,1,4):
        T = [[[v[code] for v in row] for row in mat] for mat in table]
        nz=0
        checksum=0
        for i,alpha in enumerate(gs):
            side = [[sum(weight*T[pos][j][k] for pos,weight in alpha)
                     for k in range(15)] for j in range(15)]
            for j,beta in enumerate(gs):
                last=[sum(weight*side[pos][k] for pos,weight in beta) for k in range(15)]
                for k,gamma in enumerate(gs):
                    z=sum(weight*last[pos] for pos,weight in gamma)
                    if z<0 or z&flags or z.bit_length()>14*48:
                        raise AssertionError((name,code,i,j,k,z))
                    if z:
                        nz+=1
                        checksum+=z
        print(name,"DFP"[{0:0,1:1,4:2}[code]],"tested",len(gs)**3,"nonzero",nz,
              "residue at t = 1",checksum%(base-1),flush=True)


def pair_data(triples,ports):
    ans=[]
    for st in product(range(5),repeat=len(triples)):
        lab=list(range(5))
        gain=0
        for tr,v in zip(triples,st):
            if v==0:continue
            sub=[tr[m]for m in range(3)if m!=v-1]
            for k in sub[1:]:
                left,right = lab[sub[0]],lab[k]
                if left!=right:
                    gain+=1
                    lab=[left if x==right else x for x in lab]
        a,c,x,y=[lab[j] for j in ports]
        ans.append((st,gain,int(a==c),int(x==y),int(a!=c and {a,c}=={x,y})))
    return ans

def wings(gs,name,triples):
    data=pair_data(triples,(0,1,2,3))
    tab=[[[0]*4 for _ in slots] for _ in slots]
    for s,d,x,y,p in data:
        for u,e,X,Y,P in data:
            j,k=(lookup[v] for v in zip(s,u))
            fac=b**(d+e)
            cov=x*(y-Y)
            for i,z in enumerate((x,y)):
                tab[j][k][2*i] += fac*(cov-z*P)
                tab[j][k][2*i+1] += fac*(2*b*p-base*(cov+z*P))
    counts=[0]*4
    for r in gs:
        for s in gs:
            for i in range(4):
                n=sum(x*y*tab[j][k][i] for j,x in r for k,y in s)
                list(decode(n,13))
                counts[i]+=int(n!=0)
    print(name,"margin polynomials",4*len(gs)**2,"nonzero",*counts)

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    gs=list(generators(vertices()))
    assert len(gs)==130
    print("Generators",len(gs))
    chain(gs)
    wings(gs,"Angled",((0,4,2),(1,4,3)))
    wings(gs,"Parallel",((0,1,2),(0,1,3)))
    central(gs,"Triangle",((0,4,5),(1,5,3),(2,3,4)))
    central(gs,"Pair",((0,3,4),(1,3,4),(2,3,4)))

