# All terminal positions on complete bipartite graphs with three hubs

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-466 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Open question |
| Status in this edition | Open |
| Evidence | Unverified |


## Proofs and computations for this entry

All fitted binomial and Poisson comparisons hold for a simple middle layer with at most one cycle, which if present must have length four. Parallel terminal bundles may have arbitrary sizes. The highest-tail comparison extends to larger layers with balanced supply degrees.

[Fitted flow tails for a four-arc middle layer and a highest-tail comparison for larger layers](Layer.md) · [PDF](Layer.pdf) · [TeX](Layer.tex)

[layer.py](layer.py) · [Output](layer.txt)<br>
[stationarity.py](stationarity.py) · [Output](stationarity.txt)

## Terminal trials and the matching condition

For independent unit edges, the first binomial and Poisson comparisons hold when no component of the simple graph left after removing both terminals contains a matching of size three. The number of interior vertices is unrestricted. In particular this covers $K_{4,n}$ with the two terminals in its part of size four. A terminal trial uses conditional association in the reversed graph. The proof includes the resampling argument and explains why the same probability accounting fails at an internal vertex.

[Mathematical argument](Terminal.md) · [PDF](Terminal.pdf) · [TeX](Terminal.tex) · [Exact tests](terminal.py) · [Output](terminal.txt)

Run **python -B terminal.py** in this directory with Python 3.11 or later. Keep assertions enabled. The tests use only the standard library and cover the conditional inequality, the transfer identity, the matching argument and an internal counterexample. Higher tail indices on unrestricted graphs remain outside the theorem.

## Mathematical supplements

[Binomial and Poisson comparisons for flows with six random edges](Flow-comparisons.md) · [PDF](Flow-comparisons.pdf) · [TeX](Flow-comparisons.tex)

[Coefficient expansion](cycle_check.py) · [Table](cycle-table.txt) · [Vertex-state calculation](cycle_states.py) · [Output](cycle_states.txt)

Run from this directory with Python 3.11 or newer. Keep assertions enabled.

```text
python -B cycle_check.py
python -B cycle_states.py --compare
```

For at most six independently retained unit edges with any fixed integral capacities, the two papers give survival log-concavity and the successive binomial and Poisson comparisons. The unrestricted network question remains separate.

## Statement and scope

On $K_{3,n}$, $n\ge3$, both the log-concavity and inferred Poisson parameter comparisons hold for every pair of terminals, including after replacing edges by internally disjoint paths with the original terminals retained. Cao and Xiao prove log-concavity in general. Does the inferred Poisson parameter comparison hold on every network?

## Argument and limitations

Two columns suffice for the small part. A weighted bound on simultaneous residual pairs gives three trials on the large part. For opposite parts the degree-two comparison follows by differentiation and the disjoint-occurrence inequality. Adding the direct edge is justified by finite-trial approximation. A further composition argument reduces the first Poisson comparison across a cut of size two to the two smaller networks with identified exits. Its scalar inequality has a rational interval certificate. A variational reduction to truncated binomial laws proves closure under independent addition with the sum of the two trial budgets. Approximation gives all Poisson comparisons under both independent addition and minima without a mass assumption. Survival log-concavity itself is preserved under both series and parallel composition. For independent integer capacities obeying the trial comparisons, an induction on clipped laws proves closure for a common tail or common head in directed networks, with all other arcs fixed. The Poisson version follows by approximation. For independent edge sampling the augmentation argument gives the finite comparison through matching number five. The accompanying paper extends it through seven with finite certificates. A projection bound for events differing in at least two coordinates holds for every finite dimension $d\ge2$. It gives the last gain comparison for fixed matching size $d$ when no single addition improves the fixed matching. For $d=4$ it completes all indices under that hypothesis, including instances of final matching number eight. The general Poisson comparison remains open here. The strict log-concavity result concerns the survival probabilities.

