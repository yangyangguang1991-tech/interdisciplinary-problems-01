# An observation loss in the bubble bound

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-111 · First edition · v1.0.0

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

[A strict correction to the integrated Ising bubble bound](Midpoint.md) · [PDF](Midpoint.pdf) · [TeX](Midpoint.tex)

[midpoint.py](midpoint.py) · [Output](midpoint.txt)<br>
[deletion.py](deletion.py) · [Output](deletion.txt)

## Statement and scope

In the free translation-invariant zero-field ferromagnetic Ising model on $\mathbb Z^d$ with finite susceptibility, the integrated fourth cumulant satisfies $D_4^+\ge (3-\sqrt3)\chi^4/(4B_*)$ with $B_*=\sum_x(G_{0x}/(1+G_{0x}))^2$.

## Argument and limitations

The switching argument uses the squared loss on the union of two hit events. The finite inequality is proved first. Passing to cubes uses finite susceptibility. Strict deletion corrections use positive nearest-neighbor coupling.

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

Yang-Guang Yang, *An observation loss in the bubble bound*, [PC-IDP-01-111](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-111), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Use the four-current comparison with the same couplings, sources, deleted component and normalization as in Huang's input.

In the two-current expectation of the squared correlation loss, restrict to the union of the two observation hits. On this union the deleted correlation vanishes. Inclusion and exclusion gives the sum of the two single hits minus the double hit, with the whole expression multiplied by the squared original correlation. Moving the resulting double hit term to the left accounts for the denominator before applying the four-current comparison.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## The finite common-visit estimate

The [finite proof](Common-visits.md) derives the input to the observation inequality by switching, a sign test on the four-colour allocations and an estimate for three elementary symmetric functions. The argument also derives the squared loss in the two-visit identity. The lattice limit still requires the state and summability hypotheses in the [integrated argument](Derivation.md).

[Paper](Common-visits.pdf) · [TeX](Common-visits.tex) · [Sign test](moments.py) · [Counts](moments.txt) · [Two-current examples](visits.py) · [Output](visits.txt)

Run **python -B moments.py** and **python -B visits.py** with Python 3.11 or later. The sign test treats all 256 local assignments. The rational checks on three four-vertex models include repeated marks and zero couplings. Both programs use the standard library with assertions enabled.

## Equality at fixed observation sites

At two fixed observations, the optimal visit masses for all pairs of nonnegative functions are attained simultaneously by functions supported on the two observations. For four functions there is equality in the optimized pairing ratio exactly at the balanced endpoint rows when the two-site correlation lies strictly between zero and one and no row vanishes. This also permits four distinct sources on a graph. The maximizing functions may depend on the observations.

[Proof](Two-sites.md) · [Paper](Two-sites.pdf) · [TeX](Two-sites.tex) · [Computation](sharp.py) · [Output](sharp.txt)

Run **python -B sharp.py** with Python 3.11 or later and assertions enabled. The finite four-colour input has its own [proof](Common-visits.md), [paper](Common-visits.pdf) and [source](Common-visits.tex). Run **python -B visits.py** and **python -B moments.py** for the [current test](visits.txt) and [sign counts](moments.txt). All three programs use the standard library.

## A strictly smaller integrated denominator

For uniform positive finite coupling on the nearest-neighbour lattice at finite susceptibility, a source pair at a common neighbour can have a singleton component missing both observations. Its contribution to the squared loss gives a positive explicit subtraction from the integrated denominator. The correction is valid in all dimensions. Its size need not stay bounded away from zero near criticality.

[Proof](Midpoint.md) · [Paper](Midpoint.pdf) · [TeX](Midpoint.tex) · [Spin calculation](midpoint.py) · [Output](midpoint.txt)

Use **python -B midpoint.py** with Python 3.11 or later and assertions enabled. The program checks the loss at common neighbours in 189 weighted examples and the displacement counts through dimension four.

## Deletions at all separations

In the zero-field nearest-neighbour model at finite susceptibility, the sum of squared correlation changes under deletion of one site gives a smaller denominator than the common-neighbour estimate. The loss is positive at every nonzero displacement in dimension at least two. In dimension one it is positive at distances at least two.

See [Theorem 2 and its path proof](Midpoint.md#a-deletion-bound-at-every-separation), [PDF](Midpoint.pdf) and [source](Midpoint.tex). Run **python -B deletion.py** with Python 3.11 or later. The [finite test](deletion.py) compares exact spin sums on the 1,024 labelled simple graphs of order five with the [expected counts](deletion.txt). The convergence proof is separate.

## Companion argument

[Observation losses and cluster sizes in the Ising model](Observations.md) · [PDF](Observations.pdf) · [TeX](Observations.tex) · [Program](observations.py) · [Output](observations.txt)
