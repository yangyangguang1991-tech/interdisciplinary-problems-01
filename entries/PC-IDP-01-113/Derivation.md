# A lower bound from the truncated susceptibility

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-113](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-113)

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

## Comparing powers

At $u=1$, $U_1\ge1$ and $3-p_+>3/2>4/3$. In particular $U_R\gtrsim R^{4/3}$. The following weaker argument isolates what is needed if the strict powers are unavailable.

Write $u_j=G_{\beta_c}(je_1)$. Assume the axial comparison $u_j\lesssim U_j/j^3$, the infrared estimate $U_j\lesssim j^2$, doubling $U_{4R}\lesssim U_R$ and the three-dimensional correlation inequality in the form
$$
 1\lesssim u_R\left(U_{4R}+R\sum_{0\le j\le4R}(j+2)u_j\right).
$$
For background see [Duminil-Copin and Panis](https://arxiv.org/pdf/2404.05700) and [Wang, Theorem A](https://hexagonmath.org/pdf/2612.02303v2). The $j=0$ term is bounded. Through $j=\lfloor\sqrt{U_R}\rfloor$ each other summand is bounded by the infrared estimate. Beyond this threshold their sum is at most $C U_R\sum_{j>\sqrt{U_R}}j^{-2}\lesssim\sqrt{U_R}$. Also $U_R\lesssim R\sqrt{U_R}$. Consequently $1\lesssim U_R^{3/2}/R^2$, as required.

[Sources and related work](references.md)
