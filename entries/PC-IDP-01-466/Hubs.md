# The first binomial flow comparison on the interior graph and its 2-core

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-466](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-466)

[Paper](Hubs.pdf) / [TeX](Hubs.tex) / [Exact tests](bundles.py) / [Output](bundles.txt)

## Statement

Take a finite network with distinct terminals $s,t$ and $m\ge 1$ unit edges, retained independently with arbitrary probabilities. Edges can be directed or undirected. Write $Q=\Pr(K=0)$ and $R=\Pr(K=1)$ for the maximum integral flow $K$ from $s$ to $t$. An undirected edge has one unit of capacity shared between the two directions.

Delete both terminals, drop loops, and ignore orientations and repeated edges. A hub set in a connected component of this simple interior graph is a vertex cover of size at most three. All other vertices in that component will be called exterior vertices. The choice of cover may differ between components.

**Theorem.** If each component has a hub set, then for $Q>0$,
$$
 \frac{R}{Q}\ge m\big(Q^{-1/m}-1\big)\ge-\log Q.                       \tag{1}
$$
Parallel arcs and undirected parallel edges are allowed with no restriction on their multiplicities. In particular the interior may be $K_{3,n}$ with arbitrary edge multiplicities, with arbitrary edges at $s$ and $t$. For $n\ge3$ this includes cases of interior matching number three. The terminals themselves are outside the cover condition. We also prove (1) when each component either has a hub set or contains no two vertex-disjoint paths each joining two vertices of interior degree at least three.

For $0<Q<1$, (1) says that at threshold two the flow has upper tail at most that of a binomial variable with $m$ trials and failure probability $Q^{1/m}$ per trial. Indeed the two laws have equal mass at zero, and (1) compares their masses at one. The corresponding Poisson variable has mean $-\log Q$. For $Q=0$ the binomial comparison follows from $K\le m$. Equal parallel edges from $s$ to $t$ attain the first bound.

The proof uses the order in which the arcs are processed. When two labels first have several possible exit tails, the most recent growth leaves one label with exactly two such tails. The cover condition forces a path using a particular exit from that label to pass through both tails if it starts under another label. The argument uses the vertices of this path and is unaffected by parallel copies of its arcs.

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

**Private tail.** Suppose that just $i$ starts at $a$, that $b$ is inactive, meaning $b\notin S$, and that at least one of the following holds. Either no simple path from another label to $t$ uses $e$, or for every arc-disjoint pair of simple paths to $t$ in which the first starts under another label and uses $e$ and the second starts under $i$, the first path up to and including $a$ meets the second path. This includes the case in which every successful path of $i$ visits $a$. In branch one add $b$ to $S_i$. Every success in this branch persists when $e$ is open by prefixing $e$ when needed. Any additional success in the open graph implies a branch-one success of $i$ by taking the suffix. A path of $i$ using $e$ likewise shortens to one starting at $b$.

A feasible pair in the open graph still gives a pair in branch one. If a path uses $e$, give its suffix to $i$. The only conflict arises if it belonged to a different label and the other path belonged to $i$. The first hypothesis rules this out. Under the second hypothesis choose a common vertex $w$ of the first path up to $a$ and the other path. Join the prefix of the first path ending at $w$ to the part of the other path from $w$ to $t$, retaining the first label. Erase cycles. The new path avoids all arcs of the suffix assigned to $i$, as the original paths were simple and arc-disjoint.

Other labels have identical successes in the two smaller instances. Hence $q_j+u_{i,j}=q+\bar u_i$ and the correction with the two terms for $i$ gives $\log(1+\bar u_i/q)$. Sole successes of a different label persist since any additional success would require $i$ to succeed already in branch one. A sole success of $i$ that becomes multiple contributes to $v$ by the pair implication. Writing $\delta$ for the probability of this change times $p$, we get $u_i=\bar u_i-\delta$, $u_k=\bar u_k$ for $k\ne i$, and $v\ge\bar v+\delta$. Bound the combined logarithm by $\log(1+u_i/q)+\log(1+\delta/q)$. Since $b$ was inactive, (3) absorbs the second term. These two trials prove the induction step in all stated cases.

