# The iterated fourth-power asymptotic order

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-325](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-325)

## Deletion formula for small activity

Fix $0<q<1$, $c>0$, $h=1-q$. On a simple graph of maximum degree at most $d$ give each edge activity $w=c/d$ and weight a subset by $w^{|A|}q^{k(A)}$. Delete the two disjoint measured edges $e,f$. Let $X,Y$ indicate connection within the respective endpoint pairs, set $K=\operatorname{Cov}(X,Y)$ and let $p$ be the probability their four endpoints form two distinct components each containing one endpoint of each edge. Write $Z_*$ for the partition function divided by that with both edges absent.

A single insertion multiplies the base mass by $w(1-hX)/q$ or $w(1-hY)/q$. The joint factor is their product less $w^2 h/q^2$ on the crossing event, since there the second merge is redundant. The normalized two-by-two table determinant consequently gives
$$
 d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)=\frac{c^2(h^2K-hp)}{q^2 Z_*^2},\qquad 1\le Z_*\le(1+w/q)^2.
$$

## Four simultaneous explorations

By the two possible conditional odds $w,w/q$, the probe-deleted law is dominated by independent percolation of parameter $a=c/(qd+c)$. This follows by sequential coupling with uniform random variables, since every partial conditional probability averages full ones. Put $\lambda=c/q$. The event that every endpoint connects to some other endpoint is increasing and contains both the joint connection and crossing events. A specified pair of labels has an open path of length at most $2l$ with probability at most $d^{-1}\sum_{j=1}^{2l}\lambda^j$, by counting at most $d^{j-1}$ simple paths of length $j$.

In the independent process explore simultaneously from the marks in breadth-first order, recording each vertex only on first discovery. For each vertex assign a fresh independent row of $d$ Bernoulli trials, using them for untested edges to undiscovered neighbors. Pad unused entries and continue missing children independently. This embeds the discovery trees into independent branching trees with offspring $\operatorname{Bin}(d,a)$. If no two marks are connected by paths of length at most $2l$, their balls of radius $l$ are disjoint, so a mark connected to any other must have a descendant at level $l$. Otherwise a competing discovery of a vertex on a shortest path from that mark within level $l$ gives a short connection. With $u_l$ the branching survival probability to level $l$,
$$
 \Pr(XY=1),p\le u_l^4+6d^{-1}\sum_{j=1}^{2l}\lambda^j,\qquad
 \Pr(X=1),\Pr(Y=1)\le u_l^2+d^{-1}\sum_{j=1}^{2l}\lambda^j .
$$
The latter uses just two explorations. The bounds hold uniformly. For fixed $l$ iterate $u_{j+1}=1-(1-a u_j)^d$, $u_0=1$, then take $d\to\infty$ and finally $l\to\infty$. The limit is the largest solution $\eta=1-\exp(-\lambda\eta)$. Hence $\limsup |K|,\limsup p\le\eta^4$, since $K$ is a difference of nonnegative quantities bounded separately. For $\lambda\le1$, $\eta=0$. For $\lambda>1$, the inequality $-\log(1-\eta)\ge\eta+\eta^2/2$ gives $\eta\le2(\lambda-1)$.

## Realizing a finite weighted graph above threshold

