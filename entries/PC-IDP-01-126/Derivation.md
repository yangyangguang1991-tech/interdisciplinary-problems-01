# A spectral bound and two consequences for signed tests

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-126](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-126)

At zero field spin reversal gives vanishing one-spin means, so $G_{xy}=\mathbb E[\sigma_x\sigma_y]=C_{xy}(0)$. All square roots of matrix entries below are taken entry by entry.

## Zero-free interval on a finite zero-field ferromagnet

For a finite graph set $f(t)=\mathbb E e^{i\sum_j t_j \sigma_j}$ for real $t$, using real partial derivatives denoted by subscripts. The [Lee-Yang disk theorem](https://people.eecs.berkeley.edu/~sinclair/cs294/n19.pdf#page=4) implies stability of the multiaffine polynomial $\mathbb E[e^{i t\cdot\sigma}\prod_j(1+i z_j\sigma_j)]$. Indeed for all $\Im z_j>0$ the local weight ratios have modulus $|(1+iz_j)/(1-iz_j)|<1$. Coefficients are real by spin reversal. Specializing all except two variables to zero gives a stable or identically zero polynomial by Hurwitz. For distinct $x,y$ the polynomial is $f+z_x f_x+z_y f_y+z_x z_y f_{xy}$. If $\Delta_{xy}=f_x f_y-ff_{xy}<0$, solving for $z_y$ gives a real fractional linear map of positive determinant from the upper half-plane to itself, impossible. For $x=y$ use $\Delta_{xx}=f_x^2+f^2$. This is the bivariate Rayleigh argument, cf. [Branden, Theorem 5.6](https://arxiv.org/abs/math/0605678) and [Wagner and Wei](https://arxiv.org/abs/0709.1269).

Where $f\ne0$ put $M_z=-f_z/f$, $C_{xy}=\Delta_{xy}/f^2=-\partial_x\partial_y\log|f|$, and $K_{xyz}=\partial_z C_{xy}$. Translating by $u$ in coordinate $z$ replaces $f$ by $fg$ with $g=\cos u-M_z\sin u$. The product rule gives $\Delta_{xy}(fg)=g^2\Delta_{xy}(f)+f^2\Delta_{xy}(g)$. Since $\partial_xM_z=C_{xz}$, the result divided by $f^2$ is
$$
 C_{xy}g^2+K_{xyz}g\sin u+C_{xz}C_{yz}\sin^2 u\ge0 .
$$
The linear map from $(\cos u,\sin u)$ to $(g,\sin u)$ is invertible, so by homogeneity this holds on the entire plane. The discriminant gives $|K_{xyz}|\le2\sqrt{C_{xy}C_{xz}C_{yz}}$, valid also for repeated indices.

For any real nonzero vector $v$ take $V=\operatorname{diag}(|v_i|)$, $P_{xy}=\sqrt{G_{xy}}$ entrywise and $R_{xy}(s)=\sqrt{C_{xy}(sv)}$. Differentiating $\sqrt{C_{xy}(sv)+\varepsilon}$ gives absolute derivative at most $(RVR)_{xy}$. Integrate and send $\varepsilon\downarrow0$ before the first zero. Thus $R\le P+\int_0^s RVR$. The nonnegative series $Y=P(I-sVP)^{-1}$ exists for $0\le s<1/\rho(V^{1/2}PV^{1/2})$ by equality of the nonzero spectra of the two product orders, and $Y'=YVY$. On compact common intervals use $RVR-YVY=(R-Y)VR+YV(R-Y)$ to bound the maximum positive part of $R-Y$ by a constant times its integral. Gronwall gives $R\le Y$. At a premature first zero $a$ of order $m$ one would have $v^\mathsf T C(sv)v=m/(a-s)^2+O(1)$ by factoring out $(s-a)^m$, contradicting boundedness. Evenness proves the symmetric interval.

## Further explicit bounds

The matrix $V^{1/2}PV^{1/2}$ is symmetric with squared Frobenius norm $\sum_{x,y}|v_xv_y|G_{xy}$. Thus a direct radius is the reciprocal of the standard deviation of $\sum_x |v_x|\sigma_x$. If $|v_x|\le1$ and the support is $D$, the maximum row sum on the restricted matrix gives a second radius at least $1/\max_{x\in D}\sum_{y\in D}\sqrt{G_{xy}}$. Either conclusion concerns real arguments of the characteristic function. For signed directions the Lee-Yang theorem does not by itself put every complex zero on the real argument axis.

[Sources and related work](references.md)
