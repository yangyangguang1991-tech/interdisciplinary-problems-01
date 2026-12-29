# Joint approximation of edges and partitions

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-250](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-250)

Let $H$ be a fixed connected loopless multigraph with $m\ge2$ vertices and a chosen spanning tree $T$. At common activity $v$ use mass $q^{k(A)-1}v^{|A|}$ for an edge set $A$, counting isolated vertices in $k$. At $q=0$ only connected configurations contribute, with $0^0=1$. Let $\Pi(A)$ be the open connectivity partition.

**Theorem.** Fix $0<a\le b<\infty$, $0\le Q<\infty$ and $\gamma>0$. For every sufficiently large integer $d$ and every integer $g\ge4$ there is a simple bipartite $d$-regular, $d$-vertex-connected graph of girth at least $g$ with fixed representatives for the vertices and distinct monitored edges for the edge labels of $H$. Uniformly for $a\le v\le b$, $0\le q\le Q$, at the same parameters in the host, the vector of monitored edge indicators and the partition of the representatives has total variation distance $O(d^{-\gamma})$ from the joint law of $(A,\Pi(A))$ on $H$. The representatives induce $T$ and preserve its distances. A nontree label uses an edge between separate attachment points, which allows parallel labels without parallel host edges. The host satisfies
$$
 \log |V|\le \tfrac d2\log(1+b)+O_{H,a,b,Q,\gamma}(g\log d).
$$

