# From growth improvement to the two-point exponent

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-121](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-121)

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

## Extracting a strict exponent

For $j=|x|\ge1$, critical comparability gives $j^3G_{\beta_c}(x)\lesssim U_j\lesssim j^{3-p_-}U_1$. Since $U_1\le27$, take $\epsilon=p_- -1>0$. The same conclusion uses only the growth improvement $U_j/U_1\lesssim j^{2-\epsilon}$ and the shell estimate $j^3G_{\beta_c}(x)\lesssim U_j$. Indeed the latter follows from the Messager-Miracle-Sole axial inequalities by comparing the value at $x$ to every value on the shell $\lceil j/6\rceil\le |y|\le\lfloor j/3\rfloor$, where $G(y)\ge G(3|y|e_1)\ge G(je_1)\ge G(x)$. The shell has at least $cj^3$ sites for large $j$. Bounded distances use $G\le1$. Equivalence of the Euclidean and maximum norms changes only the constant. This gives a one-sided bound without asserting an exponent limit.

[Sources and related work](references.md)
