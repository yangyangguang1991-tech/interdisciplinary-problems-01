"""Unpacked coefficient verification for the two central configurations.

Run with Python 3.11 or later and NumPy. No data files or other programs
are used. All operations on polynomial coefficients are integer operations.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")

# Use an interlaced order u_0,r_0,u_1,r_1,u_2,r_2, where r_i is the product
# of the other two pair masses. The two right sides are constant and slope.
constraints = []
for i in range(6):
    constraints.append(([int(i == j) for j in range(6)], (0, 0)))
for i in range(3):
    constraints.append(([int((j//2 == i) != bool(j%2)) for j in range(6)], (0, 1)))
    constraints.append(([int(j != 2*i) for j in range(6)], (1, 2)))


def determinant(rows):
    """Integer cofactor expansion, with reuse of equal column subsets."""
    values = {0: 1}
    for row in rows:
        next_values = Counter()
        for mask, x in values.items():
            for j, y in enumerate(row):
                if y and x and not mask >> j & 1:
                    sign = (-1)**((mask >> j).bit_count())
                    next_values[mask | (1 << j)] += sign*x*y
        values = next_values
    return values[(1 << len(rows))-1]


def feasible(A, C, B):
    """Decide if all inequalities hold somewhere on t>0 by elimination."""
    bound = []
    for v, (a, b) in constraints:
        c = sum(x*y for x,y in zip(v,C))-a*A
        d = sum(x*y for x,y in zip(v,B))-b*A
        bound.append((c,d))
    if any((d == 0 and c < 0) or (d < 0 and c <= 0) for c,d in bound):
        return False
    for c,d in bound:
        for e,f in bound:
            if d > 0 > f and c*f > e*d:
                return False
    assert all(c >= 0 and d >= 0 for c,d in bound)
    return True


def vertices():
    found = set()
    count = 0
    for rows in combinations(constraints,6):
        A = determinant([v for v,_ in rows])
        if not A:
            continue
        count += 1
        nums = [[determinant([v[:j]+[w[h]]+v[j+1:] for v,w in rows])
                 for j in range(6)] for h in range(2)]
        if A < 0:
            A = -A
            nums = [[-x for x in row] for row in nums]
        if feasible(A,*nums):
            assert all(2*x % A == 0 for row in nums for x in row)
            found.add(tuple(tuple(2*x//A for x in pair) for pair in zip(*nums)))
    print("Invertible systems",count,"vertices",len(found))
    assert len(found) == 28
    return sorted(found)


# A denotes all separated, C all connected. A pair type is named by the
# index, starting at zero, of the vertex that is separated.
A, C = 'A','C'
labels = (0,1,2)
states = (A,0,1,2,C)
slots = list(combinations_with_replacement(states,2))
slot = {frozenset(x): i for i,x in enumerate(slots)}
def sid(x,y):
    return slot[frozenset((x,y))]


def generators():
    result = []
    for x,y in slots:
        if (x,y) == (A,C):
            continue
        v = np.zeros((3,15),dtype=np.int64)
        v[0,sid(x,y)] = 1
        if x in labels and y in labels and x != y:
            v[0,sid(A,C)] = 1
        result.append(v)
    for vertex in vertices():
        for choice in product((A,C),repeat=3):
            v = np.zeros((3,15),dtype=np.int64)
            v[:2,sid(A,C)] = (2,2)
            for i in labels:
                u,r = vertex[2*i:2*i+2]
                pair = [x for x in labels if x!=i]
                for h in (0,1):
                    v[h,sid(i,choice[i])] += u[h]
                    if choice[i] == A:
                        v[h+1,sid(i,A)] += u[h]
                    for a,b in [pair,(A,C)]:
                        v[h:h+2,sid(a,b)] += r[h]
            result.append(v)
    unique = sorted(set(tuple(v.ravel()) for v in result))
    assert len(unique) == 130
    gen = np.asarray(unique, dtype=np.int64).reshape((-1,3,15))
    assert np.all(gen>=0) and np.max(gen.sum(axis=1))<=16
    print("Distinct generators",len(gen),"largest slot at t=1",gen.sum(axis=1).max())
    return gen


def components(n,parts):
    """Connected components of the hyperedges, represented as bit masks."""
    blocks = [1<<i for i in range(n)]
    for part in parts:
        union = sum(1<<i for i in part)
        if union:
            hit = [b for b in blocks if b & union]
            blocks = [b for b in blocks if not b & union] + [sum(hit)]
    return [next(b for b in blocks if b >> i & 1) for i in range(n)]


def graph(ports,word,edge=()):
    parts = [edge]
    high = max(edge,default=0)
    for vertices, state in zip(ports,word):
        high = max(high,*vertices)
        if state != A:
            parts.append(tuple(x for i,x in enumerate(vertices) if i!=state))
    return components(high+1,parts)


def reduced(blocks,targets):
    occupied = [blocks[i] for i in targets]
    weight = (len(blocks)-len(set(blocks)))-(3-len(set(occupied)))
    if len(set(occupied)) == 1:
        return C, weight
    if len(set(occupied)) == 3:
        return A, weight
    return next(i for i,b in enumerate(occupied) if occupied.count(b)==1), weight


def margin_rows(index):
    """Test D, F_index and P for its complementary pair, constant then slope."""
    a,b = [x for x in labels if x!=index]
    rows = np.zeros((3,2,15),dtype=np.int64)
    rows[0,0,sid(A,C)] = 1
    for i,j in combinations(labels,2):
        rows[0,0,sid(i,j)] = -1
    rows[1,0,sid(A,index)] = rows[1,0,sid(C,index)] = 1
    for j in (a,b):
        rows[1,0,sid(index,j)] = 1
    rows[1,1] = -rows[0,0]
    rows[1,1,sid(C,index)] += 1
    # P_ab = u_a + u_b + sum_i r_i - (1+2t)D.
    rows[2,0] = -rows[0,0]
    rows[2,1] = -2*rows[0,0]
    for i,j in combinations(labels,2):
        rows[2,0,sid(i,j)] += 1
    for j in (a,b):
        rows[2,0,sid(A,j)] += 1
        rows[2,:,sid(C,j)] += 1
    return rows


def ordinary_row(rows,first,second):
    if states.index(first)>states.index(second):
        return None
    return rows[:,:,sid(first,second)]


def add_poly(target, row, power):
    if row is None:
        return
    assert 0<=power<=8
    for h in range(power+1):
        target[:,h:h+2] += comb(power,h)*row


def core(ports):
    # Retain one orientation of each output product. Input products combine
    # both orders exactly when the two states of an individual arm differ.
    rows = margin_rows(0)
    words = list(product(states,repeat=len(ports)))
    stats = [(word,*reduced(graph(ports,word),labels)) for word in words]
    T = np.zeros((3,8,15,15,15),dtype=np.int64)
    for x,i,d in stats:
        for y,j,e in stats:
            slots_xyz = tuple(sid(a,b) for a,b in zip(x,y))
            add_poly(T[(slice(None),slice(None))+slots_xyz],ordinary_row(rows,i,j),d+e)
    return T


def replace_last(arr,gen):
    """Convolve the degree coordinate and contract the last arm."""
    out = np.zeros((arr.shape[0]+2,)+arr.shape[1:-1]+(len(gen),),dtype=np.int64)
    flat = np.ascontiguousarray(arr).reshape(-1,15)
    for i in range(3):
        m = np.ascontiguousarray(gen[:,i,:].T)
        v = flat @ m
        assert v.dtype == np.int64
        out[i:i+len(arr)] += v.reshape(out.shape[0]-2,*out.shape[1:])
    return out


def central(name,ports,gen):
    T = core(ports)
    for title,table in zip(('D','F','P'), T):
        # For each test, contract arms 3 and 2 first. Retain explicit arrays
        # of coefficients. The final contraction is performed in small batches.
        a = replace_last(table,gen)                 # d,15,15,130
        a = replace_last(a.swapaxes(2,3),gen)      # d,15,130,130
        a = np.ascontiguousarray(np.moveaxis(a,1,-1))
        totals = [0]*14
        nz = 0
        maximum = 0
        for offset in range(0,len(gen),10):
            f = replace_last(a,gen[offset:offset+10])
            assert f.min()>=0
            nz += int(f.any(axis=0).sum())
            maximum = max(maximum,int(f.max()))
            for i,z in enumerate(f):
                totals[i] += int(z.sum())
        print(name,title,"tested",len(gen)**3,"nonzero",nz,"sum at one",sum(totals),
              "maximum",maximum,flush=True)
        print("By degree",*totals,flush=True)

def chain(name,edge,targets,gen):
    tables = np.zeros((3,7,4,15),dtype=np.int64)
    rows = np.concatenate([margin_rows(0)[:1]]+[margin_rows(i)[1:] for i in labels])
    outcomes = []
    for x in states:
        for bit in (0,1):
            parts = [] if x == A else [tuple(i for i in labels if i != x)]
            if bit:
                parts.append(edge)
            i,d = reduced(components(1+max(*targets,*edge),parts),targets)
            outcomes.append((x,bit,i,d))
    for x,p,i,d in outcomes:
        for y,q,j,e in outcomes:
            add_poly(tables[p+q,:,:,sid(x,y)],ordinary_row(rows,i,j),d+e)
    scores = replace_last(np.moveaxis(tables,2,0),gen)
    assert scores.min()>=0
    print(name,"tested",scores[0].size,"nonzero",int(scores.any(axis=0).sum()))


def wings(name,ports,gen,pairs=(0,1,2,3)):
    table = np.zeros((4,10,15,15),dtype=np.int64)
    states_by_word = []
    for word in product(states,repeat=2):
        blocks = graph(ports, word)
        rank = len(blocks)-len(set(blocks))
        a,b,c,d = [blocks[x] for x in pairs]
        crossing = int(a!=b and ((a==c and b==d) or (a==d and b==c)))
        states_by_word.append((word,rank,int(a==b),int(c==d),crossing))
    # Use symmetrized scores, avoiding any choice of sample order.
    for w,r,x,y,p in states_by_word:
        for v,s,u,z,q in states_by_word:
            g = (x-u)*(y-z)
            xx = p*u+q*x
            yy = p*z+q*y
            rows = np.array([[g-xx,0],[2*(p+q),2*(p+q)-g-xx],
                             [g-yy,0],[2*(p+q),2*(p+q)-g-yy]],dtype=np.int64)
            add_poly(table[:,:,sid(w[0],v[0]),sid(w[1],v[1])],rows,r+s)
    scores = replace_last(np.moveaxis(table,1,0),gen)
    scores = replace_last(scores.swapaxes(-1,-2),gen)
    assert np.all(scores%2 == 0)
    scores //= 2
    assert scores.min() >= 0
    print(name,"tested",scores[0].size,"nonzero",*scores.any(axis=0).sum(axis=(1,2)))


if __name__ == "__main__":
    gen = generators()
    chain("Link",(1,2),(0,1,2),gen)
    chain("Extension",(0,3),(3,1,2),gen)
    wings("Angled",((0,4,2),(1,4,3)),gen)
    wings("Parallel",((0,1,2),(0,1,3)),gen)
    central("Triangle",((0,3,4),(1,4,5),(2,5,3)),gen)
    central("Pair",((0,3,4),(1,3,4),(2,3,4)),gen)