## Ordering the exits

Start with two labels at $s$. Process all arcs leaving $s$, using the terminal trial for direct arcs to $t$ and the fresh rule otherwise. The original labels then have no outgoing arcs. Each new label starts at one interior vertex. Since different interior components have no arcs between them, each such label stays in one component. Treat the components one at a time. The quantities in (2) always refer to the entire residual network.

A vertex is active when it belongs to some start set. Start sets never shrink. Each label inside a component has a connected start set in the original simple interior graph, since its private growth adds a neighbor. Two labels that have grown have disjoint start sets. Indeed a new vertex under private growth was previously inactive. A fresh label born at an active vertex stays at that shared vertex forever, because private growth needs a private tail. A fresh label born at an inactive vertex begins disjointly from the other labels.

Before making any private trial, process arcs from active vertices to $t$ and arcs with a shared tail or with different labels at the two ends, using the terminal and fresh rules respectively. Repeat these steps as long as they apply, including after a private trial. A residual arc between active vertices must then join private vertices of the same label. Shared vertices have no outgoing arcs.

An exit is a remaining arc from an active vertex to an inactive vertex of this component. Let $D_i$ be the set of its distinct tails carrying label $i$, counted without multiplicity. Any simple path of label $i$ to $t$ has to visit $D_i$ before it first leaves the active vertices, since it cannot change labels before leaving. If there are no exits, discard the remaining component arcs. This changes no success or feasible pair and can only lower the budget.

When two labels have at least two distinct exit tails each, give this situation priority and follow the rule in the next section. Otherwise, if any $D_i$ has exactly one member, choose an exit there. Every successful path of $i$ visits this tail, so the second private hypothesis holds. The only remaining nonempty case has just one label with exits. No different label can have a simple path to $t$ using one of these exits, since it would first need an exit of its own. Use the first private hypothesis.

## The first time two labels have several exit tails

If two labels each have at least two distinct exit tails, both have grown. Each of their disjoint connected start sets contains an edge of the original interior and hence a hub. At least one hub is inactive. If all hubs were active, every exit tail would itself be a hub, since an exterior vertex has only hub neighbors. Four distinct tails would then require four hubs. Consequently there are exactly two active hubs and exactly one inactive hub $c$. The two labels have one active hub each, and there is no third grown label.

We claim that when this situation first arises, one of the two labels has precisely two exit tails, namely its hub $a$ and an exterior vertex $x$. Denote this label by $i$. To prove the claim, follow a branch from its initial singleton labels. Deleting arcs and activating vertices can only remove exit tails from an unchanged label. The birth of a new label gives at most one tail to that label. A private growth adds at most one new tail to the growing label, namely the new vertex. No other label acquires a new tail. These statements hold also while processing the terminal and fresh trials, even if an intermediate vertex is shared.

Thus the first occurrence of two labels with multiple tails requires private growth of a label with exactly one tail. In fact we need only compare successive states after processing all terminal and fresh trials. With one private step between two such states, the same monotonicity applies to every unchanged label. The growing label now has two tails. They are the tail of the chosen exit and its previously inactive head, so they are adjacent in the original graph. They cannot both be exterior. Since the label has just one hub, they are $a,x$ as claimed. The priority rule applies even when further labels have a single exit tail.

Every exit from $x$ goes to $c$. Consider a simple path from another label using one specified arc $x\to c$. It cannot start at $x$ since $x$ is private. The predecessor of $x$ must be a hub. It cannot be $c$ by simplicity. It cannot be the other active hub, since an arc from that hub to $x$ would already have been processed by the fresh rule. Hence the path visits $a$ and $x$ before the specified exit. Every path of $i$ to $t$ visits at least one of these two vertices. The second private hypothesis therefore holds. This proof permits any number of arcs from $a$ to $x$.

If the chosen exit is closed, only that arc is deleted. If both labels still have multiple tails, the same argument applies to any surviving copy. If the exit is open, the trial activates $c$, leaving no possibility of two labels with multiple exit tails. If instead at most one label retains multiple tails, the next first occurrence of two is governed by the same growth argument. This proves by induction along every branch that the procedure always has an admissible step.

