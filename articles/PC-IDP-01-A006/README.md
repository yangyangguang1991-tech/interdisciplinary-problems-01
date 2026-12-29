# Frequency certificates for union-closed families

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A006 · First edition · v1.0.0

What can conditional resampling certify about the most frequent element? The numerical targets are benchmarks in an existing method. Stronger public estimates are cited.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-105](../../entries/PC-IDP-01-105/README.md) | A certificate for frequency above 0.4006 | Superseded |
| [PC-IDP-01-106](../../entries/PC-IDP-01-106/README.md) | A translation symmetry of pair certificates | Partially Resolved |
| [PC-IDP-01-107](../../entries/PC-IDP-01-107/README.md) | Frequency above 0.4011 | Superseded |
| [PC-IDP-01-108](../../entries/PC-IDP-01-108/README.md) | The two-point certificate optimum | Partially Resolved |
| [PC-IDP-01-109](../../entries/PC-IDP-01-109/README.md) | A barrier at frequency 0.4011112 | Partially Resolved |
| [PC-IDP-01-110](../../entries/PC-IDP-01-110/README.md) | Prior bounds and a local margin | Literature review |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Scalar translation identities 729
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A006/code/) carries the computational appendix.

## Sources and attribution

1. [Yaoran Yang and Yutong Zhang, conditional resampling](https://hexagonmath.org/pdf/2612.01413v1)
2. [Yang and Zhang, data and multipliers](https://hexagonmath.org/src/2612.01413v1/files)
3. [Tomas Correia](https://zenodo.org/records/25113498)
4. [Christopher D. Long, frequency bound](https://hexagonmath.org/2612.01607v1)
5. [Bogdan Dumitru, An improved frequency bound for union-closed families](https://hexagonmath.org/2612.04815v1)
6. [Long, ordered certificate data](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/frequency/resampling/mixture/ordered)

## Citation

Yang-Guang Yang, *Frequency certificates for union-closed families*, [PC-IDP-01-A006](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A006), v1.0.0.
