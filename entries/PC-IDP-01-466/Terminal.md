# Two flow tails in networks of interior matching number at most two

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-466](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-466)

[Paper](Terminal.pdf) / [TeX](Terminal.tex) / [Exact tests](terminal.py) / [Output](terminal.txt)

## Statement

Take a finite network with distinct terminals $s,t$ and $m\ge1$ unit edges retained independently with arbitrary probabilities. Edges may be directed or undirected, and parallel edges are allowed. An undirected edge has one unit of capacity shared between directions. Let $K$ be the maximum integral flow from $s$ to $t$. Put $Q=\Pr(K=0)$ and $R=\Pr(K=1)$. Delete both terminals, ignore directions and drop loops and duplicate edges to form the simple interior graph.

**Theorem.** Suppose that no connected component of the interior graph contains three pairwise vertex-disjoint edges. For $Q>0$,
$$
 \frac{R}{Q}\ \ge\ m\big(Q^{-1/m}-1\big)\ \ge\ -\log Q.                 \tag{1}
$$
The first inequality is sharp at every fixed $Q$. The number of interior vertices and the edge multiplicities are unbounded.

Indeed $m$ parallel edges with retention probability $1-Q^{1/m}$ give equality in the first inequality. At $Q=0$ the corresponding tail comparison holds directly since $K\le m$ and the comparison variable then equals $m$. For $0<Q<1$ the second inequality is strict by $e^x>1+x$ for $x>0$. At Poisson mean $-\log Q$ the probability of one is $-Q\log Q$. The Poisson upper tail at two increases strictly with the positive mean, so the mean fitted at two is smaller than that fitted at one.

The hypothesis includes all graphs with at most five interior vertices. It also allows, for instance, the entire family $K_{4,n}$ with both terminals in the part of size four. The remaining graph is $K_{2,n}$. Extra edges within the two remaining hubs and arbitrary edges incident with the terminals are allowed.

We give the entire argument. The additional ingredient is a trial for an arc directly into the sink. It uses a conditional correlation inequality to account for a sole success. Applying it before processing interior arcs limits the possible obstructions to a matching of size three.

## Independent orientations

For the law of $K$, replace each undirected edge by two opposite arcs with independent states, both with the original retention probability. To see this, fix the other edges and omit the chosen one. If some minimum cut keeps both endpoints together there is no increase in either model. Otherwise all minimum cuts separate them in the same orientation. Indeed the intersection of two minimum source sides is a minimum source side, since cut capacity is submodular by summing the outgoing arc indicators. An undirected edge contributes the sum of two such indicators. Opposite orientations would give an intersection containing neither endpoint. Thus precisely one orientation controls whether all old minimum cuts rise. By integrality and the max-flow min-cut theorem the increase is zero or one, with the same law in both models. Replace the edges successively. Loops, arcs entering $s$ and arcs leaving $t$ can be discarded.

Assume for now that the probabilities lie in $(0,1)$. In a directed graph give each label $i$ a nonempty set $S_i$ of possible starts, none equal to $t$. The sets may overlap. Label $i$ succeeds if an open directed path runs from a start in $S_i$ to $t$. A feasible pair consists of two arc-disjoint successful paths with different labels. Write $q$ for the probability of no successes, $u_i$ for sole success of $i$, and $v$ for at least two successes with no feasible pair. In particular $q>0$ since all arcs may be absent.

Write $S=\bigcup_i S_i$ and let $n_{ab}$ count arcs from $a$ to $b$. Define
$$
 M=\sum_{\{a,b\}}\max\{n_{ab}\mathbf1_{b\notin S}, n_{ba}\mathbf1_{a\notin S}\},
 \qquad h_M(x)=M\log(1+x/M).
$$
Put $h_0(0)=0$. For the label systems constructed below we prove by backward induction
$$
 -\log q\le\sum_i\log(1+u_i/q)+h_M(v/q).                              \tag{2}
$$
When $M=0$ there is no arc into $t$, so $q=1$. By concavity of the logarithm, padding a list of equal nonnegative entries with a zero shows that $h_M$ increases with $M$. More generally
$$
 h_{M-1}(x)+\log(1+y)\le h_M(x+y)                                     \tag{3}
$$
for $M\ge1$ and $x,y\ge0$, requiring $x=0$ when $M=1$.

## A conditional reachability inequality