Every step either deletes an arc or finishes a component. Backward induction proves (2) from the empty network. Initially the two identical labels at $s$ have no sole successes. By integral path decomposition a feasible pair exists exactly when $K\ge2$. Thus $q=Q$ and $v=R$. The initial budget is at most $m$ since an undirected edge contributes one arc to each direction and the budget takes their maximum for each pair of endpoints. Increasing the budget to $m$ and exponentiating proves (1), using $e^x\ge1+x$ for the second comparison. The probabilities $Q,R$ depend polynomially on retention probabilities, so continuity gives the result also for deterministic coordinates whenever $Q>0$. This completes the proof of the theorem.

## A second criterion using vertices of degree at least three

There is a different class of components on which (1) holds. In the original simple interior graph, call a vertex a branch vertex if it has at least three distinct interior neighbours. Suppose a component contains no two vertex-disjoint paths each joining two distinct branch vertices. This condition holds, for example, if the component has at most three branch vertices. There is no bound on the lengths of paths, the degrees of the terminals, or the number of parallel copies. Components satisfying this condition can be mixed with components having a hub set.

**Proof.** Use (2) and the same priority for terminal and fresh trials. In a component satisfying the path condition, use the following rule for the private trials instead of the three-hub rule. Retain the definitions of active vertices and $D_i$. At a state ready for a private trial, call a label eligible if its start set contains at most one branch vertex. We maintain this invariant for every eligible label with two or more exit tails.

Its only exit tails are $a,x$, joined by a simple path in its start set. All internal vertices of the path and the endpoint $x$ have degree at most two in the original simple interior. Only the endpoint $a$ may be a branch vertex.

The invariant holds initially since all interior labels begin as singletons. If there is an eligible label with exits, choose one. For a single tail use any exit there. For two tails choose an exit $x\to b$ at the endpoint of degree at most two specified by the invariant. Here $b$ is inactive. Consider a simple path from another label to $t$ that uses this exit. Every vertex on the path from $a$ to $x$ in the invariant is active. A shared start has no outgoing arc, so the foreign path cannot start under its own label at a vertex of this segment and then leave that vertex. Nor can it enter via $s$ or $t$ because source arcs have been processed and a path ends at $t$.

Read the foreign path backwards from $x$. Its predecessor cannot be $b$ by simplicity. The only other possible interior neighbour is the preceding vertex of the segment. At each internal vertex the two neighbours on the segment exhaust all interior neighbours. Continuing backwards forces a visit to $a$. This reasoning uses adjacency only in the original graph. A missing arc can prevent the foreign path from existing but cannot supply it with a different predecessor. Every path of the chosen label to $t$ meets $a$ or $x$ since those are its only exit tails. This proves the second private hypothesis.

If no eligible label has an exit, at most one label can have exits. Indeed two ineligible labels with exits would both have grown. Their disjoint connected start sets would each contain a path joining two branch vertices. The first private hypothesis therefore applies when an exit is needed, as in the single-label case above.

It remains to justify preservation of the invariant. Start sets grow, so an ineligible label cannot become eligible. An unchanged label can only lose tails, and any fresh label begins with at most one tail. A closed trial consequently preserves the invariant. For an open private trial that takes a single tail to two tails, the old tail and the newly activated vertex are adjacent. If the enlarged label is eligible, at least one of them has degree at most two. Use the one-edge segment with that endpoint as $x$.

For growth from two tails, $x$ has as neighbours only its predecessor on the segment and the new active vertex $b$. It loses all exits, even if there are further copies of the arc to $b$. The only possible new tail is $b$. If two tails remain and the label is eligible, they are $a,b$, with the segment extended through $x$ to $b$. Reverse this segment if $b$ is a branch vertex, since in that case $a$ has degree at most two. Processing additional terminal and fresh trials cannot add tails to this label. This proves the invariant at every private trial. The finite induction proving (2) now gives (1) for this class of components as well.

