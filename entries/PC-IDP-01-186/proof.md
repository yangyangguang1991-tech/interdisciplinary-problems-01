# The covariance to crossing ratio

In the specified star and three-terminal class with positive crossing probability and interior marginals, the proposed lower endpoint is the larger marginal. It is attained for unequal marginals only. The upper endpoint one is excluded.

The path example realizes the unequal case. The identity with the Rayleigh difference relates the upper endpoint to strictness.

## Setting

How do terminal partitions constrain edge and connectivity correlations? Edge inclusion and connectivity test different determinants.

## Terminal identities for unrooted forests

Take all acyclic edge sets of a finite undirected multigraph with mass $\prod_{e\in F}w_e$, $w_e\ge0$. Empty forests and isolated vertices count. For terminals numbered zero through three write $Z$ for total mass, $P,R$ for the respective masses of $0\sim1$ and $2\sim3$, and $J$ for their intersection mass. Let $Y$ be the combined mass of the two exact crossing partitions $\{02,13\}$ and $\{03,12\}$, where each pair denotes one block. Put $\Gamma=ZJ-PR$. Adding two marked edges of activities $s,t$ on the respective pairs gives

$$
Z' = Z+s(Z-P)+t(Z-R)+st(Z-P-R+J-Y).
$$

Indeed each pair must initially be disconnected and precisely the two crossing partitions would then close a cycle. Consequently the Rayleigh difference is $ZY-\Gamma$ and the inclusion covariance is $-st(ZY-\Gamma)/(Z')^2$. Negative correlation asks for $\Gamma\le ZY$. The lower bounds $\Gamma\ge PY,RY$ concern a different direction. Write $\succeq0$ for coefficientwise nonnegativity.

On the path in order $2,0,1,3$ write $a,b,d$ for edge probabilities. Every subset is acyclic, so these edges are independent with probabilities $w/(1+w)$. The two marginals are $b,abd$, the covariance is $abd(1-b)$ and the crossing probability is $ad(1-b)$. This realizes ratio $b$ for any two prescribed unequal interior marginals by choosing $ad$ to be their ratio. Swapping labels exchanges the roles. At equal interior marginals the construction would require deterministic outer edges.

For a cluster model of component weight $q$ and edge activities $qw_e$, division by $q^{\#V}$ gives each edge set the weight $q^{\#F-\#V+k(F)}\prod w_e$. The exponent is the cycle rank. The constant term is exactly the forest weight and the finite normalizer has positive constant term. Passing to the limit in a valid polynomial comparison after positive rescaling preserves nonnegative leading coefficients. This does not transfer a sign from a single nonzero value of $q$.

## A direct coefficient test

For a square-free monomial on edge set $S$ the coefficient of a product of two mass polynomials is the sum over $T\subseteq S$ of the first event indicator on $T$ times the second on $S\setminus T$, setting cyclic sets to zero. For a general monomial place doubled edges in both colors first. This proves the finite test by multiplication. The procedure enumerates all colorings, including mixed terms omitted by tests on one deterministic partition. No arbitrary-size conclusion follows without a structural reduction.

## A matrix inequality for unrooted forests

Let $\Phi(H)$ be the total weight of forests of $H$. For a partition $\pi$ let $U_\pi$ have the block indicators as columns. Put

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

To see this, on $R_\pi$ the difference $D_{e_i-e_j}-D_{e_i}D_{e_j}$ merges the two blocks if distinct and gives zero otherwise. Add the corresponding rows and columns before taking the cofactor of the difference direction. This combines the indicators but leaves two diagonal units instead of one on the new block. The extra unit contributes exactly the principal minor deleting both old blocks, removed by the second derivative. Differentiating this cofactor in both diagonal directions gives zero. Translation by $w_{ij}L_{ij}$ followed by the differential factor therefore adds the weighted merger, as the translation has degree one. Start with singletons, process the edges and commute translations with derivatives.

If $\operatorname{Im}X\succ\delta I$ for $\delta>0$, the determinant is nonzero when all $\operatorname{Im}y_i>-\delta$. For one differential factor fix other variables and write $a+bs+ct+dst$. If $d\ne0$, taking $t$ to positive imaginary infinity gives a limiting $s$ root $\alpha=-c/d$ with $\operatorname{Im}\alpha\le-\delta$. For any allowed $s$, subtracting $w_{ij}d$ shifts the forbidden $t$ root by $w_{ij}/(s-\alpha)$, with nonpositive imaginary part. When $d=0$ nothing changes. Thus $R_H(X)\ne0$. At real $X$ apply the same biaffine notation to $R_H(X+shh^{\mathsf T}+tkk^{\mathsf T})$. If $ad>bc$, at $s=\mathrm i$ the $t$ root has imaginary part $(ad-bc)/|c+\mathrm i d|^2>0$. Perturbing $X$ by a small positive imaginary scalar matrix keeps this root in the upper half-plane, a contradiction.

On a diagonal matrix with entries $p_i$ each component $U$ contributes $1+p(U)$, where $p(U)=\sum_{i\in U}p_i$. This also counts the choices of edges to a restored vertex, with total weights $p_i$. Deleting a common endpoint of two incident edges thus gives their negative correlation by the two diagonal directions. Parallel edges cannot both occur.

### A comparison for all response minors

Use $m$ terminals and interior set $I$. Write $W_\pi$ for each exact terminal partition weight, $D$ for full separation and $x_{ij}=W_{ij}/D$ when the only nonsingleton block is $ij$. Write $L$ for the terminal Laplacian with weights $x_{ij}$. On the graph induced by the terminals and $S\subseteq I$ write the Laplacian in blocks $A_S,B_S,B_S^{\mathsf T},K_S$, and put

$$
d_S=\det K_S,\qquad \Lambda_S=A_S-B_SK_S^{-1}B_S^{\mathsf T}.
$$

Give $S$ mass $d_S\Phi(H[I\setminus S])/D$, omitting singular terms. For any terminal matrix $Z$, including nonsymmetric ones,

$$
D\mathbb E\det(Z+\Lambda_S)=\sum_\pi W_\pi\det(U_\pi^{\mathsf T}ZU_\pi).
$$

Add $Z$ to the terminal block and take the Schur complement. A singular interior block means a component without terminals and the determinant is identically zero. Expanding in edge weights, each chosen edge merges its endpoints by cofactor expansion, while a cycle gives zero. A residual component missing the terminals gives a zero row. Thus only forests whose every component touches a terminal survive. Multiplication by the other forest weight gives each forest once, with $S$ exactly the interior vertices in terminal components. The coefficient of $\det Z$ gives the normalization.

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

Since $Me_l=Kp+\operatorname{diag}K$, differentiation gives $x'_{ij}=-Q_{ij}$ for distinct $i,j\ne a$, and $x'_{ai}=\sum_{j\ne a}Q_{ij}$. The reduced derivative of $L$ is exactly $Q\succeq0$ and the full derivative has zero row sums, proving monotonicity.

Use deletion and contraction of $al$, denoted by subscripts zero and one. They mix the $M_k$ and $L$ with the same probability $\alpha=w_{al}D_1/(D_0+w_{al}D_1)$ since none of the terminals are identified with another. Thus $L_1-L_0\succeq0$. In $\bigwedge^k(L_0+t(L_1-L_0))=\sum_j t^j C_j$ every coefficient is positive semidefinite by compression of the corresponding tensor product expansion to the alternating subspace. Hence $\Gamma_k=M_k-\bigwedge^k L$ satisfies

$$
\Gamma_k=(1-\alpha)\Gamma_{k,0}+\alpha\Gamma_{k,1}
            +\sum_{j=2}^k(\alpha-\alpha^j)C_j\succeq0
$$

by induction on positive edges. With no terminal-to-interior edge the response is fixed. At order $m-1$ a principal minor and the matrix-tree theorem now give $CD^{m-2}\ge\sum_\tau\prod_{ij\in\tau}W_{ij}$ for the all-together mass $C$.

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

There is an exchanged identity for $A$ using column sums.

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

The first and third rows in this four-row list are parallel. For each other pair put $(d,X,Y)=\ell_i\times\ell_j$. Test $B_{13}=d\ell_2\cdot(d,X,Y)$. For the other four pairs use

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

## Two-color rooted forests on a directed graph

The determinant-weighted variant was raised by Basdekis. The following proof also treats asymmetric weights. For $w_{ij}\ge0$ define $(L_Af)_i=\sum_{j\in A}w_{ij}(f_i-f_j)$ and $K_A(x)=L_A+\operatorname{diag}x_A$. Use $x\ge0$ and $\zeta>0$ as the two root weights. A red set $A$ has probability

$$
\mu(A)=\frac{\det K_A(x)\det K_{V\setminus A}(\zeta)}{\det K_V(x+\zeta)}.
$$

On positive-mass sets let $G_A$ be the inverse red matrix padded by zeros, and set $H=G_Ab$ for a real column $b_i=x_i y_i$. Then $\operatorname{Cov}(H_u,H_s)\ge0$. It is positive exactly if both vertices reach a common vertex with $b_t\ne0$ along positive directed edges, allowing empty paths.

**A convolution with matrix perturbations.** 
For an arbitrary real matrix $B$ with principal restriction $B[A]$,

$$
\sum_A\det(K_A(x)+B[A])\det K_{V\setminus A}(\zeta)
             =\det(K_V(x+\zeta)+B).
$$

Expand by rows, using outgoing edge differences, either root row or a row of $B$. Cycles give dependent rows. Every remaining component is directed toward a single nonedge row. Color the component by that root, treating perturbation rows as red. With red coordinates first the blue rows vanish on red columns, giving exactly the product of the two blocks. This proves the identity and normalizes the measure. In particular an induced matrix is invertible exactly if every vertex can reach a positive root within that set.

Write $G=K_V(x+\zeta)^{-1}$. For strictly positive $x$, divide by the unperturbed determinant and compare arbitrary minors of $B$ in the expansions of $\det(I+G_AB)$ and $\det(I+GB)$. This gives $\mathbb E\bigwedge^kG_A=\bigwedge^kG$. For general $x$ it holds for columns supported on positive red roots. Add a small weight at zero roots and pass to the limit. The equation for $G_A b$ bounds its magnitude by $\max_i |y_i|$ by the maximum principle along paths to a positive root. Consequently disappearing masses contribute zero even for products of entries in the indicated columns. Without the column restriction a single vertex with $x=0,\zeta=1$ disproves the assertion. In particular $\mathbb E H=h=Gb$ and for admissible $b,c$ the second minors give

$$
\operatorname{Cov}((G_Ab)_i,(G_Ac)_s)=
 \operatorname{Cov}((G_Ac)_i,(G_Ab)_s).
$$

**Elimination of a red vertex.** 
For $u\ne s$ write $J=V\setminus\{u\}$, $a_i=w_{ui}$, $c_i=w_{iu}$ and $\phi=h_u$. Use primes for the smaller model with $x'=x_J+c,\zeta'=\zeta_J$. With $b'=b_J+c\phi$ put $H^*=G'_A b'$ and $\omega=G'_A c$. The maximum principle gives $0\le\omega_i\le1$. The block equations for the full potential and the $u$ column of $G$ give $\mathbb E'H^*=h_J$ and $\mathbb E'\omega_s=G_{su}/G_{uu}$. Write

$$
\begin{aligned}
 d_A&=x_u+\sum_{i\in A}a_i(1-\omega_i),\\
 r_A&=b_u-x_u\phi+\sum_{i\in A}a_i(H_i^*-\phi)\\
    &=\sum_{i\in J}a_i(H_i^*-h_i)+\phi(\zeta_u+\sum_{i\in J\setminus A}a_i).
 \end{aligned}
$$

The last equality uses row $u$ of the full equation. The Schur complement when $u$ is red gives

$$
\mu(A\cup\{u\})=G_{uu}d_A\mu'(A),\quad
 H_u=\phi+r_A/d_A,\quad H_s=H_s^*+\omega_s r_A/d_A .
$$

A singular reduced red block has a vertex unable to reach either a red root or $u$, so it contributes nothing. When $d_A=0$, $x_u=b_u=0$. Increasing $x_u$ by a positive amount while fixing $b$ and passing to zero gives $r_A=0$ by the uniform maximum principle. Define $r_A^2/d_A$ as zero there.

Only red $u$ contributes to $\mathbb E[H_u(H_s-h_s)]$. Substitution and division by $G_{uu}$ give

$$
\mathbb E'[(d_A\phi+r_A)(H_s^*-h_s)]
          +\phi\mathbb E'[\omega_s r_A]+\mathbb E'[\omega_s r_A^2/d_A].
$$

Since $d_A\phi+r_A=b_u+\sum_J a_i(H_i^*-\phi\omega_i)$, the first term contains $-\phi\sum_J a_i\operatorname{Cov}'(\omega_i,H_s^*)$. The second contains $\phi\sum_Ja_i\operatorname{Cov}'(H_i^*,\omega_s)$. These cancel by the second-minor identity. Thus

$$
\begin{aligned}
 \frac{\operatorname{Cov}(H_u,H_s)}{G_{uu}}
  ={}&\sum_{i\in J}a_i\operatorname{Cov}'(H_i^*,H_s^*)\\
    &+\phi^2\mathbb E'[\omega_s(\zeta_u+\sum_{i\in J\setminus A}a_i)]
       +\mathbb E'[\omega_s r_A^2/d_A].
 \end{aligned}
$$

Every term is nonnegative by induction on vertices, using the variance on the diagonal.

**The exact strictness test.** 
The inverse entry on an induced red set is positive exactly for directed reachability. Indeed division by the diagonal gives a substochastic transition matrix with eventual absorption, so the convergent series of its powers detects paths. In the diagonal case take as red set a shortest path to any nonzero source. Only the endpoint contributes a nonzero source. Compare with the all-blue event to obtain a positive variance. Without such a path the potential vanishes.

For distinct vertices, first suppose $s$ cannot reach $u$. Then $\omega_s=0$ and $c$ vanishes at every vertex reachable from $s$. The first sum gives exactly the common-source test by induction, taking the first step on a simple path from $u$. If instead $s$ reaches $u$, a common source exists exactly when $u$ reaches a nonzero source. Suppose it does but covariance vanishes. Since $\mathbb E'\omega_s>0$ and $\zeta_u>0$, the second term forces $\phi=0$. The first sum forces $b'=b_J$ to vanish at every vertex jointly reachable within $J$ from $s$ and any $i$ with $a_i>0$.

Let $S$ be a simple path from $s$ to $u$ with $u$ removed. It has positive reduced mass since its last vertex has positive $c$. On $A=S$ one has $\omega_s>0$ and $r_A=b_u$, so the last term forces $b_u=0$. Take a shortest path from $u$ to a nonzero source and omit $u$, obtaining $P$. It misses $S$ or the source would be reachable from $s$ within $J$, contradicting the first sum. On $A=S\cup P$ both paths end at positive roots and $\omega_s>0$. The only nonzero source reachable from any active neighbor inside $A$ is the endpoint of $P$, and it is reached from the first vertex of $P$. Hence $r_A=\sum_i a_iH_i^*\ne0$, a contradiction. This proves strictness. Together with the second-minor identity, it shows that the symmetric source covariance matrix on the allowed columns has rank equal to the number of jointly reachable positive red roots. The result concerns this determinant-weighted law only.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

The quotient requires positive crossing probability. At the proposed lower endpoint distinguish equality at an actual interior input from approach along inputs with vanishing crossing probability. Exclusion of the upper endpoint still allows supremum one.

## The four-terminal star calculation
For three contacts normalize by the completely separated mass. Call the three single-pair values $x_i$ in order $01,02,12$ and let $d$ be the connected value minus $\sum_{i<j}x_i x_j$. The order-two response inequality gives $d\ge0$. Schubr's three-terminal bound gives $d^2+d\sum_{i<j}x_i x_j\le x_1x_2x_3$. One way to check the latter implication is to weight each partition by $\prod_B(1+\sum_{i\in B}z_i)$. The diagonal forest stability argument makes the Rayleigh difference in the first two marks nonnegative for every real third mark. Its quadratic discriminant is four times the normalized total mass times $d^2+d\sum_{i<j}x_i x_j-x_1x_2x_3$. If $d>0$ scale the three $x_i$ down together to $y_i$ giving equality by continuity. Use a star with arms $y_1 y_2/d,y_1 y_3/d,y_2 y_3/d$ and add direct weights $x_i-y_i$. The star's separated mass is $y_1y_2y_3/d^2$ by equality, so direct enumeration gives the stated singles and defect. Direct edges increase only their own single-pair parameters and preserve the defect. At $d=0$ use just the triangle. For two contacts use the ratio of joined to separated mass. These replacements preserve all terminal partition masses up to a common positive multiplier.

For four contacts multiply partition vectors by combining block trees and discarding cyclic unions. This operation depends only on the resulting partition and the edge count. Use $b_{ij}$ for a single pair, $t_{\hat i}$ for the triple omitting $i$, $p_\pi$ for two pairs and $c_*$ for full connection. For one star put $D_s=1+\sum h_i$, $x^s_{ij}=h_i h_j/D_s$, $\delta_s=\prod_i h_i/D_s^2$, $g_i^s=\prod_{j\ne i}h_j/D_s^2$ and $\gamma_s=1/D_s$. Its normalized vector is

$$
 \prod_{i<j}(1+x^s_{ij}b_{ij})
 \left(1+\sum_i(g_i^s+\delta_s)t_{\hat i}
             -\delta_s\sum_\pi p_\pi+(2\gamma_s-1)\delta_s c_*\right).
$$

For degree two this follows by subtracting the three tree products on each triple and the product on each pair partition. At degree three the first factor gives $\delta_s(D_s-1)^2/D_s$ by the weighted tree sum. Each direct edge meets two omitted-vertex terms and two double-pair terms, cancelling the opposite $\delta_s$ terms. The remaining mixed contribution is $3\delta_s(D_s-1)/D_s$. Adding the last correction gives $D_s\delta_s$, as required. Corrections on different stars have product zero by degree.

The effective direct weights on $01,23$ translate the probe variables, preserving the Rayleigh difference. Drop them for this calculation. Write the remaining cross weights as a matrix $x=\sum_s x^s$ with row labels $0,1$ and column labels $2,3$, locally indexed by zero and one. A direct cross edge is a single-cell branch with $\delta_s=0,\gamma_s=1$. Let $\alpha_s=(h_2+h_3)/D_s$, $\beta_s=(h_0+h_1)/D_s$ for stars and take both zero for direct branches. For $H(p,q)=pq/(p+q)$ with $H(0,0)=0$ set $e_i^s=\alpha_s H(x^s_{i0},x^s_{i1})$ and $f_j^s=\beta_s H(x^s_{0j},x^s_{1j})$. Sum over branches to obtain $e_i,f_j$, and put $E=\sum e_i,F=\sum f_j$. Let $r_i,c_j$ be the row and column sums, $v_s,v$ the branch and overall totals, $\bar i=1-i$, $Q=x_{00}x_{11}+x_{01}x_{10}$ and $W=\sum x_{ij}x_{\bar i\bar j}^2$.

Write the normalized probe polynomial as $Z+A\lambda+B\mu+u\lambda\mu$. Multiplying the vectors just obtained gives $u=1+v$, $A=u+c_0c_1+E$, $B=u+r_0r_1+F$, and

$$
 Z=A+B-u+T-Q+\sum_i e_i r_{\bar i}+\sum_j f_j c_{\bar j}
                            +2\sum_s\gamma_s\delta_s ,
$$

with $T$ the sum of the four triple products of matrix entries. Indeed the pure degree-two part from cross edges is $c_0c_1+r_0r_1-Q$. The triple corrections contribute $E+F+4\sum\delta_s$ and the double-pair corrections subtract $3\sum\delta_s$. The last star correction and the mixed direct terms give the rest. Using $r_0r_1c_0c_1-vT=(\det x)^2$ and $vQ-T=W$, the difference $AB-uZ$ is $(\det x)^2+D_2+D_3$, where

$$
 \begin{aligned}
 D_2&=Q-\sum_i e_i r_{\bar i}-\sum_j f_j c_{\bar j}+EF-2\sum_s\gamma_s\delta_s,\\
 D_3&=W-\sum_i e_i r_{\bar i}^2-\sum_j f_j c_{\bar j}^2-2v\sum_s\gamma_s\delta_s .
 \end{aligned}
$$

Split the first factor in $W$ by branch and then by $\alpha_s,\beta_s,\gamma_s$. For a row $(p,q)$ and the opposite entries $(X,Y)$ use $pX^2+qY^2-H(p,q)(X+Y)^2=(pX-qY)^2/(p+q)$. Do the same by columns. For the remaining part use $x^s_{ij}x^s_{\bar i\bar j}=\delta_s$ to complete the squares $\sum x^s_{ij}(x_{\bar i\bar j}-x^s_{\bar i\bar j})^2$. This leaves $D_3\ge-\sum_s\gamma_s v_s\delta_s$. Zero rows are omitted.

In $D_2$ the within-branch contribution is $\alpha_s\beta_s\delta_s=\gamma_s v_s\delta_s$, cancelling this loss. For distinct branches the cross term is bilinear in $(x,e,f)$ of each branch. Decompose each triple with weights $\alpha_s,\beta_s,\gamma_s$ into row inputs carrying their $H$, column inputs carrying their $H$, and individual cells with zero corrections. Two inputs on the same row give zero. Opposite rows $(p,q),(l,m)$ give

$$
 pm+ql-H(p,q)(l+m)-H(l,m)(p+q)
      =\frac{(pm-ql)^2}{(p+q)(l+m)} .
$$

Columns follow by transposition. For a row and column let $p,l$ be the entries at their intersection and $q,m$ the others. Their contribution is $(q-H(p,q))(m-H(l,m))\ge0$. A single cell is a row with a zero entry. This proves the inequality.

The normalized crossing mass is $Q-2\sum_s\delta_s$. It is positive exactly when two distinct branches occupy opposite cells. Their single-cell contribution is strictly positive since $\gamma_s>0$. If there is no crossing and one branch has four positive entries, all other cross matrices vanish and its rank-one identities give equality in all the squares. Otherwise no opposite cells are occupied and all terms vanish. Finally two disjoint crossing paths together with the marked edges form a cycle, and removing the marks from a common cycle gives such paths. This proves strictness for positive probe activities.

## Reduction to the finite cover calculation
First contract doubled edges in both colors and delete absent edges. A doubled cycle or a required loop contributes zero. Parallel weights enter through their sum, so substitution back preserves coefficient signs. The image of the cover remains a cover. If a tested pair is already identified both differences vanish. If the two pairs become the same, the crossing mass is the mass of failure of that test and both differences vanish. For a shared endpoint use three terminals with single-pair masses $X_1,X_2,X_3$ in order $01,02,12$, separated and connected masses $D,C$, and $N=DC-\sum_{i<j} X_iX_j$. Then $P=X_1+C$, $R=X_2+C$, $Y=X_3$. Substitution gives $N+X_2X_3$ and $N+X_1X_3$.

Unmarked exterior vertices of degree at most one contribute common factors. Replace a degree-two unmarked vertex with weights $x,y$ by one edge of weight $xy/(1+x+y)$ and factor out $1+x+y$ in every partition mass. In a quadratic test the factors become $(xy)^i(1+x+y)^{2-i}$ for $i=0,1,2$. An isolated mark makes the comparison trivial. Move a leaf mark with incident weight $w$ to its neighbor. For a leaf in the first pair the enlarged quantities are $w(1+w)\Gamma,wY,wP,(1+w)R$. Thus the differences become $w\Gamma+w^2(\Gamma-PY)$ and $w(1+w)(\Gamma-RY)$. In the three-point test moving terminal zero gives $N'=w((1+w)N+X_1 X_2)$ when labels remain distinct, and zero if the neighbor is another mark. These formulas follow by conditioning on the leaf edge.

For a square-free support assign every edge one color. With connection indicators $U,V$ and crossing indicators $Y$, twice the first difference is the sum over acyclic assignments of

$$
 (U_r-U_b)(V_r-V_b)-U_rY_b-U_bY_r .
$$

For the second interchange $U,V$. A connected color makes this expression nonnegative. The three-terminal defect likewise requires at least four components in total for a negative term. Hence only edge counts at most $2(k+m)-4$ need testing with $k$ cover vertices and $m$ outside vertices. Direct edges cost one and each exterior vertex of degree $s$ costs $s-2$ against budget $2k-4$. Only marked vertices may have cost zero.

For each base list choose direct pairs without repetition and a multiset of neighborhoods of size at least three. Start with two discrete partitions of the cover. For each neighborhood choose every red subset and its blue complement. Reject if a color repeats a block among its selected neighbors, otherwise merge the selected blocks. Direct edges merge two blocks in one color only. Add counts for identical ordered partition pairs. Since no forgotten vertex has any unprocessed incident edge, precisely these data determine future cycles. Mark masks are either distinct singleton cover positions or separate exterior vertices, even for equal nonsingleton masks. Keep the identity of each marked vertex through the mergers. Test all mark representatives modulo cover permutations and the allowed pair symmetries, retaining all base lists so relative placements are preserved.

At $k=5$ the base counts by cost are $1,20,205,1441,7835,35209,136356$. The mark counts for three labels are $35,60,81,70,51,29,14$ and for four $101,209,357,363,333,213,135$. Sum the convolution through cost six to obtain $9918506$ and $31709567$ tests. The sign results use the supplied cover enumeration. Counting the lists independently checks coverage totals, while the two-partition recursion computes the signs.

## Realizing every interior ratio and the unequal endpoint
For $\max(p,r)<t<1$ take the path $0,2,1,3$ with successive edge probabilities $p/t,t,r/t$. Each probability $z$ is realized by activity $z/(1-z)$. The events use opposite outer edges and share the middle one. Thus $y=(p/t)(r/t)(1-t)$ and $c=ty$. If $p>r$, use $2,0,1,3$ with probabilities $\sqrt{r/p},p,\sqrt{r/p}$. The first event uses only the middle edge and the second uses all three, giving ratio $p$. Exchange the pairs for $p<r$.

For equal marginals in the reduced star model choose two disjoint positive paths realizing a crossing and a shortest positive path between them. Such a connector exists because $p>0$. Retaining just this tree, let $t$ denote the probability of its whole connector and $a,b$ the two probabilities of the remaining disjoint required segments. Then $p'=at$, $r'=bt$, $c'=abt(1-t)$ and $y'=ab(1-t)$. At least one of $a,b$ is below one because at least one outer segment has an edge. Thus at least one lower comparison is strict. By coefficient nonnegativity in the reduced cover model, restoring positive weights preserves this strictness. Equality of the two original marginals then forces both to be strict. The upper endpoint is excluded by the common-cycle criterion.

## Dependence on the inputs

With positive crossing probability the normalized lower inequality follows by division, which preserves the inequality. Equality at the upper endpoint would require zero Rayleigh difference. The strictness criterion in the specified class excludes it. Approaching the endpoint by degenerating weights is a different operation from attaining it at positive weights.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)
