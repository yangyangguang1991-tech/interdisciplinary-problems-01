# A quantitative leading crossing term

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-294 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

For a support minimal for a common circuit on which both tests are also reachable, the proposed leading lower bound is $c_0^{m+1}q^{4m}a^{3m}/2^m$ with $c_0=q^5/4$.

## Argument and limitations

Use a crossing configuration and the configuration selecting just the strong elements. Both ratio estimates are needed to turn crossing mass into covariance.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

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

Yang-Guang Yang, *A quantitative leading crossing term*, [PC-IDP-01-294](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-294), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Distinguish edge inclusion from terminal connectivity. Check whether a claim is coefficientwise or only numerical, and whether it assumes a specified graph reduction. A crossing ratio requires positive crossing mass.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Further results

[Why the support must retain reachability](Additional-results.md)
