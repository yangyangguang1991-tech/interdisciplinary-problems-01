# Correlations and zeros in the Ising model

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A007 · First edition · v1.0.0

Which finite and asymptotic estimates follow from the specified current and field comparisons? The scale-dependent conclusions have analytic inputs beyond the finite identities.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-111](../../entries/PC-IDP-01-111/README.md) | An observation loss in the bubble bound | Partially Resolved |
| [PC-IDP-01-112](../../entries/PC-IDP-01-112/README.md) | Combining the three pairings | Partially Resolved |
| [PC-IDP-01-113](../../entries/PC-IDP-01-113/README.md) | Growth of box susceptibility | Partially Resolved |
| [PC-IDP-01-114](../../entries/PC-IDP-01-114/README.md) | Four-point comparison at unequal separations | Partially Resolved |
| [PC-IDP-01-115](../../entries/PC-IDP-01-115/README.md) | Non-Gaussian subsequential limits | Partially Resolved |
| [PC-IDP-01-116](../../entries/PC-IDP-01-116/README.md) | A critical pointwise lower bound | Partially Resolved |
| [PC-IDP-01-117](../../entries/PC-IDP-01-117/README.md) | One arm and large clusters | Partially Resolved |
| [PC-IDP-01-118](../../entries/PC-IDP-01-118/README.md) | One cluster meeting four boxes | Partially Resolved |
| [PC-IDP-01-119](../../entries/PC-IDP-01-119/README.md) | A subcritical extension | Partially Resolved |
| [PC-IDP-01-120](../../entries/PC-IDP-01-120/README.md) | Strictly subquadratic growth | Partially Resolved |
| [PC-IDP-01-121](../../entries/PC-IDP-01-121/README.md) | Consequences for critical powers | Partially Resolved |
| [PC-IDP-01-122](../../entries/PC-IDP-01-122/README.md) | An interior four-point lower bound | Partially Resolved |
| [PC-IDP-01-123](../../entries/PC-IDP-01-123/README.md) | Free one-arm and neighboring two-arm events | Partially Resolved |
| [PC-IDP-01-124](../../entries/PC-IDP-01-124/README.md) | Wiring, energy mixing and external fields | Partially Resolved |
| [PC-IDP-01-125](../../entries/PC-IDP-01-125/README.md) | The Lee--Yang edge scale | Partially Resolved |
| [PC-IDP-01-126](../../entries/PC-IDP-01-126/README.md) | A spectral zero-free interval in any real direction | Partially Resolved |
| [PC-IDP-01-127](../../entries/PC-IDP-01-127/README.md) | Comparing correlation lengths | Partially Resolved |
| [PC-IDP-01-128](../../entries/PC-IDP-01-128/README.md) | Zeros in a finite box | Partially Resolved |
| [PC-IDP-01-129](../../entries/PC-IDP-01-129/README.md) | Higher even cumulants | Partially Resolved |
| [PC-IDP-01-130](../../entries/PC-IDP-01-130/README.md) | An alternative saturation argument | Partially Resolved |
| [PC-IDP-01-131](../../entries/PC-IDP-01-131/README.md) | Wired one-arm powers | Partially Resolved |
| [PC-IDP-01-132](../../entries/PC-IDP-01-132/README.md) | Magnetization in positive field | Partially Resolved |
| [PC-IDP-01-133](../../entries/PC-IDP-01-133/README.md) | Overlap on all-scale non-Gaussianity | Literature review |
| [PC-IDP-01-134](../../entries/PC-IDP-01-134/README.md) | Scope of a formalization in three dimensions | Literature review |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Eleven exact repeated-site cumulant identities
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007/code/) carries the computational appendix.

## Sources and attribution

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

## Citation

Yang-Guang Yang, *Correlations and zeros in the Ising model*, [PC-IDP-01-A007](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007), v1.0.0.

## Conditional scale results

The discussion of half-mass radii uses [Goel, Theorem 1.1 and Lemma 4.1](https://hexagonmath.org/2612.03280v1) together with critical comparisons. The reported derivative exponents are logarithmic. The upper estimate under a fixed power separation uses the smaller-radius comparison and the susceptibility bound.

## Critical and external-field inputs

In the normalization $A_r=\chi_r/r^3$, the two powers in [Huang v1, (7.12)](https://hexagonmath.org/pdf/2612.02399v1#page=57) appear in [Huang v2, (7.1)](https://hexagonmath.org/pdf/2612.02399v2#page=46), following Corollary 5.5. The [revision notice](https://hexagonmath.org/2612.02399v2) flags the estimate following (3.8) in the first proof of Theorem 3.3. The [replacement continuation argument](https://hexagonmath.org/pdf/2612.02399v2#page=40) is Theorem 6.1. The relative powers are taken as inputs.

[Goel v3, first-page footnote](https://hexagonmath.org/pdf/2612.03270v3#page=1) lists seven formal statements using six external results. [Reference 15](https://hexagonmath.org/pdf/2612.03270v3#page=20) identifies Huang v1. The six inputs are Theorem 1.1, the upper estimate in Theorem 14.4, (4.20), (7.12), Corollary 14.7 together with (14.19), and (15.9), in that version's numbering. The [Lean source](https://github.com/david44hello/paper_3d-ising-magnetic-mass-gap/tree/v3/lean) concerns the deductions under these inputs. A correspondence for one power estimate does not certify the other five. [Thermal exponents](https://hexagonmath.org/2612.03280v1) require a distinct set of hypotheses.

[The conditional thermal comparison](code/thermal/thermal.pdf) includes the transfer from total susceptibility to all radius ratios under the stated preprint inputs.
