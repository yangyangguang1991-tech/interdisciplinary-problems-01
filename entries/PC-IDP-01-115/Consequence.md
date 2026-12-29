# Normalization and the exclusion of a Gaussian limit

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-115](README.md)

Work in the infinite-volume free, zero-field, nearest-neighbor ferromagnetic Ising model on $\mathbb Z^3$ at $\beta_c$. Use the maximum norm. Put $G(x)=\langle\sigma_0\sigma_x\rangle$, $g(n)=G(ne_1)$, $Q_R=[-R,R]^3\cap\mathbb Z^3$ and

$$
X_R=\sum_{Q_R}G(x),\qquad B_R=\sum_{Q_R}G(x)^2,\qquad A_R=X_R/R^3.
$$

Radii are positive integers. Constants in comparison signs are uniform in the radii. The axial comparison $g(\|x\|_1)\le G(x)\le g(\|x\|_\infty)$ and monotonicity of $g$ are the Messager--Miracle-Sole inequalities, in the form of [Li, Mei and Xia, equation (2.1)](https://arxiv.org/pdf/2612.27027v2#page=5).

For four marked sites write $J=-U_4/2$, where $U_4$ is the four-spin expectation minus the sum of the three products of paired correlations. [Huang, Theorem 5.1, equation (5.2)](https://hexagonmath.org/pdf/2612.02399v2#page=35) gives $J\gtrsim_K A_R^2$ at diameter at most $KR$, uniformly in $R$ at criticality.

Let $f$ be bounded, nonnegative and compactly supported. Assume $f\ge b>0$ throughout a cube of positive side length. Set $S_R=\sum_x f(x/R)\sigma_x$ and $Y_R=S_R/(R^3 X_R)^{1/2}$. This scaling need not give variance one. If the support has diameter bounded by $K$, the cited estimate applies to every term with nonzero weight and at least $cR^3$ sites have weight at least $b$ for large $R$. Thus

$$
-\operatorname{cum}_4(Y_R)\ \gtrsim_f\
\frac{R^{12} (X_R/R^3)^2}{(R^3 X_R)^2}=1.
$$

The second moments are uniformly bounded. Indeed the variance before scaling is at most $C_fR^3X_{\lceil (K+1)R\rceil}$. The latter mass satisfies $X_{\lceil(K+1)R\rceil}\le C_K X_R$ since every term outside $Q_R$ is at most $g(R)$ and the inner cube $Q_{\lfloor R/3\rfloor}$ yields $X_R\gtrsim R^3 g(R)$.

For completeness, the zero-field pairing upper bound follows by expanding two independent currents on a finite graph, one with the insertion parity as sources and one sourceless. At fixed summed multigraph the multinomial factors count colorings of labelled copies. Every component has an even number of insertion labels, counting multiplicities. Pair the first label with one other label in its component, using a deterministic choice based on the summed graph. Switching the colors on a fixed path between them bijects these colorings with those having that pair as the sources of the second current and the remaining insertions on the first. For coincident marks use an empty path. Summing over all possible partners and dropping connectivity restrictions gives the recursive upper bound by the sum of pair products. The expansion uses $\exp(J_e\sigma_i\sigma_j)=\sum_{n\ge0}J_e^n(\sigma_i\sigma_j)^n/n!$ and spin summation enforces exactly the prescribed parity at each site. The common normalization cancels. Pass to the free limit for fixed marks. Expansion of the sixth power with nonnegative weights gives $\mathbb E Y_R^6\le15(\mathbb E Y_R^2)^3$.

If $Y_R$ converges in law along any subsequence, the uniform sixth moment bound gives convergence of its second and fourth moments by clipping at height $M$, with errors at most $C M^{-4}$ and $C M^{-2}$ respectively. Spin symmetry passes to the limit. The limit has strictly negative fourth cumulant and hence cannot be Gaussian. If variance-one normalization is desired, the deficit also bounds the variance away from zero by $-\operatorname{cum}_4(Y_R)\le3(\mathbb E Y_R^2)^2$. For context see [Wang, Theorem B(iii)](https://hexagonmath.org/pdf/2612.02303v2#page=31).

[Entry argument](proof.md) / [Sources](references.md) / [License](LICENSE)
