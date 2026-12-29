# Interdisciplinary Problems, Volume I

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / First edition / v1.0.0

This volume collects 466 entries in discrete mathematics, probability and mathematical physics. The eighteen studies develop common notation, proofs, counterexamples, computational evidence and questions that remain open.

[Entry catalog](CATALOG.md) / [Proofs by entry](Papers.md) / [Machine-readable catalog](catalog.json) / [Reading guide](GUIDE.md) / [Derivations and calculations](Derivations.md) / [Volume PDF](volume/IDP-01.pdf) / [TeX](volume/IDP-01.tex) / [Reproduction](Reproduction.md) / [Parent collection](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science)

## Downloads

[Complete volume (ZIP)](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/releases/download/v1.0.0/IDP-01-Complete.zip) / [Complete volume (tar.xz)](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/releases/download/v1.0.0/IDP-01-Complete.tar.xz) / [466 independent ZIP packages with individual papers (tar.xz)](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/releases/download/v1.0.0/IDP-01-Independent.tar.xz) / [Release checksums](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/releases/download/v1.0.0/SHA256SUMS)

The complete archives contain the repository tree. The independent archive unpacks into one ZIP per entry. Each ZIP includes the individual paper and its local supporting material.

## Scope of the first edition

This is an AI-assisted research collection. A proposed proof is an argument offered for mathematical scrutiny. Its inclusion does not certify the argument or establish priority. The label on an entry describes its principal claim. A lemma, computation or counterexample in that entry may have a narrower scope. Read the hypotheses and the statement together.

| Principal record | Entries | What the label covers |
| --- | ---: | --- |
| Proposed proof | 306 | A proof offered for the stated conclusion |
| Conditional argument | 13 | An implication with explicit premises |
| Partial result | 25 | A restricted case or a step toward a wider conclusion |
| Open question | 6 | The principal question remains unresolved here |
| Computational study | 61 | Calculations on the specified inputs or ranges |
| Counterexample or obstruction | 31 | A particular assertion or inference that fails |
| Construction check | 11 | Verification of a specified construction |
| Attribution note | 13 | Provenance of an argument or result |

