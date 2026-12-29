# Combining the three pairings

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-112 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Mathematical physics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Proofs and computations for this entry

The following papers give the direct argument. Other approaches in the entry use the hypotheses stated with them.

[A finite check of the four-colour estimate for the Ising model](Common-visits.md) · [PDF](Common-visits.pdf) · [TeX](Common-visits.tex)

[moments.py](moments.py) · [Output](moments.txt)<br>
[visits.py](visits.py) · [Output](visits.txt)

[Sharp two-site bounds for Ising current visits](Two-sites.md) · [PDF](Two-sites.pdf) · [TeX](Two-sites.tex)

[sharp.py](sharp.py) · [Output](sharp.txt)

## Statement and scope

At two observations with correlation $0<g<1$ in a finite zero-field ferromagnetic Ising model, the optimal ratio of the summed visit products to the summed symmetrized products for four nonzero observation rows is $g^2(3+2t+3t^2)/((1+g)^2(3+2t^2+3t^4))$, where $t=(1-g)/(1+g)$.

## Argument and limitations

The test functions are nonnegative. The visit matrix is maximized simultaneously for fixed rows. Taking the three pairings together and optimizing over the rows gives the balanced endpoints. The optimizing functions may depend on the two observations.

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

Yang-Guang Yang, *Combining the three pairings*, [PC-IDP-01-112](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-112), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The bound at each pairing must use the same four test functions and a common normalization.

Sum the three inequalities before bounding the loss. The resulting ratio is separately fractional linear with positive denominator on a box. Fixing all other coordinates, the sign of its derivative does not vary on that interval. Moving each coordinate to a maximizing endpoint reduces the ratio to the three sign patterns enumerated in the manuscript. This step uses no probabilistic independence between pairings.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Equality at fixed observation sites

At two fixed observations, the optimal visit masses for all pairs of nonnegative functions are attained simultaneously by functions supported on the two observations. For four functions there is equality in the optimized pairing ratio exactly at the balanced endpoint rows when the two-site correlation lies strictly between zero and one and no row vanishes. This also permits four distinct sources on a graph. The maximizing functions may depend on the observations.

[Proof](Two-sites.md) · [Paper](Two-sites.pdf) · [TeX](Two-sites.tex) · [Computation](sharp.py) · [Output](sharp.txt)

Run **python -B sharp.py** with Python 3.11 or later and assertions enabled. The finite four-colour input has its own [proof](Common-visits.md), [paper](Common-visits.pdf) and [source](Common-visits.tex). Run **python -B visits.py** and **python -B moments.py** for the [current test](visits.txt) and [sign counts](moments.txt). All three programs use the standard library.
