# Two nonparallel matchings cannot both preserve rows at distinct binary levels

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162)

[Paper](Rows.pdf) / [TeX](Rows.tex) / [Examples](rows.py) / [Output](rows.txt)

## Statement

Place four labels with integral coordinates $(s,t)$ in each cell $(i,j)$ of a three by three array. The coordinates are $i,j$ modulo three, respectively. The multiset of $s$ in a cell depends only on $i$, and the multiset of $t$ only on $j$. In each group $i+j$ modulo three, partition the labels into pairs within one cell and triangles with one label in each cell of the group. Within any such piece the value $x=s+t$ is constant. Repetitions are allowed. No binary conditions on the pairs or triangles are needed.

Suppose two perfect matchings have displacements equal to odd multiples of their respective fixed integral step vectors. The directions are nonparallel, and each vector has nonzero first coordinate, second coordinate and coordinate sum. Write $v_2$ for the valuation at two, also on nonzero rationals.

**Theorem.** If the first coordinates of the steps have distinct binary valuations, the two matchings cannot both preserve the rows. Equivalently, if both preserve rows, the first-coordinate levels must agree. By exchanging coordinates the same conclusion holds for columns and second-coordinate levels.

The formulation also covers the normalization in which all coordinates are multiples of $3^\alpha$ and their residues are read after division by $3^\alpha$. Divide first. Along each primitive integral direction the resulting displacements still have integer multipliers with a fixed binary valuation, since division was by an odd number. Taking the primitive direction times that power of two gives an integral step as in the statement.

## Two common polynomials

Assume both matchings preserve rows. Call their slopes in the $(s,t)$ plane $\lambda,\mu$ in order of increasing first-coordinate level $a<b$. Both slopes are finite, nonzero, distinct from each other and different from $-1$.

Encode a list of integers by the sum of the corresponding powers of an indeterminate $X$, retaining multiplicities. Negative exponents are allowed. Let $T$ be the polynomial for the twelve second coordinates in a row. It is independent of the row because each column supplies its own fixed list. Let $P$ be the polynomial for the twelve values of $s+t$ in a row, reduced modulo two. This too is independent of the row. In fact the pairs cancel in each cell and the triangles give the same list in all three cells of each group. Every row sees all three groups.

Crucially, $P\ne0$. For one row encode its labels by $\sum X^s Y^t$ over the integers. Each matching supplies a factor $1+X^uY^v$ for its step $(u,v)$ by summing the matched pairs. The factors for the two directions are relatively prime. In a unimodular basis with first vector the primitive direction of one step, the first binomial depends only on the first variable. None of its nonconstant factors can divide the other binomial, whose two coefficients in the second variable are units. Unique factorization gives divisibility by the product. On setting $X=Y$, both specialized factors are nonconstant and their product has value four at one. After removing Laurent monomials their product is monic. If the projected polynomial had all coefficients even, the product would divide half that polynomial over the integers by monic division. At one this would give $4\mid6$, impossible.

Two consequences will be used. Two rows cannot be translates of one another purely in $s$, since their common nonzero $P$ would then be invariant under a nonzero translation. Also, for a nonzero Laurent polynomial the centre of a reflection symmetry is unique. It is half the sum of the extreme exponents. We use half-integral exponents for centring, or equivalently double all exponents first.

## The two shapes of a row

In any row, split the first coordinates into classes modulo $2^a$. In each class the two children modulo $2^{a+1}$ have equal size by the first matching. They have even size by the second. Every multiplicity is a multiple of three because the same first-coordinate list occurs in all three cells. Therefore the twelve labels form a single parent with two children of six. In a given child, the second matching pairs classes at level $b$ in the same way. More explicitly, in each class modulo $2^b$ the children modulo $2^{b+1}$ have equal sizes divisible by three. Hence the child of six has two distinct first coordinates, three occurrences of each. Their difference has valuation $b$. Each of these first coordinates occurs once in every column.

Write the first coordinates in the two children as $A\pm u/2$ and $B\pm v/2$, where $0<u\le v$. The slopes imply that in each child the second-coordinate lists over its two first coordinates are translates by $\mu u$ or $\mu v$. Thus the two children, as multisets of points, have the form
$$
 (A,R)+\{\pm(u,\mu u)/2\},\qquad
 (B,S)+\{\pm(v,\mu v)/2\}.
$$
Here $R,S$ are three-element lists of second-coordinate midpoints, and both signs are taken for every element. Each list consists of three distinct values, since the second coordinates over a fixed first coordinate are distinct modulo three. Let $R_0,S_0$ be their means. The other matching equates the two lists of $t-\lambda s$, so with $w=B-A$ we have
$$
 S_0-R_0=\lambda w,\qquad
 R+\{\pm(\mu-\lambda)u/2\}
   =S-\lambda w+\{\pm(\mu-\lambda)v/2\}.                             \tag{1}
$$
These are multiset identities. Means of triples may be rational. Polynomial cancellation with rational exponents below is justified by clearing a common denominator.

