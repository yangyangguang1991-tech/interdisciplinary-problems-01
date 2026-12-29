# Error propagation along a chain

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-195 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

In the positive-crossing regime the normalized signed discrepancy multiplies up to an attenuation factor.

## Argument and limitations

The exact product for $p-hc$ fixes the sign. The additional comparison for the normalizing margins must be retained to bound the absolute value.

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

Yang-Guang Yang, *Error propagation along a chain*, [PC-IDP-01-195](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-195), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Distinguish edge inclusion from terminal connectivity. Check whether a claim is coefficientwise or only numerical, and whether it assumes a specified graph reduction. A crossing ratio requires positive crossing mass.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Chain calculation

Run `python -B attenuation39.py` with Python 3.10 or later. The [reference output](attenuation39.txt) covers all 32768 subsets and six chain lengths. The induction in the manuscript treats every positive length.

## Additional exact checks

Run `python -B rank_checks.py` with Python 3.10 or later and compare the [expected output](rank_checks.txt). These checks cover the reset bound for complementary bit conventions, the signed margin and covariance calculation on small graphs, a grid of forest probabilities and the abstract repetition example. They do not constitute a proof beyond the tested inputs.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[Companion calculations](Additional-results.md)
