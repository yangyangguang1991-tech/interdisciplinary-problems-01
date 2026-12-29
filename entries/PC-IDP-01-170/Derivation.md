# A factor of 61 over 60 for two forest edges

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-170](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-170)

The first proposed uniform upper bound is $61/60$ times the product of inclusion probabilities.

We use the determinant method of [Purbhoo](https://arxiv.org/abs/2612.21051) and [Kortchemski's project](https://hexagonmath.org/2612.02026v1), including the matrix stability approach and the adjacent-edge comparison. Their contributions should be distinguished from the deductions below. No priority for the underlying method is claimed.

## Attribution

Theorem 3.1 in [Kortchemski's forest correlation project](https://hexagonmath.org/pdf/2612.02026v1#page=2) supplies the earlier two-pair inequality. Theorem 1.2 gives the comparison factor $1.018781$.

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

## A comparison for all response minors

Use $m$ terminals and interior set $I$. Write $W_\pi$ for each exact terminal partition weight, $D$ for full separation and $x_{ij}=W_{ij}/D$ when the only nonsingleton block is $ij$. Write $L$ for the terminal Laplacian with weights $x_{ij}$. On the graph induced by the terminals and $S\subseteq I$ write the Laplacian in blocks $A_S,B_S,B_S^{\mathsf T},K_S$, and put

$$
d_S=\det K_S,\qquad \Lambda_S=A_S-B_SK_S^{-1}B_S^{\mathsf T}.
$$

Give $S$ mass $d_S\Phi(H[I\setminus S])/D$, omitting singular terms. For any terminal matrix $Z$, including nonsymmetric ones,

$$
D\mathbb E\det(Z+\Lambda_S)=\sum_\pi W_\pi\det(U_\pi^{\mathsf T}ZU_\pi).
$$

Add $Z$ to the terminal block and take the Schur complement. The principal interior quadratic form is the sum of weighted squared differences with terminal coordinates set to zero. Thus a singular interior block means a component without terminals and the determinant is identically zero. Expanding in edge weights, each chosen edge merges its endpoints by cofactor expansion, while a cycle gives zero. A residual component missing the terminals gives a zero row. Thus only forests whose every component touches a terminal survive. Multiplication by the other forest weight gives each forest once, with $S$ exactly the interior vertices in terminal components. The coefficient of $\det Z$ gives the normalization. In particular $D>0$ since the empty forest separates the terminals, and the empty interior subset uses the convention $\det K_\varnothing=1$.

For each block choose a tree and wedge all the edge differences of these trees to obtain $\omega_\pi$, independent of choices up to sign by integral basis change. Comparing complementary minors of $Z$ yields

$$
M_k=\mathbb E\bigwedge^k\Lambda_S
    =\sum_{m-|\pi|=k}(W_\pi/D)\omega_\pi\omega_\pi^{\mathsf T}.
$$

Indeed the coefficient of the product of the chosen tree weights in the determinant with their rank-one matrices added to $Z$ is both the merged determinant and its complementary-minor expansion with outer product $\omega_\pi\omega_\pi^{\mathsf T}$. Row and column sets distinguish the minors. In particular $M_1=L$.

**Monotonicity at the terminals.**
Let $\eta^a$ be the interior vector of edge weights from terminal $a$, $p=\sum_a\eta^a$ and $H_0$ the interior graph. Weight an interior forest by $w(F)\prod_U(1+p(U))/D$. Then

$$
M=\mathbb E\sum_U\frac{{\bf1}_U{\bf1}_U^{\mathsf T}}{1+p(U)},\quad
 Mp+\operatorname{diag}M={\bf1},\quad
 x_{ij}=w_{ij}^{\rm dir}+(\eta^i)^{\mathsf T}M\eta^j .
$$

The last identity distinguishes direct attachment from a single tree attached to both terminals. The diagonal operator gives $y^{\mathsf T}My=D_y\log R_{H_0}(\operatorname{diag}p)$, hence $K=-\partial_{p_l}M\succeq0$ by the matrix inequality. Vary edge $al$. On indices other than $a$ set

$$
Q_{ij}=(\eta^i)^{\mathsf T}K\eta^j+{\bf1}_{i=j}\sum_v\eta^i_v K_{vv}.
$$

Since $Me_l=Kp+\operatorname{diag}K$, differentiation gives $x'_{ij}=-Q_{ij}$ for distinct $i,j\ne a$, and $x'_{ai}=\sum_{j\ne a}Q_{ij}$. Indeed for $i\ne a$ the derivative of the diagonal degree is $x'_{ia}+\sum_{j\ne i,a}x'_{ij}=Q_{ii}$. For a vector $y$ indexed by $i\ne a$ the quadratic form of $Q$ is the form of $K$ at $\sum_i y_i\eta^i$ plus $\sum_{i,v}y_i^2\eta^i_v K_{vv}$, both nonnegative. The reduced derivative of $L$ is exactly $Q\succeq0$ and the full derivative has zero row sums, proving monotonicity.

Use deletion and contraction of $al$, denoted by subscripts zero and one. They mix the $M_k$ and $L$ with the same probability $\alpha=w_{al}D_1/(D_0+w_{al}D_1)$ since none of the terminals are identified with another. Here $D_0,D_1$ are strictly positive, since both reduced problems allow the empty forest. Thus $d\alpha/dw_{al}=D_0D_1/(D_0+w_{al}D_1)^2>0$. The derivative of the mixture is therefore this positive scalar times $L_1-L_0$, giving $L_1-L_0\succeq0$. In $\bigwedge^k(L_0+t(L_1-L_0))=\sum_j t^j C_j$ every coefficient is positive semidefinite by compression of the corresponding tensor product expansion to the alternating subspace. Hence $\Gamma_k=M_k-\bigwedge^k L$ satisfies

$$
\Gamma_k=(1-\alpha)\Gamma_{k,0}+\alpha\Gamma_{k,1}
            +\sum_{j=2}^k(\alpha-\alpha^j)C_j\succeq0
$$

by induction on positive edges. Deleting or contracting a positive edge reduces the number of positive edges, dropping loops on contraction. With no terminal-to-interior edge the response is fixed. At order $m-1$ a principal minor and the matrix-tree theorem now give $CD^{m-2}\ge\sum_\tau\prod_{ij\in\tau}W_{ij}$ for the all-together mass $C$.

**Four-terminal restrictions.**
Set $N_{ijk}=W_{ijk}/D-e_2(x_{ij},x_{ik},x_{jk})$ where $e_2$ sums pair products, and $\delta_{ij|kl}=x_{ij}x_{kl}-W_{ij|kl}/D$. On the vector $(e_0-e_1)\wedge(e_2-e_3)$ the squared inner products of the partition wedges are four for each triple, sixteen for $01|23$ and zero for the other two-pair partitions. Thus $\sum N_{ijk}\ge4\delta_{01|23}$. The abstract data with $D=1$, $x_{01}=x_{23}=3/8$, other $x_{ij}=1/4$, triple masses $5/16$, two-pair masses zero and full mass $109/200$ give $1/4<9/16$, excluding realizability.

We also need the individual comparison $\delta_{01|23}\ge0$ of the cited terminal-partition results. For completeness $K$ is entrywise nonnegative as well. The diagonal monotonicity follows from its quadratic forms. For $v\ne s$ decompose at the first step from $v$ to $s$ in their common tree to get

$$
M_{vs}=M_{vv}\sum_{i\ne v}w_{vi}M^{H_0-v}_{is}((p_j+w_{vj})_{j\ne v}).
$$

The denominator identity is $DM_{vv}=R_{H_0-v}(\operatorname{diag}(p_j+w_{vj}))$. The tree leading to $s$ takes the designated edge and each other tree chooses a root, an edge to $v$, or neither. Induction on vertices proves monotonicity in each $p_l$ and gives the entrywise sign of $Q$. Direct terminal edges leave $\delta$ unchanged. For an edge $0l$ one has $x'_{01}\ge0$ and $x'_{23}\le0$. Differentiate the unnormalized difference using $W'_{ij}=D_1x_{ij}+Dx'_{ij}$ to obtain

$$
(D\delta_{01|23})'=D_1\delta^{H/(0l)}_{01|23}
                          -D^2x'_{01}x'_{23}/D_1\ge0 .
$$

Start with terminal zero isolated after removing the direct edges, and increase its incident weights one by one. The contraction term uses induction on interior vertices and the assertion is immediate without interior vertices.

## The factor 65 over 64

Remove the two disjoint probes $01,23$ to obtain $H$ and normalize the partition masses by its separation mass $D$. With probe weights $\lambda,\mu$ put

$$
Z_G/D=n+A\lambda+B\mu+u\lambda\mu .
$$

For positive probe weights the ratio of joint to product probability is
$1+(nu-AB)/((A+u\mu)(B+u\lambda))\le\max(1,nu/(AB))$. Write $z=x_{01},w=x_{23},r_i=x_{i2}+x_{i3}$ for $i=0,1$, and $v=r_0+r_1=u-1$. Only separation and a single cross pair allow both probe insertions. Identify $2,3$. The three single-pair coordinates are $z,r_0,r_1$, and the tree inequality gives

$$
B=u(1+z)+r_0r_1+E,\qquad E\ge0 .
$$

In detail $B$ counts all forests remaining after contracting the probe $23$, in units of $D$. Separation of the remaining three vertices has weight one because a prior $23$ path is forbidden after contraction. Their three single pairs contribute $z+r_0+r_1$, and full connection contributes $z(r_0+r_1)+r_0r_1+E$. Summing gives the claimed identity. There is an exchanged identity for $A$ using column sums.

Write $R=R_H/D$, with subscripts denoting the directions $h=e_0-e_1,k=e_2-e_3$. Then $\Delta=R_hR_k-RR_{hk}\ge0$. At $X=xE_0+yE_1$, $E_i=e_ie_i^{\mathsf T}$, one has

$$
\begin{aligned}
 R&=n(1+x+y)+Axy,\qquad R_h=A(2+x+y),\\
 R_k&=2B+(B+1+z+r_1)x+(B+1+z+r_0)y+(u+1)xy,\\
 R_{hk}&=3u+1+(u+1)(x+y).
 \end{aligned}
$$

These four coefficients are obtained for each of the fifteen partitions by summing the coordinates of each direction over the blocks, then taking the coefficients of $1,s,t,st$ in the determinant of the identity plus the compressed $X$ and the two compressed rank-one updates with multipliers $s,t$. Equivalently each square-free coefficient is the Gram determinant of the corresponding compressed vectors. At $x=y=0$ this gives $4AB\ge n(3u+1)$, enough if $v=0$.

For $v>0$ put

$$
\begin{gathered}
 a=1/A,\quad b=1/B,\quad \tau=(u+1)^2/4,\quad\epsilon=nu/(AB)-1,\\
 f_0=1-a(uw+\tau),\qquad g_0=1-b(uz+\tau)=\eta-\omega,\\
 \eta=E/B,\qquad \omega=(r_0-r_1)^2/(4B).
 \end{gathered}
$$

Set $x+y=-2-W,\ x-y=-W(r_0-r_1)/v$, $L=(u+1)W^2+2W-v$, $Q=W^2-2vW$. Substitution using $xy=((2+W)^2-W^2(r_0-r_1)^2/v^2)/4$ gives

$$
\frac{u\Delta}{AB}=v+\frac{vb}4(Q-4u)-\frac Qv\omega
                         -(W^2+2W)\eta-\epsilon L .
$$

At $W=2u$, $Q=4u$, whence $\epsilon\le v/(4u^3+4u^2+3u+1)$. If $\epsilon>1/64$ then $4u^3+4u^2-61u+65<0$, so $4/3<u<5/2$ by the endpoint values and derivative. The same substitution gives $\eta\le v/(4u(u+1))<1/20$, also with the pairs exchanged. For $W=3u/2,2u,4u$ both $L,Q$ are positive. Dropping the $\eta$ deduction and using $\max(0,-g_0)\le\omega$ shows that both points $(a,\max(0,-f_0))$ and $(b,\max(0,-g_0))$ satisfy

$$
y\ge0,\qquad v(v-L/64)+\tfrac{v^2}4(Q-4u)c-Qy\ge0 .
$$

These are three upper lines in $(c,y)$ of negative, zero and positive slopes, yielding a compact polygon when nonempty.

**A second perturbation.**
Write $P=W_{01|23}/D$, $Q_0$ for the other two normalized two-pair masses combined. Set $T=9/5$ and use $X=-(T/2){\bf1}{\bf1}^{\mathsf T}$ on the terminals, zero elsewhere. By the same Gram expansion

$$
\begin{aligned}
 R&=(1-8T)n+T(3(A+B)+4P-2Q_0-v+2(w+z)),\\
 R_h&=(2-8T)A+T((5u+3)/2+2w),\\
 R_k&=(2-8T)B+T((5u+3)/2+2z),\qquad R_{hk}=-(57u-5)/5=-j .
 \end{aligned}
$$

For example the constant term per partition is $1-(T/2)\sum_U |U|^2$ with $U$ a block of terminals. For $X_1=(a,t)$, $X_2=(b,s)$ put

$$
U(c,y)=(1+y-\tau c)/u,\quad H(c,y)=2-8T+T((5u+3)c/2+2U(c,y)).
$$

Start at $t=-f_0,s=-g_0$ so $U_1=aw,U_2=bz$. Replacing $P$ by $wz$, dropping $Q_0$ and reducing $\epsilon$ to $1/64$ strictly increases the upper estimate of $1600u^2\Delta/(AB)$ since $1-8T<0$. Thus

$$
\mathcal F(X_1,X_2)=1600u^2\left\{H_1H_2+j\left[
 -\frac{4355}{320u}+T(3(a+b)-vab+4U_1U_2+2U_1b+2U_2a)\right]\right\}>0.
$$

The sign of its $t$ derivative is that of $-62/5+(159u+17)b/10+(2T+2j)U_2$. The last two coefficients dominate $(40/3)\tau,(40/3)u$ by endpoint checks for a concave quadratic and a linear function. Since $\tau b+uU_2=1+s\ge19/20$, the derivative is positive. Exchange sides for the other derivative. Raising $t,s$ to their positive parts therefore preserves strict positivity.

Write $\mathcal H(X)=\mathcal F(X,X)$. The homogeneous quadratic part is

$$
144\{9[(4u^2+u-1)c+4y]^2+(57u-5)[(4y-(u^2+1)c)^2-4u^3c^2]\}.
$$

Its minimum over $y$ equals $144(57u-5)u^2(-3u^2+74u+9)c^2/(57u+4)\ge0$. Thus $\mathcal H$ is convex and $\mathcal H(X)+\mathcal H(Y)-2\mathcal F(X,Y)\ge0$ by applying that quadratic to $X-Y$. A polygon vertex must have positive $\mathcal H$.

**The five sign checks.**
Encode the inequalities by nonnegative dot products with $(1,c,y)$. Row zero is $(0,0,1)$ and the next rows use $k=3,4,8$ respectively, with

$$
S=ku,\quad q=S^2-4vS,\quad L'=(u+1)S^2+4S-4v,\quad
 \ell_i=(v(256v-L'),16v^2(q-16u),-64q).
$$

Use indices $0,1,2,3$ in this order. The lines for rows zero and two are parallel since $q=16u$ for $k=4$. For each other pair put $(d,X,Y)=\ell_i\times\ell_j$. Test $B_{13}=d\ell_2\cdot(d,X,Y)$. For the other four pairs use

$$
\begin{aligned}
 m&=4(d+Y)-(u+1)^2X,\quad h=-124ud+9u(5u+3)X+9m,\\
 p&=4u^2(6Xd-vX^2)+m^2+4uXm,\\
 B_{ij}&=16h^2+(57u-5)(144p-4355ud^2)=d^2\mathcal H(X/d,Y/d).
 \end{aligned}
$$

The three column degrees are bounded by $4,4,2$, so each test polynomial has degree at most 18. For each pair $(l,r)=(8,11),(11,15)$ replace each monomial $b_i u^i$ by $b_i(l+rZ)^i(6+6Z)^{18-i}$. The following are the largest coefficients of the resulting polynomials, obtained by ordinary binomial expansion. A second calculation interpolates the values at the integers zero through eighteen using forward differences.

$$
\begin{array}{c|r|r}
ij&(8,11)&(11,15)\\ \hline
01&-94720688450961408000&-1647147844958564160000\\
03&-4206358086890500915200&-136304838060174950400000\\
12&-181057371569886304187449344&-10058825654832854636848742400\\
13&-5976745079881894723584000&-9414944151788920504320000000\\
23&-7433245770241797642774380544&-789683431521346230520538726400
\end{array}
$$

All are negative. This covers both intervals including their right endpoints by the leading coefficients. Thus vertex 13 is infeasible and the other four have negative values, contradicting strict positivity. This proves the stated factor, which still allows a positive covariance.

## Returning to edge probabilities

For positive disjoint probe weights the inclusion probabilities are $\lambda(A+u\mu)/Z_0,\mu(B+u\lambda)/Z_0$ and $\lambda\mu u/Z_0$ jointly, with $Z_0=n+A\lambda+B\mu+u\lambda\mu$. Their ratio is $u Z_0/((A+u\mu)(B+u\lambda))$. The determinant argument bounds this by $65/64$. Since $61/60-65/64=1/960>0$, multiplication by the nonnegative product of marginals proves the claimed weaker bound. The argument for this exponent needs no new graph assumptions. For adjacent probes the diagonal derivative argument applies, and parallel edges cannot coexist. Loops, zero activities or a zero marginal give zero joint probability. The two probes throughout are distinct.

## Exact arithmetic

Run the following block with Python 3.11 or later and assertions enabled. It uses only the standard library.

~~~python
"""Short integer certificate for the factor 65/64."""
from itertools import combinations
from math import comb
from fractions import Fraction as Q

def cross(a,b):
    return [a[i]*b[j]-a[j]*b[i] for i,j in [(1,2),(2,0),(0,1)]]

def table(u):
    v=u-1
    rows=[(0,0,1)]
    for k in (3,4,8):
        s=k*u
        q=s*s-4*s*v
        L=(u+1)*s*s+4*s-4*v
        rows.append((v*(256*v-L),16*v*v*(q-16*u),-64*q))
    out=[]
    for i,j in combinations(range(4),2):
        d,x,y=cross(rows[i],rows[j])
        if (i,j)==(0,2):
            assert d==0
            continue
        if (i,j)==(1,3):
            out.append(d*sum(a*b for a,b in zip(rows[2],(d,x,y))))
        else:
            m=4*(d+y)-(u+1)**2*x
            h=-124*u*d+9*u*(5*u+3)*x+9*m
            p=4*u*u*(6*x*d-v*x*x)+m*m+4*u*x*m
            out.append(16*h*h+(57*u-5)*(144*p-4355*u*d*d))
    return out

def coeff(samples):
    # Newton interpolation in the variable Z at Z=0,...,n.
    b=[Q(0)]*len(samples)
    a=[Q(1)]
    for k in range(len(b)):
        for l,t in enumerate(a):
            b[l]+=samples[0]*t
        samples=[z-y for y,z in zip(samples,samples[1:])]
        a=[(t-k*y)/(k+1) for t,y in zip([0]+a,a+[0])]
    return b

def certify(l,h,d,n):
    polys=zip(*[[(d+d*z)**n*t for t in table(Q(l+h*z,d+d*z))]
                for z in range(n+1)])
    return [max(coeff(list(p))) for p in polys]

if __name__=='__main__':
    for a,b in [(8,11),(11,15)]:
        C=certify(a,b,6,18)
        if any(t>=0 or t.denominator!=1 for t in C):
            raise ArithmeticError('invalid certificate')
        print(a,b,[int(t) for t in C])
    print('PASS sign certificate for 65/64')
~~~

[Source notes and prior work](references.md)
