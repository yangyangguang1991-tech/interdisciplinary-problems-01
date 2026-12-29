# Positive edge covariance in small cluster weight

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A013 · First edition · v1.0.0

Which weights and subdivisions preserve a strict positive sign? Probe insertion allows the sign to be computed on a graph with the two probes removed.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-298](../../entries/PC-IDP-01-298/README.md) | Origin of the eight-vertex example | Literature review |
| [PC-IDP-01-299](../../entries/PC-IDP-01-299/README.md) | A threshold at fixed activities | Partially Resolved |
| [PC-IDP-01-300](../../entries/PC-IDP-01-300/README.md) | Tuning the edge from six to two | Partially Resolved |
| [PC-IDP-01-301](../../entries/PC-IDP-01-301/README.md) | The sign of a probe determinant | Partially Resolved |
| [PC-IDP-01-302](../../entries/PC-IDP-01-302/README.md) | Recovering a quadratic exactly | Partially Resolved |
| [PC-IDP-01-303](../../entries/PC-IDP-01-303/README.md) | Uniform activity by subdivision | Partially Resolved |
| [PC-IDP-01-304](../../entries/PC-IDP-01-304/README.md) | Transporting an equality across a joint | Partially Resolved |
| [PC-IDP-01-305](../../entries/PC-IDP-01-305/README.md) | A uniform connected-subgraph example | Partially Resolved |
| [PC-IDP-01-306](../../entries/PC-IDP-01-306/README.md) | A cographic example of rank ten | Partially Resolved |
| [PC-IDP-01-307](../../entries/PC-IDP-01-307/README.md) | Partition recursion for the example | Partially Resolved |
| [PC-IDP-01-308](../../entries/PC-IDP-01-308/README.md) | A strict improvement over the one-parameter optimum | Partially Resolved |
| [PC-IDP-01-309](../../entries/PC-IDP-01-309/README.md) | A sign transition for five activity groups | Partially Resolved |
| [PC-IDP-01-310](../../entries/PC-IDP-01-310/README.md) | A normalized polynomial for the probes | Partially Resolved |
| [PC-IDP-01-311](../../entries/PC-IDP-01-311/README.md) | A crossing at the independent endpoint | Partially Resolved |
| [PC-IDP-01-312](../../entries/PC-IDP-01-312/README.md) | A derivative cone for five groups | Partially Resolved |
| [PC-IDP-01-313](../../entries/PC-IDP-01-313/README.md) | Counting coefficients by sign | Partially Resolved |
| [PC-IDP-01-314](../../entries/PC-IDP-01-314/README.md) | A certificate with paired positive terms | Partially Resolved |
| [PC-IDP-01-315](../../entries/PC-IDP-01-315/README.md) | Paths of parallel bundles | Partially Resolved |
| [PC-IDP-01-316](../../entries/PC-IDP-01-316/README.md) | One graph over an interval | Partially Resolved |
| [PC-IDP-01-317](../../entries/PC-IDP-01-317/README.md) | A unit-activity example with 6485 edges | Partially Resolved |
| [PC-IDP-01-318](../../entries/PC-IDP-01-318/README.md) | A four-vertex partition check | Partially Resolved |
| [PC-IDP-01-319](../../entries/PC-IDP-01-319/README.md) | A certified local optimum in fifteen activities | Partially Resolved |
| [PC-IDP-01-320](../../entries/PC-IDP-01-320/README.md) | The repeated-merge correction | Partially Resolved |
| [PC-IDP-01-321](../../entries/PC-IDP-01-321/README.md) | Sparse positive edge covariance | Partially Resolved |
| [PC-IDP-01-322](../../entries/PC-IDP-01-322/README.md) | Subcritical edge decay | Partially Resolved |
| [PC-IDP-01-323](../../entries/PC-IDP-01-323/README.md) | A positive scale at small cluster weight | Partially Resolved |
| [PC-IDP-01-324](../../entries/PC-IDP-01-324/README.md) | Checking two cluster weights | Partially Resolved |
| [PC-IDP-01-325](../../entries/PC-IDP-01-325/README.md) | Fourth-power decay in the iterated limit | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Connected spanning counts [2745995003438988821, 48532505376895461077, 350363554127435316515, 6192298626368348601635]
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013/code/) carries the computational appendix.

## Sources and attribution

1. [Heng Guo, graph and original counterexample](https://hexagonmath.org/2611.01368v1)
2. [Public project discussion](https://lefttosolve.com/api/desk/board?problem=random-cluster-connectivity-positive-correlation)
3. [Lijia Liu, two ports](https://doi.org/10.5281/zenodo.25149280)
4. [Ciceksiz and Ravichandran, Section 6](https://arxiv.org/html/2610.00549v1#S6)
5. [Tang and Zhang](https://arxiv.org/html/2609.11578v2)
6. [Bollobas, Grimmett and Janson, Theorem 2.2](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf#page=5)

## Citation

Yang-Guang Yang, *Positive edge covariance in small cluster weight*, [PC-IDP-01-A013](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013), v1.0.0.
