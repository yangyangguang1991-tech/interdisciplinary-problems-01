# The first binomial flow bound with five interior vertices

Yang-Guang Yang | [ORCID](https://orcid.org/0000-0001-9236-7544)

[Paper](Five-vertices.pdf) / [Source](Five-vertices.tex) / [Exact examples](vertices.py) / [Output](vertices.txt)

## Statement

Keep each of $m\ge1$ unit edges independently, with possibly different retention probabilities. Edges may be directed or undirected, with parallel edges allowed. Each undirected edge has one shared unit of capacity. Write $K$ for the maximum integral flow from $s$ to $t$, where $s\ne t$, and put $Q=\Pr(K=0)$, $R=\Pr(K=1)$.

Delete loops, arcs into $s$ and arcs out of $t$, representing undirected edges by both possible orientations before these deletions. Form the strongly connected components of the interior by removing $s,t$. Suppose that each component either has a tree as its underlying simple graph, including a single vertex, or has at most five vertices and receives no arc from any other interior component.

**Theorem.** For $Q>0$,
$$
 R/Q\ \ge\ m(Q^{-1/m}-1)\ \ge\ -\log Q .                              \tag{1}
$$
In particular all networks on at most seven vertices satisfy (1), without any restriction on the number of random edges. The theorem also allows arbitrarily many disjoint dense source components with exits into the same downstream trees. One can reverse all arcs and exchange the terminals before testing the hypotheses.

At fixed $0<Q<1$ the upper bound $1-Q-mQ(Q^{-1/m}-1)$ on $\Pr(K\ge2)$ is attained by $m$ parallel edges with retention probability $1-Q^{1/m}$. If the first two tails are fitted separately by Poisson tails, the second fitted mean is strictly smaller. Indeed $m(Q^{-1/m}-1)>-\log Q$ and at mean $-\log Q$ the probability of one is $-Q\log Q$. The second Poisson tail is strictly increasing on the positive half-line. At $Q=0$ use the parallel example directly, giving second tail one for $m\ge2$ and zero for $m=1$.

## Independent orientations and a budget

Opposite copies of an undirected edge may be given independent states with the original probability for purposes of the law of $K$. Fix all other edges and omit the chosen edge. If an old minimum cut keeps both ends together, no increase is possible. Otherwise every old minimum cut separates the ends the same way. Indeed the source sides of minimum cuts are closed under intersection by submodularity of cut capacity, obtained by summing the individual outgoing arc indicators. Opposite separations would give an intersection keeping both ends outside. Hence a single specified orientation controls the increase in the directed model. The increase is one when this orientation is open and zero otherwise, by the integral cut formula. This has the law of the original increase. Repeat one edge at a time. The stated deletions do not change cut capacities.

A label $i$ now has a nonempty set $S_i$ of possible starts. It succeeds if there is an open path to $t$ from one of them. Length zero is allowed. A pair is feasible if two different labels have arc-disjoint successful paths. Write $S=\bigcup_i S_i$. Let $q$ be the probability of no success, $u_i$ that of success only for $i$, and $v$ that of at least two successes without a feasible pair. With $n_{ab}$ the number of arcs from $a$ to $b$, put
$$
 M=\sum_{\{a,b\}}\max\{n_{ab}\mathbf 1_{b\notin S},n_{ba}\mathbf 1_{a\notin S}\},
 \qquad h_M(x)=M\log(1+x/M).
$$
Set $h_0(0)=0$. We will prove for the instances generated below with $q>0$ that
$$
 -\log q\le\sum_i\log(1+u_i/q)+h_M(v/q).                            \tag{2}
$$
If $M=0$ no arc enters a vertex outside $S$. Since $t\notin S$ in these instances, $q=1$. Concavity of the logarithm gives monotonicity in the budget by padding with zeros, and
$$
 h_{M-1}(x)+\log(1+y)\le h_M(x+y)
$$
for $M\ge1$ and $x,y\ge0$, with $x=0$ if $M=1$. First assume all retention probabilities are strictly between zero and one.

## Four admissible trials

Delete an arc on no simple path from a start to $t$ whenever convenient. Such deletion preserves all successes and feasibility by cycle erasure. Otherwise choose an arc $e=(a,b)$ with $a\in S$. Both smaller graphs omit $e$. Branch zero keeps the starts unchanged. Branch one records the effect of an open arc by the rules below. In either branch the budget is at most $N=M-\mathbf 1_{b\notin S}$. Indeed, when $b\notin S$ the opposite count in the maximum for this pair is suppressed by $a\in S$.

**Exclusive trial.** Suppose just label $i$ starts at $a$ and no simple path to $t$ from any other label uses $e$. Add $b$ to $S_i$ in branch one. This preserves all successes and feasibility when $e$ is open. A path using $e$ can be shortened to its suffix. A path newly starting at $b$ can be prefixed by $e$ and cycles erased. In both directions a path of the other label avoids $e$. Paths of label $i$ need not have begun at $a$ before the shortening.

**Singleton trial.** Suppose just $i$ starts at $a$ and $S_i=\{a\}$. Again add $b$ to $S_i$. Every branch-one success persists in the open graph and every additional success in that graph implies success of $i$ in branch one. A feasible pair in the open graph yields one in branch one. If a path uses $e$, give its suffix label $i$. If the other path already uses $i$, it begins at $a$. Concatenate the first path's prefix up to $a$ with that other path, preserving the first label, and erase cycles. This walk avoids all arcs of the suffix. Here the singleton assumption ensures that the concatenation is possible.

**Shared trial.** If two or more labels start at $a$, introduce a fresh label at $b$ in branch one.

**Distinct labels at the ends.** The same fresh-label trial is valid if just $i$ starts at $a$ and some label other than $i$ starts at $b$. There is no restriction on other starts of $i$.

For either fresh-label trial, a successful fresh label supplies a suffix from $b$. In the open graph this gives at least two successful old labels, either two at $a$ or one at each end. A feasible pair in the open graph gives one in branch one by shortening any path using $e$ to the suffix and assigning it the fresh label. When the fresh label fails, the old success set is unchanged. Thus an old sole success in branch one stays sole, and multiple successes without a feasible pair remain in that class. A sole fresh success forces all successful paths in the open graph to use $e$, so the latter graph also has multiple successes without a feasible pair. This last event is impossible if $b$ already has a start.

## The logarithmic step

For each trial the no-success event is represented exactly in each branch. With $p$ the probability for $e$, put $\bar x=(1-p)x_0+px_1$ for branch data. Thus $q=\bar q$, $q_0\ge q_1$. First take $q_1>0$ and set $\omega_0=(1-p)q_0/q$, $\omega_1=pq_1/q$. We have
$$
 -\log q=\sum_j\omega_j(-\log q_j)+\sum_j\omega_j\log(q_j/q),
 \qquad \sum_j\omega_j x_j/q_j=\bar x/q.
$$
Apply (2) for the two smaller instances with common budget $N$, using concavity to average the terms except those combined with the correction $\sum_j\omega_j\log(q_j/q)$.

For the first two trials the other labels have the same successes in both smaller instances. Hence $q_j+u_{i,j}=q+\bar u_i$ and the correction combines with the terms for $i$ to give $\log(1+\bar u_i/q)$. An exclusive trial is exact. In a singleton trial, a change from sole success of $i$ in branch one to multiple successes in the open graph contributes to $v$ by the pair implication above. Write $\delta$ for its probability times $p$, taking zero in an exclusive trial. Thus
$$
 u_i=\bar u_i-\delta,\qquad u_k=\bar u_k\ (k\ne i),\qquad v\ge\bar v+\delta .
$$
A different sole success cannot be lost, since every additional success implies branch-one success of $i$. When $b\in S$ we have $\delta=0$, since in a singleton trial a different label then starts at $b$. Otherwise split $\log(1+\bar u_i/q)$ into an upper bound $\log(1+u_i/q)+\log(1+\delta/q)$ and absorb the latter term with the extra budget unit.

For either fresh-label trial the probability of sole success for the new label in branch one is $d=q_0-q_1$. The correction and the new term together give $\log(q_0/q)=\log(1+pd/q)$. We have $u_i\ge\bar u_i$ for each old label and $v\ge\bar v+pd$. If $b\in S$ then $d=0$, and otherwise the extra budget unit absorbs this logarithm.

When $q_1=0$ we have $b=t$ because all other retention probabilities are strictly below one. Use only branch zero and add $\log(q_0/q)$, with $q=(1-p)q_0$. In the first two trials the term for $i$ and this correction give $\log((q_0+u_{i,0})/q)=\log(1+\bar u_i/q)$. In the other trials $d=q_0$. For the remaining terms use $x_0/q_0=(1-p)x_0/q$ and the same monotonicity and absorption. This proves the inductive step.

## The count of unused vertices

Start with two labels at $s$ and process all arcs leaving $s$ by shared trials. In each branch still requiring proof, every interior start now has a label with just that start. Process the internal arcs of the nontree components before touching any of their exits. Each such component $C$ is an original source component. No simple path from elsewhere can enter it, and a path leaving cannot return. During its internal trials no label with a start there has a start outside it.

Call a vertex active if it carries a start. Use the following order, returning to the beginning after each trial.

**First.** Process any internal arc with shared tail and any internal arc between active vertices bearing distinct labels at the two ends. Use fresh labels, even in the latter case. Thus the remaining arcs between active vertices can only link private vertices of the same label. An active vertex is private if it carries just one label.

**Second.** If some arc goes from a private vertex with a singleton label to an inactive vertex, process it by the singleton trial. The only operations increasing the size of an existing start set add a previously inactive vertex. Fresh labels added at already active vertices can never grow, because the vertex stays shared. Hence any two labels with at least two starts have disjoint start sets. This remains true also for the exclusive trials in the next step.

**Third.** Suppose some internal arc still goes from an active vertex to an inactive one. Let $I$ be the set of labels at tails of such arcs. Each has at least two starts. If $I$ consists of just one label, every such arc is exclusive to it. Indeed any path from a different label must first leave its own active class for an inactive vertex, as there is no remaining passage between different active classes and shared tails have no internal exits. This would give a second label in $I$.

If $I$ has at least two members, at least four distinct vertices of $C$ are active. There is then just one inactive vertex, say $b$. Every arc from an active vertex to $b$ is exclusive to its tail label. A path from a different label to that tail must have already visited $b$, and using the arc would repeat the vertex. Process one such arc by the exclusive rule. This is where the size bound enters.

**Last.** If no active vertex has an arc to an inactive one, discard internal arcs incident to inactive vertices, as no path from a start can use them. Remaining internal arcs between private vertices of the same label are exclusive to it. Process them with no increase in its start set. This finishes $C$. Each step removes an arc, so the order terminates in every branch.

All remaining strongly connected components have tree underlying graphs, including singleton components at the former core vertices. Choose a source component in the condensation graph after ignoring isolated vertices with no incident arcs. In a singleton component take any outgoing arc. Otherwise choose an arc from a leaf to its neighbor inside the tree. Every arc entering the leaf must come from that neighbor, so a simple path using the chosen arc begins with it. In the singleton case there is no incoming arc at all. Thus deletion, an exclusive trial or a shared trial applies. Deletions cannot create new directed cycles. This finishes the induction down to instances with no arcs.

At the outset $q=Q$, $u_i=0$, $v=R$ by integral path decomposition. Each original unit edge contributes at most one to $M$. Increase the budget to $m$ in (2) and exponentiate. The elementary bound $e^x\ge1+x$ gives the last comparison in (1). Continuity extends (1) to deterministic probabilities for $Q>0$. This completes the proof of the theorem.

## A limitation and exact examples

Six vertices allow the following situation. Two labels have start sets $\{a,a'\}$ and $\{c,c'\}$, leaving $b,d$ inactive. Each of $a,c$ has arcs to both inactive vertices and each inactive vertex has arcs back to both $a,c$. Add direct exits from $b,d$ to $t$. For example the path from $c$ through $d,a,b$ to $t$ uses the arc from $a$ to $b$. None of the four arcs into the inactive vertices is exclusive. This example shows why the counting step stops at five. It gives no violation of (1).

Run **python -B vertices.py** with Python 3.11 or later. The examples compare the full distribution from cuts of each mixed graph with the law computed by splitting undirected edges into independent orientations. They also check the integer-power form $Q(R+mQ)^m\ge(mQ)^m$. The proof for unbounded multiplicities is analytic.

The questions about flow tails come from [Gladkov, Conjectures 1.4 and 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). The logarithmic induction and the singleton exchange were developed in Yang-Guang Yang, [the cyclic component case](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-466/Feedback.md). The additional steps here are the fresh-label trial at different active labels and the use of exclusivity for a whole label. Only the first two tails are compared.