The historical references to [Mann](https://doi.org/10.1112/S0025579300005210) and [Wootters and Fields](https://doi.org/10.1016/0003-4916%2889%2990322-9) use the available publisher extract or abstract together with later sources. Neither original paper was compared in full. The entry bibliographies identify supporting sources. The collection makes no claim of exclusive priority.

## How to use the collection

Start with the [statement index](Entry-index.csv) or the [papers in numerical order](Papers.md). The evidence column describes the main claim. A conditional statement retains its hypotheses. A result for a graph class, an exact finite search and an unrestricted conjecture have different scopes even when they occur in the same entry.

To obtain one independent package with its source, companion study, local programs and data, run **python -B export.py 261 --out selection** from the repository root. Add **--pdf** to compile the individual paper as well. The [guide](GUIDE.md) describes dependencies, citations and offline use.

## Detailed results by entry

| Entry | Conclusion | Proofs |
| --- | --- | --- |
| [058](entries/PC-IDP-01-058/README.md) | For odd $p\ge1$, $M=2^k+p$ and $(2^sp)^{12}(\log_2 k)^{16}\le k$, the count after $s\ge1$ lifts is asymptotic to $(s+1)2^{\binom{s}{2}}M^s C_p(k)$. | [Uniform](entries/PC-IDP-01-058/Uniform.md) |
| [111](entries/PC-IDP-01-111/README.md) | In the free translation-invariant zero-field ferromagnetic Ising model on $\mathbb Z^d$ with finite susceptibility, the integrated fourth cumulant satisfies $D_4^+\ge (3-\sqrt3)\chi^4/(4B_*)$ with $B_*=\sum_x(G_{0x}/(1+G_{0x}))^2$. | [Common-visits](entries/PC-IDP-01-111/Common-visits.md) / [Two-sites](entries/PC-IDP-01-111/Two-sites.md) / [Midpoint](entries/PC-IDP-01-111/Midpoint.md) |
| [112](entries/PC-IDP-01-112/README.md) | At two observations with correlation $0<g<1$ in a finite zero-field ferromagnetic Ising model, the optimal ratio of the summed visit products to the summed symmetrized products for four nonzero observation rows is $g^2(3+2t+3t^2)/((1+g)^2(3+2t^2+3t^4))$, where $t=(1-g)/(1+g)$. | [Common-visits](entries/PC-IDP-01-112/Common-visits.md) / [Two-sites](entries/PC-IDP-01-112/Two-sites.md) |
| [113](entries/PC-IDP-01-113/README.md) | At criticality the cubic box susceptibility satisfies $X_R\ge cR^{3/2+\xi}$ for a fixed $\xi>0$, implying the lower bound with power $4/3$. | [Interior](entries/PC-IDP-01-113/Interior.md) / [Observables](entries/PC-IDP-01-113/Observables.md) |
| [114](entries/PC-IDP-01-114/README.md) | In the cubic free state $-U_4/2$ is comparable to the minimum of the three pairing products at criticality and near criticality at diameters bounded by a fixed multiple of the half-mass radius. | [Interior](entries/PC-IDP-01-114/Interior.md) / [Observables](entries/PC-IDP-01-114/Observables.md) |
| [115](entries/PC-IDP-01-115/README.md) | In the cubic model, normalized spin sums with nonnegative weights at most one and total weight at least a fixed fraction of the box volume have no Gaussian subsequential limit at criticality. | [Interior](entries/PC-IDP-01-115/Interior.md) / [Observables](entries/PC-IDP-01-115/Observables.md) |
| [116](entries/PC-IDP-01-116/README.md) | At criticality the cubic two-point function satisfies $G(x)\ge c(1+\vert x\vert )^{-3/2+\xi}$ for some $\xi>0$. | [Interior](entries/PC-IDP-01-116/Interior.md) / [Observables](entries/PC-IDP-01-116/Observables.md) |
| [117](entries/PC-IDP-01-117/README.md) | In the critical free cubic FK-Ising model the one-arm probability to distance $R$ is at least $cR^{-3/4+\xi/2}$ for some $\xi>0$. | [Interior](entries/PC-IDP-01-117/Interior.md) / [Observables](entries/PC-IDP-01-117/Observables.md) |
| [118](entries/PC-IDP-01-118/README.md) | At criticality in the free cubic FK-Ising model a common cluster occupies at least $c\sqrt{R^3X_R}$ sites in each of four dense sets in a box of diameter $O(R)$ with probability bounded below. | [Interior](entries/PC-IDP-01-118/Interior.md) / [Observables](entries/PC-IDP-01-118/Observables.md) |
| [119](entries/PC-IDP-01-119/README.md) | Near criticality in the cubic free model the relative box-mass powers $3/2+\xi$ from below and $2-\epsilon$ from above hold through every fixed multiple of the half-mass radius. | [Interior](entries/PC-IDP-01-119/Interior.md) / [Observables](entries/PC-IDP-01-119/Observables.md) |
| [120](entries/PC-IDP-01-120/README.md) | For the cubic free Ising model $X_R/X_t\le C(R/t)^{2-\epsilon}$ for $R\ge t\ge1$ and $0\le\beta\le\beta_c$, with $\epsilon>0$. | [Interior](entries/PC-IDP-01-120/Interior.md) |
| [121](entries/PC-IDP-01-121/README.md) | At criticality on the cubic lattice $G(x)\le C(1+\vert x\vert )^{-1-\epsilon}$ for some $\epsilon>0$. | [Interior](entries/PC-IDP-01-121/Interior.md) / [Observables](entries/PC-IDP-01-121/Observables.md) |
| [122](entries/PC-IDP-01-122/README.md) | For every fixed $K$, one has $-U_4/2\ge c_K(X_R/R^3)^2$ at diameter at most $KR$ in the cubic free model when $X_R\le\chi/2$. | [Interior](entries/PC-IDP-01-122/Interior.md) / [Observables](entries/PC-IDP-01-122/Observables.md) |
| [123](entries/PC-IDP-01-123/README.md) | For distinct marked sites the probability of reaching the respective shells in pairwise distinct clusters is bounded by the product of the free one-arm probabilities. The requirement of distinct clusters is essential to the argument. | [Interior](entries/PC-IDP-01-123/Interior.md) / [Powers](entries/PC-IDP-01-123/Powers.md) |
| [124](entries/PC-IDP-01-124/README.md) | An upper bound from a wired shell and a lower bound from a local field give two-sided estimates for the magnetic response at every scale. The strict powers also use the zero-field interior estimates and the arm bounds of Li, Mei and Xia. | [Interior](entries/PC-IDP-01-124/Interior.md) / [Powers](entries/PC-IDP-01-124/Powers.md) |
| [125](entries/PC-IDP-01-125/README.md) | Below criticality in the cubic free model the pressure radius has order $(\chi d^3)^{-1/2}$, where $d$ is the larger of one and the half-mass radius. | [Interior](entries/PC-IDP-01-125/Interior.md) / [Zeros](entries/PC-IDP-01-125/Zeros.md) |
| [126](entries/PC-IDP-01-126/README.md) | A spectral-radius condition gives an entire complex polydisk free of zeros. It implies the real-direction bound by taking coordinatewise moduli. | [Interior](entries/PC-IDP-01-126/Interior.md) / [Zeros](entries/PC-IDP-01-126/Zeros.md) |
| [127](entries/PC-IDP-01-127/README.md) | For the isotropic nearest-neighbor zero-field Ising model on $\mathbb Z^d$, $d\ge2$, each fixed mass quantile radius is comparable to both the second-moment and axial exponential lengths as $\beta$ increases to $\beta_c$ from below. | [Lengths](entries/PC-IDP-01-127/Lengths.md) |
| [128](entries/PC-IDP-01-128/README.md) | For a free cubic box of radius $n$ and volume $V$, the number of positive imaginary zero ordinates up to $K/\sqrt{s^3X_s}$ has order $V/s^3$ for a sufficiently large fixed $K$. | [Interior](entries/PC-IDP-01-128/Interior.md) / [Zeros](entries/PC-IDP-01-128/Zeros.md) |
| [129](entries/PC-IDP-01-129/README.md) | In a free cubic box the signed cumulant $(-1)^{j-1}\kappa_{2j}$ of the spin sum has order $V X_s^j s^{3j-3}$ for each fixed $j\ge1$. | [Interior](entries/PC-IDP-01-129/Interior.md) / [Zeros](entries/PC-IDP-01-129/Zeros.md) |
| [131](entries/PC-IDP-01-131/README.md) | The lower and upper logarithmic powers of the wired one-arm probability constrain both limiting magnetic powers. No assumption that either power converges is needed. | [Interior](entries/PC-IDP-01-131/Interior.md) / [Powers](entries/PC-IDP-01-131/Powers.md) |
| [132](entries/PC-IDP-01-132/README.md) | If the positive-field logarithmic power exists, it is determined by the lower two-point exponent. The proof combines finite-volume comparisons with the wired estimates of Li, Mei and Xia. | [Interior](entries/PC-IDP-01-132/Interior.md) / [Powers](entries/PC-IDP-01-132/Powers.md) |
| [157](entries/PC-IDP-01-157/README.md) | A tile of mass $4p^2$ has equal row centroids and both horizontal divisibilities, yet no binary translation in any direction. The recurrence decides any specified mask. | [Window](entries/PC-IDP-01-157/Window.md) |
| [162](entries/PC-IDP-01-162/README.md) | Incidence pruning forces a finite list of slope ratios in the surviving cases. A quotient of the two-color pencil controls exceptional curves. The ordered complementary-axis family is excluded for all $2^{18}$ matching choices. For complementary directions with every edge changing cells, the only arrays before binary restrictions have $\rho=\sigma=3$ in the two reciprocal conventions of the classification and are translates and common dilates of one template. A constant binary valuation of the short gaps in either matching, or the binary conditions on pairs and triples alone, rules out this template. The row arguments treat two matchings along a common axis. A separate finite obstruction excludes a row matching together with a difference-diagonal matching when every edge changes cells and the stated binary conditions hold. Matchings that include edges within cells remain outside these tests. | [Incidence](entries/PC-IDP-01-162/Incidence.md) / [Profiles](entries/PC-IDP-01-162/Profiles.md) / [Full-crossings](entries/PC-IDP-01-162/Full-crossings.md) / [Rigidity](entries/PC-IDP-01-162/Rigidity.md) / [Along-rows](entries/PC-IDP-01-162/Along-rows.md) / [Shared-edges](entries/PC-IDP-01-162/Shared-edges.md) / [Diagonal](entries/PC-IDP-01-162/Diagonal.md) |
| [187](entries/PC-IDP-01-187/README.md) | For the two placements in Theorem 2 of the partial 2-tree argument, substitute the scaled activities before taking the forest limit. The lower and upper margins survive coefficientwise after division by the common power of the cluster weight. This does not establish the stronger edge bound. | [Width-two](entries/PC-IDP-01-187/Width-two.md) |
| [199](entries/PC-IDP-01-199/README.md) | Both lower margins hold coefficientwise for partial 2-trees with a queried completion edge or with the queries on separate sides of a completion edge. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument. | [Width-two](entries/PC-IDP-01-199/Width-two.md) / [Arms](entries/PC-IDP-01-199/Arms.md) / [Crossing](entries/PC-IDP-01-199/Crossing.md) / [Ear](entries/PC-IDP-01-199/Ear.md) |
| [218](entries/PC-IDP-01-218/README.md) | Theorem 1 of the partial 2-tree argument supplies the seven signs on any restricted side of treewidth at most two. The opposite side in the numerical comparison can still have arbitrary treewidth. | [Width-two](entries/PC-IDP-01-218/Width-two.md) |
| [228](entries/PC-IDP-01-228/README.md) | Target merging and the adjacent-probe inequality give numerical bounds. For a partial 2-tree the additional argument proves the seven stronger coefficient inequalities directly for arbitrary terminal placements. | [Width-two](entries/PC-IDP-01-228/Width-two.md) |
| [232](entries/PC-IDP-01-232/README.md) | Both upper margins hold coefficientwise for a queried completion edge and for a cut along a completion edge separating the two queries in a partial 2-tree. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument. | [Width-two](entries/PC-IDP-01-232/Width-two.md) / [Arms](entries/PC-IDP-01-232/Arms.md) / [Crossing](entries/PC-IDP-01-232/Crossing.md) / [Ear](entries/PC-IDP-01-232/Ear.md) |
| [249](entries/PC-IDP-01-249/README.md) | The stronger constant $4-q$ holds for every placement of the three terminals on partial 2-trees, with two-terminal substitutions allowed. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument. | [Width-two](entries/PC-IDP-01-249/Width-two.md) / [Arms](entries/PC-IDP-01-249/Arms.md) / [Crossing](entries/PC-IDP-01-249/Crossing.md) / [Ear](entries/PC-IDP-01-249/Ear.md) |
| [263](entries/PC-IDP-01-263/README.md) | When two queries share one endpoint, the three-terminal coefficient inequalities of Theorem 1 are available on any partial 2-tree. The numerical argument in the entry applies to a wider class. | [Width-two](entries/PC-IDP-01-263/Width-two.md) |
| [297](entries/PC-IDP-01-297/README.md) | The four margins hold for the two arrangements in Theorem 2 and for the split queries in the four-arm constructions. Longer chains of central triangles are outside the proof. | [Width-two](entries/PC-IDP-01-297/Width-two.md) / [Arms](entries/PC-IDP-01-297/Arms.md) / [Crossing](entries/PC-IDP-01-297/Crossing.md) / [Ear](entries/PC-IDP-01-297/Ear.md) |
| [466](entries/PC-IDP-01-466/README.md) | All fitted binomial and Poisson comparisons hold for a simple middle layer with at most one cycle, which if present must have length four. Parallel terminal bundles may have arbitrary sizes. The highest-tail comparison extends to larger layers with balanced supply degrees. | [Layer](entries/PC-IDP-01-466/Layer.md) |

## Selected results by entry

| Entry | Result | Companion materials |
| --- | --- | --- |
| [058](entries/PC-IDP-01-058/README.md) | Growth of the count at fixed odd shift | [Proof](entries/PC-IDP-01-058/Growth.md) / [TeX](entries/PC-IDP-01-058/article.tex) |
| [111](entries/PC-IDP-01-111/README.md) | Squared losses under single-site deletion in the Ising model | [Proof](entries/PC-IDP-01-111/Midpoint.md) / [PDF](entries/PC-IDP-01-111/Midpoint.pdf) / [Calculation](entries/PC-IDP-01-111/deletion.py) |
| [150](entries/PC-IDP-01-150/README.md) | A criterion for approximation at prime-power arities under the stated lattice inputs | [Proof](entries/PC-IDP-01-150/Prime-power.md) / [TeX](entries/PC-IDP-01-150/article.tex) |
| [162](entries/PC-IDP-01-162/README.md) | Excluding a common preserved axis in the nine-cell matching problem | [Proof](entries/PC-IDP-01-162/Common-axis.md) / [PDF](entries/PC-IDP-01-162/Common-axis.pdf) / [Calculation](entries/PC-IDP-01-162/mixed_rows.py) |
| [249](entries/PC-IDP-01-249/README.md) | Three-site allocations with constant $4-q$ under cover hypotheses | [Proof](entries/PC-IDP-01-249/Marked.md) / [PDF](entries/PC-IDP-01-249/Marked.pdf) / [Calculation](entries/PC-IDP-01-249/linear.py) |
| [261](entries/PC-IDP-01-261/README.md) | Four covering vertices and at most one exterior query site | [Proof](entries/PC-IDP-01-261/Marked.md) / [PDF](entries/PC-IDP-01-261/Marked.pdf) / [Calculation](entries/PC-IDP-01-261/exterior.py) |
| [383](entries/PC-IDP-01-383/README.md) | Flag counts and a larger interval for the determinant comparison | [Proof](entries/PC-IDP-01-383/Flag.md) / [TeX](entries/PC-IDP-01-383/article.tex) / [Calculation](entries/PC-IDP-01-383/flags_bound.py) |
| [466](entries/PC-IDP-01-466/README.md) | The first binomial flow comparison after pruning trees from the interior graph | [Proof](entries/PC-IDP-01-466/Hubs.md) / [PDF](entries/PC-IDP-01-466/Hubs.pdf) / [Calculation](entries/PC-IDP-01-466/core_trials.py) |

## Further proofs by entry

| Entry | Result and scope | Files |
| --- | --- | --- |
| [096](entries/PC-IDP-01-096/README.md) | Entropy separation in prime-power dimensions by line and plane counts | [Text](entries/PC-IDP-01-096/Discrete-gap.md) / [PDF](entries/PC-IDP-01-096/Discrete-gap.pdf) / [TeX](entries/PC-IDP-01-096/Discrete-gap.tex) |
| [113](entries/PC-IDP-01-113/README.md) | Critical box susceptibility from subcritical estimates | [Text](entries/PC-IDP-01-113/Endpoints.md) / [PDF](entries/PC-IDP-01-113/Endpoints.pdf) / [TeX](entries/PC-IDP-01-113/Endpoints.tex) |
| [116](entries/PC-IDP-01-116/README.md) | Pointwise Ising estimates by temperature interpolation | [Text](entries/PC-IDP-01-116/Endpoints.md) / [PDF](entries/PC-IDP-01-116/Endpoints.pdf) / [TeX](entries/PC-IDP-01-116/Endpoints.tex) |
| [117](entries/PC-IDP-01-117/README.md) | Free FK-Ising clusters with order of mass set by box susceptibility | [Text](entries/PC-IDP-01-117/Growth.md) / [PDF](entries/PC-IDP-01-117/Growth.pdf) / [TeX](entries/PC-IDP-01-117/Growth.tex) |
| [119](entries/PC-IDP-01-119/README.md) | Relative growth through fixed multiples of the half-susceptibility radius | [Text](entries/PC-IDP-01-119/Growth.md) / [PDF](entries/PC-IDP-01-119/Growth.pdf) / [TeX](entries/PC-IDP-01-119/Growth.tex) |
| [127](entries/PC-IDP-01-127/README.md) | Quantiles and the second-moment and exponential correlation lengths | [Text](entries/PC-IDP-01-127/Lengths.md) / [PDF](entries/PC-IDP-01-127/Lengths.pdf) / [TeX](entries/PC-IDP-01-127/Lengths.tex) |
| [218](entries/PC-IDP-01-218/README.md) | Four marginal tests with an arbitrary fixed network on one side | [Text](entries/PC-IDP-01-218/Marginal.md) |
| [249](entries/PC-IDP-01-249/README.md) | Resistance and two-root composition in the random-cluster model | [Text](entries/PC-IDP-01-249/Components.md) / [PDF](entries/PC-IDP-01-249/Components.pdf) / [TeX](entries/PC-IDP-01-249/Components.tex) |
| [263](entries/PC-IDP-01-263/README.md) | Tree weights and strictness for the three-terminal comparison | [Text](entries/PC-IDP-01-263/Tree-bounds.md) / [PDF](entries/PC-IDP-01-263/Tree-bounds.pdf) / [TeX](entries/PC-IDP-01-263/Tree-bounds.tex) |
| [466](entries/PC-IDP-01-466/README.md) | Fitted Poisson comparisons through twelve edges and a second proof for the four interior arcs | [Text](entries/PC-IDP-01-466/Strict-flow.md) / [PDF](entries/PC-IDP-01-466/Strict-flow.pdf) / [TeX](entries/PC-IDP-01-466/Strict-flow.tex) |

## Studies

| Entries | Study | Papers | Computation |
| --- | --- | --- | --- |
| [001 to 023](CATALOG.md#study-1) | [Stable integer subset sums](articles/PC-IDP-01-A001/README.md) | [PDF](articles/PC-IDP-01-A001/article.pdf) / [TeX](articles/PC-IDP-01-A001/article.tex) | [Programs](articles/PC-IDP-01-A001/code/README.md) |
| [024 to 071](CATALOG.md#study-2) | [Modular subset sums and omitted residues](articles/PC-IDP-01-A002/README.md) | [PDF](articles/PC-IDP-01-A002/article.pdf) / [TeX](articles/PC-IDP-01-A002/article.tex) | [Programs](articles/PC-IDP-01-A002/code/README.md) |
| [072 to 080](CATALOG.md#study-3) | [Digital differences, convolution and sum dominance](articles/PC-IDP-01-A003/README.md) | [PDF](articles/PC-IDP-01-A003/article.pdf) / [TeX](articles/PC-IDP-01-A003/article.tex) | [Programs](articles/PC-IDP-01-A003/code/README.md) |
| [081 to 100](CATALOG.md#study-4) | [Entropy and support in finite-field measurements](articles/PC-IDP-01-A004/README.md) | [PDF](articles/PC-IDP-01-A004/article.pdf) / [TeX](articles/PC-IDP-01-A004/article.tex) | [Programs](articles/PC-IDP-01-A004/code/README.md) |
| [101 to 104](CATALOG.md#study-5) | [Graphs, fitting matrices and rectangle-free arrays](articles/PC-IDP-01-A005/README.md) | [PDF](articles/PC-IDP-01-A005/article.pdf) / [TeX](articles/PC-IDP-01-A005/article.tex) | [Programs](articles/PC-IDP-01-A005/code/README.md) |
| [105 to 110](CATALOG.md#study-6) | [Frequency certificates for union-closed families](articles/PC-IDP-01-A006/README.md) | [PDF](articles/PC-IDP-01-A006/article.pdf) / [TeX](articles/PC-IDP-01-A006/article.tex) | [Programs](articles/PC-IDP-01-A006/code/README.md) |
| [111 to 134](CATALOG.md#study-7) | [Correlations and zeros in the Ising model](articles/PC-IDP-01-A007/README.md) | [PDF](articles/PC-IDP-01-A007/article.pdf) / [TeX](articles/PC-IDP-01-A007/article.tex) | [Programs](articles/PC-IDP-01-A007/code/README.md) |
| [135 to 162](CATALOG.md#study-8) | [Weighted sums, masks and translational tilings](articles/PC-IDP-01-A008/README.md) | [PDF](articles/PC-IDP-01-A008/article.pdf) / [TeX](articles/PC-IDP-01-A008/article.tex) | [Programs](articles/PC-IDP-01-A008/code/README.md) |
| [163 to 166](CATALOG.md#study-9) | [Quantitative separation of Feynman periods](articles/PC-IDP-01-A009/README.md) | [PDF](articles/PC-IDP-01-A009/article.pdf) / [TeX](articles/PC-IDP-01-A009/article.tex) | [Programs](articles/PC-IDP-01-A009/code/README.md) |
| [167 to 169](CATALOG.md#study-10) | [Symmetric Tsallis information at high noise](articles/PC-IDP-01-A010/README.md) | [PDF](articles/PC-IDP-01-A010/article.pdf) / [TeX](articles/PC-IDP-01-A010/article.tex) | [Programs](articles/PC-IDP-01-A010/code/README.md) |
| [170 to 189](CATALOG.md#study-11) | [Terminal partitions of random forests](articles/PC-IDP-01-A011/README.md) | [PDF](articles/PC-IDP-01-A011/article.pdf) / [TeX](articles/PC-IDP-01-A011/article.tex) | [Programs](articles/PC-IDP-01-A011/code/README.md) |
| [190 to 297](CATALOG.md#study-12) | [Connectivity in the random-cluster model](articles/PC-IDP-01-A012/README.md) | [PDF](articles/PC-IDP-01-A012/article.pdf) / [TeX](articles/PC-IDP-01-A012/article.tex) | [Programs](articles/PC-IDP-01-A012/code/README.md) |
| [298 to 325](CATALOG.md#study-13) | [Positive edge covariance in small cluster weight](articles/PC-IDP-01-A013/README.md) | [PDF](articles/PC-IDP-01-A013/article.pdf) / [TeX](articles/PC-IDP-01-A013/article.tex) | [Programs](articles/PC-IDP-01-A013/code/README.md) |
| [326 to 350](CATALOG.md#study-14) | [Regular graphs with prescribed edge observables](articles/PC-IDP-01-A014/README.md) | [PDF](articles/PC-IDP-01-A014/article.pdf) / [TeX](articles/PC-IDP-01-A014/article.tex) | [Programs](articles/PC-IDP-01-A014/code/README.md) |
| [351 to 365](CATALOG.md#study-15) | [Giant components under cut perturbations](articles/PC-IDP-01-A015/README.md) | [PDF](articles/PC-IDP-01-A015/article.pdf) / [TeX](articles/PC-IDP-01-A015/article.tex) | [Programs](articles/PC-IDP-01-A015/code/README.md) |
| [366 to 416](CATALOG.md#study-16) | [Closure and inclusion in weighted matroids](articles/PC-IDP-01-A016/README.md) | [PDF](articles/PC-IDP-01-A016/article.pdf) / [TeX](articles/PC-IDP-01-A016/article.tex) | [Programs](articles/PC-IDP-01-A016/code/README.md) |
| [417 to 440](CATALOG.md#study-17) | [Integer passage times and planar flows](articles/PC-IDP-01-A017/README.md) | [PDF](articles/PC-IDP-01-A017/article.pdf) / [TeX](articles/PC-IDP-01-A017/article.tex) | [Programs](articles/PC-IDP-01-A017/code/README.md) |
| [441 to 466](CATALOG.md#study-18) | [Edge-disjoint paths and binomial comparison](articles/PC-IDP-01-A018/README.md) | [PDF](articles/PC-IDP-01-A018/article.pdf) / [TeX](articles/PC-IDP-01-A018/article.tex) | [Programs](articles/PC-IDP-01-A018/code/README.md) |

## Citation

Yang-Guang Yang, *[Interdisciplinary Problems, Volume I](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01)*, IDP-01, v1.0.0. Cite an individual result with its entry title and linked identifier, and cite earlier results at their original sources. See the [citation record](CITATION.cff).

## Rights

Original text and research data are available under [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original programs are available under the [MIT License](LICENSES/MIT.txt). See [rights](RIGHTS.md), [third-party notices](THIRD_PARTY.md) and [provenance](PROVENANCE.json).
