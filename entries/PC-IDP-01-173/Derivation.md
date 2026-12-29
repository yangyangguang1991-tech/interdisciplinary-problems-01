# A spanning-tree bound for terminal connection

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-173](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-173)

Write $D$ for total weight separating all $m$ terminals, $W_{ij}$ for only the pair $ij$ joined and $C$ for all joined. The proposed bound is $CD^{m-2}\ge\sum_\tau\prod_{ij\in\tau}W_{ij}$ over terminal trees.

We use the determinant method of [Purbhoo](https://arxiv.org/abs/2612.21051) and [Kortchemski's project](https://hexagonmath.org/2612.02026v1), including the matrix stability approach and the adjacent-edge comparison. Their contributions should be distinguished from the deductions below. No priority for the underlying method is claimed.

## Attribution

The three-terminal inequality and its strictness criterion are prior results in [Kortchemski's forest correlation project](https://hexagonmath.org/pdf/2612.02026v1#page=2), Theorem 1.3.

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

## Extracting the spanning-tree sum

Take $m\ge2$ and the basis wedge omitting terminal $a$. In the order $m-1$ comparison, $m-|\pi|=m-1$ leaves only the connected partition. The squared coefficient of its wedge in this direction is one. Indeed the reduced incidence matrix of any terminal tree has determinant $\pm1$ by successively expanding at a leaf other than $a$. Hence the left-hand minor is $C/D$. On the right write $L$ as the sum of rank-one pair differences with coefficients $W_{ij}/D$. By Cauchy--Binet an $(m-1)$-edge selection contributes zero when it has a cycle, and otherwise is a tree and contributes $\prod W_{ij}/D^{m-1}$. Multiplication by $D^{m-1}>0$ gives the proposed inequality. For two terminals there is a single tree term and both sides equal $W_{12}$.

[Source notes and prior work](references.md)
