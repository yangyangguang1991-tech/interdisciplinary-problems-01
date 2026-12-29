# Log-concavity of maximum-flow tails with six random edges

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-466](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-466)

## Abstract

We prove a coefficientwise form of survival log-concavity for a finite network with at most six independently retained unit edges. Arbitrary fixed integral capacities are allowed. We reduce the two middle thresholds to finite counting problems. At the lower threshold, a shared bottleneck excludes families that survive the disjoint-path tests. At the higher threshold, the complements of full-gain sets span two rank functions of rank at most two. The enumeration uses only integers.

## 1. Statement and coefficient reduction

Take distinct terminals $s,t$ in a finite multigraph. Every edge is directed or undirected. Fixed capacities are nonnegative integers. Edge $i$ of a distinguished set $E$ has capacity one if retained and zero otherwise. An undirected edge has one shared capacity and one retention decision. For $A\subseteq E$, let $f(A)$ be the maximum flow value when the retained set is $A$. Write $z^A=\prod_{i\in A}z_i$.

**Theorem.** For every integer $k$, put $H_k=\sum_{A:f(A)\ge k}z^A$. Every coefficient of $H_k^2-H_{k-1}H_{k+1}$ in which at most six variables occur to the first power is nonnegative, with no restriction on doubled variables. In particular, if $|E|\le6$ and edges are independently retained with arbitrary probabilities, then $S_k=\Pr(f\ge k)$ satisfies

$$
S_k^2\ge S_{k-1}S_{k+1}.
$$

For the probability assertion, substitute $z_i=p_i/(1-p_i)$ and divide by $\prod_i(1+z_i)^2$. Continuity includes parameters equal to one. Since $S_0=1$, the successive ratios decrease on the positive support, so $S_k^{1/k}$ is nonincreasing for $k\ge1$, including zero tails.

Only exponents zero, one and two can occur. For a fixed monomial let $I$ index the doubled variables and $D$ the single variables. Set all other bits to zero. Define $g(X)=f(I\cup X)-f(I)$ on $D$, put $j=k-f(I)$ and denote $D\setminus X$ by $\bar X$. The coefficient is $L-R$, where

$$
\begin{aligned}
L&=\#\{X\subseteq D:g(X)\ge j,\ g(\bar X)\ge j\},\\
R&=\#\{X\subseteq D:g(X)\ge j-1,\ g(\bar X)\ge j+1\}.
\end{aligned}
$$

Padding $D$ with isolated switches until it has six elements multiplies both counts by the same positive power of two, or leaves them unchanged. We work on six labels below. By the cut formula, $g$ is increasing, starts at zero and has increments at most one. Hence $L=64$ for $j\le0$, and $R=0$ for $j\ge4$ since then $2j>6$.

## 2. Augmentation and balancing

**Residual witnesses.** Suppose $A,T\subseteq D$ are disjoint and $g(A\cup T)-g(A)\ge r$. There are $r$ disjoint nonempty subsets of $T$ such that adding any $b$ of them to $A$ gives gain at least $b$ above $g(A)$.

Start with an integral maximum flow on $I\cup A$, including all fixed edges. The difference from an integral maximum flow with $T$ added is feasible in the residual graph with the new edges. For a directed arc with old flow $a$ and capacity $c$ the forward and reverse residual capacities are $c-a$ and $a$. For an undirected edge with signed flow $a$ they are $c-a$ and $c+a$. Cancel opposite uses of the same edge. Delete cycles and take $r$ unit paths. No path can avoid $T$ by optimality of the starting flow. A bit of $T$ can appear on only one path. Any subcollection augments feasibly, which proves the assertion. Unused bits may be assigned arbitrarily to the witnesses.

For $j=1$, let $\mathcal A=\{X:g(X)\ge1\}$. For increasing families $\mathcal F,\mathcal G$ let $\mathcal F\circ\mathcal G$ consist of the sets containing disjoint members of the two families. The elementary increasing case of the complementary-set inequality gives

$$
|\mathcal F\circ\mathcal G|\le\#\{X\in\mathcal F:\bar X\in\mathcal G\}.
$$

Indeed, section on the last bit. The zero section on the left is $\mathcal F_0\circ\mathcal G_0$. The one section is the union of $\mathcal F_1\circ\mathcal G_0$ and $\mathcal F_0\circ\mathcal G_1$. Their intersection contains the zero section. Bound the total by the sum of the two sizes and apply induction to each. Their complementary counts add to the desired right side. The empty ground set gives equality. Now $R\le|\mathcal A\circ\mathcal A|\le L$ by the residual witnesses.

