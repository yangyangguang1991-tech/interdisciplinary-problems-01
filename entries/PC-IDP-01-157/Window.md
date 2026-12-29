# Binary translations and a tiled mask of mass four times a prime square

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-157](README.md) / [Paper](Window.pdf) / [TeX](Window.tex) / [Sources](references.md)

## A distinction between division and nonnegative division

Call $u\ne0$ a binary translation of a finite mask $F$ on an integer lattice if $F=(1+X^u)H$ for a finite mask $H$ with nonnegative integer coefficients. For a zero-one mask this is a disjoint union of two translates. A factor in the Laurent polynomial ring need not have such a quotient.

**Proposition.** For each odd prime $p$ there is a zero-one mask on the plane of mass $4p^2$ satisfying the following properties. Its support tiles the integer lattice by a rectangular translation lattice. Every occupied horizontal line contains four points with the same horizontal centroid. Its polynomial on each such line is divisible by both $1+X$ and $1+X^2$. Nevertheless no binary translation exists in any direction.

Use rows $0\le j<p^2$. In row zero put the four abscissas
$$
 B=\{-12,-3,6,15\}.
$$
In every other row put
$$
 A=\{0,1,2,3\}.
$$
The centroid in either row type is $3/2$. Both types give a complete system of residues modulo four, so the whole set represents the quotient by $4\mathbb Z\times p^2\mathbb Z$ exactly once. Subtracting the unique representative of any integer point gives its unique translation. In particular these translates tile. The two row polynomials are
$$
 A(X)=(1+X)(1+X^2),\qquad
 B(X)=X^{-12}(1+X^9)(1+X^{18}).
$$
The two factors of $A(X)$ divide the respective factors in parentheses in $B(X)$ because nine is odd. Even the signed quotients by the candidate factors have equal mass and equal normalized first moment across rows. Indeed evaluation at one gives mass two, and differentiating the product shows that the normalized first moment after division by $1+X^d$ is $3/2-d/2$ for $d=1,2$.

Suppose a nonnegative factorization exists with $u=(d,e)$. Each position of the quotient pairs its unshifted copy with its shifted copy. The coefficients being zero or one force these pairs to be disjoint and cover every point. If $e=0$, the nonzero absolute gap must be a difference in both types of row, which is impossible since the positive difference sets are $\{1,2,3\}$ and $\{9,18,27\}$. If $e\ne0$, reverse the step if necessary to make $e>0$. The four points in the lowest row must all be unshifted. Their partners must be in row $e$, which either does not exist or has diameter three, whereas the required translate has diameter twenty-seven. Both cases are impossible.

## An exact decision procedure

For a nonempty finite integral mask with nonnegative coefficients in any dimension, every possible translation vector occurs as a difference of occupied positions. Fix one of these differences $u$. On each occupied coset of $\mathbb Zu$ choose an origin and index positions by the integer multiple of $u$. Keep zero coefficients between occupied positions. If $a$ and $b$ are the least and greatest occupied indices, start with $h_{a-1}=0$ and form
$$
 h_j=f_j-h_{j-1},\qquad a\le j\le b .
$$
The factor exists exactly when every computed coefficient is nonnegative and $h_b=0$ in every occupied coset. Necessity follows from $f_j=h_j+h_{j-1}$ and the vanishing of $f_{b+1}$. Conversely extend the computed coefficients by zero outside each interval, and by zero on empty cosets. The resulting mask is finite, nonnegative and has the required product. Thus testing all differences in a prescribed direction, or all directions, terminates. The argument allows nonprimitive steps.

## Scope

The example separates signed divisibility and first moments from nonnegative division even for a tile with a prescribed mass. It addresses precisely the two displayed horizontal divisibilities. It does not assert that every additional projection constraint arising from a weighted sum problem holds for this tile. The finite decision procedure needs no assumption on such projections.

Run **python -B windows.py** with Python 3.11 or later and assertions enabled. The program checks every occupied difference for the examples with $p=3,5,7$ and compares the recurrence with direct pairing on short binary rows. The argument above covers all odd primes.
