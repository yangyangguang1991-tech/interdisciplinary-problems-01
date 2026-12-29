# Excluding a Gaussian marginal from a fourth-moment gap

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-115](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-115)

## Normalization and passage to the limit

For a free zero-field Ising field in dimension three let $U_R=\sum_{|x|\le R}G(x)$ in maximum norm. Assume doubling and the even spin moment upper bound by the sum over pairings, as used in [Wang](https://hexagonmath.org/pdf/2612.02303v2). For bounded $f$ supported in $[-L,L]^3$, $L\ge1$, write
$$
 Z_R=(R^3U_R)^{-1/2}\sum_x f(x/R)\sigma_x .
$$
Replacing weights by absolute values bounds every normalized pair sum by $\|f\|_\infty^2(2LR+1)^3U_{\lceil 2LR\rceil}/(R^3U_R)\le C_{f,L}$. Pairing the sixth moment gives $\mathbb E Z_R^6\le15C_{f,L}^3$. In particular the fourth-moment tail beyond $|Z_R|>B$ is at most $15C_{f,L}^3/B^2$. This proves convergence of second and fourth moments whenever the marginal converges weakly, by truncation.

Suppose $f\ge0$ is bounded below by $a>0$ on a fixed cube of positive side length. Choose a smaller concentric cube. For each of its order $R^3$ lattice sites all neighbors within $cR$ are in the original cube for small fixed $c$. Doubling gives $U_{\lfloor cR\rfloor}\gtrsim U_R$, so the variance stays positive. If $3(\mathbb E Z_R^2)^2-\mathbb E Z_R^4\ge\eta(\mathbb E Z_R^2)^2$ with fixed $\eta>0$, the same strict gap persists in any weak limit. Spin symmetry centers it, precluding a Gaussian. For a field limit the chosen evaluation must be continuous in the convergence topology or separately known to converge. A variance lower bound is essential for a relative gap.

[Sources and related work](references.md)
