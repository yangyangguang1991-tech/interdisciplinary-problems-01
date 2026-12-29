# A comparison from the minimum edge cut

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-341 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Extremal graph theory |
| Record | Construction check |
| Status in this edition | Construction reviewed |
| Evidence | Finite check proposed |

## Statement and scope

For minimum cut at least $d$, a component-merger process bounds the number of surviving components.

## Argument and limitations

When there are $k\ge2$ components at least $kd/2$ edges cross between components. The bound counts each cut edge twice and works for odd $d$.

The construction belongs to the cited source. The check concerns the identified instance.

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

Yang-Guang Yang, *A comparison from the minimum edge cut*, [PC-IDP-01-341](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-341), v1.0.0. Associated study [ PC-IDP-01-A014 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A014).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Check the order of limits, degree restrictions and where probes are read after replacement. A sign retained in the limit needs an error estimate smaller than the margin.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
