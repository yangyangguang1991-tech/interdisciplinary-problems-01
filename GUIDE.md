# Reading an entry

[Volume](README.md) · [Catalog](CATALOG.md) · [Papers](Papers.md) · [Derivations](Derivations.md) · [Reproduction](Reproduction.md)

The [entry catalog](CATALOG.md) groups the 466 entries by study. Each entry has a permanent identifier, a statement, an argument, references and instructions for its local checks. The companion study develops the common notation and relates the entry to other problems. An object describes the mathematical structure. A family groups questions about that structure.

## Reading each result

1. Find the identifier in the [statement index](Entry-index.csv) or the [contribution map](Contribution-map.csv). Read the hypotheses and the scope of the conclusion in the entry.
2. Open the [papers by entry](Papers.md) for the principal argument and any supplementary papers. The [derivation index](Derivations.md) links the calculations and data.
3. To compile a single paper and include it in an independent ZIP, run `python -B export.py 162 --pdf --out example` from the repository root. After extraction, run `python -B verify.py` in the entry folder. This checks the package and runs a finite example shared with its study. For other computations, use the commands and expected outputs specified in the entry.
4. Cite the author, linked entry title, identifier and version. Credit the original source of a problem or theorem separately.

## What a result covers

The [classification table](README.md#how-to-read-the-classifications) refers to each entry's principal claim. A proposed proof is offered for mathematical scrutiny. A conditional argument requires its stated premises. A partial result may establish a restricted case. For example, [entry 098](entries/PC-IDP-01-098/README.md) gives a necessary condition on the number of reflections. The counting argument leaves five as the only possibility in the stated range under its block hypotheses. It does not establish existence.

A computational study may cover an entire finite class or a specified set of inputs. Read the quantifiers in the entry before applying the result to a larger class.

## Attribution and sources

The [source list](PROVENANCE.json) identifies versions of the cited papers. A reference to a later version does not establish priority.

The historical references to [Mann](https://doi.org/10.1112/S0025579300005210) and [Wootters and Fields](https://doi.org/10.1016/0003-4916%2889%2990322-9) use the available publisher extract or abstract together with later sources. Neither original paper was compared in full. The entry bibliographies identify supporting sources. The collection makes no claim of exclusive priority.

## Offline use

Extract the complete repository first. Use Python 3.11 or later for the export commands below. Run them from the repository root. The first writes one independent ZIP. The second illustrates a selection of entries. Use a separate destination for each export.

~~~sh
python -B export.py 249 --out one
python -B export.py 6 9 162 199 232 297 466 --out selection
~~~

Use `python -B export.py all --out collection` to export all 466 entries. Every export contains a companion study PDF and source, all the study programs, local data, expected outputs, citation details and licenses. Keep the extracted directory structure. External links identify cited research and the publication location. Local checks use the supplied files.

To typeset an individual manuscript, run `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error article.tex` in the entry folder. Run twice to resolve references. The volume uses the same command with `IDP-01.tex` in the volume folder. TeX Live with Latin Modern, AMS packages, geometry, fancyhdr, needspace, xcolor, mathtools and hyperref is suitable. Some supplements also use microtype.

See [reproduction instructions](Reproduction.md) for computational dependencies and the distinction between a local example and an exhaustive test.

## Scope of selected statements

| Entry | Read together | Boundary of the conclusion |
| --- | --- | --- |
| [111](entries/PC-IDP-01-111/README.md) | [Path estimate](entries/PC-IDP-01-111/Midpoint.md) | The deletion correction assumes finite susceptibility. |
| [162](entries/PC-IDP-01-162/README.md) | [Unequal levels](entries/PC-IDP-01-162/Rows.md), [equal levels](entries/PC-IDP-01-162/Levels.md) and [permutations](entries/PC-IDP-01-162/Common-axis.md) | Under the stated nine-cell and step hypotheses, two nonparallel matchings cannot both preserve the same axis. This leaves other configurations open. |
| [249](entries/PC-IDP-01-249/README.md) | [Gluing](entries/PC-IDP-01-249/Three-site-unions.md) and [allocation](entries/PC-IDP-01-249/Marked.md) | The sharpness example concerns the first-order coefficient of the adjusted sum. |
| [261](entries/PC-IDP-01-261/README.md) | [Three covering vertices](entries/PC-IDP-01-261/Cover.md) and [four covering vertices](entries/PC-IDP-01-261/Marked.md) | Four covering vertices may miss one distinct query site. The finite core search is a separate result. |
| [383](entries/PC-IDP-01-383/README.md) | [Flag count](entries/PC-IDP-01-383/Flag.md) | The estimate uses the rank including both probes. The path count needs a graphic representation. |
| [466](entries/PC-IDP-01-466/README.md) | [Interior graph](entries/PC-IDP-01-466/Hubs.md) and [terminal trials](entries/PC-IDP-01-466/Terminal.md) | The 2-core criterion compares the first two tails and does not establish every threshold. |

## Selected results by entry

The following 37 entries illustrate the scope of the studies. Each heading links to an entry and gives its principal classification. The accompanying papers may address separate, narrower claims. The [complete catalog](CATALOG.md) covers all 466 entries.

### [058 · From odd counts to a leading coefficient](entries/PC-IDP-01-058/README.md)

**Proposed proof**

For odd $p\ge1$, $M=2^k+p$ and $(2^sp)^{12}(\log_2 k)^{16}\le k$, the count after $s\ge1$ lifts is asymptotic to $(s+1)2^{\binom{s}{2}}M^s C_p(k)$.

[Uniform](entries/PC-IDP-01-058/Uniform.md)

**Growth of the count at fixed odd shift.** [Argument](entries/PC-IDP-01-058/Growth.md) · [TeX](entries/PC-IDP-01-058/article.tex)

### [096 · A positive entropy gap outside characteristic three](entries/PC-IDP-01-096/README.md)

**Proposed proof**

**Entropy separation in prime-power dimensions by line and plane counts.** [Text](entries/PC-IDP-01-096/Discrete-gap.md) · [PDF](entries/PC-IDP-01-096/Discrete-gap.pdf) · [TeX](entries/PC-IDP-01-096/Discrete-gap.tex)

### [111 · An observation loss in the bubble bound](entries/PC-IDP-01-111/README.md)

**Proposed proof**

In the free translation-invariant zero-field ferromagnetic Ising model on $\mathbb Z^d$ with finite susceptibility, the integrated fourth cumulant satisfies $D_4^+\ge (3-\sqrt3)\chi^4/(4B_*)$ with $B_*=\sum_x(G_{0x}/(1+G_{0x}))^2$.

[Common-visits](entries/PC-IDP-01-111/Common-visits.md) · [Two-sites](entries/PC-IDP-01-111/Two-sites.md) · [Midpoint](entries/PC-IDP-01-111/Midpoint.md)

**Squared losses under single-site deletion in the Ising model.** [Argument](entries/PC-IDP-01-111/Midpoint.md) · [PDF](entries/PC-IDP-01-111/Midpoint.pdf) · [Calculation](entries/PC-IDP-01-111/deletion.py)

### [112 · Combining the three pairings](entries/PC-IDP-01-112/README.md)

**Proposed proof**

At two observations with correlation $0<g<1$ in a finite zero-field ferromagnetic Ising model, the optimal ratio of the summed visit products to the summed symmetrized products for four nonzero observation rows is $g^2(3+2t+3t^2)/((1+g)^2(3+2t^2+3t^4))$, where $t=(1-g)/(1+g)$.

[Common-visits](entries/PC-IDP-01-112/Common-visits.md) · [Two-sites](entries/PC-IDP-01-112/Two-sites.md)

### [113 · Growth of box susceptibility](entries/PC-IDP-01-113/README.md)

**Proposed proof**

At criticality the cubic box susceptibility satisfies $X_R\ge cR^{3/2+\xi}$ for a fixed $\xi>0$, implying the lower bound with power $4/3$.

[Interior](entries/PC-IDP-01-113/Interior.md) · [Observables](entries/PC-IDP-01-113/Observables.md)

**Critical box susceptibility from subcritical estimates.** [Text](entries/PC-IDP-01-113/Endpoints.md) · [PDF](entries/PC-IDP-01-113/Endpoints.pdf) · [TeX](entries/PC-IDP-01-113/Endpoints.tex)

### [114 · Four-point comparison at unequal separations](entries/PC-IDP-01-114/README.md)

**Proposed proof**

In the cubic free state $-U_4/2$ is comparable to the minimum of the three pairing products at criticality and near criticality at diameters bounded by a fixed multiple of the half-mass radius.

[Interior](entries/PC-IDP-01-114/Interior.md) · [Observables](entries/PC-IDP-01-114/Observables.md)

### [115 · Non-Gaussian subsequential limits](entries/PC-IDP-01-115/README.md)

**Proposed proof**

In the cubic model, normalized spin sums with nonnegative weights at most one and total weight at least a fixed fraction of the box volume have no Gaussian subsequential limit at criticality.

[Interior](entries/PC-IDP-01-115/Interior.md) · [Observables](entries/PC-IDP-01-115/Observables.md)

### [116 · A critical pointwise lower bound](entries/PC-IDP-01-116/README.md)

**Proposed proof**

At criticality the cubic two-point function satisfies $G(x)\ge c(1+\vert x\vert )^{-3/2+\xi}$ for some $\xi>0$.

[Interior](entries/PC-IDP-01-116/Interior.md) · [Observables](entries/PC-IDP-01-116/Observables.md)

**Pointwise Ising estimates by temperature interpolation.** [Text](entries/PC-IDP-01-116/Endpoints.md) · [PDF](entries/PC-IDP-01-116/Endpoints.pdf) · [TeX](entries/PC-IDP-01-116/Endpoints.tex)

### [117 · One arm and large clusters](entries/PC-IDP-01-117/README.md)

**Proposed proof**

In the critical free cubic FK-Ising model the one-arm probability to distance $R$ is at least $cR^{-3/4+\xi/2}$ for some $\xi>0$.

[Interior](entries/PC-IDP-01-117/Interior.md) · [Observables](entries/PC-IDP-01-117/Observables.md)

**Free FK-Ising clusters with order of mass set by box susceptibility.** [Text](entries/PC-IDP-01-117/Growth.md) · [PDF](entries/PC-IDP-01-117/Growth.pdf) · [TeX](entries/PC-IDP-01-117/Growth.tex)

### [118 · One cluster meeting four boxes](entries/PC-IDP-01-118/README.md)

**Proposed proof**

At criticality in the free cubic FK-Ising model a common cluster occupies at least $c\sqrt{R^3X_R}$ sites in each of four dense sets in a box of diameter $O(R)$ with probability bounded below.

[Interior](entries/PC-IDP-01-118/Interior.md) · [Observables](entries/PC-IDP-01-118/Observables.md)

### [119 · A subcritical extension](entries/PC-IDP-01-119/README.md)

**Proposed proof**

Near criticality in the cubic free model the relative box-mass powers $3/2+\xi$ from below and $2-\epsilon$ from above hold through every fixed multiple of the half-mass radius.

[Interior](entries/PC-IDP-01-119/Interior.md) · [Observables](entries/PC-IDP-01-119/Observables.md)

**Relative growth through fixed multiples of the half-susceptibility radius.** [Text](entries/PC-IDP-01-119/Growth.md) · [PDF](entries/PC-IDP-01-119/Growth.pdf) · [TeX](entries/PC-IDP-01-119/Growth.tex)

### [120 · Strictly subquadratic growth](entries/PC-IDP-01-120/README.md)

**Proposed proof**

For the cubic free Ising model $X_R/X_t\le C(R/t)^{2-\epsilon}$ for $R\ge t\ge1$ and $0\le\beta\le\beta_c$, with $\epsilon>0$.

[Interior](entries/PC-IDP-01-120/Interior.md)

### [121 · Consequences for critical powers](entries/PC-IDP-01-121/README.md)

**Proposed proof**

At criticality on the cubic lattice $G(x)\le C(1+\vert x\vert )^{-1-\epsilon}$ for some $\epsilon>0$.

[Interior](entries/PC-IDP-01-121/Interior.md) · [Observables](entries/PC-IDP-01-121/Observables.md)

### [122 · An interior four-point lower bound](entries/PC-IDP-01-122/README.md)

**Proposed proof**

For every fixed $K$, one has $-U_4/2\ge c_K(X_R/R^3)^2$ at diameter at most $KR$ in the cubic free model when $X_R\le\chi/2$.

[Interior](entries/PC-IDP-01-122/Interior.md) · [Observables](entries/PC-IDP-01-122/Observables.md)

### [123 · Free one-arm and neighboring two-arm events](entries/PC-IDP-01-123/README.md)

**Partial result**

For distinct marked sites the probability of reaching the respective shells in pairwise distinct clusters is bounded by the product of the free one-arm probabilities. The requirement of distinct clusters is essential to the argument.

[Interior](entries/PC-IDP-01-123/Interior.md) · [Powers](entries/PC-IDP-01-123/Powers.md)

### [124 · Wiring, energy mixing and external fields](entries/PC-IDP-01-124/README.md)

**Partial result**

An upper bound from a wired shell and a lower bound from a local field give two-sided estimates for the magnetic response at every scale. The strict powers also use the zero-field interior estimates and the arm bounds of Li, Mei and Xia.

[Interior](entries/PC-IDP-01-124/Interior.md) · [Powers](entries/PC-IDP-01-124/Powers.md)

### [125 · The Lee--Yang edge scale](entries/PC-IDP-01-125/README.md)

**Proposed proof**

Below criticality in the cubic free model the pressure radius has order $(\chi d^3)^{-1/2}$, where $d$ is the larger of one and the half-mass radius.

[Interior](entries/PC-IDP-01-125/Interior.md) · [Zeros](entries/PC-IDP-01-125/Zeros.md)

### [126 · A spectral zero-free interval in any real direction](entries/PC-IDP-01-126/README.md)

**Proposed proof**

A spectral-radius condition gives an entire complex polydisk free of zeros. It implies the real-direction bound by taking coordinatewise moduli.

[Interior](entries/PC-IDP-01-126/Interior.md) · [Zeros](entries/PC-IDP-01-126/Zeros.md)

### [127 · Comparing correlation lengths](entries/PC-IDP-01-127/README.md)

**Proposed proof**

For the isotropic nearest-neighbor zero-field Ising model on $\mathbb Z^d$, $d\ge2$, each fixed mass quantile radius is comparable to both the second-moment and axial exponential lengths as $\beta$ increases to $\beta_c$ from below.

[Lengths](entries/PC-IDP-01-127/Lengths.md)

**Quantiles and the second-moment and exponential correlation lengths.** [Text](entries/PC-IDP-01-127/Lengths.md) · [PDF](entries/PC-IDP-01-127/Lengths.pdf) · [TeX](entries/PC-IDP-01-127/Lengths.tex)

### [128 · Zeros in a finite box](entries/PC-IDP-01-128/README.md)

**Proposed proof**

For a free cubic box of radius $n$ and volume $V$, the number of positive imaginary zero ordinates up to $K/\sqrt{s^3X_s}$ has order $V/s^3$ for a sufficiently large fixed $K$.

[Interior](entries/PC-IDP-01-128/Interior.md) · [Zeros](entries/PC-IDP-01-128/Zeros.md)

### [129 · Higher even cumulants](entries/PC-IDP-01-129/README.md)

**Proposed proof**

In a free cubic box the signed cumulant $(-1)^{j-1}\kappa_{2j}$ of the spin sum has order $V X_s^j s^{3j-3}$ for each fixed $j\ge1$.

[Interior](entries/PC-IDP-01-129/Interior.md) · [Zeros](entries/PC-IDP-01-129/Zeros.md)

### [131 · Wired one-arm powers](entries/PC-IDP-01-131/README.md)

**Partial result**

The lower and upper logarithmic powers of the wired one-arm probability constrain both limiting magnetic powers. No assumption that either power converges is needed.

[Interior](entries/PC-IDP-01-131/Interior.md) · [Powers](entries/PC-IDP-01-131/Powers.md)

### [132 · Magnetization in positive field](entries/PC-IDP-01-132/README.md)

**Partial result**

If the positive-field logarithmic power exists, it is determined by the lower two-point exponent. The proof combines finite-volume comparisons with the wired estimates of Li, Mei and Xia.

[Interior](entries/PC-IDP-01-132/Interior.md) · [Powers](entries/PC-IDP-01-132/Powers.md)

### [150 · Arbitrary prime-power arities](entries/PC-IDP-01-150/README.md)

**Conditional argument**

**A criterion for approximation at prime-power arities under the stated lattice inputs.** [Argument](entries/PC-IDP-01-150/Prime-power.md) · [TeX](entries/PC-IDP-01-150/article.tex)

### [157 · A two-term window at four times a prime square](entries/PC-IDP-01-157/README.md)

**Proposed proof**

A tile of mass $4p^2$ has equal row centroids and both horizontal divisibilities, yet no binary translation in any direction. The recurrence decides any specified mask.

[Window](entries/PC-IDP-01-157/Window.md)

### [162 · Decision tests for families of crossing matchings](entries/PC-IDP-01-162/README.md)

**Open question**

Incidence pruning forces a finite list of slope ratios in the surviving cases. A quotient of the two-color pencil controls exceptional curves. The ordered complementary-axis family is excluded for all $2^{18}$ matching choices. For complementary directions with every edge changing cells, the only arrays before binary restrictions have $\rho=\sigma=3$ in the two reciprocal conventions of the classification and are translates and common dilates of one template. A constant binary valuation of the short gaps in either matching, or the binary conditions on pairs and triples alone, rules out this template. The row arguments treat two matchings along a common axis. A separate finite obstruction excludes a row matching together with a difference-diagonal matching when every edge changes cells and the stated binary conditions hold. Matchings that include edges within cells remain outside these tests.

[Incidence](entries/PC-IDP-01-162/Incidence.md) · [Profiles](entries/PC-IDP-01-162/Profiles.md) · [Full crossings](entries/PC-IDP-01-162/Full-crossings.md) · [Rigidity](entries/PC-IDP-01-162/Rigidity.md) · [Row matchings](entries/PC-IDP-01-162/Along-rows.md) · [Shared edges](entries/PC-IDP-01-162/Shared-edges.md) · [Diagonal](entries/PC-IDP-01-162/Diagonal.md)

**Exclusion of two nonparallel matchings that preserve a common axis under the stated nine-cell hypotheses.** [Argument](entries/PC-IDP-01-162/Common-axis.md) · [PDF](entries/PC-IDP-01-162/Common-axis.pdf) · [Calculation](entries/PC-IDP-01-162/mixed_rows.py)

### [187 · A forest limit of cluster coefficient bounds](entries/PC-IDP-01-187/README.md)

**Conditional argument**

For the two placements in Theorem 2 of the partial 2-tree argument, substitute the scaled activities before taking the forest limit. The lower and upper margins survive coefficientwise after division by the common power of the cluster weight. This does not establish the stronger edge bound.

[Partial 2-trees](entries/PC-IDP-01-187/Width-two.md)

### [199 · Connectivity on unrestricted graphs](entries/PC-IDP-01-199/README.md)

**Open question**

Both lower margins hold coefficientwise for partial 2-trees with a queried completion edge or with the queries on separate sides of a completion edge. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument.

[Partial 2-trees](entries/PC-IDP-01-199/Width-two.md) · [Arms](entries/PC-IDP-01-199/Arms.md) · [Crossing](entries/PC-IDP-01-199/Crossing.md) · [Ear](entries/PC-IDP-01-199/Ear.md)

### [218 · One arbitrary side in each module](entries/PC-IDP-01-218/README.md)

**Conditional argument**

Theorem 1 of the partial 2-tree argument supplies the seven signs on any restricted side of treewidth at most two. The opposite side in the numerical comparison can still have arbitrary treewidth.

[Partial 2-trees](entries/PC-IDP-01-218/Width-two.md)

**Four marginal tests with an arbitrary fixed network on one side.** [Text](entries/PC-IDP-01-218/Marginal.md)

### [228 · From wiring to numerical comparisons](entries/PC-IDP-01-228/README.md)

**Conditional argument**

Target merging and the adjacent-probe inequality give numerical bounds. For a partial 2-tree the additional argument proves the seven stronger coefficient inequalities directly for arbitrary terminal placements.

[Partial 2-trees](entries/PC-IDP-01-228/Width-two.md)

### [232 · The unrestricted upper bound remains open](entries/PC-IDP-01-232/README.md)

**Open question**

Both upper margins hold coefficientwise for a queried completion edge and for a cut along a completion edge separating the two queries in a partial 2-tree. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument.

[Partial 2-trees](entries/PC-IDP-01-232/Width-two.md) · [Arms](entries/PC-IDP-01-232/Arms.md) · [Crossing](entries/PC-IDP-01-232/Crossing.md) · [Ear](entries/PC-IDP-01-232/Ear.md)

### [249 · The coefficient-four question](entries/PC-IDP-01-249/README.md)

**Open question**

The stronger constant $4-q$ holds for every placement of the three terminals on partial 2-trees, with two-terminal substitutions allowed. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument.

[Partial 2-trees](entries/PC-IDP-01-249/Width-two.md) · [Arms](entries/PC-IDP-01-249/Arms.md) · [Crossing](entries/PC-IDP-01-249/Crossing.md) · [Ear](entries/PC-IDP-01-249/Ear.md)

**Three-site allocations with constant $4-q$ under cover hypotheses.** [Argument](entries/PC-IDP-01-249/Marked.md) · [PDF](entries/PC-IDP-01-249/Marked.pdf) · [Calculation](entries/PC-IDP-01-249/linear.py)

**Resistance and two-root composition in the random-cluster model.** [Text](entries/PC-IDP-01-249/Components.md) · [PDF](entries/PC-IDP-01-249/Components.pdf) · [TeX](entries/PC-IDP-01-249/Components.tex)

### [261 · Connectivity margins for graphs of cycle rank at most six or with at most sixteen edges](entries/PC-IDP-01-261/README.md)

**Computational study**

**Four covering vertices and at most one exterior query site.** [Argument](entries/PC-IDP-01-261/Marked.md) · [PDF](entries/PC-IDP-01-261/Marked.pdf) · [Calculation](entries/PC-IDP-01-261/exterior.py)

### [263 · A common endpoint](entries/PC-IDP-01-263/README.md)

**Conditional argument**

When two queries share one endpoint, the three-terminal coefficient inequalities of Theorem 1 are available on any partial 2-tree. The numerical argument in the entry applies to a wider class.

[Partial 2-trees](entries/PC-IDP-01-263/Width-two.md)

**Tree weights and strictness for the three-terminal comparison.** [Text](entries/PC-IDP-01-263/Tree-bounds.md) · [PDF](entries/PC-IDP-01-263/Tree-bounds.pdf) · [TeX](entries/PC-IDP-01-263/Tree-bounds.tex)

### [297 · The gap beyond the boundary theorem](entries/PC-IDP-01-297/README.md)

**Open question**

The four margins hold for the two arrangements in Theorem 2 and for the split queries in the four-arm constructions. Longer chains of central triangles are outside the proof.

[Partial 2-trees](entries/PC-IDP-01-297/Width-two.md) · [Arms](entries/PC-IDP-01-297/Arms.md) · [Crossing](entries/PC-IDP-01-297/Crossing.md) · [Ear](entries/PC-IDP-01-297/Ear.md)

### [383 · A rank-dependent interval below one](entries/PC-IDP-01-383/README.md)

**Proposed proof**

**Flag counts and a larger interval for the determinant comparison.** [Argument](entries/PC-IDP-01-383/Flag.md) · [TeX](entries/PC-IDP-01-383/article.tex) · [Calculation](entries/PC-IDP-01-383/flags_bound.py)

### [466 · All terminal positions on complete bipartite graphs with three hubs](entries/PC-IDP-01-466/README.md)

**Open question**

All fitted binomial and Poisson comparisons hold for a simple middle layer with at most one cycle, which if present must have length four. Parallel terminal bundles may have arbitrary sizes. The highest-tail comparison extends to larger layers with balanced supply degrees.

[Layer](entries/PC-IDP-01-466/Layer.md)

**The first binomial flow comparison after pruning trees from the interior graph.** [Argument](entries/PC-IDP-01-466/Hubs.md) · [PDF](entries/PC-IDP-01-466/Hubs.pdf) · [Calculation](entries/PC-IDP-01-466/core_trials.py)

**Fitted Poisson comparisons through twelve edges and a second proof for the four interior arcs.** [Text](entries/PC-IDP-01-466/Strict-flow.md) · [PDF](entries/PC-IDP-01-466/Strict-flow.pdf) · [TeX](entries/PC-IDP-01-466/Strict-flow.tex)
