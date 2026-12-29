# A threshold at fixed activities

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-299 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Computational study |
| Status in this edition | Partially Resolved |
| Evidence | Finite check proposed |

## Statement and scope

On the specified eight-vertex graph the two probes are proposed to have positive covariance below $q_0$, with $11207554721195722<10^{21}q_0<11207554721195723$.

## Argument and limitations

The sign is independent of the two positive probe activities. The isolating interval requires exact evaluation and uniqueness of the crossing.

The stated totals are tied to the specified finite search. The local example checks only the quantities listed below.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Connected spanning counts [2745995003438988821, 48532505376895461077, 350363554127435316515, 6192298626368348601635]
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A threshold at fixed activities*, [PC-IDP-01-299](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-299), v1.0.0. Associated study [ PC-IDP-01-A013 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Keep probe activities, base activities and the cluster parameter separate. The fixed-graph optimization is local. A strict edge covariance does not by itself give a four-terminal connectivity counterexample.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
