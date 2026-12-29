"""Independent audit of the surviving signs. Pure Python, no downloaded code."""
from pathlib import Path
from collections import Counter
from itertools import product
from geometry import Field

def ternary_rank(basis,mask):
    # Rows represented by two arbitrary-precision integers for the two nonzero digits.
    piv={}
    for a,b in basis:
        a&=mask
        b&=mask
        while a|b:
            r=(a|b)&-(a|b)
            if b&r:a,b=b,a
            if r not in piv:
                piv[r]=(a,b)
                break
            u,v=piv[r]
            # subtract the row (u,v), with common leading digit 1
            x=~(a|b);y=~(u|v)
            a,b=(a&y)|(x&v)|(b&u),(b&y)|(x&u)|(a&v)
    return len(piv)

def word(row):
    return tuple(sum((1<<i) for i,z in enumerate(row) if z==a) for a in [1,2])

def norm_ok(h,f):
    for a,b in product(f.K,repeat=2):
        r=[0,0,0]
        for x,v,e in h:
            j=(e+f.trace[f.mul(a,f.sq[x])]+f.trace[f.mul(b,x)])%3
            r[j]+=v
        c,d=r[0]-r[2],r[1]-r[2]
        if c*c-c*d+d*d not in (0,243):return False
    return True

def run():
    F=Field(5)
    path=Path(__file__).parent
    lines=(path/'hits.txt').read_text('utf-8-sig').splitlines()
    assert len(lines)==len(set(lines))==3864
    tabs={i:[[F.trace[F.mul(a,F.p(x,i))] for x in F.K] for a in F.K] for i in [4,10,13,31,1,5]}
    N=[F.eta(x) for x in F.K]
    # All x^r with at most three nonzero trits. Use coordinate projections, not products.
    B=[]
    for j in F.K:
        if F.digs[j].count(0)<2:continue
        if not j:B.append(((1<<243)-1,0));continue
        if j!=min(j*3**i%242 for i in range(5)):continue
        B.extend(word(vals) for vals in zip(*(F.digs[F.p(x,j)] for x in F.K)))
    assert len(B)==131 and ternary_rank(B,(1<<243)-1)==131
    G=[word([1]*243)]+[word(vals) for col in (list(F.K),F.sq) for vals in zip(*(F.digs[x] for x in col))]
    A=[word(row) for row in [tabs[5][3**i] for i in range(5)]]
    hist=Counter(); passed=[];
    family={tuple(x%3 for x in F.signs(D)) for D in F.ns}
    assert len(family)==121
    checked=weighted=0
    for line in lines:
        a,b,c,d,e,k,w=map(int,line.split())
        z=[(x+k+u+v+y+t+r)%3 for x,u,v,y,t,r in zip(N,tabs[4][a],tabs[10][b],tabs[13][c],tabs[31][d],tabs[1][e])]
        S=[i for i,s in enumerate(z) if s]
        mask=sum(1<<i for i in S)
        assert len(S)==122 and ternary_rank(G,mask)==11
        assert w==(1 if a==b==0 else 242*(5 if a and b>2 else 1))
        dim=122-ternary_rank(B,mask)-11
        hist[dim]+=w
        if dim:
            assert dim==5 and not any([a,b,c,d,e]) and k
            assert ternary_rank(G+A,mask)==16
            # Tr(u*x^5) supplies a complement to standard phases on these two supports.
            for row in A:
                u,v=row
                for g,h in B:
                    s,t=word(z)
                    l=(u&s)|(v&t);r=(v&s)|(u&t)
                    assert (((l&g)|(r&h)).bit_count()-((l&h)|(r&g)).bit_count())%3==0
        for j in F.K if dim else [0]:
            checked+=1;weighted+=w
            h=[(x,(1 if z[x]==1 else -1),tabs[5][j][x]) for x in S]
            if (tuple(z) in family and j==0 and passed) or norm_ok(h,F):
                assert dim==j==0 and tuple(z) in family
                passed.append(line+' 0 0')
    assert passed==(path/'pass.txt').read_text('utf-8-sig').splitlines()
    assert (hist,checked,weighted,len(passed))==({0:550792,5:2},4348,551278,121)
    print('Polynomial moment ranks',sorted(hist.items()),'phase reps',checked,weighted)
    print('Agreement on every passing word',len(passed),'rays',len(passed)*243**3)
    print('PASS')

if __name__=='__main__':run()
