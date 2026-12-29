# No cancellation in the first crossing term

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-276 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Local derivation

[Entry-specific derivation](Derivation.md)

## Statement and scope

When all external operations are essential to crossing, the reduced crossing numerator has a positive constant term after extracting the common monomial.

## Argument and limitations

A separate reachability argument excludes saturation of the normalized ratio. The two facts together control the covariance coefficient.

The conclusion requires the indicated inputs. The calculation cannot certify its own premises.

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

Yang-Guang Yang, *No cancellation in the first crossing term*, [PC-IDP-01-276](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-276), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The common monomial must divide every contributing crossing term and a minimal feasible support must actually be realized.

After factoring the common monomial, the coefficient of the constant term is the weight sum over configurations with no further exterior factors. It is positive once one such crossing has positive interior weight, as the crossing numerator has no signed cancellation. This positivity does not immediately apply to the covariance numerator. The quantitative slack bound is needed for the latter.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

The [supporting proofs](support/proof.md), [three-cover calculation](support/Cover.md), [marked transfer](support/Marked.md) and [sources](support/references.md) are included here. These materials are reproduced from [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-261/proof.md).

## Positive crossing and the reachability condition

Under the specified core assumptions, the constant term for the crossing product is positive. Positivity for the reduced covariance additionally requires reachability. Two ordinary edges joining opposite pairs show why this matters.

[Derivation](Marginal.md) · [Combined manuscript](article.tex)
