# A forest limit of cluster coefficient bounds

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-187 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probabilistic combinatorics |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Proofs and computations for this entry

For the two placements in Theorem 2 of the partial 2-tree argument, substitute the scaled activities before taking the forest limit. The lower and upper margins survive coefficientwise after division by the common power of the cluster weight. This does not establish the stronger edge bound.

[Three-terminal inequalities and two connectivity tests on partial 2-trees](Width-two.md) · [PDF](Width-two.pdf) · [TeX](Width-two.tex)

[width_two.py](width_two.py) · [Output](width_two.txt)<br>
[unpacked.py](unpacked.py) · [Output](unpacked.txt)

The primary verification uses the Python standard library. The second implementation uses NumPy for explicit integer coefficient arrays.

## Local derivation

The local example includes the full cactus argument. Run `python -B cactus_check.py` with assertions enabled.

[Entry-specific derivation](Derivation.md) · [Tree and cycle cases](cactus_check.py) · [Output](cactus_check.txt)

## Statement and scope

Scale activities as $q w_e$ and let $q$ decrease to zero. The connectivity coefficient bounds pass to the unrooted law on the same graph class.

## Argument and limitations

The surviving subgraphs have zero cycle rank. The upper limit gives a factor involving two and the larger marginal, weaker than the edge target.

The conclusion requires the indicated inputs. The calculation cannot certify its own premises.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Five-edge coefficient -2 ((0, 2), (0, 3), (1, 4), (2, 4), (3, 4))
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A011/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A forest limit of cluster coefficient bounds*, [PC-IDP-01-187](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-187), v1.0.0. Associated study [ PC-IDP-01-A011 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A011).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The positive-$q$ inequalities must hold for the same graph class along the full approach to zero with activities $q w_e$.

For $n$ vertices divide every term by $q^n$. Its power of $q$ becomes $|A|-n+k(A)$, the cycle rank. Thus forests survive with weight $\prod_{e\in A}w_e$ and cyclic sets vanish. The empty configuration gives positive limiting denominator. Finite sums, products and cleared inequalities pass to the limit. A limit of nonnegative inequalities need not be strict.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## A coefficient theorem for unrooted forests

Let the host have ordinary cycle rank at most six or at most sixteen ordinary edges. One may add arbitrary two-terminal networks on the tested pairs and replace any ordinary host edge by an arbitrary two-terminal network, with disjoint interiors as in the [local lemma](Rank-lemma.md). On the resulting graph write $Z_F$ for the forest sum, $p$ for the probability that the two endpoints of the first pair are in distinct components occupied in either order by the second pair, $c$ for the covariance of the tests, and $y$ for either marginal. Both
$$
           Z_F^2(c-yp),\qquad Z_F^2(2p-c-yp)
$$
have nonnegative coefficients in the individual forest weights.

Indeed take the graph after all substitutions and let $n$ be its number of vertices. Fix an exponent vector $\alpha$. Substituting $z_e=qw_e$ in a polynomial with nonnegative activity coefficients and multiplying by $q^{-2n}$ scales that coefficient by the positive factor $q^{|\alpha|-2n}$. The local lemma gives the two signs for every $0<q<1$ with upper expression $2p-(1-q)(c+yp)$. Each cleared term is a product of two event masses, possibly with a scalar factor involving $q$. For each copy the scaled mass divided by $q^n$ has only powers $q^{|A|-n+k(A)}$. These exponents are nonnegative and vanish exactly for forests. Thus every coefficient has a finite limit, obtained by retaining forests in both copies. This proves the two displayed signs, even when the added networks exceed both host budgets. It gives no unrestricted negative correlation statement for edge indicators.

[Local coefficient proof](Rank-lemma.md) · [Graph enumeration](rank-checks/README.md) · [Sources](Rank-sources.md)

## Three-terminal coefficients and composition

The two-network theorem also gives forest inequalities. On the glued graph substitute $y_e=q w_e$ for each ordinary edge. The mass of $F$ divided by $q^{|V|}$ becomes $q^{|F|-|V|+k(F)}\prod_{e\in F}w_e$. Its exponent of $q$ is zero precisely on forests. Divide each quadratic margin by $q^{2|V|}$ and let $q$ tend to zero from above. Every activity coefficient has a finite limit as all state sums are finite. The positive rescaling preserves its sign, so the forest bounds hold in this glued class, with $h=1$. A fixed extra power of $q$ used for the gluing normalization is removed before this rescaling.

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

The three-site conclusion can be used before taking a forest limit. The proof below uses an explicit colour calculation for all mark positions on a three-vertex cover.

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

## A coefficient upper bound for overlapping forest tests

Pass the stronger overlapping-query residual to the weighted forest law under the stated cover assumptions. The zero-cluster-weight limit is taken after the activity scaling.

[Derivation](Marginal.md) · [Combined manuscript](article.tex)