**Balancing.** At $j=2$, if $R>0$ then $L\ge2$. Moreover, if two sets counted by $R$ are strictly nested, then $L\ge4$.

Take flows of exact values $f(I)+1$ and $f(I)+3$ on the respective parts. Path deletion permits exact values. For nested $X\subsetneq Y$ take the first flow on $X$ and the second on $\bar Y$, leaving at least one bit unused. Add the flows and cancel opposite undirected uses. For each resulting arc flow $b_e$ prescribe bounds $\lfloor b_e/2\rfloor$ and $\lceil b_e/2\rceil$. The half flow is feasible with value $f(I)+2$. Fix this value by a return arc from $t$ to $s$. In a circulation with integer bounds the fractional arcs have no vertex of undirected degree one, by conservation. Push with signs around a cycle of fractional arcs until some arc becomes integral, and iterate. The resulting integral flow and its remainder in the sum both respect the rounded bounds. Thus they respect fixed capacities, and each single bit is used by at most one flow. Assign used bits accordingly. Interchanging the two parts gives two assignments. An unused bit doubles this number because each flow must use a bit. This proves both claims.

## 3. Source and sink constraints

Fix the residual graph at the base $I$. Let $P$ be the vertices reachable from $s$ using positive residual capacities and $Q$ those from which $t$ is reachable. These regions are disjoint. A bit is called successful if $g(\{i\})=1$. This is equivalent to having an allowed orientation from $P$ to $Q$, necessarily unique. A path using only this new bit must have a fixed prefix and suffix, and conversely these two paths lie in disjoint regions and can be concatenated.

On any set $U$ of successful bits define $r_P(A)$, for $A\subseteq U$, as the maximum number of distinct indices in $A$ whose tails can be served by unit prefixes in $P$, respecting capacities. A repeated vertex can serve several indices. Equivalently, add a new sink with one unit arc to it from each indexed tail in $A$ and compute maximum flow. Define $r_Q$ in the reversed region $Q$ using heads.

These functions are integer valued, monotone and zero at the empty set, with increments at most one. They are submodular. For instance,

$$
r_P(A)=\min_{s\in W\subseteq P}\left(c(W)+\sum_{i\in A}1_{\{\mathrm{tail}(i)\in W\}}\right),
$$

where $c(W)$ counts residual capacity from $W$ into $P\setminus W$. Take minimizing sides $W,V$ for $A,B$. Use $W\cap V$ for $A\cup B$ and $W\cup V$ for $A\cap B$. The two original cut costs dominate the new ones by directed cut submodularity, verified arc by arc. The same inequality holds for the two indicator sums, index by index. This proves $r_P(A)+r_P(B)\ge r_P(A\cup B)+r_P(A\cap B)$. Reversal proves the other case.

For any $A\subseteq U$,

$$
g(A)=|A|\quad\Longleftrightarrow\quad r_P(A)=r_Q(A)=|A|.
$$

In the forward direction, each of $|A|$ augmenting paths must use exactly one new bit. Conversely the two systems of paths can be joined by index, since the regions are disjoint.

**Bottleneck lemma.** Suppose no pair of bits gives gain two. For every nonempty $U$ of successful bits one of $r_P(U),r_Q(U)$ equals one. In particular $g(U)=1$.

For either rank, two indices are equivalent if their pair has rank one, allowing equality of the indices. Transitivity follows by submodularity on overlapping pairs. A single equivalence class has rank one by adding its members successively, using diminishing increments. Every pair shares a class for at least one rank by the displayed equivalence. If two indices differ in prefix class, they share a suffix class. Each other index differs in prefix class from at least one of these two, so all share that suffix class. Finally, two augmenting paths using only $U$ would start with two jointly servable bits and end with two jointly servable bits. The first bits must be traversed from $P$ and the last into $Q$, even for undirected switches. This contradicts the rank-one side.

## 4. The second threshold

Here $j=2$. Write $\mathcal B=\{A:g(A)\ge2\}$ and $\mathcal R=\{X:g(X)\ge1,\ g(\bar X)\ge3\}$. The family $\mathcal B$ is increasing and contains neither the empty set nor a singleton. It determines $L$ exactly. Each member of $\mathcal R$ has size one, two or three, so $R\le41$. By balancing it suffices to consider $0<L<41$.

