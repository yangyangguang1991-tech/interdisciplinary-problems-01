# Minimal deletion and contraction witnesses

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-369](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-369)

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

## The support test

For a fixed monomial with support $J$, restricting outside $J$ preserves its coefficient including the displayed contraction factor. If the appropriate admissibility test fails there, the coefficient is zero. Otherwise repeatedly remove any member whose removal still passes the test. This terminates at a minimal admissible support, since admissibility is upward closed. Indeed a common circuit lifts through contraction and survives reversal of deletion. A span lifts on restoring contracted elements to the ordinary set. The original monomial is divisible by the square-free monomial of the resulting support. No uniqueness of the minimal support is assumed.

[Manuscript](proof.md) / [References](references.md)
