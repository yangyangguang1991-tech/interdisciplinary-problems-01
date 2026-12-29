# Equality in total support

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-082](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-082)

## Finite-field measurements and equality

Let $q=p^n$ with $p$ odd. Write $\chi(x)=\exp(2\pi i\operatorname{Tr}(x)/p)$ using the absolute trace. Include the coordinate basis and, for each $a\in\mathbb F_q$, the vectors $q^{-1/2}(\chi(ax^2+bx))_{x\in\mathbb F_q}$ indexed by $b$.

For the prime-power construction see [Wootters and Fields](https://doi.org/10.1016/0003-4916%2889%2990322-9). [Klappenecker and Roetteler, Theorem 2 and the paragraph preceding it](https://arxiv.org/pdf/quant-ph/0309120#page=3) give this convention and distinguish Ivanovic's prime-dimensional antecedent. Their Theorem 1 treats a different construction related to sequences of Alltop. The calculation below uses only the displayed basis formula.

The trace polynomial has degree $p^{n-1}<q$ and leading coefficient one, so the trace is nonzero and hence onto the prime field. For $d\ne0$ translation by an element $u$ with $\chi(du)\ne1$ gives $\sum_x\chi(dx)=0$. This proves orthogonality within a basis. For $a\ne0$,

$$
 \left|\sum_x\chi(ax^2+bx)\right|^2
 =\sum_t\chi(at^2+bt)\sum_y\chi(2aty)=q.
$$

We put $x=y+t$ and used odd characteristic. Dividing by $q^2$ gives squared overlap $1/q$ across quadratic bases. Coordinate overlaps give the same value directly.

Let $\rho$ be positive semidefinite of trace one, $E_{ji}$ the rank-one projectors for basis $j$ and $p_{ji}=\operatorname{tr}(\rho E_{ji})$. In the space of traceless Hermitian matrices the $q+1$ traceless diagonal subspaces are orthogonal by the overlap calculation. Each has dimension $q-1$, so the dimensions add to $q^2-1$. Projecting $\rho-I/q$ onto each gives $\sum_i(p_{ji}-1/q)E_{ji}$. Summing and taking squared norms gives

$$
 \rho=\sum_{j,i}p_{ji}E_{ji}-I,\qquad
 \sum_{j,i}p_{ji}^2=1+\operatorname{tr}(\rho^2)\le2.
$$

The inequality follows from the nonnegative eigenvalues summing to one, with equality exactly at rank one. Put $m=(q+1)/2$. On all positive outcomes apply Jensen to $-\log$ with weights $p_{ji}/(q+1)$. Total Shannon entropy is at least $(q+1)\log m$. Cauchy--Schwarz on these outcomes gives total support at least $(q+1)m$ since their sum is $q+1$. Both equalities require purity and all positive entries identical, thus $1/m$, with exactly $m$ per basis. Conversely these probabilities attain both equalities.

## Application to the stated problem

Write $s_j$ for the number of positive probabilities in row $j$ and $c_j$ for their squared sum. Then $s_j\ge1/c_j$ by Cauchy--Schwarz. Summing and applying the same inequality to $\sqrt{c_j}$ and $1/\sqrt{c_j}$ gives $\sum s_j\ge(q+1)^2/\sum c_j$. Equality requires constant $c_j$, each nonzero entry equal within its row and $\sum c_j=2$. Thus all positive entries are $2/(q+1)$ and the reconstruction proves purity. The entropy calculation above shows that the equality sets coincide even when the common lower bound is unattainable.

[Manuscript](proof.md) / [References](references.md)
