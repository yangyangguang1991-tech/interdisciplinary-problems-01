# A bipartite switch preserving the expansion bound

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-331](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-331)

## Expansion before removing parallel edges

Let $h\ge8$ be an integer, $N=d^{20h}$. Superpose $d$ independent uniform perfect matchings between two sets of size $N$. For a set of $s\le N$ vertices with side sizes $x\le y$ its boundary equals $ds-2e$ with $e$ internal edges counted with multiplicity. If the boundary is below $ds/20$ then $e\ge k=\lceil19ds/40\rceil$, requiring $x\ge19s/40$ and $y\le21s/40$. Fix $k$ of the $dx$ incidences on the smaller side. Within each matching the successive probabilities of hitting the larger side are bounded by $y/N$, by sampling without replacement. Independence between matchings and a union bound give
$$
 \binom{dx}k(y/N)^k
 \le(20\mathrm e)^{ds/40}(21s/(40N))^{19ds/40}
 \le e^{-ds/5}(s/N)^{19ds/40}.
$$
The binomial estimate uses $dx-k\le ds/40$, $dx\le ds/2$ and monotonicity of $(\mathrm e dx/t)^t$ up to $t=dx$. The last logarithmic constant is $(\log(20\mathrm e)+19\log(21/40))/40<-1/5$. Multiplication by $\binom{2N}s\le(2\mathrm e N/s)^s$ leaves at most $(2\mathrm e\,e^{-d/5})^s$ for large $d$. Summing the geometric series gives $o(1)$ uniformly in $h$.

## Isolating and switching short cycles

For $t\le2h$ specified edge occurrences, assign a matching to each in at most $d^t$ ways. Inconsistent assignments have probability zero. Each consistent assignment has probability at most $(2/N)^t$ since at least $N-2h$ partners remain at each exposure. The expected count of cycles shorter than $h$, including parallel pairs, is bounded by $\sum_{t=2}^{h-1}(4d)^t$, by listing vertices. Markov's inequality gives at most $(4d)^{2h}$ such cycles with probability tending to one. Two distinct short cycles meeting at a vertex contain either two cycles sharing only that vertex or a theta graph obtained by an excursion from one cycle back to a different vertex of it. Both have $t-1$ vertices and $t\le2h$ edges, with $O(h^3)$ choices of lengths. The union bound is $O(h^3(4d)^{2h}/N)=o(1)$.

On a realization with disjoint short cycles, choose one edge $xy$ on each and a separate auxiliary edge $uv$ at distance at least $h$ from all short cycles and earlier auxiliary edges, with $x,u$ on the same side. This is possible greedily because the forbidden radius-$(h+1)$ neighborhoods contain $O(h(4d)^{2h}d^{h+1})=o(N)$ vertices. Simultaneously replace the two edges by $xv,uy$. This preserves all degrees and bipartiteness. A new cycle using a switched edge must leave its auxiliary endpoint along unchanged edges until the next switch endpoint. This costs at least $h$ edges unless it reaches the same auxiliary pair's other endpoint, costing at least $h-1$ as the auxiliary edge was on no short cycle. Thus every new cycle has length at least $h$. All old short cycles have lost an edge. The graph is simple and each vertex lost at most one old incidence, so a boundary of size at least $ds/20$ falls to no less than $ds/25$ for $d\ge100$.

[Sources and related work](references.md)
