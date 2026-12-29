# Decision tests for families of crossing matchings

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-162 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Open question |
| Status in this edition | Open |
| Evidence | Unverified |

## Proofs and computations for this entry

Incidence pruning forces a finite list of slope ratios in the surviving cases. A quotient of the two-color pencil controls exceptional curves. The ordered complementary-axis family is excluded for all $2^{18}$ matching choices. For complementary directions with every edge changing cells, the only arrays before binary restrictions have $\rho=\sigma=3$ in the two reciprocal conventions of the classification and are translates and common dilates of one template. A constant binary valuation of the short gaps in either matching, or the binary conditions on pairs and triples alone, rules out this template. The row arguments treat two matchings along a common axis. A separate finite obstruction excludes a row matching together with a difference-diagonal matching when every edge changes cells and the stated binary conditions hold. Matchings that include edges within cells remain outside these tests.

[Incidence tests and a complementary pair of directions in the nine-cell array](Incidence.md) · [PDF](Incidence.pdf) · [TeX](Incidence.tex)

[contrasts.py](contrasts.py) · [Output](contrasts.txt)

[Two ternary digits of complementary crossing directions](Profiles.md) · [PDF](Profiles.pdf) · [TeX](Profiles.tex)

[profiles.py](profiles.py) · [Output](profiles.txt)

[Exclusion of complementary full crossings in the nine-cell array](Full-crossings.md) · [PDF](Full-crossings.pdf) · [TeX](Full-crossings.tex)

[lifting.py](lifting.py) · [Output](lifting.txt)

[Exact classification of the complementary full crossings](Rigidity.md) · [PDF](Rigidity.pdf) · [TeX](Rigidity.tex)

[rigidity.py](rigidity.py) · [Output](rigidity.txt)

[A direct obstruction to two full crossing matchings along one axis](Along-rows.md) · [PDF](Along-rows.pdf) · [TeX](Along-rows.tex)


[When the two row matchings have the same direction](Shared-edges.md) · [PDF](Shared-edges.pdf) · [TeX](Shared-edges.tex)


[A row crossing and a difference-diagonal crossing cannot coexist](Diagonal.md) · [PDF](Diagonal.pdf) · [TeX](Diagonal.tex)

[Node.js program](diagonal.cjs) · [Output](diagonal.txt)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

In the residual array, crossing matchings are decidable for fixed integral steps. With step lengths free, the two slopes may also vary as given rational functions of one rational parameter. Two freely varying slopes are decidable if the exceptional rank loci left by elimination consist only of points, lines and conics. Can the full classification at arity thirty-six be completed?

## Argument and limitations

A common-mean obstruction now rules out two jointly closed groups. Smith form gives a fixed-step test. For varying directions each matching is encoded by a slope and a common binary projection level. Local field decision and simultaneous approximation settle each open rank chart and every one-parameter family. Inheritance of two marginal shapes forces one of eight rational lines in the stated exceptional-cell case. At three a closed group is impossible for distinct slopes integral at three when one matching is internal with both coordinate projections nonzero. A cubic identity and a common-factor argument now exclude any internal noncoordinate matching at three under the residual array hypotheses, including parallel steps of distinct binary levels. The signed-moment and column-contrast arguments exclude an internal coordinate matching as well. In the nine-cell array both matchings must therefore cross cell boundaries. Resultants handle isolated rank drops. A small-zero descent decides the conics and rational parametrization reduces them to the one-variable case. Higher-degree exceptional loci can remain.

