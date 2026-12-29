"""Exact edit lower bound from the Jason Davies 26x26 certificate. Python standard library."""
from itertools import combinations, product
from pathlib import Path
from hashlib import sha256
f=Path(__file__).with_name("r22src-grid.txt")
print("sha256",sha256(f.read_bytes()).hexdigest())
grid=[[int(x) for x in s] for s in f.read_text().splitlines()]
assert len(grid)==26 and all(len(r)==26 and set(r)<=set(range(5)) for r in grid)
assert not any(grid[i][u]==grid[i][v]==grid[j][u]==grid[j][v]
               for i,j in combinations(range(26),2) for u,v in combinations(range(26),2))
print("105625 rectangles passed")
def run(B,upper):
    costs=[]; choices=[]; pen=[]
    for c in range(5):
        a=[sum((1<<i) for i,row in enumerate(B) if row[j]==c) for j in range(26)]
        def fee(J):
            R=h=0
            for j,v in enumerate(a):
                if J>>j&1:
                    h+=(R&v).bit_count()
                    R|=v
            return h
        pen.append(fee(upper[c]))
        D=[18]*27; L=[{} for _ in D]
        def rec(i,R,k,h,J):
            if h>17: return
            if D[k]>h:D[k]=h
            if h<=D[k]+2:L[k].setdefault(h,[]).append(J)
            for j in range(i,26):
                rec(j+1,R|a[j],k+1,h+(R&a[j]).bit_count(),J|(1<<j))
        rec(0,0,0,0,0)
        print(c,[h for h in D if h<18])
        costs.append(D)
        choices.append(L)
    assert sum(upper)==(1<<26)-1 and sum(j.bit_count() for j in upper)==26
    assert sum(pen)==18 and all(x&y==0 for x,y in combinations(upper,2))
    profiles=0
    def ok(T,i,S):
        if i==5:return True
        return any(ok(T,i+1,S|t) for t in T[i] if not S&t)
    for ks in product(*[[k for k,h in enumerate(d) if h<18] for d in costs]):
        if sum(ks)!=26:continue
        low=[d[k] for d,k in zip(costs,ks)]
        assert sum(low)>=15
        if sum(low)>17:continue
        for hs in product(*[range(x,x+3) for x in low]):
            if sum(hs)>17: continue
            T=[l[k].get(h,[]) for l,k,h in zip(choices,ks,hs)]
            if not all(T):continue
            profiles+=1
            T.sort(key=len)
            assert not ok(T,0,0)
    print("profiles",profiles,"optimum",sum(pen),"mask witness",upper)
run(grid,[10488325,348240,656640,5243040,50372618])
run(list(zip(*grid)),[5245445,696400,327690,10506240,50333088])
