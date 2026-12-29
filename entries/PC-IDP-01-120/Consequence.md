# Critical relative growth and its temperature range

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-120](README.md)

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

At criticality [Huang, equation (5.1)](https://hexagonmath.org/pdf/2612.02399v2#page=35) gives $B_t\lesssim X_t^2/t^3$. Cauchy--Schwarz at $R$ gives $X_R^2\le |Q_R| B_R\le27R^3 B_R$. Combining yields

$$
X_R^2\lesssim R^3 (R/t)^{1-\kappa} X_t^2/t^3
=(R/t)^{4-\kappa}X_t^2.
$$

Taking square roots proves the desired relative bound at $\beta_c$, with $\epsilon=\kappa/2$. The same deduction works whenever the smaller-scale bubble comparison holds uniformly. At $\beta<\beta_c$ the estimate $B_{\beta,t}\lesssim X_{\beta,t}^2/t^3$ cannot hold for all large $t$ since $B_{\beta,t}\ge1$ and the susceptibility is finite. Thus the all-temperature conclusion requires a separate argument. The absolute estimate at $R$ does not resolve the relative comparison.

[Entry argument](proof.md) / [Sources](references.md) / [License](LICENSE)
