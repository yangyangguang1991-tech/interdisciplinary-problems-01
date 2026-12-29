# Loss versus the maximum

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-041](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-041)

For $1\le\Delta\le 2^n$ and $N>1$, $\max A/N\ge\arccos(\Delta^{1/n}/2)/\pi$.

For a list $A=(a_1,\ldots,a_n)$ in the cyclic group of order $N$, write $m(x)$ for its subset-sum multiplicities, including the empty sum, and $\Delta=\sum_x|m(x)-1|$. Admissible means that each multiplicity is at most one. Thus an admissible list with $N=2^n+t$ has $\Delta=t$. Bounds for the largest weight use positive integer representatives.

For $\zeta=\exp(2\pi i/N)$ and $N\nmid r$ the geometric sum $\sum_x\zeta^{rx}$ vanishes. Expand each binomial using one bit and group equal residues to get
$$
 \prod_i(1+\zeta^{ra_i})=\sum_x(m(x)-1)\zeta^{rx},
 \qquad P_r=\prod_i2|\cos(\pi ra_i/N)|\le\Delta .
$$
Here the equality of moduli uses $1+e^{2iu}=2e^{iu}\cos u$, followed by the triangle inequality.

Take $n\ge1$. For $a=\max A$ with $a/N\ge1/2$ the result follows from $\arccos x\le\pi/2$ for nonnegative $x$. Otherwise each factor at $r=1$ is at least $2\cos(\pi a/N)>0$ by monotonicity on $[0,\pi/2]$. Consequently $2\cos(\pi a/N)\le\Delta^{1/n}$ and applying the decreasing inverse cosine on $[0,1]$ gives the result. At $\Delta=2^n$ the stated bound is zero.

[Source notes and prior work](references.md)
