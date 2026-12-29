# Sharp two-site bounds for Ising current visits

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Volume I](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01)

[Paper](Two-sites.pdf) / [TeX](Two-sites.tex) / [Current identities](Common-visits.md) / [Exact tests](sharp.py) / [Output](sharp.txt)

## Statement

Let $G_{uv}$ denote the spin correlation of a finite zero-field Ising model with finite nonnegative couplings $K_e$. Fix sites $z,w$ with $0<g=G_{zw}<1$. A current has weight $\prod_e K_e^{n_e}/n_e!$ for nonnegative integer counts $n_e$. Its boundary consists of the vertices of odd incident count. Write $Z$ for the total current weight with empty boundary.

For source labels $a,d$ sum over a current with boundary $\{a\}\triangle\{d\}$ and an independent current with empty boundary, with product weights divided by $Z^2$. Denote this measure by $\mathcal P_{ad}$ and integration by $\mathcal E_{ad}$. Its mass is $G_{ad}$. In the union of their supports let $C$ be the component of $a$. Define $M_{ad}=\mathcal P_{ad}(z,w\in C)$. When $a=d$ the boundary cancels and the root is still $a$.

For any finite collection of nonnegative functions $f_i$ write
$$
 p_i=\sum_a f_i(a)G_{az},\qquad r_i=\sum_a f_i(a)G_{aw},\qquad
 M_{ij}=\sum_{a,d} f_i(a)f_j(d)M_{ad},\qquad H_{ij}=p_i r_j+r_i p_j.
$$
Here $M_{ij}$ uses function indices and $M_{ad}$ uses vertices.

**Theorem 1.** The feasible rows $(p_i,r_i)$ are exactly the nonnegative pairs satisfying $g p_i\le r_i$ and $g r_i\le p_i$. With these rows fixed on the given graph, the entrywise maximum of the entire matrix is
$$
 M_{ij}^{*}=\frac{gH_{ij}-g^2(p_i p_j+r_i r_j)}{1-g^2}.                \tag{1}
$$
One choice of the functions, all supported on $\{z,w\}$, attains every entry at once.

**Theorem 2.** For four nonzero rows, let the sums run over the three pair partitions. Put $t=(1-g)/(1+g)$. The best constant at this observation pair is
$$
 \max_{f_1,f_2,f_3,f_4}
 \frac{\sum_{ij|kl}M_{ij}M_{kl}}{\sum_{ij|kl}H_{ij}H_{kl}}
 =
 \frac{g^2}{(1+g)^2}\frac{3+2t+3t^2}{3+2t^2+3t^4}.                  \tag{2}
$$
Equality holds exactly when two rows obey $r_i=g p_i$ and the other two obey $p_i=g r_i$. This classification holds for the functions themselves, including functions with support outside the two observations.

## Switching and the exact loss

We spell out the inputs from [Huang, Sections 3 and 4](https://hexagonmath.org/pdf/2612.01421v1#page=8). The spin expansion keeps precisely the terms with prescribed boundary, so the total weight divided by $Z$ is the corresponding spin moment. At fixed total current, label each edge copy and count assignments to the two currents. A proposed boundary for the first current is feasible exactly when it meets every component in even cardinality. Indeed one can join pairs by paths inside each component. Toggling the assignment along those paths gives a bijection between feasible splits. Multinomial expansion makes their weights equal at this fixed labelled total.

It follows that $\mathcal P_{ad}(z\in C)=G_{az}G_{dz}$ by changing the two boundaries to the pairs $a,z$ and $d,z$. In particular $gG_{az}\le G_{aw}$, and exchanging $z,w$ gives the other row constraint.

For four distinct sites write $F=\langle\sigma_a\sigma_d\sigma_z\sigma_w\rangle$. For a total whose odd vertices are the four sites, either all meet or exactly one pairing is feasible. The four-source and vacuum split is always feasible. Consequently the mass in any prescribed pairing on the event that all four meet is
$$
 J=\tfrac12(G_{ad}g+G_{az}G_{dw}+G_{aw}G_{dz}-F).
$$
Let $g'$ be the correlation of $z,w$ in the induced complement of $C$, with $g'=0$ if either site is removed. Conditional on $C$ and both currents inside it, crossing counts vanish and exterior currents are vacuum. Replacing one exterior vacuum sum by a current with boundary $z,w$ multiplies its mass by $g'$. The resulting sum is precisely the separated part of $G_{ad}g$, giving $\mathcal E_{ad}(g-g')=J$.

