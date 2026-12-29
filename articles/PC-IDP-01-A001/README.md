# Stable integer subset sums

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A001 · First edition · v1.0.0

How does fixing total excess constrain positive integer weights and the number of admissible sets? We distinguish a finite stopping rule from sharper counts and proposed growth exponents.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-001](../../entries/PC-IDP-01-001/README.md) | A finite classification for fixed excess | Partially Resolved |
| [PC-IDP-01-002](../../entries/PC-IDP-01-002/README.md) | Eventual constancy of the unordered count | Partially Resolved |
| [PC-IDP-01-003](../../entries/PC-IDP-01-003/README.md) | Peeling the largest integers | Partially Resolved |
| [PC-IDP-01-004](../../entries/PC-IDP-01-004/README.md) | Separated real subset sums | Partially Resolved |
| [PC-IDP-01-005](../../entries/PC-IDP-01-005/README.md) | A generating series from admissible translations | Partially Resolved |
| [PC-IDP-01-006](../../entries/PC-IDP-01-006/README.md) | The slowest stabilization in a dyadic interval | Partially Resolved |
| [PC-IDP-01-007](../../entries/PC-IDP-01-007/README.md) | Leading growth of the stable count | Partially Resolved |
| [PC-IDP-01-008](../../entries/PC-IDP-01-008/README.md) | Finding the first dimension by finite search | Partially Resolved |
| [PC-IDP-01-009](../../entries/PC-IDP-01-009/README.md) | Exceptions one dimension below the dyadic bound | Partially Resolved |
| [PC-IDP-01-010](../../entries/PC-IDP-01-010/README.md) | Nonuniqueness of the slowest excess | Partially Resolved |
| [PC-IDP-01-011](../../entries/PC-IDP-01-011/README.md) | The next logarithmic term | Partially Resolved |
| [PC-IDP-01-012](../../entries/PC-IDP-01-012/README.md) | A fixed core and its oscillatory profile | Partially Resolved |
| [PC-IDP-01-013](../../entries/PC-IDP-01-013/README.md) | A polynomial comparison with binary partitions | Partially Resolved |
| [PC-IDP-01-014](../../entries/PC-IDP-01-014/README.md) | A branching lower bound beyond the square root | Partially Resolved |
| [PC-IDP-01-015](../../entries/PC-IDP-01-015/README.md) | The proportion of additive cores | Partially Resolved |
| [PC-IDP-01-016](../../entries/PC-IDP-01-016/README.md) | A positive fraction of exceptional excesses | Partially Resolved |
| [PC-IDP-01-017](../../entries/PC-IDP-01-017/README.md) | The second exceptional layer | Partially Resolved |
| [PC-IDP-01-018](../../entries/PC-IDP-01-018/README.md) | The additive growth exponent | Partially Resolved |
| [PC-IDP-01-019](../../entries/PC-IDP-01-019/README.md) | Comparing two periodic profiles | Partially Resolved |
| [PC-IDP-01-020](../../entries/PC-IDP-01-020/README.md) | The pointwise stabilization index | Partially Resolved |
| [PC-IDP-01-021](../../entries/PC-IDP-01-021/README.md) | A sublogarithmic number of failed insertions | Partially Resolved |
| [PC-IDP-01-022](../../entries/PC-IDP-01-022/README.md) | Descents and records under contribution weighting | Partially Resolved |
| [PC-IDP-01-023](../../entries/PC-IDP-01-023/README.md) | A positive density of genuine failures | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Zero-excess counts, dimensions 1 to 5 [1, 1, 1, 1, 1]
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A001/code/) carries the computational appendix.

## Sources and attribution

1. [Cambie, Gao, Kim and Liu](https://arxiv.org/pdf/2308.03748)
2. [Marzuola and Miller](https://arxiv.org/abs/0805.3493)
3. [Bessenrodt, Olsson and Sellers, unique path partitions](https://www.iazd.uni-hannover.de/fileadmin/iazd/Bessenrodt/Publikationen/BeOlSe.pdf#page=1)
4. [OEIS, strict knapsack partitions](https://oeis.org/A275972)
5. [Sloane and Sellers, non-squashing partitions](https://arxiv.org/abs/math/0312418)
6. [Chen, Kaplan, Lawson, O'Neill and Singhal](https://arxiv.org/abs/2211.17090)

## Citation

Yang-Guang Yang, *Stable integer subset sums*, [PC-IDP-01-A001](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A001), v1.0.0.

## The dyadic stabilization maximum

[Exact finite check](code/stabilization/README.md) and [transcript](code/stabilization/observed.txt).

## Pointwise rule

The final argument preceding the individual results locates the last exceptional dimension using two shorter injections, variable tails, and the two possible one-hole cuts. The [finite calculation](code/pointwise/README.md) supplies the small table.
