# The covariance to crossing ratio

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-186](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-186)

In the specified star and three-terminal class with positive crossing probability and interior marginals, the proposed lower endpoint is the larger marginal. It is attained for unequal marginals only. The upper endpoint one is excluded.

We use the determinant method of [Purbhoo](https://arxiv.org/abs/2612.21051) and [Kortchemski's project](https://hexagonmath.org/2612.02026v1), including the matrix stability approach and the adjacent-edge comparison. Their contributions should be distinguished from the deductions below. No priority for the underlying method is claimed.

## Branch assumptions

Remove the probes when present and work on the support of strictly positive weights. Keep direct terminal edges separate. Each component outside the terminals forms a branch together with its incident terminal edges. Any branch meeting all four terminals must be a single center with the four incident arms, after adding parallel weights on each arm. All common-cycle statements concern positive support.

## Terminal identities for unrooted forests

Take all acyclic edge sets of a finite undirected multigraph with mass $\prod_{e\in F}w_e$, $w_e\ge0$. Empty forests and isolated vertices count. For terminals numbered zero through three write $Z$ for total mass, $P,R$ for the respective masses of $0\sim1$ and $2\sim3$, and $J$ for their intersection mass. Let $Y$ be the combined mass of the two exact crossing partitions $\{02,13\}$ and $\{03,12\}$, where each pair denotes one block. Put $\Gamma=ZJ-PR$. Adding two marked edges of activities $s,t$ on the respective pairs gives

$$
Z' = Z+s(Z-P)+t(Z-R)+st(Z-P-R+J-Y).
$$

Indeed each pair must initially be disconnected and precisely the two crossing partitions would then close a cycle. Consequently the Rayleigh difference is $ZY-\Gamma$ and the inclusion covariance is $-st(ZY-\Gamma)/(Z')^2$. Negative correlation asks for $\Gamma\le ZY$. The lower bounds $\Gamma\ge PY,RY$ concern a different direction. Write $\succeq0$ for coefficientwise nonnegativity.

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

Delete the four distinct marked terminals and form one branch for each remaining component together with its edges to the terminals. Treat direct terminal edges separately. Assume each branch touching all four terminals is a star with one interior center. Parallel arms may be combined by adding their weights since at most one can be chosen. Other branches touch at most three terminals. For a forest on a branch keep the partition induced on its contacts, with unused contacts recorded as singletons. Gluing to another forest creates a cycle exactly if the bipartite graph of their components with one edge per identified contact has a cycle, including a parallel pair. Indeed both cycle ranks are the number of contacts minus the total number of original components plus the final number of components. Thus one may substitute a common positive multiple of the whole partition vector. Branches meeting at most one terminal contribute only such a scalar.

## The four-terminal star calculation
For three contacts normalize by the completely separated mass. Call the three single-pair values $x_i$ in order $01,02,12$ and write $x_{ij}$ for the normalized value on the pair $ij$ (including $x_{01}=x_1$), and let $d$ be the connected value minus $\sum_{i<j}x_i x_j$. The order-two response inequality gives $d\ge0$. [Schubr's three-terminal bound](https://doi.org/10.5281/zenodo.25313022) gives $d^2+d\sum_{i<j}x_i x_j\le x_1x_2x_3$. One way to check the latter implication is to weight each partition by $\prod_B(1+\sum_{i\in B}z_i)$. The diagonal forest stability argument makes the Rayleigh difference in the first two marks nonnegative for every real third mark. To expand this quadratic put $s=x_1+x_2+x_3$, $c=d+\sum_{i<j}x_i x_j$ and $n=1+s+c$. The coefficients of $1,z_i,z_i z_j,z_0z_1z_2$ in the normalized marked polynomial are respectively $n,n,1+s-x_{ij},1$, where $x_{ij}$ denotes the single-pair parameter for that pair. Thus the Rayleigh difference at third mark $z$ is
$$
 (n+(1+s-x_2)z)(n+(1+s-x_3)z)-n(1+z)(1+s-x_1+z).
$$
Its quadratic discriminant is four times the normalized total mass times $d^2+d\sum_{i<j}x_i x_j-x_1x_2x_3$. Nonnegativity on the real line forces this discriminant to be nonpositive even if the quadratic degenerates. If $d>0$ scale the three $x_i$ down together to $y_i$ giving equality by continuity. Use a star with arms $y_1 y_2/d,y_1 y_3/d,y_2 y_3/d$ and add direct weights $x_i-y_i$. The star's separated mass is $y_1y_2y_3/d^2$ by equality, so direct enumeration gives the stated singles and defect. Direct edges increase only their own single-pair parameters and preserve the defect. At $d=0$ use just the triangle. For two contacts use the ratio of joined to separated mass. These replacements preserve all terminal partition masses up to a common positive multiplier.

For four contacts multiply partition vectors by combining block trees and discarding cyclic unions. This operation depends only on the resulting partition and the edge count. Use $b_{ij}$ for a single pair, $t_{\hat i}$ for the triple omitting $i$, $p_\pi$ for two pairs and $c_*$ for full connection. For one star put $D_s=1+\sum h_i$, $x^s_{ij}=h_i h_j/D_s$, $\delta_s=\prod_i h_i/D_s^2$, $g_i^s=\prod_{j\ne i}h_j/D_s^2$ and $\gamma_s=1/D_s$. Its normalized vector is

$$
 \prod_{i<j}(1+x^s_{ij}b_{ij})
 \left(1+\sum_i(g_i^s+\delta_s)t_{\hat i}
             -\delta_s\sum_\pi p_\pi+(2\gamma_s-1)\delta_s c_*\right).
$$

For degree two this follows by subtracting the three tree products on each triple and the product on each pair partition. At degree three the first factor gives $\delta_s(D_s-1)^2/D_s$ by the weighted tree sum. Each direct edge meets two omitted-vertex terms and two double-pair terms, cancelling the opposite $\delta_s$ terms. The remaining mixed contribution is $3\delta_s(D_s-1)/D_s$. Adding the last correction gives $D_s\delta_s$, as required. Corrections on different stars have product zero by degree.

Indeed inserting a direct edge parallel to a probe simply adds its activity to the corresponding formal variable, since a parallel pair forms a cycle. For $Z+A\lambda+B\mu+u\lambda\mu$ the Rayleigh difference is $AB-uZ$, independent of both variables. The effective direct weights on $01,23$ translate the probe variables, preserving the Rayleigh difference. Drop them for this calculation. Write the remaining cross weights as a matrix $x=\sum_s x^s$ with row labels $0,1$ and column labels $2,3$, locally indexed by zero and one. A direct cross edge is a single-cell branch with $\delta_s=0,\gamma_s=1$. Let $\alpha_s=(h_2+h_3)/D_s$, $\beta_s=(h_0+h_1)/D_s$ for stars and take both zero for direct branches. For $H(p,q)=pq/(p+q)$ with $H(0,0)=0$ set $e_i^s=\alpha_s H(x^s_{i0},x^s_{i1})$ and $f_j^s=\beta_s H(x^s_{0j},x^s_{1j})$. Sum over branches to obtain $e_i,f_j$, and put $E=\sum e_i,F=\sum f_j$. Let $r_i,c_j$ be the row and column sums, $v_s,v$ the branch and overall totals, $\bar i=1-i$, $Q=x_{00}x_{11}+x_{01}x_{10}$ and $W=\sum x_{ij}x_{\bar i\bar j}^2$.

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

Split the first factor in $W$ by branch and then by $\alpha_s,\beta_s,\gamma_s$. For a row $(p,q)$ and the opposite entries $(X,Y)$ use $pX^2+qY^2-H(p,q)(X+Y)^2=(pX-qY)^2/(p+q)$. Do the same by columns. For the remaining part use $x^s_{ij}x^s_{\bar i\bar j}=\delta_s$ to complete the squares $\sum x^s_{ij}(x_{\bar i\bar j}-x^s_{\bar i\bar j})^2$. This leaves $D_3\ge-\sum_s\gamma_s v_s\delta_s$. The identity used in the last part is
$$
 \sum_{ij}x^s_{ij}(x_{\bar i\bar j}-x^s_{\bar i\bar j})^2
 =\sum_{ij}x^s_{ij}x_{\bar i\bar j}^2-2v\delta_s+v_s\delta_s.
$$
It follows by expanding and substituting the opposite-cell product. Zero rows are omitted.

For one star the row correction is $e_i^s=h_i h_2 h_3/D_s^2$ and likewise the column correction is $h_0h_1h_{2+j}/D_s^2$. Hence the two negative row and column sums within one branch are $-2\alpha_s\delta_s$ and $-2\beta_s\delta_s$, while $Q=2\delta_s$ on that branch alone. The product of its correction sums is $\alpha_s\beta_s\delta_s$. Using $\alpha_s+\beta_s+\gamma_s=1$ gives precisely this latter amount after cancellation. In $D_2$ the within-branch contribution is $\alpha_s\beta_s\delta_s=\gamma_s v_s\delta_s$, cancelling this loss. For distinct branches the cross term is bilinear in $(x,e,f)$ of each branch. Decompose each triple with weights $\alpha_s,\beta_s,\gamma_s$ into row inputs carrying their $H$, column inputs carrying their $H$, and individual cells with zero corrections. Two inputs on the same row give zero. Opposite rows $(p,q),(l,m)$ give

$$
 pm+ql-H(p,q)(l+m)-H(l,m)(p+q)
      =\frac{(pm-ql)^2}{(p+q)(l+m)} .
$$

Columns follow by transposition. For a row and column let $p,l$ be the entries at their intersection and $q,m$ the others. Their contribution is $(q-H(p,q))(m-H(l,m))\ge0$. A single cell is a row with a zero entry. This proves the inequality.

The normalized crossing mass is $Q-2\sum_s\delta_s$. It is positive exactly when two distinct branches occupy opposite cells. Their single-cell contribution is strictly positive since $\gamma_s>0$. If there is no crossing and one branch has four positive entries, all other cross matrices vanish and its rank-one identities give equality in all the squares. Otherwise no opposite cells are occupied and all terms vanish. Finally two disjoint crossing paths together with the marked edges form a cycle, and removing the marks from a common cycle gives such paths. This proves strictness for positive probe activities.

## A direct coefficient test

For a square-free monomial on edge set $S$ the coefficient of a product of two mass polynomials is the sum over $T\subseteq S$ of the first event indicator on $T$ times the second on $S\setminus T$, setting cyclic sets to zero. For a general monomial place doubled edges in both colors first. This proves the finite test by multiplication. The procedure enumerates all colorings, including mixed terms omitted by tests on one deterministic partition. No arbitrary-size conclusion follows without a structural reduction.

## Reduction to the finite cover calculation
First contract doubled edges in both colors and delete absent edges. A doubled cycle or a required loop contributes zero. Parallel weights enter through their sum, so substitution back preserves coefficient signs. The image of the cover remains a cover. If a tested pair is already identified both differences vanish. If the two pairs become the same, the crossing mass is the mass of failure of that test and both differences vanish. For a shared endpoint use three terminals with single-pair masses $X_1,X_2,X_3$ in order $01,02,12$, separated and connected masses $D,C$, and $N=DC-\sum_{i<j} X_iX_j$. Then $P=X_1+C$, $R=X_2+C$, $Y=X_3$. Substitution gives $N+X_2X_3$ and $N+X_1X_3$.

Unmarked exterior vertices of degree at most one contribute common factors. Replace a degree-two unmarked vertex with weights $x,y$ by one edge of weight $xy/(1+x+y)$ and factor out $1+x+y$ in every partition mass. In a quadratic test the factors become $(xy)^i(1+x+y)^{2-i}$ for $i=0,1,2$. An isolated mark makes the comparison trivial. Move a leaf mark with incident weight $w$ to its neighbor. For a leaf in the first pair the enlarged quantities are $w(1+w)\Gamma,wY,wP,(1+w)R$. Thus the differences become $w\Gamma+w^2(\Gamma-PY)$ and $w(1+w)(\Gamma-RY)$. In the three-point test moving terminal zero gives $N'=w((1+w)N+X_1 X_2)$ when labels remain distinct, and zero if the neighbor is another mark. These formulas follow by conditioning on the leaf edge.

For a square-free support assign every edge one color. With connection indicators $U,V$ and crossing indicators $Y$, twice the first difference is the sum over acyclic assignments of

$$
 (U_r-U_b)(V_r-V_b)-U_rY_b-U_bY_r .
$$

For the second interchange $U,V$. A connected color makes this expression nonnegative. The three-terminal defect likewise requires at least four components in total for a negative term. Hence only edge counts at most $2(k+m)-4$ need testing with $k$ cover vertices and $m$ outside vertices. Direct edges cost one and each exterior vertex of degree $s$ costs $s-2$ against budget $2k-4$. Only marked vertices may have cost zero. Indeed if $e$ is the size of the support, a two-forest coloring on $k+m$ vertices has exactly $2(k+m)-e$ components in the two colors combined. A negative term requires that each color be disconnected. Consequently $e-2m\le2k-4$ even before the costs are distributed. This also bounds the number of unmarked exterior vertices, each of which now costs at least one.

For each base list choose direct pairs without repetition and a multiset of neighborhoods of size at least three. Start with two discrete partitions of the cover. For each neighborhood choose every red subset and its blue complement. Reject if a color repeats a block among its selected neighbors, otherwise merge the selected blocks. Direct edges merge two blocks in one color only. Add counts for identical ordered partition pairs. Since no forgotten vertex has any unprocessed incident edge, precisely these data determine future cycles. Mark masks are either distinct singleton cover positions or separate exterior vertices, even for equal nonsingleton masks. Keep the identity of each marked vertex through the mergers. Test all mark representatives modulo cover permutations and the allowed pair symmetries, retaining all base lists so relative placements are preserved.

For the first difference, expanding twice the coefficient of $\Gamma$ and interchanging the two colors gives the product of the two indicator differences. Likewise twice the coefficient of $PY$ is the sum of the two mixed terms. When red is connected the product is $(1-U_b)(1-V_b)$ and $Y_b$ can be one only if both factors equal one. Hence such a coloring cannot give a negative term. For the defect $N$, a negative term would require a single-pair event in both colors, so again neither can be connected. This explains why the same cost bound is valid for the shared-endpoint reduction. The reduction is an induction on support size with the three-terminal defect handled first. It retains individual marked exterior vertices even when their neighborhoods agree.

## Applying the coefficient test to the reduced network

The replacements preserve the full four-terminal vector up to a common positive multiplier, so all probabilities and the normalized correlation ratio are unchanged. The resulting graph has only direct edges and stars centered outside the four terminals. Thus the four terminals are a vertex cover of size four. The calculation below at $k=4$ gives $\Gamma\ge PY$ and $\Gamma\ge RY$ on this reduced graph with nonnegative weights. Define $p=P/Z$, $r=R/Z$, $y=Y/Z>0$ and $c=\Gamma/Z^2$. Dividing by $ZY$ yields $c/y\ge\max(p,r)$. The strict crossing case in the star calculation gives $ZY-\Gamma>0$ and therefore $c/y<1$.

## Realizing every interior ratio and the unequal endpoint
For $\max(p,r)<t<1$ take the path $0,2,1,3$ with successive edge probabilities $p/t,t,r/t$. Each probability $z$ is realized by activity $z/(1-z)$. The events use opposite outer edges and share the middle one. Thus $y=(p/t)(r/t)(1-t)$ and $c=ty$. If $p>r$, use $2,0,1,3$ with probabilities $\sqrt{r/p},p,\sqrt{r/p}$. The first event uses only the middle edge and the second uses all three, giving ratio $p$. Exchange the pairs for $p<r$.

For equal marginals in the reduced star model choose two disjoint positive paths realizing a crossing and a shortest positive path between them. Such a connector exists because $p>0$. Retaining just this tree, let $t$ denote the probability of its whole connector and $a,b$ the two probabilities of the remaining disjoint required segments. Then $p'=at$, $r'=bt$, $c'=abt(1-t)$ and $y'=ab(1-t)$. At least one of $a,b$ is below one because at least one outer segment has an edge. Thus at least one lower comparison is strict. By coefficient nonnegativity in the reduced cover model, restoring positive weights preserves this strictness. Equality of the two original marginals then forces both to be strict. The upper endpoint is excluded by the common-cycle criterion.

For the connector construction a shortest path between the two disjoint crossing paths meets each only at its endpoint. Their union is a tree. Its two tested paths share exactly the connector, while the two remaining edge sets occupy disjoint segments on the crossing paths, and each such segment is traversed by just one of the tested pairs. The crossing requires every edge of both outer paths and the absence of at least one connector edge. Thus the claimed formulas follow by independence on a tree. Positive restoration preserves strictness since the strictly positive difference already has at least one monomial positive on this tree and all coefficients are nonnegative. This argument is made after substitution, so no coefficientwise assertion for the original three-contact branch is needed.

## Exhaustive calculation for 4 covering vertices

Save the C# block as `CoverCounts.cs` and run the command block in the same directory in a fresh PowerShell 7 session. Checked integer arithmetic makes an overflow an error. The program stops on a failed sign or counting test.

~~~powershell
Add-Type -Path ./CoverCounts.cs -CompilerOptions '/optimize','/checked'
[CoverCounts]::Run(4)
~~~

~~~csharp
using System;
using System.Collections.Generic;
using System.Diagnostics;
public static class CoverCounts {
  struct Term {
    public int cell, count;
    public Term(int a,int b){cell=a;count=b;}
  }
  class Base {
    public Term[] vec;
    public int[] parts;
    public Base(Term[] v,int[] x){vec=v;parts=x;}
  }
  static int k,lim,n,d;
  static int[] pc,low,rank;
  static int[][] block,join;
  static List<int[]> perm;
  static List<Base>[] bases;
  static List<int>[] cells;
  static int[][] states;
  static int[] msk=new int[4],red=new int[4],blue=new int[4];
  static int[] left,right,cap,capB;
  static int arity,active;
  static long[] all,orbits,checks,pos,otherPos,otherNeg;
  static long[] sums,otherSum,capPos,capSum,capNeg;
  static long maxabs;
  static int otherEx;
  static long[] inner;
  static void Ensure(bool test){if(!test) throw new Exception("test failed");}
  // Partitions are restricted growth strings, ordered by first occurrence.
  static void Parts(int i,int b,int[] a,List<int[]> L){
    if(i==k){L.Add((int[])a.Clone());return;}
    for(int j=0;j<=b;j++){a[i]=j;Parts(i+1,Math.Max(b,j+1),a,L);}
  }
  static void Permutations(int i,int seen,int[] x){
    if(i<k){
      for(int j=0;j<k;j++) if((seen&(1<<j))==0){
        x[i]=1<<j;Permutations(i+1,seen|x[i],x);
      }
    }else{
      int[] p=new int[lim];
      for(int s=1;s<lim;s++)p[s]=p[s&(s-1)]|x[low[s]];
      perm.Add(p);
    }
  }
  static int Encode(int[] a) {
    int t=0;
    for(int i=0;i<a.Length;i++) t=t*8+a[i];
    return t;
  }
  static void Prepare(){
    lim=1<<k;d=2*k-4;
    pc=new int[lim];low=new int[lim];
    for(int i=1;i<lim;i++){
      pc[i]=pc[i>>1]+(i&1);low[i]=(i&1)==1?0:1+low[i>>1];
    }
    perm=new List<int[]>();Permutations(0,0,new int[k]);
    var L=new List<int[]>();Parts(0,0,new int[k],L);n=L.Count;
    block=L.ToArray();rank=new int[n];join=new int[n][];
    var ids=new Dictionary<int,int>();
    for(int i=0;i<n;i++){
      ids[Encode(block[i])]=i;
      rank[i]=k-1;
      foreach(int t in block[i])rank[i]=Math.Min(rank[i],k-1-t);
    }
    Ensure(rank[n-1]==0);
    for(int i=0;i<n;i++){
      join[i]=new int[lim];
      for(int a=0;a<lim;a++){
        if(pc[a]<=1){join[i][a]=i;continue;}
        int seen=0;
        for(int j=0;j<k;j++)if((a&(1<<j))!=0)seen|=1<<block[i][j];
        if(pc[seen]<pc[a]){join[i][a]=-1;continue;}
        int[] g=new int[k+1],v=new int[k];int b=0;
        for(int j=0;j<k;j++){
          int u=block[i][j];if((seen&(1<<u))!=0)u=k;
          if(g[u]==0)g[u]=++b;
          v[j]=g[u]-1;
        }
        join[i][a]=ids[Encode(v)];
        Ensure(rank[join[i][a]]==rank[i]+pc[a]-1);
      }
    }
    left=new int[n*n];right=new int[n*n];cap=new int[n*n];capB=new int[n*n];
    states=new int[d+1][];bases=new List<Base>[d+1];cells=new List<int>[d+1];
    for(int i=0;i<=d;i++){
      bases[i]=new List<Base>();cells[i]=new List<int>();states[i]=new int[n*n];
    }
    states[0][n*n-1]=1;
    AddBase(0,0,1,new int[d]);
    int[] freq=new int[n*n];int terms=0;
    for(int r=0;r<=d;r++){
      foreach(var b in bases[r])foreach(var t in b.vec){
        freq[t.cell]|=1<<r;terms++;
      }
    }
    for(int a=0;a<=d;a++){
      for(int i=0;i<n*n;i++)if((freq[i]&((1<<(d-a+1))-1))!=0)cells[a].Add(i);
      Console.WriteLine("budget {0} bases {1} cells for marks {2}",a,bases[a].Count,cells[a].Count);
    }
    Console.WriteLine("partitions {0} sparse terms {1}",n,terms);
  }
  // Direct cover edges appear at most once. Unmarked centers have
  // degree >=3 and may repeat. Keep ordered (red,blue) states in the DP.
  static void AddBase(int depth,int cost,int first,int[] arr){
    int[] v=states[depth];var outv=new List<Term>();
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
      int f=v[i*n+j];Ensure(f==v[j*n+i]);
      if(f!=0)outv.Add(new Term(i*n+j,i==j?f:2*f));
    }
    int[] a=new int[depth];Array.Copy(arr,a,depth);
    bases[cost].Add(new Base(outv.ToArray(),a));
    if(cost==d)return;
    int[] u=states[depth+1];
    for(int s=first;s<lim;s++){
      int z=pc[s],h=z==2?1:z-2;
      if(z<2 || cost+h>d)continue;
      Array.Clear(u,0,u.Length);
      for(int b=s;;b=(b-1)&s){
        if(z>2 || b==s || b==0){
          for(int i=0;i<n;i++){
            int ii=join[i][b];if(ii<0)continue;
            for(int j=0;j<n;j++){
              int t=v[i*n+j];if(t==0)continue;
              int jj=join[j][s^b];
              if(jj>=0)u[ii*n+jj]+=t;
            }
          }
        }
        if(b==0)break;
      }
      arr[depth]=s;
      AddBase(depth+1,cost+h,z==2?s+1:s,arr);
    }
  }
  static int Color(int p,int i,int j,int [] m,int [] t){
    if(pc[m[i]]==1)t[i]=low[m[i]];
    if(pc[m[j]]==1)t[j]=low[m[j]];
    return t[i]>=0 && t[j]>=0 && block[p][t[i]]==block[p][t[j]]?1:0;
  }
  static int Flag(int p,int[] t){
    int s=Color(p,0,1,msk,t);
    if(arity==3)return s+2*Color(p,0,2,msk,t)+4*Color(p,1,2,msk,t);
    s+=2*Color(p,2,3,msk,t);
    if(s==0 && ((Color(p,0,2,msk,t)&Color(p,1,3,msk,t))!=0 ||
                  (Color(p,0,3,msk,t)&Color(p,1,2,msk,t))!=0))return 8;
    for(int a=0;a<2;a++)for(int b=2;b<4;b++)
      if(Color(p,a,b,msk,t)!=0)return s+4;
    return s;
  }
  // Sum the two oriented coefficient tests together. Thus each
  // result is twice the requested coefficient.
  static int lsum,rsum,csum,dsum;
  static void Extend(int z,int i,int j){
    if(z==arity){
      int a=Flag(i,red),b=Flag(j,blue);
      lsum+=((a&1)-(b&1))*(((a>>1)&1)-((b>>1)&1));
      if(arity==3){
        if((a==4 && b==0)||(a==0 && b==4))csum++;
        if((a==7 && b==0)||(a==0 && b==7))rsum++;
        if(a>0 && a<7 && b>0 && b<7 && a!=b)rsum--;
      }else{
        if(a==8) {csum+=b&1;dsum+=(b>>1)&1;}
        if(b==8) {csum+=a&1;dsum+=(a>>1)&1;}
        if((a==1 && b==2)||(a==2 && b==1))rsum++;
        if((a==0 && b==3)||(a==3 && b==0))rsum--;
      }
      return;
    }
    int a0=msk[z];
    if(pc[a0]==1){Extend(z+1,i,j);return;}
    for(int b0=a0;;b0=(b0-1)&a0){
      int i0=join[i][b0],c0=a0^b0,j0=join[j][c0];
      if(i0>=0 && j0>=0){
        red[z]=b0==0?-1:low[b0];
        blue[z]=c0==0?-1:low[c0];
        Extend(z+1,i0,j0);
      }
      if(b0==0)break;
    }
  }
  static int Two(int a,int b){return Math.Min(a,b)*lim+Math.Max(a,b);}
  static int Key(int a,int b,int c,int e){
    if(arity==3)return a*lim*lim+Two(b,c);
    int x=Two(a,b),y=Two(c,e);
    return Math.Min(x,y)*lim*lim+Math.Max(x,y);
  }
  static void Test(){
    foreach(int idx in cells[active]){
      lsum=rsum=csum=dsum=0;Extend(0,idx/n,idx%n);
      left[idx]=lsum;right[idx]=rsum;cap[idx]=arity==3?csum-rsum:lsum-csum;capB[idx]=lsum-dsum;
    }
    for(int r=0;r<=d-active;r++)foreach(var b in bases[r]){
      long l=0,h=0,c=0,c2=0;
      foreach(Term t in b.vec){
        l+=(long)t.count*left[t.cell];
        h+=(long)t.count*right[t.cell];
        c+=(long)t.count*cap[t.cell];if(arity==4)c2+=(long)t.count*capB[t.cell];
      }
      if(l<0 || ((l|h|c|c2)&1L)!=0)throw new Exception("sign or parity "+l+","+h);
      int j=r+active;
      checks[j]++;if(l>0)pos[j]++;
      if(h>0)otherPos[j]++;
      if(arity==4)c=Math.Min(c,c2);
      Ensure(h>=0 && (c>=0 || (k==5 && arity==3)));
      if(c<0){if(capNeg[j]++==0)Console.WriteLine("cap "+(c/2)+" marking "+String.Join(",",msk)+" base "+String.Join(",",b.parts));}
      if(arity==4 && pc[msk[0]]+pc[msk[1]]+pc[msk[2]]+pc[msk[3]]==4){
        long fact=k==5?15:3;
        inner[0]+=fact;inner[1]+=fact*(l/2);inner[2]+=fact*(c/2);inner[3]+=fact*(h/2);
      }
      if(c>0)capPos[j]++;capSum[j]+=c/2;
      if(h<0){
        otherNeg[j]++;
        if(otherEx++==0)
          Console.WriteLine("First auxiliary negative {0} marks {1} base {2}",
            h/2,String.Join(",",msk),String.Join(",",b.parts));
      }
      sums[j]+=l/2;otherSum[j]+=h/2;
      maxabs=Math.Max(maxabs,Math.Max(Math.Abs(l),Math.Abs(h))/2);
    }
  }
  static void Marks(int i,int cost){
    if(i<arity){
      for(int x=1;x<lim;x++){
        int c=cost+Math.Max(pc[x]-2,0);if(c>d)continue;
        if(pc[x]==1){
          bool repeat=false;
          for(int j=0;j<i;j++)if(msk[j]==x)repeat=true;
          if(repeat)continue;
        }
        msk[i]=x;Marks(i+1,c);
      }
      return;
    }
    int a=msk[0],b=msk[1],u=msk[2],v=msk[3];
    int key=Key(a,b,u,v);
    if(arity==3?b>u:a>b || u>v || Two(a,b)>Two(u,v))return;
    all[cost]++;
    foreach(int[] p in perm)if(Key(p[a],p[b],p[u],p[v])<key)return;
    active=cost;orbits[cost]++;
    Test();
  }
  public static void Run(int cover){
    Ensure(cover>=4 && cover<=5);k=cover;inner=new long[4];Prepare();
    for(arity=3;arity<=4;arity++){
      all=new long[d+1];orbits=new long[d+1];checks=new long[d+1];
      pos=new long[d+1];capNeg=new long[d+1];capPos=new long[d+1];capSum=new long[d+1];sums=new long[d+1];otherPos=new long[d+1];
      otherNeg=new long[d+1];otherSum=new long[d+1];maxabs=0;otherEx=0;
      Array.Clear(msk,0,4);
      Marks(0,0);
      Console.WriteLine("query size {0}, max abs {1}",arity,maxabs);
      Console.WriteLine("cost marks orbits checks positive sum auxPositive auxNegative auxSum capPos capSum capNegative");
      for(int j=0;j<=d;j++){
        long count=0;for(int t=0;t<=j;t++)count+=orbits[t]*bases[j-t].Count;
        Ensure(count==checks[j]);
        Console.WriteLine(String.Join(" ",new long[]{j,all[j],orbits[j],checks[j],pos[j],sums[j],otherPos[j],otherNeg[j],otherSum[j],capPos[j],capSum[j],capNeg[j]}));
      }
    }
    Console.WriteLine("core totals "+String.Join(" ",inner));
    Console.WriteLine("PASS connectivity coefficients on cover "+k);
  }
}
~~~

[Source notes and prior work](references.md)

## Counting conventions

All component bounds include isolated vertices in each color. If two marks coalesce in the three-mark problem, separation is impossible and at most one pair-only mass is nonzero, giving zero defect. An assignment with a negative principal score requires both forests to be disconnected. Thus for cover size $k$ and $m$ additional vertices its total edge multiplicity is at most $2(k+m)-4$. Distinct exterior vertices may have equal neighborhoods, while a repeated singleton representing the same cover vertex is excluded. A placement tally weighted by orbit sizes must be distinguished from the number of executed representatives.
