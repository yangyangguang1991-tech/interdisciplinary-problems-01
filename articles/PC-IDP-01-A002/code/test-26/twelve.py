"""Marked exact t=12 examples via signed differences, no third-party packages."""
from collections import Counter
from itertools import product
import sys

def census(h, short=True):
    D=1<<h
    n=h+2
    bound=12*(D-1)
    H=(n+1)*bound
    # For a signed difference at label zero, B is the set of possible values.
    B={4*(q*D-3*j) for q in range(4) for j in range(1,D)}
    free=(1<<(2*H+1))-1
    initial=(sum(1<<(H+x) for x in B),free,free,free)
    base={4*d*2**j:(j,d) for j in range(h) for d in (1,3)}
    gens=[]
    ans=Counter()
    by_shape=Counter()
    words=set()
    nodes=Counter()
    for c in (0,2):
        candidate=[sum(1<<x for x in range((c*b)%4,bound+1,4)
                       if x or b==1) for b in range(4)]
        candidate[0]=sum(1<<x for x in base)
        def go(allowed,zeroused,odd,mid,rows,last,tie,owed):
            left=n-len(gens)
            if max(0,2-odd)+max(0,1-mid)>left:return
            nodes[len(gens)] += 1
            if left==0:
                W=[0]*h
                for x,y in gens:
                    if y==0:
                        j,d=base[x]; W[j]=d
                pre,suf=0,0
                while pre<h and W[pre]==3:pre+=1
                while suf<h and W[-1-suf]==1:suf+=1
                ans[(pre,suf)] += 1
                by_shape[(c,odd,mid)] += 1
                assert valid(D,gens)
                words.add(tuple(gens))
                return
            # Upper-bound the next generator by the first not yet covered
            # target in the row translation by 12 modulo 4*D.
            bad=0
            for r in rows:
                if r:
                    upto=r
                    for shift in (4*D,8*D):
                        upto = (upto | (upto << shift)) & mask
                    bad |= (r<<12)&~upto
            if bad:
                end=min(bound,(bad&-bad).bit_length()-1)
            else:
                end=bound
            if end < last:return
            if left<owed.bit_count():return
            forced=left==owed.bit_count()
            for b in range(4):
                start=last+(b<=tie)
                opts=((allowed[b]>>H)&candidate[b]&((1<<(end+1))-1))>>start
                while opts:
                    x=start+(opts&-opts).bit_length()-1
                    opts &= opts-1
                    bit=0
                    if forced and not ((x&-x)&owed): continue
                    if not x and gens:continue
                    if b==2 and mid>=3:continue
                    if b%2 and odd>=6 and gens[0][0]:continue
                    if b==0:
                        if short and x in (12,2*D):continue
                        bit=1<<base[x][0]
                        if bit&zeroused:continue
                    nxt=tuple(allowed[r]&(allowed[(r+b)%4]>>x)&(allowed[(r-b)%4]<<x) for r in range(4))
                    gens.append((x,b))
                    nextrows=tuple(rows[t]|(rows[(t-b)%4]<<x) for t in range(4))
                    go(nxt,zeroused|bit,odd+b%2,mid+(b==2),nextrows,x,b,owed&~(x&-x))
                    gens.pop()
        mask=(1<<((n+1)*bound+16))-1
        go(initial,0,0,0,(1,0,0,0),0,-1,4*(D-1))

    assert sum(ans.values())==len(words)
    return words


def valid(D,w):
    # Independent direct test of every accepted set, using ordinary sums.
    rows=[set() for _ in range(4)]
    for e in product((0,1),repeat=len(w)):
        x=sum(t*v for t,(v,b) in zip(e,w))
        beta=sum(t*b for t,(v,b) in zip(e,w))%4
        rows[beta].add(x)
    for row in rows:
        if len(row)!=D or len({x%4 for x in row})!=1:return False
        d={x%(4*D):x for x in row}
        if len(d)!=D or any(d[(x+12)%(4*D)]>x+12 for x in row):return False
    return True


def family(j):
    D=1<<j
    out=set()
    for q in (1,2):
        low=[(4<<i,0) for i in range(j-q)]
        upper=[(12<<i,0) for i in range(q,j)]
        for a,Z in [(D,low),(3<<q,upper)]:
            w=Z+[(a,1),(a,3),(2*a,2)]
            if q==2:w.append((0,1))
            out.add(tuple(sorted(w)))
    return out


def extend(w,j,r,t):
    D=1<<j
    W=[(12<<i,0) for i in range(r)]
    W += [(v<<r,b) for v,b in w]
    W += [(4*D<<(r+i),0) for i in range(t)]
    return tuple(sorted(W))


if __name__=='__main__':
    cores={}
    end=int(sys.argv[1]) if len(sys.argv)>1 else 9
    for h in range(1,end+1):
        P=cores[h]=census(h)
        if h>=5: assert P==family(h)
        big=[extend(w,j,r,h-j-r) for j in range(1,h+1)
             for w in cores[j] for r in range(h-j+1)]
        assert len(set(big))==len(big)
        if h<=5: assert set(big)==census(h,False)
        if h>=4: assert len(big)==2*h*h+49*h-65
        print('h',h,'cores',len(P),'extended',len(big),flush=True)
    print('PASS')