Switching the boundary $z,w$ between the two currents shows that the mass of $z,w$ connected in the union is $gF$. The part outside $C$ is $\mathcal E_{ad}[(g')^2]$. Indeed switching in the two exterior vacuum currents gives connection probability $(g')^2$. Expanding the square and substituting for $J$ now gives
$$
 M_{ad}=g(G_{az}G_{dw}+G_{aw}G_{dz})-\mathcal E_{ad}[(g-g')^2].
$$
For any coincidences involving the sources, attach a new leaf for each of the two sources and keep the observations on the old graph. A leaf edge of coupling $K>0$ is odd in its source current and even in the other. Summing its weights gives a factor $\tanh K$ relative to vacuum. Restricting to the old graph cancels repeated boundary labels, and the deleted correlation is unchanged. Each term has the same product of the two factors. This proves the identity with repeated sources too.

On the event that at least one observation is in $C$, the square equals $g^2$. Its mass is $G_{az}G_{dz}+G_{aw}G_{dw}-M_{ad}$. Sum against the nonnegative weights. If $L_{ij}$ denotes the integral of the square on the complementary event, summed against the same weights, the resulting identity is
$$
 (1-g^2)(M^*_{ij}-M_{ij})=L_{ij}\ge0.                             \tag{3}
$$

## Simultaneous attainment

Given feasible rows, take
$$
 f_i=\frac{p_i-g r_i}{1-g^2}\,\mathbf1_{\{z\}}+
      \frac{r_i-g p_i}{1-g^2}\,\mathbf1_{\{w\}} .
$$
The functions are nonnegative and reproduce the prescribed rows since the two diagonal correlations are one. Every summand with nonzero weight now starts at an observation. Thus the event defining $L_{ij}$ is empty for every pair, proving Theorem 1. For one function the formula also yields
$$
 M_{ii}^{*}=\frac{2g}{1+g}p_i r_i-\frac{g^2}{1-g^2}(p_i-r_i)^2.
$$
Consequently even after restricting to equal functions the coefficient $2g/(1+g)$ in the product bound cannot be decreased. Equal masses at the two observations suffice for equality.

## Equality for four functions

Write $(p_i,r_i)=a_i(1+y_i,1-y_i)$ with $a_i>0$ and $|y_i|\le t$. Then $H_{ij}=2a_i a_j(1-y_i y_j)$ and $M^*_{ij}=2a_i a_j g(1-y_i y_j/t)/(1+g)$. Removing the common factors gives the ratio
$$
 \frac{3-t^{-1}\sum_{i<j}y_i y_j+3t^{-2}\prod_i y_i}
      {3-\sum_{i<j}y_i y_j+3\prod_i y_i}.
$$
Both polynomials are affine separately in each coordinate. The denominator is positive since it is a sum of products of strictly positive factors. Interpolate both numerator and denominator on the sixteen corners of the box. The ratio is a convex combination of corner ratios with weights proportional to the interpolation weights times the corner denominators. Equal signs give $1/(1+t)^2$, a single minority sign gives $1/(1+t^2)$, and balanced signs give the fraction in (2). The first two are strictly below one and the third strictly above one for $0<t<1$. If any coordinate is interior, the support of the interpolation contains adjacent corners. They cannot both be balanced. Thus exactly the balanced corners maximize the relaxed ratio, and Theorem 1 realizes them.

It remains to show that every function realizing a balanced row pattern gives equality. For a row with $r_i=g p_i$, each supported site $a$ satisfies $G_{aw}=gG_{az}$, since all individual slack terms are nonnegative. Ignore sites disconnected from both observations in the positive-coupling graph. They contribute zero to the rows and to every visit mass. The single-visit formula identifies the equality with $\mathcal P_{aw}(z\notin C)=0$. This is equivalent to every positive-coupling path from $a$ to $w$ passing through $z$. In fact a path avoiding $z$ gives positive mass by assigning count one along that simple path and zero elsewhere, including in the other current. The converse follows from connectivity of a source pair. A length-zero path is allowed. The other row endpoint gives the interchanged statement.

If $a\ne z$ satisfies the first separation property and $C$ misses both observations, $C$ lies entirely in a component separated from $w$ by removing $z$. Such a component interacts with the rest only through $z$. Summing its spins with $\sigma_z$ fixed gives a constant independent of that sign, by simultaneous sign reversal. The same holds after deleting $C$. Therefore $g'=g$. If $a=z$ there is no missed observation event. The argument with $w$ in place of $z$ covers the other endpoint. This proves $L_{ij}=0$ for all pairs and completes the equality classification.

## Scope and examples

Every $0<g<1$ occurs on a two-vertex graph by taking $\tanh K=g$. Four distinct point sources are possible by attaching two disjoint positive-coupling leaves at each end and taking the four leaf indicators. The classification gives equality without rescaling. At $g=0$ the two-visit mass vanishes. At $z=w$ the single-visit identity gives $M_{ij}=H_{ij}/2$. The latter gives the limiting factor $1/4$.

These optima are pointwise in the observation pair. The optimizing functions may depend on that pair. No sharpness is inferred after summing over all observation pairs or applying a separate cumulant inequality. For the corresponding finite four-colour estimate see Yang-Guang Yang, [the common-visit argument](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-111/Common-visits.md), included with this paper. The current switching inputs and the two-visit correction are due to Huang. No claim of priority is made.

Run **python -B sharp.py** in the entry directory with Python 3.11 or later and assertions enabled. The finite computation tests the endpoint weights, the exact loss, the three corner types and the separation criterion. The four examples give 90 source pairs, 2193 ordered quadruples with nonzero rows, 714 maximizing quadruples and 1024 tests of the endpoint construction. Results are in **sharp.txt**.
