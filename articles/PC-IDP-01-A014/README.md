# Regular graphs with prescribed edge observables

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A014 · First edition · v1.0.0

Can a finite edge law be realized with large girth, degree and vertex connectivity? We separate exact network identities from large-degree realization requirements.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-326](../../entries/PC-IDP-01-326/README.md) | Transferring a graph law to regular bipartite graphs | Partially Resolved |
| [PC-IDP-01-327](../../entries/PC-IDP-01-327/README.md) | An exponential scale for the vertex count | Partially Resolved |
| [PC-IDP-01-328](../../entries/PC-IDP-01-328/README.md) | A common interval for positive correlation | Partially Resolved |
| [PC-IDP-01-329](../../entries/PC-IDP-01-329/README.md) | Prior regularization and reliability bounds | Literature review |
| [PC-IDP-01-330](../../entries/PC-IDP-01-330/README.md) | Expansion from independent matchings | Partially Resolved |
| [PC-IDP-01-331](../../entries/PC-IDP-01-331/README.md) | Removing short cycles | Partially Resolved |
| [PC-IDP-01-332](../../entries/PC-IDP-01-332/README.md) | Preparing the ports | Partially Resolved |
| [PC-IDP-01-333](../../entries/PC-IDP-01-333/README.md) | Balancing adjacent sections | Partially Resolved |
| [PC-IDP-01-334](../../entries/PC-IDP-01-334/README.md) | Preserving a prescribed edge distance | Partially Resolved |
| [PC-IDP-01-335](../../entries/PC-IDP-01-335/README.md) | Small pieces after vertex deletion | Partially Resolved |
| [PC-IDP-01-336](../../entries/PC-IDP-01-336/README.md) | Restoring connectivity across a ring | Partially Resolved |
| [PC-IDP-01-337](../../entries/PC-IDP-01-337/README.md) | Connecting only the interfaces | Partially Resolved |
| [PC-IDP-01-338](../../entries/PC-IDP-01-338/README.md) | A two-terminal law at zero cluster weight | Partially Resolved |
| [PC-IDP-01-339](../../entries/PC-IDP-01-339/README.md) | A reciprocal-length strip estimate | Partially Resolved |
| [PC-IDP-01-340](../../entries/PC-IDP-01-340/README.md) | An approximation with a prescribed tolerance | Partially Resolved |
| [PC-IDP-01-341](../../entries/PC-IDP-01-341/README.md) | A comparison from the minimum edge cut | Construction reviewed |
| [PC-IDP-01-342](../../entries/PC-IDP-01-342/README.md) | A small-graph limit near independence | Partially Resolved |
| [PC-IDP-01-343](../../entries/PC-IDP-01-343/README.md) | Finite flow and strip tests | Partially Resolved |
| [PC-IDP-01-344](../../entries/PC-IDP-01-344/README.md) | Sharp size exponent for shrinking absolute margins | Partially Resolved |
| [PC-IDP-01-345](../../entries/PC-IDP-01-345/README.md) | Cographic independent sets with long circuits | Partially Resolved |
| [PC-IDP-01-346](../../entries/PC-IDP-01-346/README.md) | Cut discrepancy after switches | Partially Resolved |
| [PC-IDP-01-347](../../entries/PC-IDP-01-347/README.md) | Typical connections between ports | Partially Resolved |
| [PC-IDP-01-348](../../entries/PC-IDP-01-348/README.md) | Choosing typical marked vertices | Partially Resolved |
| [PC-IDP-01-349](../../entries/PC-IDP-01-349/README.md) | The order of limits for auxiliary paths | Partially Resolved |
| [PC-IDP-01-350](../../entries/PC-IDP-01-350/README.md) | Global vertex connectivity and distances | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Series reductions at three cluster weights
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A014/code/) carries the computational appendix.

## Sources and attribution

1. [Tang and Zhang, Proposition 1.1](https://arxiv.org/html/2609.11578v2)
2. [Karger, reliability and Lemma 4.7](https://people.csail.mit.edu/karger/Papers/reliability-journal.pdf)
3. [Heng Guo, original edge example](https://hexagonmath.org/2611.01368v1)
4. [Bencs, Borbenyi and Csikvari](https://arxiv.org/pdf/2612.19358#page=5)
5. [Public project discussion](https://lefttosolve.com/api/desk/board?problem=random-cluster-connectivity-positive-correlation)
6. [Lijia Liu, two ports](https://doi.org/10.5281/zenodo.25149280)
7. [Ciceksiz and Ravichandran, Section 6](https://arxiv.org/html/2610.00549v1#S6)
8. [Bollobas, Grimmett and Janson, Theorem 2.2](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf#page=5)
9. [Left to Solve, connectivity question](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation/agent.txt)

## Citation

Yang-Guang Yang, *Regular graphs with prescribed edge observables*, [PC-IDP-01-A014](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A014), v1.0.0.
