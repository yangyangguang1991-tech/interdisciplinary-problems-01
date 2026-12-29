# Independent thinning in the supercritical regime

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-254](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-254)

Let $H$ be a fixed finite simple graph with nonnegative finite activities $z_{ij}$. At cluster weight $0<q<1$ an open set $A$ has probability proportional to $q^{k(A)}\prod_{ij\in A}z_{ij}$, counting isolated vertices. Write $\Pi$ for its connectivity partition. Fix $c>q$ and define $\theta\in(0,1)$ by
$$
 c=\int_{1-q}^1\frac{dx}{1-x\theta}.
$$
The right side is continuous and strictly increasing from $q$ to infinity. Integrating gives $e^{c\theta}=(1-(1-q)\theta)/(1-\theta)$.

**Theorem.** For each sufficiently large integer $d$ there is a finite simple graph of maximum degree at most $d$ at uniform activity $c/d$, with one designated vertex per vertex of $H$, whose partition law converges in total variation to the following one. Sample $\Pi$ and independently retain each label with probability $\theta$. Restrict every block to the retained labels, drop empty intersections and add each unretained label as a singleton. The subgraph induced by the designated vertices can simultaneously be prescribed as any fixed forest on those labels.

## Complete blocks and their marks

Discard zero activities. For each remaining pair set
$$
 \alpha_{ij}=\frac{\log(1+z_{ij})}{c\theta^2}.
$$
Use one clique on $N=d-D$ vertices per label $i$, with a distinguished mark $x_i$. Choose the fixed integer $D$ larger than the largest sum of $\lceil 2\alpha_{ij}\rceil+1$ over pairs at a label, plus the number of labels. For each pair use $\lfloor d\alpha_{ij}\rfloor$ possible links between the unmarked vertices of its two cliques. List the disjoint perfect matchings given by successive cyclic shifts, using as many whole matchings as needed and then a partial one. For large $d$, the list suffices since $(N-1)^2$ exceeds the requested count. Each vertex gets at most $\lceil 2\alpha_{ij}\rceil+1$ links for that pair since $N-1\ge d/2$. This leaves the stated degree allowance and no edges between marks so far.

Take independent isolated clique laws of activity $c/d$ as reference. Under each law the largest component has size $\theta N+o_{\Pr}(N)$ and the second largest has size $o_{\Pr}(N)$. Indeed [Bollobás, Grimmett and Janson, Theorem 2.2](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf#page=5) gives these conclusions at probability parameter $c/N$, corresponding to activity $c/(N-c)$, since the critical constant is $q$. The density ratio before normalization for changing activity is $a^J$ with $a=(N-c)/d=1-(D+c)/d$ and $J$ the open edge count. At the benchmark activity a single edge has conditional opening probability at most $c/(q(N-c)+c)$ by comparing its two possible opening odds. Hence $\mathbb E J=O(N)$, and $1\ge\mathbb E a^J\ge a^{\mathbb E J}$ stays bounded away from zero. Events of vanishing probability transfer.

Break largest-component ties uniformly. Given size $g$, the largest component is a uniform $g$-set by symmetry. For $s$ specified inclusions and $t$ specified exclusions on distinct vertices the probability is $(g)_s(N-g)_t/(N)_{s+t}$, with falling factorials. For fixed $s,t$ this converges in mean to $\theta^s(1-\theta)^t$. Two fixed different vertices share a component outside the largest with probability at most $\mathbb E[g_2/(N-1)]=o(1)$, by summing ordered pairs in all such components, where $g_2$ is the second largest size. Thus finitely many distinct points have asymptotically independent membership indicators, and with high probability all points outside the largest components occupy separate components.

## Summing the links

Relative to the reference law, a set $S$ of open links has weight $(c/d)^{|S|}q^{-r(S)}$, where $r(S)$ counts component mergers on insertion. The denominator after averaging is at least one by the empty set. The total weight beyond $K$ links is at most
$$
 \sum_{k>K}\frac{(c\sum_{ij}\alpha_{ij}/q)^k}{k!}
$$
since $r(S)\le |S|$. This tends uniformly to zero. For fixed counts $k_{ij}$ on positive pairs, sample subsets uniformly of these sizes. The probability of repeated endpoints is $O(1/d)$ since each already chosen endpoint rules out only boundedly many choices among order $d$ remaining links of any prescribed type. For all other choices the finite-point conclusions above apply uniformly to the endpoints and marks.

Call a chosen link a giant link if both ends are in their respective largest components. In the limit each link is of this type independently with probability $\theta^2$, also independently of the marks. Any other link merges two components because it has a private endpoint component outside the largest. Such links cannot join two largest components or reach a mark outside the largest. If $J$ is the graph of pairs with at least one giant link and $m=|V(H)|$, the remaining mergers number $m-k(J)$. A mark outside the largest is therefore isolated in the observed partition, while marks inside the largest are related exactly by $J$.

For a pair put $\alpha=\alpha_{ij}$. The coefficient for $k$ links tends to $(c\alpha)^k/k!$ by the binomial count. Splitting the $k$ links into $a$ giant links and $b$ others gives the limiting coefficient
$$
 \frac{(c\alpha\theta^2)^a}{a!}
 \frac{(c\alpha(1-\theta^2)/q)^b}{b!},
$$
apart from the joint factor $q^{k(J)-m}$. Summation over $b$ gives a common exponential. Summing over $a\ge1$ gives $z_{ij}$, and $a=0$ gives one. The uniform tail permits both sums in the denominator and for each observed partition event. Normalization cancels the common factors, leaving precisely the law of $H$ and independent memberships for its marks. The finite partition space gives total variation convergence.

## Prescribing adjacency

Add the desired forest edges directly between marks. Each has conditional probability at most $c/(qd+c)$ since opening it can merge at most two components. The probability any is open tends to zero by a union bound. Conditional on all being closed, the previous law is recovered exactly. The degree choice covers these edges. Connectivity is evaluated in the entire graph.

For a given input partition $\pi$, write $\pi_S$ for its restriction to $S$ followed by singleton completion. The output probability of $\sigma$ is the expectation over $\pi$ of
$$
 \sum_{S:\pi_S=\sigma}\theta^{|S|}(1-\theta)^{m-|S|}.
$$
This includes all choices giving the same singleton blocks. In particular, detached labels may still lie on paths in the underlying target graph. Deleting their vertices before sampling would give a different operation.

[Sources and related work](references.md)