**Equal widths.** If $u=v$, cancellation in (1) gives $S=R+\lambda w$. Hence the row is a triple translated by the four sign combinations of two centred segments, together with the overall first-coordinate shift $(A+B)/2$. The segments have vectors $(u,\mu u)$ and $(w,\lambda w)$. If $C=(A+B)/2$ and $R'=R+\lambda w/2$, the quotient of the row polynomial $P$ by the reduction $\bar T$ of $T$ modulo two is
$$
 \frac{P}{\bar T}
 =X^C\frac{[(1+\mu)u][(1+\lambda)w]}{[\mu u][\lambda w]},
 \qquad [r]=X^{r/2}+X^{-r/2}.                                      \tag{2}
$$
Indeed the common factor from $R'$ cancels. Its reduction is nonzero because its length is odd, and all four bracket arguments are nonzero. The ratio on the right after removing $X^C$ is invariant under inversion $X\mapsto X^{-1}$. Therefore the quotient and its inverse-variable image determine $2C$ by division. Two equal-width rows would have the same $C$, impossible since $C$ is the mean of the four first coordinates in a cell and reduces modulo three to the row index. There is at most one such row.

**Unequal widths.** If $u<v$, view (1) as a common list of six positions paired at two distinct absolute gaps. Label coincident positions separately. Alternating cycles in the two pairings cannot have length two, so there is one cycle of length six. Closing it gives a signed sum with three terms of each gap. The absolute signed multiplicities are one and three in some order, so $v=3u$. Put $e=(\mu-\lambda)u\ne0$. Dividing the two-term factors in (1) over the integers now gives the polynomial for $R$ from that for $S-\lambda w$ by multiplication by
$$
 X^{-e}-1+X^e .
$$
Nonnegativity requires each position of the latter triple to have a neighbour at distance $|e|$. Three distinct positions with this property must be consecutive on one such progression. Thus $S$ and $R$ are symmetric triples of spacings $|e|$ and $2|e|$, respectively. The second coordinates over a fixed first coordinate show that $e$ is an integer prime to three. The first coordinates in a row are congruent modulo three, so $3\mid u$. Moreover $v_2(w)=a$, since the two lower endpoints differ at level $a$ and the change from that difference to $w$ is $u$.

At fixed $\lambda,\mu,u,w$ the common $T$ determines an unequal-width row up to a pure first-coordinate translation. Indeed $R_0,S_0$ are determined by their difference $\lambda w$ and the mean of $T$. The two triples and their offsets in the display preceding (1) are now specified.

## The second and third centred moments

In an unequal-width row let $V_A,V_B$ be the variances of the second coordinates in the two children with equal weights per label. By the independent sign choices,
$$
 V_A=\tfrac83 e^2+\tfrac14\mu^2u^2,\qquad
 V_B=\tfrac23 e^2+\tfrac94\mu^2u^2.
$$
The children are symmetric about their respective means. Their second-coordinate means differ by $\lambda w$. Consequently the common second and third centred moments of $T$ are
$$
 V=C_0u^2+\tfrac14\lambda^2 w^2,\qquad
 J=\tfrac34\lambda w(V_B-V_A),\qquad
 C_0=\tfrac53(\mu-\lambda)^2+\tfrac54\mu^2 .
$$
Here $V_B-V_A=2\lambda(2\mu-\lambda)u^2$. Assume first $\lambda\ne2\mu$. Two unequal-width rows with parameters $u,w$ and $u',w'$ must then have $wu^2=w'u'^2$. If $w=w'$ the rows are translates, already impossible. Otherwise substitution in the variance identity and cancellation give
$$
 4C_0u^2=\lambda^2 w'(w+w').                                         \tag{3}