For context, [Tang and Zhang, Proposition 1.1 and Section 2](https://arxiv.org/html/2609.11578v2#S2) preserve an edge law by attaching graphs at cut vertices. Here the host must survive deletion of fewer than $d$ vertices. The approximation below uses separated attachment points and a cycle of blocks. We take $P=H$ throughout.

## Building the regular host

Fix $m\ge2$ main blocks, one for each vertex of a loopless multigraph $P$ with a specified spanning tree $T$. Assume $m$ fixed and $|E(P)|=o(d)$, allowing $P$ to vary. For the required girth $g\ge4$ let $h=\max(8,g+3,2m+4)$ and $N=d^{20h}$. Start with $d$ independent uniform perfect matchings between two sets of $N$ vertices. For a fixed set of size $s\le N$ with side sizes $x\le y$, a boundary below $ds/20$ requires at least $k=\lceil19ds/40\rceil$ internal edges and hence $x\ge19s/40$, $y\le21s/40$. Choosing the $k$ slots on the smaller side and using sampling without replacement gives probability at most

$$
\binom{dx}{k}(y/N)^k\le(20\mathrm e)^{ds/40}
 (21s/(40N))^{19ds/40}\le e^{-ds/5}(s/N)^{19ds/40}.
$$

Here $dx-k\le ds/40$ and $(\mathrm e dx/t)^t$ increases up to $dx$. Multiplying by $(2\mathrm e N/s)^s$ and summing over $s$ gives $o(1)$ uniformly in $h$, since the summand is at most $(2\mathrm e\,e^{-d/5})^s$ for large $d$.

Include parallel pairs as cycles of length two. Any prescribed $t\le2h$ edges with multiplicities occur with probability at most $(2d/N)^t$, by assigning matching labels and exposing one slot at a time. Thus the expected number of cycles shorter than $h$ is at most $\sum_{2\le t<h}(4d)^t$. With probability tending to one there are at most $(4d)^{2h}$. Two distinct short cycles meeting at a vertex contain two cycles sharing just one vertex or three internally disjoint paths between two vertices. In the second case take a segment of one cycle leaving and returning to the other. Both patterns have $t\le2h$ edges and $t-1$ vertices, with $O(h^3)$ length choices. Their total probability is $O(h^3(4d)^{2h}/N)=o(1)$.

Fix a realization with all three properties. For one edge $xy$ of each short cycle choose an auxiliary edge $uv$ at distance at least $h$ from all short cycles and the other auxiliary edges, with $x,u$ on the same side. A greedy choice works since the forbidden neighborhoods through radius $h+1$ have size $O(h(4d)^{2h}d^{h+1})=o(N)$. Replace $xy,uv$ simultaneously by $xv,uy$. From an auxiliary endpoint a segment of unchanged edges leading to another switch position must have length at least $h$, except for a return to its own auxiliary partner, which takes at least $h-1$ by the old girth there. All switch endpoints are distinct. Thus no short cycle is created and all the old ones are removed. The resulting simple graph has boundary at least $ds/25$ for $s\le N$ since at most one old incidence per vertex was lost.

In a copy remove $O_m(d)$ edges to free one slot on each side per edge. For main block $j$, first remove $\deg_T(j)$ distinct edges incident to a designated center on the required side. All further removals are disjoint and at distance at least $h$ from earlier ones, using the same neighborhood bound. Call each vertex with a free slot a port. Two different ports in the remaining block are at distance at least $h-2$, including endpoints of a deleted edge or neighbors of the same center, by restoring the omitted paths of length one or two and using the girth. With $D_0=\max(1,\Delta(T))$, minimum degree is at least $d-D_0$, and every $s$-set with $s\le N$ has boundary at least $ds/40$.

## Balancing the cycle

Take a main block for every vertex, in cyclic order. Between consecutive main blocks insert $L-1$ intermediate blocks, making a strip of $L\ge2$ interfaces. For $m=2$ use separate strips in the two directions. Orient $T$ from one color class to the other, orient remaining edges arbitrarily, and write $i_j,o_j$ for in- and outdegrees. Read each directed edge of $P$ from a left port to a right port. Tree edges in a block all use the same center. Use distinct noncentral ports for all other incidences. Set

$$
t_0=0,\quad t_j=t_{j-1}+i_j-o_j,\quad w=\lceil d/2\rceil,\quad
 A_j=\lceil(w+t_j)/2\rceil,\quad B_j=A_j-t_j .
$$

Then $t_m=0$. Label the strip leaving block $j$ by $j$, with subscript $0$ read as $m$ for strip counts. On every interface of strip $j$, use $A_j$ edges from the preceding left side to the subsequent right, and $B_j$ in the other orientation. Since $|t_j|\le |E(P)|=o(d)$, both counts are positive and $b_j=A_j+B_j$ is $w$ or $w+1$. Main block $j$ needs the same number of slots on each side since $o_j+B_{j-1}+A_j=i_j+A_{j-1}+B_j$ with cyclic indices. Intermediate blocks need $b_j$ on each side. In a main block the slot count is $O_m(d)$ and exceeds the fixed tree degree for large $d$. Intermediate blocks require no tree center and only disjoint deletions. Make precisely these deletions and join the slots, reserving noncentral ports for strips. Each center uses only its tree slots, all on its designated side. All strip edges together are a matching. Even parallel original edges use distinct host edges. The result is simple, bipartite and regular.

The external edges form the tree and isolated edges. A cycle crossing blocks therefore contains a positive internal segment between distinct ports, of length at least $h-2$. An internal cycle has length at least $h$. A shortcut between centers would also require such a segment, impossible since tree distances are at most $m-1$. In particular the centers induce exactly $T$. The order of the host is $2NmL$.

## Vertex connectivity

Delete any set of fewer than $d$ vertices. Consider the surviving internal graph separately in each block. In one block, a remaining component of size $s\le N$ has at most $d(d-1)$ boundary edges in the original block, giving $s\le40d$. Write $t$ for its internal boundary size before deletion and $U$ for its neighbors across this boundary, all deleted. Two vertices have at most one common neighbor by the girth. If $a_u$ counts incidences from $u\in U$ to the component, then $\sum a_u=t$ and $\sum a_u(a_u-1)\le s(s-1)$. Cauchy-Schwarz gives

$$
d-1\ge |U|\ge\frac{t^2}{t+s(s-1)}\ge\frac{ds}{40^2\cdot41}.
$$

For the last step use $t\ge ds/40$ and $t+s(s-1)\le41ds$. Hence $s$ is bounded absolutely. For $s\ge2$ we now get $|U|\ge s(d-D_0-s+1)-\binom s2>d-1$ by counting repeated neighbors. Two isolated vertices would need at least $2(d-D_0)-1>d-1$ deletions. There is thus one component larger than $N$ in each block, with at most one additional isolated vertex in the entire host. Indeed, two candidates in different blocks would have disjoint internal neighbor sets and those in the same block have at most one common neighbor. Each block has more than $N+1$ surviving vertices, so at least one component has size above $N$.

Without an isolated vertex at most one interface can be cut, since its matching has at least $w$ edges and $2w\ge d$. This leaves the cycle connected. An isolated center has no strip edges. An isolated noncentral port requires all $d-1$ internal neighbors deleted, none of which is a port by separation. Thus it costs at most one strip edge. A nonport cannot be isolated. Each vertex deletion destroys at most one strip edge because the strip edges are a matching. If an isolated noncentral port exists, its required internal deletions use the whole budget and destroy no strip edges, so at most one further strip edge is unavailable between large components. Any isolated vertex still has an external neighbor surviving in a large component, by its $d$ distinct neighbors in the host. This proves vertex connectivity $d$.

## Checking the probability bounds

At positive $q$ the opening odds given all other edges are $v$ if the endpoints are joined and $v/q$ otherwise. Thus the lower opening probability is at least $\rho=a/(a+\max(1,Q))$. Conditioning a strip to join its terminals only forces additional openings when all other edges are fixed. On that event $q^{k_0}=q^{k-1}$ in the strip, where $k_0$ counts components missing both terminals. At $q=0$ the full law and the joined strip law are supported on connected configurations, and each edge is either forced open or has opening odds $v$. These observations verify the same bound at zero. Each block is internally connected before percolation by the boundary bound. Therefore every strip has a spanning tree, and cutting one edge of its terminal path also gives a separated spanning forest with both components touching terminals. Both strip sums used below are positive even at zero. The gluing argument extends there by counting components with the global exponent $k-1$.

## The probability of a failed attachment

Call a block good when all its ports communicate by open internal edges. Suppose single-edge conditional opening probabilities are at least $\rho$ on both the full host and a strip conditioned to connect its two terminals after contracting its end blocks. A bad block has a port in an internal component of size $s\le N$, since two disjoint larger ones would exceed the order of the block. There are at most $d^{2s-2}$ possible connected sets of size $s$ through that port, by a traversal of a spanning tree starting and ending there. A specified set requires every boundary edge to be closed. Successive exposure preserves the lower probability bound by averaging. A union bound over the $O_m(d)$ ports gives
$$
 \epsilon_d=C_m d\sum_{s\ge1}d^{2s-2}(1-\rho)^{ds/40}
$$
as an upper bound for failure at any specified block, whenever the sum converges.

## One strip with its ends contracted

Replace its two end blocks by distinct terminals. In a strip configuration let $k_0$ count the open components touching neither terminal. Sum the weights $q^{k_0}v^{|A|}$ separately over configurations separating and joining the terminals, calling the two sums $A_*$ and $B_*$, respectively. Gluing to any exterior configuration counts the components missing the terminals independently. Hence summing the strip has the same effect as introducing an edge of activity $B_*/A_*$ and multiplying by $A_*$. A closed virtual edge means no connection **through that strip**, even when an outside path already connects the terminals.

Among the configurations counted in $B_*$, choose an interface whose two incident blocks are good, with contracted terminals counted as good. Erase every open edge of this interface. All its left endpoints communicate on their side and all its right endpoints communicate on theirs, where sides refer to order along the strip. A simple terminal path before erasure supplies a path to the first side and from the second side to the other end. Thus a single terminal component splits into two terminal components and $k_0$ stays unchanged. Every interface was nonempty before erasure, so the image identifies the erased position as the unique empty interface. For a given image the total factor for all possible nonempty restored subsets is at most $(1+v)^{b_j}-1$. Summing over choices of interface gives
$$
 L(1-2\epsilon_d) B_*\le \big((1+v)^{b_j}-1\big)A_* .
$$
Only the two incident blocks are required to be good for each choice. This estimate incurs no error growing with $L$.

Conditioning on goodness of the $m$ main blocks costs at most $m\epsilon_d$ in total variation. Indeed, conditioning any law on an event of probability $1-\eta$ changes its probability of each event by at most $\eta$, by decomposition over the event and its complement. The internal components missing the ports contribute common factors. Contract the component containing the ports in each main block. Summing each strip with its terminal state retained gives the law on $P$ with $m$ additional virtual edges. If all these edges are closed, what remains has exactly the law on $P$. Paths in the host then project to walks in the open part of $P$, since a visit to a strip can return only to its starting block. Conversely an open path in $P$ lifts by joining successive ports inside good main blocks. Hence the observed partition at the centers agrees with that on $P$, jointly with every labeled edge state of $P$.

## Joint error and size

Here $d^2(1-\rho)^{d/40}$ decays exponentially, so $\epsilon_d=\exp(-\Omega(d))$. Set $L=\lceil d^\gamma(1+b)^{w+1}\rceil$. Every additional activity is at most $2d^{-\gamma}$ for large $d$. To bound the cost of closing all virtual edges uniformly down to $q=0$, sum directly over the finite graph with $m$ new labels. The denominator includes the original spanning tree alone of weight at least $a^{m-1}$. A state using any new edge has at least one factor at most $2d^{-\gamma}$, and its other factors are bounded by $\max(1,b)^{|E(H)|}\max(1,Q)^{m-1}$ for large $d$. There are at most $2^{|E(H)|+m}$ states. Thus the second conditioning costs $O(d^{-\gamma})$ uniformly.

The triangle inequality gives the asserted bound for the joint law. In particular the conditioning argument fixes the same edge vector that determines the represented partition, including each parallel edge separately. Finally $2NmL$ vertices give the displayed size bound since $h=O_H(g)$ and $w=\lceil d/2\rceil$.

[Sources and related work](references.md)
