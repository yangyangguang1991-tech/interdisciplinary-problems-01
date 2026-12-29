# A rank-four obstruction from the binary matroid

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-414](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-414)

Use binary columns $1,2,4,8,3,5,9,14$ and test columns $1,14$. With $q=t^2$ and all weights $1/t$ the probes have positive inclusion covariance for sufficiently small $t>0$.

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

The test columns are positions one and eight of the displayed list, not two new copies. With binary rank $r$ and size $s$ each selected set contributes $t^{4+s-2r}$ after scaling its mass. The exponent is nonnegative since $r\le4$ and $r\le s$. For the four probe cells $00,10,01,11$ the coefficient vectors in increasing degree are $(12,26,19,6,1)$, $(8,24,24,8,0)$, $(16,30,16,2,0)$ and $(12,26,19,6,1)$. They can be computed by starting at span $\{0\}$ and taking the union with its translate by each selected column. The logarithm base two of the span size is the rank. The scaled determinant at zero is $12^2-8\cdot16=16$. Continuity and positivity of the multiplier for $t>0$ prove positive inclusion covariance for sufficiently small positive $t$.

## Two explicit tests

For the binary example represent columns by the four low bits of $1,2,4,8,3,5,9,14$, and test the first and last. With $q=t^2$ and all weights $1/t$, a set of size $s$ and rank $r$ contributes $t^{s-2r}$. Sum over all 256 sets by the two probe bits. Multiplying the joint-minus-product determinant by an appropriate power of $t$ gives the sign of

$$
(1-t)(1+t)^2(16-16t-68t^2-48t^3-11t^4-t^5).
$$

The last factor has negative derivative on the positive axis, is positive at zero and negative at one. The rational bracket in the result is checked by integer substitution. The ordinary columns include the independent set $2,4,8,3$.

For the graph test use ordinary edges $04,02,56,46,36,14,26,16$ and formal edges $e=05,f=13,i=34$. Write $I_{ab}(A)$ for the parallel nonloop indicator of probes $a,b$ after contracting $A$. For each ordinary subset add $I_{ei}(A)I_{fi}(E\setminus A)$ to the left count and $I_{ef}(A)+I_{ef}(A\cup\{i\})$ to the right. For a graphic matroid this compares the unordered endpoint-component pairs, excluding loops. The totals are 9 and 6. This is a counterexample to that coefficient test only.

[Manuscript](proof.md) / [References](references.md)