The path condition can be checked on a smaller simple graph. Join two branch vertices if the original interior contains a path between them whose internal vertices have degree at most two. A pair of disjoint paths in the original test gives disjoint edges by taking consecutive branch vertices along each path. Conversely, two such edges with four different endpoints have disjoint realizing paths. If they shared an internal vertex of degree two, both paths would follow the same two directions up to the first branch vertices, forcing the same endpoints. Thus it suffices to exclude a matching of size two in the smaller graph.

For example, take any number $r\ge3$ of disjoint triangles and add a central vertex joined to one vertex in each triangle. The smaller graph is a star, yet a vertex cover of the interior has at least $2r$ vertices. Arbitrary edges to the two terminals are allowed. In the other direction, $K_{3,3}$ has a three-vertex cover and has two disjoint edges joining branch vertices. The criteria therefore give different families.

## Reducing the simple interior graph to its 2-core

In the setting of (1), delete vertices of degree zero or one from the simple interior until all remaining vertices have degree at least two. The result is its 2-core. Degree counts distinct interior neighbours throughout. Vertices in a deleted tree may have arbitrary incident terminal edges. For each surviving vertex $b$, let $B_b$ contain $b$ and all deleted branches attached to it. Indeed a cycle survives deletion, as does a path between two core vertices. Thus the part outside the core is a forest attached at most once per tree. Write $c_b$ for the maximum flow from $b$ to $t$ in the original network restricted to $B_b\cup\{t\}$ with all edges present. Include the direct edges from $b$ to $t$.

**Theorem.** Inequality (1) holds if every connected component of the 2-core satisfies at least one of the following conditions.

1. It has a vertex cover of size at most three.
2. There are no two vertex-disjoint paths each joining two distinct vertices of degree at least three in that component.
3. It has at most six vertices. In the case of six vertices exclude the following configuration as a subgraph, allowing extra edges. Two vertices $b,d$ have $c_b,c_d\ge2$. The other four vertices split into two pairs $A,B$, each adjacent internally in the simple graph. In the original network, with undirected edges represented in both directions, every arc in $A\to b$, $b\to B$, $B\to d$ and $d\to A$ is present. An arrow to or from a pair requires the corresponding arc for both members of the pair.

It suffices that the test hold in one direction. One may first interchange $s,t$ and reverse all directed edges, since reversing every path preserves the flow value in every state. In particular (1) holds on every simple undirected network with at most eight vertices. If six core vertices survive on such a network, there are no deleted branches and $c_b\le1$ for each of the six.

### Combining independent capacities

A terminal capacity $L$ consists of a random nonnegative integer number of parallel units from one vertex to $t$. Its positive indicator is one Bernoulli variable for questions of reachability. For pairs of paths we count its units separately. Assume independence between distinct capacities and all other arcs. Write $z=\Pr(L=0)>0$, $r=\Pr(L=1)$. Say it has budget $n\ge1$ if
$$
 -\log z\le h_n(r/z).
$$
A zero capacity may be omitted. A unit Bernoulli variable has budget one. Independent sums have the sum of the budgets, since zero masses multiply, the ratios $r/z$ add, and concavity gives $h_i(x)+h_j(y)\le h_{i+j}(x+y)$.

The minimum of two independent capacities has budget the larger of their budgets. To prove this, increase both budgets to their maximum $n$. Put $x=\Pr(L\ge1)$. With $H\sim\mathrm{Bin}(n,p)$ write $T_j(p)=\Pr(H\ge j)$ and define $g(T_1(p))=T_2(p)$. The budget inequality is equivalent to $\Pr(L\ge2)\le g(x)$. Independence reduces the assertion to $g(xy)\ge g(x)g(y)$. For $n=1$ this is immediate. For $n\ge2$ and $0<p<1$ let $e^{-u}=T_1(p)$ and $F(u)=-\log g(e^{-u})$. Direct differentiation gives
$$
 F'(u)=(n-1)\frac{p}{1-p}\frac{T_1(p)}{T_2(p)}.
$$
The ratio $T_2(p)/T_1(p)$ is $p/(1-p)$ times the conditional mean of $(n-H)/(H+1)$ given $H\ge1$, by shifting the sum of binomial masses by one. The conditional mean decreases as $p$ increases. Indeed the likelihood ratio for a larger parameter is increasing in $H$, and its covariance with a decreasing function is nonpositive by averaging differences over two independent copies. Thus $F'(u)$ decreases as $u$ increases. The continuous extension at zero has $F(0)=0$. Concavity applied separately at $u,v$ on $[0,u+v]$ gives $F(u)+F(v)\ge F(u+v)$. This proves the claimed inequality, including endpoints by continuity.

