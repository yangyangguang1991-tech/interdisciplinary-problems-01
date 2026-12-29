# Lee-Yang zero counts and even cumulants from finite cubes to infinite volume

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-126](README.md) / [Paper](Zeros.pdf) / [TeX](Zeros.tex) / [Sources](references.md)

## Uniform statements

Use the ferromagnetic nearest-neighbor Ising model on the cubic lattice with unit coupling, inverse temperature $0\le\beta\le\beta_c$ and free boundary. Take an integer $n\ge1$, a cube $D=\Lambda_n=[-n,n]^3\cap\mathbb Z^3$, $V=|D|$ and $M=\sum_{v\in D}\sigma_v$. The field convention is
$$
 Z_D(h)=\sum_\sigma \exp\left(\beta\sum_{\{u,v\}\subset D,\ u\sim v}
 \sigma_u\sigma_v+hM\right).
$$
Each bond occurs once. Write $\kappa_j(D)$ for the $j$-th derivative of $\log Z_D$ at zero. List the positive ordinates of all zeros $ia_l$ in increasing order, with multiplicity, including the periodic copies. Put $N_D(y)=\#\{l:0<a_l\le y\}$.

In infinite volume at zero field write $G(x)=\langle\sigma_0\sigma_x\rangle$, $X_m=\sum_{x\in\Lambda_m}G(x)$, $\chi=\sum_xG(x)$, $g_m=X_m/m^3$ for $m\ge1$. For $\beta<\beta_c$ let $r$ be the least nonnegative integer with $X_r\ge\chi/2$. At criticality put $r=\infty$. Set
$$
 d=\max(1,r),\qquad s=\min(n,d),\qquad X=X_s,\qquad L=s^3X.
$$

**Finite cubes.** There are absolute $c,C>0$ and a fixed $K>0$ such that
$$
 \begin{aligned}
  a_1(D)&\asymp L^{-1/2},&
  N_D(K/\sqrt L)&\asymp V/s^3,\\
  cVX(cL)^{j-1}
  &\le\frac{j(-1)^{j-1}}{(2j)!}\kappa_{2j}(D)
  \le CVX(CL)^{j-1}&& (j=1,2,\ldots).
 \end{aligned}\tag{1}
$$
The comparison constants in this display are uniform in $n,\beta$ and the displayed dependence on $j$ is explicit. In particular every free cube with $n\ge r\ge1$ below criticality uses $L\asymp r^3\chi$. There is no further lower threshold on the box size. At criticality the corresponding scale uses $s=n$. A fixed larger value of $K$ also works, with the upper count constant then depending on it. The result does not predict individual multiplicities or a count in every smaller interval.

**Thermodynamic limit.** For $0\le\beta<\beta_c$ the positive first zero is nonincreasing and converges to the Taylor radius $a_*$ of the pressure at zero. The points $\pm i a_*$ are singularities. The limiting measure of positive ordinates per unit volume has support beginning at $a_*$. With $p$ the pressure,
$$
 \begin{aligned}
 a_*&\asymp(\chi d^3)^{-1/2},\\
 (-1)^{j-1}p^{(2j)}(0)&\asymp_j\chi^j d^{3(j-1)}\qquad (j\ge1).
 \end{aligned}\tag{2}
$$
Here and below $\asymp$ denotes two-sided bounds with positive constants. In particular (2) does not assert limiting amplitudes as $\beta$ approaches criticality.

## Inputs and attribution

We use the [interior estimates in this folder](Interior.md). The required parts are the plane prediction inequality, axial and quadratic comparisons, and the lower bound for the fourth kernel. We give the finite-size argument, the uniform tail estimate and the zero analysis below. No comparison with a temperature-dependent scale of departure from criticality is assumed.

