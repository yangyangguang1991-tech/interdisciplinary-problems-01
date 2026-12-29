# A common endpoint

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-263 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Proofs and computations for this entry

When two queries share one endpoint, the three-terminal coefficient inequalities of Theorem 1 are available on any partial 2-tree. The numerical argument in the entry applies to a wider class.

[Three-terminal inequalities and two connectivity tests on partial 2-trees](Width-two.md) · [PDF](Width-two.pdf) · [TeX](Width-two.tex)

[width_two.py](width_two.py) · [Output](width_two.txt)<br>
[unpacked.py](unpacked.py) · [Output](unpacked.txt)

The primary verification uses the Python standard library. The second implementation uses NumPy for explicit integer coefficient arrays.

## Three-terminal pressure estimates

For tests with exactly one shared endpoint, name that endpoint $o$. The proof gives both lower comparisons and the upper residual without a table assumption. When both pairs coincide, $c=x(1-x)$ and $p=1-x$, so $p-hc=(1-x)(1-hx)$. If an endpoint pair is a loop then $c=p=0$.

Run `python -B tree_check.py` with Python 3.11 or newer and assertions enabled.

[Tree bounds and pressure proof](Tree-bounds.md) · [PDF](Tree-bounds.pdf) · [TeX](Tree-bounds.tex) · [Rational tests](tree_check.py) · [Output](tree_check.txt)

## Statement and scope

For overlapping tested pairs the proposed lower bound follows from target merging, and the nonnegative ratio from the adjacent-edge sign.

## Argument and limitations

These are numerical inputs from the cited work. Parallel tests can be treated as a single connectivity indicator.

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

Yang-Guang Yang, *A common endpoint*, [PC-IDP-01-263](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-263), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Use a target-merging comparison and the inclusion sign for probes sharing an endpoint. Both are numerical statements.

For two probes sharing one endpoint the crossing event identifies the other endpoints while separating the shared endpoint. In the two-probe formula the sign of inclusion covariance is opposite to $p-hc$ at positive activities. The incident-edge input therefore gives $p-hc\ge0$. The lower bound on $c$ uses the hitting comparison separately. If the probes coincide as pairs, the connectivity covariance is simply $x(1-x)$.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Three-terminal coefficients and composition

For the queries $oi,ov$ on the three-terminal graph the crossing mass is $B$. The first cleared lower margin is $DZ-(C+D)(A+D+B)=R$. The second is $DZ-(A+D)(C+D+B)=DN-AB-AC$. Permuting the third label in the coefficient theorem gives both signs. Moreover the cleared value of crossing probability minus $h$ times covariance is $BT-hR$, which is nonnegative in every activity coefficient by the linear bound. These conclusions apply to the stated finite classes and replacements without requiring an external correlation inequality.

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

The calculations with three labels apply when the queries have one endpoint in common. The allocation is available for each choice of the common endpoint.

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

## A stronger residual on covered graphs

Target merging and the adjacent-edge sign yield a numerical bound. The cover assumptions permit a stronger coefficient bound.

[Derivation](Marginal.md) · [Combined manuscript](article.tex)

Section 6 of [Tree bounds](Tree-bounds.md) characterizes equality in the lower covariance comparison and bounds the strict difference by a product of incident differences in two smaller graphs. The [exact calculation](tree_check.py) includes both lower and upper comparisons.
