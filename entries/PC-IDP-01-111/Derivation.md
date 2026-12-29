# A finite observation inequality and its integrated constant

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-111](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-111)

## Current inputs and conventions

Take nonnegative, finitely supported test functions $f,b$. On a finite zero-field ferromagnetic Ising graph, write $G_{ab}$ for the two-spin expectation, $U_4$ for the four-spin expectation minus the three paired products, and $J=-U_4/2$. For a current with sources $a,d$ and an independent sourceless current let $C$ be the union component of $a$. Use the product law multiplied by $G_{ad}$, denoted by $\mathcal P_{ad}$, with expectation $\mathcal E_{ad}$. Take zero measure if the prefactor vanishes. For observation sites $z,w$ put $g=G_{zw}$, $M_{ad}=\mathcal P_{ad}(z,w\in C)$ and $D=g-G_{C^c}(z,w)$, taking the deleted correlation to be zero if an observation site is removed.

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

For the integrated statement take increasing cubes and a translation-invariant free lattice limit in the finite-susceptibility regime. Translation invariance identifies the row sums with their values at the origin. On a general nonhomogeneous graph finite susceptibility at one point does not supply a uniform row bound.

## Retaining the union loss

When $z$ or $w$ belongs to $C$, $D=g$. Nonnegativity of the square elsewhere and inclusion and exclusion give

$$
 (1-g^2)M_{ad}\le g(G_{az}G_{dw}+G_{aw}G_{dz})
              -g^2(G_{az}G_{dz}+G_{aw}G_{dw}).
$$

For $f\ge0$ let $h_z=\sum_a f(a)G_{az}$ and $M_f=\sum_{a,d}f(a)f(d)M_{ad}$. Sum the last display. The right side is $2g(1-g)h_z h_w-g^2(h_z-h_w)^2$. For $0\le g<1$ we can divide to get $M_f\le 2g h_zh_w/(1+g)$. For $g=1$ the single-hit bound gives $M_f\le\min(h_z^2,h_w^2)\le h_z h_w$.

Take square roots of the common-hit inequality, sum over the four labels with weights $\prod_i f(a_i)$, then use Cauchy-Schwarz on that sum. Each of the three pairings contributes the same $M_f^2$ because labels in different pairs are summed independently. With $U_4(f)$ the cumulant of $\sum f(a)\sigma_a$, this gives

$$
 \left(\sum_z b_z h_z^4\right)^2
 \le 6\kappa[-U_4(f)]\sum_{z,w} b_z b_w h_z^2 h_w^2
               \frac{G_{zw}^2}{(1+G_{zw})^2}.
$$

## Integrated form

For the translation-invariant free infinite-volume state on $\mathbb Z^d$ with $\chi=\sum_x G_{0x}<\infty$, first take the exhaustion limit with $f,b$ supported in a fixed cube $V$ and equal to its indicator. With $D_4^+=-\sum_{a,b,c}U_4(0,a,b,c)$ the right side is at most $6\kappa |V|^2D_4^+\chi^4 B_*$ where $B_*=\sum_x(G_{0x}/(1+G_{0x}))^2$. This uses $J\ge0$ and a row bound twice. If $D_4^+=\infty$ there is nothing to prove. On the fraction of $V$ at distance at least $m$ from its boundary, $h_z$ dominates the susceptibility truncated at $m$. For fixed $m$ that fraction tends to one as $V$ increases. Letting $m$ tend to infinity gives a left side divided by $|V|^2$ tending to $\chi^8$. Thus $D_4^+\ge(3-\sqrt3)\chi^4/(4B_*)$. The [common-visit proof](Common-visits.md) supplies the finite inputs. Keeping a singleton component disjoint from both observations yields the [strict correction](Midpoint.md) at uniform positive nearest-neighbour coupling.

[Sources and related work](references.md)

The [finite proof](Common-visits.md) gives the switching and sign arguments with repeated source labels. The [optimal envelope](Two-sites.md) distinguishes pointwise equality from integrated sharpness.
