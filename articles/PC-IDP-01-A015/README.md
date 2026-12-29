# Giant components under cut perturbations

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A015 · First edition · v1.0.0

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-351](../../entries/PC-IDP-01-351/README.md) | Cut approximation of a random-cluster transition | Partially Resolved |
| [PC-IDP-01-352](../../entries/PC-IDP-01-352/README.md) | The positive root of the giant equation | Construction reviewed |
| [PC-IDP-01-353](../../entries/PC-IDP-01-353/README.md) | Finite component frequencies | Partially Resolved |
| [PC-IDP-01-354](../../entries/PC-IDP-01-354/README.md) | Exponential concentration for truncated sizes | Partially Resolved |
| [PC-IDP-01-355](../../entries/PC-IDP-01-355/README.md) | Sprinkling and the second component | Partially Resolved |
| [PC-IDP-01-356](../../entries/PC-IDP-01-356/README.md) | Conditioning on balanced red sizes | Partially Resolved |
| [PC-IDP-01-357](../../entries/PC-IDP-01-357/README.md) | The parent giant must be red | Partially Resolved |
| [PC-IDP-01-358](../../entries/PC-IDP-01-358/README.md) | Tilting finite component counts | Partially Resolved |
| [PC-IDP-01-359](../../entries/PC-IDP-01-359/README.md) | A signed cut comparison | Partially Resolved |
| [PC-IDP-01-360](../../entries/PC-IDP-01-360/README.md) | Transferring concentration by exponential moments | Partially Resolved |
| [PC-IDP-01-361](../../entries/PC-IDP-01-361/README.md) | Free energy and open-edge density | Partially Resolved |
| [PC-IDP-01-362](../../entries/PC-IDP-01-362/README.md) | Uniqueness by a second moment | Partially Resolved |
| [PC-IDP-01-363](../../entries/PC-IDP-01-363/README.md) | A row estimate uniform over partitions | Partially Resolved |
| [PC-IDP-01-364](../../entries/PC-IDP-01-364/README.md) | Average individual membership | Partially Resolved |
| [PC-IDP-01-365](../../entries/PC-IDP-01-365/README.md) | A prescribed exceptional vertex | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Exact fourth moment and sign bounds on 81 rows
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015/code/) carries the computational appendix.

## Sources and attribution

1. [Bollobas, Grimmett and Janson](https://doi.org/10.1007/BF01213683)
2. [Complete-graph benchmark](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf)
3. [Large deviations for the mean-field law](https://arxiv.org/abs/2201.05485)
4. [Fixed-degree local convergence](https://arxiv.org/abs/2612.19358)

## Citation

Yang-Guang Yang, *Giant components under cut perturbations*, [PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015), v1.0.0.
