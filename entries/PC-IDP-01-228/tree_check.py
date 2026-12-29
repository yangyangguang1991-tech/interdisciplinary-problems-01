"""Independent terminal and tree sums for Tree bounds for three-terminal random-cluster inequalities."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

def parts(n, selected):
    a = list(range(n))
    for u,v in selected:
        a = [a[u] if v0 == a[v] else v0 for v0 in a]
    return a

def records(n, edges):
    for mask in range(1 << len(edges)):
        picked = [e for k,e in enumerate(edges) if mask >> k & 1]
        labels = parts(n,picked)
        i,j,o = labels[1],labels[2],labels[0]
        state = 4 if o == i == j else 3 if o == i else 2 if o == j else 1 if i == j else 0
        yield picked, len(set(labels)), state

def trees(n, edges):
    # The vertex set is recovered from the selected edges.
    available = [e for e in edges if 0 not in e]
    for picked,k,_ in records(n,available):
        vertices = {v for e in picked for v in e}
        if {1,2} <= vertices and len(picked) == len(vertices)-1 and k == n-len(picked):
            yield picked, vertices

def lower_comparison(n, states, v, q, x, p, t, cov):
    # Use the two conditional laws before deleting or fusing any vertices.
    h = 1-q
    assert (cov > x*p) == (p > 0 and t > 0)
    positive = 0
    for e, activity in v.items():
        if not (e[0] == 0 and e[1] != 1 and activity):
            continue
        r = e[1]
        # Off-edge weights for total, oi, or, ir only and oir.
        # In the fused graph collect total, ar, aj, rj only and arj.
        before = [Q(0)]*5
        after = [Q(0)]*5
        for chosen, k, _ in states:
            if e in chosen:
                continue
            weight = q**k * prod(v[f] for f in chosen)
            labels = parts(n, chosen)
            for u,w,box in ((1,r,before),(r,2,after)):
                a,b,c = labels[0],labels[u],labels[w]
                for j,flag in enumerate((True,a==b,a==c,a!=b==c,a==b==c)):
                    if flag:
                        box[j] += weight
                if box is before:
                    if labels[0] != labels[1]:
                        weight /= q
                    labels = parts(n, chosen+[(0,1)])
        x0,u,pc,dc = (z/before[0] for z in before[1:])
        up,yp,pp,dp = (z/after[0] for z in after[1:])
        first = pc-h*(dc-x0*u)
        second = pp-h*(dp-up*yp)
        assert first >= 0 and second >= 0 and up-u == first/(1-h*x0)
        bound = ((1-h*x)*q*activity*first*second /
                 ((1-h*x0)*(q+activity*(1-h*u))*(q+activity*(1-h*up))*(1-h*up)))
        assert cov-x*p >= bound
        positive += int(bound > 0)
    assert bool(positive) == (cov > x*p)


def compute(n, edges, states, forest, weights, q):
    v = dict(zip(edges,weights))
    h = 1-q
    out = [Q(0)]*5
    for chosen,k,r in states:
        out[r] += q**k * prod(v[e] for e in chosen)
    total = sum(out)
    n0,p,t,f,d = (s/total for s in out)
    x,y = f+d,t+d
    cov = d-x*y
    a,b = t/(1-x),p/(1-x)
    # Wired weight is obtained by keeping the states with joined roots at relative factor q.
    m = (p+t+q*d)/(n0+p+t+q*(f+d))
    site = [Q(1,prod(1+v[e] for e in edges if r in e)) for r in range(n)]
    lower = sum((prod(site[r] for r in vertices)*prod(v[e]*(q+v[e]) for e in chosen)
                 for chosen,vertices in forest), Q(0))
    assert p*max(x,y) <= cov and p-h*cov >= q*q*lower
    assert (p > 0) == (lower > 0) == (p-h*cov > 0)
    assert m >= a+b and (m-y)*(1-h*x) == p-h*cov
    assert (1-x)*(b-h*(m-a-b)/q) == m-y
    assert y+p-m == h*(1-x)*(m-a-b)/q
    lower_comparison(n,states,v,q,x,p,t,cov)
    if not b:
        assert m == a+b
    if not 0 < b <= a:
        return (1,0,0,0)
    target = (1-h*x)*p
    scaled = q*q*lower
    eligible = scaled >= target or (target-scaled)**2 <= h*(target+scaled)**2
    if eligible:
        assert h*(m*m-(a+b)**2) <= 4*q*a*b
    if n == 3 and weights == (0,1,1) and q == Q(1,2):
        assert (x,p,a,b,lower,m,scaled/target) == (Q(4,9),Q(2,9),Q(2,5),Q(2,5),Q(3,16),Q(6,7),Q(243,896))
    return (1,1,int(eligible),int(eligible and m>a+b))

if __name__ == '__main__':
    assert __debug__
    counts = [0]*4
    for n in (3,4,5):
        edges = list(combinations(range(n),2))
        states = list(records(n,edges))
        forest = list(trees(n,edges))
        data = (product((0,1,3), repeat=len(edges)) if n<5 else
                (tuple((17*i+7*k+i*k+k*k)%5 for k in range(len(edges))) for i in range(5)))
        for weights in data:
            for q in (Q(1,5),Q(1,2),Q(4,5),Q(99,100)):
                for i,value in enumerate(compute(n,edges,states,forest,weights,q)):
                    counts[i] += value
    print("Terminal laws",counts[0])
    print("Ordered cases with positive smaller attachment",counts[1])
    print("Cases certified by the tree bound",counts[2])
    print("Certified cases with strictly positive wiring gain",counts[3])
