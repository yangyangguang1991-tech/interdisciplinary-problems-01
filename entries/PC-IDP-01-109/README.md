# A barrier at frequency 0.4011112

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-109 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Extremal set theory |
| Record | Counterexample or obstruction |
| Status in this edition | Partially Resolved |
| Evidence | Counterexample proposed |

## Statement and scope

At $m=0.5988888,z=0.68792$ the optimum for this two-point law is strictly negative.

## Argument and limitations

The exact optimum and bounded logarithm errors rule out the uniform deterministic record inference at the indicated frequency. Realization by a union-closed family is not asserted.

The obstruction applies to the stated assertion. No broader disproof is inferred.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Scalar translation identities 729
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A006/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A barrier at frequency 0.4011112*, [PC-IDP-01-109](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-109), v1.0.0. Associated study [ PC-IDP-01-A006 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A006).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Use the same logarithm convention, sampling law and admissible certificate class throughout. Optimality in a restricted resampling family does not establish the conjectured union-closed frequency in general.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[Exact two-point optimum with all mixed constraints](Additional-results.md) · [Rational bounds](two_point_bounds.py) · [Test results](two_point_bounds.txt)
