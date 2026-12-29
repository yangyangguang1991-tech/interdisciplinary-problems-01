# Growth of box susceptibility

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-113 · First edition · v1.0.0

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

At criticality the cubic box susceptibility satisfies $X_R\ge cR^{3/2+\xi}$ for a fixed $\xi>0$, implying the lower bound with power $4/3$.

## Argument and limitations

A reverse block estimate and a fourth-cumulant lower bound compare the truncated bubble with $X_R^2/R^3$. The outer shell supplies a fixed fraction of the bubble.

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

Yang-Guang Yang, *Growth of box susceptibility*, [PC-IDP-01-113](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-113), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The axial lower bound, radial monotonicity, doubling and infrared upper bound must all hold in the critical three-dimensional setting.

With $M=X_R$ and the exponent input two, split the radial sum at $\sqrt M$. Its initial portion is $O(\sqrt M)$ and the remaining sum is $O(M/\sqrt M)$. The lower estimate becomes $c/(R\sqrt M)$ since $\sqrt M=O(R)$. Comparing with $CM/R^3$ gives $M^{3/2}\ge c'R^2$. This route uses no pointwise lower bound with exponent $3/2$.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Additional derivation

[Deriving the box bound from a finite-scale inequality](Consequence.md). The note gives the assumptions and links to the mathematical statements used.

[Entry-specific derivation](Derivation.md)

## Explicit powers from the bubble ratio

Write $C_j=B_j/(j^3g(j)^2)$ in terms of the box bubble and axial correlation. A bound $C_j\le C$ at every scale gives lower powers $3/2+2/C$ for the box sum, $-3/2+2/C$ for the correlation and $-3/4+1/C$ for the free one-arm probability. More generally the finite-scale estimates use an explicit weighted sum over selected indices. They give no uniform bubble bound on their own.

[Derivation](Scales.md) · [Combined manuscript](article.tex)

## Critical powers from a subcritical plane average

In the isotropic nearest-neighbor model on $\mathbb Z^3$ a subcritical layer estimate gives $X_R\ge cR^{3/2}$ at criticality. In particular it yields the stated lower bound with power $4/3$.

[Derivation](Endpoints.md) · [Paper](Endpoints.pdf) · [TeX](Endpoints.tex)
