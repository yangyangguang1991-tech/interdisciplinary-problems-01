"""Independent finite checks of the two rank arguments. Python 3.10 or later."""
from itertools import combinations
from fractions import Fraction as Q
from math import comb

def require(ok):
    if not ok:
        raise ArithmeticError("Check failed")

def components(n,edges,mask):
    labels=list(range(n))
    for i,(a,b) in enumerate(edges):
        if mask>>i&1:
            old,new=labels[a],labels[b]
            labels=[new if v==old else v for v in labels]
    return labels

def self_bound(n,edges):
    full=(1<<len(edges))-1
    ranks=[n-len(set(components(n,edges,i))) for i in range(full+1)]
    tested=0
    for X in range(full+1):
        Y=X^full
        kappa=ranks[X]+ranks[Y]-ranks[full]
        nu=Y.bit_count()-ranks[Y]
        stats=[ranks[F]-(F&Y).bit_count()+nu for F in range(full+1)]
        for F,v in enumerate(stats):
            require(0<=v<=ranks[X]+nu)
            delta=0
            for i in range(len(edges)):
                e=1<<i
                d=v-stats[(F&~e)|(Y&e)]
                require(d in (0,1))
                delta+=d
            require(delta<=v+kappa)
            tested+=1
    return tested

def sensitivity(n):
    all_edges=list(combinations(range(n),2))
    m=len(all_edges)
    labels=[components(n,all_edges,a) for a in range(1<<m)]
    ranks=[n-len(set(p)) for p in labels]
    marked=[(int(p[0]==p[1]),int(p[2]==p[3])) for p in labels]
    # Check the signed margin, both summed influences and the scaled
    # covariance bound for the full vertex interval on each simple graph.
    count,pairs=0,0
    L=3*n-4
    den=1
    while den*den<L+1:
        den+=1
    q=1-Q(n,(1<<L)*den+(n-1)*n)
    beta=Q(n,(1<<L)*den)
    powers=[q**i for i in range(n)]
    for E in range(1<<m):
        conn=labels[E]
        if conn[0]!=conn[1] or conn[2]!=conn[3]:
            continue
        es=[1<<i for i in range(m) if E>>i&1]
        s=E
        vals={}
        while True:
            b=E^s
            lam=ranks[s]+ranks[b]-ranks[E]
            require(0<=lam<n)
            diff=(marked[s][0]-marked[b][0])*(marked[s][1]-marked[b][1])
            vals[s]=(diff,n-1-lam)
            if not s:break
            s=(s-1)&E
        influences=[0,0]
        osc=0
        sum_s=0
        freq=[0]*n
        signed=[0]*n
        for a,(d,k) in vals.items():
            sum_s+=d
            freq[k]+=1
            signed[k]+=d
            for e in es:
                if not a&e:
                    hi=a+e
                    t,j=vals[hi]
                    require(abs(j-k)<=1)
                    osc+=abs(t-d)
                    for r in (0,1):
                        influences[r]+=marked[hi][r]-marked[a][r]
        total=len(vals)
        sum_w=sum(a*b for a,b in zip(powers,freq))
        sum_ws=sum(a*b for a,b in zip(powers,signed))
        require(osc<=2*sum(influences))
        require(2*abs(sum_ws*total-sum_s*sum_w)<=(1-q)*osc*total)
        require(sum_ws>=0)
        if all(influences) and all(any(marked[s][i] != marked[s^e][i] for s in vals)
                                   for e in es for i in (0,1)):
            require(sum_s>=2*beta*max(influences))
        count+=1
        pairs+=total
    return count,pairs

def forest():
    count=0
    for x in range(6):
        for y in range(6):
            for z in range(6):
                for t in range(1,6):
                    a,b,c,q=[Q(v,5) for v in (x,y,z,t)]
                    if a*b==1:continue
                    s=1-a*b
                    A=c*a*(1-b)/s
                    B=c*b*(1-a)/s
                    u=A+B
                    m=(s*u+q*a*b*c)/(s+q*a*b)
                    require(m-u==q*c*a*b*(1-a)*(1-b)/(s*(s+q*a*b)))
                    require((1-q)*(m*m-u*u)<=2*q*A*B)
                    count+=1
    return count

def abstract():
    p=Q(1,50)
    s0=Q(179,204)
    for s in (s0,s0+Q(1,100)):
        z,y=1,0
        first=None
        for n in range(1,201):
            z,y=z-y*Q(1,4),z*Q(1,2)-(Q(1,8)+p*s)*y
            require(z>0 and 0<=y<=z)
            if s==s0:
                require(z==s**n+(1-s)*(s**n-(-p)**n)/(s+p))
            if z<(-s)**n:
                first=n
                break
        if s==s0:
            require(first is None)
        else:
            require(first and first%2==0)
            print("First failing length for s0 + 1/100",first)
    require(701604297*6944990-2807169*1735355000==1200066627030)

if __name__=="__main__":
    for n in (3,4,5):
        print("Complete graph order",n,"partitions and configurations",self_bound(n,list(combinations(range(n),2))))
    print("Loops and parallel edges",self_bound(4,[(0,0),(0,1),(0,1),(1,2),(2,3),(3,1)]))
    for n in (4,5):
        print("Order",n,"graphs and complementary assignments",*sensitivity(n))
    print("Forest parameter tuples",forest())
    abstract()
