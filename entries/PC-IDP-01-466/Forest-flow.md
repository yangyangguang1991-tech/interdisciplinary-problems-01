# The first flow comparison on networks with tree components

Yang-Guang Yang | [ORCID](https://orcid.org/0000-0001-9236-7544)

[Typeset paper](Forest-flow.pdf) / [Source](Forest-flow.tex) / [Exact check](forest_flow.py) / [Output](forest_flow.txt)

## Statement

Let $s,t$ be distinct vertices of a finite network. Its $m\ge1$ edges are independently retained with arbitrary probabilities. Directed and undirected edges may coexist. Each retained edge has unit capacity, shared between directions for an undirected edge. Write $K$ for the maximum integral flow from $s$ to $t$, $Q=\Pr(K=0)$ and $R=\Pr(K=1)$.

Form a directed graph by deleting loops, replacing each undirected edge by opposite arcs, and deleting arcs entering $s$ or leaving $t$. Assume that in each strongly connected component the underlying simple undirected graph is a tree, allowing isolated vertices. Multiple arcs and directed cycles of length two are allowed. For a fully undirected graph it suffices that the simple graph left after deleting $s,t$ be a forest.

**Theorem.** For $Q>0$,
$$
 \frac{R}{Q}\ \ge\ m(Q^{-1/m}-1)\ \ge\ -\log Q.                    \tag{1}
$$
The budget is the number of original edges. Thus, among the given networks with fixed $Q$, equal independent parallel edges attain the largest probability of sending at least two units. A binomial variable with success probability $1-Q^{1/m}$ has probability $Q$ of zero and probability $mQ(Q^{-1/m}-1)$ of one. The two-tail comparison holds also at $Q=0$ by continuity or by the trivial upper bound one for $m\ge2$ and $K\le1$ for $m=1$.

Let $\lambda_j$ solve $\Pr(\mathrm{Pois}(\lambda_j)\ge j)=\Pr(K\ge j)$ with endpoints zero and infinity allowed. For $0<Q<1$ we obtain $\lambda_2<\lambda_1$ from $\lambda_1=-\log Q$ and strictness in the second inequality of (1). We also get $\Pr(K\ge2)\le(1-Q)^2$, since $-\log Q\ge1-Q$. These are the first comparisons for the two sequences.

## Independent orientations

For the distribution of the single flow value, replace an undirected Bernoulli edge by two independent opposite Bernoulli arcs of its original retention probability. To see this, condition on all other edges and first omit this edge. By the integral max-flow min-cut theorem adding it can increase the value by at most one. Even when both new arcs are present, a cut separating their ends gains only one. Since capacities are integral, the value increases if and only if every old minimum cut gains one.

If some old minimum cut keeps the ends together, neither model gives an increase. Otherwise all old minimum cuts put the same endpoint on the source side. Indeed the capacity of a cut is submodular in its source side. This follows by checking a single directed contribution and adding the two orientations for each undirected edge. The intersection and union of two minimum source sides are admissible and hence minimum by submodularity. Opposite separations would put both ends outside the intersection, a contradiction. Consequently a single specified orientation decides the increase, with the original retention probability. This proves equality in distribution by successive replacements. Deleting loops and arcs entering the source or leaving the sink does not affect any cut value.

## A comparison with several inputs

Work in a directed graph satisfying the component hypothesis. Each arc has its own independent Bernoulli status. An input label $i$ has a set of possible starting vertices, and $S$ is the union of these sets. Labels may have overlapping or identical sets. A success is a directed path from a start of that label to $t$, allowing length zero. A feasible pair consists of paths for different labels sharing no arc. Let $q$ be the probability of no success, $u_i$ the probability that only label $i$ succeeds and $v$ the probability that at least two labels succeed but no pair is feasible.

For the number $n_{ab}$ of arcs from $a$ to $b$ put
$$
 M=\sum_{\{a,b\}}\max\{ n_{ab}\mathbf1_{b\notin S}, n_{ba}\mathbf1_{a\notin S}\},
$$
where the sum is over distinct unordered pairs. Define $h_n(x)=n\log(1+x/n)$ for $n>0$ and $h_0(0)=0$. We claim that for $q>0$,
$$
 -\log q\ \le\ \sum_i\log(1+u_i/q)+h_M(v/q).                    \tag{2}
$$
When $M=0$ no arc ends outside $S$ and $t\notin S$, so $v=0$ and $q=1$. Increasing the budget preserves the bound by concavity, padding the average of logarithms with zeros. Also
$$
 h_{M-1}(x)+\log(1+y)\le h_M(x+y)                               \tag{3}
$$
for $M\ge1$, using $x=0$ when $M=1$.

## Choosing a trial in the presence of cycles

Induct on the number of arcs. We can take all probabilities in the open interval by continuity for $q>0$. Ignore isolated vertices when choosing a source component in the directed acyclic graph of strongly connected components. If there are no arcs the claim holds. A source component of one vertex has no incoming arc, so select any outgoing arc $e=(a,b)$ there. In a larger source component choose a leaf $a$ of its underlying tree with neighbor $b$. Strong connectivity ensures there is an arc $e=(a,b)$. Every arc entering $a$ comes from $b$. A simple path using $e$ must therefore begin at $a$, since otherwise it would repeat $b$. This is the only ordering property needed.

Let $I$ be the labels containing $a$. If $I$ is empty, delete $e$. Neither success nor feasible pairs change, since paths can be taken simple. If $I$ is nonempty, delete $e$ for the closed branch, and for the open branch also modify the labels as specified below. In both branches $S$ can only grow. Deleting an arc can split components but each resulting underlying connected graph within an old component is still a tree. Thus induction applies.

If $b\notin S$, the summand at $\{a,b\}$ was $n_{ab}$, because $a\in S$. It falls by at least one in both branches. If $b\in S$, there is no guaranteed decrease, but every path starting at $b$ is already accessible to some label. Removing $e$ therefore cannot change the event of no success. This second case is essential to count opposite arcs only once.

## Combining the branches

Let $p$ be the retention probability of $e$. Use subscripts $0,1$ on probabilities for the two smaller instances. In each construction below the no-success events in the branches are exact, so $q=(1-p)q_0+pq_1$ and $q_0\ge q_1$. When $q_1>0$, put $w_0=(1-p)q_0/q$ and $w_1=pq_1/q$. Use the identity
$$
 -\log q=\sum_{j=0}^1w_j(-\log q_j)+\sum_{j=0}^1 w_j\log(q_j/q).
$$
In particular $\sum_j w_j x_j/q_j=((1-p)x_0+px_1)/q$. In the induction bounds use the common budget $N=M-1$ if $b\notin S$ and $N=M$ otherwise.

**One label at the tail.** If $I=\{i\}$, add $b$ to label $i$ in the open branch. Only this label can use $e$ on a simple path. A path starting at the newly added vertex can be prefixed by $e$. Erasing a cycle if needed cannot create an intersection of arc sets. In a feasible pair the other path avoids $e$, so reachability and pair feasibility are exactly preserved. In particular $u_j$ and $v$ are the ordinary branch mixtures, and
$$
 q_0+u_{i,0}=q_1+u_{i,1}=q+u_i
$$
because no other label's success changes. The correction sum in the logarithm identity combines with the weighted terms for $i$ to give exactly $\log(1+u_i/q)$. Concavity averages all other logarithms and $h_N$. Increase the budget to $M$ if needed.

**Several labels at the tail.** If $|I|\ge2$, introduce a new label $*$ starting only at $b$ in the open branch. A sole success of an old label in this branch remains a sole success with $e$ open, since $*$ then fails. If only $*$ succeeds, every label in $I$ can use $e$ and every successful path needs $e$. This event has probability $q_0-q_1$. Multiple successes with no feasible pair in the modified instance also give multiple successes with no feasible pair in the original open branch. Indeed the new label can be replaced by at least two possible labels. A feasible pair in the original open branch would either avoid $e$ or use $e$ on one path only. In the latter case replacing that path by its suffix labeled $*$ gives a feasible pair in the modified instance. Hence for old labels
$$
 u_i\ge(1-p)u_{i,0}+pu_{i,1},\qquad
 v\ge(1-p)v_0+pv_1+p(q_0-q_1).
$$
The correction sum combines with $w_1\log(1+(q_0-q_1)/q_1)$ to give $\log(q_0/q)=\log(1+p(q_0-q_1)/q)$. Apply concavity to the remaining terms. For $b\notin S$ use (3) to absorb this logarithm. For $b\in S$ the correction is zero and no budget increase is needed.

**A zero branch.** If $q_1=0$ then $q=(1-p)q_0>0$ and $b\notin S$. Apply induction just to the closed branch and add $\log(q_0/q)$. With one label the same equality for $q+u_i$ absorbs this term. With several labels use $v\ge(1-p)v_0+pq_0$ and (3). The remaining closed-branch numerators are multiplied by at least $1-p=q/q_0$. This proves (2).

## Return to a single source

Take two labels both consisting of $s$. They succeed together, and a feasible pair is equivalent to an integral flow of at least two by path decomposition. Thus $q=Q$, every $u_i$ is zero and $v=R$. Each original edge contributes at most one unit to the budget, since an undirected edge supplies one arc in each direction and the maximum of two sums is at most the sum of the maxima. Apply (2), pad to $m$ and exponentiate to obtain (1). This completes the proof of the theorem.

As an example, take four interior vertices in a path and join each to both terminals, all eleven edges undirected. The graph has cycles and a simple terminal path can traverse an interior edge in either direction. With independent retention probability $1/2$, direct enumeration gives $Q=55/256$ and $R=7/16$. The accompanying program minimizes over the sixteen cuts on every edge subset, repeats this for the directed representation, and checks (1) by the integer-power test $Q(R+mQ)^m\ge(mQ)^m$. It includes two nonuniform laws.

## Scope and sources

For the motivation see [Gladkov, Conjectures 1.4 and 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). The several-input logarithmic inequality and its private and shared cases are adapted from Yang-Guang Yang, [PC-IDP-01-466, first tail on acyclic networks](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-466/First-tail.md). The selection of a leaf inside a source component and the budget depending on the current input sets allow opposite arcs in the stated class. For an arbitrary component a different label could reach a tail without visiting the head, invalidating the one-label equality. No higher-threshold assertion is inferred from (1).
