# The first binomial tail comparison for acyclic networks

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-466](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-466)

## Abstract

We bound the probability of exactly one unit of flow in terms of the probability of no flow. The bound is attained by independent parallel arcs of equal reliability. An induction records which input labels can reach the sink. When several labels can use an arc, an auxiliary input accounts for the configurations in which the arc is indispensable. We also prove a two-sided version for a bipartite matching model with arbitrary dependence among the choices made by a single vertex.

## 1. The comparison

Let a finite directed acyclic graph have distinct terminals $s,t$. There are $m\ge1$ random arcs of unit capacity, independently present with arbitrary probabilities. All other arcs have fixed nonnegative integer capacities. Assume the fixed arcs alone carry no flow. Write $K$ for the maximum flow, $Q=\Pr(K=0)$ and $R=\Pr(K=1)$.

**Theorem 1.** For $0<Q\le1$ we have

$$
 \frac RQ\ \ge\ m\bigl(Q^{-1/m}-1\bigr)\ \ge\ -\log Q.
$$

Equivalently, for $H$ binomial with $m$ trials and $\Pr(H=0)=Q$, we have $\Pr(K\ge2)\le\Pr(H\ge2)$. This tail form holds also for $Q=0$, since $K\le m$. Equality in the binomial bound is possible for every $Q$ by taking $m$ parallel arcs of equal reliability. Subdivision by private deterministic arcs gives simple examples.