### A terminal trial for a random number of units

Use the starts, $q,u_i,v$ and (2) as above. In $M$, count each terminal capacity by its budget instead of counting individual arcs to $t$. Initially use the sum of the individual unit capacities at each vertex, with their summed budgets. The two interior trials still apply. The reachability events use just the positive indicators, and the path exchanges are valid for each fixed number of terminal units. Conditional association in (4) therefore uses independent indicators, with all-closed probability positive under the interior probability assumption.

At an active vertex $a\in S_i$ remove the entire terminal capacity of budget $n$. Use subscript zero for the smaller instance. Define $f,g$ by the terminal trial preceding (5), now in that smaller instance, and let $\alpha=f/q_0$. With $p=1-z$,
$$
 \begin{aligned}
 q&=zq_0,& u_i&=z u_{i,0}+p(f+g),\\
 u_j&=z u_{j,0}\quad(j\ne i),& v&\ge z v_0+r(q_0-f).
 \end{aligned}
$$
The last contribution uses exactly one unit and no success in the smaller graph, with another label able to reach $a$. Every successful path then requires this single unit. With more units this need not be true. From $gq_0\ge f u_{i,0}$ the increase in the logarithm for $i$ is at least $\log(1+p\alpha/z)$. After including the budget for $v$, the gain in the right side of (2) is at least
$$
 \log(1+p\alpha/z)+h_n\big(r(1-\alpha)/z\big).
$$
Here we used the same concavity estimate for adding budgets, with $h_0(0)=0$ if no other budget remains. This expression is concave in $\alpha$. Its values at zero and one are at least $-\log z$, by the capacity inequality and $p+z=1$. The left side of (2) increases by exactly $-\log z$. This proves the terminal trial.

### Processing the deleted trees

Use the independent orientations and process the arcs leaving $s$ as in the proof of (2). A direct bundle to $t$ uses the terminal trial. After this step all interior labels have one start each. Use a leaf deletion order of the simple interior graph, before processing any arcs between surviving core vertices. Maintain the property that each remaining interior label has one start after each vertex deletion. Labels left without a start may be removed since they never succeed.

Let $x$ be next, with at most one remaining neighbour $a$. If $x$ is inactive, a simple path from a start that uses $x$ must enter from $a$ and end via the terminal capacity $L_x$. It cannot return to $a$. Let $J$ be the number of open arcs from $a$ to $x$. Delete $x$ and add $\min(J,L_x)$ to the terminal capacity at $a$. This preserves every individual success and every feasible pair. The terminal units supplied by this addition can be lifted to distinct incoming arcs and distinct units at $x$, and collapsing the final two arcs gives the converse. Independence holds since the collapsed variables no longer occur elsewhere. The contribution to the budget from the pair $a,x$ was at least the number of arcs from $a$ to $x$, because $x$ was inactive. Together with the budget at $x$ this pays for the new summand by the minimum rule. Zero summands can be discarded. With no neighbour the inactive vertex is irrelevant.

If $x$ is active, apply the terminal trial there first. In the smaller graph $x$ has only arcs to or from $a$. Process arcs $x\to a$ by the fresh rule whenever the tail is shared or different labels occur at the two ends. If $x$ is private and $a$ inactive, a private trial applies since no simple path from another label can pass through $x$ and return to $a$. If both endpoints are private with the same label, any successful path using $x\to a$ must start at $x$ and can be shortened to start at $a$ under that label. This also preserves arc-disjointness. Discard this arc. Once there are no such arcs left, $x$ cannot occur on a successful path. Remove it, its incident arcs and its occurrences as a start. When there is no neighbour just remove $x$ after the terminal trial. Only a label starting at $x$ could have grown, and its only possible new vertex was $a$. Thus every surviving interior label is again a singleton.

