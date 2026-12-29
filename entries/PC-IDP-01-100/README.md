# Five reflections in dimension 729

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-100 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Quantum information |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

Suppose two distinct reflections stabilize a ray represented over the field of cube roots of unity and their product has projective order five with a lift over this field. In dimension 729 the lift can be normalized to fix the representative.

## Argument and limitations

For a linear order-five lift over the field of cube roots, ray invariance implies eigenvalue one. For a projective lift a scalar normalization may be needed. These are necessary conditions. Existence and exclusion both remain unsettled.

The stated special case leaves the wider question unsettled.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
All nine quadratic bases have five equally probable outcomes.
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Five reflections in dimension 729*, [PC-IDP-01-100](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-100), v1.0.0. Associated study [ PC-IDP-01-A004 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

Invariance under an order-five rotation imposes orbit constraints. A nonzero state must also meet all support, phase, purity and probability equations.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[An exact fixed-space dimension for a rotation acting on displacement operators](Additional-results.md)
