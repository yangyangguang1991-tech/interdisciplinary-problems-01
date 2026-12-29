"""Ordered pairs of edge sets on the complete graph with five vertices.
Use Python 3.12 and keep assertions enabled. This verifies combinatorial
counts at q = 1 and the full coefficient test at one rational q."""
from itertools import combinations
from collections import Counter

def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    edges = list(combinations(range(5), 2))
    m=len(edges)
    r=m-5+1
    n=1<<m
    vals=[]
    for a in range(n):
        y=list(range(5))
        for j,(i,k) in enumerate(edges):
            if a>>j&1:
                u,v=y[i],y[k]
                y=[u if x==v else x for x in y]
        cross=(y[0]==y[2] and y[1]==y[3]) or (y[0]==y[3] and y[1]==y[2])
        vals.append((int(y[0]==y[1]),int(y[2]==y[3]),int(cross and y[0]!=y[1]),len(set(y))))
    totals=Counter()
    den=(r+1)*(1<<m)
    weights=[(den-1)**i*den**(10-i) for i in range(11)]
    seen=0
    for d in range(n):
        rest=n-1-d
        s=rest
        while True:
            a=s
            raw=P=N=c=p=0
            terms=[0]*11
            while True:
                b=s^a
                x,y,j,k=vals[d|a]
                u,v,_,l=vals[d|b]
                e=k+l
                t=x*(y-v)
                raw+=t
                terms[e]+=t
                c+=weights[e]*t
                p+=weights[e]*j
                if a<b:
                    sig=(x-u)*(y-v)
                    P+=sig>0
                    N+=sig<0
                seen+=1
                if not a:break
                a=(a-1)&s
            assert raw==P-N and raw>=0 and 0<=c<=den*p
            if raw:
                assert p and c>0
                totals['positive']+=1
            else:
                assert not any(terms)
                totals['identically zero']+=1
            if N:totals['has opposing pairs']+=1
            if not s:break
            s=(s-1)&rest
    assert seen==4**m
    assert totals['positive']+totals['identically zero']==3**m
    print('edge pairs',seen,'coefficients',3**m,'q',(den-1,den))
    for key in sorted(totals):print(key,totals[key])
    print('PASS complement and rational coefficient checks')
if __name__=='__main__':main()
