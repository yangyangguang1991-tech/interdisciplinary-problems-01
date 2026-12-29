# Integer passage times and planar flows

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A017 · First edition · v1.0.0

When do hazard and boundary restrictions imply log-concavity for distances and flow values? Discrete passage times, flow capacities and boundary placement are treated separately.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-417](../../entries/PC-IDP-01-417/README.md) | Counting paths that may share vertices | Construction reviewed |
| [PC-IDP-01-418](../../entries/PC-IDP-01-418/README.md) | A necessary input condition on edge lengths | Partially Resolved |
| [PC-IDP-01-419](../../entries/PC-IDP-01-419/README.md) | Joint thresholds on a network | Partially Resolved |
| [PC-IDP-01-420](../../entries/PC-IDP-01-420/README.md) | Minimum distance between two sets | Partially Resolved |
| [PC-IDP-01-421](../../entries/PC-IDP-01-421/README.md) | Random extension of boundary values | Partially Resolved |
| [PC-IDP-01-422](../../entries/PC-IDP-01-422/README.md) | Association conditional on failed reachability | Construction reviewed |
| [PC-IDP-01-423](../../entries/PC-IDP-01-423/README.md) | Enlarging two sets on the same side | Construction reviewed |
| [PC-IDP-01-424](../../entries/PC-IDP-01-424/README.md) | Enlarging opposite sides of a reachability test | Partially Resolved |
| [PC-IDP-01-425](../../entries/PC-IDP-01-425/README.md) | Implementing an increasing hazard by independent arcs | Partially Resolved |
| [PC-IDP-01-426](../../entries/PC-IDP-01-426/README.md) | Zero-length cycles in the layer construction | Partially Resolved |
| [PC-IDP-01-427](../../entries/PC-IDP-01-427/README.md) | One undirected length and two directed copies | Partially Resolved |
| [PC-IDP-01-428](../../entries/PC-IDP-01-428/README.md) | Zero probabilities in a lattice argument | Partially Resolved |
| [PC-IDP-01-429](../../entries/PC-IDP-01-429/README.md) | Discrete midpoints by common translation | Partially Resolved |
| [PC-IDP-01-430](../../entries/PC-IDP-01-430/README.md) | Strictness at atoms of Bernoulli distance | Partially Resolved |
| [PC-IDP-01-431](../../entries/PC-IDP-01-431/README.md) | A gap in the support of one edge | Partially Resolved |
| [PC-IDP-01-432](../../entries/PC-IDP-01-432/README.md) | Feasibility of a planar boundary flow | Partially Resolved |
| [PC-IDP-01-433](../../entries/PC-IDP-01-433/README.md) | The integral face-potential representation | Construction reviewed |
| [PC-IDP-01-434](../../entries/PC-IDP-01-434/README.md) | The two dual directions of a capacity bound | Partially Resolved |
| [PC-IDP-01-435](../../entries/PC-IDP-01-435/README.md) | Log-concavity for cofacial terminals | Partially Resolved |
| [PC-IDP-01-436](../../entries/PC-IDP-01-436/README.md) | Increasing exhaustion by plane subgraphs | Partially Resolved |
| [PC-IDP-01-437](../../entries/PC-IDP-01-437/README.md) | A three-factor consequence | Construction reviewed |
| [PC-IDP-01-438](../../entries/PC-IDP-01-438/README.md) | Why the boundary order matters | Partially Resolved |
| [PC-IDP-01-439](../../entries/PC-IDP-01-439/README.md) | A finite check of the time layers | Partially Resolved |
| [PC-IDP-01-440](../../entries/PC-IDP-01-440/README.md) | Cut constraints versus dual distances | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Integer tail comparisons on 125 paths
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A017/code/) carries the computational appendix.

## Sources and attribution

1. [Nikita Gladkov, Conjecture 1.4](https://arxiv.org/pdf/2408.08457v2#page=2)
2. [Gladkov, Theorem 9.1](https://arxiv.org/pdf/2408.08457v2#page=18)
3. [van den Berg, Haggstrom and Kahn](https://arxiv.org/pdf/math/0408176#page=16)
4. [Discrete midpoint convexity](https://arxiv.org/abs/1708.04579)
5. [Discrete integral comparison](https://arxiv.org/abs/1905.04038)
6. [Integer flows and capacities](https://arxiv.org/abs/2406.07838)
7. [van den Berg and Kesten, Inequalities with applications to percolation and reliability](https://doi.org/10.2307/3213860)

## Citation

Yang-Guang Yang, *Integer passage times and planar flows*, [PC-IDP-01-A017](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A017), v1.0.0.
