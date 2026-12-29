# Coloring after contraction of the largest flat

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-388](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-388)

With the maximal flat and its coloring fixed, the quotient has no nonempty doubly spanned flat.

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

## Derivation

Let $H$ be the greatest flat and $B$ an ordinary flat containing it. For either color $C$ we have $r(B\cap C)=r(H\cup(B\cap C))$, since $H\cap C$ spans $H$. The equality $r(B\cap C)=r(B)$ therefore holds precisely when the portion of color $C$ in $B\setminus H$ spans that flat in the contraction. Intersect these equivalences for both colors. By the correspondence of flats above $H$ with flats in $M/H$, a larger flat exists exactly when the quotient contains a nonempty doubly spanned flat. In particular admissibility of the outside coloring is independent of which internal spanning coloring was fixed.

[Manuscript](proof.md) / [References](references.md)
