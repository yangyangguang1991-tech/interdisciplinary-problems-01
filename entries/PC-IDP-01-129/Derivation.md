# Hyperscaling at each fixed cumulant order

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-129](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-129)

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

## Zero-free interval on a finite zero-field ferromagnet

For a finite graph set $f(t)=\mathbb E e^{i\sum_j t_j \sigma_j}$ for real $t$, using real partial derivatives denoted by subscripts. The [Lee-Yang disk theorem](https://people.eecs.berkeley.edu/~sinclair/cs294/n19.pdf#page=4) implies stability of the multiaffine polynomial $\mathbb E[e^{i t\cdot\sigma}\prod_j(1+i z_j\sigma_j)]$. Indeed for all $\Im z_j>0$ the local weight ratios have modulus $|(1+iz_j)/(1-iz_j)|<1$. Coefficients are real by spin reversal. Specializing all except two variables to zero gives a stable or identically zero polynomial by Hurwitz. For distinct $x,y$ the polynomial is $f+z_x f_x+z_y f_y+z_x z_y f_{xy}$. If $\Delta_{xy}=f_x f_y-ff_{xy}<0$, solving for $z_y$ gives a real fractional linear map of positive determinant from the upper half-plane to itself, impossible. For $x=y$ use $\Delta_{xx}=f_x^2+f^2$. This is the bivariate Rayleigh argument, cf. [Branden, Theorem 5.6](https://arxiv.org/abs/math/0605678) and [Wagner and Wei](https://arxiv.org/abs/0709.1269).

Where $f\ne0$ put $M_z=-f_z/f$, $C_{xy}=\Delta_{xy}/f^2=-\partial_x\partial_y\log|f|$, and $K_{xyz}=\partial_z C_{xy}$. Translating by $u$ in coordinate $z$ replaces $f$ by $fg$ with $g=\cos u-M_z\sin u$. The product rule gives $\Delta_{xy}(fg)=g^2\Delta_{xy}(f)+f^2\Delta_{xy}(g)$. Since $\partial_xM_z=C_{xz}$, the result divided by $f^2$ is
$$
 C_{xy}g^2+K_{xyz}g\sin u+C_{xz}C_{yz}\sin^2 u\ge0 .
$$
The linear map from $(\cos u,\sin u)$ to $(g,\sin u)$ is invertible, so by homogeneity this holds on the entire plane. The discriminant gives $|K_{xyz}|\le2\sqrt{C_{xy}C_{xz}C_{yz}}$, valid also for repeated indices.

For any real nonzero vector $v$ take $V=\operatorname{diag}(|v_i|)$, $P_{xy}=\sqrt{G_{xy}}$ entrywise and $R_{xy}(s)=\sqrt{C_{xy}(sv)}$. Differentiating $\sqrt{C_{xy}(sv)+\varepsilon}$ gives absolute derivative at most $(RVR)_{xy}$. Integrate and send $\varepsilon\downarrow0$ before the first zero. Thus $R\le P+\int_0^s RVR$. The nonnegative series $Y=P(I-sVP)^{-1}$ exists for $0\le s<1/\rho(V^{1/2}PV^{1/2})$ by equality of the nonzero spectra of the two product orders, and $Y'=YVY$. On compact common intervals use $RVR-YVY=(R-Y)VR+YV(R-Y)$ to bound the maximum positive part of $R-Y$ by a constant times its integral. Gronwall gives $R\le Y$. At a premature first zero $a$ of order $m$ one would have $v^\mathsf T C(sv)v=m/(a-s)^2+O(1)$ by factoring out $(s-a)^m$, contradicting boundedness. Evenness proves the symmetric interval.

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

## Uniform lower and upper estimates for the first reciprocal moments

Take free cubes $\Lambda$ with volume $V_0$ and uniform direction $v=1$. For each fixed subcritical $\beta$ near criticality, use sufficiently large cubes, with the threshold allowed to depend on $\beta$. The constants in estimates below are independent of $\beta$ and of those volumes. Write $L=\chi r^3$.

First, axial log convexity gives $u_{j+1}/u_j\le e^{-1/\xi_{\rm exp}}$ by taking the limit of logarithmic averages. Also $u_l\lesssim\chi/l^3$ by summing the axial lower comparison on the cube of radius $\lfloor l/3\rfloor$. Starting at $l=\lfloor j/2\rfloor$ gives $G_\beta(x)\lesssim\chi j^{-3}e^{-c j/r}$ when $|x|=j\ge2$. The square roots therefore sum to at most $C\sqrt\chi(1+\sum_{j\ge1}j^{1/2}e^{-cj/(2r)})\lesssim\sqrt L$. By free-volume domination and the row bound the first positive zero $a_1$ of the uniform characteristic function satisfies $a_1^{-2}\le CL$.

The infinite bubble $B=\sum_xG_\beta(x)^2$ is at most $C\chi^2/r^3$. Indeed inside $r$, the critical upper estimate gives
$$
 1+C A_r^2 r^{2p_+}\sum_{j\le r}j^{2-2p_+}\lesssim r^3 A_r^2
 \asymp\chi^2/r^3 .
$$
Outside $r$ the supremum of $G_\beta$ is at most $C\chi/r^3$ and its total sum is at most $\chi$.

Set $b=f=1$ on the finite graph in the observation inequality. For each fixed temperature a centered free cube of sufficiently large radius $m$ has central row sum at least $\chi/2$, by monotone exhaustion. Take $\Lambda$ large enough that half its sites admit such a translated cube inside it. Their row sums exceed $\chi/2$ or equal it, and every row is at most $\chi$. The squared observation sum is therefore at least $c V_0^2\chi^8$ while the double sum on the right is at most $V_0\chi^4 B$. Hence the fourth cumulant of the total spin satisfies $-\kappa_4\gtrsim V_0\chi^2r^3$ and the variance satisfies $\kappa_2\asymp V_0\chi$. These bounds do not require a prescribed finite-size boundary error uniform at side length proportional to $r$.

By Lee-Yang, all zeros of the even uniform characteristic function are real. Pair opposite zeros in its order-one Hadamard product, including all positive periodic copies $a_i$ with multiplicity. The linear exponent cancels by evenness and the constant by normalization at zero. The sum $\sum_i a_i^{-2}$ converges since each period contains only finitely many zeros. For $S_j=\sum_i a_i^{-2j}$, logarithmic expansion gives $(-1)^{j-1}\kappa_{2j}=(2j)!S_j/j$. Thus $S_1\asymp V_0\chi$ and $cL S_1\le S_2\le CL S_1$, the upper bound using $a_1^{-2}\le CL$. It follows that $a_1\asymp L^{-1/2}$.

## From two moments to every fixed order

Give each value $a_i^{-2}$ probability $a_i^{-2}/S_1$. Jensen's inequality applied to $x^{j-1}$ for integers $j\ge2$ gives
$$
 (cL)^{j-1}\le(S_2/S_1)^{j-1}\le S_j/S_1\le (CL)^{j-1}.
$$
Substitution proves $(-1)^{j-1}\kappa_{2j}\asymp_j V_0\chi^j r^{3(j-1)}$. The upper inequality for $S_j$ applies in every box by the zero bound and $S_1/V_0\le\chi/2$. Thus the normalized pressure differences admit a common convergent Taylor majorant on smaller closed disks of radius $(CL)^{-1/2}$. On the real interval they converge by the thermodynamic limit. This limit follows by tiling with smaller free cubes and bounding the cost in log partition sum by $\beta$ per deleted bond. Any subsequential coefficient limit defines an analytic function agreeing on that interval, hence is unique. Diagonal compactness gives convergence at each fixed order and transfers the comparison per site. Compare also [Goel, Theorem 1.2](https://hexagonmath.org/pdf/2612.07009v1#page=2) on limits in second-moment units.

[Sources and related work](references.md)
