# A forest limit of cluster coefficient bounds

Scale activities as $q w_e$ and let $q$ decrease to zero. The connectivity coefficient bounds pass to the unrooted law on the same graph class.

The surviving subgraphs have zero cycle rank. The upper limit gives a factor involving two and the larger marginal, weaker than the edge target.

## Proofs and computations for this entry

For the two placements in Theorem 2 of the partial 2-tree argument, substitute the scaled activities before taking the forest limit. The lower and upper margins survive coefficientwise after division by the common power of the cluster weight. This does not establish the stronger edge bound.

[Three-terminal inequalities and two connectivity tests on partial 2-trees](Width-two.md) / [PDF](Width-two.pdf) / [TeX](Width-two.tex)

[width_two.py](width_two.py) / [Output](width_two.txt)  
[unpacked.py](unpacked.py) / [Output](unpacked.txt)  

The primary verification uses the Python standard library. The second implementation uses NumPy for explicit integer coefficient arrays.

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

## Required input

The positive-$q$ inequalities must hold for the same graph class along the full approach to zero with activities $q w_e$.

## Inference and scope

For $n$ vertices divide every term by $q^n$. Its power of $q$ becomes $|A|-n+k(A)$, the cycle rank. Thus forests survive with weight $\prod_{e\in A}w_e$ and cyclic sets vanish. The empty configuration gives positive limiting denominator. Finite sums, products and cleared inequalities pass to the limit. A limit of nonnegative inequalities need not be strict.

## Scope of the deduction

For a spanning edge set $A$, $q^{k(A)}\prod_{e\in A}qw_e=q^{|V|}q^{|A|-|V|+k(A)}\prod_{e\in A}w_e$. The exponent left after division is the cycle rank. Exactly forests survive. On a finite graph the empty forest keeps the limiting denominator positive. The starting inequalities must hold along that scaling. With activities scaled by q, the exponent after division by the vertex power is the cycle rank. The empty forest keeps the denominator positive. The two-sided limit has upper factor two minus the larger marginal. To obtain the smaller upper factor one must start from the correspondingly stronger bound along a sequence approaching zero.

## The limit after cancellation of a common factor
For each prescribed terminal partition the rescaled mass is a polynomial in $q$ whose constant coefficient counts exactly the forests of that partition. In a homogeneous inequality between products of two masses first cancel $q^{2|V|}$. Then take the limit for each monomial in the edge weights separately. Any additional scalar factor continuous at zero can be evaluated there. This transfers a coefficient comparison only when it holds arbitrarily close to zero in that same convention. To normalize, divide after taking the limit by the square of the sum of all constant masses, which is at least one.

## Application

With activity $qw_e$ the weight of $A$ is $q^{|V|+\nu(A)}\prod_{e\in A}w_e$, where $\nu(A)=|A|-|V|+k(A)$. Cancel $q^{|V|}$. The finite sum converges termwise to the forest sum with positive denominator because it includes the empty set. Each polynomial inequality in the resulting probabilities passes to the limit.

## Local derivation

The local example includes the full cactus argument. Run `python -B cactus_check.py` with assertions enabled.

[Entry-specific derivation](Derivation.md) / [Tree and cycle cases](cactus_check.py) / [Output](cactus_check.txt)

## A coefficient theorem for unrooted forests

Let the host have ordinary cycle rank at most six or at most sixteen ordinary edges. One may add arbitrary two-terminal networks on the tested pairs and replace any ordinary host edge by an arbitrary two-terminal network, with disjoint interiors as in the [local lemma](Rank-lemma.md). On the resulting graph write $Z_F$ for the forest sum, $p$ for the probability that the two endpoints of the first pair are in distinct components occupied in either order by the second pair, $c$ for the covariance of the tests, and $y$ for either marginal. Both
$$
           Z_F^2(c-yp),\qquad Z_F^2(2p-c-yp)
$$
have nonnegative coefficients in the individual forest weights.

Indeed take the graph after all substitutions and let $n$ be its number of vertices. Fix an exponent vector $\alpha$. Substituting $z_e=qw_e$ in a polynomial with nonnegative activity coefficients and multiplying by $q^{-2n}$ scales that coefficient by the positive factor $q^{|\alpha|-2n}$. The local lemma gives the two signs for every $0<q<1$ with upper expression $2p-(1-q)(c+yp)$. Each cleared term is a product of two event masses, possibly with a scalar factor involving $q$. For each copy the scaled mass divided by $q^n$ has only powers $q^{|A|-n+k(A)}$. These exponents are nonnegative and vanish exactly for forests. Thus every coefficient has a finite limit, obtained by retaining forests in both copies. This proves the two displayed signs, even when the added networks exceed both host budgets. It gives no unrestricted negative correlation statement for edge indicators.

[Local coefficient proof](Rank-lemma.md) / [Graph enumeration](rank-checks/README.md) / [Sources](Rank-sources.md)

## Three-terminal coefficients and composition

