# A critical pointwise lower bound

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-116 · First edition · v1.0.0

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

At criticality the cubic two-point function satisfies $G(x)\ge c(1+|x|)^{-3/2+\xi}$ for some $\xi>0$.

## Argument and limitations

The shell comparison and strict lower growth give the pointwise estimate. The temperature proof separately gives the endpoint power $3/2$.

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

Yang-Guang Yang, *A critical pointwise lower bound*, [PC-IDP-01-116](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-116), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Converting a mass lower bound into a pointwise bound requires a lower bound on shell mass and a uniform comparison between shell values and the target point.

If a shell has at most $CR^3$ sites, total mass at least $cR^{3/2}$ and each shell value at most $C'G(x)$, division gives $G(x)\ge cR^{-3/2}/(CC')$. This calculation isolates the missing comparisons. Total mass in the entire ball can be concentrated well inside the shell.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Additional derivation

[A shell iteration without an exponent assumption](Consequence.md). The note gives the assumptions and links to the mathematical statements used.

[Entry-specific derivation](Derivation.md)

## Explicit powers from the bubble ratio

Write $C_j=B_j/(j^3g(j)^2)$ in terms of the box bubble and axial correlation. A bound $C_j\le C$ at every scale gives lower powers $3/2+2/C$ for the box sum, $-3/2+2/C$ for the correlation and $-3/4+1/C$ for the free one-arm probability. More generally the finite-scale estimates use an explicit weighted sum over selected indices. They give no uniform bubble bound on their own.

[Derivation](Scales.md) · [Combined manuscript](article.tex)

## Critical powers from a subcritical plane average

The pointwise lower bound follows by interpolating the temperature using a ratio of susceptibilities. This route avoids the relative growth assumption of the first derivation.

[Derivation](Endpoints.md) · [Paper](Endpoints.pdf) · [TeX](Endpoints.tex)