$$
The right side has odd binary valuation. Indeed $v_2(w)=v_2(w')=a$ and $w'/w$ is a square of a rational unit at two, hence one modulo eight. The left side has even valuation. To see this, use
$$
 4C_0=\tfrac53\{(2(\mu-\lambda))^2+3\mu^2\}.
$$
Unequal valuations of the two summands give an even minimum. For equal valuations divide out their common power of two. The remaining sum is four modulo eight, adding precisely two to the valuation. This contradicts (3). Thus at most one row has unequal widths. The equal-width case supplies at most one other row, proving the theorem unless $\lambda=2\mu$.

## The exceptional slope ratio

Suppose $\lambda=2\mu$. In each unequal-width row set $r=\mu u$ and $s_0=(1+\mu)u$. Here $|r|=|e|$, so $r,s_0$ are nonzero integers prime to three. In the narrow child the six second coordinates come from a triple of spacing $2|r|$ with a shift of $|r|$ between its copies. In the wide child the spacing is $|r|$ and the shift is $3|r|$. Both lists are six-term progressions of spacing $l=|r|$. Their means are separated by $h=|\lambda w|$, a positive integer. Thus, after shifting its minimum to zero, $T$ equals
$$
 (1+X^l+X^{2l}+X^{3l}+X^{4l}+X^{5l})(1+X^h),
 \qquad v_2(h)\le v_2(l).                                            \tag{4}
$$
The inequality follows from $a+1\le b$. In this paragraph factorization is over the integers with multiplicities.

The representation in (4) is unique under this inequality. Suppose there is another with $l'>l$. The least positive exponent is $\min(l,h)$, so $h'=\min(l,h)$. If $h<l$, cancelling the common binomial contradicts $l'>l$. If $h=l$, the least positive term has multiplicity two on one side and one on the other. In the remaining case $h>l$, cancel $1+X^l$. The product $(1+X^{2l}+X^{4l})(1+X^h)$ must be a six-term progression of spacing $l'$. Hence $l'$ divides $2l$, forcing $l'=2l$. To fill this progression $h=6l$, which violates the valuation bound. With $l$ determined, cancellation gives $h$ as well.

Consequently every unequal-width row has the same $u$ and the same $|w|$. For each sign of $w$ at most one such row is possible by the translation obstruction. Three rows therefore require exactly one equal-width row and two unequal-width rows with opposite signs.

The equal-width row implies that $P$ has a reflection symmetry. Indeed $T$ is symmetric by (4), and (2) gives the conclusion. We prove that the projected polynomial of an unequal-width row has no such symmetry, even after reduction modulo two.

Centre the projected list at the average of its two child means, and put $d=(1+\lambda)w\ne0$. In the following calculation all coefficients are in the field of two elements. The polynomial becomes
$$
 X^{-d/2}D+X^{d/2}E,\qquad
 D=[s_0]H(2r),\quad E=[3s_0]H(r),\quad H(c)=X^{-c}+1+X^c .
$$
These formulas follow by projecting the triple and its two signs in each child. Since $[3s_0]=[s_0]H(s_0)$ and $H(2r)=H(r)^2$ in this field, $D/E=H(r)/H(s_0)$. If reflection about $k$ preserved the polynomial, comparison with $X^{2k}$ times its inverse-variable image would give
$$
 \frac{[d-2k]}{[d+2k]}=\frac{H(r)}{H(s_0)}.                           \tag{5}
$$
Neither bracket can vanish because their vanishing would be simultaneous and $d\ne0$. The exponents are dyadic rationals since the child means are midpoints of integer lists and the reflection centre is determined by extremes. Multiply the arguments of all brackets and all $H$ by the same power of two to clear denominators, leaving the notation unchanged. This shifts all relevant binary valuations equally and preserves the units at three.

For a nonzero integer $n$, the order of $[n]$ at a root of unity of odd order $m$ over an algebraic closure of the field of two elements is $2^{v_2(n)}$ if $m$ divides $n$, and zero otherwise. Indeed up to a monomial the bracket is $1+X^{|n|}$, and its odd part has simple roots. We may clear any remaining half exponents using a further common scaling. For $n$ prime to three, the identity $H(n)=[3n]/[n]$ shows that all its roots have orders divisible by three exactly once.

At one, (5) forces the same valuation $j$ for $d-2k,d+2k$. Their sum gives $v_2(d)\ge j$. At a primitive cube root the left side of (5) has order zero or $\pm2^j$, whereas the right side has order
$$
 2^{v_2(r)}-2^{v_2(s_0)}.
$$
If this is nonzero then $j=\min(v_2(r),v_2(s_0))$. Before scaling, unequal valuations imply that $\mu$ is integral at two, since a negative valuation for $\mu$ gives that same valuation for $1+\mu$. Of the two consecutive elements $\mu,1+\mu$ exactly one is a unit at two. Thus $j=b$ before scaling, whereas $v_2(d)=v_2((1+2\mu)w)=a<b$. This is impossible.

If the difference is zero, the two bracket arguments in (5) have the same divisibility by three. They must also have the same odd part after removing powers of three, since the right side has order zero at every root of order prime to three. Explicitly, test every odd divisor prime to three of either argument as a root order. The powers of three in the two arguments must agree as well, by testing orders $3^i$ with $i\ge2$ and using the test at three. These roots exist and have the indicated orders because $X^m-1$ is separable for odd $m$ and its roots form a cyclic group. The arguments therefore have equal absolute value. The left side is one, so $H(r)=H(s_0)$. Comparing extremes gives $|\mu|=|1+\mu|$, forcing $\lambda=2\mu=-1$. This contradicts the nonzero coordinate sum. The reflection is impossible, proving the theorem.

## Checks and scope

The proof uses no exhaustive search. Run **python -B rows.py** with Python 3.11 or later and assertions enabled. Compare **rows.txt**. The script illustrates the six-label pairing, the centred moments, the factorization in (4) and the absence of reflection in the exceptional family. It also includes a deliberately ambiguous progression when the valuation restriction is dropped.

For the surrounding problem see [Jamar Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893) and Yang-Guang Yang, [the residual matching question](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162) and [parallel directions](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-162/Parallel.md). The present argument treats a nonparallel pair. It leaves equal first-coordinate levels and pairs of directions not jointly preserving rows or columns outside the conclusion. No general arity classification or claim of priority is made.