Work in any residual digraph with independent arcs. Fix a label $i$ and a vertex $a\in S_i$. Put $X=\bigcup_{j\ne i}S_j$. Let $A$ be the event that $X$ does not reach $t$, $B$ that $S_i$ reaches $t$, and $D$ that $X$ does not reach $a$. Reachability includes paths of length zero. We need
$$
 \Pr(A B D)\Pr(A B^c)\ \ge\ \Pr(A B^c D)\Pr(A B).                     \tag{4}
$$
This is equivalent to nonnegative covariance of $\mathbf1_B,\mathbf1_D$ given $A$. The conditional positive association used here is the vertex-set case of van den Berg, Haggstrom and Kahn, Theorem 3.2, applied in the reversed digraph. We include a proof to specify both the conditioning and the direction of the inequality.

Write $W$ for the set of vertices reaching $t$, and $Z$ for the set reached from $X$. Given $W=w$, all arcs entering $w$ are closed, and every vertex of $w$ reaches $t$ inside $w$. These two requirements characterize $W=w$. Consequently arcs induced by the complement retain their independent laws. Under $A$, the set $w$ avoids $X$, and the conditional distribution of $Z$ given $W=w$ is ordinary reachability from $X$ on the complement of $w$. Conversely, given $Z=z$, all arcs leaving $z$ are closed and $z$ is reached internally from $X$. Under $A$ the conditional distribution of $W$ is backward reachability from $t$ on the complement of $z$.

Starting with $W=\{t\}$, draw $Z$ by the first rule and then redraw $W$ by the second. Repeat with fresh independent states. The conditional law of $W$ given $A$ is stationary by the two conditional descriptions. Couple all initial states by using the same random states on the whole graph at each draw before restricting to an induced subgraph. Whenever every arc is closed at the backward draw, all chains reset to $\{t\}$. This happens independently with fixed positive probability, proving convergence to the stationary law.

At every finite time $W$ increases with the closed indicators in the forward draws and with the open indicators in the backward draws. Indeed increasing $W$ shrinks the available graph for $Z$, and decreasing $Z$ expands the graph for the next $W$. Independent binary variables are positively associated. This follows by conditioning on one coordinate and using induction for the conditional covariances, since the two conditional expectations are increasing functions of that coordinate. Taking the limit shows that the conditional law of $W$ is positively associated.

Now $\mathbf1_B=\mathbf1_{W\cap S_i\ne\varnothing}$ increases with $W$. So does $\Pr(D\mid W,A)$, since the forward draw in the smaller complement is less likely to reach $a$. This remains true when $a$ is removed from the complement. Association gives (4) by conditional expectation. If $a\in X$ then $D$ is empty and (4) still holds.

## A terminal trial

Process an arc $e=(a,t)$ with $a\in S_i$ and retention probability $p$. Delete it to obtain the smaller graph with unchanged starts. Use subscript zero for its data, put $u_0=u_{i,0}$, and evaluate $A,B,D$ there. Set
$$
 f=\Pr(AB^cD),\qquad g=\Pr(ABD).
$$
Then $q_0=\Pr(AB^c)$, $u_0=\Pr(AB)$ and $gq_0\ge fu_0$ by (4). When $e$ is open, $i$ succeeds. It is the sole successful label exactly on $AD$. On $AB^cD^c$ multiple labels succeed, but all successful paths need $e$. Therefore, with $U=(1-p)u_0$,
$$
 \begin{aligned}
 q&=(1-p)q_0, & u_i&=U+p(f+g),\\
 u_j&=(1-p)u_{j,0}\quad(j\ne i),&
 v&\ge(1-p)v_0+p(q_0-f).
 \end{aligned}
$$
The smaller graph has budget $M-1$ since $a$ is a start and $t$ is not. The exact difference
$$
 \begin{aligned}
 &(q+u_i)(q+p(q_0-f))-(q+U)(q+p q_0)\\
 &\hspace{10mm}=p(1-p)(gq_0-fu_0)+p^2(f+g)(q_0-f)\ge0
 \end{aligned}                                                       \tag{5}
$$
is the required correction. Add $\log(q_0/q)=\log(1+p q_0/q)$ to the smaller inequality. By (5), after combining with $\log(1+U/q)$, this costs at most the term for $i$ and $\log(1+p(q_0-f)/q)$. Absorb the latter by (3) with $x=v_0/q_0$. The other label ratios are unchanged, proving (2). This trial makes no assumption on the number of starts or on the cycles of the graph.

## Interior trials

