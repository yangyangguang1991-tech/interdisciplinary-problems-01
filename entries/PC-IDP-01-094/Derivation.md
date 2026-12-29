# A finite census in dimension 243

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-094](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-094)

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

## Necessary equations in characteristic three

Suppose $q=3^n$ and equality holds. Put $\omega=\exp(2\pi i/3)$ and $\pi=1-\omega$. Write a normalized state as $c/\sqrt m$ with $|c_x|=1$ on a support $S$ of size $m$, zero elsewhere, and fix a supported coordinate to have phase one. For distinct $x,y\in S$ the reconstruction formula gives

$$
 q c_x\overline{c_y}=\sum_{(a,b)\text{ supported}}\chi\big(a(x^2-y^2)+b(x-y)\big)\in\mathbb Z[\omega].
$$

The norm of $A+B\omega$ is $A^2-AB+B^2$, congruent to $(A+B)^2$ modulo three. Divisibility of the norm by three implies divisibility of the element by $\pi$, since the quotient by $(\pi)$ is $\mathbb F_3$. Dividing by $\pi$ lowers the norm by a factor three. The sum has norm $3^{2n}$, hence is $\pi^{2n}$ times an element of norm one. Since $\pi^2=-3\omega$ and $(2A-B)^2+3B^2=4$ gives just the six units, $c_x=s_x\omega^{d_x}$ with $s_x\in\{1,-1\}$ and $d_x\in\mathbb F_3$.

For any $a,b$ the unnormalized amplitude

$$
 L(a,b)=\sum_{x\in S}s_x\omega^{d_x-\operatorname{Tr}(ax^2+bx)}
$$

has norm zero or $q$, so $\pi^n$ divides it. For $n\ge2$, reduce modulo $\pi^2$. First $\sum s_x$ is zero modulo three by reducing modulo $\pi$, so it already vanishes modulo $\pi^2$. Use $\omega^j\equiv1-j\pi\bmod\pi^2$ and vary $a,b$ independently. Nondegeneracy of the trace pairing gives

$$
 \sum s_x\equiv0\pmod3,\qquad
 \sum s_xd_x=0,\qquad \sum s_xx=0,\qquad \sum s_xx^2=0.
$$

The last two sums are in the full field. These are necessary conditions. Sufficiency requires the amplitude test or a separate proof.

## From phase representatives to rays

Let $S$ have $m=(q+1)/2$ sites. Its sum divided by $m$ recovers a unique additive center because $3$ does not divide $m$. Translation by $t$ adds $t$ to this center. In particular no nonidentity translation fixes a support. On the translated support the phases $\operatorname{Tr}(ax^2+bx)+c$ have rank $2n+1$ whenever the reported pivot test succeeds. To see why this rank is enough, subtract the unique phase matching the labels at the pivot sites. This gives exactly one representative per coset. Distinct representatives cannot be equivalent since their difference would be a phase vanishing at every pivot. Removing the one-dimensional constant subgroup leaves $3^{2n}$ projective phase choices. A global change of sign reverses every sign simultaneously and must already have been identified in the normalized sign list. These arguments give the multiplier $q\cdot3^{2n}=q^3$ for such a list, once the signed-word enumeration and full rank on passing supports are verified.

## Application to the stated problem

The rank distribution requires $550792+2\cdot3^5=551278$ weighted phase tests. The two exceptional quotient spaces have dimension five and are not counted as one each. For each passing class the unique translation and full phase rank yield $243^3=14348907$ rays. A total passing weight of $121$ gives $1736217747$. A second pass through a generated hit list checks the phase test on that list. The generator's completeness must be justified independently of this agreement.

[Manuscript](proof.md) / [References](references.md)
