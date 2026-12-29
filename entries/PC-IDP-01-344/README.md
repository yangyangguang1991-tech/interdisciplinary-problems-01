# Sharp size exponent for shrinking absolute margins

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-344 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Extremal graph theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

Fix $q\ge0$, $q\ne1$, $v>0$ and integer edge distance $r\ge1$. Let $\delta_d>0$ tend to zero with $d^{-1}\log(1/\delta_d)\to\lambda$. For girth demand $g_d=o(d/\log d)$ the minimum host size for absolute covariance at least $\delta_d$ has exponential rate $(\log(1+v)-\lambda)_+/2$ in the regular bipartite class specified here.

## Argument and limitations

The lower bound follows from the tilted component-count tail. In a cycle of blocks an improved port estimate makes the failure error smaller than the two-missing-link term. An exact determinant gives sign $q-1$. A prescribed positive sign below one remains a separate question.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Series reductions at three cluster weights
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A014/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Sharp size exponent for shrinking absolute margins*, [PC-IDP-01-344](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-344), v1.0.0. Associated study [ PC-IDP-01-A014 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A014).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Check the order of limits, degree restrictions and where probes are read after replacement. A sign retained in the limit needs an error estimate smaller than the margin.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
