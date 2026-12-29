# The covariance limit from supercritical complete blocks

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-321](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-321)

## Deletion formula for small activity

Fix $0<q<1$, $c>0$, $h=1-q$. On a simple graph of maximum degree at most $d$ give each edge activity $w=c/d$ and weight a subset by $w^{|A|}q^{k(A)}$. Delete the two disjoint measured edges $e,f$. Let $X,Y$ indicate connection within the respective endpoint pairs, set $K=\operatorname{Cov}(X,Y)$ and let $p$ be the probability their four endpoints form two distinct components each containing one endpoint of each edge. Write $Z_*$ for the partition function divided by that with both edges absent.

A single insertion multiplies the base mass by $w(1-hX)/q$ or $w(1-hY)/q$. The joint factor is their product less $w^2 h/q^2$ on the crossing event, since there the second merge is redundant. The normalized two-by-two table determinant consequently gives
$$
 d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)=\frac{c^2(h^2K-hp)}{q^2 Z_*^2},\qquad 1\le Z_*\le(1+w/q)^2.
$$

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

[Sources and related work](references.md)
