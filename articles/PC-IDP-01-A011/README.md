# Terminal partitions of random forests

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A011 · First edition · v1.0.0

How do terminal partitions constrain edge and connectivity correlations? Edge inclusion and connectivity test different determinants.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-170](../../entries/PC-IDP-01-170/README.md) | A factor of 61 over 60 for two forest edges | Superseded |
| [PC-IDP-01-171](../../entries/PC-IDP-01-171/README.md) | An obstruction from abstract partition masses | Partially Resolved |
| [PC-IDP-01-172](../../entries/PC-IDP-01-172/README.md) | Expected minors of response matrices | Partially Resolved |
| [PC-IDP-01-173](../../entries/PC-IDP-01-173/README.md) | A spanning-tree bound for terminal connection | Partially Resolved |
| [PC-IDP-01-174](../../entries/PC-IDP-01-174/README.md) | A realizability test for partition weights | Partially Resolved |
| [PC-IDP-01-175](../../entries/PC-IDP-01-175/README.md) | A factor of 65 over 64 for two forest edges | Partially Resolved |
| [PC-IDP-01-176](../../entries/PC-IDP-01-176/README.md) | Harmonic covariance in two-color rooted forests | Partially Resolved |
| [PC-IDP-01-177](../../entries/PC-IDP-01-177/README.md) | Strictness in the directed rooted model | Partially Resolved |
| [PC-IDP-01-178](../../entries/PC-IDP-01-178/README.md) | No universal four-terminal stability map | Partially Resolved |
| [PC-IDP-01-179](../../entries/PC-IDP-01-179/README.md) | A quantitative obstruction to the same map | Partially Resolved |
| [PC-IDP-01-180](../../entries/PC-IDP-01-180/README.md) | Testing only deterministic partitions | Partially Resolved |
| [PC-IDP-01-181](../../entries/PC-IDP-01-181/README.md) | Star branches and three-terminal pieces | Partially Resolved |
| [PC-IDP-01-182](../../entries/PC-IDP-01-182/README.md) | Connectivity coefficients at cover size five | Partially Resolved |
| [PC-IDP-01-183](../../entries/PC-IDP-01-183/README.md) | Six covering vertices containing all marks | Partially Resolved |
| [PC-IDP-01-184](../../entries/PC-IDP-01-184/README.md) | Nine vertices defeat an auxiliary bound | Partially Resolved |
| [PC-IDP-01-185](../../entries/PC-IDP-01-185/README.md) | Replacing terminal networks | Partially Resolved |
| [PC-IDP-01-186](../../entries/PC-IDP-01-186/README.md) | The covariance to crossing ratio | Partially Resolved |
| [PC-IDP-01-187](../../entries/PC-IDP-01-187/README.md) | A forest limit of cluster coefficient bounds | Partially Resolved |
| [PC-IDP-01-188](../../entries/PC-IDP-01-188/README.md) | A five-vertex obstruction to a squared correction | Partially Resolved |
| [PC-IDP-01-189](../../entries/PC-IDP-01-189/README.md) | Three-terminal defects in the forest limit | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Five-edge coefficient -2 ((0, 2), (0, 3), (1, 4), (2, 4), (3, 4))
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A011/code/) carries the computational appendix.

## Sources and attribution

1. [Kevin Purbhoo, Section 8](https://arxiv.org/html/2612.21051v1#S8)
2. [Kortchemski project](https://hexagonmath.org/2612.02026v1)
3. [Basdekis, rooted variant](https://doi.org/10.6084/m9.figshare.35281558.v1)
4. [Schubr, three terminals](https://doi.org/10.5281/zenodo.25313022)
5. [Ciceksiz and Ravichandran, Section 6](https://arxiv.org/html/2610.00549v1#S6)
6. [Bencs, Borbenyi and Csikvari](https://arxiv.org/pdf/2612.19358#page=5)
7. [Lijia Liu, two ports](https://doi.org/10.5281/zenodo.25149280)
8. [Lijia Liu, collected progress report](https://zenodo.org/records/25419275)

## Citation

Yang-Guang Yang, *Terminal partitions of random forests*, [PC-IDP-01-A011](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A011), v1.0.0.
