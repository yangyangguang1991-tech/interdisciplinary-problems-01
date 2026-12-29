"""Independent score calculation for one exterior mark. Run next to exterior.py."""
from itertools import combinations, permutations
from functools import cache
import exterior


@cache
def append_edges(p,m):
    blocks = {}
    for h,i in enumerate(p):
        blocks.setdefault(i,set()).add(h)
    groups = list(blocks.values()) + [{4}]
    nullity = 0
    for h in range(4):
        if not (m>>h & 1):
            continue
        center = next(g for g in groups if 4 in g)
        block = next(g for g in groups if h in g)
        if center==block:
            nullity += 1
        else:
            center.update(block)
            groups.remove(block)
    result = tuple(min(next(g for g in groups if i in g)) for i in range(5))
    return result,nullity


def score(a,b,c,d):
    x = a==b
    u = c==d
    cross = (not x) and {a,b}=={c,d}
    return int(x),int(u),int(cross)


def check_vectors():
    table = {}
    for m,s,j,negative,vec in exterior.columns_for_queries():
        row = table.setdefault((m,s),{})
        assert j not in row
        row[j] = dict(vec)
        assert len(vec)==len(row[j])
        assert negative==sum(1<<k for k in set(i//5 for i,v in vec if v<0))
    tested = 0
    for m,s in table:
        tests = table[m,s]
        triples = s[0]==s[2]
        assert set(tests)==set(range(8 if triples else 4))
        for k,(x,y) in enumerate(exterior.STATES):
            if x>y:
                continue
            total = [[0]*5 for _ in tests]
            for p,r in {(x,y),(y,x)}:
                for z in range(16):
                    if z | m != m:
                        continue
                    red,e1 = append_edges(p,z)
                    blue,e2 = append_edges(r,z^m)
                    e = e1+e2
                    a,u,cross = score(*(red[i] for i in s))
                    b,v,anti = score(*(blue[i] for i in s))
                    cov = a*u-a*v
                    total[0][e] += cov-cross*b
                    total[1][e] += cov-cross*v
                    for h,t in enumerate([b,v]):
                        total[2+h][e] += 2*cross-(cov+cross*t)
                        total[2+h][e+1] += cov+cross*t
                    if triples:
                        A = a and not u
                        B = u and not a
                        C = b and not v
                        D = v and not b
                        free = not(b or v or anti)
                        linked = (b and v) or anti
                        assert free+C+D+linked==1
                        g = a*u*free-cross*(C+D)
                        total[4][e] += g
                        total[5][e+linked] += A
                        total[5][e] -= g
                        total[5][e+1] += g
                        total[6][e+linked] += B
                        total[6][e] -= g
                        total[6][e+1] += g
                        total[7][e+linked] += A+B
                        total[7][e] -= A*C+B*D+2*g
                        total[7][e+1] += g
            for j in tests:
                reference = [tests[j].get(5*k+e,0) for e in range(5)]
                assert total[j]==reference
                tested += 1
    assert len(table)==450
    print("Score vectors",tested)


def orbit_count():
    def cycles(domain,op):
        unseen = set(domain)
        n = 0
        while unseen:
            n += 1
            j = next(iter(unseen))
            while j in unseen:
                unseen.remove(j)
                j = op(j)
        return n
    count = 0
    for p in permutations(range(4)):
        v = cycles(range(4),lambda j:p[j])
        e = cycles(combinations(range(4),2),lambda s:tuple(sorted(p[i] for i in s)))
        count += 9*6**v*2**e
    assert count==24*40014
    print("Direct-edge orbits",count//24)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check_vectors()
    orbit_count()
