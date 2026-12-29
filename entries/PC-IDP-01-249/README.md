# The coefficient-four question

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-249 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Open question |
| Status in this edition | Open |
| Evidence | Unverified |

## Proofs and computations for this entry

The stronger constant $4-q$ holds for every placement of the three terminals on partial 2-trees, with two-terminal substitutions allowed. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument.

[Three-terminal inequalities and two connectivity tests on partial 2-trees](Width-two.md) · [PDF](Width-two.pdf) · [TeX](Width-two.tex)

[width_two.py](width_two.py) · [Output](width_two.txt)<br>
[unpacked.py](unpacked.py) · [Output](unpacked.txt)

[A smaller cone when two terminals lie on a completion edge](Arms.md) · [PDF](Arms.pdf) · [TeX](Arms.tex)


[Connectivity comparisons when a separator splits both queries](Crossing.md) · [PDF](Crossing.pdf) · [TeX](Crossing.tex)

[crossing.py](crossing.py) · [Output](crossing.txt)

[Eliminating a marked vertex with two neighbors](Ear.md) · [PDF](Ear.pdf) · [TeX](Ear.tex)

[ear_check.py](ear_check.py) · [Output](ear_check.txt)

The primary verification uses the Python standard library. The second implementation uses NumPy for explicit integer coefficient arrays.

## Mathematical supplements

[Mixed edge scalings in the three-terminal comparison](Mixed-scalings.md) · [PDF](Mixed-scalings.pdf) · [TeX](Mixed-scalings.tex)

[Rank and product tests](mixed_product.py) · [Output](mixed_product.txt)

Run from this directory with Python 3.11 or newer. Keep assertions enabled.

```text
python -B mixed_product.py
```

The mixed scaling result gives a sufficient interval depending on a partition and its shared rank. The unrestricted comparison remains outside this conclusion.

## Three-terminal pressure estimates

Sections 2 to 4 derive the two pressure inputs used by the mixed scaling argument. Section 5 gives a different, sufficient tree test for the coefficient-four problem. A failed test leaves the original inequality undecided.

Run `python -B tree_check.py` with Python 3.11 or newer and assertions enabled.

[Tree bounds and pressure proof](Tree-bounds.md) · [Rational tests](tree_check.py) · [Output](tree_check.txt)

## Statement and scope

It remains open here whether every actual three-terminal input satisfies the quadratic criterion with constant four.

## Argument and limitations

A negative self-pair score requires $z>0$, $g+k<qz/2$ and $(1+2g/(hz))(1+2k/(hz))<1/h$. The family reduction and closure formulas narrow the search. Realizability of such a triple is unresolved. For $d=2\min(n-1,r)+1$ on the median block, the bounds with constants two and four hold for $0<1-q\le1/(16d^2)$ and $0<1-q\le1/(8d^2)$ respectively. If $d\ge4$ and the smaller attachment is at most a $1/d$ fraction of their sum, the coefficient-four comparison holds for $(1-q)/q\le1/(40d)$. For $K=2,4$ a further sufficient condition for the coefficient-$K$ test is $(1-q)/q\le K/(\mathrm e^2(d+2)^2)$, using the actual degree factor in the tilted evaluation. This is still a size-dependent interval. In the partition test, $d=2(r(X)+\nu(Y))+1$ suffices for either constant $K=2,4$ when $(1-q)/q\le K/(\mathrm e^2(d+2)^2)$.

The question or extension remains open in this treatment.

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

