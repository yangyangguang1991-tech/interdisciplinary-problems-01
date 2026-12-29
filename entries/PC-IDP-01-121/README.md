# Consequences for critical powers

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-121 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Mathematical physics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Proofs and computations for this entry

The following papers give the direct argument. Other approaches in the entry use the hypotheses stated with them.

[Interior fourth cumulants and strict growth bounds in the cubic Ising model](Interior.md) · [PDF](Interior.pdf) · [TeX](Interior.tex)

[current_check.py](current_check.py) · [Output](current_check.txt)<br>
[bubble_check.py](bubble_check.py) · [Output](bubble_check.txt)

[Macroscopic clusters and normalized spin sums in the cubic Ising model](Observables.md) · [PDF](Observables.pdf) · [TeX](Observables.tex)


Run `python -B bubble_check.py` to check the current identities and finite deletion comparisons on all 64 labeled simple graphs with four vertices. Use Python 3.11 or later with assertions enabled.

## Statement and scope

At criticality on the cubic lattice $G(x)\le C(1+|x|)^{-1-\epsilon}$ for some $\epsilon>0$.

## Argument and limitations

The strict upper power for box masses and the axial bound give the estimate. An anomalous dimension, if defined by a limiting power, is positive.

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

Yang-Guang Yang, *Consequences for critical powers*, [PC-IDP-01-121](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-121), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Assume the strict power improvement for the box mass and a matching shell comparison for the two-point function.

At criticality put $t=1$ in the growth estimate and substitute $X_R\le C R^{2-\epsilon}$ into $G(x)\le C'X_R/R^3$ at $R$ comparable to the distance. This gives the upper decay exponent. If the logarithmic decay exponent exists, it must be at least $1+\epsilon$. No existence of an exponent follows by this argument.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Additional derivation

[Critical powers and the uniform exponent gap](Consequence.md). The note gives the assumptions and links to the mathematical statements used.

[Entry-specific derivation](Derivation.md)