In particular, if $\Pr(K\ge j)=\Pr(\operatorname{Pois}(\lambda_j)\ge j)$, then $\lambda_2<\lambda_1$ for $0<Q<1$, since $e^x>1+x$ for $x>0$. Also $\Pr(K\ge2)\le(1-Q)^2$, since $-\log Q\ge1-Q$. These are directed acyclic analogues of the first comparisons in [Gladkov, Conjectures 10.2 and 1.4](https://www.math.ucla.edu/~gladkovna/Papers/DecisionTrees.pdf). We do not deduce the higher thresholds from this pair of inequalities.

There is also an undirected application. Construct a two-terminal network from single edges by series and parallel composition with disjoint interiors. Orient its pieces from their own source to their own sink. The resulting orientation is acyclic and every simple terminal path is directed. Indeed a simple path stays in one parallel branch, and in a series join it traverses the two factors in order. Induction proves both facts. Thus after removal of any edges, integral path decompositions give the same terminal flow in either interpretation. Theorem 1 applies under the same no-fixed-path hypothesis.

## 2. An inequality with several inputs

Remove zero-capacity fixed arcs. For now allow unlimited use of each remaining fixed arc. An input label specifies a set of starting vertices. Labels may coincide in their starting sets. A label succeeds if some path from its set reaches $t$, allowing paths of length zero. A pair is feasible if two distinct labels can supply paths sharing no random arc. Repeated fixed arcs do not obstruct feasibility.

Put $q=\Pr(\text{no success})$, let $u_i$ be the probability that only label $i$ succeeds and let $v$ be the probability that at least two labels succeed but no pair is feasible. Define

$$
 h_n(x)=n\log(1+x/n)\quad(n>0),\qquad h_0(0)=0.
$$

For $q>0$ we claim

$$
 -\log q\ \le\ \sum_i\log(1+u_i/q)+h_m(v/q). \tag{1}
$$

All functions on the right are increasing and concave on their domains. We shall use $h_{m-1}(x)+\log(1+y)\le h_m(x+y)$, by averaging the $m$ logarithms. For $m=1$ the argument $x$ is zero.

**Choice of an arc.** The case $m=0$ has no successes if $q>0$. Ignore random arcs that cannot be reached from any input even when all are present. Omitting such arcs only decreases the budget, since one can pad the list of logarithms by zeros. Among the remaining random arcs take $e$ with earliest tail in a topological ordering. Any path from a label to that tail uses only fixed arcs. Thus the set $I$ of labels that can reach it is fixed and nonempty. Write $p$ for its presence probability. We may treat the cases $0<p<1$ and then pass to limits on $q>0$ by continuity.

Use subscripts 0 and 1 for the two smaller instances specified below. Both have $e$ deleted. The first leaves the original labels unchanged. In the second, reachability of at least one label will be equivalent to success with $e$ present. Therefore $q=(1-p)q_0+pq_1$. First suppose $q_1>0$. Set $w_0=(1-p)q_0/q$ and $w_1=pq_1/q$. The elementary identity

$$
 -\log q=\sum_{a=0}^1 w_a(-\log q_a)+
 \sum_{a=0}^1 w_a\log(q_a/q) \tag{2}
$$

specifies the weights for averaging (1). In particular $\sum_a w_a x_a/q_a=((1-p)x_0+px_1)/q$.

## 3. Private and shared arcs

**One label.** If $I=\{i\}$, add the head of $e$ to label $i$ in the second instance. With $e$ present, reachability and feasibility of a pair are unchanged by this replacement. Only label $i$ can use $e$, and any path beginning at its head can be prefixed by a fixed path and $e$. The other member of the pair uses neither $e$ nor any capacity constrained by that fixed prefix. Hence $u_j$ and $v$ are ordinary mixtures of the two branch probabilities. Moreover

$$
 q_0+u_{i,0}=q_1+u_{i,1}=q+u_i,
$$

because the event that every label other than $i$ fails is unchanged. The second sum in (2), together with the two weighted terms for $i$, is exactly $\log(1+u_i/q)$. Apply concavity to each remaining term and pad $h_{m-1}$ by a zero. This proves (1) in this case.

**At least two labels.** Add a new label $*$ starting at the head of $e$ in the second instance. Its probability of being the only success is $u_{*,1}=q_0-q_1$. If this occurs with $e$ present, every label in $I$ succeeds and every successful path uses $e$. This contributes to $v$. Also, whenever the second instance has multiple successes but no feasible pair, the original network with $e$ present has the same property. Indeed, multiple successes persist, since $*$ can be reached by at least two labels. In a feasible original pair at most one path uses $e$. Replacing that path by its suffix from the new label would give a feasible pair in the second instance. Finally a sole original label in the second instance remains the sole success. Consequently

$$
 u_i\ge(1-p)u_{i,0}+pu_{i,1},\qquad
 v\ge(1-p)v_0+pv_1+p(q_0-q_1).
$$

Now the second sum in (2) and the weighted term for $*$ add up to

$$
 \log(q_0/q)=\log\bigl(1+p(q_0-q_1)/q\bigr).
$$

Concavity handles the original labels and the two $h_{m-1}$ terms. Combining the last logarithm with their bound gives $h_m(v/q)$, as required.

**Zero branch.** If $q_1=0$, use only the first induction bound and add $\log(q_0/q)$ to it. In the shared case $v\ge(1-p)v_0+pq_0$. In the private case $q+u_i=q_0+u_{i,0}$, so the added term combines with the logarithm for $i$ exactly as before. All remaining probabilities used from the first branch are multiplied by at least $1-p=q/q_0$. This completes the induction.

Use two labels both starting at $s$. Neither can succeed alone, and $v$ is exactly the probability of a positive flow smaller than two in the relaxed network, by integral path decomposition. Restoring the fixed capacities preserves existence of a path and can only increase this probability. Thus (1) implies Theorem 1.

**Scope of the ordering assumption.** It suffices that the relevant random arcs admit an order in which every path encounters them in order, for example after contracting the strongly connected components formed by fixed arcs if no random arc lies within a component and the quotient is acyclic. In a cyclic network a second label might reach the tail of a private arc by a random route. Then the equality for $q+u_i$ is not justified by the argument above.

## 4. When equality holds

Suppose $0<Q<1$. Equality in the first inequality of Theorem 1 holds precisely when all probabilities are equal and interior, each individual random arc suffices for one unit in the presence of the fixed arcs, and each pair suffices for two.

For necessity, reclassifying a deterministic trial as fixed strictly improves the comparison, since $n(e^{x/n}-1)$ strictly decreases with $n$ for $x>0$ by strict convexity of the exponential. Reclassification cannot create a fixed path since $Q>0$. The same strictness excludes irrelevant arcs. With interior probabilities, equality requires equality in the relaxed network. Use induction on $m$, with the assertion immediate for $m=1$.

In the two identical labels construction the first chosen arc is shared. For $m>1$, equality in the last concavity comparison forces

$$
 a=\frac{p(q_0-q_1)}q=\frac{v_0}{(m-1)q_0}>0.
$$

Indeed, the last logarithm must equal each of the $m-1$ averaged logarithms, and if branch 1 has positive weight, strict concavity first forces both branch arguments of $h_{m-1}$ to agree. The common argument cannot be zero since $-\log Q>0$. Branch 0 has positive weight and must attain its own bound with $0<q_0<1$. By induction every other arc works alone in the relaxation, with common odds $a$. Failure in branch 0 now means all those arcs are absent. Since $q_0>q_1$, the chosen arc must suffice by itself. Thus $q_1=0$ and $p/(1-p)=a$. Restoring capacities leaves each single success intact. It must preserve two units on each exact pair configuration since each has positive probability and a lost unit would strictly increase $R$. Conversely, under the stated conditions monotonicity identifies the first two tail events with the binomial ones.

## 5. Independent choices at both ends of a matching

Take finitely many rows and columns, and interpret possibility as positive probability. Each row $i$ independently selects a random set of columns, and each column $j$ independently selects a random set of rows, with all vertex choices mutually independent. An edge is available if both endpoints select each other. Dependence within the choice of one vertex is arbitrary. Let $K$ be the matching number. Count in $n$ the rows that can participate in an edge and the columns that can participate in at least two edges at once. The roles can be reversed to obtain a second bound.

**Theorem 2.** With the preceding definitions of $Q,R$, we have $R/Q\ge n(Q^{-1/n}-1)$ if $n\ge1$ and $Q>0$. If $n=0$ there is never an edge. The same bound applies to any nonnegative integer statistic with the same zero event whose value can reach two only if $K\ge2$.

Delete irrelevant rows. Write $X$ for all row choices and $\mu$ for their product law. Conditional on $X$, write $q_j$ for the probability that column $j$ contains no available edge, $a_{ij}$ for the probability that its only edge is at row $i$, and $b_j$ for the probability of at least two edges in this column. We can assume $q_j>0$ throughout, by giving each column a small independent chance to choose nothing and passing to a limit. This perturbation creates no new possible edges or simultaneous pairs. Define

$$
 F=-\sum_j\log q_j,\qquad
 Q=\mathbb E_\mu e^{-F},\qquad
 \nu(X)=\mu(X)e^{-F}/Q .
$$

Write $F_{-i}$ for the corresponding value with row $i$ omitted. Then

$$
 s_i=F-F_{-i}=\sum_j\log(1+a_{ij}/q_j),\qquad
 z_i=\mathbb E_{\mu_i} e^{-s_i}.
$$

Here $z_i$ depends only on the other rows. The conditional law of row $i$ under $\nu$ has density $e^{-s_i}/z_i$ with respect to its original law $\mu_i$.

For finite probability laws write $D(P\Vert M)=\sum_x P(x)\log(P(x)/M(x))$ on the support of $P$. Factoring the joint probability into successive conditional probabilities gives a sum of expected conditional divergences for $D(\nu\Vert\mu)$. Each can only increase on conditioning also on later rows, by convexity of $t\log t$ and the fixed reference law $\mu_i$. Consequently

$$
 -\log Q-\mathbb E_\nu F
 =D(\nu\Vert\mu)
 \le\sum_i\mathbb E_\nu[-\log z_i-s_i].
$$

For each $j$ we have $(1+b_j/q_j)\prod_i(1+a_{ij}/q_j)\ge 1/q_j$ by expansion. Substitution yields

$$
 -\log Q\le
 \sum_i\mathbb E_\nu\log(z_i^{-1})
 +\sum_j\mathbb E_\nu\log(1+b_j/q_j). \tag{3}
$$

Every nonempty bipartite graph without two disjoint edges is a star. Indeed, if two edges share a vertex and have distinct other endpoints, an edge missing that vertex cannot meet both. Assign a single edge to its row. The event that at least one edge is present and all edges are in row $i$ has probability $\mathbb E_\mu(e^{-F_{-i}}-e^{-F})=Q\mathbb E_\nu(z_i^{-1}-1)$. A column $j$ containing at least two edges and all other columns empty has probability $Q\mathbb E_\nu(b_j/q_j)$. For the row identity, integrating $e^{-F}/z_i$ first over row $i$ leaves $e^{-F_{-i}}$. These disjoint events give exactly $R$. After discarding identically zero column terms, concavity of $\log$ bounds (3) by $n\log(1+R/(nQ))$. This proves the assertion.

If a fixed bipartite graph consists of disjoint edges and vertices are independently enabled, this budget counts only the rows. Equal edge probabilities give equality. In a three-stage flow network a row may choose no columns when its entrance arc is absent, and otherwise the columns reached by its present middle arcs. Each column accepts its incident rows together when its exit arc is present. With unit entrance and exit capacities the integral flow is then exactly the matching number.

## 6. Finite checks

The companion file `check_tails.py` uses integer arithmetic. It checks (1) after exponentiation on small directed acyclic graphs, including inputs with overlapping starting sets. It also computes matching events from pairs of disjoint edges, independently of the star partition, and tests both the deterministic incidence model with random vertices and a model with dependent choices within each vertex. These finite checks test the formulas and do not replace the proofs. Use Python 3.11 or later with assertions enabled. There are $3^6$ choices of absent, fixed or random status for the ordered arcs on four vertices. We test four label systems on each. Three probability vectors on the $2^9$ incidence masks give 1,536 further cases. The last twenty laws allow each vertex to choose among four subsets with integer weights.
