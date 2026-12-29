"""t=12, R=4. Independent rank-two recursion with reversed character ordering."""
from collections import Counter, defaultdict
from pathlib import Path
import runpy,sys

# H=< (d,r), (0,B) >, in integer length and original colour mod 4.
# Single-hit characters ordered (1,1),(0,1),(1,0).
def chars(B):
    return (3,2,1) if B<4 else (1,)

def hit(c,B,r,x,b):
    assert (b-x*r)%B==0
    return ((c&1)*x + (c>>1)*((b-r*x)//B))%2

def restrict(c,B,r,B1,r1,f):
    val=hit(c,B,r,f,r1)
    if B1<4:
        val+=2*hit(c,B,r,0,B1)
    return val

def init(c):
    d,B,r=(4,1,0) if c==0 else (2,2,1)
    return (d,B,r,((12//d,0),),(),0,False,False)

def accept(state):
    d,B,r,T,checks,odd,z,stop=state
    return B==4 and r==0 and d>=4 and odd==2 and not (stop&1)

def successors(state):
    d,B,r,T,checks,odd,z,stop=state
    for h,c in enumerate(chars(B)):
        oddT=[x for x,b in T if hit(c,B,r,x,b)]
        if not oddT:continue
        f=1 if c&2 else 2
        B1=B*2//f
        r1=f*r%B if f==2 else r+(c&1)*B
        for x in range(min(oddT)+1):
            for b in range(4):
                if (b-r*x)%B or not hit(c,B,r,x,b):continue
                if not x and b!=1:continue
                if not b and d<=4 and d*x==12:continue
                # All earlier characters need two hits, including the current one.
                need=dict(checks)
                for psi in chars(B)[:h]:need[psi]=2
                follow=Counter()
                for psi,v in need.items():
                    y=v-hit(psi,B,r,x,b)
                    if y:
                        q=restrict(psi,B,r,B1,r1,f)
                        follow[q]=max(follow[q],y)
                if follow[0]:continue
                T1=set()
                for a,u in T:
                    for sign in ((1,-1) if hit(c,B,r,a,u) else (0,)):
                        value=a+sign*x
                        assert value>=0 and value%f==0
                        v=(u+sign*b)%4
                        if v or value:T1.add((value//f,v))
                # If zero integer length occurs, all zero translations must
                # be attainable by the remaining pure zero term of colour 1.
                if any(a==0 and (z or not x or u!=1) for a,u in T1):continue
                # stop is bit set with kth bit marking 2*v/d=2**k for a past
                # ordinary term. Bit 0 means v=d/2 at the current step.
                stop1=stop
                if not b and x&(x-1)==0:stop1|=2*x
                if f==2:stop1>>=1
                new=(min(d*f,8),B1,r1,tuple(sorted(T1)),tuple(sorted(follow.items())),
                     min(2,odd+b%2),z or not x,stop1)
                yield new,(x,b,f)


def graph():
    g={}
    todo=[init(0),init(2)]
    while todo:
        s=todo.pop()
        if s not in g:
            g[s]=list(successors(s))
            todo.extend(t for t,w in g[s])
    rev=defaultdict(list)
    ok=set()
    for s in g:
        if accept(s):ok.add(s)
        for t,w in g[s]:rev[t].append(s)
    todo=list(ok)
    while todo:
        s=todo.pop()
        for t in rev[s]:
            if t not in ok:
                ok.add(t);todo.append(t)
    print('states',len(g),'live',len(ok),'edges',sum(t in ok for s in ok for t,w in g[s]),flush=True)
    return {s:[(t,w) for t,w in g[s] if t in ok] for s in ok}

def words(g,h):
    target=set()
    def dfs(s,d,prefix):
        if len(prefix)==h+2:
            if accept(s):
                assert d==4<<h
                w=tuple(sorted(prefix))
                assert w not in target
                target.add(w)
            return
        for t,(x,b,f) in g[s]:
            dfs(t,d*f,prefix+[(d*x,b)])
    for c in (0,2):
        dfs(init(c),init(c)[0],[])
    return target


def check():
    # A pending check at the terminal subgroup is irrelevant: the earlier
    # character is then nonzero on the final period, so not a competitor.
    g=graph()
    paths=Counter()
    def go(s,n,loops,seen):
        assert s not in seen
        repeat=[w for t,w in g[s] if t==s]
        assert len(repeat)<=1
        loops+=len(repeat)
        if accept(s):
            paths[n-2,loops]+=1
        for t,w in g[s]:
            if t!=s:go(t,n+1,loops,seen|{s})
    for c in (0,2):go(init(c),0,0,set())
    print('base',sorted(paths.items()),flush=True)
    assert paths=={(1,0):11,(1,1):1,(2,0):20,(2,1):1,(3,0):18,(4,0):5,(4,1):2}
    # Optional second argument: largest h for comparing to the old direct search.
    old=runpy.run_path(str(Path(__file__).with_name('twelve.py')))
    last=int(sys.argv[1]) if len(sys.argv)>1 else 9
    for h in range(1,10):
        W=words(g,h)
        assert len(W)==([0,12,22,20,9][h] if h<=4 else 4)
        if h>=5:assert W==old['family'](h)
        assert all(old['valid'](1<<h,w) for w in W)
        if h<=last:assert W==old['census'](h)
        print('h',h,'cores',len(W),'direct',h<=last,flush=True)
    print('PASS')

if __name__=='__main__':
    check()
