# Interior fourth cumulants and strict growth bounds in the cubic Ising model

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-129](README.md) / [Paper](Interior.pdf) / [TeX](Interior.tex) / [Sources](references.md)

## Results and dependencies

Use the zero-field isotropic nearest-neighbor ferromagnetic Ising model on $\mathbb Z^3$ with unit coupling and the free infinite-volume state. The inverse temperature is $0\le\beta\le\beta_c$, where $\beta_c$ is the threshold for spontaneous magnetization. Put $|x|=\|x\|_\infty$, $\Lambda_R=[-R,R]^3\cap\mathbb Z^3$, $G(x)=\langle\sigma_0\sigma_x\rangle$, $b_j=G(je_1)$, $X_R=\sum_{x\in\Lambda_R}G(x)$, $g_R=X_R/R^3$ for $R\ge1$, and $\chi=\sum_xG(x)$. Below criticality let $r$ be the least nonnegative integer with $X_r\ge\chi/2$ and set $r=\infty$ at criticality. For four site labels, allowing coincidences, put
$$
 J(a,b,c,d)=\tfrac12\left(\sum_{ij|kl}G(i-j)G(k-l)
 -\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle\right),
$$
where the sum is over three unordered pairings of the four slots. Thus $J=-U_4/2$. We use multilinear extension to finitely supported real tests.

**Interior comparison.** For fixed $K\ge1$, whenever $X_R\le\chi/2$ and the four sites have diameter at most $KR$,
$$
 J(a,b,c,d)\ge c_K g_R^2 .
$$
Near criticality from below the same conclusion holds through $R\le A r$ with a constant depending on any fixed $A,K\ge1$.

**Relative upper growth.** There are constants $\epsilon>0$ and $C<\infty$ independent of $\beta$ such that
$$
 X_v/X_u\le C (v/u)^{2-\epsilon}\qquad (1\le u\le v).
$$

**Relative lower growth and the bubble.** Write $B_R=\sum_{x\in\Lambda_R}G(x)^2$. For every fixed $A\ge1$, near criticality including the critical point, there is $\xi>0$ such that
$$
 B_R\asymp_A X_R^2/R^3,\qquad X_v/X_u\gtrsim_A(v/u)^{3/2+\xi}
 \qquad(1\le R\le Ar,\ 1\le u\le v\le Ar).
$$
The exponent can be chosen independent of $A$. The four-point bound also extends to unequal scales, giving comparison with the smallest pairing product throughout the same window. Separately, we obtain quantitative comparison with critical two-point functions up to fixed multiples of the radius where $(\beta_c-\beta)X_R(\beta_c)$ first exceeds a small constant.

