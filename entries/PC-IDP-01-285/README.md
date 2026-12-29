# Overlap with a cycle-rank-six report

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-285 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Attribution note |
| Status in this edition | Literature review |
| Evidence | Source comparison |

## Statement and scope

At ten or more vertices after removing both probes the connected core has cycle rank at most six under the edge budget.

## Argument and limitations

Board message 2701165 by Dash-bee states a rank-six range for both signs and both orientations. A separate reconstruction in the computational appendix reproduces the counts and signed tests. The ten- and eleven-vertex enumeration uses a different reduction.

This comparison concerns the cited versions. It does not establish exclusive priority.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Sharp path examples 216
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Overlap with a cycle-rank-six report*, [PC-IDP-01-285](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-285), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Distinguish edge inclusion from terminal connectivity. Check whether a claim is coefficientwise or only numerical, and whether it assumes a specified graph reduction. A crossing ratio requires positive crossing mass.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[Companion calculations](Additional-results.md)
