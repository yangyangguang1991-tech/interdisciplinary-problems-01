# A strict improvement over the one-parameter optimum

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-308 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Statement and scope

The best threshold on the specified one-parameter line has $10^{21}q_c<11207554721208726$. An explicit five-activity point has $10^{21}q_c>11207554721383137$.

## Argument and limitations

At each fixed cluster weight minimize the quadratic in the variable activity. Its discriminant isolates the line optimum. The separate fifteen-edge interval computation at the new point gives the strict improvement. The global supremum remains unknown. The local optimization certificate treats all fifteen activities independently near a more precise center.

The stated special case leaves the wider question unsettled.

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

Yang-Guang Yang, *A strict improvement over the one-parameter optimum*, [PC-IDP-01-308](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-308), v1.0.0. Associated study [ PC-IDP-01-A013 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

A point outside the one-parameter line improves the line optimum. The local Hessian test covers only the refined neighborhood, leaving unrestricted optimization open.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Exact transition calculation

Run **python -B Thresholds.py** with assertions enabled using Python 3.11 or later. Compare the [output](Thresholds.txt) of the [independent computation](Thresholds.py). It tests one varying activity and the full local Hessian. These bounds concern the indicated neighborhoods.