Suppose $c>q$. Define $\theta\in(0,1)$ by $c=\int_{1-q}^1(1-t\theta)^{-1}\,dt$. The right side increases continuously from $q$ to infinity. For each vertex of a fixed finite simple graph $H$ take a clique of $N=d-D$ vertices, one marked. Here $D$ is a large constant chosen below. [Bollobas, Grimmett and Janson, Theorem 2.2](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf#page=5) supplies giant fraction tending in probability to $\theta$ and second largest size $o_{\Pr}(N)$ at edge probability parameter $c/N$, that is, activity $c/(N-c)$. The likelihood ratio before normalization for changing to $w$ is $(1-(D+c)/d)^{|A|}\le1$. Its expectation is bounded below by a positive constant by Jensen, since the expected open count is $O(N)$ from the single-edge odds bound. Thus the conclusions transfer. By exchangeability, using a uniform tie break, finitely many specified distinct vertices have asymptotically independent giant memberships of probability $\theta$. The probability two meet outside the giant is bounded by the expected second largest size divided by $N-1$, tending to zero.

For each edge $ij$ of $H$ of activity $z_{ij}>0$ insert $\lfloor d\alpha_{ij}\rfloor$ candidate bridges between its two cliques, where $\alpha_{ij}=\log(1+z_{ij})/(c\theta^2)$. Use successive cyclic matchings on the unmarked vertices, truncating the last matching. For large $d$ each vertex has at most $\lceil 2\alpha_{ij}\rceil+1$ bridge incidences for this pair. Choose $D$ greater than their maximum incident sum plus four. There is room for all additions without exceeding degree $d$.

Start from independent clique laws. Each subset of $s$ open bridges has relative weight $w^s q^{-m}$ with $m\le s$ mergers. Its summed tail beyond $s>B$ is bounded by $\sum_{s>B}(c\sum\alpha_{ij}/q)^s/s!$. For fixed counts the proportion of choices with an endpoint repeated is $O(1/d)$ by bounded bridge degrees. Otherwise with probability tending to one no two relevant vertices meet outside a giant, including the marks. Each selected bridge having a nongiant endpoint contributes one merger since this endpoint belongs to a component used only once. The remaining selected bridges connect giants.

For a fixed pair, the binomial weight for $s$ bridges tends to $(c\alpha_{ij})^s/s!$. Classifying them independently in the limit as giant links with probability $\theta^2$ and others with probability $1-\theta^2$, the binomial expansion separates the two exponential series. The nongiant contribution is the common factor $\exp(c\alpha_{ij}(1-\theta^2)/q)$. At least one giant link contributes $\exp(c\alpha_{ij}\theta^2)-1=z_{ij}$ before merger weights. If the giant-link graph is $P$, its remaining factor is $q^{k(P)-|V(H)|}$. Normalization cancels the common factors. The tail bound applies also to each mark partition event, and the denominator includes the empty subset. Hence the marks have the limiting partition of $H$ with independent retention probability $\theta$, detaching unretained marks as singletons.

## Preserving the requested distance

For target distance $r\ge1$, before taking cliques subdivide each edge of $H$ into $r+1$ segments of activity $q/((1+q/z_{ij})^{1/(r+1)}-1)$. This preserves the partition law at original vertices. Indeed on a path a nonempty omitted set of size $j$ contributes a reduced separated factor $q^{j-1}$ times its reciprocal activity product after dividing by the all-present weight. The sum is $((1+q/v)^{r+1}-1)/q$ for segment activity $v$, here exactly $1/z_{ij}$. Gluing a separated path removes two terminal components, and a connected one removes one or two according to exterior connectivity. Thus the reciprocal factor determines its replacement in every exterior state.

Insert the probes on the four original marks, and a private path of length $r$ between one endpoint of each. Any other route between the two endpoint sets in the probe-deleted graph takes at least $r+1$ bridges. Traversing a probe cannot shorten the minimum distance between the endpoint sets. Hence this distance is exactly $r$. Each added edge has conditional opening probability at most $w/q$, so closing the connecting path costs $O(1/d)$ in total variation at fixed $r$. Limiting individual connection probabilities gain $\theta^2$, while their joint probability and the exact crossing probability gain $\theta^4$. Therefore $K\to\theta^4 K_H$, $p\to\theta^4 p_H$, and
$$
 \lim_{d\to\infty}d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)
 =c^2\theta^4(h^2K_H-hp_H)/q^2.
$$

## Matching exponents

For the supremum of $d^2$ times absolute covariance over the specified simple graphs and disjoint edge pairs at distance $r$, the upper limit is at most $c^2(h^2+h)\eta^4/q^2=O_q((c-q)^4)$ as $c\downarrow q$. For the lower limit choose $H$ consisting of two disjoint unit-activity edges pairing the four marks crosswise. Neither tested pair connects, so $K_H=0$. The exact crossing requires both edges, giving $p_H=(1+q)^{-2}$. Its coefficient in the limit is nonzero. Expanding the integral by the uniformly convergent geometric series for $\theta\le1/2$ gives $c=q+q(2-q)\theta/2+O(\theta^2)$. Thus $\theta\sim 2(c-q)/(q(2-q))$ and the absolute lower limit has matching order. The lower witness here has negative sign. A positive-part lower bound requires a positive finite witness. The limit in $d$ is taken first.

[Sources and related work](references.md)

## Further bounds

The joint estimate includes the critical window and the forest limit. Its lower witnesses have negative covariance. See the [proof](Critical-window.md).
