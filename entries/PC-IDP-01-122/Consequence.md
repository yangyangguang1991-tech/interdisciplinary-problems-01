# The fixed-diameter estimate at the critical endpoint

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-122](README.md)

Work in the infinite-volume free, zero-field, nearest-neighbor ferromagnetic Ising model on $\mathbb Z^3$ at $\beta_c$. Use the maximum norm. Put $G(x)=\langle\sigma_0\sigma_x\rangle$, $g(n)=G(ne_1)$, $Q_R=[-R,R]^3\cap\mathbb Z^3$ and

$$
X_R=\sum_{Q_R}G(x),\qquad B_R=\sum_{Q_R}G(x)^2,\qquad A_R=X_R/R^3.
$$

Radii are positive integers. Constants in comparison signs are uniform in the radii. The axial comparison $g(\|x\|_1)\le G(x)\le g(\|x\|_\infty)$ and monotonicity of $g$ are the Messager--Miracle-Sole inequalities, in the form of [Li, Mei and Xia, equation (2.1)](https://arxiv.org/pdf/2612.27027v2#page=5).

For four marked sites write $J=-U_4/2$, where $U_4$ is the four-spin expectation minus the sum of the three products of paired correlations. [Huang, Theorem 5.1, equation (5.2)](https://hexagonmath.org/pdf/2612.02399v2#page=35) gives $J\gtrsim_K A_R^2$ at diameter at most $KR$, uniformly in $R$ at criticality.

Here $A_R^2=X_R^2/R^6$ in the normalization of this entry. Thus the cited estimate covers all finite radii at criticality. At strictly subcritical temperature a radius $R$ with $X_R\le\chi/2$ need not satisfy $X_{KR}\le\chi/2$ when $K>1$. No replacement of the stopping radius by $KR$ is made here. Extending the bound to that temperature range is a separate issue.

[Entry argument](proof.md) / [Sources](references.md) / [License](LICENSE)
