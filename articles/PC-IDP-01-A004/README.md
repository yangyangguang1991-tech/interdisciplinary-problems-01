# Entropy and support in finite-field measurements

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A004 · First edition · v1.0.0

Which states attain the measurement bounds, and what information determines their rays? All measurements refer to a specified complete family. Support rigidity is stronger than existence.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-081](../../entries/PC-IDP-01-081/README.md) | Equality in total measurement entropy | Partially Resolved |
| [PC-IDP-01-082](../../entries/PC-IDP-01-082/README.md) | Equality in total support | Partially Resolved |
| [PC-IDP-01-083](../../entries/PC-IDP-01-083/README.md) | Balanced states over ternary fields | Partially Resolved |
| [PC-IDP-01-084](../../entries/PC-IDP-01-084/README.md) | A trace representation of the state | Partially Resolved |
| [PC-IDP-01-085](../../entries/PC-IDP-01-085/README.md) | The equality rays in dimension nine | Partially Resolved |
| [PC-IDP-01-086](../../entries/PC-IDP-01-086/README.md) | The equality census in dimension 27 | Partially Resolved |
| [PC-IDP-01-087](../../entries/PC-IDP-01-087/README.md) | The equality census in dimension 81 | Partially Resolved |
| [PC-IDP-01-088](../../entries/PC-IDP-01-088/README.md) | Two-coordinate entropy profiles | Partially Resolved |
| [PC-IDP-01-089](../../entries/PC-IDP-01-089/README.md) | Excluding two-coordinate global minima | Partially Resolved |
| [PC-IDP-01-090](../../entries/PC-IDP-01-090/README.md) | Comparing two state parametrizations | Partially Resolved |
| [PC-IDP-01-091](../../entries/PC-IDP-01-091/README.md) | Rigidity from a single support | Partially Resolved |
| [PC-IDP-01-092](../../entries/PC-IDP-01-092/README.md) | Fixed measurement directions | Partially Resolved |
| [PC-IDP-01-093](../../entries/PC-IDP-01-093/README.md) | Adaptive measurement directions | Partially Resolved |
| [PC-IDP-01-094](../../entries/PC-IDP-01-094/README.md) | A finite census in dimension 243 | Partially Resolved |
| [PC-IDP-01-095](../../entries/PC-IDP-01-095/README.md) | Rounding near an entropy minimizer | Partially Resolved |
| [PC-IDP-01-096](../../entries/PC-IDP-01-096/README.md) | A positive entropy gap outside characteristic three | Partially Resolved |
| [PC-IDP-01-097](../../entries/PC-IDP-01-097/README.md) | Real reflection states in dimension 729 | Partially Resolved |
| [PC-IDP-01-098](../../entries/PC-IDP-01-098/README.md) | Reflection counts in dimension 729 | Partially Resolved |
| [PC-IDP-01-099](../../entries/PC-IDP-01-099/README.md) | Support recovery with finite samples | Partially Resolved |
| [PC-IDP-01-100](../../entries/PC-IDP-01-100/README.md) | Five reflections in dimension 729 | Partially Resolved |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
All nine quadratic bases have five equally probable outcomes.
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004/code/) carries the computational appendix.

## Sources and attribution

1. [Wootters and Fields](https://doi.org/10.1016/0003-4916%2889%2990322-9)
2. [Amburg, Sharma, Sussman and Wootters](https://arxiv.org/abs/1407.4074)
3. [Howard](https://arxiv.org/pdf/1501.05319#page=2)
4. [Fiorentino and Weigert](https://arxiv.org/pdf/2209.09817#page=2)
5. [Katz, Theorem 8.1, proof by Evans](https://web.math.princeton.edu/~nmk/wootters58.pdf#page=25)
6. [Katz, Theorem 10.2](https://web.math.princeton.edu/~nmk/wootters58.pdf#page=36)
7. [Wu, Yu and Molmer](https://arxiv.org/abs/0811.2298)
8. [Dongwei Li on prime dimensions](https://arxiv.org/abs/2609.16030)
9. [Dias da Silva and Hamidoune, restricted sums](https://doi.org/10.1112/blms/26.2.140)
10. [Open Quantum Problems, dimension-five comparison](https://github.com/jpbruneton/open_quantum_problems/blob/main/docs/reviews/2026-12-07-literature-update.md)
11. [Average coherence for random pure states](https://arxiv.org/pdf/1509.08939#page=3)

## Citation

Yang-Guang Yang, *Entropy and support in finite-field measurements*, [PC-IDP-01-A004](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004), v1.0.0.
