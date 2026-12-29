# Graphs, fitting matrices and rectangle-free arrays

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A005 · First edition · v1.0.0

Which spectral or coloring constraints survive products and extensions? The spectral study and the local coloring problem use different graph operations.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-101](../../entries/PC-IDP-01-101/README.md) | Fitting matrices on strong graph products | Partially Resolved |
| [PC-IDP-01-102](../../entries/PC-IDP-01-102/README.md) | Local optimality on McLaughlin graph powers | Partially Resolved |
| [PC-IDP-01-103](../../entries/PC-IDP-01-103/README.md) | The Davies five-color grid | Construction reviewed |
| [PC-IDP-01-104](../../entries/PC-IDP-01-104/README.md) | Local cost of extending the grid | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Two mask partitions and the spectral value agree. Costs require the original grid.
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A005/code/) carries the computational appendix.

## Sources and attribution

1. [Yinan Li, Proposition 9 and Theorem 10](https://arxiv.org/pdf/2612.15316#page=13)
2. [Jason Davies, original grid](https://github.com/jasondavies/rectangle-free-26x26/blob/ab0b92ac52d4bc4ed02cc0ca3f88c2db36f19d2c/colouring26.txt)
3. [Jason Davies, construction project](https://github.com/jasondavies/rectangle-free-26x26)
4. [Brouwer, parameters of the McLaughlin graph](https://aeb.win.tue.nl/graphs/McL.html)

## Citation

Yang-Guang Yang, *Graphs, fitting matrices and rectangle-free arrays*, [PC-IDP-01-A005](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A005), v1.0.0.