**Necessary tests.** Suppose $X\in\mathcal R$ and put $C=\bar X$. Every one-element deletion from $C$ belongs to $\mathcal B$ by the increment bound. Moreover $C$ can be partitioned into three nonempty parts whose pairwise unions belong to $\mathcal B$. Use three residual witnesses at the empty base and distribute any unused bits.

For a set $A$ with $g(A)\ge1$ define the following test $T(A,X)$. It succeeds if $A\in\mathcal B$ or if $C\setminus A$ can be partitioned into two sets, each of which, when added separately to $A$, gives a member of $\mathcal B$. This is necessary. In the latter case $g(A)=1$, whereas $g(A\cup C)\ge3$, so use two residual witnesses at $A$. We apply the test at $A=X$, at every one-element deletion of a member of $\mathcal B$, and at each other proposed member of $\mathcal R$. All these bases have positive gain. For two proposed members use both orders. If $L=2$ also exclude strictly nested pairs by balancing.

**Eliminating simultaneous singletons.** Let $U$ be the union of singleton members already selected from $\mathcal R$. Suppose $\mathcal B$ contains no pair. Then $U\notin\mathcal B$ by the bottleneck lemma, including the trivial empty case. The following configuration is also impossible.

$$
|U|=3,\qquad U\cup\{t'\}\in\mathcal B\quad\text{for every }t'\in D\setminus U.
$$

Indeed no such $t'$ can be successful, since otherwise the enlarged successful set would still have gain one. Assume the shared bottleneck is on the source side, reversing the whole residual network and exchanging terminals if necessary. For each $t'$ two paths augment on $U\cup\{t'\}$. Their first new bits cannot both be in $U$ since their fixed prefixes would violate $r_P(U)=1$. Thus $t'$ can start a path, with an allowed direction leaving a vertex of $P$. It cannot end a path, since then it would be successful. For a directed bit this follows from its prescribed direction. For an undirected bit, having an endpoint in each of the disjoint regions would likewise give success. Consequently $g(D\setminus U)=0$, since an augmenting path needs a last new bit. Yet omitting any one of the three singleton members leaves gain at least three. Deleting the other two lowers gain by at most two, a contradiction.

## 5. Counting at the second threshold

Here is a reproducible finite proof using the tests in Section 4. One can enumerate a superset of all possible gain data, so it is unnecessary to recognize which increasing families arise from actual networks.

**Generating the families.** Start on zero bits with the two possible truth tables. On adding a bit, concatenate each ordered pair of tables $(a,b)$ with $a\subseteq b$, taking $a$ on the zero section. This generates increasing families exactly once by uniqueness of sections. Generate through six bits, excluding the empty set and singleton members at the final step. For each label count how many members contain it. Retain only nondecreasing lists of these six counts. Sorting the labels always produces such a list, and ties need no further reduction.

**Searching for a violation.** Compute $L$ by testing all complementary pairs in $\mathcal B$, counting both orders. For $0<L<41$, start with all 41 possible candidates. Apply the deletion test, the tests at the candidate itself and the forced bases, then the three-part test. Stop as soon as at most $L$ candidates remain. Otherwise seek $L+1$ members in increasing mask order. When choosing $X$, keep only later candidates $Y$ satisfying both $T(X,Y)$ and $T(Y,X)$ and the nesting rule. Test the current singleton set at every node. Prune if it violates either singleton condition or if too few candidates remain. Every size-$(L+1)$ subset of a genuine violating family would reach a leaf, since each of its prefixes passes all the tests. The computed counts are

$$
\begin{array}{lr}
\text{Increasing families with the required exclusions}&7\,785\,062\\
\text{After ordering by incidence counts}&69\,870\\
\text{With }0<L<41&58\,619\\
\text{More than }L\text{ candidates after deletions}&17\,719\\
\text{After the tests at forced bases and self}&5\,059\\
\text{After three-part tests}&4\,039\\
\text{Search nodes including roots}&10\,483\\
\text{Nodes excluded by singleton conditions}&283\\
\text{Violating leaves}&0
\end{array}
$$

The program `six_edges.js` uses two 32-bit words for the final table. Index $x$ of a section is the subset encoded by the five low bits of $x$. Bits at indices $1,2,4,8,16$ in the zero section encode the first five singleton exclusions. Index zero in the other section encodes the sixth. The population count uses unsigned shifts. Every count fits exactly in the integer range of the arithmetic used. This proves $R\le L$ at the second threshold.

## 6. The third threshold

Suppose $j=3$ and $R>0$. A partition counted by $R$ has parts of sizes two and four with gain equal to size on both. Every bit is therefore successful by the increment bound. Both ranks in Section 3 have rank at least four on $D$. Every partition counted by $L$ similarly consists of two triples of full gain.

For either rank $r$, define $h(A)=|A|+r(\bar A)-r(D)$. This is submodular by complementation, starts at zero and has increments zero or one. Its total rank is $6-r(D)\le2$. A set $A$ spans for $h$, meaning $h(A)=h(D)$, precisely when $r(\bar A)=|\bar A|$. It follows that $L$ counts the triples spanning for both such functions whose complements also span for both. The same test on pairs counts $R$.

**Representing the ranks.** An index of singleton rank zero never contributes, by diminishing increments. Call it a loop. On nonloops, equivalence by rank-one pairs is transitive as in Section 3. Any nonempty subset of a single class has rank one. Two different classes already give rank two. Thus all that is needed is a loop set and a partition of its complement. If the number of nonloop classes is $m$, a set spans exactly when it meets at least $\min(m,2)$ classes.

Generate labels in order. Each index can be a loop, can join one existing class or can begin the next class. This lists each representation once, including the all-loop case. The count is the number of partitions of seven points, obtained by putting a distinguished extra point in the loop block. There are 877 representations. For a representation $a$ write $P_a$ and $T_a$ for the pairs and triples passing the two-sided spanning test. For each unordered pair $a,b$ of representations, allowing equality, count the intersections. The finite test gives

$$
\begin{array}{lr}
\text{Tests}&385\,003\\
\text{Tests with }|P_a\cap P_b|>0&227\,595\\
\text{Tests with }|T_a\cap T_b|<|P_a\cap P_b|&0
\end{array}
$$

This proves $L\ge R$ at the third threshold and completes the proof of the theorem.

**Range of the result.** For more than six switches only monomials with at least seven singly occurring variables could have a negative coefficient. No bound on their contribution has been proved here. The separate comparison of the Poisson parameters inferred from consecutive tails also remains outside this theorem.

## 7. Reproduction and scope of attribution

**Independent enumeration.** The second program uses a different representation of the first search space. At level $k$ choose which currently unforced $k$-subsets enter the family and include all their supersets. Process levels two through six. At each step keep one choice per orbit of the label permutations fixing the previous levels setwise, then restrict to the stabilizer of the chosen subset of that level. The orbit of a completed family has size $720$ divided by its stabilizer order. Summing these sizes gives the same total of $7\,785\,062$ labelled families.

For a positive base outside $\mathcal B$ the second program removes that base from each minimal member of $\mathcal B$. Two of the resulting additions must be disjoint and avoid the proposed $X$. This is equivalent to the two-part test, since each successful extension contains a minimal member and leftover elements may be assigned arbitrarily. The program builds the graph of mutually compatible candidates, including the nesting restriction. Repeatedly removing vertices with fewer than $L$ remaining neighbors cannot destroy a complete subgraph of size $L+1$. It tests all remaining groups of that size for pairwise compatibility before applying the bottleneck lemma. For the rank test it chooses each nonloop support, partitions that support, and compares all ordered pairs of the resulting families using sets.

**Running the computations.** From the directory containing this paper, run `node six_edges.js` with Node.js 18 or newer and `python -B six_orbits.py` with Python 3.11 or newer and assertions enabled. Both use only standard libraries and no network data. The files `six_edges.txt` and `six_orbits.txt` give the expected output. The rank counts use unordered pairs with repetition in one program and ordered pairs in the other. Their totals consequently differ.

**Related work.** The motivating survival and Poisson questions are [Nikita Gladkov, Percolation Inequalities and Decision Trees, Conjectures 1.4 and 10.2](https://www.math.ucla.edu/~gladkovna/Papers/DecisionTrees.pdf). In ordinary bond percolation the integral flow counts edge-disjoint open paths. The first-index argument is the increasing-family case of the disjoint-occurrence method of [J. van den Berg and H. Kesten](https://doi.org/10.2307/3213860). For the general complementary-set inequality see [D. Reimer, Proof of the van den Berg--Kesten conjecture](https://doi.org/10.1017/S0963548399004113).

The rank test concerns complementary sets at a prescribed monomial. [Adam Schweitzer, A note on the ultra log-concavity of matroid intersection](https://arxiv.org/abs/2608.23262) treats counts by cardinality. We use no implication from an aggregate count to an individual coefficient. The [companion study](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018) treats five random edges and further comparisons. The argument here needs no results from that study.

**License.** Text and research data are distributed under CC BY 4.0. The two computational programs are distributed under MIT.
