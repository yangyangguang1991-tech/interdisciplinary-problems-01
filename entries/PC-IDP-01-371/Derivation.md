# A purely weak closure witness

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-371](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-371)

## The two determinants

Let $M$ be a finite matroid on an ordinary set $E$ of size $m$ and two labelled probes $e,f$. For $0<q<1$ and positive $w_i$, put $h=1-q$, $\nu(A)=|A|-r(A)$ and $z(A)=q^{\nu(A)}\prod_{i\in A}w_i$. Normalize on $A\subseteq E$ by $Z=\sum z(A)$. Write $X,Y$ for the indicators that $A$ spans $e,f$, respectively, and $I$ for the event that $e,f$ are parallel nonloops in $M/A$. Put

$$
 P=Z^2\mathbb E I,\qquad N=Z^2\operatorname{Cov}(X,Y),\qquad D=P-hN.
$$

The four masses for the two probe bits divided by $Z$ are the expectations of

$$
 1,\quad w_e(1-hX),\quad w_f(1-hY),\quad
 w_ew_f\big((1-hX)(1-hY)-hI\big).
$$

Indeed when neither is spanned the two increments of rank add unless the two become parallel, in which case only one rank is gained. If either is spanned the nullity changes add. The determinant of the undivided masses, in the order $00,10,01,11$ with convention $00\cdot11-10\cdot01$, is $-hw_ew_fD$. The determinant after dividing each mass by $Z$ is $-hw_ew_fD/Z^2$. Dividing the original determinant by the square of the undivided total gives the covariance of **inclusion**. The covariance of **closure** before insertion is $N/Z^2$.

## Passing to the appropriate minor

Split $E$ into weak and strong coordinates. Write $x_i=w_i$ on weak coordinates and $x_i=1/w_i$ on strong ones. Multiply each numerator by the product of $x_i^2$ over the strong coordinates. A monomial corresponds to two samples, with exponent on coordinate $i$ equal to the number of samples containing $i$ if weak and the number missing it if strong. On setting all variables outside $J$ to zero, delete the omitted weak elements and contract the omitted strong set $T$. All surviving terms acquire the common factor $q^{2\nu(T)}$, by $\nu(T\cup A)=\nu(T)+\nu_{M/T}(A)$. The closure and parallelism tests commute with this contraction.

For $P,D$ consider supports $J$ whose minor has a circuit containing both probes. For $N$ require in addition that its ordinary set spans each probe. Call these the admissible supports for the indicated numerator. On an inadmissible restriction the respective polynomial vanishes identically. Indeed if no common circuit exists the probes are in different direct components, so the law factors, and a parallel pair after contraction would lift to a common circuit. A missing span makes one indicator identically zero. Here we use the elementary circuit description of matroid components. To lift a circuit from a contraction, extend an independent set obtained by removing one of its elements by a basis of the contracted set. The fundamental circuit of the removed element contains all the surviving circuit members by minimality in the contraction. Thus the support of every nonzero term contains an inclusion-minimal admissible support.

## No strong element retained

Work after removing the discarded factors. For a minimal $P,D$ support with only weak coordinates, a common circuit uses every ordinary element, since deleting any unused one would preserve it. The restriction is this circuit. Its ordinary set $W$ is independent, it spans neither probe and the only crossing sample is $W$. Hence $N=0$ and the coefficient of $\prod_{i\in W}x_i$ in both $D$ and $P$ is one, including the empty product.

For a minimal $N$ support, choose a common circuit with ordinary part $W_0$. Extend $W_0$ to an ordinary basis $B$. Each probe is outside $\operatorname{cl}(W_0)$ but in $\operatorname{cl}(B)$. After contracting $W_0$ the two become parallel nonloops, so their fundamental supports on $B\setminus W_0$ coincide and are nonempty. To see the equality, removing any one basis element in that contraction tests the span of two parallel elements in the same way. Thus the ordinary supports $U,V$ of the two fundamental circuits on $B$ intersect. Their union already spans both probes and puts them in one component, since their fundamental circuits meet. Minimality forces the whole ordinary set to equal $U\cup V$, and hence to be independent.

Conversely, for an independent ordinary set covered by two such overlapping supports, deleting any member destroys at least one span. Independence makes the ordinary law a product with probabilities $p_i=w_i/(1+w_i)$. Consequently

$$
 N=\prod_{i\in U\cup V} w_i(1+w_i)
 \left(1-\prod_{i\in U\cap V}p_i\right).
$$

The exponent-one coefficient on the whole union is one. Disjoint supports instead give zero covariance.

## Recovering the supports from the tests

On an independent ordinary set a probe is spanned precisely when its entire fundamental support is present. The two containment events have joint probability $\prod_{i\in U\cup V}p_i$ and product of probabilities $\prod_{i\in U\cup V}p_i\prod_{i\in U\cap V}p_i$. Multiplying their difference by $Z^2$ gives the formula above. Every factor in the first product is positive and the second product is less than one exactly for nonempty overlap. Thus the covering and overlap conditions are both necessary for minimal positive support and sufficient for it.

[Manuscript](proof.md) / [References](references.md)