Choose $e=(a,b)$ with $a\in S$ and $b\ne t$. Both smaller instances delete $e$. Branch zero leaves the starts unchanged. Branch one, used with probability $p$ for an open arc, changes the starts as specified below. Each branch has budget at most $N=M-\mathbf1_{b\notin S}$. The opposite count on this pair is suppressed because $a\in S$, and extra starts only reduce the budget.

For any branch quantity $x$ put $\bar x=(1-p)x_0+px_1$. We represent the no-success event exactly, so $q=\bar q$. With $\omega_0=(1-p)q_0/q$ and $\omega_1=p q_1/q$,
$$
 -\log q=\sum_j\omega_j(-\log q_j)+\sum_j\omega_j\log(q_j/q),
 \qquad \sum_j\omega_j x_j/q_j=\bar x/q .
$$
Apply (2) in both branches with common budget $N$ and average with these weights. Concavity bounds the averaged logarithms and $h_N$ by their values on the averaged ratios. When $N=0$ both branch values of $v$ vanish. We specify which logarithm to combine first with the correction, the second sum above.

**Fresh label.** If two labels start at $a$, or there are different labels at $a$ and $b$, put a fresh label at $b$. A fresh success implies at least two old successes in the open graph. If the fresh label fails the old successes are unchanged. A feasible pair in the open graph gives a pair in branch one, by shortening a path using $e$ to its suffix and giving it the fresh label. Thus old sole successes in branch one stay sole and multiple successes without a pair stay in that class. Sole fresh success has probability $d=q_0-q_1$ in branch one. It forces every successful path in the open graph to use $e$, so $v\ge\bar v+pd$ and $u_i\ge\bar u_i$ for old labels. The fresh term with the correction gives
$$
 \omega_1\log(1+d/q_1)+\sum_j\omega_j\log(q_j/q)=\log(1+pd/q).
$$
If $b\in S$ then $d=0$. Otherwise (3) absorbs this term.

**Private tail.** Suppose that just $i$ starts at $a$, that $b$ is inactive, meaning $b\notin S$, and that at least one of the following holds. Either no simple path from another label to $t$ uses $e$, or every path of $i$ to $t$ visits $a$. In branch one add $b$ to $S_i$. Every success in this branch persists when $e$ is open by prefixing $e$ when needed. Any additional success in the open graph implies a branch-one success of $i$ by taking the suffix. A path of $i$ using $e$ likewise shortens to one starting at $b$.

A feasible pair in the open graph still gives a pair in branch one. If a path uses $e$, give its suffix to $i$. The only conflict arises if it belonged to a different label and the other path belonged to $i$. The first hypothesis rules this out. Under the second hypothesis the other path visits $a$. Join the prefix of the first path ending at $a$ to the part of the other path from $a$ to $t$, retaining the first label. Erase cycles. The new path avoids all arcs of the suffix assigned to $i$, as the original paths were simple and arc-disjoint.

Other labels have identical successes in the two smaller instances. Hence $q_j+u_{i,j}=q+\bar u_i$ and the correction with the two terms for $i$ gives $\log(1+\bar u_i/q)$. Sole successes of a different label persist since any additional success would require $i$ to succeed already in branch one. A sole success of $i$ that becomes multiple contributes to $v$ by the pair implication. Writing $\delta$ for the probability of this change times $p$, we get $u_i=\bar u_i-\delta$, $u_k=\bar u_k$ for $k\ne i$, and $v\ge\bar v+\delta$. Bound the combined logarithm by $\log(1+u_i/q)+\log(1+\delta/q)$. Since $b$ was inactive, (3) absorbs the second term. These two trials prove the induction step in all stated cases.

## Why the matching condition suffices

Start with two labels at $s$. Process all arcs leaving $s$, using the terminal trial for direct arcs to $t$ and fresh labels otherwise. The original labels now have no outgoing arcs. Every new label starts at one interior vertex. Since the components of the interior graph have no arcs between them, any label with starts in one component stays there. Work in one component at a time. Repeat the following choices from the beginning after every trial.

First process any arc from an active vertex to $t$. Then process any interior arc with a shared tail or with different labels at its two ends by the fresh rule. When neither choice applies, every active vertex with an outgoing arc is private, and every arc between active vertices with an outgoing continuation stays within a single private label. In fact every remaining arc between active vertices joins private vertices of the same label.

