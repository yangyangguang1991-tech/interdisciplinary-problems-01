"""Rational elimination and explicit witnesses for all adjacent-degree pairs.
Python 3.10 or later. Run with --witnesses to print every key and its proof.
"""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from collections import Counter, defaultdict
import sys

def require(ok):
    if not ok:
        raise ArithmeticError("Certificate mismatch")

def rows():
    # Variables are u0,u1,u2,w0,w1,w2. Last columns are constant, slope.
    for i in range(6):
        yield [int(k == i) for k in range(6)] + [0,0]
    for i in range(3):
        yield [int(k == i) for k in range(3)] + [int(k != i) for k in range(3)] + [0,1]
        yield [int(k != i) for k in range(3)] + [1,1,1,1,2]

def solve(system):
    mat = [list(map(Q, row)) for row in system]
    for i in range(6):
        j = next((k for k in range(i,6) if mat[k][i]), None)
        if j is None:
            return None
        mat[i], mat[j] = mat[j], mat[i]
        mat[i] = [a / mat[i][i] for a in mat[i]]
        for k in range(6):
            if k != i and mat[k][i]:
                mat[k] = [a - mat[k][i]*b for a,b in zip(mat[k],mat[i])]
    return tuple(tuple(r[-2:]) for r in mat)

def feasible(sol):
    lower,upper = Q(0),None
    for r in rows():
        a,c = (sum(r[j]*sol[j][t] for j in range(6))-r[6+t] for t in range(2))
        if c > 0:
            lower = max(lower,-a/c)
        elif c < 0:
            upper = -a/c if upper is None else min(upper,-a/c)
        elif a < 0:
            return False
    if upper is not None and (upper <= 0 or lower > upper):
        return False
    require(lower == 0 and upper is None)
    return True

def tables():
    m = 0
    vertices = set()
    for sub in combinations(list(rows()),6):
        sol = solve(sub)
        if sol is not None:
            m += 1
            if feasible(sol):
                vertices.add(sol)
    require((m,len(vertices)) == (494,28))
    print("Independent bases",m,"vertices",len(vertices))
    pairs = set()
    for sol in vertices:
        for bits in product((0,1),repeat=3):
            v = [sol[i] if bits[i]==bit else (0,0) for bit in (0,1) for i in range(3)]
            v += list(sol[3:])
            require(all(Q(2*x).denominator == 1 for entry in v for x in entry))
            pairs.add(tuple(tuple(int(2*x) for x in vec) for vec in zip(*v)))
    require(len(pairs)==116)
    return pairs

def compare():
    pairs = tables()
    left,right = defaultdict(list),defaultdict(list)
    for a,c in sorted(pairs):
        left[a].append(c)
        right[c].append(a)
    require((len(left),len(right))==(23,41))
    print("Split tables",len(pairs),"projected lists",len(left),len(right))
    counts=Counter()
    seen=set()
    for a,d in product(sorted(left),sorted(right)):
        require((a,d) not in seen)
        for length in (1,2):
            answer = None
            for c in left[a]:
                for es in combinations_with_replacement(right[d],length):
                    if all(c[j]+sum(e[j] for e in es)<=length*a[j]+d[j] for j in range(9)):
                        answer = c,es
                        break
                if answer:
                    break
            if answer:
                c,es=answer
                require((a,c) in pairs and all((e,d) in pairs for e in es))
                counts[length]+=1
                seen.add((a,d))
                if "--witnesses" in sys.argv:
                    print("Doubled",a,d,"via",c,es)
                break
    require(seen==set(product(left,right)))
    require(counts=={1:623,2:320})
    print("Keys",len(seen),"one term",counts[1],"two terms",counts[2])

def star(mask):
    blocks=[{i} for i in range(5)]
    for e in range(6):
        if mask & (1<<e):
            ends={e%3,3+e//3}
            touching=[b for b in blocks if b & ends]
            blocks=[b for b in blocks if not (b & ends)] + [set.union(*touching)]
    part=[b & {0,1,2} for b in blocks if b & {0,1,2}]
    label={1:4,3:0}.get(len(part))
    if label is None:
        label=1+next(iter(next(p for p in part if len(p)==1)))
    return label,5-len(blocks)-(3-len(part))

def stars():
    totals=defaultdict(Counter)
    for red in range(64):
        i,r=star(red)
        j,s=star(63^red)
        totals[i,j][r+s]+=1
    require(totals[0,4]=={2:1,3:6,4:6})
    for i in (1,2,3):
        require(totals[0,i]=={4:1} and totals[i,4]=={3:2})
        for j in (1,2,3):
            if i!=j:
                require(totals[i,j]=={4:2})
    print("Complementary star colorings",64)

if __name__=="__main__":
    compare()
    stars()
