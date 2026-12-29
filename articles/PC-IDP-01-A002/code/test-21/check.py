"""Prime transitions, leading terms and an independent modular certificate."""
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial, prod
from collections import Counter


def transitions(ell):
    def walk(state,path):
        if len(state)==ell:
            while path and path[-1]==1:
                path=path[:-1]
            yield path
            return
        cap=min(x for x in state if x%2)
        for a in range(1,cap+1,2):
            nxt=sorted((x+sgn*(x%2)*a)//2 for x in state for sgn in (-1,1))
            nxt=tuple(x for x in nxt if x)
            assert sum(nxt)==ell
            if len(nxt)>len(state):
                yield from walk(nxt,path+(a,))
            else:
                assert nxt==state
    words=list(walk((ell,),()))
    assert len(set(words))==len(words)
    for word in words:
        assert not word or (word[0]!=ell and word[-1]!=1)
        sums=[0]
        for j,a in enumerate(word):
            sums+=[x+(a<<j) for x in sums]
        table={x%len(sums):x for x in sums}
        assert len(table)==len(sums)
        assert all(table[(x+ell)%len(sums)]<=x+ell for x in sums)
    return words


def templates(R):
    if R==4:
        return {((2,1),(2,3),(4,2)),((0,1),(4,1),(4,3),(8,2))}
    assert R==8
    out=set()
    for key in '001 003 011 012 013 023 033 112 113 123'.split():
        pairs=[(1,1),(2,2),(4,4)]
        pairs+=[(int(v)-(1<<i),int(v)) for i,v in enumerate(key) if v!='0']
        q=len(pairs)-3
        for unit in (1,3,5,7):
            row=[]
            for v,b in pairs:
                v,b=v*(R<<(q-1))//4,b*unit%R
                if v<0: v,b=-v,-b%R
                if v==0: b=min(b,-b%R)
                row.append((v,b))
            out.add(tuple(sorted(row)))
    assert len(out)==28
    return out


def rows(R,pairs):
    sums=[(0,0)]
    for v,b in pairs:
        sums+=[(x+v,(y+b)%R) for x,y in sums]
    by=[[] for _ in range(R)]
    for x,b in sums: by[b].append(x)
    return by


def check(R,p,pairs):
    # Rebuild original circular intervals, without assuming the local identity.
    s=R.bit_length()-1
    h=len(pairs)-s
    m=(100*R*R*p).bit_length()
    W,D=1<<m,1<<h
    M=W*D+p
    assert len(set(pairs))==len(pairs)
    assert sum(v for v,b in pairs)<=3*R*R*p*D
    inv=pow(R*D,-1,M)
    gaps=[]
    for S in rows(R,pairs):
        assert len(S)==D and len(set(S))==D
        start=sorted(v*inv%M for v in S)
        ends=start[1:]+[M+start[0]]
        assert all(y>=x+W for x,y in zip(start,ends))
        assert sum(y-x-W for x,y in zip(start,ends))==p
        # Difference of two periodic rays must give p distinct holes.
        T=Counter(S)
        T.subtract(x+R*p for x in S)
        # A hole progression can cancel internally, so take an actual prefix sum.
        rem=Counter()
        H=[]
        for x in sorted(set(S)|{v+R*p for v in S}):
            rem[x%(R*D)]+=T[x]
            assert rem[x%(R*D)] in (0,1)
        assert not any(rem.values())
        J={(x+R*p)%(R*D):x for x in S}
        for v in S:
            nxt=J[v%(R*D)]
            H.extend(range(v,nxt+R*p,R*D))
        assert len(set(H))==len(H)==p
        HH=set(H)
        assert all(T[x]==int(x in HH)-int(x-R*D in HH)
                   for x in set(T)|HH|{z+R*D for z in H})
        gaps.append(H)
    return gaps


def patterns(R,primes,opts,nt):
    p=prod(primes)
    s=R.bit_length()-1
    for order in sorted(set(permutations(primes+(1,)))):
        for choices in product(*(templates(R) if a==1 else opts[a] for a in order)):
            d=p
            j=0
            w=[]
            for i,a in enumerate(order+(0,)):
                for _ in range(1+(i%nt)):
                    w.append((R*d<<j,0))
                    j+=1
                if a==0:break
                if a==1:
                    pairs=choices[i]
                    w.extend((v*d<<j,b) for v,b in pairs)
                    j+=len(pairs)-s
                else:
                    d//=a
                    for v in choices[i]:
                        w.append((R*d*v<<j,0))
                        j+=1
            assert j==len(w)-s and d==1
            yield tuple(sorted(w))


def run():
    opts={ell:transitions(ell) for ell in (3,5,7,11,13)}
    sizes={p:len(W) for p,W in opts.items()}
    assert sizes=={3:1,5:3,7:7,11:25,13:43}
    print('prime paths',sizes)
    for R in (4,8):
        for w in templates(R):
            h=len(w)-(R.bit_length()-1)
            for row in rows(R,w):
                assert sorted(x-min(row) for x in row)==list(range(0,R<<h,R))
        for primes in [(),(3,),(5,),(7,),(3,3),(3,5),(3,3,3)]:
            p=prod(primes)
            lead=len(templates(R))*prod(F(sizes[ell]**e,factorial(e))
                                      for ell,e in Counter(primes).items())
            for nt in (1,2):
                count=0
                for w in patterns(R,primes,opts,nt):
                    count+=1
                    check(R,p,w)
                assert F(count,factorial(len(primes)+1))==lead
            print('R',R,'p',p,'per layout',count,'leading',lead)
    print('PASS')


if __name__=='__main__':
    run()
