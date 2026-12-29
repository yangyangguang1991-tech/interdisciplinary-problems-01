# Two different primes in a three-factor mask

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-138](README.md) / [Main argument](proof.md) / [Sources](references.md)

## Two different primes in a three-factor mask

Consider a distinct-point mask of size $p^2q$ with $p,q$ different primes, divisible over the integer Laurent ring by the product of
$$
 \sum_{t=0}^{p-1}X^{te},\qquad
 \sum_{t=0}^{p-1}X^{tf},\qquad
 \sum_{t=0}^{q-1}X^{tg}.
$$
Here $e,f,g$ are the scaled steps of the factors, nonnegative and pairwise nonparallel of rank two. Write $Ae+Bf+Cg=0$ for their primitive integer relation.

**A sufficient condition for a rectangle.** If $q\mid C$ and $v_p(A)\ne v_p(B)$, the support is a full sum of three one-dimensional sets along $e,f,g$, of respective sizes $p,p,q$, up to translation. In particular it gives a forbidden rectangular list in the approximation problem.

Indeed the class of $g$ modulo $\mathbb Z e+\mathbb Z f$ has order $|C|$, since all integral relations are multiples of the primitive one. Grouping by cosets of that lattice preserves the first two factors and gives at most $q$ occupied cosets by divisibility of the mass of each by $p^2$. On every occupied line $x+\mathbb Z g$ the counts in the $q$ residues of its parameter are positive and equal by reducing the last factor modulo $T^q-1$. Different residues lie in different cosets because $q\mid C$. Hence there are exactly $q$ cosets, and each line meets all of them equally.

Each coset has $p^2$ points in independent $e,f$ coordinates. Every occupied coordinate line has equal counts across its $p$ parameter residues, hence at least $p$ points. Both projections thus have exactly $p$ values, and the coset is a Cartesian product. Each axis list represents every residue modulo $p$ once.

Project along the rational line of $g$. The projected masks agree for all cosets, including multiplicities. In a primitive coordinate of the projected lattice let $e,f$ project to $a,b$. Then $Aa+Bb=0$, so the valuations of $a,b$ are different. Suppose $v_p(a)<v_p(b)$ by interchanging the first two axes if needed. In the projected sumset, reduction modulo $p^{v_p(a)+1}$ splits it into $p$ translates of the projected second list, one per element of the first. Normalizing any such translate to minimum zero recovers the projected second list up to translation. The minima of the translates recover the first up to translation. The multipliers are fixed and nonzero, so the original axis lists normalized to minimum zero are common to all cosets.

Consequently the offsets of their minimum corners agree after projection. Their differences are in fact in $\mathbb Z g$. To see this, group by the lines $x+\mathbb Z g$ in the preceding equality of line counts. Within each Cartesian product the projection along $g$ is injective, since the two projected lists have distinct difference valuations. The corresponding minimum corners have the same projection and the line of one corner must meet each other product. This gives the asserted full sum.

**Why a further argument is needed.** Take $p=2$, $q=3$, $e=(1,1)$, $f=(2,4)$ and $g=f-e=(1,3)$. For $t=0,1,2$ put $(a_t,b_t)=(3,9),(9,3),(3,9)$ respectively. The twelve points
$$
 tg+\{0,a_t e\}+\{0,b_t f\},\qquad 0\le t\le2,
$$
satisfy all three divisibilities. Each piece supplies the two binary factors by oddness. In $(e,g)$ coordinates the first coordinate takes the four values $0,3,9,12$ once per piece. At each value the second coordinates are congruent to $t$ modulo three, giving the ternary factor. Distinct directions ensure coprime factors by splitting into univariate binomials along primitive axes. The binary coordinate valuations are also distinct in each original row. Yet no fixed two-point summand along $e$ exists. On the lines of second coordinate $0,1,2$ in $(e,g)$ coordinates the horizontal gaps are $3,9,3$. This example concerns the stated algebraic tests only. It gives no sequence of approximating sets.
