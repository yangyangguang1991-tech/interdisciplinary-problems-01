# Sources and related work

1. [Cambie, Gao, Kim and Liu](https://arxiv.org/pdf/2308.03748)
2. [Marzuola and Miller](https://arxiv.org/abs/0805.3493)
3. [Bessenrodt, Olsson and Sellers, unique path partitions](https://www.iazd.uni-hannover.de/fileadmin/iazd/Bessenrodt/Publikationen/BeOlSe.pdf#page=1)
4. [OEIS, strict knapsack partitions](https://oeis.org/A275972)
5. [Sloane and Sellers, non-squashing partitions](https://arxiv.org/abs/math/0312418)
6. [Chen, Kaplan, Lawson, O'Neill and Singhal](https://arxiv.org/abs/2211.17090)

## Related study

Yang-Guang Yang, [Stable integer subset sums](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A001), PC-IDP-01-A001, v1.0.0. Source and priority comparisons concern the identified versions.

## Results from the cited sources

- **OEIS, strict knapsack partitions**. OEIS A275972 identifies strict knapsack partitions. The sequence does not supply the proof of a structural counting assertion. [Checked material](https://oeis.org/A275972/internal)

## Signed unit dilations

[Cambie, Gao, Kim and Liu, Theorem 1.5](https://arxiv.org/pdf/2308.03748#page=2) gives the modular classification for a modulus one or three above a power of two. Here we use the first case. The bound on the ordinary sum, the restriction to one or three folds, the choices of signs and the tail test are separate steps.

The meromorphic continuation argument is a first-order instance of the theorem of Randé discussed by [Bell, Coons and Rowland](https://arxiv.org/abs/1210.2070). The decision procedure in this text includes its own proof of rationality in this case.

## Publication and version information

[Bell, Coons and Rowland, journal version of the Mahler function paper](https://cs.uwaterloo.ca/journals/JIS/VOL16/Bell/bell2.html).

## Statements in the cited versions

- **Theorem 1.2**. The Erdős distinct subset sums problem in a modular setting. PDF [p. 2](https://arxiv.org/pdf/2308.03748v1#page=2). Cambie, Gao, Kim and Liu prove an asymptotic lower bound with leading constant one third for distinct subset sums modulo a power of two plus a small shift. The error parameter and shift restriction matter.

- **Proposition 1 and Theorem 5**. Counting numerical sets with no small atoms. PDF [p. 3](https://arxiv.org/pdf/0805.3493v1#page=3), [p. 5](https://arxiv.org/pdf/0805.3493v1#page=5). Marzuola and Miller bound a numerical set between a monoid and its dual and count classes with specified small atoms. The counting argument concerns numerical sets with prescribed Frobenius number.

- **Theorem 1 and the distinct-parts enumeration**. On Non-Squashing Partitions. PDF [p. 2](https://arxiv.org/pdf/math/0312418v1#page=2), [p. 7](https://arxiv.org/pdf/math/0312418v1#page=7), [p. 10](https://arxiv.org/pdf/math/0312418v1#page=10). Sloane and Sellers credit the unrestricted partition identity to Hirschhorn and Sellers. They treat restrictions on distinct parts separately. Strict inequalities on partial sums require a separate translation.

- **Problem 1, Theorem 1.1 and Corollary 1.2**. Enumerating numerical sets associated to a numerical semigroup. PDF [p. 2](https://arxiv.org/pdf/2211.17090v2#page=2), [p. 3](https://arxiv.org/pdf/2211.17090v2#page=3). Chen, Kaplan, Lawson, O'Neill and Singhal study the anti-atom counting problem. Their interval inclusion cites an earlier proposition. The number of choices in the void is an upper bound.

## Earlier dyadic classification

Jamar Johnson, [*Dyadic rigidity and stable counts for distinct subset sums of small total*, fixed manuscript](https://github.com/alchemist2014/left-to-solve-research/blob/85b9417b3cb2579cd313af9d62d7ce49e630bb34/additive/dyadic-defect/dyadic-defect.tex), proves eventual constancy for each fixed positive defect and classifies the sets using a low valuation block, unchanged middle powers and legal translation increments at the top. For $2^k\ge10h$ and $2^s>h$, taking the least such indices, his sufficient dimension is $k+s+1$. His finite product over the $s$ carry positions gives the corresponding coefficient count, and his table includes all the values through $h=12$. The infinite product for a fixed coefficient stabilizes because nonzero increments at levels $j$ with $2^j>h$ cannot contribute. The eventual classification, the low-block and carry description, the finite counting product and the small counts are therefore shared with that manuscript. We make no priority claim for these results. For the modular powers-of-two criterion see also [Cambie, Gao, Kim and Liu, Theorem 1.4](https://arxiv.org/abs/2308.03748).
