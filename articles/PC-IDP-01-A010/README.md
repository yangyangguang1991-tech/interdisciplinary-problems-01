# Symmetric Tsallis information at high noise

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A010 · First edition · v1.0.0

When does a two-coordinate function overtake a dictator as the entropy order varies? The comparison of two functions can be established locally without a classification of all maximizers.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-167](../../entries/PC-IDP-01-167/README.md) | A high-noise crossing for symmetric Tsallis information | Partially Resolved |
| [PC-IDP-01-168](../../entries/PC-IDP-01-168/README.md) | A dimension-independent transition at high noise | Partially Resolved |
| [PC-IDP-01-169](../../entries/PC-IDP-01-169/README.md) | Boundary tests for the high-noise claim | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Floating approximation to the limiting order 5.3581486
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A010/code/) carries the computational appendix.

## Sources and attribution

1. [Javanmard, Mirrokni and Woodruff](https://arxiv.org/abs/2612.11578)
2. [Linh V. H. Le, half-order question](https://hexagonmath.org/2612.02013v1)
3. [Linh V. H. Le, further claimed order range](https://zenodo.org/records/25403177)
4. [Related Shannon case](https://arxiv.org/abs/2609.24184)
5. [Independent Shannon study](https://arxiv.org/abs/2609.24931)
6. [Le, the arbitrary-mean half-order bound](https://arxiv.org/abs/2612.19222)
7. [Ky, asymmetric half-order noise stability](https://arxiv.org/abs/2612.22557)
8. [Ky, higher orders at balanced means](https://arxiv.org/abs/2612.24787)

## Citation

Yang-Guang Yang, *Symmetric Tsallis information at high noise*, [PC-IDP-01-A010](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A010), v1.0.0.

## Small noise in fixed dimension

[Exact finite check](code/small-noise/README.md) and [transcript](code/small-noise/observed.txt).
