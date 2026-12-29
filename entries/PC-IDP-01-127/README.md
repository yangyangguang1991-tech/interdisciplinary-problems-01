# Comparing correlation lengths

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-127 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Mathematical physics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Proofs and computations for this entry

The following papers give the direct argument. Other approaches in the entry use the hypotheses stated with them.

[Comparing correlation lengths by prediction from a plane](Lengths.md) · [PDF](Lengths.pdf) · [TeX](Lengths.tex)

## Statement and scope

For the isotropic nearest-neighbor zero-field Ising model on $\mathbb Z^d$, $d\ge2$, each fixed mass quantile radius is comparable to both the second-moment and axial exponential lengths as $\beta$ increases to $\beta_c$ from below.

## Argument and limitations

Prediction from a plane gives a doubling bound on layer sums. Reflection gives the reverse exponential comparison. The constants may depend on the quantile and the dimension.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Eleven exact repeated-site cumulant identities
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Comparing correlation lengths*, [PC-IDP-01-127](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-127), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Uniform tail decay must be expressed in the same length units as the half-mass radius.

A tail bounded by $C\chi\exp(-cR/r)$ bounds the pointwise exponential length by $r/c$ by taking logarithms, dividing by distance and passing to a limit inferior. This proves one direction under the tail input. For the reverse direction the normalization by total susceptibility is essential.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Comparing correlation lengths by prediction from a plane

For each fixed quantile strictly between zero and one, prediction from a plane compares its radius to both the exponential and second-moment lengths in dimensions $d\ge2$. The argument derives the required uniform tail estimate.

[Derivation](Lengths.md) · [Paper](Lengths.pdf) · [TeX](Lengths.tex)