Yang-Guang Yang, *The coefficient-four question*, [PC-IDP-01-249](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The interpolation estimate gives constant two on an interval determined by the median block, with arbitrary external arms. At other parameters constant four for all realizable inputs is unresolved.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## A sufficient condition using root separation

For $d=2\min(n-1,r)+1\ge4$, let $\sigma$ be the probability of root separation in the independent law defined by the polynomial convention in the manuscript. The coefficient-four bound follows when $(1-q)/q\le\min(1/(40d),\sigma^2/2)$. For $\sigma\ge1/\sqrt{20d}$ this supplies an interval of order $1/d$ without a balance requirement. See the section on transferring a separation estimate in [the TeX manuscript](article.tex). The unrestricted question remains open.

## Computation for this entry

Run `python -B example.py` and compare the output with [expected.txt](expected.txt). This [program](example.py) tests the partition and transfer estimates on four vertices. Its scope is limited to the indicated step.

## Quantitative bound

For $K=2,4$ a further sufficient condition for the coefficient-$K$ test is $(1-q)/q\le K/(\mathrm e^2(d+2)^2)$, using the actual degree factor in the tilted evaluation. This is still a size-dependent interval.

Run `python -B quadratic.py` with assertions enabled. The [exact tests](quadratic.txt) cover integer degrees and rational attachment fractions in the specified ranges.

## Scope and reproducibility

Run each of [crossing.py](crossing.py), [quadratic.py](quadratic.py) and [partition.py](partition.py) with Python 3.12, option `-B` and assertions enabled. Compare standard output with [crossing.txt](crossing.txt), [quadratic.txt](quadratic.txt) and [partition.txt](partition.txt), respectively. These checks cover finite cases of the path count, the numerical estimates and the partition bounds.

## A sufficient condition from rank concentration

[Paper](entropy.pdf) · [TeX source](entropy.tex). The refined bound uses only the sum of the two unconditional attachment probabilities. The proof includes the entropy estimate and states the incident-edge input separately.

## Additional exact checks

Run `python -B rank_checks.py` with Python 3.10 or later and compare the [expected output](rank_checks.txt). These checks cover the reset bound for complementary bit conventions, the signed margin and covariance calculation on small graphs, a grid of forest probabilities and the abstract repetition example. They do not constitute a proof beyond the tested inputs.

## Bit checks

Finite checks for the complementary derivative and conditional attachment estimates. Run `python -B bit_checks.py` here with Python 3.10 or later, without optimization. Compare the [reference output](bit_checks.txt).

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## A sufficient interval from the independent endpoint

[Article](Three-terminals.pdf) · [Source](Three-terminals.tex) · [Argument](Three-terminals.md)

With $d=2j+1\ge5$, choose $j$ equal to the number of vertices minus one or the cycle rank of a connected graph. For $K=2,4$ the condition $(1-q)/q\le K/(2(d+11)^2)$ suffices for the coefficient-$K$ test, using the stated incident-edge and target-wiring inputs. Use the better bound when several are available. The condition still depends on the degree.

Run the following commands from this directory. The check uses Node.js 18 or later. The source uses pdfLaTeX.

~~~sh
node three_terminals.js
pdflatex -no-shell-escape -halt-on-error Three-terminals.tex
pdflatex -no-shell-escape -halt-on-error Three-terminals.tex
~~~

The [integer check](three_terminals.js) treats the four-vertex complete graph with activities zero, one half or two on each edge. The first two vertices are the roots and the third is the mark. It tests both choices of degree, compares three parameter values with the independent endpoint and applies the quadratic test when its premise holds. The [expected counts](three_terminals.txt) describe those finite tests.

[Degree and cactus bounds](Tree-degree.md) · [Degree and cactus bounds source](Tree-degree.tex) · [Degree and cactus bounds PDF](Tree-degree.pdf)

## Further results

[A larger range for the coefficient four](Additional-results.md)

## Cycle rank at most four

For every cluster weight strictly between zero and one, the coefficient-four inequality holds on every graph of cycle rank at most four and after arbitrary two-terminal edge substitutions. The proof separates a finite polynomial calculation from the operations used to recover all graphs in this class. The unrestricted question remains open.

[Proof](Rank-four.md) · [Paper](Rank-four.pdf) · [Source](Rank-four.tex) · [Programs and counts](Cone-calculation.md)

## Three-terminal coefficients and composition

The coefficient-four criterion holds for every three-terminal host of cycle rank at most six or with at most sixteen ordinary edges, including arbitrary two-terminal replacements. A stronger allocation result gives the two upper margins after gluing. The unrestricted criterion remains open here.

[Theorem and proof](Coefficient-cone.md) · [PDF](Coefficient-cone.pdf) · [TeX](Coefficient-cone.tex) · [Programs and output](cone/README.md)

## Repeated changes at the three sites

Attaching an arbitrary two-terminal network to any pair of the three sites or moving a site along a new two-terminal network preserves the coefficient inequalities with the stated allocation. The sites after the operation specify the next step. One consequence covers the last three vertices of the third power of a path of any length and the associated gluing at two roots. No global size bound applies to the resulting networks.

[Theorem and proof](Extensions.md) · [PDF](Extensions.pdf) · [TeX](Extensions.tex) · [Arithmetic](extensions.py) · [Output](extensions.txt)

Run **python -B extensions.py** with Python 3.11 or later. The 3600 equalities use polynomial interpolation. The coefficient signs and induction are proved separately.

## Unions along a common triple

When two networks share all three sites and no other vertices, the coefficient inequalities with a movable deduction are preserved. A linear test for the deduction reduces the sign calculation to 21 pairs of rays. This permits any number of stars on the same hubs. After making two such networks, identify just their two roots to obtain the stated four margins for the roots and marks.

[Proof](Three-site-unions.md) · [Paper](Three-site-unions.pdf) · [TeX](Three-site-unions.tex) · [Finite starting classes and four margins](Coefficient-cone.md)

Use Python 3.11 or later with assertions enabled. Run **python -B unions.py** for the [direct expansion](unions.py) and compare the [table](unions.txt). Run **python -B interpolate.py** for the [interpolation and partition calculations](interpolate.py) and compare the [output](interpolate.txt). Both programs use only the standard library.

## A three-vertex cover with arbitrary marks

Theorem 2 gives the quadratic test with constant four for arbitrary choices of the mark and the two roots on this graph class. It also permits a movable deduction at each monomial.

Here a cover is a set of at most three vertices meeting every edge. There is no bound on the number of vertices outside it. The transfer and its separate reconstruction address the four margins and the three-site allocation.

[Proof](Cover.md) · [Paper](Cover.pdf) · [TeX](Cover.tex) · [Transfer](hubs.py) · [Counts](hubs.txt) · [Partition inversion](lattice.py) · [Output](lattice.txt)

Run **python -B hubs.py** and **python -B lattice.py** in this directory with Python 3.11 or later and assertions enabled. Both calculations use only the standard library. Compare their coefficient digests and the two output files. The general question beyond this class is separate.

## Four covering vertices containing the queries

When a vertex cover of at most four vertices contains all query sites, the four activity coefficient inequalities and the three-site allocation hold for every cluster weight strictly between zero and one. Direct edges, arbitrarily many exterior stars on any of the four triples or on the full cover, and two-terminal replacements are included. For three covering vertices the companion result allows arbitrary query positions. The general problem remains separate.

[Proof](Marked.md) · [Paper](Marked.pdf) · [TeX](Marked.tex) · [Signs](marked.py) · [Output](marked.txt) · [Refinement sums](spectra.py) · [Output](spectra.txt)

Run **python -B marked.py** and **python -B spectra.py** in this directory with Python 3.11 or later and assertions enabled. The first calculation tests 8,709,120 polynomials on 1,134 product columns. The second compares every column with a product formula for its 225 cumulative sums and checks the single-edge maps and query weights. The paper explains the two distinct roles of these programs.

## One exterior query site

A vertex cover of size at most four may miss one distinct query site. At cluster weight $0<q<1$, all four coefficient inequalities still hold. For three sites the adjusted sum is at least $(2-q)z$ and the allocation constant improves to $4-q$. The stronger sum bound also holds with arbitrary site placements on a graph with a three-vertex cover. The example on $K_{2,3}$ shows first-order sharpness for the sum bound as $q$ tends to zero. The host graph must meet the cover hypotheses before any two-terminal replacements.

Read [Theorem 3 and its proof](Marked.md#a-single-marked-vertex-outside-the-cover) or the [paper](Marked.pdf) with its [source](Marked.tex). Run **python -B linear.py**, **python -B exterior.py** and **python -B scorecheck.py** with Python 3.11 or later in this directory. Leave assertions enabled. The calculation uses the local transfer modules and tests 115,240,320 signs for the exterior site. A separate implementation compares 345,600 score vectors.

[Linear tests](linear.py) · [Output](linear.txt) · [Exterior site](exterior.py) · [Output](exterior.txt) · [Score check](scorecheck.py) · [Output](scorecheck.txt)

## A simultaneous restriction on all edges

In any least-edge failure, the wired responses of ordinary root connection and mark attachment have the same strict sign at every edge. Summing over an incident star bounds the gap in the coefficient-four test. The argument gives necessary conditions only.

[Derivation](Response.md) · [Exact examples](response.py) · [Expected output](response.txt)

## Component sizes and three-terminal connectivity bounds

A connected-component estimate proves the coefficient-four test when $1-q\le4/(n^2-4)$. Connected cuts give sufficient conditions at all cluster weights for dense graphs. The unrestricted case remains separate. A sharper expansion keeps only cuts separating the two specified vertices. This gives sufficient conditions in terms of bridges and a direct link even when the rest of the graph has unrestricted size.

[Detailed proof](Components.md) · [PDF](Components.pdf) · [TeX](Components.tex)

The resistance estimate gives a sufficient test using induced paths. With $h=1-q$, a link from the mark to either root of activity at least $q/[2(1+h)]$ suffices for coefficient four without an ordering hypothesis. Links to both roots with activity product at least $h/[2(1+h)]$ suffice for coefficient two. The exact regions concern a relaxation of the possible terminal probabilities. The parallel composition criterion treats all real coefficients at least two and all partners in the specified relaxation. A three-edge star of equal activities at least one half suffices for coefficient four.

[Program](resistance.py) · [Output](resistance.txt)<br>
[Program](links.py) · [Output](links.txt)<br>
[Program](partners.py) · [Output](partners.txt)

Section 6 of [Tree bounds](Tree-bounds.md) characterizes equality in the lower covariance comparison and bounds the strict difference by a product of incident differences in two smaller graphs. The [exact calculation](tree_check.py) includes both lower and upper comparisons.