The proof develops the finite-current inequalities of [Tzu Chen Huang, A one-bubble inequality and non-Gaussian limits of the critical three-dimensional Ising model](https://hexagonmath.org/2612.01421v1), the [all-scale approach of Nihilist Narwhal](https://hexagonmath.org/2612.01832v1), and the spectral, prediction and erasure arguments of [Guochen Wang, Strict infrared decay, non-Gaussianity and rotational invariance in the critical three-dimensional Ising model](https://hexagonmath.org/2612.02303v2). These preprints are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). All three records report substantial use of language models. In particular Wang supplied the research direction and OpenAI Codex developed the arguments, including the reflection test on a line and the reciprocal-spectrum argument used here. The Nihilist Narwhal record identifies Google Gemini 4 Neon.

We rederive the required estimates and change the limiting argument to allow a varying temperature. We apply the small-cumulant plane argument only along subcritical sequences with $R/r\to0$, obtain a uniform stopping rule on a smaller window and use a two-site kernel to reach the endpoint. We then apply the interior comparison on long nearly quadratic intervals. For earlier relative upper bounds on the bubble see [Wang, Theorem A](https://hexagonmath.org/pdf/2612.02303v2#page=2) and [K. Hübner, Theorem 1.1](https://hexagonmath.org/pdf/2612.02410v2#page=1). Such a bound alone would still require a comparison with susceptibility at the smaller radius to yield our conclusion by that route.

The reverse estimate for the block cumulant below adapts the positive prediction and current arguments of [Tzu Chen Huang, Construction of the three-dimensional Ising conformal field theory, Theorem 3.1, Lemma 4.6 and Proposition 5.2](https://hexagonmath.org/2612.02399v2). We work at a fixed subcritical temperature before taking any critical limit. A global upper envelope replaces comparison of rows at arbitrarily large distances. Summable correlations allow a direct truncation of exposed components. The critical bubble and critical strict powers appear in [Huang, Theorem 5.1 and Corollary 5.5](https://hexagonmath.org/pdf/2612.02399v2#page=35). See also [Chang, Liu, Ma and Xu, Theorem 2.11](https://hexagonmath.org/pdf/2612.02172v1#page=9) for the critical bubble. Neither critical estimate is taken as an input. We make no priority claim.

Radii are integers unless a rescaling parameter is explicitly real. Taking integer parts for $u,v\ge1$ changes a power bound by at most a fixed constant. Comparison constants in limits may depend on fixed geometric parameters. Monotonicity throughout allows equality.

Taking the conclusions of [Goel, Section 3 and Theorem 7.1](https://hexagonmath.org/pdf/2612.07009v1#page=28) together with [Huang, Theorem 5.1 and Corollary 5.5](https://hexagonmath.org/pdf/2612.02399v2#page=39) would already give the strict relative powers and bubble comparison in the near-critical window by a different route. Indeed let $N$ denote Goel's first failure of stability at small fixed tolerance. The critical pointwise comparison makes the two-point functions comparable through $N-1$. The second-moment bound implies $\chi-X_L\le C(N/L)^2\chi$, hence $r\lesssim N$. Thus critical masses and bubbles also compare to their subcritical counterparts up to each fixed multiple of $r$, by monotonicity and the critical fixed-ratio bounds beyond $N-1$. The direct proof below avoids assuming a thermal scaling theorem. Goel's $N$ and the mass threshold $N_\beta$ defined below are different definitions.

## Preliminary bounds

We first prove, near criticality from below and at criticality, that for each fixed $A\ge1$ there is a common $\gamma\in(0,1)$ with
$$
 (v/u)^{1+\gamma}\lesssim_A X_v/X_u\lesssim(v/u)^2\quad(1\le u\le v\le Ar).
$$
The upper bound needs no cap. Also $G(x)\gtrsim_A g_R$ for $|x|\le2R$ when $R\le Ar$, and $G(x)\lesssim g_R$ for $|x|\ge R$. The proofs of these preliminary estimates use $K$ for a fixed window multiple.

## Observations on a separating plane

First suppose $0<\beta<\beta_c$. Write $H_j=\sum_{y\in\mathbb Z^2}G(j,y)$ and $d=3$.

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

By boundedness and approximation the same inequality holds for every nonnegative $f\in\ell^2$. This argument uses [Wang, Section 5.2](https://hexagonmath.org/pdf/2612.02303v2#page=17) with nonnegative layer averages.

## Two spectral comparisons

Use normalized Lebesgue measure $d^*q$ on the torus represented by $[-\pi,\pi]^k$. Put
$$
 F(q)=\sum_{x\in\mathbb Z^3}G(x)e^{-iq\cdot x},\qquad
 K_j(p)=\sum_{y\in\mathbb Z^2}G(j,y)e^{-ip\cdot y},\qquad h(t)=F(t,0,0).
$$
The sums converge absolutely. The same parity variance argument as for $A_0$ gives $F\ge c>0$. Indeed evaluate the variance on a plane wave restricted to a cube, normalize by its volume and pass to the limit using summability. For $q$ and $p$ we again use the maximum of absolute values of the chosen coordinate representatives.

For any fixed $p$, the matrices $(K_{a+b}(p))_{a,b\ge0}$ and $(K_{a+b+1}(p))_{a,b\ge0}$ are positive semidefinite on finitely supported sequences. For the first use reflection about $x_1=0$, and for the second about $x_1=-1/2$. A site plane separates two conditionally independent reflected halves given its spins. For a bond plane expand each crossing factor as $\cosh\beta(1+\tanh\beta\,\sigma_u\sigma_v)$ to obtain a sum of squares with nonnegative coefficients. This proves reflection positivity on reflection-invariant finite free boxes and then for any fixed finite tests in the free limit. Use the transverse wave $e^{ip\cdot y}$ on a growing square in each tested layer, divided by the square root of the area. The reflected inner products converge to the indicated entries because the overlap fraction for each fixed transverse shift tends to one, and the correlations are summable. In particular $K_j$ is real by transverse symmetry.

For clarity, if $k_j$ is any bounded real sequence with these two matrix properties, put $\mathcal L(z^j)=k_j$. The forms $\mathcal L(P^2)$ and $\mathcal L(zP^2)$ are nonnegative for real polynomials $P$. The numbers $u_i=\mathcal L(z^{2i}P^2)$ are bounded and satisfy $u_{i+1}^2\le u_i u_{i+2}$ by Cauchy-Schwarz. Thus $u_1\le u_0$, since a strict increase would force unbounded geometric growth, and $u_0=0$ forces $u_1=0$. Multiplication by $z$ defines a positive contraction on the Hilbert completion modulo null vectors. Its spectral measure at the constant polynomial represents $k_j$ as moments of a positive measure on $[0,1]$. Hence $K_j(p)\ge0$ and decreases in $j\ge0$. Summability in $j$ excludes an atom at one and justifies summing the geometric series. It follows that $F(t,p)$ is a positive mixture of
$$
 \frac{1-\lambda^2}{(1-\lambda)^2+2\lambda(1-\cos t)},\qquad 0\le\lambda<1.
$$
By symmetry $F$ decreases in each absolute frequency coordinate up to $\pi$. Also $t^2h(t)$ increases on $(0,\pi]$, since $(1-\cos t)/t^2$ decreases.

To compare angular directions, restrict the lattice to $x_1-x_2$ even when forming the sum
$$
 F^\sharp(q)=F(q)+F(q+\pi(e_1+e_2)).
$$
This sum gives twice the transform on that sublattice. Write $x=(a+z,z-a,y)$ so $x_1-x_2=2a$. Holding $q_1+q_2$ and $q_3$ fixed, the transform in the remaining variable $q_1-q_2$ uses the layer coefficients
$$
 k_a=\sum_{z,y}G(a+z,z-a,y)e^{-i((q_1+q_2)z+q_3y)} .
$$
The coefficients are real and even in $a$ by swapping coordinates and reflecting signs. Apply the same two Gram arguments with planes $x_1-x_2=0,-1$. Both are site planes that separate the lattice because a nearest-neighbor step changes $x_1-x_2$ by at most one. One may use cubes centered at $(0,0,0)$ and $(-1,0,0)$ for the two planes, respectively. The reflections preserve $z,y$ and send the layer $a$ to $-a$ and $-1-a$, respectively. Thus $F^\sharp$ decreases with $|q_1-q_2|$ up to $\pi$ for fixed sum. For $u,v\ge0$, $u+v\le1$, coordinate monotonicity and this last fact give
$$
 2F(u,v,w)\ge F^\sharp(u,v,w)\ge F^\sharp(u+v,0,w)\ge F(u+v,0,w).
$$
Indeed the shifted first two absolute coordinates are $\pi-u,\pi-v$. Merging twice after sign changes, for $\rho=|q|\le1/3$ we obtain
$$
 h(\rho)\ge F(q)\ge h(3\rho)/4\ge h(\rho)/36.
$$
The integral of $F$ equals one, so the lower comparison on $|q|\le1/3$ bounds $h(1/3)$ from above. With $F\ge c$, the comparison $F(q)\asymp h(|q|)$ follows everywhere.

Next $X_s\asymp h(1/s)$ for integers $s\ge1$. To check the upper bound let $B_s=[-s,s]^3\cap\mathbb Z^3$, and let $\Phi_s$ be the squared absolute Fourier transform of $1_{B_s}$ divided by $|B_s|$. Its integral equals one, and the normalized overlap of $B_s$ with its translate is at least $1/8$ on $B_s$. Thus $X_s\le8\int F\Phi_s\,d^*q$. Outside $|q|<1/s$ we have $F\le h(1/s)$. Inside, $\Phi_s\le C s^3$ and $F\le h(1/s)/(s|q|)^2$. Integration in dimension three gives the desired bound. Conversely take $m=\lfloor s/2\rfloor$ for $s\ge2$. The overlap for $B_m$ is supported on $B_s$, so $X_s\ge\int F\Phi_m\,d^*q$. On $|q|\le 1/(10s)$ the phases in the sum have absolute value below $1/2$, hence $\Phi_m\ge c s^3$ and $F\gtrsim h(1/s)$. For $s=1$ use $X_1\ge1$ and the bound on $h(1/3)$. These comparisons and monotonicity of $t^2h(t)$ prove
$$
 X_v\le C(v/u)^2X_u\qquad(1\le u\le v).
$$

## A shell estimate with a compact frequency interval

For dyadic $s=1,2,4,\ldots$ set
$$
 L_s=X_s/s,\qquad P_s=\sum_{D\le s,\ D\ {\rm dyadic}}X_D/D,\qquad Q_s=P_s/L_s .
$$
For $|p|\le1/s$ integration of $F(t,p)$ over $1/(2D)<t\le1/D$ for each dyadic $D\le s$ gives $K_0(p)\ge cP_s$. This uses $F(t,p)\gtrsim h(1/D)\gtrsim X_D$ and the disjointness of the intervals.

Take dyadic $s\ge8$ and $m=s/4$. We claim that for $0<\rho=|p|\le1/s$,
$$
 0\le K_m(p)\le \min\left(K_0(p),\frac{C X_s}{s^2\rho}\right).
$$
In fact set $\Psi(t)=|\sum_{a=0}^{2m}e^{iat}|^2/(2m+1)$. In $\int F(t,p)\Psi(t)\,d^*t$ the terms $K_j(p)$ for $|j|\le m$ have weights at least $1/2$ and all other terms are nonnegative. Therefore this integral is at least $mK_m(p)$. Geometric summation gives $\Psi(t)/m\lesssim\min(1,1/(st)^2)$. For $0\le t\le1/s$, bound $F(t,p)$ by $C X_s/(s\max(t,\rho))^2$ and use $\int_0^{1/s}\max(t,\rho)^{-2}dt\le 2/\rho$. For $t\ge1/s$ use $F(t,p)\le C X_s$ to obtain a contribution at most $C X_s/s$. This proves the claim.

Choose the layer test with Fourier transform $\widehat f(p)=\prod_{i=1}^2(1-s|p_i|)_+$ on the torus. Its inverse is
$$
 f(y)=\prod_{i=1}^2\frac1{2\pi s}
 \left(\frac{\sin(y_i/(2s))}{y_i/(2s)}\right)^2,
$$
with the continuous value at zero. It belongs to $\ell^2$, is nonnegative and is at least $c s^{-2}$ for $|y|\le s/8$.

We use the Messager-Miracle-Solé inequalities $b_{\|x\|_1}\le G(x)\le b_{|x|}$ and the monotonicity of $b$ as in [Duminil-Copin and Panis, Section 1](https://arxiv.org/pdf/2404.05700v2#page=5) and [Li, Mei and Xia, equation (2.1)](https://arxiv.org/pdf/2612.27027v2#page=5).

For completeness, the comparison holds directly in this free model. The axial sequence is positive by retaining a shortest path, and log-convex by coordinate reflection with singleton tests at layers zero and one about the plane $(j+1)/2$. Since it is bounded by one, it is nonincreasing. For the upper bound permute and reflect coordinates to put $x=(a,z)$ with $a=|x|$. In the reflected form about $x_1=a/2$, use the sites $(0,0)$ and $(0,z)$ on the same side. Both diagonal entries are $b_a$ and the off-diagonal entry is $G(x)$, giving the bound by Cauchy-Schwarz.

For the lower bound write $x=(a,b,w)$ with $a,b\ge0$ after sign changes. Reflection in $x_1-x_2=a$ sends $x$ to $(a+b,0,w)$ and leaves zero and $x$ on the same closed side before reflection. In a symmetric free box condition on the spins in this plane. The two open sides are conditionally independent with reflected laws, since no nearest-neighbor bond jumps over the plane. For two sites on one side their conditional covariance is nonnegative by positive association for a ferromagnetic Ising model with arbitrary fixed fields. If either site lies on the plane, its conditional covariance is zero. Therefore
$$
 G(a,b,w)\ge G(a+b,0,w)
$$
after averaging and taking the free limit. A symmetric exhaustion exists by centering cubes at $(a,0,0)$. Repeating with the remaining pair of nonzero coordinate positions proves the lower comparison.

For $|y|,|z|\le s/8$ the displacement $(2m,y-z)$ has $\ell^1$ norm at most $s$. There are at least $c s^4$ such ordered pairs and $f(y)f(z)\ge c' s^{-4}$ on them. Use the plane inequality with distance $m$, then diagonalize the convolution operators in the Fourier basis. Their multipliers are $K_j$, with $K_0\ge c$ by the uniform lower bound for $A_0$. Since $|\widehat f|\le1$ and vanishes outside $|p|\le1/s$, we get
$$
 c b_s\le\langle f,A_{2m} f\rangle
 \le 2\int_{|p|\le1/s}\frac{K_m(p)^2}{K_0(p)}\,d^*p.
$$
In detail, $K_m^2/K_0\le K_m\min(1,C X_s/(s^2\rho P_s))$ and $X_s/(s^2\rho P_s)=1/(s\rho Q_s)$. The area of $|p|\le\rho$ is $4\rho^2$ for ordinary Lebesgue measure, so the integral is at most
$$
 C\frac{X_s}{s^2}\int_0^{1/s}\min\left(1,\frac{C}{s\rho Q_s}\right)d\rho
 \le C'\frac{X_s}{s^3}\frac{1+\log Q_s}{Q_s}.
$$
For the last step substitute $u=s\rho$ and split at $u=1/Q_s$, absorbing a fixed factor in the constant. The outer shell has $O(s^3)$ sites and each contributes at most $b_s$. We have proved
$$
 \frac{X_{2s}}{X_s}\le1+C\frac{1+\log Q_s}{Q_s}. \tag{1}
$$
Increasing $C$ covers the finitely many smaller $s$, since $1\le Q_s\le2s$ and $X_{2s}/X_s$ is uniformly bounded. The constants in (1) and the quadratic growth bound are independent of $\beta<\beta_c$. Both estimates involve only finitely many correlations at fixed radii and pass to $\beta_c$ by taking the limit from below. No bounded convolution operator at criticality is needed.

## Iteration and pointwise estimates

Choose $Q_*>1$ so large that $Q_s\ge Q_*$ forces $X_{2s}\le(3/2)X_s$. Then $Q_{2s}=1+2Q_s X_s/X_{2s}\ge(4/3)Q_s$. Iterate and sum the logarithm of (1). The function $(1+\log u)/u$ decreases for $u\ge1$. Summing the majorant at $u=(4/3)^j Q_s$ gives
$$
 \log(\chi/X_s)\le C'\frac{1+\log Q_s}{Q_s}\qquad (Q_s\ge Q_*).
$$
In particular such a large $Q_s$ is impossible at criticality. Increase $Q_*$ again to make the last bound less than $\log2$. Then $Q_s<Q_*$ whenever $X_s\le\chi/2$. This holds at each dyadic $s<r$ as well as at all critical radii.

For $s<r$ dyadic, $P_{s/2}=P_s-L_s\le(1-1/Q_*)P_s$ when $s\ge2$. Choose $0<\gamma<1$ with $2^{-\gamma}\ge1-1/Q_*$. For dyadic $u\le v<r$ we obtain
$$
 X_u/u=L_u\le P_u\le(u/v)^\gamma P_v\le Q_*(u/v)^\gamma X_v/v.
$$
Rounding $u,v$ down to dyadic scales and using the upper growth estimate costs only a fixed factor. For finite $r$ near criticality, $r\to\infty$ by divergence of $\chi$. If $r\le v\le Kr$ and $u\le\lfloor r/2\rfloor$, first compare $u$ with $\lfloor r/2\rfloor\ge v/(3K)$ for $r\ge2$, and then use monotonicity. If $u>\lfloor r/2\rfloor$, use $v/u\le2K$ and $X_v\ge X_u$. This proves the relative growth assertions.

To bound $G$ below on a shell take $R\le Kr$ and choose $\epsilon>0$ depending on $K$ so small that $X_j\le X_R/2$ for $j=\lfloor\epsilon R\rfloor$ and large $R$. Then $b_j\gtrsim X_R/R^3$ by the mass between $j$ and $R$. For $\ell=\lfloor j/2\rfloor$, $b_\ell\lesssim_K X_R/R^3$ by summing over the diamond of radius $\ell$. The sequence $b$ is positive and log-convex by the two coordinate reflections with singleton tests. Thus
$$
 b_{6R}\ge b_j (b_j/b_\ell)^{(6R-j)/(j-\ell)}\gtrsim_K X_R/R^3.
$$
This gives the lower bound on $|x|\le 2R$. For $|x|\ge R$, $G(x)\le b_R\lesssim X_R/R^3$ by the same diamond estimate. Single-path comparison covers bounded radii uniformly for $\beta\ge\beta_c/2$.

## Current calculations on finite graphs

We now work in a finite graph with nonnegative couplings, writing $G(i,j)$ and $J$ for its two kernels. For each edge use the expansion of $\exp(J_e\sigma_u\sigma_v)$ in integer powers of the bond coefficient $J_e$. Write $Z(A)$ for the sum of $\prod_e J_e^{n_e}/n_e!$ over edge multiplicities with odd-degree set $A$, and $Z=Z(\varnothing)$. Summing spins with uniform normalization gives $\langle\sigma_A\rangle=Z(A)/Z$. Repeated labels cancel in odd-degree sets, but remain marked vertices for connectivity. A current of boundary $A$ samples this weighted sum normalized by $Z(A)$. Terms of zero weight may be omitted.

In a product of such sums fix the total multigraph and distinguish its edge copies. Each coloring into the factors has common weight $\prod_e J_e^{m_e}/m_e!$ for total multiplicities $m_e$, before normalizing the sums. For two colors any split is feasible if the first boundary is even in each component and the two boundaries sum modulo two to the total boundary. Indeed pairing and joining in a spanning tree solves the parity equations. Toggling a fixed solution between two feasible splits gives a bijection. This switching argument implies
$$
 0\le J(a,b,i,l)\le G(a,b)G(i,l).
$$
More precisely $J$ is the weight with boundaries $ab,il$ in which all four marks are connected, divided by $Z^2$. At a fixed total all three pairings are feasible for one common component and exactly one is feasible for two marked components, whereas the split with all sources in one color is always feasible. This also proves $J(a,z,z,b)=G(a,z)G(z,b)$. For any even number of marks the spin expectation is at most the sum of the paired products. In the all-sources and vacuum split, pair the first mark to a mark in its component, bound by summing over the choices, switch that pair into the vacuum color, and iterate.

Under the independent split $ab,\varnothing$, denote by $C_{ab}$ the component of $a$, including an isolated singleton if applicable. It contains $b$. Write $B$ for the pair matrix on its induced complement, extended by zero at all deleted arguments, and $D=G-B\ge0$ entrywise, by Griffiths. With expectation over this split,
$$
 \begin{aligned}
 G(a,b)\Pr(i\in C_{ab})&=G(a,i)G(i,b),\\
 G(a,b)\mathbb E D(i,l)&=J(a,b,i,l),\\
 G(a,b)\Pr(i,l\in C_{ab})
 &=G(i,l)[G(a,i)G(b,l)+G(a,l)G(b,i)]\\
 &\quad-G(a,b)\mathbb E D(i,l)^2.
 \end{aligned} \tag{2}
$$
The first line switches to boundaries $ai,ib$. For the second, exposing the component leaves two vacuum currents on its complement. Replacing one exterior vacuum sum by the sum with sources $il$ counts the disconnected part of the $ab,il$ split. For the third, switching gives weight $\langle\sigma_a\sigma_b\sigma_i\sigma_l\rangle G(i,l)$ for $i$ connected to $l$ in the original split. The part outside $C_{ab}$ has weight $G(a,b)\mathbb E B(i,l)^2$ by the first line for a vacuum pair. Subtract and expand. The disconnection formula and (2) include repeated labels.

## A transfer estimate with two observation sites

Here we derive the form of [Huang, Propositions 3.1 and 3.2](https://hexagonmath.org/pdf/2612.01421v1#page=6) that we use. For four nonnegative tests $A_i$, let
$$
 p_i(x)=G(A_i,x),\qquad H_{ij}(x,y)=p_i(x)p_j(y)+p_i(y)p_j(x).
$$
For any finitely supported nonnegative matrix $b$, define
$$
 \mathcal E(b)=\sum_{ij|kl\in\{12|34,13|24\}}\sum_{x,y,z,w}
 b(x,y)b(z,w)G(x,z)G(y,w)H_{ij}(x,z)H_{kl}(y,w).
$$
Then
$$
 \left(\sum_{x,y} b(x,y)p_1(x)p_4(y) J(A_2,x,A_3,y)\right)^2
 \le J(A_1,A_2,A_3,A_4)\mathcal E(b). \tag{3}
$$

We give the combinatorial detail behind the coefficient in (3). Start with four distinct marks and a fixed labeled total with those odd vertices. Count four-color allocations. Let $L$ count those with all sources in color one, $R_i$ those with pairing $i$ in colors one and two in a fixed order, with all remaining colors sourceless. Let $T$ be the part of $R_i$ connecting all four in colors one and two. After fixing the last two colors, switching the first two gives the same $T$ for each pairing and $L=\sum R_i-2T$.

For this same total we claim $L^2\le\sum R_i^2$. At each vertex choose independent sign tables $s_p,t_p$ on $p\in\mathbb F_2^2$, all signs fair. Put $q(p)=p_1p_2$, $Ip=(p_2,p_1)$ and
$$
 O_{ip}=(-1)^{q(i)+i\cdot p}/2,\qquad
 \phi_{hi}=\sum_p O_{ip}s_p t_{p+h}.
$$
All mixed moments of the sixteen entries of $\phi$ are nonnegative. To verify this write the exponents of $s,t$ as $\alpha q(p)+u\cdot p+c$ and $\delta q(p)+v\cdot p+d$. All eight bits are uniform independent because this expansion is unique. Put $w=u+v$, $z=v+\delta w$, $e=c+d+q(w)$. By expanding $q(p+h)$ and summing the four signs, using $\sum_p(-1)^{q(p)+a\cdot p}=2(-1)^{q(a)}$, the two cases give
$$
 \begin{aligned}
 \alpha=\delta:\quad &\phi_{hi}=2\,1_{\{i=w+\delta Ih\}}(-1)^{z\cdot h+e},\\
 \alpha\ne\delta:\quad &\phi_{hi}=(-1)^{(Iw)\cdot i+z\cdot h+e+\delta i\cdot h}.
 \end{aligned}
$$
In the first case fix also $\delta,w$ and average the character in $z,e$. In the second average over all of $Iw,z,e,\delta$, jointly uniform given the inequality of the two quadratic bits. A character has average zero or one.

Multiply the scalar products of the two $\phi$ arrays at the ends of each edge copy, with one factor $\phi_{0i}$ at each marked vertex using each $i$ once. Its expectation is nonnegative by independence over vertices and the mixed moments. Orthogonality of $O$ factors each edge product into the product of the scalar products of its $s$ and $t$ tables. For fixed insertion colors the two tables enforce identical source lists, giving the square of the allocation count. Each insertion color occurs an even number of times. The weight for four equal colors is $\sum_p\prod_i O_{ip}=-1/4$. For two distinct paired colors it is $1/4$, since summing without distinctness gives zero by row orthogonality. This proves the claim. Writing $d_i=R_i-T$ gives $\sum_{i<j}d_i d_j\le T^2$, so $R_i R_j\le T(R_i+R_j)$ for distinct pairings.

With the four site marks now denoted by $A_i$, initially off the observation sites, count allocations of boundaries $A_1x,A_2x,A_3y,A_4y$ in which colors two and three together connect $x,y$, and sum with weight $b(x,y)$. Call this count $S$. Toggling a path selected by the combined colors two and three exchanges their roots, reversibly. For equal roots use an empty path. Dropping the connection condition before or after the toggle, then switching the two groups with a common root separately, bounds $S$ by the sum on each of $R_{12|34},R_{13|24}$ of
$$
 Z_b=\sum_{x\in C_1,\,y\in C_2}b(x,y).
$$
In this expression each pair color is grouped with its own vacuum color and $C_1,C_2$ are the respective marked components, in the order shown in the pairing. This switching keeps each group total fixed and the root must belong to its marked component. Cauchy-Schwarz gives $S^2/R_i\le\sum_{R_i} Z_b^2$ for each of the two pairings. Adding the bounds and using the count inequality yields $S^2\le T\sum_i\sum_{R_i}Z_b^2$ over those two pairings. If a count vanishes then $S=0$.

Take square roots, sum over totals with normalized weights and use Cauchy-Schwarz. The sums of $S$ and $T$ give the left quantity before squaring and the first right factor in (3), respectively, by the connected interpretation of $J$. After summing over totals the two groups in each second moment are independent. The third line of (2) without the subtracted square bounds each group and gives $\mathcal E$. Repeated or overlapping labels are handled by attaching four distinct leaves to the original marked sites with positive couplings. Integrating each leaf contributes its bond hyperbolic tangent once per occurrence of that slot, so the same factors cancel on both sides. For arbitrary nonnegative tests sum the square-root inequality over the four site choices with the product weights and use Cauchy-Schwarz again. Both right factors are multilinear separately in the four tests. Finite tests pass to free exhaustion.

## Monotonicity and bond responses

For a bond $e$ define $M_e=\partial_{J_e}G$. In each of its two orientations $(u,v)$ expose $C_{ua}$ as in (2), using $B,D$ for this exposure and $J_B$ for the fourth kernel on its complement, zero at deleted arguments. Then
$$
 \begin{aligned}
 M_e(a,z)&=\sum_{(u,v)} G(u,a)\mathbb E B(v,z),\\
 \partial_{J_e}J(a,z,w,b)&=\sum_{(u,v)}G(u,a)\mathbb E
 \left[J_B(v,z,w,b)+\sum_{\rm cyc} B(v,z)D(w,b)\right].
 \end{aligned} \tag{4}
$$
The cyclic sum rotates the three slots $z,w,b$. For a derivation, introduce a nonnegative field vector $h$ as couplings to a ghost spin. For the full graph and the complement write $\Phi_G,\Phi_B$ for the ratios of field to zero-field partition functions, with fields restricted to surviving vertices. Differentiating the field expectation of $\sigma_u\sigma_v$ in $h_a$ gives a covariance with the product of $\sigma_a$ and the ghost spin. By the connected formula for $J$ this covariance is the sum of the two disconnected crossed-pair weights. Exposing the pair $u,a$ in the first orientation leaves no occupied ghost edge on its component. Its interior weight is unchanged from zero field. The complementary pair partition functions contribute $\Phi_B(h)^2\partial_{h_v}\log\Phi_B(h)$ times their zero-field normalization, and the full normalizer contributes $\Phi_G(h)^{-2}$. The other orientation exchanges $u,v$. Thus the differentiated expectation equals
$$
 \sum_{(u,v)}G(u,a)\mathbb E
 \left[\left(\Phi_B(h)/\Phi_G(h)\right)^2\partial_{h_v}\log\Phi_B(h)\right].
$$
The formula continues analytically near zero. The squared ratio is even, with value one and Hessian $-2D$. The remaining factor is odd, with first derivative $B$ and third derivative $-2J_B$. Taking one and three more derivatives gives (4). In particular $J$ is increasing in each coupling for site arguments. Weakening bonds or deleting sites can only decrease $G,J$ entrywise. Deleted slots are interpreted as zero. This monotonicity is the fourth-order case of the theorem of [Camia, Jiang and Newman, with their correction](https://arxiv.org/abs/2611.09151). The direct response derivation here follows [Huang, Lemma 8.1](https://hexagonmath.org/pdf/2612.01421v1#page=16) and [Wang, Section 6](https://hexagonmath.org/pdf/2612.02303v2#page=20).

Differentiate $J(a,z,z,w)=G(a,z)G(z,w)$. In (4) combine $J_B(v,z,z,w)$ with one of the two terms $B(v,z)D(z,w)$ and cancel the contribution $M_e(a,z)G(z,w)$. The remaining equality is
$$
 \sum_{(u,v)}G(u,a)\mathbb E
 [B(v,z)D(z,w)+B(v,w)1_{\{z\in C_{ua}\}}]=G(a,z)M_e(z,w).
 \tag{5}
$$

## A sequence with a small fourth cumulant

In the next sections let $R\to\infty$ through integers and allow $\beta<\beta_c$ to vary with $R$, assuming $R/r\to0$. Thus $\beta\to\beta_c$ since susceptibility is bounded on each compact subcritical interval and $r$ is bounded there by summable domination. Use $X=X_R$, $N=R^3$, $g=X/N$ and write $\bar G,\bar J$ for the full infinite-volume kernels at this same $\beta$. Suppose some quartet of diameter at most $20R$ has $\bar J=o(g^2)$. We will prove
$$
 X_{2R}/X_R\longrightarrow4 . \tag{6}
$$
We use only a fixed number of rescaled boxes at any one step. Since $R/r\to0$, all fixed multiples lie inside the preliminary growth window eventually.

Translate the quartet into $\Lambda_{20R}$. For each fixed $L\ge 25$ put $V=\Lambda_{LR}$, $Y=1_V$. On $V^2$ the truncated convolution kernel $k(x)=1_{\{|x|\le 2LR\}}\bar G(x)/X$ satisfies
$$
 k(i-j)\ge c_L/N,\quad \|k\|_1\le C_L,\quad
 k(x)\le C_L R^{-1-\gamma}(1+|x|)^{-2+\gamma},\quad
 \|k\|_{3/2}\le C_L/R .
$$
The pointwise upper bound uses $\bar G(x)\lesssim X_{|x|}/|x|^3$ away from zero and the lower relative growth bound. At zero use $X\gtrsim R^{1+\gamma}$. For the last norm sum the $3/2$ power on shells, using $\sum_{j\le2LR} j^{-1+3\gamma/2}\lesssim_L R^{3\gamma/2}$. In particular $\|k*k*k\|_\infty\le C_L/N$ by Young's inequality.

Let $U$ be uniform on $V$. For any probability tests $A_i$ supported in $V$, (3) at $b=U\otimes U$ has energy at most $C_L g^6$. Indeed each of the two factors obtained after separating the two pairs is bounded by $2X^3\|k*k*k\|_\infty/|V|^2\lesssim_L g^3$ after expanding the tests. Each $p_i$ dominates $c_Lg$ on $V$. Consequently $\bar J=o(g^2)$ for the four given tests implies the same after replacing slots one and four by $U$. Permute slots and apply this twice to the indicated quartet. We conclude $\bar J(Y,Y,Y,Y)=o(N^2 X^2)$.

Translation now gives $\sup_{i\in V}\bar J(i,Y,Y,Y)=o(N X^2)$. Sum the translates by all vectors of $\Lambda_R$, enlarging the other three test sets to $\Lambda_{(L+1)R}$ and using the preceding bound there. No tuple is counted twice because the translated first coordinate determines the translation. Thus
$$
 \zeta=\sup_{i\in V} X^{-3}\sum_{l\in V}\bar G(i,l)\bar J(i,l,Y,Y)=o(1).
 \tag{7}
$$
For $|l-i|\ge\rho R$ use $\bar G(i,l)\le C_\rho X/N$ and the preceding row estimate. In the remaining part use $\bar J(i,l,Y,Y)\le\bar G(i,Y)\bar G(l,Y)\lesssim_L X^2$, then $X_{\lfloor\rho R\rfloor}/X\lesssim\rho^{1+\gamma}$ for fixed $\rho>0$. Send $\rho$ to zero after taking the sequence limit.

## A cut and two marked components

Work in a finite symmetric free cube of radius $m>LR$ and multiply every coupling crossing from first coordinate $-1$ to $0$ by $\lambda\in[0,1]$. Write $G$ for the current pair matrix, $G^0,G^1$ for its extremes and $\Delta G=G^1-G^0$. In statements involving $m$ all vanishing errors mean a vanishing upper limit as $R\to\infty$ after taking the upper limit as $m\to\infty$ for each fixed $R,\beta$. Constants may depend on $L$. Fix an observation set $S\subset V$ with $z_1\ge hR$ throughout and its $hR/2$ neighborhood contained in $V$, for fixed $h>0$.

Define a positive measure $\nu$ by integrating over $0\le\lambda\le1$, summing over both orientations $(u,v)$ of every cut bond and over $a,z\in V$. The weight for these variables and successive exposures $C=C_{ua}$ and $C'=C_{vz}$ in the complement of $C$ is
$$
 \frac{\beta}{NX}\,G(u,a)\,d\Pr^{ua,0}(C)\,B(v,z)\,d\Pr_B^{vz,0}(C')\,d\lambda .
$$
Terms with absent sources have weight zero. This measure is unchanged by interchanging $(u,a,C)$ and $(v,z,C')$. For fixed disjoint components the two internal connected weights multiply the square of the vacuum partition function on the remaining graph divided by $Z^2$. All bonds leaving each exposed component are vacant. By (4) the $(a,z)$ marginal is $\Delta G(a,z)/(NX)$. The total mass is bounded and each $z$ has mass $O(1/N)$.

Put $l(w)=D(w,Y)/X$, $p(w)=B(w,Y)/X$. Both are bounded and nonnegative. Integrating the $B(v,z)D(w,b)$ term of (4) and summing over $a,b\in V$ gives
$$
 \int 1_{\{z=i\}}l(w)\,d\nu
 \le\bar J(Y,i,w,Y)/(NX^2).
$$
Multiplying by $\bar G(i,w)/X$, summing and using (7) yields
$$
 \int\sum_{w\in V}k(z-w)l(w)\,d\nu\le C\zeta .
 \tag{8}
$$
Also, integrating (5) and using $G(Y,i)\le C X$ gives
$$
 \int 1_{\{z=i\}}D(i,w)\,d\nu\le C\Delta G(i,w)/N. \tag{9}
$$

We need $\int 1_{\{z\in S\}}l(z)\,d\nu=o(1)$ despite the dependence of $z$ on the first deletion. Hold the orientation, parameter, $a,C$ fixed. The endpoint $z$ then has weights $B(v,z)/B(v,Y)$ when the denominator is positive. With conditional expectation $\mathbb E_*$, put $Z_*=X^{-1}\sum_{w\in C'\cap V}l(w)$. By (2),
$$
 \begin{aligned}
 \mathbb E_*Z_*&=\frac{\sum_w B(v,w)l(w)B(w,Y)}{X B(v,Y)}
 =\mathbb E_*[l(z)p(z)],\\
 \mathbb E_*Z_*^2
 &\le\frac{2\sum_{w,y\in V}B(v,w)l(w)B(w,y)l(y)B(y,Y)}
 {X^2 B(v,Y)}\\
 &\le C\mathbb E_*\sum_{y\in V}k(z-y)l(y).
 \end{aligned}
$$
The last step bounds $l(w)$ and $B(y,Y)/X$ by constants. By (8) and Cauchy-Schwarz, $\int l(z)p(z)\,d\nu\lesssim\sqrt\zeta$.

For $z\in S$ and $|z-w|\le\rho R$ with $0<\rho<h/4$, reflection $\theta$ in layer zero gives $\Delta G(z,w)\le G^1(z,\theta w)\lesssim_h g$. Indeed in the full cube condition on the plane. The conditional covariance is bounded by the free one in the strict positive half by Ding, Song and Sun, hence by $G^0(z,w)$. The expectation of the product of conditional means equals the reflected correlation by conditional independence. For each fixed $R$ take $m$ large enough that the full row sum over these neighbors is at least $X_{\lfloor\rho R\rfloor}/2$ for every such $z$. By the preliminary quadratic growth bound the row sum for $G\ge G^0$ divided by $X$ is then at least $c\rho^2-C_h\rho^3$. Multiply by $1_{\{z\in S\}}l(z)$ and integrate. For $G=B+D$ the first part costs at most $\int l(z)p(z)\,d\nu$ and the second at most $C_h\rho^3$ by (9), summing over $O_L(N)$ possible $z$ and $O(\rho^3 N)$ neighbors for large $R$. Divide by $c\rho^2-C_h\rho^3$ for small fixed $\rho$, take the ordered limits and then let $\rho$ decrease to zero. This proves
$$
 \int 1_{\{z\in S\}}l(z)\,d\nu=o(1). \tag{10}
$$

## Noisy observations via component removal

For any weakened or depleted graph in the cube let $B$ now denote its zero-extended pair matrix. Unless needed as an exterior row, matrices are restricted to $V$. Write $E$ for diagonal restriction to $S$. For $t>0$ set
$$
 P_t(B)=B(I+(t/X)E B)^{-1}.
$$
The inverse exists since the block on $S$ is positive definite and the complement block is the identity, with one off-diagonal block zero. The normal equations show
$$
 P_t(B)(f,f)=\min_{\operatorname{supp} b\subset S}
 \left[B(f-b,f-b)+(X/t)\|b\|_2^2\right],
 \qquad b=(t/X)E P_t(B)f .
$$
Thus $0\preceq P_t(B)\preceq B$ as quadratic forms. For any site $v$ in the cube use the extension $(P_t(B)f)_v=B(v,f-(t/X)E P_t(B)f)$.

For fixed $t$, uniformly over the indicated graphs,
$$
 |P_t(B)(i,j)|/X\le C_{L,t}k(i-j)\qquad (i,j\in V). \tag{11}
$$
Write $A=B/X$, $Q=P_t(B)/X$. The resolvent identity on both sides gives $Q=A-tAEA+t^2AEQEA$. In each term of $(AEA)(i,j)$ one displacement is at least $|i-j|/2$, so that kernel is at most $C_L k(i-j)$ by axial comparison, fixed-ratio growth and the shell estimates. Sum the other using $\|k\|_1$. The final matrix lies between zero and $AEAEA$ in quadratic-form order. Its diagonal is bounded by $(k*k*k)(0)\le C_L/N$, hence every entry by the same bound in absolute value. Use $k(i-j)\ge c_L/N$.

Starting at $B$, run clocks of rate $1/X$ at each site of $S$. At a ring remove the component of that site in a pair of independent vacuum currents of the remaining graph. Ignore a ring at an absent site. Let $B_s$ denote the remaining covariance after time $s$. Exposing a component leaves two independent vacuum currents off it, so one may equivalently remove all components of a single original pair meeting the clock sites. For any $v,z$,
$$
 \mathbb E B_t(v,z)= B(v,z)\mathbb E_B^{vz,0}
 \exp(-t|C_{vz}\cap S|/X).
 \tag{12}
$$
Indeed for fixed clock sites expose their components and replace one vacuum sum on the complement by a $vz$ sum. This counts exactly marked components avoiding those sites. Averaging gives (12).

Write $A$ now for the unscaled pair matrix before one ring at $l$, $D_l$ for its random decrease, $\mathbb E_l$ for averaging this jump. We have
$$
 \mathbb E_l D_l(i,a)=A(i,l)A(l,a),\qquad
 \mathbb E_l[(D_lY)_i^2]\le A(i,l)J_A(i,l,Y,Y).
 \tag{13}
$$
The first follows from (2) and avoidance of a single site as in (12). For the second, the weight of a marked $ab$ component visiting $i$ but avoiding $l$ is
$\mathbb E_l[(A-D_l)(a,i)(A-D_l)(i,b)]$ by exposing the vacuum component at $l$ first. Subtract this from $A(a,i)A(i,b)$ and use the first formula of (13). Comparing with the last line of (2) gives
$$
 \mathbb E_l[D_l(i,a)D_l(i,b)]
 =A(a,b)\mathbb E_A^{ab,0}\big[(A(i,l)-A_{\rm rem}(i,l))^2\big],
$$
where $A_{\rm rem}$ denotes the matrix after removing $C_{ab}$. Bound the square by $A(i,l)$ times the difference and apply (2). Sum against $Y_aY_b$. An absent label contributes zero.

For $|f|\le Y$ and fixed $t$, we claim for every row, including outside $V$,
$$
 \left|\mathbb E(B_t f)_v-(P_t(B)f)_v\right|
 \le C_{L,t}\sqrt\zeta\, B(v,Y). \tag{14}
$$
On $V$ put $Q=P_t(B)/X$, $L_s=B_s/X$, $b_s=f-(t-s)EQ f$, and $e_s=L_s b_s-Q f$ for $0\le s\le t$. Then $e_0=0$ and $|b_s|\le C_{L,t}Y$ by (11). From (13) the drift of $L_s$ is $-L_s E L_s$, so the drift of $e_s$ is $-L_s E e_s$. The generator of this finite jump chain gives for $m_i(s)=\mathbb E e_s(i)^2$
$$
 m_i'(s)=-2\sum_{l\in S}\mathbb E[e_s(i)L_s(i,l)e_s(l)]
 +X^{-3}\sum_{l\in S}\mathbb E\mathbb E_l[(D_l b_s)_i^2].
$$
The first term is bounded in absolute value by $C_L\max_j m_j(s)$ using $0\le L_s(i,l)\le k(i-l)$ and Cauchy-Schwarz. The second is at most $C_{L,t}\zeta$ by (13), nonnegativity of $D_l$, (4) and (7). Integrate, take the maximum and apply Gronwall to get $\sup_{i,s}m_i(s)\le C_{L,t}\zeta$. Extend $e_s(v)$ outside $V$ by the same row formula. The derivative of its mean is $-X^{-1}\sum_{l\in S}\mathbb E[B_s(v,l)e_s(l)]$. Since $B_s(v,l)\le B(v,l)$, integrate and use the second moments on $V$ alone to obtain (14), also for the interior rows.

## The sign after restoring a cut

For $0\le f\le Y$ supported in $x_1<0$ we prove
$$
 P_t(G^1)(f,f)\ge G^0(f,f)-o(NX). \tag{15}
$$
At the cut the noise prediction costs $G^0(f,f)$ by disconnection. At each interpolation value set $W=f-(t/X)E P_t(G)f$ and $q_a(C)=f_a\exp(-t|C\cap S|/X)$. The derivative of the minimum with respect to a cut bond is $M_e(W,W)$. By (4) its integrated change divided by $NX$ is $\int W_a W_z\,d\nu$. Compare this with $\int q_a(C)q_z(C')\,d\nu\ge0$. By symmetry the difference is
$$
 \int [W_a+q_a(C)][W_z-q_z(C')]\,d\nu.
$$
The first bracket is bounded by (11) and fixed given the first exposure and the orientation, parameter and $a$. Write $B$ for the covariance after that exposure. In the second bracket replace $W_z$ by $W_z^B$ formed using $B$. The identity
$$
 P_t(G)-P_t(B)
 =(I-(t/X)P_t(B)E)D(I-(t/X)E P_t(G))
$$
and (11) bound the cost pointwise by $C_{L,t}1_{\{z\in S\}}[l(z)+\sum_w k(z-w)l(w)]$. Its integral vanishes by (8) and (10). Finally the unnormalized sum of $W_z^B$ against $B(v,z)$ is $(P_t(B)f)_v$. For $q_z(C')$ the analogous sum after averaging the second exposure is $\mathbb E(B_tf)_v$ by (12). Their difference is bounded by (14). Its factor $B(v,Y)$ precisely restores the total conditional weight in $\nu$. This proves (15).

## Taking a rescaled limit

Resume the subcritical sequence that led to (7). Recall the full transform $F$ at the current temperature. On the central period $[-\pi R,\pi R]^3$ put $W_R(p)=F(p/R)/X$. The spectral comparisons and the growth estimates give, for $p\ne0$,
$$
 c\min(1,|p|^{-2})\le W_R(p)\le C\max(1,|p|^{-2}).
$$
For $|p|\ge1$ the upper bound improves to $C|p|^{-1-\gamma}$, uniformly to the edge of the period. For $1\le |p|\le R$ compare the masses at $R/|p|$ and $R$ with rounding. Beyond this range $F(p/R)$ is bounded and $X\gtrsim R^{1+\gamma}$. For each fixed $0<|p|<1$ the lower bound improves eventually to $c|p|^{-1-\gamma}$ by growth through $R/|p|$, since $R/r\to0$.

After passing to a subsequence we have locally uniform convergence off zero to a continuous positive function $W$. Here are the compactness details. The one-coordinate mixture above bounds the logarithmic derivative of $F$ in that coordinate by $C/|q_i|$ when $0<|q_i|\le\pi$, by differentiating each denominator. Thus in rescaled variables the functions are equicontinuous along any coordinate with component bounded away from zero. Near a point with a vanishing coordinate $i$, choose a coordinate $j$ bounded away from zero. The two tilted mixtures in the directions $e_i\pm e_j$ have the same derivative bounds in the sum and difference variables, both bounded away from zero locally. The second tilted mixture follows by coordinate sign reversal. The shift by $\pi(e_i+e_j)$ contributes only $O(1/X)$ on the rescaled compact set because its original frequencies are bounded away from the origin. Two short diagonal steps thus bound a change along $i$ by a constant times the step length plus $O(1/X)$. Finite covers of compact annuli, $X\to\infty$ and diagonal extraction give the assertion. Symmetries pass to $W$.

Use Fourier transform $\widehat f(p)=\int e^{-ip\cdot x}f(x)\,dx$ in the continuum and $d^*p=dp/(2\pi)^j$ on $\mathbb R^j$. For $p=(s,k)$ define
$$
 K(k)=\int W(s,k)\,d^*s,\qquad
 M_f(k)=\int W(s,k)\widehat f(s,k)\,d^*s.
$$
For $k\ne0$ these are well defined for smooth compact tests, and $K(k)\lesssim |k|^{-1}$ near zero and $\lesssim |k|^{-\gamma}$ at infinity. Denote the covariance norm by $\|f\|_W^2=\int W|\widehat f|^2\,d^*p$.

For a smooth compact test $f$ take $f_R(v)=f(v/R)$. Write $\mathcal P^i$ for the residual covariance after exact prediction from layer zero at the cut and restored endpoints $i=0,1$ in the finite cube. We claim
$$
 \lim_R\lim_m\frac{\mathcal P^1(f_R,f_R)}{NX}
 =\mathcal Q(f,f)=\|f\|_W^2-\int\frac{|M_f(k)|^2}{K(k)}\,d^*k .
 \tag{16}
$$
Indeed pass first to the infinite lattice at fixed subcritical $\beta,R$ using the earlier strong convergence of plane inverses. The transform of the lattice test at $p/R$ divided by $N$ is
$\widehat f_R^*(p)=N^{-1}\sum_v f(v/R)e^{-ip\cdot v/R}$.
It converges to $\widehat f$ and is bounded by $C_j(1+|p|)^{-j}$ on the central period for arbitrary $j$. For the latter bound take repeated differences in a coordinate of largest frequency, whose multiplier has modulus at least $c|p|/R$, and use the bounds on the derivatives of $f$. At frequencies of magnitude below one use the direct bound on the sum. An arbitrary plane predictor contributes a transverse transform only, divided by $N$ in these units. All square-integrable transverse transforms on this period are allowed since plane convolution is bounded and bounded below at fixed $\beta$. Parseval and minimization at each $k$ give exactly the right side of (16) at finite period with $W_R,\widehat f_R^*$ in place of $W,\widehat f$. The factor $NX$ follows from the square of $N$ and the Jacobian $R^{-3}$. The longitudinal projection integrand is bounded by the unprojected cost integrated along $s$, by Cauchy-Schwarz. The bounds on $W_R$ and rapid decay give an integrable majorant, including the singularity of order two near the origin in three dimensions. Dominated convergence gives (16), its polarization and the unprojected limit.

Equivalently
$$
 \mathcal Q(f,f)=\inf_{d\in C_c^\infty(\mathbb R^2)}
 \|f-\delta_0\otimes d\|_W^2 .
$$
The optimal transverse transform is $M_f/K$, square integrable against $K\,d^*k$. Transforms of compact smooth tests are dense there. Truncate away from zero and infinity, approximate by smooth functions on annuli, invert and then cut off the Schwartz functions in space. Rapid convergence of their transforms and the displayed bounds on $K$ justify this last approximation. Real tests suffice by conjugate symmetry. Each plane test is approximated in the covariance norm from the positive side by
$b_h(x)=h^{-1}\rho(x_1/h)d(x_2,x_3)$
for a smooth probability density $\rho$ supported in $(1,2)$. The transform gains the bounded factor $\widehat\rho(hs)$ tending to one.

## From the cut to a single decay rate

The finite exact prediction argument gives $\mathcal A=\mathcal P^0-\mathcal P^1\succeq0$. Take nonnegative smooth $f$ supported in the open negative half-space and compactly supported smooth real $b$ in the open positive half-space. Assume $f$ has compact support and rescale to $f\le1$ by homogeneity. Choose $S$ containing the support of $b_R$ with positive rescaled separation and then $L$ sufficiently large. The preceding estimates for (7) hold for every such fixed $L$. Since $\mathcal P^0(f_R,f_R)=G^0(f_R,f_R)$, (15) and the trial predictor $b_R$ yield
$$
 0\le\limsup_R\limsup_m \frac{\mathcal A(f_R,f_R)}{NX}
 \le\|f-b\|_W^2+t^{-1}\int b^2-\mathcal Q(f,f).
$$
First send $t$ to infinity at fixed $b$. Then take the approximants $b_h$ above, send $h$ to zero and minimize over $d$. The left side is independent of these choices and hence is zero. For a smooth compact test $\psi$ on the positive side, $\mathcal A(\psi_R,\psi_R)$ is at most $G^1(|\psi_R|,|\psi_R|)\lesssim_\psi NX$ by row sums. Cauchy-Schwarz for $\mathcal A$, disconnection at the cut, and (16) imply
$$
 \mathcal Q(f,\psi)=0 .
$$
Any compact smooth left test is the difference of two nonnegative ones on that side by using a smooth majorant. Thus the identity holds for arbitrary opposite tests, on the same spectral subsequence.

For $k\ne0$ put $K_z(k)=\int e^{isz}W(s,k)\,d^*s$. Approximate plane tests at layers $-a,b$ with $a,b>0$ by smooth tests on opposite sides. Substituting in the polarized (16) gives
$$
 K_{a+b}(k)=K_a(k)K_b(k)/K(k).
$$
Indeed the difference integrates to zero against products of a transverse transform and a conjugated transverse transform. It is continuous away from zero by dominated convergence, bounded by $2K$ in magnitude and thus testable against arbitrary Schwartz transforms by spatial cutoff and complexification. Localizing their transforms in a ball away from zero gives the identity pointwise.

At fixed $k$, $K_z/K$ is continuous and real by symmetry in $s$, equals one at zero and tends to zero at infinity by integrability. The multiplicative relation forces positivity by repeated halving, then the continuous additive equation for the logarithm gives $K_z/K=e^{-m(k)|z|}$ with $m(k)>0$. Fourier inversion now gives
$$
 W(s,k)=\frac{2m(k)K(k)}{s^2+m(k)^2}.
$$
By permutation invariance, $1/W$ is separately affine in the three squared coordinates on the positive octant. Interpolating at two fixed positive values of each squared coordinate makes it a single multiaffine polynomial in those variables. The bound $1/W(p)\lesssim |p|^2$ at infinity along every positive ray eliminates degrees above two in $p$. The lower growth of $W$ near zero eliminates the constant term. Symmetry thus gives $W(p)=c/\|p\|_2^2$ for $p\ne0$, $c>0$.

Whenever the Fourier limit has this form,
$$
 X^{-1}\sum_v\bar G(v)\delta_{v/R}\ \longrightarrow\
 \frac{c\,dx}{4\pi\|x\|_2} \tag{17}
$$
vaguely. For a smooth compact test integrate its scaled discrete transform against $W_R$ on the central period and apply the same domination as for (16). The limiting transform is the Newtonian kernel, as follows by integrating the Gaussian Fourier identity against $\exp(-t\|p\|_2^2)$ in $t>0$, using $\int_0^\infty e^{-t\|p\|_2^2}dt=\|p\|_2^{-2}$. Positive measures and smooth majorants give locally bounded mass and extend convergence to continuous compact tests. Boundaries of the cubes of radii one and two have zero limiting mass. The unit cube has limiting mass one and dilation by two multiplies mass by four. Every extracted spectral limit from the small-cumulant hypothesis has this property, proving (6).

## Stopping and transporting the estimate

Fix $\alpha=7/4$. There exist $\delta>0$, $s_0$ and $c>0$ such that below criticality, for dyadic $s\ge s_0$ with $s\le\delta r$,
$$
 X_{2s}\le2^\alpha X_s
 \quad\Longrightarrow\quad
 J(A_1,A_2,A_3,A_4)\ge c g_s^2
 \quad\text{for every quartet of diameter at most }20s .
 \tag{18}
$$
Otherwise choose violations with $\delta\downarrow0$, $s_0\to\infty$ and $c\downarrow0$. They give a sequence as in (6), contradicting $2^\alpha<4$. This uniformity is why the sequence argument was performed below criticality.

Fix $A,K\ge1$ and a large integer $R\le Ar$ near criticality. Choose the largest dyadic $s\le\min(R,\delta r)$, which satisfies $c_{A,\delta}R\le s\le R$ after taking $\delta\le1$. Enlarge the allowed diameter constant to $K'=K/c_{A,\delta}$ and work at scale $s$, with $g_s\asymp_{A,\delta}g_R$. Starting at $s$ take successive dyadic halves down to $s_0$. Stop at the first scale $t$ with the premise of (18). If none exists put $t=1$ and use a singleton test below. For dyadic $t\le j\le s$,
$$
 X_j/X_s\lesssim(j/s)^\alpha.
$$
Indeed the failed tests multiply from $j$ up to $s/2$ when $j>t$ is above threshold. At a stopping $t<s$ use $X_t\le X_{2t}$, losing one factor. Any bounded range below threshold costs only another fixed factor.

Translate the quartet into $\Lambda_{K's}$. Select centers $m$ in a cube of side $s$ near $(K'+5)s e_1$, with $M\asymp s^3$ centers. Use $U_m$ uniform on $m+\Lambda_t$ for a genuine stop and the point mass at $m$ otherwise. All points of every support are at distance comparable to $s$ from every mark. The preliminary shell bounds, with constants depending on fixed enlarged windows, and (18) give for $u$ on that support
$$
 G(A_i,u)\asymp g_s,\qquad G(U_m,u)\lesssim g_t,\qquad
 J(U_m,U_m,U_m,U_m)\gtrsim g_t^2.
$$
The second estimate uses a row sum through $2t$. In the default case $J(m,m,m,m)=1$ and $1\le X_1\le27$. Apply (3) to slots $(A_2,U_m,U_m,A_3)$ with $b=U_m\otimes U_m$. The quantity before squaring dominates $c g_s^2 g_t^2$. Its energy is at most $C g_s^2 g_t^4$, using the row bounds and two averaged edges. It follows that $J(A_2,U_m,A_3,U_m)\gtrsim g_s^2$.

Apply (3) to the original quartet with $b=\sum_m U_m\otimes U_m$. The left side is at least $c M^2 g_s^8$. The energy is at most $C g_s^4\sum_{m,n}G(U_m,U_n)^2$. For fixed $m$, centers within $4t$ contribute at most $C t^3 g_t^2$ by a row sum through $6t$. Each remaining dyadic shell of radius $j\ge4t$ contributes at most
$$
 C j^3g_j^2=C s^3g_s^2(X_j/X_s)^2(s/j)^3
 \lesssim s^3 g_s^2(j/s)^{2\alpha-3}
$$
by separation and the failed tests. The same numerical estimate applies at $j=t$ to the near part. Since $2\alpha-3>0$, the energy is at most $C M^2 g_s^6$. This proves $J\gtrsim g_s^2\gtrsim_{A,K} g_R^2$. The argument applies when $R$ is large enough that the first tested scale exceeds $s_0$.

For bounded $R$ and inverse temperatures bounded below by a positive constant, path comparison gives a uniform positive bound on all correlations within the fixed diameter. In (3) take both observations at the first mark. The left side is the square of the product of four correlations to that mark by the repeated-label identity. The energy is at most eight. This gives a uniform positive lower bound for $J$, and $g_R\le27$. At criticality pass from below with each fixed $R$ and quartet. Each even spin expectation is a supremum over finite free boxes of continuous increasing functions of $\beta$ by Griffiths, hence is left continuous. At remaining temperatures $\beta\le\beta_0<\beta_c$, $X_R\le\chi/2$ implies $\chi\ge2$ and $\chi-X_R\ge1$. The first condition keeps $\beta$ away from zero by dominated convergence at zero (conditioning at the origin bounds every off-origin pair from it by $\tanh(6\beta)$), and the second bounds $R$ by the summable tail at $\beta_0$. Near criticality the half-mass condition implies $R\le r$ because single-path positivity makes the box masses strictly increasing. This completes the interior comparison.

## Four points with unequal separations

We give the temperature range of the critical comparison in [Wang, Theorem B(ii)](https://hexagonmath.org/pdf/2612.02303v2#page=31) and [Chang, Liu, Ma and Xu, Theorem 2.12](https://hexagonmath.org/pdf/2612.02172v1#page=10). For any fixed $A\ge1$, near criticality including the endpoint, suppose the diameter of the four sites is at most $Ar$. Then
$$
 J(x_1,x_2,x_3,x_4)\asymp_A
 \min_{ij|kl}G(x_i,x_j)G(x_k,x_l).
$$
The upper bound follows by switching. Label a closest pair $x_1,x_2$, and order the other two sites by nondecreasing distance from $x_1$. Put $s=\max(1,|x_3-x_1|)$ and $t=\max(1,|x_4-x_1|)$. The product for $13|24$ is at most $C g_s g_t$. Indeed $|x_4-x_2|\ge |x_4-x_1|/2$ by the triangle inequality and minimality of the first pair. Bounded distances use $g_1\ge1$.

Choose the sign of each coordinate to direct a box away from $x_4$, with either sign at a tie. Use the uniform probability $U$ on the translate by $x_1$ of the product of the signed integer intervals $[3s,4s]$. Every site there has distance between $2s$ and $5s$ from each of $x_1,x_2,x_3$, and between $t$ and $5t$ from $x_4$. Thus on the box $p_1,p_2,p_3\asymp_A g_s$ and $p_4\asymp_A g_t$ by the preliminary estimates in fixed enlarged windows. Also $G(U,U)\lesssim g_s$ by summing a row. The interior comparison gives $J(x_2,u,x_3,v)\gtrsim_A g_s^2$ throughout the box for both $u,v$. In (3) use $b=U\otimes U$. Its left side is at least $c_A g_s^6g_t^2$, while the energy is at most $C_A g_s^3g_t G(U,U)^2\lesssim_A g_s^5g_t$. This proves the lower bound, including repeated sites.

## Ruling out a long quadratic interval

For $\beta<\beta_c$ write $a(t)=h(1/t)/t^2$ for $t\ge1$ with $h(q)=F(q,0,0)$. It is nonincreasing. It suffices to prove that there are a fixed dyadic $B>1$ and $\theta<1$ for which $a(Bt)\le\theta a(t)$ at every dyadic $t$ and every such temperature. Indeed, iterating through $\lfloor\log_B(v/u)\rfloor$ steps and using monotonicity gives $a(v)/a(u)\le\theta^{-1}(u/v)^{-\log_B\theta}$ for dyadic arguments. Use $X_t\asymp t^2a(t)$ there, round outward and if necessary decrease the positive exponent $-\log_B\theta$ to at most $1/2$. The result passes to criticality at each fixed pair of radii.

Suppose this contraction fails. For integers $n\to\infty$ choose subcritical temperatures and dyadic $t$ with $a(2^{2n}t)>(1-1/n)a(t)$. Put $R=2^n t$ and $M=h(1/R)$. Then $R\to\infty$, and for each fixed $s>0$,
$$
 h(s/R)/M\longrightarrow s^{-2}.
$$
Since $\chi\ge h(1/(2^nR))\ge(1-1/n)4^n M$ and $M\asymp X_R$, we have $\chi/X_R\to\infty$. Thus eventually $r>R$, and $\chi/2\le X_r\lesssim(r/R)^2 X_R$ forces $R/r\to0$. Consequently $X_R\gtrsim R^{1+\gamma}$ and $M\to\infty$. The compactness proof preceding (16) used no small-cumulant assumption. Along a subsequence the functions $F(p/R)/M$ therefore converge locally uniformly off zero to a positive continuous $W_*(p)$. Pass also to a limit of $M/X_R$ in a fixed positive compact interval.

We verify that the axis identity $W_*(s e_i)=s^{-2}$ determines this whole limit. Write $H=1/W_*$ off zero and $H(0)=0$. The normalized reciprocal at zero tends to zero by $\chi/M\to\infty$. Coordinate monotonicity gives $H(p)\ge|p|^2$ in maximum norm. For a coordinate or face diagonal unit direction $e$, and $b\perp e$, the function
$$
 z\longmapsto H(b+\sqrt z\,e)
$$
is concave on $z\ge0$. To verify this at the lattice level, a positive mixture $g(y)$ of $(a+c y)^{-1}$, $a>0,c\ge0$, has $g g''\ge 2(g')^2$ by Cauchy-Schwarz and hence a concave reciprocal for $y>0$. Apply to the spectral mixture with $y=2(1-\cos(s/R))$ along a coordinate or $2(1-\cos(\sqrt2 s/R))$ along a face diagonal, using $F^\sharp$ for the latter. Differentiation is justified away from zero since the derivatives up to order two are bounded by a fixed multiple of the integrand on compact positive intervals. Continuity at zero holds at fixed subcritical temperature. The shifted term divided by $M$ vanishes on compact sets by boundedness away from zero frequency in the original period. In the reciprocal chord inequality for fixed $0\le u<v<T$ the ratio of the differences of these $y$ values tends to $(v^2-u^2)/(T^2-u^2)$. Passing to the limit proves the claimed concavity, including chords with an endpoint at the origin.

For a coordinate direction use $H(b+Te)\ge T^2$ and send $T$ to infinity in that chord inequality. We obtain
$$
 H(b+ve)-H(b+ue)\ge v^2-u^2 .
$$
Increasing the absolute coordinates successively yields $H(p)\ge\|p\|_2^2$. Hence $H(b+Te)\ge T^2$ now also for face diagonals, so the same inequality holds along them. The excess $H(p)-\|p\|_2^2$ cannot decrease under these moves. After sign changes take two nonnegative coordinates, keep their sum fixed and increase their absolute difference until one coordinate is zero. This is an allowed face-diagonal move in the orthonormal sum and difference coordinates. At most two such moves reach an axis, where the excess vanishes. Thus $H(p)=\|p\|_2^2$ everywhere. By the argument for (17) the pair measures normalized by $X_R$ converge to a positive multiple of the Newtonian kernel.

## The line test

Here use $g=g_R$, $Y_1=0$, $Y_2=Re_1$, $Y_3=2Re_1$ and the rescaled function
$$
 D_R(x)=g^{-2}J(\lfloor Rx\rfloor,Y_1,Y_2,Y_3).
$$
Pairing the moving mark to the farthest fixed mark and the other two to each other gives
$$
 0\le D_R(x)\le C/(1+|x|).
$$
Indeed a separation $m\ge R$ gives $G\lesssim X_m/m^3\lesssim gR/m$ by quadratic growth, and the farthest distance is at least $R$ and comparable from below to $R(1+|x|)$. On the other hand the interior comparison already proved bounds $D_R$ below by a fixed positive constant on each fixed compact set along this sequence. Passing to a further subsequence we have a weak-star limit $D$ against compactly supported integrable tests, by boundedness and separability. It retains both bounds almost everywhere.

Take a real smooth compactly supported function $\varphi$ on $x_2>b>0$, let $f=-\Delta\varphi$, and reflect about the lattice plane nearest $Rb$ in that coordinate. Write $\theta_R$ for the lattice reflection, $\theta$ for the rescaled limiting one. With $\psi_v=g^{-1/2}\sigma_v$ put $T_R=N^{-1}\sum_v f(v/R)\psi_v$. Then
$$
 \lim_R\langle T_R\theta_R T_R\rangle
 =c'\iint\frac{f(x)f(y)}{\|x-\theta y\|_2}\,dx\,dy=0 .
$$
To see the convergence group by displacement and integrate
$N^{-1}\sum_v f(v/R) f((\theta_R v)/R+z)$
against the pair measure in (17). The bracket converges uniformly on common compact support by Riemann summation and an $O(1/R)$ plane rounding error. Here $N g=X_R$. The limit is zero by integration by parts in one test, because the other reflected support is separated and the kernel harmonic there.

For $V$ any one of $\psi_{Y_i}$ or their product, $\langle V\theta_R V\rangle$ is bounded uniformly. The six sites in the product case have mutual separation at least $c_b R$ for large $R$. The fifteen pairings bound the expectation before normalization by $C_b g^3$. The single-site case uses just one pair. Reflection positivity applies to $T_R$ and $\theta_R V$ on the same side. Cauchy-Schwarz gives $\langle T_R V\rangle\to0$. The other normalized pairs among the three fixed marks stay bounded. Applying this to the four-spin expectation and the three subtracted products shows $\int D_R f\to0$, since replacing the value of $f$ at a cell corner by its average costs $O(1/R)$ by the uniform bound. Thus $D$ is distributionally harmonic on $x_2>0$. Reflection and the same argument for $x_3$ give harmonicity in the other three open transverse half-spaces. Their union with the first covers the complement of the first axis, so a partition of unity gives harmonicity there.

For completeness that axis is removable here. For small $\eta>0$ use a smooth cutoff
$$
 \omega_\eta(x)=\rho\left(\frac{\log(\sqrt{x_2^2+x_3^2}/\eta^2)}
 {|\log\eta|}\right),
$$
where $\rho$ is zero up to zero and one from one onwards, extending the cutoff by zero on the axis. On any compact set the $L^1$ norm of its gradient is $O(\eta/|\log\eta|)$ and that of its Laplacian is $O(1/|\log\eta|)$. Indeed the radial derivatives in the two transverse coordinates give a gradient bounded by $C/(s|\log\eta|)$ and a Laplacian bounded by $C/(s^2|\log\eta|^2)$ for $\eta^2<s<\eta$, with $s$ the transverse radius. Test harmonicity against $\omega_\eta\varphi$ for any compact smooth $\varphi$ and use boundedness of $D$ to pass to the limit. Thus $D$ is harmonic throughout. Weyl's lemma and Liouville's theorem make it constant, and its decay forces zero. This contradicts the interior lower bound. The contraction follows and proves the asserted strict upper power.

## A quantitative window for comparing temperatures

Write $U_R=X_R(\beta_c)$, $q_R=U_R/R^3$, $\tau_R=(\beta_c-\beta)U_R$. Decrease the exponent $\epsilon$ above, if needed, to lie in $(0,1/2)$. We show for every $|x|=R\ge1$,
$$
 0\le \frac{G_{\beta_c}(x)-G_\beta(x)}{G_{\beta_c}(x)}
 \le C\min\left(1,\tau_R^{(1+\epsilon)/(2-\epsilon)}\right).
 \tag{19}
$$
Only the interior comparison at the critical temperature for the two-point function, the relative upper growth and elementary finite-volume bounds enter this step. With just the quadratic upper growth the same proof gives exponent $1/2$ by setting $\epsilon=0$.

First, for $x,y\in\Lambda_{L/2}$ and integer $L\ge2$, the critical free covariance in the finite cube satisfies
$$
 0\le G_{\beta_c}(x,y)-G^{\Lambda_L}_{\beta_c}(x,y)\le C q_L .
$$
To prove this, start with $\Lambda_L$ and enlarge one coordinate interval by reflecting it about an endpoint and adjoining the reflected copy. For each coordinate alternate the right and left endpoints on successive visits, starting on the right and cycling through the coordinates. At each step the enlarged free box is symmetric about the gluing plane. Condition on its spins. The covariance within the original strict half is bounded above by its zero-field free value by Ding, Song and Sun, hence by the original box covariance. The product of the conditional means averages to the enlarged correlation between $x$ and the reflection of $y$. Thus the increment is at most that reflected correlation. At the $j$-th extension of a given coordinate, counting from zero, the absolute position of the gluing plane is $d_j L$ where
$$
 d_0=1,\qquad d_{j+1}=2^{j+1}-d_j,\qquad
 d_j=(2^{j+1}+(-1)^j)/3 .
$$
The recurrence follows because the interval has length $2^{j+1}L$ just before the extension and the next plane is its opposite endpoint. In particular $d_j\ge1$ and $d_j\ge2^{j-1}$. The reflected separation is at least $(2d_j-1)L\ge d_jL$. By the axial bound and strict upper growth the cost is at most $C q_L d_j^{-1-\epsilon}$. The series is summable, and the boxes exhaust the lattice because both endpoints diverge in each coordinate.

Second, for $|x|=R$, $L\ge2R$ and $0\le b\le\beta_c$, differentiating the two-spin expectation in this finite cube and applying the pairing inequality yields
$$
 0\le \partial_b G^{\Lambda_L}_b(0,x)
 \le\sum_{u,v\in\Lambda_L,\,u\sim v}^{\rm ordered}
 G_{\beta_c}(u)G_{\beta_c}(x-v)
 \le C U_R q_R (L/R)^{1-2\epsilon}.
$$
Indeed the product of the two original pair expectations cancels from the covariance, leaving the two crossed products per bond. For $|u|\le4R$ one of $|u|,|x-v|$ is at least $(R-1)/2$, giving a factor at most $C q_R$ by fixed-ratio comparison, also for bounded $R$ after adjusting $C$. Summing the other with bounded multiplicity costs $C U_R$. On shells $j<|u|\le2j$ for $j=4R,8R,\ldots$ both distances are at least $j/2$. The cost there is bounded by
$$
 C j^3 q_j^2\le C U_R q_R(j/R)^{1-2\epsilon}.
$$
The positive power permits summation up to $L$.

By domain monotonicity $G_\beta(x)\ge G^{\Lambda_L}_\beta(0,x)$. Combine the finite-volume error at criticality and the integrated derivative. Divide by $G_{\beta_c}(x)\gtrsim q_R$ and use $q_L/q_R\lesssim(R/L)^{1+\epsilon}$. The resulting upper bound is
$$
 C\left[(R/L)^{1+\epsilon}+\tau_R(L/R)^{1-2\epsilon}\right].
$$
For $0<\tau_R\le1$ take $L=\lceil 2R\,\tau_R^{-1/(2-\epsilon)}\rceil$. The two other cases $\tau_R=0$ and $\tau_R>1$ are immediate. This proves (19).

Fix a small $a>0$ so that the right side of (19) is at most $1/2$ for $\tau_R\le a$. For $\beta<\beta_c$ sufficiently close to criticality define $N_\beta$ as the largest integer $R\ge1$ for which $\tau_R\le a$. It is finite by divergence of critical susceptibility, tends to infinity as $\beta\uparrow\beta_c$, and $U_{N_\beta}\asymp(\beta_c-\beta)^{-1}$ by the comparison of adjacent critical masses. For every fixed $K\ge1$,
$$
 G_\beta(x)\asymp_K G_{\beta_c}(x),\qquad
 X_R(\beta)\asymp_K U_R
 \qquad (|x|,R\le K N_\beta).
 \tag{20}
$$
Up to $N_\beta$ this follows directly from (19). For $m=N_\beta$ and $l=\lfloor m/2\rfloor$ the axial values at $m,l$ are both comparable to $q_m$. Log-convexity therefore gives $b_{\lceil3Km\rceil}\gtrsim_K q_m$ by extrapolating their log secant. This bounds all points in the enlarged cube from below. For $m\le|x|\le Km$ the critical value is at most $C q_m$. Summing proves the box comparison.

Since $\chi\ge X_{N_\beta}(\beta)\gtrsim U_{N_\beta}$, the preliminary relative lower growth for $U$ gives $r\ge c N_\beta$ by choosing a sufficiently small fixed fraction of $N_\beta$. In particular
$$
 r\gtrsim N_\beta\gtrsim(\beta_c-\beta)^{-1/(2-\epsilon)}.
$$
The second inequality uses $U_R\lesssim R^{2-\epsilon}$. No comparison $r\lesssim N_\beta$ follows here.

## Positive prediction and visits below criticality

The following argument proves the needed reverse estimate directly in the temperature at which the bubble is measured. It adapts [Huang, Sections 3.1, 4.3.1 and 5.1](https://hexagonmath.org/pdf/2612.02399v2#page=35), whose preprint credits OpenAI language models including Codex and is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

**Positive prediction.** Let $D$ be a finite ferromagnetic graph without field, write $G_D$ for its pair matrix, and let $T$ be any subset of sites. Let $U$ be a nonnegative vector and extend $G_{D-T}$ by zero on deleted arguments. We claim
$$
 0\le G_D(U,U)-G_{D-T}(U,U)
 \le \sup_{\lambda\ge0,\ \operatorname{supp}\lambda\subset T,\ \lambda\ne0}
 \frac{G_D(U,\lambda)^2}{G_D(\lambda,\lambda)}.
$$
Use zero for an empty supremum. Griffiths gives the lower bound. Vary each bond incident to $T$ between zero and its original strength, writing $j$ for this vector. Minimize the variance $V(j)$ of $W=\sigma(U)-\sigma(\lambda)$ over nonnegative $\lambda$ supported on $T$, allowing zero and writing $\sigma(f)=\sum_i f_i\sigma_i$. Strict positive definiteness uniformly on this compact rectangle gives bounded, unique minimizers continuous in $j$. For $h_i=\langle W\sigma_i\rangle$ we have $h_i\le0$ on $T$ and $\lambda_i h_i=0$ there. Comparing the values at the two minimizers for a coupling increment gives the envelope derivative
$$
 \partial_{j_{uv}} V=\operatorname{Cov}(W^2,\sigma_u\sigma_v)\le 2h_u h_v .
$$
Indeed the difference from $2h_u h_v$ is the second derivative at zero of the tilted spin covariance, nonpositive by Ding, Song and Sun as before.

Maximize $V(j)-\eta\sum_e j_e$ on the rectangle with $\eta>0$. At a maximizing point every positive variable bond has $\partial_{j_e}V\ge\eta$ by decreasing it. Thus each site with $\lambda_i>0$ is isolated and $h_i=0$ implies $U_i=\lambda_i$. All coefficients of $W$ are consequently nonnegative, so $h_i\ge0$ by Griffiths. This forces $h_i=0$ on $T$, excluding every positive variable bond. At the zero vector the predictor subtracts exactly the terms on $T$ and the minimum equals $G_{D-T}(U,U)$. Let $\eta$ tend to zero and minimize along each ray in $\lambda$ to obtain the claim.

**Two experiments.** Let $Q_D(v,T)$ denote the probability that the component of $v$ in two independent vacuum currents on $D$ meets $T$. Take $U$ uniform on the sites of $\Lambda_R$ inside a larger free cube $D$ containing $\Lambda_R$. Set $a_D=G_D(U,U)$ and $h_D(v)=G_D(U,v)$. Choose $x,y$ with probabilities $U_xU_yG_D(x,y)/a_D$, draw a single current with these sources, and let $T$ be the component of $x$ in this current alone, marked even if $x=y$. Then
$$
 \begin{aligned}
  2J_D(U,U,U,U)&\le 3a_D\,\mathbb E[a_D-G_{D-T}(U,U)],\\
  a_D\,\mathbb E Q_D(v,T)&\le 2h_D(v)^2 .
 \end{aligned}\tag{21}
$$
For four fixed labels and a pairing $1j|kl$, expose the single component with sources $1,j$. The exterior carries one vacuum current. Replacing that vacuum sum by a sum with sources $k,l$ counts exactly the configurations of a single four-source current in which the component of label one contains only labels $1,j$ among the marks. Their mass divided by the vacuum sum is $G_D(1,j)\mathbb E^{1j}G_{D-T}(k,l)$. The three events are disjoint, also when sites coincide since the marks are counted with multiplicity. Subtract the sum of their masses from the sum of the pairing products and average the four sites independently with law $U$. This gives the first inequality.

For the second, fix $T$ and use two graphs $D_0=D-T$ with deleted vertices isolated, $D_1=D$. For $v\notin T$ write $m_{ij}$ for the probability of missing $T$ from $v$ using independent vacuum currents on $D_i,D_j$. For a possible component $C\ni v$ avoiding $T$, the sum of the internal weights realizing a connected union on $C$ is the same $w_C$ for all four choices. Since no boundary edge of $C$ is occupied,
$$
 m_{ij}=\sum_C w_C\,\frac{Z_{D_i-C}}{Z_{D_i}}\frac{Z_{D_j-C}}{Z_{D_j}},
 \qquad m_{01}^2\le m_{00}m_{11}=m_{11}.
$$
Here $Z$ is the vacuum current sum. Hence $Q_D(v,T)=1-m_{11}\le2(1-m_{01})$, also for $v\in T$ with miss probabilities zero. In the single-current experiment the exterior conditioned on $T$ is precisely a vacuum on $D_0$. Adding a fresh vacuum on $D$ makes $1-m_{01}$ the conditional probability that $v$ belongs to the resulting marked component. By (2) its unconditional probability is $h_D(v)^2/a_D$. This proves (21). It also shows that the probability of $v\in T$ alone is at most $h_D(v)^2/a_D$.

## The reverse block estimate and the strict lower power

Fix $0<\beta<\beta_c$ and $R\ge1$. Let $D=\Lambda_m$ with $m$ tending to infinity. For the infinite-lattice quantities at this temperature define
$$
 H(v)=\frac{g_R}{1+|v|/R},\qquad h(v)=G(U,v).
$$
Then
$$
 h_D(v)\le h(v)\le C H(v),\qquad
 H(v)\ge H(z)/2\ \text{if }|v-z|\le R,\qquad
 \sum_v H(v)^4\le C R^3 g_R^4 .
$$
For the first comparison use $X_{3R}/|\Lambda_R|$ out to $2R$, then the axial bound at $\lfloor|v|/2\rfloor$ and quadratic growth. The second follows by the triangle inequality. The last sums a convergent geometric series over dyadic shells. These estimates do not require a lower bound on $h$ far outside the observation box.

First consider any fixed set $T\subset\Lambda_K$, where $K$ can be arbitrarily large. For all sufficiently large $m$ depending on $\beta,R,K$,
$$
 \sum_{|v-z|\le R}G_D(v,z)^2\ge B_R/2\quad (z\in\Lambda_K).
$$
This holds simultaneously by free exhaustion of finitely many pairs. Let $\lambda\ge0$ be supported on $T$. In two independent vacuum currents on $D$, let $C_v$ be the component of $v$ and set $Z_v=\sum_{z\in C_v,\ |v-z|\le R}\lambda_z$. From (2) with both source labels equal to $v$,
$$
 \begin{aligned}
 \sum_v H(v)\mathbb E Z_v
 &=\sum_z\lambda_z\sum_{|v-z|\le R} H(v)G_D(v,z)^2
 \ \ge\ c B_R G_D(U,\lambda),\\
 \sum_v\mathbb E Z_v^2
 &\le 2\sum_{z,w}\lambda_z\lambda_w G_D(z,w)
 \sum_{\substack{|v-z|\le R\\ |v-w|\le R}}G_D(v,z)G_D(v,w)\\
 &\le 2 B_R G_D(\lambda,\lambda).
 \end{aligned}
$$
The last inner sum is bounded by Cauchy-Schwarz and full-lattice domination. Since $Z_v$ is zero on a miss, Cauchy-Schwarz over $v$ and the two currents bounds the square of the first line by $\sum_v H(v)^2 Q_D(v,T)$ times the second moment sum. Positive prediction thus gives
$$
 a_D-G_{D-T}(U,U)\le \frac{C}{B_R}\sum_v H(v)^2 Q_D(v,T)
 \qquad(T\subset\Lambda_K).
$$

Now choose $T$ by the single-current experiment. On $T\not\subset\Lambda_K$ use the trivial loss bound $a_D$. The probability of that event is at most $a_D^{-1}\sum_{|v|>K}h(v)^2$ by the last observation following (21). Apply both parts of (21) on averaging the preceding estimates, dropping the restriction on $T$ from the nonnegative visit terms. This yields
$$
 J_D(U,U,U,U)\le
 \frac{C}{B_R}\sum_v H(v)^2 h_D(v)^2+
 C a_D\sum_{|v|>K}h(v)^2.
$$
At fixed $K$ let $m\to\infty$, bounding the first sum by $C\sum_vH(v)^4$. Then let $K\to\infty$. The tail vanishes because $\sum_v h(v)=\chi<\infty$ at each fixed subcritical temperature and $0\le h\le1$. No uniform rate of decay in $K$ is needed. We conclude, with absolute constants, that
$$
 J(U,U,U,U)\le C R^3g_R^4/B_R . \tag{22}
$$
At $\beta_c$ the same inequality follows by left continuity at each fixed $R$. The approximating cubes in the proof were taken to infinity before sending the inverse temperature to its critical value.

Averaging the interior bound for quartets in $\Lambda_R$ gives $J(U,U,U,U)\gtrsim_A g_R^2$ for $R\le Ar$ near criticality, also at criticality. By (22) and Cauchy-Schwarz,
$$
  X_R^2/(27R^3)\le B_R\le C_A X_R^2/R^3. \tag{23}
$$
More generally the same two inequalities hold with absolute constants at any temperature when $X_R\le\chi/2$. The shell $\Lambda_R\setminus\Lambda_{\lfloor R/2\rfloor}$ contributes at least $c_A R^3g_R^2$ by the preliminary pointwise bound. On the half-mass window this applies uniformly also away from criticality since the admissible radii in each closed subcritical interval are bounded and the condition keeps the temperature parameter $\beta$ away from zero. Thus for $R\le r$ near criticality or throughout the half-mass window at arbitrary temperature there is a common $\theta\in(0,1)$ with $B_{\lfloor R/2\rfloor}\le\theta B_R$. For $1\le u\le v$ in either window iterate $\lfloor\log_2(v/u)\rfloor$ times. Then
$$
 X_u^2\le 27u^3 B_u\lesssim u^3(u/v)^{2\xi}B_v
 \lesssim (u/v)^{3+2\xi}X_v^2,\qquad 2\xi=-\log_2\theta>0 .
$$
If $r<v\le Ar$ use the estimate up to $r$ when $u\le r$, and monotonicity when $u>r$. This loses at most $A^{3/2+\xi}$ in the comparison constant, proving the asserted lower growth with a common exponent.

The proof uses no identification of a temperature-dependent radius of departure from criticality. For a comparison in terms of such a radius see [Goel, Proposition 3.3 and Theorem 7.1](https://hexagonmath.org/pdf/2612.07009v1#page=28). The radius $N_\beta$ in (20) instead uses only the critical mass and the temperature difference. The present arguments leave the reverse estimate $r\lesssim N_\beta$ undecided.

## Finite current checks

Run `python -B current_check.py` with Python 3.11 or later and assertions enabled and compare with [the recorded output](current_check.txt). The program sums over the three possibilities of zero, positive even and odd multiplicity. The corresponding weights are proportional to $k^2-1,2,2k$ when $\tanh(J_e/2)=1/k$ by the even and odd expansions of the exponential. These tests concern (21) and the visit estimates on finite graphs.
