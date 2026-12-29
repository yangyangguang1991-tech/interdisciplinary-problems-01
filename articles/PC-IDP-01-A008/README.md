# Weighted sums, masks and translational tilings

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A008 · First edition · v1.0.0

When can near-maximal sums be approximated by a bounded number of progressions? The construction is elementary. The converse involves an analytic reduction and arithmetic of masks.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-135](../../entries/PC-IDP-01-135/README.md) | A rectangular obstruction for independent bases | Partially Resolved |
| [PC-IDP-01-136](../../entries/PC-IDP-01-136/README.md) | Cartesian products of exponent sets | Partially Resolved |
| [PC-IDP-01-137](../../entries/PC-IDP-01-137/README.md) | A parity test for four powers | Partially Resolved |
| [PC-IDP-01-138](../../entries/PC-IDP-01-138/README.md) | Small arities through twenty-three | Partially Resolved |
| [PC-IDP-01-139](../../entries/PC-IDP-01-139/README.md) | Positive windows in several directions | Partially Resolved |
| [PC-IDP-01-140](../../entries/PC-IDP-01-140/README.md) | Limits of progressions with different steps | Partially Resolved |
| [PC-IDP-01-141](../../entries/PC-IDP-01-141/README.md) | Multiplicity under cyclotomic reduction | Partially Resolved |
| [PC-IDP-01-142](../../entries/PC-IDP-01-142/README.md) | A candidate at arity sixty | Partially Resolved |
| [PC-IDP-01-143](../../entries/PC-IDP-01-143/README.md) | Four heights at arity twenty-four | Partially Resolved |
| [PC-IDP-01-144](../../entries/PC-IDP-01-144/README.md) | An exact check of residual pairings | Partially Resolved |
| [PC-IDP-01-145](../../entries/PC-IDP-01-145/README.md) | Low multiplicative rank at prime-power arity | Partially Resolved |
| [PC-IDP-01-146](../../entries/PC-IDP-01-146/README.md) | High multiplicative rank at prime-power arity | Partially Resolved |
| [PC-IDP-01-147](../../entries/PC-IDP-01-147/README.md) | Reducing arity thirty | Partially Resolved |
| [PC-IDP-01-148](../../entries/PC-IDP-01-148/README.md) | Six heights in two projections | Partially Resolved |
| [PC-IDP-01-149](../../entries/PC-IDP-01-149/README.md) | Why a single projection is insufficient | Partially Resolved |
| [PC-IDP-01-150](../../entries/PC-IDP-01-150/README.md) | Arbitrary prime-power arities | Partially Resolved |
| [PC-IDP-01-151](../../entries/PC-IDP-01-151/README.md) | From projected layers to a direct sum | Partially Resolved |
| [PC-IDP-01-152](../../entries/PC-IDP-01-152/README.md) | Eight points defeating a coordinate test | Partially Resolved |
| [PC-IDP-01-153](../../entries/PC-IDP-01-153/README.md) | The high-rank case at arity 36 | Partially Resolved |
| [PC-IDP-01-154](../../entries/PC-IDP-01-154/README.md) | A limitation of bounded carry corrections | Partially Resolved |
| [PC-IDP-01-155](../../entries/PC-IDP-01-155/README.md) | The planar pattern with masses six, three and two | Partially Resolved |
| [PC-IDP-01-156](../../entries/PC-IDP-01-156/README.md) | Two residual planar patterns | Partially Resolved |
| [PC-IDP-01-157](../../entries/PC-IDP-01-157/README.md) | A two-term window at four times a prime square | Partially Resolved |
| [PC-IDP-01-158](../../entries/PC-IDP-01-158/README.md) | Loss of a binary factor | Partially Resolved |
| [PC-IDP-01-159](../../entries/PC-IDP-01-159/README.md) | Excluding paired cells | Partially Resolved |
| [PC-IDP-01-160](../../entries/PC-IDP-01-160/README.md) | A nine-cell reduction | Partially Resolved |
| [PC-IDP-01-161](../../entries/PC-IDP-01-161/README.md) | A common mean excludes two closed matching groups | Partially Resolved |
| [PC-IDP-01-162](../../entries/PC-IDP-01-162/README.md) | Decision tests for families of crossing matchings | Open |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Eight-point gaps and ninety cyclic complements
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008/code/) carries the computational appendix.

## Sources and attribution

1. [Jamar Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893)
2. [Jamar Johnson, fixed source](https://github.com/alchemist2014/left-to-solve-research/blob/8ea41c00bb03b8aa4f5294c101cba96852e8e362/additive/weighted-blocks/paper.tex)
3. [Jamar Johnson, rectangle blocks](https://doi.org/10.5281/zenodo.25168371)
4. [Jamar Johnson, parameter table](https://github.com/alchemist2014/left-to-solve-research/blob/8ea41c00bb03b8aa4f5294c101cba96852e8e362/additive/prime-rectangle-blocks/edge/results.json)
5. [Jamar Johnson, Fourier gap](https://doi.org/10.5281/zenodo.25173018)
6. [Mann, roots of unity](https://doi.org/10.1112/S0025579300005210)
7. [Bjorn Poonen, decidability over local fields](https://math.mit.edu/~poonen/papers/millennial.pdf#page=4)
8. [Encyclopedia of Mathematics, fixed-prime decidability](https://encyclopediaofmath.org/wiki/P-adically_closed_field)

## Citation

Yang-Guang Yang, *Weighted sums, masks and translational tilings*, [PC-IDP-01-A008](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008), v1.0.0.

## Parity of crossing displacements

[Exact finite check](code/crossing-parity/README.md) and [transcript](code/crossing-parity/observed.txt).

## Groups of pairs in the residual array

For an internal matching in a coordinate direction, the proposed argument in [the manuscript](article.tex) rules out any group made entirely of designated pairs. It compares the first two signed moments on the lines modulo three and the exponential sums on the line through the exceptional row. The remaining internal cases with polygons in all groups are treated by the contrast reduction. Configurations with crossings in both matchings still require analysis.

See [the two exact enumerations](code/coordinate/README.md) for the internal coordinate argument.

## Conics and exceptional slopes

Lenny Fukshansky, [Heights and quadratic forms, Cassels' theorem and its generalizations](https://www1.cmc.edu/pages/faculty/lenny/papers/cassels.pdf#page=2), Theorem 1.1, discusses the small-zero theorem of Cassels. The quantitative descent for a ternary form is included in the [manuscript](article.tex).
