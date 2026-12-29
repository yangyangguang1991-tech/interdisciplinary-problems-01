# Sources and related work

1. [Jamar Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893)
2. [Jamar Johnson, fixed source](https://github.com/alchemist2014/left-to-solve-research/blob/8ea41c00bb03b8aa4f5294c101cba96852e8e362/additive/weighted-blocks/paper.tex)
3. [Jamar Johnson, rectangle blocks](https://doi.org/10.5281/zenodo.25168371)
4. [Jamar Johnson, parameter table](https://github.com/alchemist2014/left-to-solve-research/blob/8ea41c00bb03b8aa4f5294c101cba96852e8e362/additive/prime-rectangle-blocks/edge/results.json)
5. [Jamar Johnson, Fourier gap](https://doi.org/10.5281/zenodo.25173018)
6. [Mann, roots of unity](https://doi.org/10.1112/S0025579300005210)
7. [Bjorn Poonen, decidability over local fields](https://math.mit.edu/~poonen/papers/millennial.pdf#page=4)
8. [Encyclopedia of Mathematics, fixed-prime decidability](https://encyclopediaofmath.org/wiki/P-adically_closed_field)

## Related study

Yang-Guang Yang, [Weighted sums, masks and translational tilings](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008), PC-IDP-01-A008, v1.0.0. Source and priority comparisons concern the identified versions.

## Results from the cited sources

- **Jamar Johnson, weighted blocks**. The weighted form uses one set and counts inputs up to permutations of equal coefficients. The step is common to the progressions. [Source](https://zenodo.org/records/25138893/files/weighted-blocks-v2.pdf)
- **Jamar Johnson, fixed source**. The pinned TeX identifies Jamar Johnson and version 2. It is compared with the corresponding deposit, not counted as a second independent result. [Source](https://raw.githubusercontent.com/alchemist2014/left-to-solve-research/8ea41c00bb03b8aa4f5294c101cba96852e8e362/additive/weighted-blocks/paper.tex). Revision 8ea41c00bb03b8aa4f5294c101cba96852e8e362.
- **Jamar Johnson, rectangle blocks**. The prime-dilate paper treats a bounded union of progressions with differing steps. Its quantifiers differ from the common-step analysis. [Source](https://zenodo.org/api/records/25168371/files/prime-rectangle-blocks-v8.pdf/content)
- **Jamar Johnson, parameter table**. The pinned edge table and the companion window table both match the local survey inputs byte for byte. The sweep checks only its specified parameter sets. [Source](https://raw.githubusercontent.com/alchemist2014/left-to-solve-research/8ea41c00bb03b8aa4f5294c101cba96852e8e362/additive/prime-rectangle-blocks/edge/results.json). Revision 8ea41c00bb03b8aa4f5294c101cba96852e8e362.
- **Jamar Johnson, Fourier gap**. This logarithmic lower bound assumes a fixed power saving in the sumset loss and editing budget. It must not be inferred from arbitrary little-oh losses. [Source](https://zenodo.org/api/records/25173018/files/fourier-gap-v2.pdf/content)
- **Mann, roots of unity**. The title, author, journal, volume, pages and DOI match the publisher record. Full-text priority comparison beyond this attribution is incomplete. [Source](https://api.crossref.org/works/10.1112/S0025579300005210)

## Minimal relations and weighted blocks

* [Mann, On linear relations between roots of unity](https://doi.org/10.1112/S0025579300005210), Mathematika 12, 107-117. The rational-coefficient statement is also given with proof by [Schwartz, Solymosi and de Zeeuw, Theorem 3.1](https://arxiv.org/pdf/1008.3671#page=4). Apply the order restriction within each minimal relation. It need not hold between two independently rotated blocks.

* [Poonen and Rubinstein](https://math.mit.edu/~poonen/papers/ngon.pdf). Lemma 1 explicitly invokes Mann. The independent order proof is in the source note.

* [Johnson, public project directory](https://api.github.com/repos/alchemist2014/left-to-solve-research/contents/additive/weighted-blocks). Catalog of paper, tests and Lean folders. A directory listing does not certify a classification.

## A classical input

The original reference is H. B. Mann, [On linear relations between roots of unity](https://doi.org/10.1112/S0025579300005210). [B. Poonen and M. Rubinstein, The number of intersection points made by the diagonals of a regular polygon, Lemma 1](https://math.mit.edu/~poonen/papers/ngon.pdf#page=7) explicitly identify the square-free order restriction in their setting as a consequence of Mann's Theorem 1. Here is the order argument, using the classical degree formula for cyclotomic fields.

Suppose $\sum_{i=1}^k a_i z_i=0$ with nonzero rational $a_i$, roots of unity $z_i$, and no nonempty proper vanishing subsum. Divide by $z_1$ and let $N$ be the least common multiple of the orders of all resulting roots. The claim is that $N$ divides the product of primes at most $k$. This includes $N=1$.

For a prime $p$ dividing $N$, write $N=p^e m$ with $p\nmid m$. Choose a primitive $p^e$-th root $\zeta$. Every normalized term is a rational coefficient times a power of $\zeta$ times an $m$-th root of unity. Group the exponents modulo $p$. We obtain $\sum_{j=0}^{p-1} C_j\zeta^j=0$ with $C_j\in K=\mathbb Q(\zeta_{N/p})$, where $\zeta_r$ denotes a primitive $r$-th root. The group at zero contains the first term. At least one other group is nonempty, since otherwise all orders divide $N/p$. Thus every nonempty group has nonzero coefficient by minimality of the relation.

Since $K(\zeta)=\mathbb Q(\zeta_N)$, the extension degree is $\varphi(N)/\varphi(N/p)$. If $e>1$ this is $p$, contradicting the nonzero relation of degree less than $p$. Hence $e=1$. Now the degree is $p-1$ and the minimal polynomial is $1+x+\cdots+x^{p-1}$. The coefficients $C_j$ must all coincide and be nonzero, so every group contains a term and $p\le k$. This proves the claim for every prime divisor of $N$. A nonminimal sum must first be split into minimal subsums. Rotations of different subsums need not agree. An order bound alone cannot enforce the simultaneous projection constraints in the arity problem.

## An internal coordinate matching

The argument using signed moments and the line that fixes zero is developed in the present [manuscript](article.tex). It assumes the specified nine-cell array. It makes no classification claim about unrestricted integer coefficients.

## Conics and exceptional slopes

Lenny Fukshansky, [Heights and quadratic forms, Cassels' theorem and its generalizations](https://www1.cmc.edu/pages/faculty/lenny/papers/cassels.pdf#page=2), Theorem 1.1, discusses the small-zero theorem of Cassels. The quantitative descent for a ternary form is included in the [manuscript](article.tex).

## Order constraint for a minimal relation

For the precise statement used here see [Schwartz, Solymosi and de Zeeuw, Theorem 3.1](https://arxiv.org/pdf/1008.3671#page=4), which gives a proof and credits [Mann](https://doi.org/10.1112/S0025579300005210). The following argument includes repeated roots. No assertion concerning first use in a subsequent classification is needed.

Let $\sum_{i=1}^k a_i\zeta_i=0$ with $a_i$ nonzero rational numbers and $\zeta_i$ roots of unity. Assume there is no nonempty proper vanishing subsum. Divide by $\zeta_1$, and let $m$ be the least common multiple of the orders of the resulting ratios. Write $m=p^a s$ with $p$ prime, $a\ge1$ and $p\nmid s$. Each ratio is a product of an $s$th root and a power of a fixed primitive $p^a$th root $\xi$. Group the terms according to this exponent modulo $p$. Their sum is $\sum_{j=0}^{p-1}B_j\xi^j$ with $B_j\in\mathbb Q(\zeta_{m/p})$, where $\zeta_{m/p}$ here denotes a primitive root of that order.

There are at least two occupied groups, since the first ratio is one and the full $p$-power must occur. Each occupied group has a nonzero coefficient by minimality. The cyclotomic degree ratio $\varphi(m)/\varphi(m/p)$ equals $p$ if $a>1$, making the relation impossible. Thus $a=1$. Now the degree is $p-1$ and $\xi$ has minimal polynomial $1+T+\cdots+T^{p-1}$ over the smaller field. All $B_j$ must be equal and nonzero, so $p\le k$. Hence $m$ divides the product of the primes at most $k$. For a nonminimal relation the statement applies separately to its minimal blocks. It gives no bound on ratios across different blocks.

The [nonparallel row argument](Rows.md) uses the residual nine-cell hypotheses. Its proof only concerns those hypotheses and makes no priority claim for the original weighted-block problem.

The [equal-level argument](Levels.md) starts from the nine-cell hypotheses. It treats the two slopes directly and uses no unproved implication from the weighted-block problem.

## Related rectangular obstructions

[Jamar Johnson, *Bounded unions of progressions cannot approximate nearly maximal sums of prime dilates*, version 8](https://github.com/alchemist2014/left-to-solve-research/blob/8ea41c00bb03b8aa4f5294c101cba96852e8e362/additive/prime-rectangle-blocks/paper.tex) treats pairwise coprime bases, and also several families with shared prime divisors. In particular, his two-base result covers the case in which each base has a prime divisor absent from the other. His slope divisibility conditions and the theorem in the section on two groups of shared primes also exclude some overlapping-support cases. The compression, Fourier zero windows, interior kernels and finite duality arguments are related to those results. No priority claim is made for the overlapping cases.

## Algebraic and finite arguments

[The Stacks Project, Lemma 53.10.3](https://stacks.math.columbia.edu/tag/0C6N) supplies the plane conic model in the smooth, projective, geometrically integral genus-zero case. It does not guarantee a rational point over the rationals. The [common-axis argument](Common-axis.md) uses rational matrix ranks and permutation tests, independently of a genus assumption.

The attribution to Mann uses the available extract and subsequent statements of the theorem. The original paper was not compared in full.
