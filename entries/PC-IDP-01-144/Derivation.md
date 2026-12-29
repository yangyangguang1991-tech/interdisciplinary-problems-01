# Rational witnesses after pairing elimination

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-144](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-144)

## A terminating test for a specified branch

For one branch assemble the equations $Ax=b$ in rational coordinates and require $\ell_j(x)\ne0$ for the specified forbidden coincidences, with $\ell_j$ affine. Row reduction either exposes an inconsistent row or gives $x=x_0+Bz$ for unrestricted rational $z$. A forbidden equality is forced if and only if both its constant and linear parts vanish after substitution. If none is forced, the product $P(z)=\prod_{j=1}^m\ell_j(x_0+Bz)$ is a nonzero polynomial of degree at most $m$. It has a nonzero value on the grid $\{0,\ldots,m\}^{\dim z}$. Otherwise fixing all but one variable makes a degree-at-most-$m$ polynomial vanish at $m+1$ arguments, forcing all its coefficients to vanish on the smaller grid. Induction would give $P=0$. With no variables just evaluate directly.

If the branch also prescribes strict rational linear inequalities, split each disequality into the two possible signs. Eliminate one variable by comparing every strict lower bound with every strict upper bound and carrying along all constraints independent of that variable. Reconstruct rational values by midpoints for two-sided bounds, a unit away for one-sided bounds and zero when unrestricted. This proves equivalence in both directions. When the equations and signs are homogeneous, clearing a positive common denominator also yields integral coordinates. Fixed residues need separate tests. An exclusion certificate must include all branch equations and the inconsistent rows or inequalities for every branch. The procedure alone gives no enumeration result.

[Sources and related work](references.md)
