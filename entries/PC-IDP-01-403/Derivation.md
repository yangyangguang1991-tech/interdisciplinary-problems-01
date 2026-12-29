# A failed response bound with three tests

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-403](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-403)

In a seven-vertex example the proposed coefficient bound has left side 9 and right side 6.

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

Number the eight ordinary edges in the displayed order from bit zero to bit seven. The simultaneous crossing masks are $21,23,53,55,85,117,149,151,213$. The crossing masks for the other comparison without the extra edge are $53,55,117$, and with it present are $133,135,197$. To obtain a list, first make each vertex its own class. For every set bit merge the two endpoint classes and discard any test pair collapsed to a loop. Compare the unordered pairs of surviving classes for equality. This gives $9>3+3$ and refutes the indicated counting bound. It makes no assertion against the underlying probabilistic conjecture.

## Two explicit tests

For the binary example represent columns by the four low bits of $1,2,4,8,3,5,9,14$, and test the first and last. With $q=t^2$ and all weights $1/t$, a set of size $s$ and rank $r$ contributes $t^{s-2r}$. Sum over all 256 sets by the two probe bits. Multiplying the joint-minus-product determinant by an appropriate power of $t$ gives the sign of

$$
(1-t)(1+t)^2(16-16t-68t^2-48t^3-11t^4-t^5).
$$

The last factor has negative derivative on the positive axis, is positive at zero and negative at one. The rational bracket in the result is checked by integer substitution. The ordinary columns include the independent set $2,4,8,3$.

For the graph test use ordinary edges $04,02,56,46,36,14,26,16$ and formal edges $e=05,f=13,i=34$. Write $I_{ab}(A)$ for the parallel nonloop indicator of probes $a,b$ after contracting $A$. For each ordinary subset add $I_{ei}(A)I_{fi}(E\setminus A)$ to the left count and $I_{ef}(A)+I_{ef}(A\cup\{i\})$ to the right. For a graphic matroid this compares the unordered endpoint-component pairs, excluding loops. The totals are 9 and 6. This is a counterexample to that coefficient test only.

[Manuscript](proof.md) / [References](references.md)
