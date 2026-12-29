# The smallest triple in the critical four-point comparison

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-114](README.md)

Work in the infinite-volume free, zero-field, nearest-neighbor ferromagnetic Ising model on $\mathbb Z^3$ at $\beta_c$. Use the maximum norm. Put $G(x)=\langle\sigma_0\sigma_x\rangle$, $g(n)=G(ne_1)$, $Q_R=[-R,R]^3\cap\mathbb Z^3$ and

$$
X_R=\sum_{Q_R}G(x),\qquad B_R=\sum_{Q_R}G(x)^2,\qquad A_R=X_R/R^3.
$$

Radii are positive integers. Constants in comparison signs are uniform in the radii. The axial comparison $g(\|x\|_1)\le G(x)\le g(\|x\|_\infty)$ and monotonicity of $g$ are the Messager--Miracle-Sole inequalities, in the form of [Li, Mei and Xia, equation (2.1)](https://arxiv.org/pdf/2612.27027v2#page=5).

The critical conclusion and the choice of the smallest triple are due to [Wang, Theorem B(ii) and equation (10.1)](https://hexagonmath.org/pdf/2612.02303v2#page=31). We spell out a derivation using the common-site inequality. This comparison does not cover a change of temperature.

For four marked sites write $J=-U_4/2$, where $U_4$ is the four-spin expectation minus the sum of the three products of paired correlations. [Huang, Theorem 5.1, equation (5.2)](https://hexagonmath.org/pdf/2612.02399v2#page=35) gives $J\gtrsim_K A_R^2$ at diameter at most $KR$, uniformly in $R$ at criticality. The switching representation also gives $J\le\min G_{ij}G_{kl}$ over pairings, with $G_{ij}=G(x_i-x_j)$. We will use $G(x)\asymp A_R$ for $\|x\|_\infty=R$ and $B_R\lesssim R^3 A_R^2$ from [Huang, equation (3.9)](https://hexagonmath.org/pdf/2612.02399v2#page=21) and equation (5.1) in the same source. At comparable positive radii $u\le v\le C u$, monotonicity of $g$ and $A_v\ge C^{-3} A_u$ give $A_u\asymp_C A_v$. At bounded distances including zero, comparisons to $A_1$ follow from positivity and finiteness.

Write $R$ for the diameter of all four marks and $r$ for the minimum diameter of three marks, both clipped below at one. We first show $\min G_{ij}G_{kl}\lesssim A_R A_r$. For $R<10r$ and $r>1$, pairs shorter than $r/3$ are disjoint since two incident short pairs would give a smaller triple. One can therefore choose a perfect pairing avoiding all short pairs. Its two distances are comparable to $R$. For $R<10r$ and $r=1$, all distances are bounded. If $R\ge10r$, label the near triple $b,c,d$ and the remote mark $a$. Pair a diameter pair of the triple and join its remaining member to $a$. The remote distance is at least $R-r$ by the triangle inequality. This proves the claimed upper estimate in every case.

For $R<10r$, the lower bound on $J$ already follows from (5.2). Otherwise let $w$ be uniform on $b+3r e_1+Q_r$. Its points have distances between $r$ and $5r$ from the near marks and between $R-5r$ and $R+4r$ from the remote one. Put $a_i(u)=G(x_i-u)$ and $H_{ij}(u,v)=a_i(u)a_j(v)+a_i(v)a_j(u)$. Apply [Huang, Proposition 2.2, equation (2.13)](https://hexagonmath.org/pdf/2612.02399v2#page=18), using any two different pairings in the outer sum,

$$
\left(\sum_u w(u)\prod_i a_i(u)\right)^2
\le J \sum_{ij|kl}\sum_{u,v}w(u)w(v)G(u-v)^2 H_{ij}(u,v)H_{kl}(u,v).
$$

Every product of four rows here is comparable to $A_R A_r^3$, because exactly one row is remote. The average of $G(u-v)^2$ is at most $B_{2r}/|Q_r|\lesssim A_r^2$. Consequently $A_R^2 A_r^6\lesssim J A_R A_r^5$. All factors are positive. Division gives $J\gtrsim A_R A_r$ as required. Repeated marks cause no division by a zero distance since the scales were clipped at one.

[Entry argument](proof.md) / [Sources](references.md) / [License](LICENSE)
