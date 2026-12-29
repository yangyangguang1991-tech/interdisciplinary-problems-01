# An effective activity across blocks

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-258](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-258)

Fix $0<q<1$ and $c>q$. A random-cluster edge set $A$ at activity $w$ has mass $q^{k(A)}w^{|A|}$ with isolated vertices included in $k(A)$. Write $\theta$ for the unique number in $(0,1)$ with
$$
 c=\theta^{-1}\log\frac{1-(1-q)\theta}{1-\theta}.
$$
The right side equals $\int_{1-q}^1(1-t\theta)^{-1}dt$ and increases continuously from $q$ to infinity.

## The effective network

Take a fixed finite number $m$ of disjoint cliques of size $N=d-D$, with $D$ a fixed nonnegative integer. For each pair $i,j$ use $n_{ij}$ distinct links between the cliques with $n_{ij}/d\to b_{ij}\ge0$. Assume every vertex is incident with at most a fixed number $K$ of such links over all pairs. Use $w=c/d$ on every edge. For each clique identify its largest internally open component, breaking ties uniformly. Let $J$ contain $ij$ exactly when some open link joins these two largest components directly.

**Theorem.** The law of $J$ tends in total variation to the weighted random-cluster law on the $m$ labels with activities
$$
 z_{ij}=e^{cb_{ij}\theta^2}-1.
$$
With probability tending to one the full connectivity partition of the largest components equals the partition induced by $J$. These are statements about the largest components. An arbitrary vertex need not belong to one.

## Number of usable links

Let $\mathbb P_0$ be the product of isolated clique laws at activity $w$. Under this distribution a largest component has size $g$ satisfying $g/N\to\theta$ in probability and the second largest size $g_2$ satisfies $g_2/N\to0$. To check the parameter convention, [Bollobás, Grimmett and Janson, Theorem 2.2](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf#page=5) gives these limits at activity $c/(N-c)$, where the probability parameter is $c/N$ and $c>q$. Changing to $w$ weights a configuration with $a$ open edges by $(1-(D+c)/d)^a$ before normalization. This is at most one and its expectation stays positive uniformly for large $d$. Indeed, the expected edge count is $O(N)$ because the conditional opening probability is at most $c/(q(N-c)+c)$, and Jensen's inequality gives the lower bound $(1-(D+c)/d)^{\mathbb E a}$. This proves the transfer.

Let $M_{ij}$ count possible links joining the two largest components. Conditional on their sizes $g_i,g_j$, these components are independent uniform subsets. Thus
$$
 \mathbb E_0[M_{ij}\mid g_i,g_j]=n_{ij}g_i g_j/N^2 .
$$
Indicators for links with four distinct endpoints have nonpositive conditional covariance since $g(g-1)/(N(N-1))\le(g/N)^2$ in each clique. A given link meets at most $2K$ others. Consequently the conditional variance is at most $(1+2K)n_{ij}$. Chebyshev's inequality gives $M_{ij}/d\to b_{ij}\theta^2$ in probability for all pairs jointly.

## Repeated visits outside the largest components

Given the internal configuration, a set $S$ of open links has relative weight $w^{|S|}q^{-r(S)}$, where $r(S)$ counts mergers on adding the links. The empty set contributes one. An upper bound is $(w/q)^{|S|}$, whose total over all subsets is at most $\exp((w/q)\sum n_{ij})=O(1)$. Thus all convergence-in-probability assertions for internal states transfer to the full law.

Call a choice bad if two different selected links touch the same internal component other than a largest one. There are $O(d)$ pairs sharing an endpoint by bounded incidence. For a pair with distinct endpoints the probability under $\mathbb P_0$ that they meet such a component in some common clique is at most $2\mathbb E_0[g_2/(N-1)]=o(1)$ by counting ordered pairs, with at most two possible cliques. The total weight of all subsets containing two specified links is at most $(w/q)^2\exp((w/q)\sum n_{ij})=O(d^{-2})$. A union bound over the pairs shows that the expected total bad weight is $o(1)$.

## Summing without losing the merger factor

On a good choice every selected link outside the usable set makes one merger and cannot join two largest components through a smaller one. The usable links together make $m-k(J)$ mergers. In the sum over all choices replace the merger count by this formula, also on bad choices. The new count is still at most $|S|$, so the same bound on bad weight applies to both sums. The change is $o(1)$ after averaging, even for a fixed value $J=F$.

In the modified sum the weight for $F$ conditional on the internal state is
$$
 q^{k(F)-m}
 \prod_{ij}(1+w/q)^{n_{ij}-M_{ij}}
 \prod_{ij\in F}\big((1+w)^{M_{ij}}-1\big).
$$
In particular the unusable links contribute a random common factor. One must still average it. It converges in probability to $\exp((c/q)\sum b_{ij}(1-\theta^2))$ and is bounded. Each active factor converges to $z_{ij}$ because $0\le c/d-\log(1+c/d)\le c^2/(2d^2)$. All products are bounded, so averaging and normalizing yield the asserted law. The probability of a bad choice also vanishes under the normalized law, proving the connectivity assertion.

## Calibration and scope

For prescribed finite nonnegative $z_{ij}$ take $b_{ij}=\log(1+z_{ij})/(c\theta^2)$ and round $db_{ij}$ to the nearest even integer. Successive cyclic perfect matchings with a partial final matching realize each count with degree at most $\lceil2b_{ij}\rceil+2$ for large $d$. Choose $D$ larger than the sum of these bounds at every label. This gives a simple graph of maximum degree at most $d$.

The count assumption alone does not give the concentration argument. For instance, if $\lfloor bd\rfloor$ links with $0<b<1$ all start at one vertex of the first clique and end at distinct vertices of the second, the ratio of usable links to $d$ under $\mathbb P_0$ is zero with probability at least $1-\theta+o(1)$. This violates bounded incidence and shows why a first-moment computation would be insufficient.

[Sources and related work](references.md)
