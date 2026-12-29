# Quantitative separation of Feynman periods

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A009 · First edition · v1.0.0

What separation follows from the given angular integral and strip estimates? We separate an explicit exponent calculation from the underlying analytic continuation.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-163](../../entries/PC-IDP-01-163/README.md) | An explicit separation for two periods | Partially Resolved |
| [PC-IDP-01-164](../../entries/PC-IDP-01-164/README.md) | Poles at negative odd integers | Partially Resolved |
| [PC-IDP-01-165](../../entries/PC-IDP-01-165/README.md) | A combinatorial majorant for a positive integral | Partially Resolved |
| [PC-IDP-01-166](../../entries/PC-IDP-01-166/README.md) | A strip bound for the period difference | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Conditional exponent 16123/54
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A009/code/) carries the computational appendix.

## Sources and attribution

1. [Christopher D. Long, eighteen-loop pair](https://hexagonmath.org/2612.01992v1)
2. [Long, pinned source and normalization](https://github.com/long-mathematics/feynman-periods/blob/0b7d0825c380a60be6f164d789f227fb92df14a1/hepp-bound/hepp-bound.tex)
3. [Related study of periods](https://hexagonmath.org/2612.01974v1)

## Citation

Yang-Guang Yang, *Quantitative separation of Feynman periods*, [PC-IDP-01-A009](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A009), v1.0.0.
