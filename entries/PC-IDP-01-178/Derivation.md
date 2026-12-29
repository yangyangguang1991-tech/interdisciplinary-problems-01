# No universal four-terminal stability map

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-178](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-178)

Nine terminal partitions in the proposed obstruction force a common parameter to be at least one and at most $-1/3$ in the framework of Purbhoo's first version.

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

The nine tests use only the separated partition, the six possible single-pair identifications, and the last two partitions $01|23$ and $0123$. For the first of these last two, $S_\pi-I$ is a direct sum of two exchange matrices with determinants $-1$. For the second its eigenvalues are $3,-1,-1,-1$. The inequalities are therefore $s\ge1$ and $-3s\ge1$. The absolute incompatibility depends on using a single map for all these inputs. It says nothing against choosing distinct maps for different graphs.

[Source notes and prior work](references.md)

## Real outputs and Hermitian pencils

Require real-coefficient outputs for real stable inputs in the jet argument. For complex columns the pencil $Y=\sum_j z_j b_j b_j^*$ has Hermitian imaginary part $(Y-Y^*)/(2i)=\sum_j(\operatorname{Im}z_j)b_jb_j^*$, which is positive semidefinite in the upper half-plane. Add $i\varepsilon I$ for strict positivity and pass to the limit before specializing real diagonal parameters. Pairing conjugate off-diagonal terms yields real coefficients in the comparison. Comparison factors used uniformly over partitions must be positive and independent of the partition.
