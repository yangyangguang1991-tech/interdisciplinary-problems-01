# A forced slope and an exact second projection test

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-148](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-148)

## Elimination by the first moment

Write $Y_{ej}$ for the six heights, $e=0,1$, $j=0,1,2$, and $X_{ej}$ for the corresponding multisets of five abscissae. Suppose each vertical gap $Y_{0j}-Y_{1j}$ has the same finite binary valuation $\nu$. Their sum $L$ is nonzero, since division by $2^\nu$ produces a sum of three odd units, still odd. Define $D=\sum_j(\sum X_{0j}-\sum X_{1j})$. Equality of the two multisets of projected abscissae $x-\lambda Y_{ej}$ forces $D=5\lambda L$ by summation.

There is therefore just one candidate $\lambda=D/(5L)$. Reject it immediately if the model excludes that value. Otherwise form the two monic degree-fifteen polynomials
$$
 P_e(z)=\prod_{j=0}^2\prod_{x\in X_{ej}}(z-5Lx+DY_{ej}).
$$
The required equality holds precisely when $P_0=P_1$, since $5L$ is nonzero and the factorization records every multiplicity. Equivalently sort the two lists after clearing one common denominator. This procedure decides every fixed rational table. For symbolic entries the remaining coefficient equations need not be linear, and vanishing of the first-moment difference does not decide them.

[Sources and related work](references.md)