The question or extension remains open in this treatment.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Eight-point gaps and ninety cyclic complements
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Decision tests for families of crossing matchings*, [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162), v1.0.0. Associated study [ PC-IDP-01-A008 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

Two nonparallel slopes congruent to two at the prime three require at least six crossings. A two-parameter rank drop can leave a curve whose rational points are not settled by the one-parameter test.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Computation for this entry

Run `python -B example.py` and compare the output with [expected.txt](expected.txt). This [program](example.py) tests a bounded list of displacements and bijections in the crossing argument. Its scope is limited to the indicated step.

## Signed moments

Run `python -B moments.py` and compare [the output](moments.txt). This test enumerates labeled four-position lists in the indicated integer windows, checks their symmetry and binary valuations, and evaluates the signed moment identities on exact rational parameters. Its finite domain does not exhaust the residual arrays.

## Groups of pairs in the residual array

For an internal matching in a coordinate direction, the proposed argument in [the manuscript](article.tex) rules out any group made entirely of designated pairs. It compares the first two signed moments on the lines modulo three and the exponential sums on the line through the exceptional row. The remaining internal cases with polygons in all groups are treated by the contrast reduction. Configurations with crossings in both matchings still require analysis.

## Reproducing the coordinate exclusion

Run `python -B compare.py` with Python 3.11 or later and Node.js 24. Both engines independently enumerate the possibilities and then evaluate the union of the rational exceptions. The [transcript](comparison.txt) gives the counts. The [case list](slopes.json) is verified from the traces. The final comparison does not decide the case where both matchings move between cells.

## Scope and reproducibility

The [exceptional-slope argument](proof.md) gives a decision procedure for low-degree components of the rank-drop set. It does not show that all remaining components have small degree.

## Additional crossing cases

[Crossing bounds in the nine-cell array](Mixed-directions.md) gives the third-moment and signed-row arguments, including the precise assumptions on the arithmetic data. See also the [signed-row checks](signed_rows.py) and [transcript](signed_rows.txt). Run `python -B skewcheck.py` without optimization using Python 3.10 or later and compare the [reference transcript](skewcheck.txt).

## Six crossings of one color

[Paper](Coordinate-lines.pdf) · [TeX](Coordinate-lines.tex) · [Text and formulas](Coordinate-lines.md)

If red fixes a real coordinate in the arithmetic array specified in the paper, blue alone needs at least six crossings. The statement includes the repeated projection lists, congruences, and odd-step condition. It does not classify the remaining configurations. Run `python -B coordinate_lines.py` and compare the [output](coordinate_lines.txt). The [checker](coordinate_lines.py) uses exact arithmetic.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Descent on exceptional curves](Descent.md)

## Further results

[A coordinate obstruction for two matchings in nine cells](Additional-results.md)

## The coordinate obstruction

In the stated nine-cell model a perfect matching fixing the first coordinate is incompatible with a second matching whose displacements are odd multiples of a common vector with nonzero first coordinate and nonzero coordinate sum. Both possible reductions of its direction at three are excluded. Two matchings fixing the same coordinate are also excluded at distinct binary levels. The general question still includes two noncoordinate directions.

[Paper](Directions.pdf) · [TeX](Directions.tex) · [Full argument](Additional-results.md)

Run both commands in this folder with Python 3.12 and assertions enabled. Neither calculation reads a data file.

~~~sh
python -B horizontal.py
python -B diagonal.py
~~~

The [horizontal calculation](horizontal.py) determines the 18 normalized candidates in the [first table](horizontal.txt). The [diagonal calculation](diagonal.py) gives the [residue counts](diagonal.txt). The manuscript proves the coverage and excludes the remaining cases. The earlier six-crossing statement uses a different, weaker conclusion under its own hypotheses.

## Parallel steps in the nine-cell model

Under the stated integral array hypotheses, two parallel matchings at distinct binary levels cannot both preserve rows, columns or groups. Only the diagonal residue direction with both coordinates equal and nonzero modulo three remains possible for parallel steps. The proof includes a construction showing why equal levels require different hypotheses.

[Proof](Parallel.md) · [PDF](Parallel.pdf) · [TeX](Parallel.tex)

## The diagonal direction at three

With a common binary valuation for the designated pair gaps and the corresponding congruence on each triangle, the diagonal case is excluded as well. Together with the companion proof this rules out two parallel directions of distinct binary levels with nonzero coordinate sum in the stated model. For two freely varying nonparallel directions the general classification is still open here.

[Paper](Fibers.pdf) · [TeX](Fibers.tex) · [Proof](Fibers.md)

Run **python -B fibers.py** with Python 3.11 or newer. The [calculation](fibers.py) and [counts](fibers.txt) cover the modulus-nine step. An independent [implementation](second.js) uses the inverse assignment and solves the two congruences for the majority values by search. Run **node second.js** with Node.js 20 or later and compare the [result](second.txt). Both computations are offline. The proof explains why these tests suffice for one branch and treats the other branches directly.

## Two nonparallel directions preserving the same rows

After normalization at three, suppose both matchings preserve rows and their steps have nonzero coordinates and nonzero coordinate sums. For nonparallel steps, their first-coordinate binary levels must then agree. Exchanging coordinates gives the column version. This uses the equal-sum pair and triangle structure without assuming the binary conditions on these pieces. The next two arguments treat equal levels. Configurations without a common preserved coordinate class are outside this result.

