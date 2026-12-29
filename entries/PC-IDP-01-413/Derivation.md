# Quantitative use of a rank-three theorem

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-413](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-413)

For a simple matroid of rank three, distinct probes, positive ordinary weights and $0<q<1$, the decomposition of Zhao and Zhou implies $D\ge q^5P$. If $P>0$, this gives $D/P\ge q^5$.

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

At fixed positive $x$ the rank-three decomposition used below has the form $\Delta W=h^2\Delta S+qh\mathcal R$. Both sides before removing the $qh$ factor have degree at most four in $q$. Hence $\deg_q\mathcal R\le2$. Evaluating the polynomial identity after dividing by $h$ is legitimate even at $q=1$. The probe variable change $x_i=qw_i$ contributes $q^2$ to the determinant and the displayed factor $q$ gives one more power. Nonnegativity of the coefficients gives $\mathcal R(q,x)\ge q^2\mathcal R(1,x)$, supplying the last two powers. This is a deduction from the cited rank-three decomposition under its simplicity assumption. It does not extend that decomposition to rank four.

## The cited rank-three input

For rank at most three add independent coloops if needed. Their factors cancel. Write $x_i=qw_i$ and

$$
W(q,x)=\sum_A q^{3-r(A)}x_A,\qquad S(x)=W(0,x),
$$

now including the two probe variables. For a simple rank-three matroid Zhao and Zhou's Proposition 3.2 and their spanning-set theorem give

$$
\Delta W=h^2\Delta S+qh\mathcal R(q,x),\qquad
 \Delta W=W_eW_f-WW_{ef},
$$

with $\Delta S\ge0$ on positive weights and $\mathcal R$ coefficientwise nonnegative in $q,x$. Evaluate at zero probe weights. The four polynomials $W,W_e,W_f,W_{ef}$ have $q$ degrees at most $3,2,2,1$ since the probes are not parallel. Therefore $\deg_q\mathcal R\le2$. Use $P_W,D_W$ for the crossing and difference numerators with ordinary $W$ masses. Changing variables in the probe determinant gives $q^2\Delta W=hD_W$. Divide out $h$ and let $q$ tend to one at fixed $x$. This gives $\mathcal R(1,x)=P_W(1,x)$, so

$$
D_W\ge q^3\mathcal R(q,x)\ge q^5P_W(1,x)\ge q^5P_W(q,x).
$$

The last step uses nonnegative exponents in the ordinary masses. The common normalization cancels in the ratio when $P>0$.

The inequality without division includes $P=0$. For example, let the matroid be free on three elements with two of them used as probes. Neither probe is spanned by any ordinary subset. The probes are never parallel in the contraction, so $N=P=D=0$ and the quotient is undefined. If the probes lie on a common circuit, contracting the other members of that circuit makes them parallel nonloops. This contraction event has positive weight, so $P>0$.

[Manuscript](proof.md) / [References](references.md)
