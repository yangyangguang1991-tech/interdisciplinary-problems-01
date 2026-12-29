# An eight-point mask with separated coordinate valuations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-152](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-152)

## Exact counterexample

For vectors $u=(1,0),v=(0,2),w=(2,2)$ take the union of $\{0,v\}+\{0,3w\}$ and $u+\{0,3v\}+\{0,w\}$. At heights $0,2,6,8$ the horizontal pairs are respectively $\{0,1\},\{0,3\},\{1,6\},\{3,6\}$. Thus the support has size eight. The gaps $1,3,5,3$ are odd, so each row mask is divisible by $1+X^u$ in Laurent monomial notation. Each of the two original summands also has both factors $1+X^v$, $1+X^w$ because $1+z^3=(1+z)(1-z+z^2)$. The three binomials are pairwise relatively prime. Indeed a unimodular substitution sends the primitive vector in one direction to a coordinate axis. Its binomial then has only univariate linear irreducible factors over the complex numbers, and setting that coordinate to a nonzero root leaves the other nonparallel binomial nonzero. Consequently their product divides the full mask.

The map $(x,y)\mapsto(x+2y,x+4y)$ has determinant two and takes the steps to $(1,1),(4,8),(6,10)$. Their respective binary valuations on the two axes are $0,2,1$ and $0,3,1$. A direct two-point summand parallel to the transformed $u$ would pair all eight points by a fixed nonzero difference along that direction. Applying the inverse rational map would pair points horizontally by one common absolute gap, impossible already in the first two rows. This refutes the coordinate-separation criterion even with the three divisibilities. It does not refute a criterion with additional joint layer conditions.

[Sources and related work](references.md)
