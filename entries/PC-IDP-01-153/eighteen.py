"""Exact incidence elimination for eighteen points, with no bound on coordinates.
Run with Python 3.11 or later, assertions enabled.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd


def primitive(r):
    d = gcd(*r)
    return [x//d for x in r] if d > 1 else r


def span(rows, n):
    # A basis of linear functionals annihilated. Free coordinates are arbitrary.
    piv = {}
    for row in rows:
        while True:
            j = next((i for i,x in enumerate(row) if x), None)
            if j is None:
                break
            if j not in piv:
                piv[j] = row
                break
            p = piv[j]
            a,b = p[j],row[j]
            row = [x*a-y*b for x,y in zip(row,p)]
    if len(piv) == n:
        return []
    # Back substitution, maintaining one common scaling per basis vector.
    basis = []
    for f in set(range(n))-set(piv):
        vec = [0]*n
        vec[f] = 1
        for j in sorted(piv,reverse=True):
            row = piv[j]
            z = -sum(x*y for x,y in zip(row,vec))
            if z % row[j]:
                vec = [x*row[j] for x in vec]
                vec[j] = z
            else:
                vec[j] = z//row[j]
        basis.append(primitive(vec))
    return basis


def residues(columns, p, candidates):
    # Clear denominators one pivot at a time, always pivoting on a unit.
    # A solution integral at p has integral coefficients in this basis.
    mat = [primitive(col) for col in columns if any(col)]
    tests = list(candidates)
    while mat:
        a = mat.pop()
        j = next(i for i,x in enumerate(a) if x % p)
        def eliminate(b):
            return [a[j]*x-b[j]*y for x,y in zip(b,a)]
        tests = [eliminate(b) for b in tests]
        mat = [primitive(r) for r in map(eliminate,mat) if any(r)]
    return any(not any(x%p for x in row) for row in tests)


def group(n, code, choice):
    if n == 4:
        # 0 and 2 are full rows; 1 and 3 split the third residue.
        X = [list(range(6)),[0,1,2],list(range(6)),[3,4,5]]
        return X, [0,1], []
    if n == 5:
        X = [list(range(6)),[0,1,2],[3,4,5],[0,1,3],[2,4,5]]
        return X, [0,1], [[0,a,a,-a,-a,0,b,-b,-b,c*b,(1-c)*b]
            for a,b,c in product((0,1,-1),(0,1),(0,1)) if a or b]
    X = [[2*j+((i^(code>>(3*(i//2)+j)))&1) for j in range(3)] for i in range(6)]
    return X,[i for i in range(6) if choice>>i&1],[
        [0,0,a,a,-a,-a,0,0,b,b,-b,-b]
        for a,b in [(1,1),(1,-1)]]


def symmetry():
    # All permutations of three pairs and independent interchanges in them.
    maps = [tuple(2*p[i//2]+((i^(e>>(i//2)))&1) for i in range(6))
            for p in permutations(range(3)) for e in range(8)]
    def act(m,p,q):
        n = 0
        for i,j in product(range(3),repeat=2):
            x,y = p[2*i],q[2*j]
            flag = ((m>>(3*i+j))^x^y)&1
            n |= flag<<(3*(x//2)+y//2)
        return n
    left = set(range(512))
    result = {}
    while left:
        m = min(left)
        orbit = set()
        aut = set()
        for p,q in product(maps,repeat=2):
            other = act(m,p,q)
            orbit.add(other)
            if other==m:
                aut.add(p)
        assert orbit <= left
        left -= orbit
        if m==0:
            print("Disconnected orbit",len(orbit))
            continue
        colors = {i for i in range(64) if i&1 and i.bit_count()==3}
        reps = []
        while colors:
            key = min(colors)
            reps.append(key)
            for p in aut:
                new = sum(((key>>i)&1)<<p[i] for i in range(6))
                colors.discard(new if new&1 else 63-new)
        print("Connected pattern",m,"size",len(orbit),"row signs",reps)
        result[m] = tuple(reps)
    assert result == {1:(7,13,21,25,41),10:(7,21,37)}
    return result


def analyze(n, code=0, choice=0, emit=None):
    X,positive,ternary = group(n,code,choice)
    A = [(i,j) for i,S in enumerate(X) for j in S if i in positive]
    B = [(i,j) for i,S in enumerate(X) for j in S if i not in positive]
    assert len(A)==len(B)==9
    # x0 and y0 normalized to 0.
    nvar=n+4
    defs = []
    for i,j in A:
        line=[]
        for k,l in B:
            row=[0]*(n+6)
            row[i]+=1
            row[k]-=1
            row[n+j]+=1
            row[n+l]-=1
            line.append(row[1:n]+row[n+1:])
        defs.append(line)
    counts = Counter()
    for plus in combinations(range(1,6),2):
        yt = (0,*plus)
        order = sorted(range(9),key=lambda s:A[s][1] not in yt)
        R = [i for i in range(9) if B[i][1] not in yt]
        L = [i for i in range(9) if B[i][1] in yt]
        assert len(R) == sum(j in yt for i,j in A)
        for v,w in product(permutations(R),permutations(L)):
            counts['words']+=1
            I = list(zip(order,v+w))
            basis = span((defs[i][j] for i,j in I), nvar)
            if not basis:
                continue
            basis = [[0]+r[:n-1]+[0]+r[n-1:] for r in basis]
            forms = list(zip(*basis))
            if len(set(forms[:n])) != n or len(set(forms[n:])) != 6:
                continue
            counts['distinct']+=1
            if n == 4:
                assert all(z[1]==2*z[2] and z[3]==-z[2] for z in basis)
                continue
            if not residues(basis,3,ternary):
                continue
            counts['ternary']+=1
            delta = [[z[A[i][0]]-z[B[j][0]] for i,j in I] for z in basis]
            if not residues(delta,2,[[1]*9]):
                continue
            counts['binary']+=1
            if emit is not None:
                emit.append((code,choice,tuple((A[i],B[j])for i,j in I),tuple(tuple(v)for v in basis)))
    key = (n,code,choice)
    print(*key,*(counts[k] for k in ['words','distinct','ternary','binary']),flush=True)
    return counts



def example():
    # Coordinates in a basis with ternary steps (1,0), (0,1).
    X,_,_ = group(6,10,7)
    a = [0,-3,-11,1,-4,-7]
    b = [0,3,4,-8,-4,-1]
    pts = {(a[i],b[j]) for i in range(6) for j in X[i]}
    assert len(pts)==18
    for x in a:
        assert sorted(j%3 for i,j in pts if i==x)==[0,1,2]
    for y in b:
        assert sorted(i%3 for i,j in pts if j==y)==[0,1,2]
    diagonals = {i+j for i,j in pts}
    for d in diagonals:
        coordinates = [i for i,j in pts if i+j==d]
        assert Counter(i%8 for i in coordinates)==Counter((i+4)%8 for i in coordinates)
    x,y = min(pts)
    tested = set()
    for i,j in pts-{(x,y)}:
        dx,dy=i-x,j-y
        scale=gcd(dx,dy)
        tested.add((dx//scale,dy//scale))
    ruled_out = 0
    for dx,dy in tested:
        groups={}
        for i,j in pts:
            groups.setdefault(dy*i-dx*j,[]).append(i if dx else j)
        n=gcd(*(len(vals) for vals in groups.values()))
        if n==1:
            continue
        ruled_out += 1
        assert n in (2,3)
        shapes={tuple(sorted(t-min(vals) for t in vals))
                for vals in groups.values() if len(vals)==n}
        assert len(shapes) >= 2
    print("Example directions",len(tested),"with nontrivial gcd",ruled_out)

if __name__=="__main__":
    print("rows code choice words distinct ternary binary")
    results=[]
    analyze(4)
    analyze(5)
    for pattern,choices in symmetry().items():
        for color in choices:
            analyze(6,pattern,color,results)
    print("retained",len(results))
    assert len(results)==124 and all(x[0]==10 for x in results)
    example()
