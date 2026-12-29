# Exceptional cells

Tests the last two slopes for the six-crossing bound, using all 24 permutations.

Run Python 3.12 with assertions enabled. The program uses only the standard library. This is a finite check of the specified step.

~~~sh
python -B check.py
~~~

~~~text
0132 []
1023 []
1320 [-1]
2130 [2]
3021 [2]
3102 [-1]
PASS no permutation admits both slopes
~~~

## Opposite and adjacent pairs

A centered list with four labeled positions need not have equal gaps for complementary pairs. For example the gaps for the two opposite pairs in $(-3,-1,1,3)$ are six and two. In the manuscript the two lists are indexed by sign pairs. Only positions differing in one sign have the automatic equal-gap property.

The [symbolic test](gap_profiles.py) checks the remaining case after the gap identities and the residue condition give one slope equal to minus one, possibly after interchanging the two coordinates. Call the other rational slope $b$. With each coordinate multiplied by two, loop over the 24 bijections of the two lists, six choices of the repeated level, both orders of the other levels and six possible edges for each slope. The conditions have degree at most two in $b$. Three integer evaluations recover every polynomial. A nonzero equation leaves at most two rational roots, obtained by the integer discriminant test. Each such candidate is tested against every original condition. If the equations vanish identically, an identically zero required displacement or repeated centered level rules out that choice.

~~~sh
python -B gap_profiles.py
~~~

All 10,368 labeled choices are checked. Four have only zero polynomial constraints and fail the nonzero requirements. No rational slope in the specified residue class survives. See the [transcript](gap-output.txt). This does not exclude cells without the stated marginal lists.

## The common binary valuation

The [exact slope check](binary_gap.py) also handles slopes outside the given residue class. It starts after the elementary gap test has forced one of the slopes to be minus one, zero, one or two. The other slope remains a rational unknown. The [result](binary_gap.txt) is from all 41,472 labeled choices. No finite cutoff on the unknown slope is used.

~~~sh
python -B binary_gap.py
~~~

For each surviving pair of slopes compare the gap of the marked pair with the reference gap in an intact parallelogram. A positive rational ratio has binary valuation zero precisely when its numerator and denominator in lowest terms are both odd. Of the six unordered pairs left by the slope equations only two survive this test. Each has a zero coordinate projection. The proof in the article requires an internal edge of each slope, an inherited pair of marginal lists and the common binary valuation. It does not assert that every labeling satisfies these hypotheses.
