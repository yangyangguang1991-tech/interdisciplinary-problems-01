# Common neighbors as representatives

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-251](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-251)

Fix $0<q<1$. On a finite graph give an open set $A$ mass proportional to $q^{k(A)}\prod_{e\in A}z_e$, with isolated vertices counted. Let $H$ be a fixed graph on at least one vertex with arbitrary nonnegative finite activities. Delete loops, which only multiply the partition sum by constants. Let $g_d\ge4$ be any sequence of integers.

**Theorem.** For every sufficiently large integer $d$ the connectivity partition of $H$ can be approximated in total variation to error $O_{H,q}(\log(d)/d)$ on a finite simple bipartite $d$-regular, $d$-vertex-connected graph of girth at least $g_d$, with common activity $v=200\log(d)/d$. The labeled representatives are distinct neighbors of one additional center and are fixed before sampling. Connectivity uses the full host, including the center.

For context, [Tang and Zhang, Proposition 1.1 and Section 2](https://arxiv.org/html/2609.11578v2#S2) preserve an edge law by attaching graphs at cut vertices. Here the host must survive deletion of fewer than $d$ vertices. The approximation below uses separated attachment points and a cycle of blocks.

## Encoding the target

Add a new vertex and a star from it to all labels. Replace each target edge of activity $z$ by $a_z=\lceil\log(1+z)/\log(1+v)\rceil$ copies and call the resulting multigraph $P$. Every edge, including a star edge, has activity $v$. The number of copies is $O_H(d/\log d)=o(d)$, and $m=|V(H)|+1$ is fixed.

Closing the star costs at most $(m-1)v/q$ by the upper bound on single-edge odds. Conditional on closure, its center is isolated, contributing a single common factor $q$. For each bundle all nonempty choices induce the same identification and have aggregate activity $z'=(1+v)^{a_z}-1$, with $0\le z'-z\le(1+z)v$. The partition probabilities on a fixed graph are ratios of finite polynomials in its activities. On the compact rectangle $0\le z'_e\le 2(1+z_e)$ the denominator is bounded below by $q^{m-1}$ from the empty set. The derivatives are therefore bounded. The finite number of possible partitions and the mean value bound give total error $O_{H,q}(v)$. It remains to realize the law of $P$ in a host at this same activity, with the star represented by actual adjacencies.

## A host with widely separated attachment points

We give the geometric details to ensure the claims about girth and vertex cuts. Let $P$ have $m$ fixed vertices, the prescribed star as spanning tree and $o(d)$ additional edges between leaves, possibly parallel. Let $g\ge4$ be the requested integer girth bound, $h=\max(8,g+3)$ and $N=d^{20h}$.

First build a bipartite $d$-regular block on two sides of size $N$ with girth at least $h$ and at least $ds/25$ edges leaving each nonempty set of size $s\le N$. Superpose $d$ independent uniform bipartite perfect matchings. For a fixed set with side counts $x\le y$ and $x+y=s$, fewer than $ds/20$ outgoing edges force $k=\lceil19ds/40\rceil$ internal edges. Then $dx\ge k$ and $y\le21s/40$. Choose the required slots at the smaller side. Sampling without replacement in each matching gives probability bounded by
$$
 \binom{dx}{k}(y/N)^k
 \le (20e)^{ds/40}(21s/(40N))^{19ds/40}
 \le e^{-ds/5}(s/N)^{19ds/40}.
$$
Here $dx-k\le ds/40$ and $\binom{a}{b}\le(ea/b)^b$ applied to the complementary binomial index gives the middle bound, with index zero treated separately. Multiplication by $(2eN/s)^s$ and summation over $s$ give $o(1)$.

A prescribed list of $t\le 2h$ edges, counting multiplicity, has probability at most $(2d/N)^t$ by assigning matching indices and exposing at most $2h$ positions. Including parallel pairs as cycles, the expected number of cycles of length below $h$ is at most $\sum_{2\le t<h}(4d)^t$ by listing vertices. With probability tending to one this count is below $(4d)^{2h}$. Intersecting short cycles contain either two cycles meeting at one vertex or three internally disjoint paths between two vertices, by following an excursion from one cycle along the other. With $t$ edges each pattern has $t-1$ vertices and at most $O(h^3)$ choices of lengths overall. A union bound gives $O(h^3(4d)^{2h}/N)=o(1)$. All estimates are uniform in $h$.

Choose an outcome satisfying these bounds. For each short cycle take one edge $xy$ and a spare edge $uv$, with $x,u$ on the same side. Choose the spare edges greedily at distance at least $h$ from all short cycles and each other, possible since balls of radius $h+1$ about the forbidden vertices contain at most $O(h(4d)^{2h}d^{h+1})=o(N)$ vertices in total. Switch $xy,uv$ to $xv,uy$ simultaneously. From a spare endpoint any unchanged path to another switch endpoint has length at least $h$, except to its original partner where it has length at least $h-1$ because the old edge lay on no short cycle. All new edges have disjoint endpoints. Thus no short cycle is introduced. Losing at most one old incidence at each vertex leaves the asserted $ds/25$ bound.

Use one main block per vertex of $P$ in cyclic order, with $L-1$ intermediate blocks between successive main blocks, where $L\ge2$. Each intervening chain has $L$ interfaces. Orient the star outwards and all other edges arbitrarily. For block $j$ let $o_j,i_j$ denote the numbers of outgoing and incoming edges of $P$. Set
$$
 t_j=\sum_{a=1}^j(i_a-o_a),\quad w=\lceil d/2\rceil,\quad
 A_j=\lceil(w+t_j)/2\rceil,\quad B_j=A_j-t_j.
$$
At each interface of the chain from $j$ to $j+1$ join $A_j$ left vertices to right vertices in the forward direction and $B_j$ in reverse. These numbers are positive for large $d$ since $|t_j|=o(d)$. Their sum is $w$ or $w+1$. Orientations of $P$ likewise specify left to right incidence. Required slots on both sides agree in every main block by
$$
 o_j+B_{j-1}+A_j=i_j+A_{j-1}+B_j,
$$
with cyclic indexing since $t_m=0$. Intermediate blocks have $A_j+B_j$ slots on each side.

Delete one internal edge per pair of slots. In main blocks delete first as many edges at one center as its star degree, on the side required by the star orientation. All other deletions use edges separated by distance at least $h$ from earlier deletions, by the same ball bound since there are $O_m(d)$ of them. Call the freed vertices ports. In the remaining internal graph, distinct ports are at distance at least $h-2$, since a shorter path would contradict separation or make a short cycle with the deleted edge or two edges through the center. At most $m$ incidences are lost at any vertex, so the minimum degree is at least $d-m$ and every set of size $s\le N$ still has boundary at least $ds/40$ for sufficiently large $d$.

Use the centers only for the star and each other port once, satisfying all slot counts. This yields a simple bipartite $d$-regular graph. The external edges alone form a star and a matching disjoint from it. A cycle using any external edge therefore requires a positive internal segment between distinct ports, giving girth at least $g$. The centers induce exactly the star.

## Why fewer than $d$ deletions cannot disconnect the host

After at most $d-1$ vertex deletions consider a surviving internal component of size $s\le N$. Its old internal boundary $t$ lies between $ds/40$ and $d(d-1)$, so $s\le40d$. The set $U$ of its lost neighbors has size at most $d-1$. If $a_u$ counts incidences into the component then $\sum_{u\in U}a_u(a_u-1)\le s(s-1)$ by absence of four-cycles. Thus
$$
 d-1\ge |U|\ge t^2/(t+s(s-1))\ge ds/(40^2\cdot41).
$$
This bounds $s$ absolutely. Counting distinct neighbors again gives $|U|\ge s(d-m-s+1)-\binom{s}{2}$ since two vertices share at most one neighbor. For $s\ge2$ this exceeds the budget for large $d$. Two isolated survivors would require at least $2(d-m)-1$ deletions, also impossible, including when they lie in different blocks. Thus every block has one component larger than $N$, with at most one further isolated vertex across all blocks.

Each deletion cuts at most one chain edge. With no isolated survivor on a chain, two interfaces cannot both lose all edges since $2w\ge d$. The cycle therefore still links the large components. An isolated chain port requires all its $d-1$ internal neighbors deleted and none of them is a port. Then only its own chain edge becomes unavailable between large components. An isolated survivor always has a remaining neighbor by degree $d$, necessarily external and in a large component. This proves $d$-vertex-connectivity.

## Probability of a connection along an auxiliary chain

A block succeeds when all its ports communicate internally via open paths. For $v=200\log(d)/d$ every edge opens with conditional probability at least $v/(1+v)$ because its two possible odds are $v$ and $v/q$. The same bound holds after imposing a connection between two terminals, since fixing every other edge makes this increasing constraint either vacuous or forcing an opening. Averaging gives the bound for partial revelations.

Failure puts some port in an open internal component of size $s\le N$. Enumerate connected sets through that port by a traversal of a spanning tree of length $2s-2$ and close the entire boundary. With $O_m(d)$ possible starting ports the failure probability is at most
$$
 \epsilon_d=C_m d\sum_{s\ge1}d^{2s-2}(1+v)^{-ds/40}
 \le d^{-4+o(1)}.
$$
Indeed $d\log(1+v)/40=5\log d+o(1)$, so the first term before multiplying by $C_m d$ is $d^{-5+o(1)}$ and the ratio is $d^{-3+o(1)}$.

Condition on success of the $m$ main blocks at cost at most $m\epsilon_d$ in total variation. All internal components missing the ports give factors independent of exterior choices. Contract the component containing the ports in each main block. A chain now has two terminals. Sum its weights $q^{k_0}v^{|A|}$ over separated and joined terminal states to obtain $U,V$, respectively, with $k_0$ counting components touching neither terminal. On gluing, the terminal components are counted by the outside graph with the specified identification. Consequently the chain acts as a single edge of activity $V/U$ up to a common factor $U>0$.

In the joined sum the law is the chain law conditioned on connection. Both blocks incident with any one interface succeed with probability at least $1-2\epsilon_d$, counting terminals as successes. For such a choice erase every open edge at this interface. Before erasure every interface was nonempty. Afterwards there is just one empty interface, identifying the choice. The incident ports on each side remain joined within their block, and the first and last crossings of a terminal path show that each side reaches its own terminal. Hence one component splits into two terminal components with $k_0$ unchanged. For any resulting state the sum of weights for restoring a nonempty subset is at most its weight times $(1+v)^{w+1}-1$. Counting all choices gives
$$
 L(1-2\epsilon_d)V\le\big((1+v)^{w+1}-1\big)U .
$$
This counts successful choices of interface in expectation, so no simultaneous success of the intermediate blocks is required.

Take $L=\lceil d^2(1+v)^{w+1}\rceil$. Each extra edge then has activity at most $2d^{-2}$ for large $d$, and conditional opening probability at most $2/(qd^2)$. Closing them all costs at most $2m/(qd^2)$ in total variation. Conditional on these closures the law on the edges of $P$ is exact. A closed chain supplies no internal connection between its ends. Thus any open path between main centers projects to a walk in the open subgraph of $P$, and each such walk lifts through the connected ports. The same conditioning controls the edge states and the represented partition jointly.

## Reading the labels

The added center is the center of the main block for the extra vertex of $P$. The remaining centers are its distinct neighbors and represent the target labels. After the two conditionings their partition is the one just computed on $P$. The host has the original unconditioned law. Removing the conditioning changes any event probability by at most the sum of the two costs, by decomposing over the conditioning events and their complements. Adding the encoding error gives $O_{H,q}(v)+m\epsilon_d+2m/(qd^2)=O_{H,q}(\log(d)/d)$ as claimed.

[Sources and related work](references.md)