The question or extension remains open in this treatment.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Exact tails on independent parallel routes 25
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *All terminal positions on complete bipartite graphs with three hubs*, [PC-IDP-01-466](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-466), v1.0.0. Associated study [ PC-IDP-01-A018 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The finite families, a cut of size two and the independent composition theorem have separate hypotheses. The general edge-disjoint path count has not been shown to admit the required decomposition or to satisfy every adjacent Poisson comparison.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Computation for this entry

Run `python -B example.py` and compare the output with [expected.txt](expected.txt). This [program](example.py) checks the four-block polynomial certificate and the three-block expansion in the matching paper. Its scope is limited to the indicated step.

[Independent sums](trial-closure/paper.pdf) · [Directed networks and sampled matchings](terminal-arcs/paper.pdf). The latter includes the proof through matching number six. The unrestricted question remains open.

## Matching number seven

The [matching paper](matching.pdf) proves the binomial comparison for a loopless graph of matching number at most seven, with fixed edges and independently sampled edges. The [TeX source](matching.tex) contains all reductions and the arithmetic criteria. It uses a four-coordinate second-index test and a five-coordinate first-index test. Neither the statement nor the computation extends to unrestricted flows.

Run these commands from this directory with Python 3.11 or later and Node.js 24. Compare the outputs with [six.txt](six.txt), [seven.txt](seven.txt) and [five.txt](five.txt). Assertions must remain enabled. All inputs to these three proof computations are generated by the scripts.

~~~sh
python -B six.py
python -B seven.py
node five.js
~~~

## Separated events and the highest matching gain

The [projection calculation](separated.py) verifies the scalar step from two through eight independent coordinates with exact rational brackets. Run `python -B separated.py` in its directory using Python 3.12 with assertions enabled. Compare the [interval counts](separated.txt). The proof appears in the section on separated events in entry 466 and study A018. In the matching application the deterministic baseline cannot improve by adding a single sampled edge.

A second [integer bisection](integer_bounds.py) expands the binomial tail coefficients directly and uses brackets with denominator 16384. Run `python -B integer_bounds.py` and compare with [the interval totals and lower bounds](integer_bounds.csv). The last column is a lower bound for the minimum certified margin, in billionths. The different brackets change the subdivision counts.

## Separated events in finite products

See the [paper](separation.pdf) and [TeX source](separation.tex). The final gain application requires that no single addition improve the fixed matching. Run `python -B separation_all.py` with Python 3.10 or later and compare the output with [the reference](separation_all.txt). The algebra test uses an exact grid and the binomial test uses rational brackets. The analytic argument handles arbitrary dimension.

## Flow five

All five-bit families in the complementary-set count for network flows. Run `python -B flow_five.py` here with Python 3.10 or later, without optimization. Compare the [reference output](flow_five.txt).

## Cut checks

Minimum cuts and disjoint gain witnesses on four vertices. Run `python -B cut_checks.py` here with Python 3.10 or later, without optimization. Compare the [reference output](cut_checks.txt).

[Direct proof of the five-bit counting inequality](Five-bit-count.md)

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Six random edges

[Paper](Six-edges.pdf) · [LaTeX source](Six-edges.tex) · [Mathematical text](Six-edges.md)

For arbitrary fixed integral capacities, every coefficient of $H_k^2-H_{k-1}H_{k+1}$ with at most six singly occurring variables is nonnegative. This establishes survival log-concavity with at most six random unit edges. The accompanying [flow comparison paper](Flow-comparisons.md) treats the Poisson question for the same six-edge class. More than six random edges are outside this conclusion in a general network.

Run the two exact enumerations in this directory with Node.js 18 or later and Python 3.11 or later. Use pdfLaTeX twice to rebuild the paper.

~~~sh
node six_edges.js
python -B six_orbits.py
pdflatex -no-shell-escape -halt-on-error Six-edges.tex
pdflatex -no-shell-escape -halt-on-error Six-edges.tex
~~~

Compare [section counts](six_edges.txt) and [orbit counts](six_orbits.txt). The two programs count the same labelled families with different symmetry reductions. One tests unordered pairs of rank descriptions with repetition and the other tests ordered pairs.

## Further results

[The first binomial tail comparison for acyclic networks](First-tail.md) · [TeX](First-tail.tex) · [PDF](First-tail.pdf) · [Integer tests](check_tails.py) · [Expected totals](check_tails.txt) · [Flow comparisons with seven random edges](Seven-arcs.md) · [Seven-edge TeX](Seven-arcs.tex) · [Seven-edge PDF](Seven-arcs.pdf) · [Exact coefficient expansion](exit_allocation.py) · [Coefficient totals](exit_allocation.txt)

The acyclic-network result compares the first two tails and characterizes equality. The second theorem allows dependent choices within each vertex of a bipartite graph. Run `python -B check_tails.py` and `python -B exit_allocation.py` in this directory with Python 3.11 or later. The seven-edge result concerns successive binomial and Poisson comparisons. The proof of survival log-concavity with six random edges has a separate scope.

## The first comparison with cycles

The first two flow tails admit the original edge budget when each strongly connected component of the directed representation has a tree as its underlying simple graph. In particular this includes undirected networks that become forests on removal of the two terminals. The statement concerns the first comparison only.

[Proof](Forest-flow.md) · [PDF](Forest-flow.pdf) · [TeX](Forest-flow.tex) · [Exact test](forest_flow.py) · [Output](forest_flow.txt)

Run `python -B forest_flow.py` from this directory with Python 3.12 and assertions enabled.

## Cyclic components with several entries

The first binomial and Poisson comparisons also hold for the directed representation in which a component may have a single simple cycle in its underlying graph, subject to the entrance and multiplicity conditions in the paper. This includes an undirected interior made of disjoint simple cycles with arbitrary terminal spokes. The argument for transferring probability uses a single starting vertex for the active label when other labels can reach its tail. A four-arc example explains the limitation.

[Proof](Feedback.md) · [PDF](Feedback.pdf) · [TeX](Feedback.tex) · [Exact calculation](feedback.py) · [Output](feedback.txt)

Run **python -B feedback.py** in this directory with Python 3.11 or later. The calculator uses rational probabilities and tests every cut.

## Five interior vertices

For the first two tails, the binomial comparison holds with at most five interior vertices and any number of parallel unit edges. More generally, each interior strongly connected component may be a tree in the underlying simple graph or have at most five vertices and no incoming arc from another interior component. The proof uses the number of vertices without a start. It does not decide higher thresholds.

[Proof](Five-vertices.md) · [Paper](Five-vertices.pdf) · [TeX](Five-vertices.tex) · [Cut calculation](vertices.py) · [Results](vertices.txt)

Run **python -B vertices.py** with Python 3.11 or later and assertions enabled. The examples include unequal retention probabilities, mixed orientations, parallel edges and a downstream tree.

## The first comparison with three interior hubs

Delete the terminals. If each component of the remaining graph has a vertex cover of size at most three, the first binomial and Poisson comparisons hold with arbitrary edge multiplicities and orientations. The two labels with several exit tails must be treated as soon as they arise. A path that uses a particular exit under a different label then meets both tails of the newly grown label. Exchanging paths at a common vertex works even when parallel arcs remain.

[Proof](Hubs.md) · [Paper](Hubs.pdf) · [TeX](Hubs.tex) · [Cut and path calculations](bundles.py) · [Output](bundles.txt) · [Terminal calculation](terminal.py) · [Output](terminal.txt)

Run **python -B bundles.py** and **python -B terminal.py** with Python 3.11 or later and assertions enabled. The first seven networks have up to 48 edges, with a separate path enumeration on the three smallest. The program also checks the branch criterion on all six-vertex graphs and compares cuts with paths for two networks of triangles. The theorem concerns the comparison at threshold two. It places no restriction on the multiplicities.

## Paths between branch vertices

A component may instead have no two vertex-disjoint paths each joining two distinct vertices of interior degree at least three. For example, arbitrarily many triangles can be attached to a common centre by one edge each. Interior degree refers to distinct neighbours after deleting the terminals. The [proof and exact tests](Hubs.md) cover mixtures of the two types of components and retain the original trial budget.

## Removing trees before the first tail comparison

Form the simple interior by deleting the two terminals, forgetting orientations and suppressing loops and repeated edges. Iteratively remove vertices of degree at most one. The comparison at threshold two holds if each component of the remaining 2-core has a vertex cover of size at most three, has no two vertex-disjoint paths each joining two branch vertices, or satisfies the size and terminal-capacity test in the [2-core theorem](Hubs.md#reducing-the-simple-interior-graph-to-its-2-core). The network may have arbitrary terminal edges at the removed vertices. In particular the comparison holds on every simple undirected network with at most eight vertices. Higher thresholds are a separate question.

[Proof](Hubs.pdf) · [TeX](Hubs.tex) · [Checks](core_trials.py) · [Output](core_trials.txt)

Run **python -B core_trials.py** from this directory with Python 3.11 or later and assertions enabled. The program checks finite examples of the capacity inequalities and enumerates 186,624 residual patterns on six vertices.

## Attached cycles

The first binomial and Poisson inequalities extend to cactus interiors and to successive cycle and tree attachments at single interior vertices. The conclusion concerns threshold two.

[Cactus reduction](Cycles.md) · [Interior trials](Hubs.md) · [Combined manuscript](article.tex)

## Strict log-concavity of flow tails in Bernoulli networks

The weak log-concavity theorem is due to Cao and Xiao. We give the equality cases for finite and countable Bernoulli networks and a finite quantitative estimate. A supply inequality permits simultaneous thinning of terminal links. With no additional fixed network we obtain all fitted comparisons through twelve physical edges and the first comparison through sixteen edges. The general fitted Poisson comparison remains unresolved here.

[Detailed proof](Strict-flow.md) · [PDF](Strict-flow.pdf) · [TeX](Strict-flow.tex)

For the same finite model the twelve-edge argument covers all fitted comparisons with at most twelve physical edges, with no extra fixed background. It includes an exact integer calculation for the remaining bipartite networks. Run the program with Python and NumPy. A separate path enumeration and direct convolution check all coefficients.

[Program](twelve.py) · [Output](twelve.txt)<br>
[Program](reconstruct.py) · [Output](reconstruct.txt)

The second proof of the twelve-edge comparison uses the Hessian at a hypothetical positive maximum. It replaces the large coefficient test for the four distinct interior arcs by two univariate identities. The original reconstruction remains available for comparison.

[Proof](Strict-flow.md) · [PDF](Strict-flow.pdf) · [Program](analytic.py) · [Output](analytic.txt)
