# Unequal smearing functions in a four-current estimate

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-112](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-112)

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

## Optimizing all three terms at once

Let $f_i\ge0$ be four functions. Write $h_i(z)=\sum_a f_i(a)G_{az}$ and $M_{ij}=\sum_{a,d} f_i(a)f_j(d)M_{ad}$. Taking the square root, summing with product weights and applying Cauchy-Schwarz gives
$$
 \left(\sum_z b_z\prod_i h_i(z)\right)^2\le
 \kappa J(f_1,f_2,f_3,f_4)
 \sum_{z,w} b_z b_w \sum_{ij|kl}M_{ij}M_{kl}
$$
by multilinearity of $J$. Set $H_{ij}=h_i(z)h_j(w)+h_i(w)h_j(z)$. For $0<g<1$ put $t=(1-g)/(1+g)$ and express $h_i(z),h_i(w)$ as $a_i(1+y_i),a_i(1-y_i)$ respectively. If a sum of the two values is zero both masses vanish for that label. The single-hit formula gives $gG_{az}\le G_{aw}$ and the reverse comparison. Hence $|y_i|\le t$. The union loss in the two-visit identity gives
$$
 (1-g^2)M_{ij}\le gH_{ij}-g^2[h_i(z)h_j(z)+h_i(w)h_j(w)],
$$
so $M_{ij}\le 2a_i a_j g(1-y_i y_j/t)/(1+g)$ while $H_{ij}=2a_i a_j(1-y_i y_j)$. For nonzero rows the ratio of the two pairing sums is bounded above by $g^2/(1+g)^2$ times
$$
 \frac{3-\sum_{i<j}y_i y_j/t+3\prod_i y_i/t^2}
 {3-\sum_{i<j}y_i y_j+3\prod_i y_i}.
$$
The denominator is a sum of three strictly positive products. Holding three coordinates fixed gives a ratio of affine functions with derivative of constant sign. Successively choosing endpoints suffices. Equal signs give $(1-t)^2/(1-t^2)^2$, three of one sign give $(1-t^2)/(1-t^4)$ and balanced signs give $(3+2t+3t^2)/(3+2t^2+3t^4)$. Only the last is at least one. At $g=0$ the double mass vanishes. At $g=1$ both values of each row agree and $M_{ij}\le H_{ij}/2$, giving the limiting squared factor $1/4$. In fact every feasible row is attained on the same graph. For $p=h_i(z)$ and $r=h_i(w)$ place weights $(p-gr)/(1-g^2)$ and $(r-gp)/(1-g^2)$ at $z$ and $w$ for $0<g<1$. Both are nonnegative. The two-site correlation matrix takes these weights to $(p,r)$. Every nonzero source summand now visits at least one observation, so there is no remaining loss off the union. All six pair bounds are equalities simultaneously. Two indicators at each of the two sites realize a balanced corner. The [equality proof](Two-sites.md) treats all extremizing functions and four distinct point sources. This optimization is at a fixed observation pair.

[Sources and related work](references.md)

The [finite proof](Common-visits.md) gives the switching and sign arguments with repeated source labels. The [optimal envelope](Two-sites.md) distinguishes pointwise equality from integrated sharpness.
