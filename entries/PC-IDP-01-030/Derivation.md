# Necessary Fourier conditions for a small maximum

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-030](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-030)

A counterexample with all $a_i<N/3$ must satisfy $\prod_i2\lvert\cos(\pi r a_i/N)\rvert\le t$ for every nontrivial character.

For a list $A=(a_1,\ldots,a_n)$ in the cyclic group of order $N$, write $m(x)$ for its subset-sum multiplicities, including the empty sum, and $\Delta=\sum_x|m(x)-1|$. Admissible means that each multiplicity is at most one. Thus an admissible list with $N=2^n+t$ has $\Delta=t$. Bounds for the largest weight use positive integer representatives.

For $\zeta=\exp(2\pi i/N)$ and $N\nmid r$ the geometric sum $\sum_x\zeta^{rx}$ vanishes. Expand each binomial using one bit and group equal residues to get
$$
 \prod_i(1+\zeta^{ra_i})=\sum_x(m(x)-1)\zeta^{rx},
 \qquad P_r=\prod_i2|\cos(\pi ra_i/N)|\le\Delta .
$$
Here the equality of moduli uses $1+e^{2iu}=2e^{iu}\cos u$, followed by the triangle inequality.

In fact the bound holds without the restriction on the maximum. For admissible $A$ the right side of the identity before taking moduli is the negative sum over the $t$ holes. When $t>0$, equality requires all these phases to coincide and is equivalent to all holes belonging to one residue class modulo $N/\gcd(N,r)$. In particular $P_1<t$ for $t>1$.

[Source notes and prior work](references.md)