Every terminal capacity left at a core vertex $b$ is at most $c_b$ in every state. Indeed each unit can be expanded back through deleted branches by the same lifting procedure, using distinct physical edges directed away from $b$ along the tree. Opposite orientations of one undirected edge are never both needed in this expansion. Distinct summands use disjoint branches. An active leaf removal discards its capacity in the smaller instance and contributes no units to this bound.

### The remaining six-vertex case

At this point the induction restarts on the core with singleton start sets. The disjointness argument for grown labels is needed only from this point on. For the first two component conditions, use the corresponding order already proved, with the terminal trial for capacities. For the third, process active terminal capacities and fresh trials first as before. A single exit tail for any label gives a private trial. If just one label has exits, an exit of that label is usable. Otherwise at least two labels have at least two exit tails each. They have grown and have disjoint connected start sets. Thus at least four vertices are active. With just one inactive vertex any foreign path using a specified exit would have to visit its head before reaching the exit tail, which is impossible for a simple path.

Only two inactive vertices $b,d$ remain to be considered. The other four vertices consist of two pairs of adjacent starts, one pair per grown label, each vertex an exit tail. They are all private because shared vertices have no outgoing arcs after fresh trials. Suppose that every exit fails the private hypotheses. For a specified exit $x\to b$, let $y$ be the other start of the same label. There must be a simple foreign path using this exit and an arc-disjoint companion from that label avoiding the foreign prefix through $x$. The companion must start at $y$, so the prefix cannot contain $y$. Before entering $x$ the foreign path must therefore come from $d$. It cannot come from the other active pair because arcs between different labels have been processed, and it cannot already have visited $b$. In particular $x$ has both $b$ and $d$ as neighbours. The argument applies to each tail with the roles of $b,d$ interchanged when needed.

Only inactive vertices can still have terminal units in this component. Neither path can finish via $d$, since the foreign path has already used $d$ before $x$, and the companion avoids that prefix. Both must finish via $b$, forcing $c_b\ge2$. Moreover there must be an exit to $d$ from the other pair, because the foreign path had to leave it before visiting $d$ and could not visit $b$ first. Applying the same reasoning to that exit forces $c_d\ge2$. For the directions, call the pair of $x$ the pair $A$. The companion from $y$ has to reach $b$. It avoids $x$ and $d$, and no arc joins different active pairs, so its first arc is $y\to b$. Applying the blocked-exit argument to both members of $A$ forces both arcs from $d$ to $A$. There is an exit to $d$ from the other pair $B$. Applying the same argument with $d$ in place of $b$ forces both exits from $B$ to $d$ and both arcs from $b$ to $B$. These necessary arcs were present before the trials, which never insert interior arcs. This is the excluded configuration. Hence some private trial is available. Deletion of arcs or completion of a component at each step makes the induction finite.

This proves (2) with initial budget at most the original number of edges, and hence (1). Take limits in the original retention probabilities to include deterministic edges. The all-present capacities used in the hypothesis do not depend on those probabilities.

The result concerns threshold two only. For example a complete simple interior on six vertices with a single sink edge at each vertex satisfies the new size condition, but has vertex cover number five and three disjoint edges joining branch vertices. A cycle with one pendant edge at each vertex illustrates why one should compute branch degrees after deleting the trees.

### Exact checks for the reduction

Run **python -B core_trials.py** in this directory using Python 3.11 or later with assertions enabled. Compare the output with **core_trials.txt**. The program uses only the standard library. It compares the first two masses for 2,205 independent binomial pairs with trial counts $1\le k\le n\le9$ and probabilities among $1/8,\ldots,7/8$. It checks the terminal gain at the eleven values $0,1/10,\ldots,1$ by clearing positive denominators after exponentiation.

For the six-vertex test, fix the two active pairs and allow every directed support between active and inactive vertices with at least one exit per tail. Include both directions within each pair and between the two inactive vertices. For the support test the number of terminal units at each inactive endpoint is capped at two, since the witness uses only two paths. For every exit $x\to b$ the program lists simple foreign paths and disjoint companions avoiding the prefix through $x$. It compares this search with the necessary incidences found above. More explicitly, $b$ must have two units, the other inactive vertex $d$ must send an arc to $x$, the partner $y$ of $x$ must have an exit to $b$, and a start of the other pair must have an exit to $d$. These conditions suffice by taking the foreign path through $d,x,b$ in order and the companion through $y,b$, with distinct final units. The search and the incidence test agree on all 186,624 patterns. Exactly 33 block every private trial, all containing the stated configuration. Such a pattern need not occur under a particular ordering and does not imply failure of the probability inequality.

