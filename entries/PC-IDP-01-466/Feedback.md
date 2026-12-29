# The first binomial flow bound for networks with cyclic components

Yang-Guang Yang | [ORCID](https://orcid.org/0000-0001-9236-7544)

[Typeset paper](Feedback.pdf) / [Source](Feedback.tex) / [Exact check](feedback.py) / [Output](feedback.txt)

## Statement

Retain each of $m\ge1$ unit edges independently with its own probability. Directed and undirected edges may coexist. An undirected edge has one unit of capacity shared between directions. Let $K$ be the maximum integral flow from $s$ to $t$, where $s\ne t$. Put $Q=\Pr(K=0)$ and $R=\Pr(K=1)$.

Discard loops, replace undirected edges by opposite arcs and discard arcs entering $s$ or leaving $t$. Consider the strongly connected components of the interior obtained by removing $s,t$. Use the underlying simple graph within each component. Allow a tree, including a single vertex, or a connected graph with exactly one simple cycle. Impose these additional conditions on each component of the latter kind.


It receives no arcs from other interior components.

All arcs from $s$ into this component end on its cycle.

On each edge of the cycle there is at most one arc in each direction.

There is no bound on the number of such components, on their exits, or on multiplicities off their cycles. In particular, in an undirected network the interior can be a disjoint union of simple rings with arbitrary connections from both terminals. Reversing every direction and interchanging $s,t$ gives a second sufficient condition.

**Theorem.** Under these hypotheses, for $Q>0$,
$$
 \frac{R}{Q}\ge m(Q^{-1/m}-1)\ge -\log Q.                        \tag{1}
$$
At fixed $Q$ this gives the sharp upper bound for $\Pr(K\ge2)$ attained by $m$ parallel edges of retention probability $1-Q^{1/m}$. For $Q=0$ the parallel bound follows from $K\le1$ if $m=1$ and the trivial bound one otherwise. If $0<Q<1$, the Poisson mean matching the second tail is strictly less than the one matching the first. Indeed the first mean is $-\log Q$, the probability of one at that mean is $-Q\log Q<R$, and the second Poisson tail increases strictly with its mean. Also $\Pr(K\ge2)\le (1-Q)^2$ by $-\log Q\ge1-Q$.

## From edges to independent arcs

For the law of $K$ we can give the two copies of each undirected edge independent states with the original retention probability. To prove this, fix all other edges and temporarily omit the chosen edge. An increase of the integral maximum flow is possible precisely when every old minimum cut gains capacity, by max-flow min-cut. The increase then equals one, since even the two opposite arcs together add at most one to any cut.

If some old minimum cut does not separate the endpoints, neither construction increases the flow. Otherwise all old minimum cuts separate them the same way. The cut capacity is submodular in the source side, by summing the individual outgoing arc indicators, using both directions for each undirected edge. The intersection and union of two minimizing sides are admissible and therefore minimizing as well. Opposite separations would put both ends outside the intersection. Thus one specified orientation controls the increase and its probability is unchanged. Repeat for each edge. The initial discards affect no cut.

## Input labels and the logarithmic bound

In a directed graph let each label $i$ have a set $S_i$ of possible starts, with union $S$. A label succeeds when an open path from one of its starts reaches $t$, allowing a path of length zero. Two different labels form a feasible pair when their paths can be chosen arc-disjoint. Let $q$ denote the probability of no success, $u_i$ that of success only for $i$, and $v$ that of multiple successful labels without a feasible pair.

For arc multiplicities $n_{ab}$ use the budget
$$
 M=\sum_{\{a,b\}}\max\{n_{ab}\mathbf 1_{b\notin S},n_{ba}\mathbf 1_{a\notin S}\},
 \qquad h_M(x)=M\log(1+x/M)
$$
with $h_0(0)=0$. We will prove
$$
 -\log q\le\sum_i\log(1+u_i/q)+h_M(v/q)                       \tag{2}
$$
for $q>0$ by giving an elimination order in which each step preserves this inequality from the smaller instances. If $M=0$, no arc ends outside $S$ and $t\notin S$, so $q=1$. Concavity of the logarithm implies monotonicity in the budget by padding with zeros and gives
$$
 h_{M-1}(x)+\log(1+y)\le h_M(x+y), \qquad M\ge1,               \tag{3}
$$
for nonnegative arguments, with $x=0$ if $M=1$. We may first take every retention probability strictly between zero and one and then use continuity.

An arc on no simple path from a start to $t$ may be deleted at any time. This preserves success and feasibility by cycle erasure and never increases the budget. For a trial on an arc $e=(a,b)$ with $a\in S$, first delete $e$. Leave the labels unchanged in branch 0. In branch 1 change them according to the rules below. All other arc states remain the same in this coupling. If $b\notin S$, the term $n_{ab}$ decreases by at least one in both branches, as $a\in S$ and starts can only be added. Use common budget $N=M-1$ in this case and $N=M$ otherwise.

Let $p$ denote the probability that $e$ is open. Write $\bar x=(1-p)x_0+px_1$ for mixtures of quantities in the smaller instances. The rules preserve the event of no success in each branch, so $q=\bar q$ and $q_0\ge q_1$. When $q_1>0$, put $w_0=(1-p)q_0/q$ and $w_1=pq_1/q$. Then
$$
 -\log q=\sum_jw_j(-\log q_j)+\sum_jw_j\log(q_j/q),
 \qquad \sum_jw_j x_j/q_j=\bar x/q.                          \tag{4}
$$
In applying (2) on the right, we may thus average logarithms and $h_N$ by concavity, after accounting for the last logarithmic sum.

## A trial at a single label

Suppose only $i$ starts at $a$. Add $b$ to $S_i$ in branch 1. A path from $b$ can be prefixed by $e$, and the suffix of every path using $e$ starts at $b$. This proves preservation of no success. Only label $i$ can change its success between the two smaller instances. Consequently
$$
 q_0+u_{i,0}=q_1+u_{i,1}=q+\bar u_i.                         \tag{5}
$$
If every simple path from a start using $e$ begins with $e$, only $i$ can use it. Successes and feasibility are exact in branch 1, since the other path avoids $e$. In this case set $\delta=0$.

Now allow other labels to reach $a$ indirectly, but require $S_i=\{a\}$. In the original open graph all branch 1 successes persist. An additional success requires the suffix from $b$, hence success of $i$ in branch 1. Moreover any feasible pair in the original open graph gives a feasible pair in branch 1. If neither path uses $e$, keep both. Otherwise shorten the path using $e$ to its suffix and label that suffix $i$. This works immediately unless the other path has label $i$. In this exceptional case the other path starts at $a$. Join the prefix before $e$ of the first path to that other path, keeping the first label. The resulting walk avoids the suffix arcs since the original paths were simple and arc-disjoint. Erasing cycles gives the required pair.

Let $\delta$ be $p$ times the probability that in branch 1 only $i$ succeeds but in the original open graph another label succeeds too. The pair implication just proved shows that all this probability moves to $v$. Multiple successes without a feasible pair in branch 1 stay in that class. Thus in both cases
$$
 u_i=\bar u_i-\delta,\qquad u_\ell=\bar u_\ell\quad(\ell\ne i),
 \qquad v\ge\bar v+\delta.                                    \tag{6}
$$
If $b\in S$ then $\delta=0$. In the singleton case another label already starts at $b$ and would succeed whenever a new path uses $e$.

By (5) the correction in (4) combines with the terms for $i$ to give $\log(1+\bar u_i/q)$. Split this using
$$
 \log(1+(u_i+\delta)/q)\le\log(1+u_i/q)+\log(1+\delta/q).
$$
Average the remaining terms. For $b\notin S$, (3) absorbs the extra logarithm into $h_M(v/q)$ by (6). For $b\in S$ it vanishes. This proves (2) at this step.

## Shared starts and a zero branch

If at least two labels start at $a$, add a fresh label $*$ at $b$ in branch 1. Its success corresponds to a suffix available through $e$ to every label at $a$. In particular the no-success event is preserved exactly. An old sole success in branch 1 stays sole, since $*$ then fails. Success only for $*$ has probability $d=q_0-q_1$ and gives multiple successes in the open graph, all requiring $e$. Any feasible pair there would give one in branch 1 by shortening the path using $e$, if any, and assigning its suffix to $*$. Therefore $u_i\ge\bar u_i$ for each old label and $v\ge\bar v+pd$. The correction in (4) together with the term for $*$ is
$$
 \log(q_0/q)=\log(1+pd/q).
$$
Average the other terms and apply (3) when $b\notin S$. Otherwise $d=0$. This step places no restriction on how other labels may reach $a$.

If $q_1=0$ then $b\notin S$ and $q=(1-p)q_0>0$. Use only the bound at branch 0 and add $\log(q_0/q)$. Each ratio $x_0/q_0$ equals $(1-p)x_0/q$. In the single-label case the term for $i$ plus the correction is again $\log(1+\bar u_i/q)$ by (5), and (6) gives the same absorption. In the shared case $d=q_0$ and the correction is again $\log(1+pd/q)$. This covers trials ending at the sink without taking a logarithm of zero.

## An elimination order

Start with two labels at $s$ and process all arcs leaving $s$ by the shared rule. Branches with a start at $t$ need no further reduction. Otherwise every new label in the interior has exactly one start, at the head of one of these arcs.

Treat each component with a cycle before processing any tree components. No path can enter it from elsewhere in the interior. If no start lies there, delete its internal arcs. If starts occur at only one vertex, delete all internal arcs entering that vertex. A simple path cannot use them. No remaining strongly connected component there has an undirected cycle, since the unique cycle would have to include the vertex that now has no incoming arc.

Suppose instead that two different cycle vertices $a,c$ carry starts. Choose a cyclic order. At $a$ process the clockwise outgoing cycle arc if present. At $c$ process the counterclockwise outgoing cycle arc if present. Each trial is allowed. At $a$ every label is initially a singleton. At $c$ the original singleton labels are still there. If the first trial added a start at $c$, the shared rule applies, even if that new start belongs to a label with several starts.

At least one arc is now missing in each direction around the ring. If both omissions are on one edge, the underlying cycle is broken. Otherwise, if the whole cycle lay in a strongly connected component, one missing orientation would have to be bypassed by the rest of the cycle in the opposite direction. The other omission prevents this. Attached trees cannot supply a bypass, and a path leaving the original component cannot return. Hence every remaining component has a tree as underlying simple graph. Other cyclic components are untouched, as neither selected arc leaves its component.

Finally choose a source component with incident arcs in the remaining condensation graph, ignoring isolates. In a one-vertex component take any outgoing arc. Otherwise take an outgoing arc from a leaf of its underlying tree to its neighbor. Every arc entering the leaf comes from that neighbor, so a simple path using the selected arc must begin with it. The arc can be deleted if there is no start at its tail. All other cases follow from the trial rules. Deletions preserve the tree condition within each new component. Each step removes an arc, and (2) is immediate with no arcs. Backward induction proves (2) for the initial two labels.

Initially $q=Q$, $u_i=0$ and $v=R$ by integral path decomposition. Each original edge contributes at most one to the budget, even with two opposite copies. Increasing the budget to $m$ and exponentiating proves (1). This completes the proof of the theorem.

## Exact tests and the role of the singleton

For a four-vertex ring with all four spokes to each terminal, the twelve undirected edges at retention probability $1/2$ give $Q=383/2048$ and $R=443/1024$. The program minimizes the capacity over all cuts for each retained subset, compares the entire law before and after independent orientation, and checks $Q(R+mQ)^m\ge(mQ)^m$ using rational arithmetic. It also treats a triangle, a directed pentagon, a ring with a branch, and two nonuniform laws. Run **python -B feedback.py** with Python 3.11 or later.

Take labels at $a,c$ and open arcs $c\to a$, $a\to b$, $b\to t$. The trial at $a\to b$ gives only the first label in branch 1, but both in the original open graph, with no feasible pair. If the first label also starts at $d$ and $d\to t$ is open, the original graph now has a feasible pair, although the second label still fails in branch 1. This disproves the unrestricted transfer step for multiple starts. It leaves the general flow question undecided.

## Sources and scope

The tail questions are [Gladkov, Conjectures 1.4 and 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). The logarithmic method and tree case are from Yang-Guang Yang, [first-tail comparison](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-466/First-tail.md) and [tree components](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-466/Forest-flow.md). The probability transfer in (6) permits two trials in opposite directions on a simple ring. Neither higher-index comparisons nor arbitrary strongly connected components follow from this argument.
