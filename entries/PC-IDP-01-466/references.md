# Sources and related work

1. [Nikita Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19)
2. [Gladkov, event definitions](https://arxiv.org/pdf/2408.08457v2#page=17)
3. [Gladkov, manuscript](https://arxiv.org/abs/2408.08457)
4. [Gladkov, Conjecture 1.4](https://arxiv.org/pdf/2408.08457v2#page=2)
5. [Integer flows and capacities](https://arxiv.org/abs/2406.07838)
6. [van den Berg and Kesten, Inequalities with applications to percolation and reliability](https://doi.org/10.2307/3213860)
7. [Barlow, Marshall and Proschan, monotone hazard rates](https://kylewoodward.com/blog-data/pdfs/references/barlow%2Bmarshall%2Bproschan-the-annals-of-mathematical-statistics-1963A.pdf#page=1)
8. [Saumard and Wellner, review of log-concavity](https://arxiv.org/abs/1404.5886)

## Related study

Yang-Guang Yang, [Edge-disjoint paths and binomial comparison](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018), PC-IDP-01-A018, v1.0.0. Source and priority comparisons concern the identified versions.

## Further background for the threshold and convolution arguments

- A. Dukhovny and J.-L. Marichal, [Reliability analysis of semicoherent systems through their lattice polynomial descriptions, Theorem 2](https://arxiv.org/pdf/0809.1332#page=5). This is the structure-function description of a system.
- T. M. Liggett, [Ultra Logconcave Sequences and Negative Dependence](https://doi.org/10.1006/jcta.1997.2790), also stated in Y. Yu, [Relative log-concavity and a pair of triangle inequalities, Theorem 2](https://arxiv.org/pdf/1010.2043#page=4). That theorem concerns ultra-log-concave input and output mass functions.
- Yang-Guang Yang, [Tail comparisons for sums and monotone systems](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018/code/trial-closure). This internal reference documents the argument and does not constitute independent verification.

## Sources for the stated bounds

* [Gladkov](https://arxiv.org/pdf/2408.08457v2). The conjecture on inferred Poisson means concerns all networks. A terminal-cut rank argument covers a restricted family.

## Product-space isoperimetry

- [L. H. Harper, On an isoperimetric problem for Hamming graphs](https://www.sciencedirect.com/science/article/pii/S0166218X99000827)
- [V. Manuel Fernandez, On the l0 Isoperimetric Coefficient for Measurable Sets, Section 4](https://link.springer.com/article/10.1007/s00454-025-00742-5)

The comparison with weighted Hamming balls is conditional on the grid reduction. The proof given here uses a separate induction.

## Maximum-flow tails with six random edges

The [coefficient proof](Six-edges.md) separates the survival question from the Poisson comparison in [Gladkov, Conjectures 1.4 and 10.2](https://www.math.ucla.edu/~gladkovna/Papers/DecisionTrees.pdf). For disjoint occurrence see [Reimer](https://doi.org/10.1017/S0963548399004113). [Schweitzer](https://arxiv.org/abs/2608.23262) studies counts of common independent sets by cardinality. We prove the specific complementary-set count needed here separately.

## Flow tails

[Gladkov, Conjecture 10.2](https://www.math.ucla.edu/~gladkovna/Papers/DecisionTrees.pdf#page=19) gives the Poisson question. [Van den Berg and Jonasson, Theorem 1.1](https://arxiv.org/pdf/1105.3862#page=3) gives the product inequality used for the two-edge cut. The [six-edge proof](Flow-comparisons.md) uses the increasing-event case due to van den Berg and Kesten.

## Directed acyclic networks and random matchings

The [first-tail comparison](First-tail.md) treats directed acyclic networks and gives an undirected series-parallel corollary. [Gladkov, Section 2 and Conjectures 1.4 and 10.2](https://www.math.ucla.edu/~gladkovna/Papers/DecisionTrees.pdf) formulates the undirected bond percolation questions. The matching calculation derives the entropy inequality it uses.

## Statements in the cited versions

- **Conjecture 1.4**. Percolation Inequalities and Decision Trees. PDF [p. 2](https://arxiv.org/pdf/2408.08457v2#page=2). Gladkov asks for log-concavity of the probabilities of repeated disjoint occurrence. The paper distinguishes this assertion from the known submultiplicativity bound.

- **Theorems 1.1 and 3.2**. Capacity bounds on integral flows and the Kostant partition function. PDF [p. 2](https://arxiv.org/pdf/2406.07838v3#page=2), [p. 12](https://arxiv.org/pdf/2406.07838v3#page=12). Leake and Morales study counts of integral flows using capacities of generating functions. The capacity in these bounds differs from the per-edge limit in a random maximum-flow model.

- **Conjecture 10.2**. Percolation Inequalities and Decision Trees. PDF [p. 19](https://arxiv.org/pdf/2408.08457v2#page=19). Gladkov conjectures monotonicity of the parameters obtained by matching individual disjoint-path probabilities to successive Poisson tails. Degenerate probabilities require endpoint conventions.

- **Witness definition and Section 9.1**. Percolation Inequalities and Decision Trees. PDF [p. 5](https://arxiv.org/pdf/2408.08457v2#page=5), [p. 17](https://arxiv.org/pdf/2408.08457v2#page=17). Gladkov defines disjoint occurrence by disjoint coordinate witnesses and applies it to connections. For bond variables the witnesses yield edge-disjoint paths. Shared vertices are allowed.

- **Comparison of the two conjectures and the planar theorem**. Percolation Inequalities and Decision Trees. PDF [p. 2](https://arxiv.org/pdf/2408.08457v2#page=2), [p. 18](https://arxiv.org/pdf/2408.08457v2#page=18), [p. 19](https://arxiv.org/pdf/2408.08457v2#page=19). These statements belong to the same paper as the other Gladkov citations. The planar comparison gives a restricted result, while the two general tail assertions are conjectures there.

- **Theorem 4.1**. Log-concavity and strong log-concavity: a review. PDF [p. 21](https://arxiv.org/pdf/1404.5886v1#page=21). Saumard and Wellner credit Keilson and Gerber for convolution closure of log-concave laws on the integers. The survey separately attributes the ultra-log-concavity result to Walkup and Liggett.

## Terminal trials

- [J. van den Berg, O. Haggstrom and J. Kahn, Some Conditional Correlation Inequalities for Percolation and Related Processes](https://arxiv.org/pdf/math/0408176#page=16). Theorem 3.2 on the reversed digraph gives positive association of the set reaching the sink, conditional on avoidance of the other starts. The argument in [Terminal trials](Terminal.md) also explains the second conditional expectation. This does not apply a two-forward-cluster statement.
- [N. Gladkov, Percolation Inequalities and Decision Trees](https://arxiv.org/pdf/2408.08457v2#page=19). The first comparison of fitted means is one instance of Conjecture 10.2. The result in this entry has a restriction on the interior graph.

## Related results on maximum flow

Cao and Xiao prove the general weak log-concavity conjecture. Their first version uses orientation reversal. Their second version treats feasibility of integral demands and additional dependent choices. The equality question and the fitted Poisson comparison require separate arguments.

- [Xu Cao and Wenxuan Xiao, Log-Concavity of Maximum Flows in Random Networks](https://doi.org/10.5281/zenodo.25332540).
- [Disjoint paths and log-concavity in random networks](https://doi.org/10.5281/zenodo.25720964).
- [Branden and Huh, Lorentzian polynomials](https://arxiv.org/abs/1902.03719).
