# A coefficient upper bound for overlapping forest tests

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-187](README.md) / [Main argument](proof.md) / [Sources](references.md)

## A coefficient upper bound for overlapping forest tests

Assume a vertex cover of size at most three or a cover of size at most four missing at most one of the three distinct sites $o,i,v$. One may also make the two-terminal edge replacements allowed by the [marked-cover theorem](Marked.md), imposing the cover condition before the replacements. For weighted unrooted forests test $ov$ and $iv$, with means $x,y$, covariance $c$ and crossing probability $p$ that only $o,i$ join. Then
$$
 Z_F^2(c-xp),\qquad Z_F^2(c-yp),\qquad Z_F^2(p-c)
$$
have nonnegative coefficients in all edge weights.

Indeed denote by $N,A,B,C,D$ the forest sums for all separate, only $ov$, only $iv$, only $oi$, and all joined. The three polynomials are respectively
$$
 DN-A(B+C),\qquad DN-B(A+C),\qquad C(N+B+C)-\{DN-A(B+C)\}.
$$
For example $Z_F^2c=DN+DC-AB$. Apply equation (6) of the marked-cover theorem with roots $o,v$ and mark $i$. The first expression is its defect in the forest limit. The third is the limit of its attachment margin $C[N+B+C+q(A+D)]-(1-q)[DN-A(B+C)]$, using the corresponding scaled random-cluster sums before passing to the limit. Exchanging $o,i$ gives the second. To justify each limit substitute $q w_e$ and divide each single sum by $q^n$. The contribution of an edge set acquires the factor $q$ raised to its cycle rank. Thus the coefficients converge individually and preserve nonnegativity. The stronger upper bound here uses a shared endpoint.
