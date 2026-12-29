# Critical powers and the uniform exponent gap

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-121](README.md)

Work in the infinite-volume free, zero-field, nearest-neighbor ferromagnetic Ising model on $\mathbb Z^3$ at $\beta_c$. Use the maximum norm. Put $G(x)=\langle\sigma_0\sigma_x\rangle$, $g(n)=G(ne_1)$, $Q_R=[-R,R]^3\cap\mathbb Z^3$ and

$$
X_R=\sum_{Q_R}G(x),\qquad B_R=\sum_{Q_R}G(x)^2,\qquad A_R=X_R/R^3.
$$

Radii are positive integers. Constants in comparison signs are uniform in the radii. The axial comparison $g(\|x\|_1)\le G(x)\le g(\|x\|_\infty)$ and monotonicity of $g$ are the Messager--Miracle-Sole inequalities, in the form of [Li, Mei and Xia, equation (2.1)](https://arxiv.org/pdf/2612.27027v2#page=5).

For $0\le\beta\le\beta_c$ use a subscript $\beta$ on the same observables. [Wang, Theorem A, equations (1.1) and (1.2)](https://hexagonmath.org/pdf/2612.02303v2#page=2) gives, for some $0<\kappa<1$,

$$
B_{\beta,R}\le C(R/t)^{1-\kappa}B_{\beta,t}
\quad(1\le t\le R),\qquad
G_\beta(x)\le C(1+\|x\|_\infty)^{-1-\kappa/2}.
$$

[Huebner, Theorem 1.1 and the comparison with Wang](https://hexagonmath.org/pdf/2612.02410v2#page=2) gives a related proof and explicitly credits the earlier posting of Wang's estimates. These are preprint results. We use the stated bounds without inferring any conclusion from a formalization of a different theorem.

At $\beta_c$, take $R=\|x\|_\infty\ge2$. Positivity and the displayed pointwise estimate give

$$
-\frac{\log G(x)}{\log R}\ge (1+\kappa/2)\frac{\log(1+R)}{\log R}
-\frac{\log C}{\log R}.
$$

The lower limit is at least $1+\kappa/2$. If the two-point exponent exists, this proves $\eta\ge\kappa/2$. This implication, including its lower-limit formulation, already appears with Theorem A. It neither gives a correlation-length exponent nor establishes that the two-point exponent exists.

[Entry argument](proof.md) / [Sources](references.md) / [License](LICENSE)
