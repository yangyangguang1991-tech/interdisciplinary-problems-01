"""The five weights on Guo's graph. Only built-in integer arithmetic."""
from itertools import product
from fractions import Fraction as F

H=[(i,j,int(i==2))for i in range(3) for j in (3,4,5)]
H+=[(0,6,2),(1,6,2),(2,6,3)]+[(j,7,4) for j in (3,4,5)]
ports=[(0,1),(6,7)]
nums=[3361440,7829674,53583,1531163,119260]
length=[26,10,909,39,265]
scale=10**8
def join(state,u,v):
    a,b=state[u],state[v]
    return tuple(a if i==b else i for i in state)

# Rows in order 00,10,01,11 force subsets of the two distinguished edges.
def counts(parameters,series=False):
    Z=[[0]*9 for i in range(4)]
    def walk(j,st,wt):
        if j==len(H):
            for f in range(4):
                s=st
                for t,edge in enumerate(ports):
                    if f>>t&1:s=join(s,*edge)
                Z[f][len(set(s))]+=wt
            return
        u,v,i=H[j]
        p=parameters[i]
        walk(j+1,st,wt*(p if series else scale))
        if series or p:
            walk(j+1,join(st,u,v),wt*(1 if series else p))
    walk(0,tuple(range(8)),1)
    return Z

def diff(P,Q):
    a=[0]*17
    for i,j in product(range(1,9),repeat=2):
        a[i+j]+=P[1][i]*Q[2][j]-P[0][i]*Q[3][j]
    return a
def residual(P,Q):
    v=diff(P,Q)
    assert v[0]==v[1]==0
    a=[]
    for x in v[2:]:
        a.append(x+(a[-1] if a else 0))
    assert not any(a[10:]) # degree at most nine for these weights
    return a[:10]
def add(*args):return [sum(x) for x in zip(*args)]
def mul(a,n):return [x*n for x in a]
def value(a,n,d):
    # d**(len(a)-1) * a(n/d)
    s=0
    for j,x in enumerate(reversed(a)):
        s=n*s+x*d**j
    return s
def signs(a):return ''.join('+' if x>0 else '-' if x<0 else '0' for x in a)

def main():
    samples=[]
    for y in (0,1,2,nums[3]):
        p=nums.copy()
        p[3]=y
        W=counts(p)
        assert sum(W[0])==prod(scale+p[i]for _,_,i in H)
        samples.append(residual(W,W))
    c0,v,w,fixed=samples
    tmp=add(w,mul(v,-2),c0)
    assert all(t%2==0 for t in tmp)
    c2=[t//2 for t in tmp]
    c1=add(v,mul(c2,-1),mul(c0,-1))
    y=nums[3]
    assert fixed==add(c0,mul(c1,y),mul(c2,y*y))
    S=[signs(x)for x in (c0,c1,c2,fixed)]
    print('quadratic rows and fixed',*S)
    assert S==['++++++++++','-++++++++0','++++++++00','-+++++++++']
    den=10**21
    for start in [11207554721195722,11207554721208725]:
        row=[]
        for x in [start,start+1]:
            C,B,A=(value(v,x,den)for v in (c0,c1,c2))
            assert A>0 and B<0 and C>0
            row.append((value(fixed,x,den),4*A*C-B*B))
        print('interval numerator',start,'fixed',signs([u for u,v in row]),
              'minimum',signs([v for u,v in row]))
        if start==11207554721195722:
            assert row[0][0]<0<row[1][0]
        else:assert row[0][1]<0<row[1][1]
    assert value(fixed,112075,10**10)<0
    t=counts(length,True)
    C=[l[1]for l in t]
    gap=C[0]*C[3]-C[1]*C[2]
    N=8+sum(length[i]-1 for _,_,i in H)
    M=N-8+len(H)+2
    assert (N,M)==(2831,2840) and gap>0
    print('uniform connected:',N,M,'counts',*C)
    print('gap',gap,'covariance',F(gap,sum(C)**2))
def prod(seq):
    t=1
    for a in seq:t*=a
    return t
if __name__=='__main__':
    if not __debug__:raise ValueError('enable assertions')
    main()
