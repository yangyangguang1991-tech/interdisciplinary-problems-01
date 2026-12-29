# Independent layer counts can miss a double zero

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-141](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-141)

## Projection and the order of a zero

For a finite integer mask $F(\mathbf X)=\sum_u a_u\mathbf X^u$ choose an integral linear form $l$ and specialize $\mathbf X^u\mapsto z^{l(u)}$. This is a ring homomorphism of Laurent rings. If a product of factors divides $F$ and the specializations are nonzero, the order at $\xi\ne0$ is at least the sum of the specialized orders. For a required total order $m$ the exact tests on the projected mask are
$$
 \sum_u a_u l(u)^j \xi^{l(u)}=0,\qquad 0\le j<m.
$$
For $j=0$ set $l(u)^0=1$ also at zero, retaining the factor $\xi^{l(u)}$. Applying $(z\,d/dz)^j$ gives the displayed sums. In ordinary derivatives this operator is triangular with diagonal $\xi^j$ at $\xi$, hence the tests are equivalent to vanishing of all derivatives of orders below $m$. Negative exponents cause no problem at a nonzero root.

## Masks of masses sixteen and eighteen

For a primitive $p$th root $\xi$ with $p$ prime, define $S_{a,j}=\sum_{l(u)\equiv a\bmod p}a_u l(u)^j$. The relation $\sum_{a=0}^{p-1}S_{a,j}\xi^a=0$ holds exactly when all $S_{a,j}$ are equal, since the minimal polynomial is $1+\cdots+z^{p-1}$. In particular a double zero requires equality of the sums of exponents as well as counts.

Take the sixteen-point interval $0,\ldots,15$. It has equal parity counts but sums $56$ and $64$, excluding a repeated binary factor. On $0,\ldots,17$ the three classes have equal counts and sums $45,51,57$, excluding a repeated ternary factor. In fact every nontrivial root of a finite interval mask is simple by differentiating $z^n-1$. These examples isolate the loss in a projected test. Applying the obstruction to a given multi-coordinate configuration requires proof that two genuine factors specialize to the same root.

[Sources and related work](references.md)
