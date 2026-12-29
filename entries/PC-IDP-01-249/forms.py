"""Enumerate labeled simple graphs, then quotient only by site-preserving maps."""
from itertools import combinations, permutations
from pathlib import Path
from hashlib import sha256

def graph_list(n):
    def step(i, deg, edges):
        if i==n:
            yield edges
            return
        js=[j for j in range(i+1,n) if deg[j]>0 and (i,j)!=(0,1)]
        for nb in combinations(js,deg[i]):
            tail=deg[:]
            for j in nb:
                tail[j]-=1
            yield from step(i+1,tail,edges+tuple((i,j) for j in nb))
    yield from step(0,[2]*3+[3]*(n-3),())

def connected(n,edges):
    reached={0}
    while True:
        before=len(reached)
        for x,y in edges:
            if x in reached or y in reached:
                reached.update((x,y))
        if len(reached)==before:
            return before==n

def orbit(n,edges):
    for pair in [(0,1),(1,0)]:
        for tail in permutations(range(3,n)):
            p=pair+(2,)+tail
            yield tuple(sorted((min(p[i],p[j]),max(p[i],p[j])) for i,j in edges))

def representatives(n):
    pool={g for g in graph_list(n) if connected(n,g)}
    size=len(pool)
    result=[]
    for g in sorted(pool):
        if g not in pool:
            continue
        copies=set(orbit(n,g))
        if not copies<=pool:
            raise ArithmeticError('incomplete orbit')
        pool-=copies
        result.append((g,len(copies)))
    if pool or sum(m for g,m in result)!=size:
        raise ArithmeticError('incomplete coverage')
    return result

def main():
    lines=[]
    for n in (5,7,9):
        records=representatives(n)
        print('Vertices',n,'labeled',sum(m for g,m in records),'representatives',len(records))
        for g,m in records:
            lines.append(' '.join(map(str,[n,m]+[i for e in g for i in e])))
    data=('\n'.join(lines)+'\n').encode('ascii')
    print('Graph file SHA-256',sha256(data).hexdigest())
    Path('graphs.txt').write_bytes(data)

if __name__=='__main__':
    main()
