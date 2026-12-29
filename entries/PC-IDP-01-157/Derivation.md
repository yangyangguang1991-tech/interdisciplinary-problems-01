# Testing all possible binary translations without a two-point line

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-157](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-157)

## A finite test for a specified mask

Suppose a finite nonempty integral mask $F$ with nonnegative coefficients in a lattice has a factorization $F=(1+X^u)H$ with $u$ nonzero and $H$ finite nonnegative integral. Then $u$ is a difference of two occupied points, since any point of $H$ contributes both translates. Thus one need test only finitely many differences in the required direction, even if every occupied line contains more than two points.

For a candidate $u$, partition the support by cosets of $\mathbb Zu$ and use $j$ for the integer step index within a coset. Extend the coefficient sequence $f_j$ by zero. Starting with $h_j=0$ below the first occupied index, define $h_j=f_j-h_{j-1}$ through the last occupied index $b$. The factor exists exactly when all the computed entries are nonnegative in every coset and $h_b=0$. Necessity follows from $f_j=h_j+h_{j-1}$ and $f_{b+1}=0$. Sufficiency follows by extension by zero. Empty cosets require no tests. For a zero-one mask the resulting decomposition is automatically direct.

In each coset the total mass halves and the normalized centroid decreases by $u/2$, by summing the two translates. Equalities of centroids alone do not enforce the alternating inequalities in the recurrence. This gives an exhaustive test for an individual finite mask. A universal theorem forcing a successful candidate at mass $4p^2$ would require additional hypotheses and proof.

[Sources and related work](references.md)