For the general Poisson question see [Nikita Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). The proof uses the conditional association and the two interior trials proved in this paper. The minimum argument is the first-threshold case of the calculation for independent routes in the [accompanying manuscript](proof.md). No priority claim is made.

## Exact finite checks and attribution

To verify the examples independently, consider three hubs and three exterior vertices. Separate the source from the sink in all $64$ ways on the six interior vertices. Record a pair of bit masks $(Z_0,Z_1)$ for cuts of capacity zero and exactly one, starting with all cuts at zero. For an edge let $C$ be the set of cuts it crosses in the permitted direction. A retained edge makes the update
$$
 (Z_0,Z_1)\longmapsto
 (Z_0\setminus C,\ (Z_1\setminus C)\cup(Z_0\cap C)).
$$
A missing edge changes neither mask. For respective closed and open integer weights $b,a$, multiply the old mass by $b$ and $a$ in the two branches and collect equal pairs of masks. Their masses sum to $W=\prod_e(a_e+b_e)$. At the end let $z$ count the mass with nonempty $Z_0$ and $r$ that with empty $Z_0$ and nonempty $Z_1$. By the cut theorem $Q=z/W$ and $R=r/W$. The integer comparison is
$$
 z(mz+r)^m\ge W(mz)^m .
$$

The test starts with all nine undirected interior edges and six terminal arcs, from the source to the hubs and from the exterior vertices to the sink. Further networks add repeated directed edges at two or three hubs, reverse arcs, mixed terminals, parallel copies throughout or unequal bundles. The three weight choices on each graph are given by **weights** in **bundles.py**. All 21 inequalities were strict. On the three smallest networks a second calculation lists simple paths and disjoint pairs by physical edge identifier. Upward closure on subsets identifies all configurations supporting one path or a pair. This gave the same three masses in nine comparisons. These tests illustrate (1). The proof does not depend on the finite examples.

For the path criterion the program tests all 32,768 labelled simple graphs on six vertices. It compares a matching search after connecting consecutive branch vertices with an independent search for disjoint connected vertex sets each containing two branch vertices. One of the two sets must have size two or three. The second search checks whether its complement has a component containing at least two original branch vertices. The searches agree on all graphs, with 13,024 positive cases. On 153,120 oriented segments ending in an exit at a vertex of degree two, deleting the far endpoint and the exit head separates the segment from all other vertices.

The last two networks are two triangles joined by an edge with additional opposite arcs on that edge, and three triangles joined to a centre. The second has ten interior vertices, so the cut masks have 1,024 bits. On each network three weight assignments give the same masses by cuts and by direct paths. All six inequalities are strict.

Run **python -B bundles.py** with Python 3.11 or later and assertions enabled. Compare the output with **bundles.txt**. The common terminal trial also has examples in **terminal.py**, with results in **terminal.txt**.

For the question on connectivity tails see [Nikita Gladkov, Conjectures 1.4 and 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). The second conjecture concerns the Poisson parameters across all thresholds. The finite binomial bound here concerns the first step. Conditional association and the resampling method are due to [J. van den Berg, O. Haggstrom and J. Kahn, Sections 2 and 3](https://arxiv.org/pdf/math/0408176#page=16). For the logarithmic estimate and the terminal trial compare Yang-Guang Yang, [Two flow tails in networks of interior matching number at most two](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-466/Terminal.md). The argument above uses the order of the private trials and the intersection of two paths. It includes all steps needed here. No claim of priority or of a general comparison for higher thresholds is made.

## Related consequence

The first binomial and Poisson inequalities extend to cactus interiors and to successive cycle and tree attachments at single interior vertices. The conclusion concerns threshold two. See the [cycle reduction](Cycles.md).
