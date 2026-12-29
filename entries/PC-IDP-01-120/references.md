# Sources and related work

1. [Huang, fourth cumulants](https://hexagonmath.org/2612.01421v1)
2. [Huang, formalization scope](https://github.com/tzu-chen/ising-fourth-cumulant/tree/96841832012377d913a7efc64ff3b40469050c57)
3. [Duminil-Copin and Panis](https://arxiv.org/pdf/2404.05700#page=5)
4. [Qiu, rotational estimates](https://arxiv.org/abs/2611.35889v1)
5. [Pei, arm probabilities](https://arxiv.org/pdf/2612.12311)
6. [Aizenman and Duminil-Copin](https://arxiv.org/pdf/1912.07973)
7. [Jiang and Newman](https://arxiv.org/pdf/2210.03602#page=6)
8. [Camia, Jiang and Newman, correction](https://arxiv.org/abs/2611.09151)
9. [Nihilist Narwhal, all-scale comparison](https://hexagonmath.org/2612.01832v1)
10. [Goel, external fields](https://hexagonmath.org/2612.03270v1)
11. [Zero-field construction](https://hexagonmath.org/2612.02399v1)
12. [Relative bubble growth](https://hexagonmath.org/2612.02410v1)
13. [Branden, Theorem 5.6](https://arxiv.org/abs/math/0605678)
14. [Wagner and Wei, A criterion for the half-plane property](https://arxiv.org/abs/0709.1269)
15. [Lee and Yang, multivariate disk theorem, exposition by Sinclair](https://people.eecs.berkeley.edu/~sinclair/cs294/n19.pdf#page=4)
16. [Li, Mei and Xia, Theorem 1.1 and Sections 2 and 3](https://arxiv.org/pdf/2612.27027v1#page=1)
17. [Wang, strict infrared decay and Theorem A](https://hexagonmath.org/2612.02303v2)
18. [Huebner, relative bubble growth and attribution](https://hexagonmath.org/2612.02410v2)
19. [Goel, magnetic mass and fields](https://hexagonmath.org/2612.03270v2)
20. [van Engelenburg, Garban, Panis and Severo, Eq. (4.101)](https://arxiv.org/pdf/2510.23423#page=36)
21. [Dembo and Montanari, GHS inequality](https://projecteuclid.org/journals/annals-of-applied-probability/volume-20/issue-2/Ising-models-on-locally-tree-like-graphs/10.1214/09-AAP627.pdf#page=9)

## Related study

Yang-Guang Yang, [Correlations and zeros in the Ising model](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007), PC-IDP-01-A007, v1.0.0. Source and priority comparisons concern the identified versions.

## Results from the cited sources

- **Huang, formalization scope**. The commit identifies the formalized theorem and its three two-point inputs. Its message is not evidence that all assumptions have been discharged. [Source](https://api.github.com/repos/tzu-chen/ising-fourth-cumulant/commits/96841832012377d913a7efc64ff3b40469050c57). Revision 96841832012377d913a7efc64ff3b40469050c57.
- **Nihilist Narwhal, all-scale comparison**. The title and author are those of the original Hexagon file. It proposes an all-scale extension of a subsequential result, with distinct input hypotheses. [Source](https://hexagonmath.org/pdf/2612.01832v1)
- **Relative bubble growth**. The first Hexagon manuscript and the later record have distinct versions. Preserve the attribution statement for the later version. [Source](https://hexagonmath.org/pdf/2612.02410v1)

## Sources for the stated bounds

* [Li, Mei and Xia](https://arxiv.org/pdf/2612.27027v1). Theorem 1.1, second inequality of (1.2). In particular the lower, not the upper, two-point exponent appears there.

* [Wang](https://hexagonmath.org/pdf/2612.02303v2). Theorem A, formulas (1.1) and (1.2) on relative bubble growth and absolute decay.

* [Huebner](https://hexagonmath.org/pdf/2612.02410v2). Theorem 1.1, Corollary 1.2 and the explicit priority statement for Wang.

* [Huang, one-bubble estimate](https://hexagonmath.org/pdf/2612.01421v1). This manuscript states a conclusion along a sequence of scales. It is distinct from the critical construction.

* [Huang, critical construction](https://hexagonmath.org/pdf/2612.02399v1). Theorem 7.5, including formulas (7.12) and (7.13). Critical input only.

* [Goel, thermal exponents](https://hexagonmath.org/pdf/2612.03280v1). Theorem 1.1 and Lemma 4.1, with (1.3)-(1.5). Exponents are logarithmic. This use relies on critical-construction assumptions.

* [Goel, magnetic field](https://hexagonmath.org/pdf/2612.03270v2). Separate field result under a scaling-limit input. No independent certification of the entire scaling construction.

* [Nihilist Narwhal](https://hexagonmath.org/pdf/2612.01832v1). Theorem 1 concerns the critical all-scale extension. The subcritical sequence in Lemma 6 is subject to additional hypotheses.

* [Goel, two sides of the transition](https://hexagonmath.org/pdf/2612.04100v1). Bibliographic context for the thermal program. No low-temperature conclusion is used in the estimates here.

## Check on the stated premise

The subcritical stability proof treats all inner radii up to a fixed smaller power of the thermal length. The susceptibility cap handles radii separated by a fixed power. Constants depend on these losses. An unbounded ratio of radii whose logarithm is small compared with the inner log radius remains outside the argument near the thermal length.

## Critical and external-field inputs

In the normalization $A_r=\chi_r/r^3$, the two powers in [Huang v1, (7.12)](https://hexagonmath.org/pdf/2612.02399v1#page=57) appear in [Huang v2, (7.1)](https://hexagonmath.org/pdf/2612.02399v2#page=46), following Corollary 5.5. The [revision notice](https://hexagonmath.org/2612.02399v2) flags the estimate following (3.8) in the first proof of Theorem 3.3. The [replacement continuation argument](https://hexagonmath.org/pdf/2612.02399v2#page=40) is Theorem 6.1. The relative powers are taken as inputs.

[Goel v3, first-page footnote](https://hexagonmath.org/pdf/2612.03270v3#page=1) lists seven formal statements using six external results. [Reference 15](https://hexagonmath.org/pdf/2612.03270v3#page=20) identifies Huang v1. The six inputs are Theorem 1.1, the upper estimate in Theorem 14.4, (4.20), (7.12), Corollary 14.7 together with (14.19), and (15.9), in that version's numbering. The [Lean source](https://github.com/david44hello/paper_3d-ising-magnetic-mass-gap/tree/v3/lean) concerns the deductions under these inputs. A correspondence for one power estimate does not certify the other five. [Thermal exponents](https://hexagonmath.org/2612.03280v1) require a distinct set of hypotheses.

## Publication and version information

[Goel, third version and list of assumptions](https://hexagonmath.org/2612.03270v3).

## Uniform thermal comparison

[Dave Goel, 3D Ising Field Theory Proven Unique with a Mass Gap Above the Curie Point](https://hexagonmath.org/2612.07009v1). The first version is a preprint. Section 3 specifies the critical pair estimates and the stability tolerance. Proposition 3.3 defines the first radius of failure. Theorem 7.1 compares the full susceptibility with the critical mass at that radius for small positive temperature distance. Only the upper comparison is used here. See [the normalization](https://hexagonmath.org/pdf/2612.07009v1#page=12), [the first failure](https://hexagonmath.org/pdf/2612.07009v1#page=15) and [the susceptibility bound](https://hexagonmath.org/pdf/2612.07009v1#page=28).

## Additional source details

The [entry-specific derivation](Consequence.md) identifies the equations used and the range of their hypotheses.

## Statements in the cited versions

- **Theorems 1.1 and 1.2**. A one-bubble inequality and non-Gaussian limits of the critical three-dimensional Ising model. PDF [p. 2](https://hexagonmath.org/pdf/2612.01421v1#page=2), [p. 3](https://hexagonmath.org/pdf/2612.01421v1#page=3). Huang gives a one-bubble estimate under finite susceptibility at zero field. The critical fourth-cumulant statement selects an unbounded family of dyadic radii. It does not by itself supply an estimate at all scales.

- **Theorems 1.3 and 1.4**. New lower bounds for the (near) critical Ising and $\phi ^4$ models' two-point functions. PDF [p. 5](https://arxiv.org/pdf/2404.05700v2#page=5), [p. 6](https://arxiv.org/pdf/2404.05700v2#page=6). Duminil-Copin and Panis give a denominator involving truncated susceptibility and a weighted line sum up to four times the scale. The subsequent explicit pointwise bound assumes dimension at least four.

- **Theorem A**. Universal rotational invariance of two-point functions in cubic lattice models: Ising, Potts and $O(N)$. PDF [p. 3](https://arxiv.org/pdf/2611.35889v1#page=3). Qiu establishes rotational symmetry of subsequential Ising tangent measures. A radial density and a possible atom at zero are allowed. Symmetry alone does not select a radial exponent.

- **Theorems 1.1 and 1.2**. Polynomial one-arm decay for the critical Ising model in dimension three. PDF [p. 2](https://arxiv.org/pdf/2612.12311v1#page=2). Pei treats infinite-volume and plus-boundary arm estimates separately. In three dimensions the infinite-volume theorem permits positive exponents strictly below one sixty-eighth.

- **Theorems 1.2 and 1.3**. Marginal triviality of the scaling limits of critical 4D Ising and $\phi _4^4$ models. PDF [p. 5](https://arxiv.org/pdf/1912.07973v4#page=5), [p. 7](https://arxiv.org/pdf/1912.07973v4#page=7). Aizenman and Duminil-Copin treat the marginal fourth dimension. In particular the improved tree estimate there has a dimension restriction. A three-dimensional application requires independent justification.

- **Theorem 1, Proposition 2 and equation (30)**. Thermodynamic limit of the first Lee-Yang zero. PDF [p. 2](https://arxiv.org/pdf/2210.03602v2#page=2), [p. 5](https://arxiv.org/pdf/2210.03602v2#page=5), [p. 6](https://arxiv.org/pdf/2210.03602v2#page=6). Jiang and Newman identify a limiting first Lee-Yang zero. Their proof compares cumulants and Taylor coefficients. An explicit rate for finite boxes requires more than convergence.

- **Corrected Theorem 1 and equation (4)**. Erratum to: Monotonicity of Ursell functions in the Ising model. PDF [p. 1](https://arxiv.org/pdf/2611.09151v1#page=1). Camia, Jiang and Newman correct the proof of the alternating sign of the coupling derivative of even Ursell functions. The finite-graph statement allows repeated sites. The erratum is the relevant proof reference.

- **Theorems 1.1 and 1.2 of version 1**. Any Magnetic Field Opens a 3D Ising Mass Gap and Pins Down Critical Exponents. PDF [p. 2](https://hexagonmath.org/pdf/2612.03270v1#page=2). Goel studies fields scaled by the inverse fluctuation normalization. The mixing estimate keeps the absolute field parameter in a compact positive interval. Version 2 of this work is listed separately.

- **Theorem 1.1**. Construction of the three-dimensional Ising conformal field theory. PDF [p. 1](https://hexagonmath.org/pdf/2612.02399v1#page=1), [p. 4](https://hexagonmath.org/pdf/2612.02399v1#page=4). The preprint contributed by Tzu Chen Huang states a spin-field limit on the cubic lattice and convergence of joint test-function moments. It is an external input wherever a unique zero-field limit is needed.

- **Theorem 5.6**. Polynomials with the half-plane property and matroid theory. PDF [p. 9](https://arxiv.org/pdf/math/0605678v4#page=9), [p. 10](https://arxiv.org/pdf/math/0605678v4#page=10). Branden characterizes real stability for real multiaffine polynomials using all Rayleigh differences on all real evaluations. A check on the positive orthant alone is weaker.

- **Theorem 3**. A criterion for the half-plane property. PDF [p. 3](https://arxiv.org/pdf/0709.1269v1#page=3). Wagner and Wei relate stability and the strong Rayleigh condition for multiaffine polynomials with positive coefficients. The recursive alternative includes hypotheses on the smaller polynomials.

- **Theorem 1.1 and Corollary 1.2**. Scaling relations for the three-dimensional Ising model. PDF [p. 1](https://arxiv.org/pdf/2612.27027v1#page=1), [p. 2](https://arxiv.org/pdf/2612.27027v1#page=2). Li, Mei and Xia first compare limiting upper and lower exponents. Existence of the two-point exponent is an additional assumption of the corollary identifying both one-arm exponents and the critical isotherm exponent.

- **Theorem A, equations (1.1) and (1.2)**. Strict infrared decay, non-Gaussianity and rotational invariance in the critical three-dimensional Ising model. PDF [p. 2](https://hexagonmath.org/pdf/2612.02303v2#page=2). Guochen Wang gives relative bubble growth below a linear power, uniformly up to criticality. The preprint separates this claim from the later plane-prediction argument. Huebner explicitly credits Wang's earlier version.

- **Theorem 1.1, Corollary 1.2 and the comparison with Wang**. Strict relative bubble growth and spin decay in the three-dimensional Ising model. PDF [p. 1](https://hexagonmath.org/pdf/2612.02410v2#page=1), [p. 2](https://hexagonmath.org/pdf/2612.02410v2#page=2). Huebner states the relative bubble and spin bounds and records that Wang had posted the same estimates earlier. These are overlapping results. This acknowledgment concerns the bounds, without assigning priority for every proof step.

- **Theorems 1.1 and 1.2 of version 2**. Any Magnetic Field Opens a 3D Ising Mass Gap and Pins Down Critical Exponents. PDF [p. 3](https://hexagonmath.org/pdf/2612.03270v2#page=3). Goel states a magnetic-field scaling limit and a mixing result away from zero scaled field. This is a revision of the version 1 work, so the two versions count as one research contribution.

- **Equations (4.101) to (4.104)**. One-arm exponents of the high-dimensional Ising model. PDF [p. 36](https://arxiv.org/pdf/2510.23423v2#page=36). Van Engelenburg, Garban, Panis and Severo use a moment comparison with a third moment of order at most the seventh power of the scale in the displayed specialization. The first-moment estimate in (4.103) is an additional input.
