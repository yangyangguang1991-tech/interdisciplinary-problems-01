# An obstruction from abstract partition masses

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-171](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-171)

A vector of terminal partition masses can meet the initial local tests and still obstruct a stronger conclusion.

We use the determinant method of [Purbhoo](https://arxiv.org/abs/2612.21051) and [Kortchemski's project](https://hexagonmath.org/2612.02026v1), including the matrix stability approach and the adjacent-edge comparison. Their contributions should be distinguished from the deductions below. No priority for the underlying method is claimed.

## Terminal identities for unrooted forests

Take all acyclic edge sets of a finite undirected multigraph with mass $\prod_{e\in F}w_e$, $w_e\ge0$. Empty forests and isolated vertices count. For terminals numbered zero through three write $Z$ for total mass, $P,R$ for the respective masses of $0\sim1$ and $2\sim3$, and $J$ for their intersection mass. Let $Y$ be the combined mass of the two exact crossing partitions $\{02,13\}$ and $\{03,12\}$, where each pair denotes one block. Put $\Gamma=ZJ-PR$. Adding two marked edges of activities $s,t$ on the respective pairs gives

$$
Z' = Z+s(Z-P)+t(Z-R)+st(Z-P-R+J-Y).
$$

Indeed each pair must initially be disconnected and precisely the two crossing partitions would then close a cycle. Consequently the Rayleigh difference is $ZY-\Gamma$ and the inclusion covariance is $-st(ZY-\Gamma)/(Z')^2$. Negative correlation asks for $\Gamma\le ZY$. The lower bounds $\Gamma\ge PY,RY$ concern a different direction. Write $\succeq0$ for coefficientwise nonnegativity.

Normalize the separated mass $D$ to one. For two probes $01,23$ write $n+A\lambda+B\mu+u\lambda\mu$ for the total after insertion. Here $A,B$ sum all partition masses with the respective endpoints distinct, and $u$ sums the completely separated and single-cross-pair masses. The test considered is nonnegativity of the masses, the tree lower bounds after contracting either probe, and the diagonal perturbation test on either probe's endpoints. To specify that last test, let $R$ be the sum over partitions of their mass times $\det(I+U_\pi^{\mathsf T}XU_\pi)$, with $U_\pi$ the block-indicator matrix. Denote by $h,k$ the rank-one directions from $e_0-e_1,e_2-e_3$ and set $X=\operatorname{diag}(x,y,0,0)$. The test is $\Delta=R_h R_k-RR_{hk}\ge0$ for all real $x,y$, and likewise for the exchanged pairs.

## An explicit feasible vector with excess
Use separation mass one, single-pair masses $3/8$ for $01,23$ and $1/4$ for the other four pairs, mass $5/16$ for each triple, zero for the three double pairs and $109/200$ for full connection. The total is $909/200$. The probe polynomial has $u=2$, $A=B=3$, giving $nu/(AB)=101/100$. The two contracted three-terminal slacks vanish since $2(1+3/8)+(1/2)^2=3$. For the separate diagonal perturbation write $W=-2-x-y$. Substitution gives the scaled difference $(16W^2-56W+103)/300+(x-y)^2/6$. The quadratic discriminant is $3136-6592<0$. Thus these local tests allow a positive excess.

For transparency the compressed directions in each determinant give
$$
\begin{aligned}
 R&=(909/200)(1+x+y)+3xy,\\
 R_h&=3(2+x+y),\\
 R_k&=6+(39/8)(x+y)+3xy,\\
 R_{hk}&=7+3(x+y).
\end{aligned}
$$
Indeed a partition contributes its weight times the Gram determinant of the selected compressed vectors for each square-free coefficient, by Cauchy--Binet. Multiplying out yields the displayed quadratic for $2\Delta/9$. Its leading coefficient is strictly positive. The exchange of the two pairs preserves every assigned mass. Nevertheless $nu-AB=9/100>0$, so these tests alone cannot force $nu\le AB$. This is an obstruction to the implication from that particular relaxation. No existence of a graph with these masses is assumed.

[Source notes and prior work](references.md)