An exit will mean an arc from an active vertex to an inactive one inside this component. If there are none, no start in the component can reach $t$. Discard the remaining arcs there. If just one label has exits, no simple path from another label to $t$ can use one of them. Indeed that path would need its own first exit to leave its active class. The private trial applies. If a label has just one distinct exit tail, every successful path from it must pass that tail, so again the private trial applies.

Suppose now that at least two labels have exits, each with at least two exit tails. Every label in this component has a connected start set in the original simple interior graph. It began at one vertex and grew only by adding a neighbor. Furthermore any two labels which have grown have disjoint start sets. Growth is always to an inactive vertex. A fresh label placed at an already active vertex cannot grow, because that vertex stays shared. No start is ever removed.

Take two labels with exits and let their disjoint start sets be $U,V$. Each contains an original edge. If $U$ has at least three vertices, some original edge inside $U$ avoids one of its two distinct exit tails. Otherwise every edge inside $U$ would join those two tails, contradicting connectivity. The avoiding edge, an exit from the avoided tail and an edge of $V$ give a matching of size three. Thus $U$ consists of precisely two vertices, both exit tails.

Moreover, there is just one inactive neighbor of $U$ in the original simple graph. Both vertices of $U$ have inactive neighbors. If their combined neighbor set among inactive vertices had size at least two, one could choose different neighbors for them, giving two disjoint edges and a third inside $V$. Let $b$ be the unique such neighbor. A simple path from a different label using an exit from $U$ must already have visited $b$ to enter $U$. Indeed a shared start in $U$ cannot have any outgoing arc, and there is no remaining entry from an active vertex outside $U$. Using the exit would repeat $b$. Thus every exit of $U$ satisfies the first private hypothesis.

Every step removes at least one arc, so (2) follows by backward induction from the empty graph. Initially $q=Q$, $u_i=0$ and $v=R$ by integral path decomposition. Each original edge contributes at most one to $M$, even after splitting an undirected edge. Increasing the budget to $m$ and exponentiating proves the first bound of (1). The second follows from $e^x\ge1+x$. Continuity in the retention probabilities extends the result to deterministic states for $Q>0$. This completes the proof of the theorem.

## A boundary of the argument and exact tests

The terminal trial cannot simply be applied at an internal neighbor. With one old label at $a$, take open arcs $b\to a$ and $a\to t$. A fresh label at $b$ gives two successes with a shared bottleneck. Replacing that label by the open arc $a\to b$ leaves only one successful label. Counting the former multiple-success mass as well as the latter sole success would double count. In the terminal trial the fresh path at $t$ has length zero and competes for no arcs.

Run **python -B terminal.py** in this directory with Python 3.11 or later and assertions enabled. All tests use integers. Each available arc has odds $1+((7a+11b)\bmod 5)$ for vertex numbers $a,b$, except that the trial arc has probability $1/3$. For three nonsink vertices the program selects a tail, a start set containing it and an arbitrary set of other starts. The latter set is treated as one competing label when nonempty. It enumerates the states of the eight remaining arcs, then sums their integer weights over every subgraph by the subset zeta transform. It checks (4) and (5) on 24576 laws. The conditional covariance is strictly positive in 1152 cases. In the cut calculation a label contributes one unit if any of its starts lies outside the source side, by adding one supply arc per label and unrestricted links to its starts.

The program also checks the integer inequality $Q(mQ+R)^m\ge(mQ)^m$ on all 8191 nonempty supports of the five-vertex directed model with three interior vertices, allowing every arc except loops, entrances to the source and exits from the sink. It checks the neighbor argument on all 7945 simple six-vertex graphs without a perfect matching and obtains the full flow law of an undirected $K_{4,4}$ by minimizing over cuts for all 65536 edge states. These finite checks are independent of the induction for arbitrary sizes.

## Sources and scope

The tail questions are due to [Nikita Gladkov, Conjectures 1.4 and 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). The conditional association theorem and the resampling method are due to [J. van den Berg, O. Haggstrom and J. Kahn, Sections 2 and 3](https://arxiv.org/pdf/math/0408176#page=16). The use here is Theorem 3.2 on a reversed graph, followed by conditioning on a vertex set. We do not assume positive association for two forward clusters conditioned only on disconnection.

The logarithmic induction and the count for small components are related to Yang-Guang Yang, [the five-vertex argument](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-466/Five-vertices.md). The terminal estimate (5), the private trial through a compulsory vertex and the matching argument give the extension here. The result compares the first two tails. It does not provide all successive tail comparisons or settle the conjectures for unrestricted graphs. No claim of priority is made.
