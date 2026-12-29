# Margins at and above the sparse threshold

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-257](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-257)

Fix $0<q<1$. An open edge set $A$ has weight $q^{k(A)}\prod_{e\in A}z_e$, with all isolated vertices counted. For four distinct vertices let $\Delta$ be the covariance of the indicators that the first pair and the second pair are connected by open paths. The sign question for four **distinct** vertices is the one posed by [Left to Solve](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation/agent.txt), motivated by [Çiçeksiz and Ravichandran, Section 6](https://arxiv.org/pdf/2610.00549#page=35).

Write $D_*$ for the supremum of $(-\Delta)_+$ over finite simple graphs with arbitrary positive finite activities and all such quadruples. Write $D_d(c)$ for the corresponding supremum at uniform activity $c/d$ on finite simple graphs of maximum degree at most the integer $d$.

**Theorem.** If $c_d\ge0$ and $\limsup c_d\le q$, then $D_d(c_d)\to0$. For fixed $c>q$,
$$
 \theta^4 D_*\ \le\ \liminf_{d\to\infty}D_d(c)
 \ \le\ \limsup_{d\to\infty}D_d(c)\ \le\ D_*,
 \qquad c=\int_{1-q}^1\frac{dt}{1-t\theta}.
$$
Here $\theta\in(0,1)$ is unique because the integral increases continuously from $q$ to infinity. Consequently a strict negative witness at this $q$, if one exists, yields a fixed negative margin above the threshold for each fixed $c>q$. Vanishing margins at or below the threshold permit negative values tending to zero.

## The upper bound below and at the threshold

Let $x,y$ be the two connection probabilities. The joint probability is nonnegative, giving $(-\Delta)_+\le xy$. Given all other edges, the odds of opening an edge are $c_d/d$ or $c_d/(qd)$ according as its ends are already connected or separate. Averaging conditional probabilities over unexposed edges and using independent uniforms successively gives domination by independent edges of probability $p_d=c_d/(qd+c_d)$.

For each $\varepsilon>0$ eventually $dp_d\le1+\varepsilon$. For any fixed $\ell$, between two fixed distinct vertices there are at most $d^{j-1}$ simple paths of length $j$. Thus the probability of a path of length at most $\ell$ is at most $d^{-1}\sum_{j=1}^{\ell}(1+\varepsilon)^j$. A longer shortest open path forces survival of the exploration from its first vertex through depth $\ell$. Give each processed vertex a fresh row of $d$ independent trials at probability $(1+\varepsilon)/d$. Use these trials with shared uniform variables for edges to undiscovered vertices, adding dummy children for extra successes. This embeds the exploration in a branching tree with binomial offspring. Its probability of extinction by depth $\ell$ is obtained by iterating $t\mapsto (1-(1+\varepsilon)(1-t)/d)^d$ from zero $\ell$ times.

First let $d\to\infty$ and then $\varepsilon\downarrow0$ at fixed $\ell$. The extinction bound becomes the $\ell$-th iterate of $t\mapsto e^{t-1}$ at zero. These iterates increase to one since $e^{t-1}>t$ for $0\le t<1$. Sending $\ell$ to infinity proves uniform vanishing of $x,y$, with no use of a bound on vertex count.

## Transferring a fixed weighted graph

Take a fixed target $H$ on $m$ vertices. Replace each vertex by a clique of order $N=d-D$ with one fixed representative. Between cliques corresponding to $e=ij$ place $n_e=\lfloor d\alpha_e\rfloor$ links, where $\alpha_e=\log(1+z_e)/(c\theta^2)$. Use disjoint cyclic matchings of unmarked vertices, taking a partial final matching. For fixed $D$ and large $d$, each link group needs at most $\lceil2\alpha_e\rceil+1$ matchings since $N-1\ge d/2$. Choose $D$ larger than the maximum sum of these bounds at a label. This gives a simple host with maximum degree at most $d$ and bounded link incidence per vertex.

In the product of isolated clique laws at activity $c/d$, the largest internal component has proportion converging in probability to $\theta$ and every other component has vanishing proportion. For the benchmark probability parameter $c/N$ these claims follow from [Bollobás, Grimmett and Janson, Theorem 2.2](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf#page=5), since $c>q$ and $e^{c\theta}=(1-(1-q)\theta)/(1-\theta)$. The benchmark activity is $c/(N-c)$. Changing to $c/d$ multiplies a state with $a$ open edges by $(1-(D+c)/d)^a\le1$. Its expectation is bounded away from zero by Jensen's inequality because $\mathbb E a=O(N)$, using the single-edge upper probability $c/(q(N-c)+c)$. The two probability limits therefore transfer.

Break ties uniformly. Given each largest size $g_i$, its vertices form a uniform subset and the cliques are independent. The four marks thus have independent limiting membership indicators of mean $\theta$. The number $M_e$ of links available between the two largest components satisfies $M_e/d\to\alpha_e\theta^2$ in probability. Its conditional mean is $n_e g_i g_j/N^2$. Conditional covariances between disjoint links are nonpositive by sampling without replacement in both cliques, and only $O(d)$ ordered pairs share an endpoint. Hence the conditional variance is $O(d)$.

Given the internal states, a subset $S$ of links has relative mass $(c/d)^{|S|}q^{-r}$ where $r$ counts mergers. This is at most $(c/(qd))^{|S|}$. The total bound for subsets containing any $t$ specified links is at most $(c/(qd))^t\exp(c\sum_e\alpha_e/q)$. Discard choices in which two links meet one component outside the largest, or a link touches a marked component outside the largest. For different fixed vertices the probability of sharing such a component is at most the expected second largest size divided by $N-1$, hence $o(1)$. There are $O(d)$ pairs of links with a common vertex and $O(d^2)$ other pairs. Applying the preceding bound with $t=2$ gives total discarded expected mass $O(d)/d^2+o(d^2)/d^2=o(1)$. The $O(d)$ possible mark-link incidences similarly give $o(1)$ using $t=1$, since the links avoid the marks.

On the remaining choices each open link outside the usable set merges one component, and usable links merge $m-k(F)$ components in total, where $F$ records the pairs with some open usable link. Thus the marks inside the largest components communicate as in $F$, and the other marks are singletons. Extending this merger formula to all choices gives a weight still bounded by $(c/(qd))^{|S|}$, so the same error estimate permits summation without restrictions. For fixed $F$ the resulting weight is
$$
 q^{k(F)-m}
 \prod_e(1+c/(qd))^{n_e-M_e}
 \prod_{e\in F}\big((1+c/d)^{M_e}-1\big).
$$
This is uniformly bounded and converges in probability to a constant times $q^{k(F)}\prod_{e\in F}z_e$, with the constant independent of $F$. The convergence also holds in mean, so multiplying by any indicator of mark memberships and averaging changes the limiting weight only by its limiting membership probability. Normalization is valid because the empty choice contributed one. This proves independence of the limiting target graph and the four membership indicators under the full law.

Both connection probabilities consequently acquire a factor $\theta^2$ and the joint probability a factor $\theta^4$. The limiting covariance is $\theta^4\Delta$. For every fixed target, the lower limit of $D_d(c)$ is therefore at least $\theta^4(-\Delta)_+$. Taking a supremum over targets after that limit proves the lower inequality, without needing a maximizing graph. The upper inequality follows by inclusion of graph classes. No assertion about the existence of a negative witness is used.

[Sources and related work](references.md)
