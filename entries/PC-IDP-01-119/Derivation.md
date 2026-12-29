# Relative growth through a fixed multiple of the half-mass radius

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-119](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-119)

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

## Two scales

If $1\le u\le v\le K r$ then $v/\min(v,N)$ is bounded in terms of $K$. Thus
$$
 (v/u)^{3-p_+}\lesssim_K X_v/X_u\lesssim_K(v/u)^{3-p_-}.
$$
The upper bound needs no restriction on $v$ since capping reduces the ratio. This extension avoids imposing a half-mass condition at each enlarged radius by using stronger external hypotheses. The lower growth cannot hold indefinitely at a fixed temperature with finite susceptibility.

[Sources and related work](references.md)
