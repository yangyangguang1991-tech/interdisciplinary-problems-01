# Margins at and above the sparse threshold

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-257 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Statement and scope

Vanishing pair probabilities rule out a fixed negative connectivity margin at or below the sparse threshold. For fixed $c>q$ the simple maximum-degree model transfers a strict negative witness, if one exists, by a factor $\theta^4$ in the limit.

## Argument and limitations

The clique construction supplies the thinning limit with four independent marks. At and below the threshold, convergence to zero alone cannot decide the sign on each finite graph. The construction imposes no girth or regularity requirement on the host.

The stated special case leaves the wider question unsettled.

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

Yang-Guang Yang, *Margins at and above the sparse threshold*, [PC-IDP-01-257](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-257), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The four-mark transfer is conditional on a strict negative witness. Vanishing fixed-size margins at the threshold do not exclude a sign change of vanishing size.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Further results

[The size of a possible negative margin near the threshold](Additional-results.md)
