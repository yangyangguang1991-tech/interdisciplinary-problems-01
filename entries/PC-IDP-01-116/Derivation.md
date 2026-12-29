# Recovering a pointwise lower bound from shell mass

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-116](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-116)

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

## A shell argument under weaker assumptions

The displayed profile already gives $G_{\beta_c}(x)\gtrsim |x|^{-3/2}$. To isolate the endpoint, suppose only $U_j/U_R\lesssim(j/R)^{1+\delta}$ for $1\le j\le R$, $\delta>0$, doubling, and the axial estimates
$$
 u_{3j}\le G_{\beta_c}(x)\le u_j \quad (|x|=j),\qquad
 1\lesssim u_R\left(U_{4R}+R\sum_{j=0}^{4R}(j+2)u_j\right),
$$
where $u_j=G_{\beta_c}(je_1)$ decreases. See [Duminil-Copin and Panis](https://arxiv.org/pdf/2404.05700) and [Wang](https://hexagonmath.org/pdf/2612.02303v2). Summing over the inner cube of radius $\lfloor j/3\rfloor$ gives $u_j\lesssim U_j/j^3$. Hence
$$
 \sum_{j=0}^{4R}(j+2)u_j\lesssim 1+
 \frac{U_{4R}}{R^{1+\delta}}\sum_{j=1}^{4R}j^{\delta-1}
 \lesssim U_R/R .
$$
In the last step $U_R\gtrsim R^{1+\delta}$ absorbs the constant. Substitution gives $U_R\gtrsim R^{3/2}$. Fix an integer $b$ such that $U_{3j}\le U_{3bj}/2$. The shell between these radii has at most $(6bj+1)^3$ sites each of value at most $u_{3j}$. Thus $G_{\beta_c}(x)\ge u_{3j}\gtrsim j^{-3/2}$. At zero the correlation equals one.

[Sources and related work](references.md)
