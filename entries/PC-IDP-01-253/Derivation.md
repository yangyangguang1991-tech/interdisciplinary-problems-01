# Four neighbors suffice for a sign test

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-253](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-253)

For a finite simple graph with positive finite activities $z_e$ write $\mu(A)\propto q^{k(A)}\prod_{e\in A}z_e$ for the random-cluster law, where $0<q<1$ is fixed and $k$ counts all components including isolated vertices. For four distinct labels $a,b,c,f$ put
$$
 \Delta=\mu(a\sim b,\ c\sim f)-\mu(a\sim b)\mu(c\sim f).
$$
Here $\sim$ means connection by an open path. The sign question for four **distinct** vertices is the one posed by [Left to Solve](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation/agent.txt), motivated by [Çiçeksiz and Ravichandran, Section 6](https://arxiv.org/pdf/2610.00549#page=35).

## An equality of limiting margins

Let $D$ be the supremum of $(-\Delta)_+$ over all such weighted graphs and choices of four labels. Given any sequence of integers $g_d\ge4$, let $D_d$ be the analogous supremum under the following restrictions.

* The graph is simple, bipartite, $d$-regular and $d$-vertex-connected, with girth at least $g_d$.
* Every edge has activity $v=200\log(d)/d$.
* The labels are four different neighbors of the same vertex. Connectivity is measured in the entire graph.

**Theorem.** $D_d\to D$. In particular nonnegativity of all tested covariances along any unbounded subsequence of degrees is equivalent to nonnegativity on all finite weighted graphs at this $q$. This statement does not determine whether $D=0$.

Every test instance belongs to the unrestricted class, giving $D_d\le D$. To prove the reverse limiting bound, take any single weighted target with fixed labels. We show below that its partition can be approximated on neighbors of a common center with total variation error $\eta_d\to0$. Both marginal events and their intersection are functions of that one partition. If their marginal probabilities change from $x,y$ to $x',y'$, then
$$
 |xy-x'y'|\le x|y-y'|+y'|x-x'|\le 2\eta_d .
$$
Including the intersection, the covariance error is at most $3\eta_d$. Hence $\liminf_d D_d\ge(-\Delta)_+$ for each target. Taking the supremum now requires no uniform convergence in the target. In particular a violation of size $\delta>0$ gives a violation of size at least $\delta/2$ whenever $\eta_d<\delta/6$. Restricted tests can therefore be made on any unbounded subsequence.

## A common center at small activity

For each target edge $e$ take $a_e=2\lceil\log(1+z_e)/(2\log(1+v))\rceil$ copies. Add a new center and one star edge to every target vertex. Call the resulting multigraph $P$ and let $m$ be its order. All activities now equal $v$. The star is absent except with probability at most $(m-1)v/q$ since opening odds are at most $v/q$. Conditional on absence its isolated center gives a common factor $q$. Each nonempty bundle then contributes $(1+v)^{a_e}-1\to z_e$ by summing over its subsets, with no change in its endpoint identification. The partition laws converge by finite sums and the positive contribution of the empty set. There are $O(d/\log d)$ copies in total. It remains to realize $P$ by a simple graph preserving the star adjacencies and asymptotically the partition.

## The underlying graph

For context [Tang and Zhang, Section 2](https://arxiv.org/html/2609.11578v2#S2) attach degree-completing graphs at cut vertices. We need high vertex connectivity and give the construction here.

Set $h=g_d+4$, $N=d^{20h}$. We first require a $d$-regular bipartite graph on two sides of size $N$, of girth at least $h$, such that every set of size $s\le N$ has boundary at least $ds/25$. To prove existence start with $d$ independent uniform perfect matchings. For a fixed set with side counts $x\le y$ summing to $s$, boundary below $ds/20$ implies $k=\lceil19ds/40\rceil$ internal edges and hence $dx\ge k$, $y\le21s/40$. Selecting $k$ smaller-side slots and sampling partners without replacement within each matching bounds the probability by
$$
 \binom{dx}{k}(y/N)^k
 \le(20e)^{ds/40}(21s/(40N))^{19ds/40}
 \le e^{-ds/5}(s/N)^{19ds/40}.
$$
The binomial bound uses $dx-k\le ds/40$ and $\binom{a}{t}\le(ea/t)^t$ for positive $t$, with complementary index zero immediate. Summing over at most $(2eN/s)^s$ sets at each size leaves a geometric bound tending to zero.

Any $t\le2h$ specified incidences forming edges, including multiplicities, occur with probability at most $(2d/N)^t$ by choosing matching labels and revealing their slots. Counting cyclic lists of vertices shows that cycles shorter than $h$, including parallel pairs, have expected count at most $\sum_{2\le t<h}(4d)^t$. Their number is at most $(4d)^{2h}$ with high probability. Two intersecting cycles contain two cycles sharing one vertex or three internally disjoint paths with common ends, by taking an excursion off one cycle along the other. Such a pattern with $t\le2h$ edges has $t-1$ vertices. Summing over its $O(h^3)$ possible length choices gives probability $O(h^3(4d)^{2h}/N)=o(1)$. Choose an outcome with the expansion and both cycle properties.

Switch one edge of each short cycle with a spare edge by exchanging their right endpoints. Choose spare edges at distance at least $h$ from all short cycles and each other. This is possible greedily since the forbidden balls through radius $h+1$ contain at most $O(h(4d)^{2h}d^{h+1})=o(N)$ vertices. Switch endpoints are all distinct. From a spare endpoint a segment of unchanged edges to the next switch endpoint in any new cycle has length at least $h$, except to its old partner where it has length at least $h-1$ because their edge lay on no short cycle. Thus all short cycles disappear and none arise. At most one old incidence per vertex is lost, proving the required boundary estimate.

Use one such block per vertex of $P$, ordered with the new center first, and insert $L-1$ intermediate blocks between each pair of consecutive main blocks cyclically. The $L$ interfaces of each chain will have width $w$ or $w+1$ where $w=\lceil d/2\rceil$. Orient the star outward, and each even bundle equally in its two directions. Each directed edge uses a left slot at its tail and a right slot at its head. The cumulative incoming minus outgoing count through the first $j$ blocks is $t_j=j-m$ for $1\le j\le m$. Across each interface of the chain leaving main block $j$ add
$$
 A_j=\lceil(w+t_j)/2\rceil,\qquad B_j=A_j-t_j
$$
left-to-right edges in the forward and backward directions respectively. Both numbers are positive for large $d$. Since $t_j-t_{j-1}$ equals the local imbalance with $t_0=t_m=0$, the incoming and outgoing slot requirements now match at each main block. They also agree in intermediate blocks. Each side requires $O(d)$ slots and at least $w$ since the two adjacent widths sum to at least $2w$.

Each internal edge removed frees one slot per side. In each main block free all star incidences at one representative on the appropriate side. Remove all further required edges individually at distance at least $h$ from previous removals, possible by the ball bound. The vertices with slots are ports, mutually at distance at least $h-2$ internally by separation and by the girth applied to the one or two removed edges between nearby ports. Every port except a star representative supplies only one slot. Use these slots for all prescribed edges. The external graph is a star together with a disjoint matching. Any cycle using an external edge therefore has an internal segment between different ports of length at least $h-2$. The host is simple, bipartite and regular with the required girth, and the leaf representatives are distinct neighbors of a common center. All six pairwise graph distances among the four test labels equal two.

## Vertex deletion

Internally the minimum degree is at least $d-m$ and each set of size $s\le N$ has boundary at least $ds/40$ since at most $m$ incidences per vertex were removed. After deleting at most $d-1$ vertices, a component of size $s\le N$ in a surviving block has old internal boundary $t$ with $ds/40\le t\le d(d-1)$. Hence $s\le40d$. Its deleted neighbors number at least $t^2/(t+s(s-1))\ge ds/(40^2\cdot41)$ by Cauchy-Schwarz on their incidence counts, since no two vertices have two common neighbors. This bounds $s$ absolutely. Subtracting overlaps gives at least $s(d-m-s+1)-\binom{s}{2}$ deleted neighbors, exceeding the budget for $s\ge2$. Two isolated vertices would require $2(d-m)-1$ deletions at minimum. Thus one large component remains in every block, with at most one isolated vertex in all blocks combined.

Each deleted vertex destroys at most one chain edge. Two empty interfaces require at least $2w\ge d$ deletions. If the isolated vertex has a chain edge, all $d-1$ deletions must be its internal neighbors, which are nonports, so only one chain edge becomes unavailable. The large components are therefore linked around the cycle with at most one break. Any isolated survivor has a surviving external neighbor in a large component by degree $d$. This proves vertex connectivity.

## Controlling unwanted connections

Declare a block good when its ports communicate by internal open paths. All conditional opening probabilities are at least $v/(1+v)$ by the odds $v,v/q$. This bound survives conditioning on an increasing connection event, since given all other edges such conditioning can only force an opening. It also survives partial exposure by averaging. Failure puts some port in a component of size $s\le N$, with all boundary edges closed. Each port belongs to at most $d^{2s-2}$ connected sets of that size by traversing a spanning tree. Thus the failure bound at one block is
$$
 \epsilon_d=C_m d\sum_{s\ge1}d^{2s-2}(1+v)^{-ds/40}\le d^{-4+o(1)}
$$
since the first summand is $d^{-5+o(1)}$ and the ratio is $d^{-3+o(1)}$.

Condition on good main blocks and contract their port components. The other internal components have no exterior contact. In a chain sum $q^{k_0}v^{|A|}$ for separated and joined terminals, respectively, to give $U,V$, where $k_0$ counts components touching neither end. Gluing counts terminal components in the exterior, so the effective edge has activity $V/U$. Under the joined sum the two blocks incident to any interface are good except with probability at most $2\epsilon_d$, treating terminals as good. For each good choice erase all open edges at that interface. The two sides of the cut retain contact with their own terminals through their internally joined ports and the initial and final portions of a connecting path. Thus the terminal component splits with no change to $k_0$. The interface erased is the unique empty one. Restoring its nonempty subset costs total multiplier at most $(1+v)^{w+1}-1$. Counting all choices gives
$$
 L(1-2\epsilon_d)V\le ((1+v)^{w+1}-1)U.
$$
Choose $L=\lceil d^2(1+v)^{w+1}\rceil$. The probability any virtual edge opens is at most $2m/(qd^2)$. Conditional on their absence the remaining edge law is precisely that of $P$. Every path between centers projects to an open walk in $P$, and every such walk lifts through the connected main ports. Removing the two conditionings changes partition probabilities by at most $m\epsilon_d+2m/(qd^2)$ since a conditioning costs at most its failure probability. Together with the star and bundle convergence this supplies the simultaneous partition approximation needed for the equality of margins.

[Sources and related work](references.md)
