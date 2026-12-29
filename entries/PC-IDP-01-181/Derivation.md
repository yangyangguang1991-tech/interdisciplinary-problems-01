# Star branches and three-terminal pieces

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-181](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-181)

The proposed negative correlation holds for disjoint marked edges when each external component is a star or meets at most three terminals.

We use the determinant method of [Purbhoo](https://arxiv.org/abs/2612.21051) and [Kortchemski's project](https://hexagonmath.org/2612.02026v1), including the matrix stability approach and the adjacent-edge comparison. Their contributions should be distinguished from the deductions below. No priority for the underlying method is claimed.

## Branch assumptions

Remove the probes when present and work on the support of strictly positive weights. Keep direct terminal edges separate. Each component outside the terminals forms a branch together with its incident terminal edges. Any branch meeting all four terminals must be a single center with the four incident arms, after adding parallel weights on each arm. All common-cycle statements concern positive support.

## Attribution

The three-terminal inequality and its strictness criterion are prior results in [Kortchemski's forest correlation project](https://hexagonmath.org/pdf/2612.02026v1#page=2), Theorem 1.3.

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

## From the difference to correlation

In the original polynomial the common positive branch factor multiplies the Rayleigh difference by its square. Its sign is unchanged. With positive probes the covariance is $-\lambda\mu(AB-uZ)/(Z+A\lambda+B\mu+u\lambda\mu)^2$, so it is strictly negative precisely in the common-cycle case. A zero activity gives covariance zero. The four-terminal restriction is used for each component separately after deleting the terminals.

[Source notes and prior work](references.md)