The two-network theorem also gives forest inequalities. On the glued graph substitute $y_e=q w_e$ for each ordinary edge. The mass of $F$ divided by $q^{|V|}$ becomes $q^{|F|-|V|+k(F)}\prod_{e\in F}w_e$. Its exponent of $q$ is zero precisely on forests. Divide each quadratic margin by $q^{2|V|}$ and let $q$ tend to zero from above. Every activity coefficient has a finite limit as all state sums are finite. The positive rescaling preserves its sign, so the forest bounds hold in this glued class, with $h=1$. A fixed extra power of $q$ used for the gluing normalization is removed before this rescaling.

[Theorem and proof](Coefficient-cone.md) / [PDF](Coefficient-cone.pdf) / [TeX](Coefficient-cone.tex) / [Programs and output](cone/README.md)

## Repeated changes at the three sites

Attaching an arbitrary two-terminal network to any pair of the three sites or moving a site along a new two-terminal network preserves the coefficient inequalities with the stated allocation. The sites after the operation specify the next step. One consequence covers the last three vertices of the third power of a path of any length and the associated gluing at two roots. No global size bound applies to the resulting networks.

[Theorem and proof](Extensions.md) / [PDF](Extensions.pdf) / [TeX](Extensions.tex) / [Arithmetic](extensions.py) / [Output](extensions.txt)

Run **python -B extensions.py** with Python 3.11 or later. The 3600 equalities use polynomial interpolation. The coefficient signs and induction are proved separately.

## Unions along a common triple

When two networks share all three sites and no other vertices, the coefficient inequalities with a movable deduction are preserved. A linear test for the deduction reduces the sign calculation to 21 pairs of rays. This permits any number of stars on the same hubs. After making two such networks, identify just their two roots to obtain the stated four margins for the roots and marks.

[Proof](Three-site-unions.md) / [Paper](Three-site-unions.pdf) / [TeX](Three-site-unions.tex) / [Finite starting classes and four margins](Coefficient-cone.md)

Use Python 3.11 or later with assertions enabled. Run **python -B unions.py** for the [direct expansion](unions.py) and compare the [table](unions.txt). Run **python -B interpolate.py** for the [interpolation and partition calculations](interpolate.py) and compare the [output](interpolate.txt). Both programs use only the standard library.

## A three-vertex cover with arbitrary marks

The three-site conclusion can be used before taking a forest limit. The proof below uses an explicit colour calculation for all mark positions on a three-vertex cover.

Here a cover is a set of at most three vertices meeting every edge. There is no bound on the number of vertices outside it. The transfer and its separate reconstruction address the four margins and the three-site allocation.

[Proof](Cover.md) / [Paper](Cover.pdf) / [TeX](Cover.tex) / [Transfer](hubs.py) / [Counts](hubs.txt) / [Partition inversion](lattice.py) / [Output](lattice.txt)

Run **python -B hubs.py** and **python -B lattice.py** in this directory with Python 3.11 or later and assertions enabled. Both calculations use only the standard library. Compare their coefficient digests and the two output files. The general question beyond this class is separate.

## Four covering vertices containing the queries

When a vertex cover of at most four vertices contains all query sites, the four activity coefficient inequalities and the three-site allocation hold for every cluster weight strictly between zero and one. Direct edges, arbitrarily many exterior stars on any of the four triples or on the full cover, and two-terminal replacements are included. For three covering vertices the companion result allows arbitrary query positions. The general problem remains separate.

[Proof](Marked.md) / [Paper](Marked.pdf) / [TeX](Marked.tex) / [Signs](marked.py) / [Output](marked.txt) / [Refinement sums](spectra.py) / [Output](spectra.txt)

Run **python -B marked.py** and **python -B spectra.py** in this directory with Python 3.11 or later and assertions enabled. The first calculation tests 8,709,120 polynomials on 1,134 product columns. The second compares every column with a product formula for its 225 cumulative sums and checks the single-edge maps and query weights. The paper explains the two distinct roles of these programs.

## One exterior query site

A vertex cover of size at most four may miss one distinct query site. At cluster weight $0<q<1$, all four coefficient inequalities still hold. For three sites the adjusted sum is at least $(2-q)z$ and the allocation constant improves to $4-q$. The stronger sum bound also holds with arbitrary site placements on a graph with a three-vertex cover. The example on $K_{2,3}$ shows first-order sharpness for the sum bound as $q$ tends to zero. The host graph must meet the cover hypotheses before any two-terminal replacements.

Read [Theorem 3 and its proof](Marked.md#a-single-marked-vertex-outside-the-cover) or the [paper](Marked.pdf) with its [source](Marked.tex). Run **python -B linear.py**, **python -B exterior.py** and **python -B scorecheck.py** with Python 3.11 or later in this directory. Leave assertions enabled. The calculation uses the local transfer modules and tests 115,240,320 signs for the exterior site. A separate implementation compares 345,600 score vectors.

[Linear tests](linear.py) / [Output](linear.txt) / [Exterior site](exterior.py) / [Output](exterior.txt) / [Score check](scorecheck.py) / [Output](scorecheck.txt)

## A coefficient upper bound for overlapping forest tests

Pass the stronger overlapping-query residual to the weighted forest law under the stated cover assumptions. The zero-cluster-weight limit is taken after the activity scaling.

[Derivation](Marginal.md) / [Combined manuscript](article.tex)
