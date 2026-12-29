# Sources and related work

1. [Cambie, Gao, Kim and Liu, Conjecture 1.1 and Section 7](https://arxiv.org/pdf/2308.03748#page=9)
2. [Journal version](https://doi.org/10.4064/aa231107-13-9)
3. [Glaudo and Kravitz, reconstruction](https://arxiv.org/abs/2305.11062)
4. [Schaeffer, Entire Functions, Theorem 3](https://msp.org/pjm/1956/6-2/pjm-v6-n2-p14-s.pdf)
5. [Jamar Johnson, composite shift](https://zenodo.org/records/24753024)
6. [Jamar Johnson, classification](https://zenodo.org/records/24755355)
7. [Jamar Johnson, counting](https://zenodo.org/records/24755584)
8. [Jamar Johnson, thresholds](https://zenodo.org/records/24757927)
9. [Jamar Johnson, shift four](https://zenodo.org/records/24756450)
10. [Jamar Johnson, shift five](https://zenodo.org/records/24753738)
11. [Jamar Johnson, shift six](https://zenodo.org/records/24756183)
12. [Jamar Johnson, shift seven](https://zenodo.org/records/24754114)
13. [Jamar Johnson, even shifts](https://zenodo.org/records/24755784)
14. [Jamar Johnson, shift ten](https://zenodo.org/records/25127093)
15. [Jamar Johnson, even-group chains](https://zenodo.org/records/24760785)

## Related study

Yang-Guang Yang, [Modular subset sums and omitted residues](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002), PC-IDP-01-A002, v1.0.0. Source and priority comparisons concern the identified versions.

## Results from the cited sources

- **Jamar Johnson, composite shift**. Johnson gives a negative answer for each composite odd part. The construction is prior work for the shifted counting obstruction. [Checked material](https://zenodo.org/api/records/24753024/files/modular-subset-counting.pdf/content)
- **Jamar Johnson, classification**. Fixed positive odd shifts and sufficiently large rank. The classification is up to signs and a common unit. Counts use ordinary sets. [Checked material](https://zenodo.org/api/records/24755355/files/odd-shift-classification.pdf/content)
- **Jamar Johnson, counting**. An eventual polynomial count is stated for odd shifts above one, with degree equal to the number of prime factors counted with multiplicity minus one. The general even lift does not follow. [Checked material](https://zenodo.org/api/records/24755584/files/odd-shift-exact-counts.pdf/content)
- **Jamar Johnson, thresholds**. The rank bound for a specified signed run and the classification of entire systems have different quantifiers. [Checked material](https://zenodo.org/api/records/24757927/files/effective-odd-shift-cutoffs.pdf/content)
- **Jamar Johnson, shift four**. Theorem 1 covers shift four at rank four and from rank six. Rank five has an extra signed-unit class and an extra count of 64. [Checked material](https://zenodo.org/api/records/24756450/files/shift-four-classification.pdf/content)
- **Jamar Johnson, shift five**. The shift-five classification has three eventual signed-unit classes. The observing conjecture is credited in the paper to Cambie, Gao, Kim and Liu. [Checked material](https://zenodo.org/api/records/24753738/files/five-hole-classification.pdf/content)
- **Jamar Johnson, shift six**. Theorem 1 at rank at least seven counts ordinary sets, with two exceptional classes after the elementary branches are removed. [Checked material](https://zenodo.org/records/24756183/files/shift-six-classification.pdf)
- **Jamar Johnson, shift seven**. The shift-seven paper obtains the seven eventual binary perturbations. The classification is not a census of every small dimension. [Checked material](https://zenodo.org/api/records/24754114/files/seven-hole-classification.pdf/content)
- **Jamar Johnson, even shifts**. The example outside two proposed models applies to fixed even shifts at least twelve and sufficiently large ranks. [Checked material](https://zenodo.org/api/records/24755784/files/even-shift-outside-two-models.pdf/content)
- **Jamar Johnson, shift ten**. The classification and its four- and five-projection companion papers were all retrieved from the same record. A projected run criterion alone is not an unconditional classification. [Checked material](https://zenodo.org/api/records/25127093/files/shift-ten-classification.pdf/content)
- **Jamar Johnson, even-group chains**. The two theorems require specified signed doubling runs. Do not infer the existence of such a run from either implication. [Checked material](https://zenodo.org/api/records/24760785/files/even-shift-unit-rigidity.pdf/content)

## Short relations among roots of unity

[H. B. Mann, On linear relations between roots of unity](https://doi.org/10.1112/S0025579300005210). The proof includes the order bound for minimal sums. The attribution relies on the publisher record and the statement in [Poonen and Rubinstein, Lemma 1](https://math.mit.edu/~poonen/papers/ngon.pdf#page=7). No priority claim is made for the polynomial test.

[Cambie, Gao, Kim and Liu, Appendix A](https://arxiv.org/pdf/2308.03748#page=10) gives the constructions. [Glaudo and Kravitz, Theorem 1.5](https://arxiv.org/pdf/2305.11062#page=2) gives the folded multiplicity invariant used in reconstruction.

## The minimal relation bound

[H. B. Mann](https://doi.org/10.1112/S0025579300005210) is credited for the order constraint. [Theorem 3.1 with proof](https://arxiv.org/pdf/1008.3671#page=4) states it for rational coefficients. See the [local proof and specialization](Derivation.md).

## Order constraint for a minimal relation

For the precise statement used here see [Schwartz, Solymosi and de Zeeuw, Theorem 3.1](https://arxiv.org/pdf/1008.3671#page=4), which gives a proof and credits [Mann](https://doi.org/10.1112/S0025579300005210). The following argument includes repeated roots. No assertion concerning first use in a subsequent classification is needed.

Let $\sum_{i=1}^k a_i\zeta_i=0$ with $a_i$ nonzero rational numbers and $\zeta_i$ roots of unity. Assume there is no nonempty proper vanishing subsum. Divide by $\zeta_1$, and let $m$ be the least common multiple of the orders of the resulting ratios. Write $m=p^a s$ with $p$ prime, $a\ge1$ and $p\nmid s$. Each ratio is a product of an $s$th root and a power of a fixed primitive $p^a$th root $\xi$. Group the terms according to this exponent modulo $p$. Their sum is $\sum_{j=0}^{p-1}B_j\xi^j$ with $B_j\in\mathbb Q(\zeta_{m/p})$, where $\zeta_{m/p}$ here denotes a primitive root of that order.

There are at least two occupied groups, since the first ratio is one and the full $p$-power must occur. Each occupied group has a nonzero coefficient by minimality. The cyclotomic degree ratio $\varphi(m)/\varphi(m/p)$ equals $p$ if $a>1$, making the relation impossible. Thus $a=1$. Now the degree is $p-1$ and $\xi$ has minimal polynomial $1+T+\cdots+T^{p-1}$ over the smaller field. All $B_j$ must be equal and nonzero, so $p\le k$. Hence $m$ divides the product of the primes at most $k$. For a nonminimal relation the statement applies separately to its minimal blocks. It gives no bound on ratios across different blocks.

## Statements in the cited versions

- **Conjecture 1.1, Theorem 1.2 and Section 7**. The Erdős distinct subset sums problem in a modular setting. PDF [p. 1](https://arxiv.org/pdf/2308.03748v1#page=1), [p. 2](https://arxiv.org/pdf/2308.03748v1#page=2), [p. 9](https://arxiv.org/pdf/2308.03748v1#page=9). The fixed-shift exact maximum-element assertion is phrased as a conjecture. The asymptotic theorem has a loss, and the closing discussion also asks about almost all sums being distinct.

- **Theorems 1.5 and 1.6**. Reconstructing a set from its subset sums: $2$-torsion-free groups. PDF [p. 2](https://arxiv.org/pdf/2305.11062v2#page=2), [p. 3](https://arxiv.org/pdf/2305.11062v2#page=3). Glaudo and Kravitz work with multisets in abelian groups without elements of order two. The exact reconstruction criterion includes a zero first-moment difference. A translated equality has a different criterion.

## Odd and even shifts

[Johnson, Theorem 2 on counting](https://zenodo.org/records/24755355) already gives the leading odd coefficient $\prod_p (c_p^{a_p}/a_p!)$ for $t=\prod p^{a_p}>1$, including the prime case, together with a radius bound. See also [Johnson on effective runs](https://zenodo.org/records/24757927), Theorems 1 and 2. The second theorem gives runs of prescribed length at an explicit rank for odd shifts. The first covers shift five for dimensions at least 14,000. [The even-shift doubling result](https://zenodo.org/records/24760785) assumes a run of a unit in the original modulus. A run of zero binary labels can have a unit as starting value in the odd quotient only. We distinguish the even-level corrections from the earlier odd-shift formula.

The attribution to Mann uses the available extract and subsequent statements of the theorem. The original paper was not compared in full.
