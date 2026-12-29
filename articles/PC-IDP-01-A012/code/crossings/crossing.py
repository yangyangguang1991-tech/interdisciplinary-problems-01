"""Exact certificate counts and exact crossing probabilities on small graphs."""
from itertools import combinations, permutations

def verify(n, overlap):
    # Relabel the two terminal pairs. Common vertices have a zero-length path.
    first = (0, 1)
    second = {0:(2, 3), 1:(0, 2), 2:(0, 1)}[overlap]
    terminals = set(first + second)
    rest = sorted(set(range(n))-terminals)
    edges = list(combinations(range(n),2))
    bit = {(u,v):1<<i for i,e in enumerate(edges) for u,v in [e,e[::-1]]}
    def path(a,b,k,vertices):
        if a==b:
            if k==0:
                yield (a,)
            return
        for seq in permutations(vertices,k):
            yield (a,*seq,b)
    def chain(p):
        return sum(bit[u,v] for u,v in zip(p,p[1:]))
    def boundary(p):
        return sum(bit[u,v] for u in p for v in range(n) if v not in p)
    def components(mask):
        lab = list(range(n))
        for idx,(u,v) in enumerate(edges):
            if mask>>idx&1:
                x,y=lab[u],lab[v]
                lab = [x if z==y else z for z in lab]
        return [{lab[j] for j in pair} for pair in (first,second)]
    choices=[]
    for left,right in permutations(second):
        for k in range(len(rest)+1):
            for p in path(first[0],left,k,rest):
                for j in range(len(rest)-k+1):
                    for q in path(first[1],right,j,sorted(set(rest)-set(p))):
                        if set(p).isdisjoint(q):
                            choices.append((len(p)+len(q),p,q,chain(p)|chain(q),boundary(p)))
    choices.sort()
    size=1<<len(edges)
    hits=[]
    for mask in range(size):
        u,v=components(mask)
        hits.append(int(u==v and len(u)==2))
    for j in range(len(edges)): # subset zeta transform
        for mask in range(size):
            if mask>>j&1:
                hits[mask]+=hits[mask^(1<<j)]
    feasible=tests=0
    for mask,num in enumerate(hits):
        shortest=None
        for s,p,q,used,closed in choices:
            if shortest and s>shortest:
                break
            if mask&used!=used:
                continue
            shortest=s
            tests+=1
            outside=set(range(n))-set(p)-set(q)
            families=[p]
            for v in sorted(outside):
                ns=[i for i,u in enumerate(p) if bit[u,v]&mask]
                assert len(ns)<=3
                if len(ns)==3:
                    i=ns[1]
                    assert ns==[i-1,i,i+1]
                    families.append(p[:i]+(v,)+p[i+1:])
            assert len(set(map(frozenset,families)))==len(families)
            length=3*n-4
            weight=0
            for alt in families:
                opens=chain(alt)|chain(q)
                cuts=mask&boundary(alt)
                assert opens&mask==opens and not opens&cuts
                l=(opens|cuts).bit_count()
                assert l<=length-(s+1)//2
                weight+=1<<(length-l)
            assert n<=weight and weight*(1<<mask.bit_count())<=num*(1<<length)
        assert bool(shortest)==bool(num)
        feasible+=bool(num)
        if overlap==0 and n>=6:
            # Clique joined to four independent terminals.
            unused=sum(bit[u,v] for u,v in combinations(range(4),2))
            if mask==size-1-unused:
                k=n-4
                assert num*(1<<(3*k)) <= (8*k+32)*(1<<mask.bit_count())
    return size, feasible, tests


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    total=[0,0,0]
    for n in range(2,7):
        for overlap in range(max(0,4-n),3):
            result=verify(n,overlap)
            print('vertices',n,'overlap',overlap,'graphs, feasible, shortest pairs',*result)
            total=[i+j for i,j in zip(total,result)]
    print('Totals',*total)