The circle theorem is due to [T. D. Lee and C. N. Yang](https://doi.org/10.1103/PhysRev.87.410). The elementary proof below uses the contraction method of Asano, as discussed by [Ruelle](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p16-p.pdf). The identification of the first-zero limit with the analytic radius is a theorem of [Jiang and Newman, Theorem 1](https://arxiv.org/pdf/2210.03602#page=2). We give the argument for these cubes using the [corrected proof of Camia, Jiang and Newman, Theorem 1](https://arxiv.org/pdf/2611.09151#page=1). The original monotonicity proof contained an incorrect intermediate inequality. We use the two-copy identity in the correction for both the derivative comparison and coefficient monotonicity. The discriminant step is related to the real stability criteria of [Brändén](https://arxiv.org/abs/math/0605678) and [Wagner and Wei](https://arxiv.org/abs/0709.1269). For the two-dimensional problem see [Borgnia, Chung and Shapiro](https://arxiv.org/abs/2609.25348). For claims about limiting nonlinear susceptibilities in three-dimensional second-moment units see [Goel, Theorem 1.2](https://hexagonmath.org/pdf/2612.07009v1#page=2). We make no claim of priority.

## Correlation scales and a uniform tail

All spatial norms unless indicated are maximum norms. The [interior estimates](Interior.md) give $X_v\le C(v/u)^2X_u$ for $1\le u\le v$, and $G(x)\le C g_u$ for $|x|\ge u$. For the latter use the axial upper bound and sum the axial lower comparison over the diamond of radius $u$. Thus $g_v/g_u\le C u/v$. At fixed positive subcritical temperature let
$$
 H_j=\sum_{y\in\mathbb Z^2}G(j,y),\qquad D_0=\chi/H_0\ge1 .
$$
The layer covariances are summable. They are even and nonincreasing for nonnegative $j$ by plane reflection as in the companion proof. We have
$$
 H_{2j}\le 2H_j^2/H_0\qquad (j\ge1).
$$
Indeed in the plane inequality $\langle f,A_{2j} f\rangle\le2\langle A_j f,A_0^{-1}A_j f\rangle$, use for $f$ the indicator of a growing transverse square divided by the square root of its area. Here $A_j$ is convolution by $G(j,\cdot)$. The squared Fourier modulus has integral one and tends weakly to point mass at zero since the overlap proportion for each fixed shift tends to one. Trigonometric polynomial approximation gives the assertion for continuous multipliers. The multipliers are continuous by summability and the plane multiplier is bounded below by a positive constant.

Since $X_r\le(2r+1)H_0$, we have $D_0\le 2(2r+1)\le6d$. Set $b=\lceil4D_0\rceil$. By monotonicity $H_b\le\chi/(2b+1)\le H_0/8$. Iterating $2H_{2j}/H_0\le (2H_j/H_0)^2$ and using monotonicity between dyadic multiples of $b$ gives $H_j\le C H_0 e^{-c|j|/D_0}$ for all $j$. Summing on three coordinate tails yields
$$
 \sum_{|x|>m}G(x)\le C\chi e^{-cm/d}.
$$
On $kd<|x|\le(k+1)d$ the number of sites is at most $C(k+1)^2d^3$. Cauchy-Schwarz on each shell and summation, including the origin separately, give
$$
 \sum_x\sqrt{G(x)}\le C\sqrt{\chi d^3}.
$$
At $\beta=0$ this holds directly. If $s=d<\infty$, then $X_s\ge\chi/2$. Otherwise $s=n$ and the row within $D$ is bounded using $X_{2n}\le C X_n$. Thus with $G_D$ the finite pair kernel, Griffiths and Cauchy-Schwarz in the latter case give
$$
 \max_{i\in D}\sum_{j\in D}G_D(i,j)\le C X,\qquad
 \max_{i\in D}\sum_{j\in D}\sqrt{G_D(i,j)}\le C\sqrt L .\tag{3}
$$

## A lower bound uniform down to the observation scale

For four sites write $J$ for half the sum of the three pairing products minus half the four-spin expectation. Use subscripts for finite domains, and multilinear extension for test vectors. By switching, every $J_D$ is nonnegative. For $1\le u\le r$ near criticality, including at the critical point, the interior bound gives
$$
 J(U,U,U,U)\ge c g_u^2,\qquad U=|\Lambda_u|^{-1}1_{\Lambda_u}.
$$
We need to localize this bound with a fixed enlargement factor.

For any inverse temperature in our range and $x,y\in\Lambda_{\lfloor m/2\rfloor}$,
$$
 0\le G(x-y)-G_{\Lambda_m}(x,y)\le C g_m . \tag{4}
$$
Here is the temperature-uniform version of the finite-volume comparison in the companion proof. Enlarge the free box by reflecting it across an endpoint plane and taking the union. The spins on that plane separate the two strict halves. The expected product of the conditional means is the correlation with the second site reflected. By [Ding, Song and Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243v3#page=2) the conditional covariance on the strict half is at most its zero-field free value, bounded by the old box correlation. Thus the increase is bounded by the reflected correlation. Cycle through the coordinates and alternate right and left endpoints on each coordinate. On its $j$-th visit starting at zero the absolute plane position is $m(2^{j+1}+(-1)^j)/3$, by doubling the length and switching endpoints. It is at least $m$ and at least $2^{j-1}m$. The reflected distance is at least this position since both original sites are within $m/2$. The axial upper bound and $g_v/g_m\le C m/v$ now give a summable series with sum at most $C g_m$ over all three coordinates. The boxes exhaust the lattice. This proves (4).

Take $m=A u$ with an integer $A\ge2$ to be fixed. Write $a=G(U,U)$, $a'=G_{\Lambda_m}(U,U)$. We have $a\le X_{2u}/|\Lambda_u|\le C g_u$ and $0\le a-a'\le C g_u/A$. Four-spin expectations increase under enlargement for nonnegative weights by Griffiths. Therefore
$$
 J_{\Lambda_m}(U,U,U,U)
 \ge J(U,U,U,U)-\tfrac32(a^2-(a')^2)
 \ge (c-C'/A)g_u^2 .
$$
Choose $A$ large enough that the last coefficient is positive. For each translate of this pair of cubes lying inside $D$, the same comparison with the infinite model applies to $J_D$ by the pair and four-spin inequalities. Also $G_D(U,U)\gtrsim g_u$ since $J_D(U,U,U,U)\le G_D(U,U)^2$.

Increase $A$ if needed so that $2A$ exceeds the bound on $r$ outside the chosen critical neighborhood. This is possible by bounded susceptibility and free exhaustion on compact subcritical intervals, using monotonicity of the tail at the upper endpoint and $\chi\ge1$. When $s\ge2A$ choose $u=\lfloor s/A\rfloor$. We have $u\asymp s$, $X_u\asymp X$ and $u\le r$. Place disjoint cubes of side $2Au+1$ inside $D$ on a grid. Since $Au\le n$ there are at least $c V/s^3$ of them, using $\lfloor b\rfloor\ge b/2$ for $b\ge1$ on each side. Sum just the terms from each central subcube, using nonnegativity of every pair and $J_D$ outside this selection. Each central subcube contributes at least $c u^6g_u$ to the variance and at least $c u^{12}g_u^2$ to the negative fourth cumulant. Consequently
$$
 \kappa_2(D)\asymp VX,\qquad -\kappa_4(D)\ge c V s^3 X^2 .\tag{5}
$$
The upper variance bound is (3). If $s$ is bounded, retain only diagonal terms, where $G_D(i,i)=J_D(i,i,i,i)=1$, and use $X_s\le(2s+1)^3$. This also covers all temperatures outside a fixed critical neighborhood, since summable domination at its subcritical endpoint bounds $r$ there. In particular (5) requires no unquantified large-volume limit.

## A finite-graph zero bound

Temporarily allow any finite graph with nonnegative couplings $J_e$ and no field. Let
$$
 f(x)=\left\langle\exp\left(i\sum_v x_v\sigma_v\right)\right\rangle,\qquad
 \Delta_{uv}=f_u f_v-ff_{uv},
$$
with partial derivatives in the real variables $x_v$. Spin reversal makes $f$ real. We first prove $\Delta_{uv}\ge0$ at all real points. More precisely there exist constants $w_C^{uv}\ge0$ such that
$$
 \Delta_{uv}(x)=\sum_{C\supset\{u,v\}}w_C^{uv} f_{D-C}(x)^2 ,\tag{6}
$$
where $D$ now denotes this graph and the subscript indicates the induced graph with the surviving fields. This is the two-copy expansion of [Camia, Jiang and Newman, Lemma 1](https://arxiv.org/pdf/2611.09151#page=2), expressed before division.

Indeed introduce an independent spin copy $\tau$ and put $s=(\sigma+\tau)/2$, $t=(\sigma-\tau)/2$. The difference equals twice the zero-field expectation of $t_u t_v e^{2i x\cdot s}$. At each site precisely one of $s,t$ is nonzero and takes value $\pm1$. The bond exponent in the double spin sum is $2J_e(s_i s_j+t_i t_j)$. Expand both bond terms in powers with nonnegative weights. The $t$-powers must have even degree at each site after the two insertions. Thus the occupied $t$-component of $u$ contains $v$ when distinct. Include the singleton when $u=v$ and there is no incident power. On that component $C$ all $s$ variables vanish, so no field contributes, all boundary powers are zero, and summing signs gives a nonnegative constant. The remaining spin sum is exactly the square of the partition function on $D-C$. Absorb its zero-field normalization and the original normalizer into $w_C^{uv}$. This proves (6), including at zeros.

Off the zero set put $F=-\log |f|$, $M_z=\partial_z F$, $C_{uv}=\partial_u\partial_v F=\Delta_{uv}/f^2$. Shift $x_z$ by an angle $a$, writing $c=\cos a$, $b=\sin a$ and $g=c-bM_z$. The shifted characteristic function is $cf+bf_z=fg$. By the product rule
$$
 \frac{\Delta_{uv}(fg)}{f^2}
 = C_{uv}g^2+(\partial_z C_{uv})gb+C_{uz}C_{vz}b^2 .
$$
Here $\Delta_{uv}(fg)$ applies the same quadratic differential expression to the product. This remains true for repeated indices. It is nonnegative for every angle by (6). Homogeneity and the invertible map $(c,b)\mapsto(g,b)$ give a nonnegative quadratic form everywhere, whence
$$
 |\partial_z C_{uv}|\le2\sqrt{C_{uv}C_{uz}C_{vz}}.
$$

Along $x=t\mathbf1$ up to the first positive zero take the entrywise square roots $R_{uv}(t)=\sqrt{C_{uv}}$ and let $P=R(0)=(\sqrt{G_D(u,v)})_{uv}$. Differentiating $\sqrt{C_{uv}+\eta}$ for $\eta>0$, integrating and letting $\eta$ decrease to zero yields entrywise $R(t)\le P+\int_0^t R(b)^2\,db$, with ordinary matrix multiplication inside the integral. Let $B$ be the largest row sum of $P$. For $0\le t<1/B$, the nonnegative series $Y=P\sum_{k\ge0}(tP)^k$ converges and $Y'=Y^2$. On each compact common interval the largest positive part of an entry of $R-Y$ is bounded by a fixed constant times its integral, using $R^2-Y^2=(R-Y)R+Y(R-Y)$. Gronwall gives $R\le Y$. A zero at $a<1/B$ of order $m$ would give $\sum_{uv} C_{uv}=m/(a-t)^2+O(1)$ at approach to the first such zero, a contradiction. In our cubes (3) therefore gives $a_1^{-2}\le CL$.

## Zero products and counts

For completeness the circle theorem in this convention follows by giving each end of each edge its own variable. The factor for an edge of strength $J_e$ is
$$
 1+a(z_1+z_2)+z_1 z_2,\qquad a=e^{-2J_e}.
$$
It is nonzero when both variables are in the open unit disk, since $|1+a z_1|^2-|a+z_1|^2=(1-a^2)(1-|z_1|^2)\ge0$ and $1+a z_1\ne0$. To combine two copies of one vertex, replace $A+Bz_1+Cz_2+Dz_1z_2$ by $A+Dz$. At every choice of the other variables in the disk the diagonal polynomial has no roots in the disk. Thus $|D|\le |A|$ by the root product if $D\ne0$, and $A\ne0$ in any case. This proves preservation. After all contractions, including factors $1+z$ at isolated vertices, surviving terms are exactly the consistent choices of plus and minus spins. Setting $z=e^{2h}$ gives the partition function up to a nonvanishing exponential. Global spin reversal excludes roots outside the circle. Hence the uniform characteristic function has only real zeros and at least one positive zero.

The uniform field polynomial has degree $V$ in $e^{2h}$ and is nonzero at $h=0$. The number of positive ordinates up to $T$ grows at most linearly at fixed volume. Pairing opposite roots in the Hadamard product for this entire function of exponential type gives
$$
 \frac{Z_D(h)}{Z_D(0)}=\prod_l(1+h^2/a_l^2).
$$
The paired genus-one exponential factors cancel, and the remaining exponential of a linear polynomial is constant by evenness and equals one by normalization. All sums $S_j=\sum_l a_l^{-2j}$ converge for integers $j\ge1$. Expanding the logarithm on $|h|<a_1$ gives
$$
 S_j=\frac{j(-1)^{j-1}}{(2j)!}\kappa_{2j}(D),\qquad
 S_1\asymp VX,\qquad S_2/S_1\ge cL,
$$
where the last two assertions use (5). In particular $S_2/S_1\le a_1^{-2}\le CL$. Jensen's inequality with probabilities $a_l^{-2}/S_1$ applied to powers $j-1$ for $j\ge2$ gives
$$
 S_1(cL)^{j-1}\le S_j\le S_1(CL)^{j-1}.
$$
For the count retain all $a_l^{-2}\ge cL/2$. The other terms contribute at most $cLS_1/2$ to $S_2$. Each retained term contributes at most $C^2L^2$ to $S_2$ and at least $cL/2$ to $S_1$. The count therefore lies between $cS_1/(2C^2L)$ and $2S_1/(cL)$. This proves (1) with $K=\sqrt{2/c}$.

## Monotonicity of all reciprocal moments

We supply the monotonicity argument because it rules out the possibility of isolated first zeros disappearing from the limiting measure. Work near $x=0$ on arbitrary finite graphs as in (6). For any edge $uv$ set
$$
 T_{uv}=\partial_{J_{uv}}F=G_D(u,v)-C_{uv}+M_uM_v .
$$
This follows by differentiating the partition ratio. For each even $k\ge0$ all Taylor coefficients of $T_{uv}$ through total degree $k$ are nonnegative. We give the induction in the [Camia, Jiang and Newman correction](https://arxiv.org/pdf/2611.09151#page=4). The constant term is zero. Suppose the result through $k-2$ holds for all graphs and couplings. Then $F_D-F_{D-A}$ has nonnegative coefficients through $k-2$ for every removed set $A$. Indeed start with the vertices of $A$ isolated and integrate the coupling derivatives along the path restoring all incident edges. The initial difference is $\sum_{i\in A}-\log\cos x_i$ with nonnegative coefficients by the one-spin zero product. Differentiation of Taylor coefficients under the coupling integral is valid on a common neighborhood of zero by compactness and positivity at zero.

Write $E_A^{uv}=w_A^{uv}\exp(2(F_D-F_{D-A}))$ for each term of $C_{uv}$ in (6) after division by $f^2$. The induction gives nonnegative coefficients for these terms through degree $k-2$, hence for $F_D$ through degree $k$ by taking its Hessian and using the vanishing constant and linear terms. The same holds in every induced graph. Differentiation gives
$$
 \partial_z C_{uv}=2 C_{uv}M_z-2\sum_A E_A^{uv}\partial_z F_{D-A}.
$$
Use symmetry of third derivatives to write $\partial_w C_{uv}$ as the average of $\partial_v C_{uw}$ and $\partial_u C_{vw}$. Substitution in the derivative of $T_{uv}$ cancels the two full-graph products and leaves
$$
 \partial_w T_{uv}
 =\sum_A E_A^{uw}\partial_v F_{D-A}
  +\sum_A E_A^{vw}\partial_u F_{D-A}.
$$
Terms for deleted derivative sites are zero. Since the derivatives on the right have zero constant term, the indicated nonnegativity through $k-2$ in the exponential factors suffices for this expression through $k-1$. This proves the induction. Specializing all coordinates to $t$ shows that every $S_j$ increases weakly with each coupling, because the coefficient of $t^{2j}$ in $F(t\mathbf1)$ is $S_j/j$.

For any finite graph, $S_j^{1/j}\to a_1^{-2}$ by $a_1^{-2j}\le S_j\le S_1a_1^{-2(j-1)}$. Thus enlarging a free cube cannot increase the first positive ordinate. First adjoin the missing vertices as isolated spins, whose moments add, and then restore the bonds.

## Pressure and the support endpoint

Fix $\beta<\beta_c$ and put $L_\infty=d^3\chi$. For each $j$ the quantities $S_j(\Lambda_n)/|\Lambda_n|$ are bounded by $C\chi(CL_\infty)^{j-1}$ by (1). They have limits $s_j$ equal to their suprema. In fact tile a growing cube by copies of any fixed smaller cube with a negligible remainder. The independent cubes have additive $S_j$, and restoring bonds can only increase these sums. Thus the lower limit per site bounds every fixed cube value per site from below. For $j=1$ we have $2s_1=\chi$ since the finite row sums are at most $\chi$, while all but a vanishing fraction of sites eventually contain a translate of any fixed free cube centered at the given site. Its central row increases to $\chi$ by exhaustion. For $n\ge d$, $X_d\in[\chi/2,\chi]$, so the lower estimate of (1) passes to $s_j$ as well.

Let $a_*=\lim_n a_1(\Lambda_n)>0$ by (1). Then
$$
 \lim_{j\to\infty}s_j^{1/j}=a_*^{-2}.
$$
Indeed $s_j\le s_1 a_*^{-2(j-1)}$, while for each fixed cube $D$ we have $s_j\ge a_1(D)^{-2j}/|D|$. Take roots before enlarging the fixed cube. This order of operations keeps the contribution of its first zero.

For real $h$ the limits $p(h)=\lim_n|\Lambda_n|^{-1}\log Z_{\Lambda_n}(h)$ exist. To see this, delete all bonds between tiles of side $b$ or incident to remaining sites. Each deletion changes the logarithm by at most $\beta$. For fixed $b$ the remainder occupies a vanishing fraction of the cube and the limiting cost per site is $O(\beta/b)$. Take $b$ to infinity. On every closed disk of radius smaller than $a_*$ the common bound by $s_1 a_*^{-2(j-1)}$ on the normalized sums permits termwise limits, giving the analytic germ
$$
 p(h)-p(0)=\sum_{j\ge1}(-1)^{j-1}s_j h^{2j}/j .
$$
Its radius is exactly $a_*$ and (2) follows. To see singularity at the two nearest imaginary points, put $z=-h^2$. The series $\sum_{j\ge1}s_jz^j/j$ has nonnegative coefficients and radius $a_*^2$. If it were regular at the positive endpoint, every derivative there would equal the termwise limit from the left by monotone convergence. Evaluating its Taylor series at the endpoint plus a sufficiently small positive increment and interchanging the nonnegative sums would yield convergence of the original series beyond its radius. The local change of variable is invertible at either imaginary point, proving the assertion.

Finally put $x_l=a_l^{-2}$ and $\mu_n=V^{-1}\sum_l x_l\delta_{x_l}$. These finite measures live on $[0,a_*^{-2}]$. Their moments of orders $j-1$ converge to $s_j$. Compactness and polynomial approximation give weak convergence to a unique measure $\mu$. The largest point of its support is $a_*^{-2}$ by the limit of the moment roots, since every neighborhood of the largest point has positive mass. The counting measures $V^{-1}\sum_l\delta_{a_l}$ converge vaguely on $(0,\infty)$ to the image of $x^{-1}\mu(dx)$ on $x>0$ under $x\mapsto x^{-1/2}$. Indeed a compact continuous test $\phi$ there gives a continuous test $\phi(x^{-1/2})/x$ extended by zero at the origin. Thus the left support endpoint is precisely $a_*$. At any continuity point the counts through that ordinate converge per unit volume, since the finite-volume counting measures of ordinates all vanish below $a_*$. In particular the limiting count per unit volume through $2K/\sqrt{L_\infty}$ has order $d^{-3}$. For the lower bound use the compact interval $[a_*/2,\sqrt2K/\sqrt{L_\infty}]$, which contains the finite count window for $n\ge d$. For the upper bound use $N_D(y)\le y^2 S_1$ on the relatively compact open interval $(a_*/2,3K/\sqrt{L_\infty})$ and pass to the limit. Neither step requires continuity at the two specified thresholds.

## A multivariate zero-free region

**Weighted complex fields.** On any finite graph as above let $P_{uv}=\sqrt{G_D(u,v)}$. Given $y_v\ge0$ put $D_y=\operatorname{diag}(y_v)$. The partition function has no zero for all complex site fields with $|h_v|\le y_v$ provided the spectral radius $\rho(D_yP)$ is less than one. In particular the uniform first positive ordinate is at least $1/\rho(P)$.

Indeed on $x=ty$ the same differentiated discriminant argument gives
$$
 R(t)\le P+\int_0^t R(b)D_y R(b)\,db,\qquad
 Y(t)=P\sum_{k\ge0}(tD_yP)^k,\qquad Y'=Y D_yY .
$$
The series converges for $t\rho(D_yP)<1$ by the matrix geometric series. The entrywise comparison applies with the nonnegative diagonal factor inserted. A first zero would force $y^{\mathsf T}C(ty)y$ to diverge, so no such zero occurs in this interval. The full Taylor series of $F$ has nonnegative coefficients by the induction above. Its restriction to this ray has radius at least $1/\rho(D_yP)$, since a smaller finite radius would make the positive endpoint singular by the nonnegative-series argument, whereas the real characteristic function is nonzero there. If $y=0$ the assertion is immediate. Thus when $\rho(D_yP)<1$ the multivariate Taylor series converges absolutely throughout $|x_v|\le y_v$, and even after multiplying $y$ by a sufficiently small factor greater than one. For each such $x$ the identity $f(\lambda x)=\exp(-F(\lambda x))$ extends from small complex $\lambda$ to $\lambda=1$ by the one-variable identity theorem. Substitute $x=-ih$. The uniform first-zero bound follows by considering constant $y$ and approaching the reciprocal spectral radius.


## Comparisons and finite checks

For related results see the critical limit in [Goel, Theorem 1.3](https://hexagonmath.org/pdf/2612.03270v1#page=2) and the finite-graph estimates in [Cao and Xiao](https://www.preprints.org/manuscript/202612.1650). The scale in (1) uses the infinite-volume mass truncated at the smaller of the box radius and the regularized half-mass radius. The finite checks below concern the algebraic steps. They provide no information about the rate of the thermodynamic limit.

Run `python -B zeros_check.py` with Python 3.11 or later and assertions enabled. Compare with [the recorded output](zeros_check.txt).
