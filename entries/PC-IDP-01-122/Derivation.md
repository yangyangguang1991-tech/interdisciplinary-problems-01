# Four-point comparison through the half-mass radius

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-122](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-122)

## The profile input

Use the nearest-neighbor ferromagnetic Ising model on the cubic lattice at zero field. Write $G_\beta(x)$ for the free infinite two-point function, $X_s=\sum_{|x|\le s}G_\beta(x)$ with maximum norm, $U_s=X_s(\beta_c)$ and $A_s=U_s/s^3$ for integers $s\ge1$. Use the external critical inputs in [Goel, Section 3](https://hexagonmath.org/pdf/2612.07009v1#page=12), based on the construction of Huang. Assume
$$
 G_{\beta_c}(x)\asymp A_{|x|}\quad(x\ne0),\qquad
 (v/u)^{p_-}\lesssim A_u/A_v\lesssim(v/u)^{p_+},\quad
 1\le u\le v,\qquad 1<p_-<p_+<3/2 .
$$
Dividing the two estimates for $A$ into $(v/u)^3$ yields
$$
 (v/u)^{3-p_+}\lesssim U_v/U_u\lesssim(v/u)^{3-p_-}.
$$
In particular $A_v\gtrsim v^{-p_+}$, $U_v\gtrsim v^{3-p_+}$ and $U_v\lesssim v^{3-p_-}$. We use the preprint estimates as stated.

## A fixed multiple of the instability radius

For small positive $\beta_c-\beta$ use [Goel, Proposition 3.3](https://hexagonmath.org/pdf/2612.07009v1#page=15) and [Theorem 7.1](https://hexagonmath.org/pdf/2612.07009v1#page=28). Fix an admissible tolerance $\delta$ less than half the lower comparison constant for the critical profile. If $N$ is the first radius at which $G_{\beta_c}(x)-G_\beta(x)>\delta A_{|x|}$ for some $0<|x|\le N$, the additional external inputs are $N\to\infty$ and
$$
 \chi=\sum_x G_\beta(x)\asymp U_N,\quad \xi_{\rm exp}\asymp N,\quad \xi_2\asymp N.
$$
Here $\xi_{\rm exp}^{-1}=-\lim_j j^{-1}\log G_\beta(je_1)$ and $\xi_2^2=\sum_x\|x\|_2^2G_\beta(x)/(6\chi)$. Logarithmic scale equivalence alone would not suffice.

Stability gives $U_s/2\le X_s\le U_s$ for $s<N$, using temperature monotonicity. For $s\ge N$ use $X_{N-1}\gtrsim U_N$ and $X_s\le\chi$. Thus $X_s\asymp U_{\min(s,N)}$. For the first radius $r$ with $X_r\ge\chi/2$ take $\lambda>0$ so small that $U_{\lfloor\lambda N\rfloor}\lesssim \lambda^{3-p_+}U_N<\chi/2$, with the comparison constant absorbed in the choice. Conversely $\chi-X_{\lfloor KN\rfloor}\le6\chi\xi_2^2/(KN)^2<\chi/2$ for large fixed $K$. This proves $r\asymp N$.

To obtain pointwise comparison beyond first failure set $u_j=G_\beta(je_1)$. Axial reflection positivity gives $u_{j-1}u_{j+1}\ge u_j^2$ from the reflected Gram matrix of spins at $0,e_1$ about the plane at $(j+1)/2$. On site planes condition on the plane. On bond planes expand each crossing weight as $\cosh\beta(1+\sigma_x\sigma_{x'}\tanh\beta)$ to obtain a nonnegative sum of squares. Take limits from symmetric free boxes. For $m=\lfloor N/4\rfloor$, stability gives $u_{2m}/u_m\ge c_0>0$. The ratios increase, so for $j\ge 2m$, $u_{j+1}/u_j\ge c_0^{1/m}$ by the geometric mean. Therefore $u_{3j}\gtrsim_K A_N$ for $N\le j\le K N$. Using the Messager-Miracle-Sole comparison $u_{3j}\le G_\beta(x)\le u_j$ on $|x|=j$ and the original stability range, we obtain
$$
 G_\beta(x)\asymp_K A_{|x|}\qquad(1\le |x|\le K r)
$$
for any fixed $K$. This makes no assertion of small relative error on the enlarged interval.

## Current inputs and conventions

On a finite zero-field ferromagnetic Ising graph, write $G_{ab}$ for the two-spin expectation, $U_4$ for the four-spin expectation minus the three paired products, and $J=-U_4/2$. For a current with sources $a,d$ and an independent sourceless current let $C$ be the union component of $a$. Use the product law multiplied by $G_{ad}$, denoted by $\mathcal P_{ad}$, with expectation $\mathcal E_{ad}$. Take zero measure if the prefactor vanishes. For observation sites $z,w$ put $g=G_{zw}$, $M_{ad}=\mathcal P_{ad}(z,w\in C)$ and $D=g-G_{C^c}(z,w)$, taking the deleted correlation to be zero if an observation site is removed.

We use the random-current inputs of [Huang, Sections 3 and 4](https://hexagonmath.org/pdf/2612.01421v1). In the notation here these are

$$
\begin{aligned}
 \mathcal P_{ad}(z\in C)&=G_{az}G_{dz},\\
 M_{ad}&=g(G_{az}G_{dw}+G_{aw}G_{dz})-\mathcal E_{ad}D^2,\\
 \left(\sum_z b_z\prod_{i=1}^4 G_{a_i z}\right)^2
 &\le\kappa J(a_1,a_2,a_3,a_4)\sum_{z,w}b_zb_w
 \sum_{ij|kl}M_{a_i a_j}M_{a_k a_l}.
\end{aligned}
$$

Here $\kappa=(1+1/\sqrt3)/3$, $b_z\ge0$ and the last sum is over the three pair partitions. The last comparison uses the common-hit estimate before any upper estimate on the $M$ factors. We also use the switching bound $0\le J\le\min G_{a_i a_j}G_{a_k a_l}$. For repeated source labels attach a distinct leaf of coupling $K>0$ to each source. Each attached leaf contributes $\tanh K$ to its correlation row and the four-spin cumulant acquires $(\tanh K)^4$, by conditioning on the original spins. An odd source leaf forces its edge present and toggles parity at its parent. The restricted source set is the symmetric difference of the parent singletons. Two occurrences at the same parent cancel as sources, while its union component remains rooted there. A sourceless leaf forces even multiplicity. Thus each weighted $M$ acquires $(\tanh K)^2$, with the original law on the original edges. These powers cancel.

## Localizing the four-point estimate

Let four sites have maximum distance $R$ and minimum triple diameter $s$, replacing either zero by one. Require $G_\beta(x)\asymp_K A_{|x|}$ through $6R$, excluding zero. Choose a minimizing triple $b,c,d$ and call the remaining site $a$. Translate $b$ to zero. Give equal probability to the $s^3$ sites $z$ with first coordinate from $3s$ through $4s-1$ in the direction away from the first coordinate of $a$ and remaining coordinates from zero to $s-1$. Either sign works for a zero coordinate. Distances to $b,c,d$ lie between $2s$ and $5s$. Distance to $a$ is between $\max(3s,R-5s)$ and $5R$. The left side in the common-hit comparison is therefore at least $c_K A_R^2 A_s^6$.

Dropping the squared loss bounds each double-hit mass by $G_{zw}$ times the two crossed products. Each pairing product is thus at most $C_K G_{zw}^2 A_R A_s^3$. Substitute before free exhaustion so that only correlations have to converge. At fixed $z$, averaging the square over the observation cube costs at most
$$
 C_K s^{-3}(1+\sum_{j=1}^s j^2 A_j^2)
 \lesssim_K s^{-3}(1+s^{2p_+}A_s^2\sum_{j=1}^s j^{2-2p_+})
 \lesssim_K A_s^2
$$
by $2p_+<3$ and $A_s\gtrsim s^{-p_+}$. Division proves $J\gtrsim_K A_R A_s$.

If $R\ge4s$, pair two sites of the minimizing triple at its diameter and the third with $a$. The latter distance is at least $R-s$, and the former may vanish only for $s=1$. This product is $O_K(A_s A_R)$. If $R<4s$ and $s>1$, edges shorter than $s/3$ are disjoint since two incident ones would yield a smaller triple. Avoid them in a perfect matching. Both distances are comparable to $s$ and $R$. For bounded $R$ when $s=1$ use $G\le1$. Thus
$$
 J\asymp_K\min_{ij|kl}G_{a_i a_j}G_{a_k a_l}\asymp_K A_sA_R.
$$
For the critical conclusion and the triple scale see [Wang, Theorem B(ii)](https://hexagonmath.org/pdf/2612.02303v2).

## A box consequence

At positive inverse temperature every shell has positive mass. Thus $X_n\le\chi/2$ implies $n\le r$. If $R\le K n$, the comparison extends to $6R$ by the fixed-multiple argument, and both $A_s,A_R$ dominate $c_K A_n$. As $A_n\ge X_n/n^3$ we get $J\gtrsim_K (X_n/n^3)^2$. This covers the subcritical approach and, without the half-mass restriction, criticality. The improvement uses the full thermal inputs stated above.

[Sources and related work](references.md)

## Uniformity on compact subcritical intervals

For the remaining temperatures $0\le\beta\le\beta_0<\beta_c$, suppose $X_n\le\chi/2$ with $n\ge1$. As $X_n\ge1$, we have $\chi\ge2$. Hence $\beta\ge\beta_1>0$ uniformly. Indeed, conditioning at the origin bounds every off-origin correlation by $\tanh(6\beta)$, and monotonicity bounds the correlations by the summable profile at $\beta_0$. Dominated convergence gives $\chi\to1$ as $\beta\to0$. Also
$$
 1\le \chi-X_n\le\sum_{|x|>n}G_{\beta_0}(x),
$$
so $n\le n_0$ for a fixed finite $n_0$. If the diameter is at most $Kn$ in maximum norm, a lattice path between two sites uses at most $3Kn_0$ edges. The correlation along that path is at least $u=(\tanh\beta_1)^{3Kn_0}$ by deletion monotonicity and the chain formula. In the common-hit inequality of the local derivation take $b$ concentrated at $a_1$. The left side is at least $u^8$. Each double-hit mass is at most one since it is a restricted source mass bounded by its two-point function. Hence $J\ge u^8/(3\kappa)$, also for repeated labels by the leaf limit. Finally $X_n/n^3\le27$. This supplies a uniform positive multiple of $(X_n/n^3)^2$ throughout the compact interval. The near-critical comparison uses the separate profile hypotheses.
