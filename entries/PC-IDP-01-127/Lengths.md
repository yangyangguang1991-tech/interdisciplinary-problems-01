# Comparing correlation lengths by prediction from a plane

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-127](README.md) / [Paper](Lengths.pdf) / [TeX](Lengths.tex) / [Sources](references.md)

## The statement

Consider the isotropic nearest-neighbor ferromagnetic Ising model on $\mathbb Z^d$ for fixed $d\ge2$, with zero field, unit coupling, inverse temperature $0<\beta<\beta_c$ and the free infinite-volume state. Write $G(x)=\langle\sigma_0\sigma_x\rangle$, $\chi=\sum_xG(x)$, and
$$
 H_j=\sum_{y\in\mathbb Z^{d-1}}G(je_1+(0,y)),\qquad D=\chi/H_0.
$$
Let $\mu(x)=G(x)/\chi$ and let $r_a$ be the least nonnegative integer $n$ for which $\mu(\|x\|_\infty\le n)\ge a$, with $0<a<1$. As $\beta$ tends to $\beta_c$ from below,
$$
 r_a\asymp_a D\asymp \xi_{\rm exp}\asymp\xi_2.
$$
The two lengths are defined by
$$
 \xi_{\rm exp}^{-1}=-\lim_{j\to\infty}j^{-1}\log G(je_1),\qquad
 \xi_2^2=\frac{\sum_x\|x\|_2^2G(x)}{2d\chi}.
$$
In fact $\mu(\|x\|_\infty>n)\le C_d\exp(-c n/D)$ throughout the subcritical interval. Every fixed positive moment of $\|x\|_\infty$ under $\mu$ has order $D$ after taking the corresponding root near criticality. Constants need not be uniform in $a$ or the order of the moment.

