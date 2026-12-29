# One arm and large clusters

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-117 · First edition · v1.0.0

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

In the critical free cubic FK-Ising model the one-arm probability to distance $R$ is at least $cR^{-3/4+\xi/2}$ for some $\xi>0$.

## Argument and limitations

For three dense target sets inside a box of radius $O(R)$ about the origin, its cluster occupies at least a small fixed multiple of $\sqrt{R^3X_R}$ sites in each with probability comparable to $\sqrt{X_R/R^3}$.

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

Yang-Guang Yang, *One arm and large clusters*, [PC-IDP-01-117](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-117), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

An estimate for two separated arms must control their dependence in the specified free cluster law.

A sufficient comparison is $cR^{-3/2}\le\Pr(E_1\cap E_2)\le C\Pr(E_1)^2$ for equivalent arm events. Taking square roots gives the stated exponent. Positive association by itself points the other way for an upper bound on the intersection. The comparison must come from the cluster argument.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Additional derivation

[The free one-arm estimate from the bubble comparison](Consequence.md). The note gives the assumptions and links to the mathematical statements used.

[Entry-specific derivation](Derivation.md)

## Explicit powers from the bubble ratio

Write $C_j=B_j/(j^3g(j)^2)$ in terms of the box bubble and axial correlation. A bound $C_j\le C$ at every scale gives lower powers $3/2+2/C$ for the box sum, $-3/2+2/C$ for the correlation and $-3/4+1/C$ for the free one-arm probability. More generally the finite-scale estimates use an explicit weighted sum over selected indices. They give no uniform bubble bound on their own.

[Derivation](Scales.md) · [Combined manuscript](article.tex)

## Critical powers from a subcritical plane average

Temperature interpolation gives a free arm probability of at least $cR^{-3/4}$ and an annular mass threshold of order $R^{3/2}$.

[Derivation](Endpoints.md) · [Paper](Endpoints.pdf) · [TeX](Endpoints.tex)

## Uniform growth up to a fixed multiple of the half-susceptibility radius

The spectral argument strengthens the threshold to $c_K X_R$ on the specified range of scales.

[Derivation](Growth.md) · [Paper](Growth.pdf) · [TeX](Growth.tex)
