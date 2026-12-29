# Coprime powering and uncanceled poles on a slice

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-145](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-145)

All powering exponents $d_i$ must be nonzero integers and the specialized numerator and denominator must both be nonzero Laurent polynomials. At order one coprimality alone would permit the constant specialization $z^0=1$, which annihilates the factor $z-1$ identically.

## Projection and the order of a zero

For a finite integer mask $F(\mathbf X)=\sum_u a_u\mathbf X^u$ choose an integral linear form $l$ and specialize $\mathbf X^u\mapsto z^{l(u)}$. This is a ring homomorphism of Laurent rings. If a product of factors divides $F$ and the specializations are nonzero, the order at $\xi\ne0$ is at least the sum of the specialized orders. For a required total order $m$ the exact tests on the projected mask are
$$
 \sum_u a_u l(u)^j \xi^{l(u)}=0,\qquad 0\le j<m.
$$
For $j=0$ set $l(u)^0=1$ also at zero, retaining the factor $\xi^{l(u)}$. Applying $(z\,d/dz)^j$ gives the displayed sums. In ordinary derivatives this operator is triangular with diagonal $\xi^j$ at $\xi$, hence the tests are equivalent to vanishing of all derivatives of orders below $m$. Negative exponents cause no problem at a nonzero root.

## Order bookkeeping

At a root of unity $\xi$ of order $q$ and an integer $d$ prime to $q$, $\xi^d$ again has order $q$. For integer Laurent polynomials the order is constant over primitive roots of order $q$ by the irreducibility of the corresponding cyclotomic polynomial, also after taking derivatives. The local factor $z^d-\xi^d$ has simple zero at $\xi$ for every nonzero $d$. Thus for products of rational factors $P_i(z^{d_i})/Q_i(z^{d_i})$ with $\gcd(d_i,q)=1$, the total order at $\xi$ equals
$$
 \sum_i\big(\operatorname{ord}_\xi P_i-\operatorname{ord}_\xi Q_i\big).
$$
When some $d_i$ shares a divisor with $q$, use orders at $\xi^{d_i}$ instead. A compensating mask needs the moment tests up to the negative part of the total order. For instance $(1+z^3)/(1+z)$ is regular at $-1$ with value three, whereas $(1+z^3)/(1+z)^2$ requires one compensating zero.

If the denominator is univariate and the numerator is Laurent in independent variables, divisibility by that denominator is equivalent to divisibility of every coefficient in the other variables by uniqueness of Laurent expansion. This supplies a slice test before identifying variables. The converse from one numerical specialization would require injectivity on the relevant coefficient span. These tests do not by themselves exclude all low-rank masks.

[Sources and related work](references.md)
