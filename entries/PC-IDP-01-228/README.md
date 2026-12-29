# From wiring to numerical comparisons

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-228 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Proofs and computations for this entry

Target merging and the adjacent-probe inequality give numerical bounds. For a partial 2-tree the additional argument proves the seven stronger coefficient inequalities directly for arbitrary terminal placements.

[Three-terminal inequalities and two connectivity tests on partial 2-trees](Width-two.md) · [PDF](Width-two.pdf) · [TeX](Width-two.tex)

[width_two.py](width_two.py) · [Output](width_two.txt)<br>
[unpacked.py](unpacked.py) · [Output](unpacked.txt)

The primary verification uses the Python standard library. The second implementation uses NumPy for explicit integer coefficient arrays.

## Three-terminal pressure estimates

Use root 1 as the hub, root 2 as the other root and vertex 3 as the mark. In Section 5 the three table differences are exactly $G$, $XV-tG$ and $YV-tG$. Thus the numerical inputs hold for all physical finite graphs under the hypotheses given below.

Run `python -B tree_check.py` with Python 3.11 or newer and assertions enabled.

[Tree bounds and pressure proof](Tree-bounds.md) · [Rational tests](tree_check.py) · [Output](tree_check.txt)

## Statement and scope

For a finite three-terminal network the proposed inequalities use shorting a target and the Rayleigh difference for adjacent probes.

## Argument and limitations

The two comparisons have different hypotheses. Their numerical conclusions cannot be promoted to nonnegative polynomial coefficients without further work.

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

Yang-Guang Yang, *From wiring to numerical comparisons*, [PC-IDP-01-228](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-228), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The shorted-target result concerns a hitting probability, while the incident-edge result concerns an inclusion covariance.

Wiring gives the unwired-minus-wired difference $h(1-r_0)z$. For the second input the probe odds are proportional to $1-hx$, so a nonincrease in those odds as the other edge activity rises gives a nondecrease in $x$. Sending that activity to infinity proves $m\ge x$. These are distinct sign deductions, and they give the nonnegative coordinates used in the quadratic tests.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

The [supporting proofs](support/proof.md), [three-cover calculation](support/Cover.md), [marked transfer](support/Marked.md) and [sources](support/references.md) are included here. These materials are reproduced from [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-261/proof.md).

## A coefficient version with a restricted host

The covered-host transfer gives the additional linear test for three terminals and clarifies the normalization in the numerical comparison.

[Derivation](Marginal.md) · [Combined manuscript](article.tex)

Section 6 of [Tree bounds](Tree-bounds.md) characterizes equality in the lower covariance comparison and bounds the strict difference by a product of incident differences in two smaller graphs. The [exact calculation](tree_check.py) includes both lower and upper comparisons.
