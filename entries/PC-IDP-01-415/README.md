# A unique transition for the symmetric binary example

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-415 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Matroid theory |
| Record | Computational study |
| Status in this edition | Partially Resolved |
| Evidence | Finite check proposed |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

The transition occurs at the square of a number strictly between $0.34809158$ and $0.34809159$.

## Argument and limitations

The quintic factor below is strictly decreasing for $t>0$ and has opposite signs at the two rational endpoints. The determinant orientation is joint minus product.

The stated totals are tied to the specified finite search. The local example checks only the quantities listed below.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Response counts 9 6 and binary determinant {6: 58, 5: 104, 4: 25, 7: 12, 8: 1, 3: -116, 2: -100, 0: 16}
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A016/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A unique transition for the symmetric binary example*, [PC-IDP-01-415](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-415), v1.0.0. Associated study [ PC-IDP-01-A016 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A016).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Respect the chosen deletion and contraction convention, rank, dual rank and scope of the activity limits. Coefficients at one corner do not determine all mixed boundary directions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Corner checks

The eight-edge mask lists and binary inclusion determinant. Run `python -B corner_checks.py` here with Python 3.10 or later, without optimization. Compare the [reference output](corner_checks.txt).

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.