[Proof](Rows.md) · [Paper](Rows.pdf) · [TeX](Rows.tex) · [Examples](rows.py) · [Output](rows.txt)

Run **python -B rows.py** with Python 3.11 or later and assertions enabled. The program illustrates the two shapes of a row, the moment identities, the progression ambiguity without the valuation inequality, and the reflection obstruction. The proof does not use finite bounds on the displacements.

## Equal binary levels and the two slopes

Suppose both nonparallel matchings preserve the rows under the stated nine-cell hypotheses, the step coordinates and their sums are nonzero and the first-coordinate binary levels agree. The slopes have equal valuation at three and their quotient reduces to one modulo three. In at least two rows the four first coordinates are distinct and the alternating components are three quadrilaterals. The proof separates a possible twelve-cycle by using common column means and a finite test with exact rational arithmetic. The [common-axis argument](Common-axis.md) resolves the remaining mixed rows under these hypotheses. The unrestricted classification remains separate.

[Proof](Levels.md) · [Paper](Levels.pdf) · [TeX](Levels.tex) · [Rational calculation](levels.py) · [Output](levels.txt)

Run **python -B levels.py** in this directory with Python 3.11 or later and assertions enabled. The calculation in the reflected case does not impose any size cutoffs.

The [modulus-nine condition](Levels.md) shows that every sum residue modulo nine occurs an even number of times in each row. Run **python -B lift.py** with Python 3.11 or later and assertions enabled. The [program](lift.py) enumerates all lifts of the surviving nonzero parity vectors to modulus 27. Compare [the complete output](lift.txt). Vanishing of the projection modulo nine does not imply cancellation at the original integral exponents.

## A common preserved axis

Under the nine-cell hypotheses, two nonparallel matching steps with nonzero coordinates and nonzero coordinate sums cannot both preserve the rows or both preserve the columns. At unequal binary levels use the [row obstruction](Rows.md). At equal levels the [slope and residue reduction](Levels.md) produces two mixed rows. The [permutation proof](Common-axis.md) excludes all such pairs by interpolation of minors of degree at most four and exact tests of their rational roots. The result concerns a common preserved axis. It does not settle the unrestricted classification at arity thirty-six.

[Paper](Common-axis.pdf) · [TeX](Common-axis.tex) · [Permutation test](mixed_rows.py) · [Output](mixed_rows.txt)

Run **python -B levels.py**, **python -B lift.py** and **python -B mixed_rows.py** with assertions enabled under Python 3.11 or later. The last calculation checks 60,543 distinct pairs of an exceptional index and a permutation, and 35,824 additional instances at roots of the selected minors. These counts include the lower-rank cases.

## A rank-three exclusion for a deletion with all residue classes present

The deletion argument excludes further arity-36 configurations under the triple independence and coset hypotheses. It does not follow from the common-axis argument.

[Proof](Quotients.md) · [Combined manuscript](article.tex)

## A four-term relation in rank three

With every triple of directions independent, two binary matchings and two ternary line bounds force four translates of one rectangle. This removes the coset hypothesis in [the deletion test](Quotients.md) for this branch. The height test in the projected array gives necessary linear conditions only.

[Layer proof and height test](Layers.md) · [Combined manuscript](article.tex)

## Three dependent directions

The last sections of the main proof give a separation test on saturated cosets. For two equal remaining primes they recover the two projected sides up to interchange. At arity 36 this applies to the branch in which just three of the four directions occur in a minimal dependence. The separation and ordering conditions are essential to the deduction of a product here.

## Small mixed-prime masks and exchanges of projected sides

For four distinct directions of rank three with a dependent triple, the planar factor has mass twelve or eighteen. The mixed deletion theorem, the twelve-point classification and the eighteen-point matching reduction below narrow this branch. They do not settle every exchange or the general planar approximation question. The connected six-by-six branch admits an exact step criterion. The equal-valuation case reduces to eight maximal linear families. For rank three with no dependent triple any nontrivial decomposition gives the rectangular obstruction under the stated orientation hypotheses.

[Detailed proof](Mixed-masks.md) · [PDF](Mixed-masks.pdf) · [TeX](Mixed-masks.tex)
