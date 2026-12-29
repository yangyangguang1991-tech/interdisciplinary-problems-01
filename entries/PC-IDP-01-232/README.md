# The unrestricted upper bound remains open

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-232 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Open question |
| Status in this edition | Open |
| Evidence | Unverified |

## Proofs and computations for this entry

Both upper margins hold coefficientwise for a queried completion edge and for a cut along a completion edge separating the two queries in a partial 2-tree. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument.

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

[Entry-specific derivation](Derivation.md)

[Derivative checks](pivotal_check.py)

Run `python -B pivotal_check.py` with Python 3.11 or newer and assertions enabled.

## Further calculations

For a composition built only from the graph operations below, multiplying the second coefficient bound by $1-q$ gives the required upper marginal tests at every step. A general attachment at three vertices is outside the substitution rule.

[Sharp crossing bounds](Cactus-bounds.md)

[Cactus calculations](cactus_check.py) · [Output](cactus_check.txt)

[Expected output of pivotal check](pivotal_check.txt)

Run `python -B cactus_check.py` with Python 3.11 or newer and assertions enabled.

## Statement and scope

The module bound does not supply the upper comparison for every recursive root step.

## Argument and limitations

The two-mark calculation handles the case where the mark marginal is larger. In the other order, a violation on a glued pair would force a failed single-network quadratic test on one side. A general recursive step need not have this form. The stronger quadratic input near one can be checked on the median block of each three-terminal side. The four-terminal bound also passes through shared blocks in its local interval. On a remaining block with $n\ge2$ vertices it suffices that $1-q\le 2^{-(3n-4)}/(2(n-1)\sqrt{3n-4})$. For a simple graph with two disjoint paths between the terminal pairs, the fair crossing probability has a lower bound of order $n\,2^{-3n}$. A clique with four independent terminals gives the same order. The comparison interval improves to $1-q\le 2^{-(3n-4)}/\sqrt{3n-4}$ for graphs with at most $n$ vertices. The size restriction remains essential to this argument. For $E=X\sqcup Y$, put $M=2r(X)+|Y|-r(E)$ and $L=3M+5$. Both signs $c\ge0$ and $p-(1-q)c\ge0$ hold coefficientwise after clearing $Z^2$ for $1-q\le2^{-L}/((M+1)\sqrt L)$.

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

Yang-Guang Yang, *The unrestricted upper bound remains open*, [PC-IDP-01-232](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-232), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The reduction for two networks uses a quadratic comparison on their inputs. It does not establish a corresponding inequality at an arbitrary recursive root step.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Quantitative bound

For a simple graph with two disjoint paths between the terminal pairs, the fair crossing probability has a lower bound of order $n\,2^{-3n}$. A clique with four independent terminals gives the same order. The comparison interval improves to $1-q\le 2^{-(3n-4)}/\sqrt{3n-4}$ for graphs with at most $n$ vertices. The size restriction remains essential to this argument.

Run `python -B crossing.py` with assertions enabled. The [exact counts](crossing.txt) test the path argument through six vertices.

## Scope and reproducibility

Run each of [crossing.py](crossing.py), [quadratic.py](quadratic.py) and [partition.py](partition.py) with Python 3.12, option `-B` and assertions enabled. Compare standard output with [crossing.txt](crossing.txt), [quadratic.txt](quadratic.txt) and [partition.txt](partition.txt), respectively. These checks cover finite cases of the path count, the numerical estimates and the partition bounds.

## Additional exact checks

Run `python -B rank_checks.py` with Python 3.10 or later and compare the [expected output](rank_checks.txt). These checks cover the reset bound for complementary bit conventions, the signed margin and covariance calculation on small graphs, a grid of forest probabilities and the abstract repetition example. They do not constitute a proof beyond the tested inputs.

## Bit checks

Finite checks for the complementary derivative and conditional attachment estimates. Run `python -B bit_checks.py` here with Python 3.10 or later, without optimization. Compare the [reference output](bit_checks.txt).

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[The two upper comparisons have different quantifiers](Additional-results.md)

## A precise distinction under attachment

[Application](Additional-results.md) · [Terminal identities](Attachments.md) · [Exact check](attachment.py) · [Expected counts](attachment.txt)

## Three-terminal coefficients and composition

The allocation of a total deduction between the two local coordinates proves the upper margin at the marks. A prescribed deduction from each coordinate fails on a nine-vertex graph. The composition theorem covers two qualifying sides at a single interface.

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

Each upper comparison holds with either marginal and arbitrary query locations on this graph class. The stronger coefficient bound obtained by replacing the right side by the crossing mass fails on a four-cycle.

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
