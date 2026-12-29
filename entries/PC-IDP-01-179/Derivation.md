# A quantitative obstruction to the same map

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-179](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-179)

The proposed bound on the relaxation factor is strictly greater than $1+10^{-8}$.

We use the determinant method of [Purbhoo](https://arxiv.org/abs/2612.21051) and [Kortchemski's project](https://hexagonmath.org/2612.02026v1), including the matrix stability approach and the adjacent-edge comparison. Their contributions should be distinguished from the deductions below. No priority for the underlying method is claimed.

## A matrix inequality for unrooted forests

Let $H$ be a finite undirected multigraph with nonnegative edge weights, discarding loops. For each spanning forest $F$ take weight $w(F)=\prod_{e\in F} w_e$ and partition $\pi(F)$ into its tree components, including singletons. Let $\Phi(H)$ be the total weight of forests of $H$. For a partition $\pi$ let $U_\pi$ have the block indicators as columns. Put

$$
R_\pi(X)=\det(I+U_\pi^{\mathsf T}XU_\pi),\qquad
 R_H(X)=\sum_F w(F)R_{\pi(F)}(X).
$$

Here all component blocks are used. Write $D_h$ for differentiation along $hh^{\mathsf T}$. We use the operator approach of the cited forest project. For real symmetric $X$ and arbitrary $h,k$ the inequality is

$$
(D_h R_H)(D_k R_H)-R_H D_hD_k R_H\ge0.
$$

It holds even at indefinite $X$, as required by the perturbations below.

Write $L_{ij}=(e_i-e_j)(e_i-e_j)^{\mathsf T}$ and $\mathcal L=\sum_{ij}w_{ij}L_{ij}$. Then

$$
R_H(X)=\left.\prod_{ij}(1-w_{ij}\partial_{y_i}\partial_{y_j})
           \det(X+\mathcal L+\operatorname{diag}y)\right|_{y={\bf1}} .
$$

To see this, on $R_\pi$ the difference $D_{e_i-e_j}-D_{e_i}D_{e_j}$ merges the two blocks if distinct and gives zero otherwise. Add the corresponding rows and columns before taking the cofactor of the difference direction. This combines the indicators but leaves two diagonal units instead of one on the new block. The extra unit contributes exactly the principal minor deleting both old blocks, removed by the second derivative. Differentiating this cofactor in both diagonal directions gives zero. Translation by $w_{ij}L_{ij}$ followed by the differential factor therefore adds the weighted merger, as the translation has degree one. For example with two distinct compressed blocks $a,b$, the determinant coefficient in direction $(e_a-e_b)(e_a-e_b)^{\mathsf T}$ is computed by adding row $a$ to row $b$ and column $a$ to column $b$ and deleting row and column $a$. These determinant-preserving operations send the update to $e_a e_a^{\mathsf T}$. The extra diagonal unit at $b$ contributes the minor with both blocks removed. When the blocks are identical both compressed directions are equal and the determinant has degree at most one in their sum, so the mixed derivative vanishes. Start with singletons, process the edges and commute translations with derivatives.

If $\operatorname{Im}X\succ\delta I$ for $\delta>0$, the determinant is nonzero when all $\operatorname{Im}y_i>-\delta$. For one differential factor fix other variables and write $a+bs+ct+dst$. If $d\ne0$, taking $t$ to positive imaginary infinity gives a limiting $s$ root $\alpha=-c/d$ with $\operatorname{Im}\alpha\le-\delta$. For any allowed $s$, subtracting $w_{ij}d$ shifts the forbidden $t$ root by $w_{ij}/(s-\alpha)$, with nonpositive imaginary part. When $d=0$ nothing changes. Thus $R_H(X)\ne0$. At real $X$ apply the same biaffine notation to $R_H(X+shh^{\mathsf T}+tkk^{\mathsf T})$. If $ad>bc$, at $s=\mathrm i$ the $t$ root has imaginary part $(ad-bc)/|c+\mathrm i d|^2>0$. Perturbing $X$ by a small positive imaginary scalar matrix keeps this root in the upper half-plane, a contradiction.

On a diagonal matrix with entries $p_i$ each component $U$ contributes $1+p(U)$, where $p(U)=\sum_{i\in U}p_i$. This also counts the choices of edges to a restored vertex, with total weights $p_i$. Deleting a common endpoint of two incident edges thus gives their negative correlation by the two diagonal directions. Parallel edges cannot both occur.

## A nine-partition contradiction for the linear strategy
The setting is the linear stability strategy of [Purbhoo, version 1, Section 8](https://arxiv.org/html/2612.21051v1#S8). Use the marked edges $01,23$. Write $U_\pi$ for the matrix with one indicator column for each block of $\pi$. For a partition $\pi$ put $S_\pi=U_\pi U_\pi^{\mathsf T}$ and let $Q_\pi$ be the two-edge forest polynomial after this identification. Put $Y=\sum_j z_j b_j b_j^*$ for any finite list in $\mathbb C^4$, $P_S=\det(I+SY)$. Suppose a real linear map sends all real stable multiaffine inputs with nonnegative coefficients of degree at most four to stable polynomials in $x,y$. Stability permits zero and otherwise excludes zeros when all variables are in the open upper half-plane. On partition inputs assume multiaffine outputs with nonnegative coefficients, constant and mixed terms at least those of $Q_\pi$, linear terms at most those of $Q_\pi$.

At $(-1,-1)$ take the jet retaining the value, two first derivatives and mixed derivative, as a multiaffine polynomial. Write $T$ for the resulting linear map. Every allowed input has output coefficients $(d,b,c,a)$ in order $1,x,y,xy$ satisfying $bc-da\ge0$. Indeed the logarithmic derivative in $x$ at a real $x$ is a sum of reciprocals of differences from roots in the closed lower half-plane when $y$ is in the upper half-plane. Its imaginary part is nonpositive. Taking the first-order limit towards real $y$ gives the Rayleigh sign where the polynomial is nonzero, and continuity handles the remaining points. For clarity the jet consists of the constant, linear and mixed terms in $(x+1),(y+1)$ around $(-1,-1)$. The Rayleigh difference of a multiaffine polynomial is constant, namely $bc-ad$ in the ordinary monomial basis. Thus the jet preserves the difference at the chosen point and fixes partition outputs.

For $S\succeq0$ the input $P_S$ is allowed by the determinant with $S^{1/2}YS^{1/2}$ and Gram minors. Also $P_I-\lambda D_uD_vP_I$ is allowed for orthonormal real $u,v$ and $0\le\lambda\le1$, where $D_u$ differentiates $S$ along $uu^{\mathsf T}$. Indeed $P_{I-suu^{\mathsf T}-tvv^{\mathsf T}}$ is stable by adding $i\epsilon I$ to $Y$, using the negative imaginary part of its inverse and passing to the limit. For a stable polynomial affine in $s,t$, applying $1-\lambda\partial_s\partial_t$ preserves stability. Write it as $a+bs+ct+dst$ after fixing other variables in the upper half-plane. When $d\ne0$, $\alpha=-c/d$ has nonpositive imaginary part by letting $t$ go to positive imaginary infinity. The $t$ root moves by $\lambda/(s-\alpha)$, with nonpositive imaginary part. The case $d=0$ is unchanged. Specialize at zero by continuity of stability. For each nonzero Gram coefficient the mixed derivative divided by the original coefficient is the Gram determinant of the projections of $u,v$ onto the selected column space, in $[0,1]$. Dependent columns give zero throughout. This proves coefficient positivity in the weak sense.

For the separated input the target has coefficients $(1,1,1,1)$. The comparison and $bc\ge da$ give $1\ge bc\ge da\ge1$, forcing each bound to be tight. Thus the separated input forces $TP_I=(1+x)(1+y)$. Put $g(Z)=(TP_{I+Z})(-1,-1)$ for symmetric real $Z$, and denote the first and mixed derivatives there by $b(Z),c(Z),a(Z)$. Near zero $bc-ag\ge0$ and at zero $b=c=g=0,a=1$. Testing both signs gives $g_1=0$ in the homogeneous expansion. Each $g_j$ is a linear combination of order-$j$ minors by determinant expansion. The preceding mixed-derivative input and differentiation of the output inequality at $\lambda=0$ give $g_2(uu^{\mathsf T}+vv^{\mathsf T})\ge0$.

For $Z_{ij}=E_{ij}+E_{ji}$ the average of $P_I$ and $P_{I+Z_{ij}}$ is allowed by the one-edge forest operator, or its determinant and mixed-derivative proof above. The sum of the corresponding target polynomials is $(2+x)(1+y)$, $(1+x)(2+y)$ or $2(1+x)(1+y)$. Each has positive coefficients and zero Rayleigh difference. The coefficient bounds force equality throughout. Hence $g(Z_{ij})=0$ and $g_2(E_{ii}+E_{jj})=-g_2(Z_{ij})=0$ by the only nonzero order-two minor. Summing over pairs gives $g_2(I)=0$. In every orthonormal basis the six analogous values sum to zero and are nonnegative, so all vanish. Diagonalizing arbitrary $Z$ proves $g_2=0$.

Now $b_1c_1\ge0$ on all directions. These two linear forms must be dependent and vanish together on some hyperplane $\ker l$. On that hyperplane the first possible odd term of $bc-ag$ is $-g_3$, so $g_3$ vanishes there. Write $g_3(Z)=\operatorname{tr}(B\operatorname{adj}Z)$ with $B$ symmetric. For any unit $v$ diagonalize the trace-pairing matrix of $l$ restricted to $v^\perp$. In this basis take the three-by-three block with zero diagonal and all other entries one, extended by zero on $v$. It lies in $\ker l$ and has adjugate $2vv^{\mathsf T}$. Thus $v^{\mathsf T}Bv=0$ for every $v$, proving $g_3=0$. Only $g(Z)=s\det Z$ remains. For $01|23$ and the one-block partition both marked edges become loops, so the linear coefficients vanish and $g\ge1$. The determinants of $S_\pi-I$ are respectively $1,-3$, giving the two incompatible bounds.

## From a uniform approximation to an integer contradiction
Use the partition inputs and stability requirement of the nine-partition argument, now on all partitions. Scale output variables by $\theta_0/\theta_e,\theta_0/\theta_f$ and divide the output by $\theta_0$, for the respective coefficient multipliers $\theta_0,\theta_e,\theta_f,\theta_{ef}>0$. The comparison with target $(d,b,c,a)$ is now $d'\ge d$, $0\le b'\le b$, $0\le c'\le c$, $a'\ge a/\lambda$, where $\lambda=\theta_e\theta_f/(\theta_0\theta_{ef})$. The separated case gives $\lambda\ge1$. Suppose $\lambda\le1+\delta$ for $\delta=10^{-8}$. Take the same jet $T$, write $Q(d,b,c,a)=bc-da$ and let $\beta$ be its polarization without division by two.

On $0,1,*$ number the five partitions by separation, $01$, $0*$, $1*$, and full connection, starting at zero. Independently on each side, with the second triple numbered $2,3,*$, choose a uniform distribution on any singleton or on $\{0,1\},\{2,4\},\{3,4\}$. Glue at $*$ and restrict to the four numbered points. These $64$ laws are obtained from independent forest edges, since each two-point mixture adds one fair edge to a fixed forest. Deterministic edges can first be given probabilities tending to one. For a finite stage the weighted determinant is stable by applying $1-w_{ij}\partial_i\partial_j$ to the determinant with edge Laplacians added and independent diagonal variables, then setting the diagonal variables to one. This is the forest operator in the matrix calculation. It works after any real congruence of $Y$ because the rank-one coefficients remain positive semidefinite. The image has nonnegative Rayleigh difference. No cycle can use both sides, so the target mean is $v=(1,b,c,bc)$ for separation probabilities $b,c$. For $bc>0$ the comparison and $b'c'\ge d'a'$ imply $1\le d'\le\lambda$, $b/\lambda\le b'\le b$, $c/\lambda\le c'\le c$, $bc/\lambda\le a'\le bc$. If $bc=0$, first replace each deterministic edge by an independent edge of probability $1-\epsilon$. The support is still a union of forests meeting only at the central vertex. Leaving every edge absent has positive probability, so both separation probabilities are positive and the same argument applies. Pass to the limit by finite linearity. Taking limits gives

$$
 \|U_0-v\|\le2\delta,\qquad 0\le Q(U_0)\le bc\delta,\qquad U_0=\mathbb E TP_{S_\pi}.
$$

Let $m(S)$ be the vector of minors of a symmetric four-by-four matrix from orders zero through four, keeping only row sets lexicographically at most the column sets and dropping $[03,12]$ by the relation $[01,23]-[02,13]+[03,12]=0$. This leaves $1+10+20+10+1=42$ coordinates. Cauchy--Binet gives $TP_S=Cm(S)$ for a real matrix $C$. Flatten its rows and append one to obtain $Z$, with $M=\|Z\|\ge1$. For each matrix unit $E_{ij}$ set $L_s=I+sE_{ij}$ and expand

$$
 \mathbb E m(L_s S_\pi L_s^{\mathsf T})=r_0+s r_1+s^2r_2,\qquad U_i=Cr_i .
$$

Each minor changes by at most two single row or column replacements and one joint replacement, whose values are zero or signed units. Thus $\|r_1\|\le2\sqrt{42}$ and $\|r_2\|\le\sqrt{42}$. The polynomial $Q(U_0+sU_1+s^2U_2)=\sum D_i s^i$ is nonnegative on the real line. Set $W=\|r_1\|^2+5(1+\|r_2\|^2)/2+1$. For $|s|\le1/1000$ use $|Q(x)|\le\|x\|^2/2$ and $|\beta(x,y)|\le\|x\|\|y\|$ to bound

$$
 \frac{|D_2|+|s D_3|+s^2|D_4|}{M^2}
 \le \tfrac12\|r_1\|^2+(2+2\delta)\|r_2\|+85|s|+22s^2\le W/2 .
$$

Use $|s|=\sqrt{2bc\delta/W}/M$ with sign opposite to $D_1$. This gives $|D_1|\le M\sqrt{2bc\delta W}$, also valid when $bc=0$ by nonnegativity at a zero. Replacing $U_0$ by $v$ costs at most $26\delta M$ in the first derivative.

Form $\mathcal A$ with four rows per distribution evaluating $Cr_0-v$ using the last coordinate for the constant and sixteen rows evaluating $(bc,-c,-b,1)Cr_1$. These are the negatives of the polarized terms at $v$. The exact checks reproduced below give

$$
 128\sum bcW=956144,\qquad
 6000(16\mathcal A)^{\mathsf T}(16\mathcal A)-256 I_{169}\succ0.
$$

For reproduction, a partition minor is zero unless the two lists of block labels are repetition free with identical underlying sets, in which case it is the permutation sign. Obtain $r_1$ by adding the two separate index replacements and $r_2$ by replacing simultaneously. Alternatively interpolate at $0,\pm1$. After multiplication by sixteen all rows are integral because $4r_i,2b,2c$ are integral. Check the leading minors by symmetric fraction-free elimination, replacing the remaining block $H$ with $(pH-xx^{\mathsf T})/p_{\rm prev}$ at pivot $p$ and lower column $x$, starting with divisor one. The determinant identity for a bordered minor gives exact division. Every pivot is positive in the supplied computation. Thus

$$
 M/\sqrt{6000}<\|\mathcal A Z\|
 \le M\bigl(\sqrt{15000\delta}+32\cdot26\delta+16\delta\bigr)<M/\sqrt{6000}.
$$

The middle bound uses $1024$ direction rows and $64$ four-vectors. This contradiction bounds the uniform linear strategy alone.

The step size in the derivative estimate is legal because $W\ge1$, $M\ge1$, $bc\le1$ and $\sqrt{2\delta}<1/1000$. For the last comparison, $\sqrt{15000\delta}<123/10000$, $848\delta<1/100000$ and $(1231/100000)^2\cdot6000<1$. These rational bounds separate the two sides strictly. The conclusion is a bound on the coefficient relaxation for the stated strategy only.

## Exact arithmetic

Run the following block with Python 3.11 or later and assertions enabled. It uses only the standard library.

~~~python
"""Exact Gram certificate for the four-terminal obstruction. Python 3.9+."""
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from hashlib import sha256
I = tuple(range(4))
def indices():
    for k in range(5):
        for p in combinations_with_replacement(combinations(I,k),2):
            if p!=((0,3),(1,2)):
                yield p
B = list(indices())
def check(x):
    if not x:
        raise ValueError('certificate failed')

# The five local states in order are 0, pair, left-center, right-center, all.
arms = [(i,) for i in range(5)]+[(0,1),(2,4),(3,4)]
def partition(i,j):
    # center is 4. Only equalities of labels matter.
    def local(t,x,y):
        return [(x,y),(x,x),(4,y),(x,4),(4,4)][t]
    return local(i,0,1)+local(j,2,3)

def minor(p,r,c):
    # Minors of the equivalence relation matrix are 0 or a sign.
    x,y = [tuple(p[i] for i in a) for a in (r,c)]
    if len(set(x))<len(x) or sorted(x)!=sorted(y):
        return 0
    u = [y.index(i) for i in x]
    return (-1)**sum(i>j for i,j in combinations(u,2))

@lru_cache(None)
def triple(p,i,j):
    # Elementary congruence M=(I+t E_ij) S (I+t E_ij)^T
    def replace(r):
        return tuple(j if a==i else a for a in r)
    w,d,h=[],[],[]
    for r,c in B:
        w.append(minor(p,r,c))
        d.append((i in r)*minor(p,replace(r),c)+
                 (i in c)*minor(p,r,replace(c)))
        h.append((i in r and i in c)*minor(p,replace(r),replace(c)))
    return w,d,h

def data():
    # Average multiplied by 4. The two separation probabilities are b/2,c/2.
    def twice(X):
        return (2//len(X))*sum(k in (0,2,3) for k in X)
    for X,Y in product(arms,repeat=2):
        m=4//(len(X)*len(Y))
        P=[partition(x,y) for x,y in product(X,Y)]
        for i,j in product(I,repeat=2):
            rows=(triple(p,i,j) for p in P)
            w,d,h=([m*sum(r) for r in zip(*t)] for t in zip(*rows))
            yield twice(X),twice(Y),i,j,w,d,h

def equations():
    # Output order (1,e,f,ef), with a final homogenizing coordinate.
    for b,c,i,j,w,d,h in data():
        if i==j==0:
            for k,t in enumerate([4,2*b,2*c,b*c]):
                row=[0]*168
                row[k*42:(k+1)*42]=w
                yield [4*r for r in row]+[-4*t]
        yield [t*r for t in (b*c,-2*c,-2*b,4) for r in d]+[0]

def gram(A):
    # Store upper triangle.
    G=[[0]*169 for _ in range(169)]
    for r in A:
        v=[(i,t) for i,t in enumerate(r) if t]
        for i,t in v:
            for j,u in v:
                if i<=j:
                    G[i][j]+=t*u
    return G

def certificate():
    check(len(B)==42)
    A=list(equations())
    check(len(A)==1280 and all(len(r)==169 for r in A))
    text=''.join(' '.join(map(str,r))+'\n' for r in A)
    print('16 A, row-major SHA256',sha256(text.encode()).hexdigest())
    # Norm bound for perturbed directional rows using 2 |h| <= 1 + |h|^2
    q=lambda x:sum(i*i for i in x)
    V=sum(b*c*(2*q(d)+5*q(h)+112) for b,c,i,j,w,d,h in data())
    print('128 times weighted sum',V)
    check(V==956144 and V<128*7500)
    G=gram(A)
    # 6000 G - 256 I. Fixed-point Schur elimination rounded down
    # in Loewner order. All pivots are rigorously positive.
    scale=10**16
    for i in range(169):
        for j in range(i,169):
            G[i][j]*=6000*scale
        G[i][i]-=256*scale
    piv=[]
    for k in range(169):
        R=G[k]
        check(R[k]>0)
        piv.append(R[k])
        for i in range(k+1,169):
            for j in range(i,169):
                G[i][j]-=R[i]*R[j]//R[k]
            G[i][i]-=168-k
    check(min(piv)==7899483016614483595)
    print('minimum scaled pivot',min(piv))
    print('PASS 1280 rows, 169 positive pivots')
if __name__=='__main__':
    certificate()
~~~

As a separate implementation, the following reconstruction obtains the directional coefficients at parameters $0,1,-1$. Run it in a fresh interpreter.

~~~python
"""Independent reconstruction by forests, three-point interpolation and Bareiss."""
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product, permutations
from fractions import Fraction as Q

def check(test):
    if not test: raise ArithmeticError('certificate mismatch')

def select(a,b,h):
    ua,ub,ab=(a,4),(b,4),(a,b)
    return [(),(ab,),(ua,),(ub,),(ua,ub),
            (), (ua,), (ub,)][h], [(),(),(),(),(),(ab,),(ub,),(ua,)][h]

def outcomes(h,k):
    f,r=select(0,1,h)
    g,s=select(2,3,k)
    free=r+s
    for b in product((0,1),repeat=len(free)):
        label=list(range(5))
        for i,j in f+g+tuple(e for t,e in zip(b,free) if t):
            check(label[i]!=label[j])
            label=[x if x!=label[i] else label[j] for x in label]
        yield tuple(int(x==y) for x in label[:4] for y in label[:4])

I=list(range(4))
def minors(Z):
    for k in range(5):
        sets=list(combinations(I,k))
        for u in sets:
            for v in sets:
                if v<u or (u==(0,3) and v==(1,2)):continue
                t=0
                for p in permutations(v):
                    c=1
                    for i,j in combinations(p,2):
                        if i>j:c=-c
                    for i,j in zip(u,p):c*=Z[i][j]
                    t+=c
                yield t

@lru_cache(None)
def sample(S,i,j,t):
    # Apply the elementary matrix to rows and then columns.
    Z=[list(S[4*k:4*k+4])for k in I]
    Z[i]=[x+t*y for x,y in zip(Z[i],Z[j])]
    for row in Z:row[i]+=t*row[j]
    return list(minors(Z))

def construct():
    A=[]
    total=0
    for u,v in product(range(8),repeat=2):
        P=list(outcomes(u,v))
        b=sum(1-x[1] for x in P)*2//len(P)
        c=sum(1-x[11] for x in P)*2//len(P)
        check(sum((1-x[1])*(1-x[11]) for x in P)*4==b*c*len(P))
        for i,j in product(I,repeat=2):
            def vec(t):
                return [sum(l)*(4//len(P))
                        for l in zip(*(sample(x,i,j,t)for x in P))]
            f=vec(0)
            d=[(p-m)//2 for p,m in zip(vec(1),vec(-1))]
            h=[p-a-x for p,a,x in zip(vec(1),f,d)]
            check(vec(2)==[x+2*y+4*z for x,y,z in zip(f,d,h)])
            if i==j==0:
                for l,a in enumerate((4,2*b,2*c,b*c)):
                    A.append([4*z*int(r==l) for r in I for z in f]+[-4*a])
            A.append([z*t for t in (b*c,-2*c,-2*b,4)for z in d]+[0])
            total+=Q(b*c,4)*(Q(sum(x*x for x in d),16)+
                      Q(5,2)*(1+Q(sum(x*x for x in h),16))+1)
    check(total==Q(956144,128))
    return A

def run():
    A=construct()
    sha=sha256()
    for r in A:sha.update((' '.join(str(x) for x in r)+'\n').encode())
    print('independent SHA256',sha.hexdigest(),flush=True)
    check(sha.hexdigest()=='1583ca09c402f7e2c155e46254a1252d12018cadee34e4e6c321d4483cae5718')
    m=len(A[0])
    cols=[{i:t for i,t in enumerate(r) if t} for r in zip(*A)]
    M=[[0]*m for _ in range(m)]
    for j,y in enumerate(cols):
        for i,x in enumerate(cols[:j+1]):
            M[i][j]=6000*sum(x[k]*y[k] for k in x.keys()&y.keys())
        M[j][j]-=256
    last=1
    for k,r in enumerate(M):
        check(r[k]>0)
        for a in range(k+1,m):
            for b in range(a,m):
                u,v=divmod(M[a][b]*r[k]-r[a]*r[b],last)
                check(v==0)
                M[a][b]=u
        last=r[k]
    print('exact determinant: bits',last.bit_length(),'mod 1000000007',last%1000000007)
    print('PASS 169 leading principal minors')
if __name__=='__main__':run()
~~~

[Source notes and prior work](references.md)

## Real outputs and Hermitian pencils

Require real-coefficient outputs for real stable inputs in the jet argument. For complex columns the pencil $Y=\sum_j z_j b_j b_j^*$ has Hermitian imaginary part $(Y-Y^*)/(2i)=\sum_j(\operatorname{Im}z_j)b_jb_j^*$, which is positive semidefinite in the upper half-plane. Add $i\varepsilon I$ for strict positivity and pass to the limit before specializing real diagonal parameters. Pairing conjugate off-diagonal terms yields real coefficients in the comparison. Comparison factors used uniformly over partitions must be positive and independent of the partition.
