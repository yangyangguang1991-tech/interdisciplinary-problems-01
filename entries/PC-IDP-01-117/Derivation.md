# A third-moment bound for the free arm

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-117](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-117)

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

## From magnetization products to the cluster radius

In the critical free random-cluster model with $q=2$ write $C_0$ for the origin cluster. Let $H$ be the annulus $R\le|x|\le2R$ and $Z=|H\cap C_0|$. By Edwards-Sokal coloring and the profile, $\mathbb E Z\asymp R^3 A_R=U_R$. Each event that $x,y,z\in C_0$ implies every cluster contains an even number of the labels $0,x,y,z$, counting repetitions. The probability of the latter event is the spin four-point function. Its pairing upper bound yields
$$
 \mathbb E Z^3
 \le 3\sum_{x\in H}G_{\beta_c}(x)\sum_{y,z\in H}G_{\beta_c}(y-z)
 \le3U_{2R}|H|U_{4R}\lesssim R^3U_R^2.
$$
Applying Holder's inequality to $Z\,1_{\{Z\ge \mathbb E Z/2\}}$ gives $\mathbb P(Z\ge\mathbb E Z/2)\ge(\mathbb E Z/2)^{3/2}/(\mathbb E Z^3)^{1/2}$. Hence even the simultaneous event of reaching distance $R$ and having at least $cU_R$ sites in this annulus has probability $\gtrsim\sqrt{U_R/R^3}\gtrsim R^{-3/4}$. See [van Engelenburg, Garban, Panis and Severo, Eq. (4.101)](https://arxiv.org/pdf/2510.23423#page=36) and [Li, Mei and Xia, Proposition 3.1](https://arxiv.org/pdf/2612.27027v1).

[Sources and related work](references.md)
