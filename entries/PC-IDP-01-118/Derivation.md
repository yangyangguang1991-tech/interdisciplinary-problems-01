# The sum of four occupation products over common clusters

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-118](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-118)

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

## Summation under critical free boundary conditions

Take four boxes $B_i$ of cardinalities between $cR^3$ and $CR^3$, with union diameter at most $CR$. Define $W=\sum_D\prod_i|B_i\cap D|$ over free $q=2$ clusters $D$. For each quadruple of labeled sites let $P$ be the probability all labels are connected. Edwards-Sokal coloring gives the four-spin moment as the probability of the union of the three events that both prescribed pairs are connected. Every pairwise intersection and the triple intersection have probability $P$. By inclusion-exclusion and positive association that moment is at least $\sum_{ij|kl}G_{ij}G_{kl}-2P$. Thus $P\ge J$. The reverse upper estimate $P\le\sum_{ij|kl}G_{ij}G_{kl}$ follows by parity and the switching bound. These identities include coincident sites.

The critical four-point comparison gives $P\gtrsim A_R^2$ uniformly over the quadruples, by the upper diameter bound. Summing the lower estimate gives $\mathbb E W\gtrsim R^{12}A_R^2$. For each pairing sum one endpoint in each pair first, costing at most $U_{\lceil CR\rceil}$ each, then sum the other two over at most $C^2R^6$ choices. Therefore $\mathbb E W\asymp R^6 U_R^2$. This is a summed occupation statistic. It does not identify the probability of at least one such cluster.

[Sources and related work](references.md)