The method uses the observed-plane argument of [Guochen Wang, Section 5.2, Lemma 5.1 and equation (5.5)](https://hexagonmath.org/pdf/2612.02303v2#page=17). Here the test on each of two layers is a normalized average over a transverse cube. This permits a direct passage to zero transverse frequency. For related three-dimensional lengths and a finer comparison to the scale of departure from criticality see [Dave Goel, Theorem 7.1](https://hexagonmath.org/pdf/2612.07009v1#page=28). Neither the critical profile nor that scale of departure is used below. No priority claim is made.

## A finite-graph inequality

All covariances in this section are in zero field on a finite graph with finite nonnegative couplings. Here $J_{uv}$ is the coefficient of $\sigma_u\sigma_v$ in the exponent of the Gibbs weight, equal to $\beta$ on each retained unit bond in the lattice application. For a real linear spin statistic $T$ and an observed vertex set $P$, define the least squared prediction error
$$
 E=\min_h\left\langle\left(T-\sum_{x\in P}h_x\sigma_x\right)^2\right\rangle.
$$
The covariance matrix of the observations is positive definite by full support. The optimizer is smooth in each coupling, and its residual $W$ satisfies $\langle W\sigma_u\rangle=0$ for $u\in P$. For a bond $uv$ incident to $P$ at $u$, differentiating in its coupling gives
$$
 \partial_{J_{uv}}E
 =\operatorname{Cov}(W^2,\sigma_u\sigma_v)
 =\left.\frac{d^2}{dt^2}\operatorname{Cov}_{tW}(\sigma_u,\sigma_v)\right|_{t=0}\le0.
$$
The derivative of the optimizer contributes zero by orthogonality. In the second equality keep $W$ fixed and tilt by $\exp(tW)$. Spin-flip symmetry removes the means at zero, and the remaining product term is $-2\langle W\sigma_u\rangle\langle W\sigma_v\rangle=0$. The sign follows from [Ding, Song and Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243v3#page=2), which applies even when the tilting coefficients have different signs.

Use a free box containing the support of
$$
 T=\sum_y f(y)(\sigma_{(-s,y)}+\sigma_{(s,y)}),\qquad s\ge1.
$$
Here $f$ is finitely supported and nonnegative. Observe the entire layer $P$ of first coordinate zero in the box. Remove the bonds between layers $-1$ and $0$. The two summands are independent in the cut graph. Their variances there are at most their respective variances after restoration by the Griffiths inequalities, using $f\ge0$. In the cut graph the zero predictor pays the sum of these two cut variances. Restoring the bonds can only decrease $E$. Subtracting $E$ from the restored variance shows that the squared norm of the optimal projection dominates twice the restored cross covariance.

## Passing to the infinite plane

For $j\in\mathbb Z$ let $A_j$ denote convolution on $\ell^2(\mathbb Z^{d-1})$ with $G(j,\cdot)$. The Ising sharpness theorem gives finite susceptibility below criticality, hence $\|A_j\|\le H_j<\infty$. See [Duminil-Copin and Tassion, Theorem 2.1 and the characterization of the critical point in its proof](https://arxiv.org/pdf/1502.03050v3#page=9). In their convention the positive-field limit dominates free two-point functions by the Griffiths inequalities. At criticality every finite $S$ containing zero satisfies
$$
 \tanh(\beta_c)\sum_{u\in S,\,v\notin S,\,u\sim v}
 \langle\sigma_0\sigma_u\rangle_{S,\beta_c,0}\ge1.
$$
Otherwise the same strict reverse inequality would hold slightly above criticality by continuity in the finite set, contradicting that characterization. Apply this to successive cubes. Each inner boundary carries free infinite-volume mass at least $1/(2d\tanh\beta_c)$ by monotonicity. These boundaries are disjoint. Finally each fixed free correlation at criticality is the supremum over free boxes of continuous increasing functions of $\beta$, hence is the limit from below. It follows that $\chi\to\infty$ as $\beta\uparrow\beta_c$.

The plane covariance in any finite box has a uniform lower bound $cI$. Indeed, condition on the odd sublattice. Even spins are then independent with conditional variance at least $1/\cosh^2(2d\beta_c)$. Conditioning in the other direction gives a bound for the odd coefficients too. Averaging the two lower bounds gives $c=1/(2\cosh^2(2d\beta_c))$. Extend the plane covariance by the identity on missing coordinates. These operators converge strongly to $A_0$. Along a free exhaustion of the lattice each fixed column converges in $\ell^2$ by domination by its infinite-volume column, and the operator norms are bounded by $\chi$ from the row and column sums. The limit satisfies the same positive lower bound. Strong convergence of inverses follows from
$$
 B^{-1}-A_0^{-1}=B^{-1}(A_0-B)A_0^{-1}
$$
for an extended finite covariance $B$. For fixed $f$, domination also gives $\ell^2$ convergence of the cross covariance with $T$ to $2A_s f$. To spell out the projection step, let $g$ be the finite column of covariances of the observations with $T$, extended by zero. The normal equations are $Bh=g$, so the squared norm of the projection is $\langle g,B^{-1}g\rangle$. Its limit is $4\langle A_s f,A_0^{-1}A_s f\rangle$. The two original layer sums have limiting cross covariance $\langle f,A_{2s}f\rangle$. Cancelling the common factor of two gives
$$
 \langle f,A_{2s}f\rangle\le2\langle A_sf,A_0^{-1}A_sf\rangle.
$$

Take $f$ to be the indicator of $[-M,M]^{d-1}\cap\mathbb Z^{d-1}$ divided by the square root of its cardinality. For each fixed translation $y$, the norm of $f(\cdot-y)-f$ tends to zero by the boundary-to-volume ratio. Thus $\|A_j f-H_j f\|_2\to0$ by summability. Bounded invertibility gives $\|A_0^{-1} f-H_0^{-1} f\|_2\to0$. Consequently
$$
 H_{2s}\le 2H_s^2/H_0. \tag{1}
$$
The order of limits matters. The free-box limit is taken for each fixed transverse test, and only then does the test grow.

## Decay and quantiles

Reflection in a coordinate plane through sites or halfway between sites gives $H_s^2\le H_{s-1}H_{s+1}$ for $s\ge1$. Indeed for the normalized layer tests at $0,1$, use the reflected Gram matrix about $(s+1)/2$ and take the same transverse limit. For a site reflection, conditioning on the separating plane makes the two sides conditionally independent with matching reflected laws. For a bond reflection, expanding the crossing weights as $\cosh\beta(1+\tanh\beta\,\sigma_u\sigma_v)$ gives a nonnegative sum of squares. Both arguments first apply in symmetric finite free boxes. The sequence $H_s$ is positive by a single-path comparison. It is summable and log-convex, hence nonincreasing for $s\ge0$. Thus $(2s+1)H_s\le\chi$.

At $m=\lceil2D\rceil$ we have $2H_m/H_0\le1/2$. Applying (1) repeatedly yields $2H_{2^km}/H_0\le 2^{-2^k}$. Since $D\ge1$ and $m\le3D$, monotonicity between dyadic multiples and the bound $H_s\le H_0$ below $m$ imply
$$
 H_s\le C H_0 e^{-cs/D}\qquad(s\ge0).
$$
A union bound over coordinates, symmetry and the geometric sum give
$$
 \mu(\|x\|_\infty>n)\le (2d/\chi)\sum_{s>n}H_s\le C_d e^{-cn/D}.
$$
In the other direction $\mu(\|x\|_\infty\le n)\le(2n+1)/D$ by retaining only the first-coordinate condition. Also $D\to\infty$ as $\beta\uparrow\beta_c$. Otherwise, along a sequence with $D$ bounded, a fixed large box would carry at least half of a diverging $\chi$ despite $G\le1$. Specifically, $r_a\ge(aD-1)/2$. For the upper bound take $r_a\le\lceil (D/c)\log(C_d/(1-a))\rceil$ with $C_d\ge1$. This proves the quantile claims and gives the upper tail estimate in units of $r_{1/2}$, since $D\le 4r_{1/2}+2$. For each $p>0$, integrate $p t^{p-1}\mu(\|x\|_\infty>t)$ over $t>0$ for the upper moment bound, and restrict to $t\le D/8$ for the lower bound once $D\ge4$. Equivalence of norms gives the assertion for $\xi_2$.

## The axial rate

Set $b_j=G(je_1)$. Griffiths gives $b_{j+k}\ge b_jb_k$, so its exponential rate exists by subadditivity of $-\log b_j$. Since $b_j\le H_j$, the rate is at least $c/D$. To obtain the reverse inequality, the same coordinate reflections, now with singleton tests, give $b_{j-1}b_{j+1}\ge b_j^2$. The standard Messager-Miracle-Solé comparison gives $G(x)\le b_{\|x\|_\infty}$. For a direct proof, permute and reflect coordinates so $x=(j,z)$ with $j=\|x\|_\infty>0$. In the reflected form about $x_1=j/2$ use the sites $(0,0)$ and $(0,z)$ on the same side of the plane. The reflected Gram matrix has both diagonal entries $b_j$ and off-diagonal entry $G(x)$. Cauchy-Schwarz gives the inequality, which is immediate for $x=0$. For $a=1/\xi_{\rm exp}$, subadditivity gives $a=\inf_{j\ge1}(-\log b_j)/j$, so $b_j\le e^{-aj}$. Therefore for fixed $\beta<\beta_c$,
$$
 H_s\le \sum_{k\ge s}(2k+1)^{d-1} e^{-ak}.
$$
In particular $\limsup_{s\to\infty} H_s^{1/s}\le e^{-a}$. Since $H_s$ is log-convex, $H_s/H_0\le e^{-as}$ for every $s$. Indeed the geometric means of its first $s$ successive ratios increase to their limit. Summing gives $D\le 1+2/(e^a-1)\le1+2/a$, so $\xi_{\rm exp}\ge(D-1)/2$. Together these bounds prove the desired comparison.

## Explicit constants for layer decay and the second moment

In fact for $u=e^{-1/\xi_{\rm exp}}\in(0,1)$ and every integer $j\ge0$ one has
$$
 \tfrac12 u^j\le H_j/H_0\le u^j,\qquad
 \frac1{1-u}\le D\le\frac{1+u}{1-u} .
$$
The upper bound was proved above, and $H_j\ge b_j$ shows that $\lim_{j\to\infty}(H_j/H_0)^{1/j}=u$. For fixed $j\ge1$ iterate (1) in the form
$$
 2H_{2^k j}/H_0\le(2H_j/H_0)^{2^k}.
$$
Taking the $2^k$-th root and then sending $k$ to infinity gives $u^j\le2H_j/H_0$. At zero use $H_0/H_0=1$. Summing over both directions yields the two bounds on $D$.

These estimates also imply
$$
 \frac{u}{2(1-u)^2}\le \xi_2^2\le \frac{u}{(1-u)^2}.
$$
Indeed the ratio $w_j=H_j/(H_0 u^j)$ decreases for $j\ge0$, since successive ratios of $H_j$ increase to $u$. For a two-sided geometric variable $J$ with probability mass proportional to $u^{|j|}$, isotropy gives
$$
 \xi_2^2=\frac{\mathbb E[J^2 w_{|J|}]}{2\mathbb E[w_{|J|}]} .
$$
The weight is between $1/2$ and $1$. Also $\operatorname{Cov}(J^2,w_{|J|})\le0$, by pairing with an independent copy and using opposite monotonicities as functions of $|J|$. Thus the displayed quotient is between $\mathbb E[J^2]/4$ and $\mathbb E[J^2]/2$. Differentiating the geometric series yields $\mathbb E[J^2]=2u/(1-u)^2$, as claimed. Since $\sqrt u/(1-u)=1/(2\sinh(1/(2\xi_{\rm exp})))$, this gives a lower limit of at least $1/\sqrt2$ and an upper limit of at most one for $\xi_2/\xi_{\rm exp}$ as $\beta\uparrow\beta_c$.

The argument concerns the subcritical zero-field model. No statement about an exact critical exponent, the ordered phase, or uniformity for arbitrarily small quantile levels is required.
