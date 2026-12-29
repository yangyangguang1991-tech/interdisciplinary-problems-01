# A positive entropy gap outside characteristic three

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-096](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-096)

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

In prime dimension the ratio of the two exponents in the norm argument is bounded by $(p^2-1)/(3(p-1)(p-3))=(p+1)/(3p-9)$. This is at most one at $p\ge5$. Thus the constant loss from $(3/2)^{-2(p+1)/(3p-9)}$ is no worse than $4/9$. The exponent $1+2(p+1)/(3p-9)$ decreases from three to $5/3$. Any norm lower bound used here needs a nonzero algebraic integer. The exact equality exclusion is a distinct step of the argument.

[Manuscript](proof.md) / [References](references.md)
