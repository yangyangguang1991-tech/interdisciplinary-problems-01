# The sharp exponent for a shrinking absolute covariance

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-344](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-344)

## A comparison using merger times

Let an $n$-vertex graph have minimum edge cut at least $d$. Give each edge an independent exponential clock of rate one and open it permanently when it rings. At time $t=\log(1+v)$ this realizes independent edge probability $v/(1+v)$. If $k\ge2$ components remain, their cuts count at least $kd$ incidences. At least $kd/2$ distinct unopened edges can produce a merger. Conditional on the current partition and history their residual lifetimes are independent exponentials by memorylessness. Internal openings do not change the set capable of merging. Hence the holding time until $k-1$ components remain can be coupled from above by a fresh exponential of rate $kd/2$, using inverse distribution functions with the same uniform draw.

The dominating process stopped at one equals in law the maximum of one and the number of survivors among $n$ independent rate-$d/2$ lifetimes. Indeed the waiting rates agree at every level above one. For $J$ original components at time $t$ and $k\ge2$, the survivor count and a union bound over $k$ survivors give
$$
 \Pr(J\ge k)\le\binom nk e^{-tkd/2}\le z^k/k!,\qquad z=n(1+v)^{-d/2}.
$$

## Tilting and measuring covariance

For $0\le q\le Q$ with fixed $Q\ge1$, multiply the independent weights by $q^{J-1}$, interpreting $0^0=1$. For $z\le1$ the normalizer is at least $1-z^2/2$. The tilted disconnection probability is at most
$$
 (1-z^2/2)^{-1}\sum_{k\ge2}Q^{k-1}z^k/k!\le Qe^Q z^2.
$$
The two laws agree conditional on connectivity, so they can be coupled to agree on the smaller connected mass. Their total variation distance is at most the larger disconnection probability, bounded by $Qe^Qz^2$. For two distinct edges the difference of joint probabilities is at most this distance and the difference of products of marginals at most twice it by telescoping. Since independent covariance is zero, an absolute covariance at least $\delta>0$ forces
$$
 n\ge (1+v)^{d/2}\sqrt{\delta/(3Qe^Q)}.
$$
For $z>1$ this inequality follows immediately from $\delta\le1$.

## Balancing an ordered ring of blocks

Let $H$ be a fixed connected loopless multigraph on $m\ge2$ vertices with a designated spanning tree. Give each vertex one main block in a cyclic order. Give every block a left and right side, with one available slot per side for each internal edge removed. Orient tree edges from one tree color to the other and remaining edges arbitrarily. Edge tails use left slots and heads right slots. All tree incidences in any one block use its center, on the prescribed side. All other incidences use distinct noncentral ports.

Let $i_j,o_j$ be indegree and outdegree. Put $t_0=0$, $t_j=\sum_{\ell\le j}(i_\ell-o_\ell)$ so $t_m=0$. For strip $j$ from block $j$ to its cyclic successor use
$$
 w=\lceil d/2\rceil,\quad A_j=\lceil(w+t_j)/2\rceil,\quad B_j=A_j-t_j.
$$
Across each of its $L\ge2$ successive interfaces use $A_j$ edges from preceding left to next right and $B_j$ in reverse orientation. Their sum is $w$ or $w+1$ and both are positive for large $d$, as $|t_j|\le|E(H)|$. At main block $j$ the left demand minus right demand equals
$$
 o_j+B_{j-1}+A_j-i_j-A_{j-1}-B_j=o_j-i_j+t_j-t_{j-1}=0.
$$
Intermediate blocks use $A_j+B_j$ slots per side. Hence deleting exactly the common demand on each block frees the correct number of slots. Assign all strip slots to noncentral ports. Each such port has one slot, so strip edges collectively form a matching. For $m=2$ the two strips use disjoint intermediate blocks. Parallel edges of $H$ have distinct endpoint pairs in the host.

## Preparing external slots

In a simple bipartite graph on $2N$ vertices of girth at least $h$, degree $d$ and boundary at least $ds/25$ on sets of size $s\le N$, delete a prescribed $O(d)$ edges. Allow up to a fixed $D_0\ge1$ of them at one center, with all other deletions disjoint and at distance at least $h$ from previous deletions. For $N=d^{20h}$ the forbidden vertices number $O(d^{h+2})=o(N)$, so each choice is possible. Every deleted edge gives one available slot in each bipartition class. Call vertices with slots ports.

Two distinct ports are at distance at least $h-2$ in the remaining graph. For endpoints of one deleted edge restore that edge to a hypothetical shorter path to obtain a short cycle. For two neighbors of the center restore the two removed edges. If the hypothesized path passes through the center, use its initial segment to the center and just one deleted edge. Ports of separated deletions already had distance at least $h$. Minimum degree stays at least $d-D_0$. A cut loses at most $D_0s$ incidences, leaving boundary at least $ds/40$ for $d\ge(200/3)D_0$.

## Counting neighbors after deletion

Take disjoint simple blocks of $2N$ vertices each with $N=d^{20h}$, girth $h\ge8$ or larger, internal degrees between $d-D_0$ and $d$ for fixed $D_0$, and internal boundary at least $ds/40$ on every $s$-set with $s\le N$. Delete at most $d-1$ vertices globally. If a residual internal component has size $s\le N$, all its original external neighbors $U$ in that block were deleted. Its boundary $t$ therefore satisfies $ds/40\le t\le d(d-1)$, so $s\le40d$. If $n_u$ counts neighbors in the component, $\sum_{u\in U}\binom{n_u}2\le\binom s2$ because a pair of vertices has at most one common neighbor. Hence
$$
 d-1\ge |U|\ge t^2/(t+s(s-1))\ge ds/(40^2\cdot41)
$$
using $\sum n_u=t$, Cauchy-Schwarz, $t\le ds$ and $s\le40d$. Thus $s$ is bounded absolutely. Now $|U|\ge s(d-D_0-s+1)-\binom s2$ by subtracting repeated neighbors. This exceeds $d-1$ for bounded $s\ge2$ and sufficiently large $d$. Two isolated vertices would need at least $2(d-D_0)-1>d-1$ deletions, even if in different blocks. Every block therefore has a unique component larger than $N$, and at most one singleton occurs globally.

## Joining the large components

Suppose those blocks form a cyclic ring with at least $\lceil d/2\rceil$ edges on each interface. Assume all interface edges together are a matching, each noncentral port has one external edge, centers use only designated tree edges, ports are mutually nonadjacent within a block, and the completed host is simple and $d$-regular. Without an internal singleton, deleting fewer than $d$ vertices destroys at most $d-1$ matching edges, so at most one entire interface can be lost. A cycle minus one link is connected.

An internal singleton cannot be a nonport because that would require deleting all $d$ neighbors. For a singleton center the matching edges are unaffected by its isolation, and the same interface count applies. A singleton noncentral port requires deletion of all $d-1$ internal neighbors, none a port. Thus no deletion touches an interface edge and discarding the singleton temporarily costs at most one such edge. The large components remain joined. The singleton has $d$ distinct original neighbors, so at least one survives. It must be an external neighbor and belongs to a large component since no second singleton exists. This proves connectivity after every allowed deletion. The degree bound gives vertex connectivity exactly $d$ in this graph of order greater than $d+1$.

## Local port reliability

On a finite connected host use weights $q^{k-1}v^{|A|}$ for an edge set $A$ with $k$ components, with $0^0=1$. Assume $a\le v\le b$, $a>0$, $0\le q\le Q$. Conditional opening odds for a single edge are $v$ if its endpoints already communicate and $v/q$ otherwise. At zero a necessary connection is forced. The same lower bound $\rho=a/(a+\max(1,Q))$ on opening probability holds under an additional increasing constraint such as terminal connection, since it can only exclude a closed alternative at fixed other edges. Averaging gives the bound under partial exposure.

Suppose a block on $2N$ vertices has maximum degree $d$, at most $Cd$ designated ports, and internal boundary at least $ds/40$ on every $s$-set for $s\le N$. If the ports fail to communicate internally, some port has internal open component of size $s\le N$. For a fixed port there are at most $d^{2s-2}$ connected sets of size $s$ containing it, by encoding a depth-first traversal of a spanning tree. For each, sequential exposure bounds the probability all internal boundary edges are closed by $(1-\rho)^{ds/40}$. Therefore the probability of failure is at most
$$
 \varepsilon_d=Cd\,\frac{(1-\rho)^{d/40}}{1-d^2(1-\rho)^{d/40}}=e^{-\Omega(d)}
$$
for large $d$, without a factor for the total size of the block.

## A sharper failure probability

Fix $v>0$, $q\ge0$, $q\ne1$, and edge distance $r\ge1$. Use as $H$ the path of $r+2$ edges in path order around the ring, taking its two outer edges as probes. Choose $h=\max(8,g+3,2|V(H)|+4)$, $N=d^{20h}$ and blocks as constructed by short-cycle repair of independent matchings. External edges alone form a tree and isolated edges. Distinct ports are at internal distance at least $h-2$, proving girth at least $g$ and preserving the distance $r$.

If no internal open component exceeds $N$ vertices, a union of components has size in $[N/2,N]$, by adding smaller components successively when necessary. The probability is bounded by $2^{2N}(1-\rho)^{dN/80}$ by the internal boundary estimate. Otherwise remove the unique large open component, and consider the connected set $S$ of a missed port in the remaining underlying internal graph, of size $s\le N$. Its entire internal boundary of size $t$ is closed and all outside neighbors communicate off $S$. For fixed $S$, expose all edges except this boundary. The latter communication is now measurable. Compared with closing the entire boundary, any opened subset of size $j$ has weight ratio at least $v^j/\max(1,q)^s$ since it reduces the component count by at most $s$. At zero use upward closure of connected spanning states. Thus the conditional probability of closure is at most $\max(1,q)^s(1+v)^{-t}$ whenever closure is possible and the outside neighbors communicate.

Use $t\ge d-D_0$ for $s=1$, $t\ge s(d-D_0-s+1)$ through $s=99$ and $t\ge ds/40$ thereafter. With at most $O(d)d^{2s-2}$ choices, the first term is $O(d(1+v)^{-d})$, the next finitely many are smaller, and the geometric tail starts at exponent $100d/40$, absorbing all polynomial factors. This proves the same bound for any block failure.

## An exact cycle determinant

Write $B=(1+v)^{d/2}$ and take $L\ge d^2$ with $\tau=L/B\to0$. Conditioning all blocks good costs $O(Ld/B^2)=o(\tau^2)$ in total variation. Contract each communicating port set. Each additional cycle link consists of $L$ series bundles of width $b_i=\lceil d/2\rceil$ or one more, hence has reciprocal activity
$$
 X_i=\frac{(1+q/((1+v)^{b_i}-1))^L-1}{q}\asymp\tau
$$
by the binomial lower bound and exponential upper bound, taking the derivative at zero for $q=0$. The formula follows by counting nonempty omitted sets of segments, where $j$ omitted segments give reduced separated power $q^{j-1}$.

Divide the four probe-state masses by all cycle activities and omit the two probe activities. At either probe position $i=e,f$ the column of connected weights is $b'_i=(1,1+X_i)^{\mathsf T}$ and adding $q$ times the column of absent weights gives $a_i=(1+qX_i,1+X_i)^{\mathsf T}$. For the $r$ internal positions $I$ and return position $o$ put
$$
 A=(1+qX_o)\prod_{i\in I}(1+v+(v+q)X_i),\quad
 D=\prod_{i\in I}(1+v+vX_i).
$$
With $k>0$ missing positions a cycle has $k$ components. With none missing it has one, so correcting that single case yields $qZ=Aa_ea_f^{\mathsf T}+(q-1)Db'_e(b'_f)^{\mathsf T}$. Since $\det[a_i,b'_i]=qX_i(1+X_i)$,
$$
 \det Z=(q-1)AD X_eX_f(1+X_e)(1+X_f).
$$
Polynomial continuation includes zero. Restore probe factors by multiplying this determinant by $v^2$ and dividing by the squared total mass tending to $(1+v)^{2r+4}$. The absolute covariance is at least $c_0\tau^2$ for some fixed $c_0>0$ even after undoing the conditioning, which costs at most three times its total variation error.

For a margin $\delta_d\downarrow0$ choose $L=\lceil C\max(d^2,B\sqrt{\delta_d})\rceil$ with fixed sufficiently large $C$. Then $\tau\to0$ and $c_0\tau^2\ge\delta_d$. The order $2N|V(H)|L$ together with the lower bound gives
$$
 \log n_d=\max(0,\tfrac d2\log(1+v)+\tfrac12\log\delta_d)+O(g\log d).
$$
Here $n_d$ is the minimum order in the specified host class for the required absolute margin $\delta_d>0$ tending to zero, with fixed $v>0$ and $q\ne1$. For $g=o(d/\log d)$ the difference of the two sides after division by $d$ tends to zero. A limiting rate follows whenever the clipped expression divided by $d$ has a limit. The upper witness has sign $q-1$, a qualification for questions about positive margins.

[Sources and related work](references.md)


## Construction used in the preceding argument

## Statement

Fix a connected loopless multigraph $H$ on $m\ge2$ vertices and a spanning tree. For common activity $v\in[a,b]$ with $a>0$, $0\le q\le Q$, and fixed $A>0$, we give a simple bipartite $d$-regular, $d$-vertex-connected realization of girth at least $g\ge4$ with joint edge law error $O(d^{-A})$ for sufficiently large $d$. Set $h=\max(8,g+3,2m+4)$.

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

## Preparing external slots

In a simple bipartite graph on $2N$ vertices of girth at least $h$, degree $d$ and boundary at least $ds/25$ on sets of size $s\le N$, delete a prescribed $O(d)$ edges. Allow up to a fixed $D_0\ge1$ of them at one center, with all other deletions disjoint and at distance at least $h$ from previous deletions. For $N=d^{20h}$ the forbidden vertices number $O(d^{h+2})=o(N)$, so each choice is possible. Every deleted edge gives one available slot in each bipartition class. Call vertices with slots ports.

Two distinct ports are at distance at least $h-2$ in the remaining graph. For endpoints of one deleted edge restore that edge to a hypothetical shorter path to obtain a short cycle. For two neighbors of the center restore the two removed edges. If the hypothesized path passes through the center, use its initial segment to the center and just one deleted edge. Ports of separated deletions already had distance at least $h$. Minimum degree stays at least $d-D_0$. A cut loses at most $D_0s$ incidences, leaving boundary at least $ds/40$ for $d\ge(200/3)D_0$.

## Balancing an ordered ring of blocks

Let $H$ be a fixed connected loopless multigraph on $m\ge2$ vertices with a designated spanning tree. Give each vertex one main block in a cyclic order. Give every block a left and right side, with one available slot per side for each internal edge removed. Orient tree edges from one tree color to the other and remaining edges arbitrarily. Edge tails use left slots and heads right slots. All tree incidences in any one block use its center, on the prescribed side. All other incidences use distinct noncentral ports.

Let $i_j,o_j$ be indegree and outdegree. Put $t_0=0$, $t_j=\sum_{\ell\le j}(i_\ell-o_\ell)$ so $t_m=0$. For strip $j$ from block $j$ to its cyclic successor use
$$
 w=\lceil d/2\rceil,\quad A_j=\lceil(w+t_j)/2\rceil,\quad B_j=A_j-t_j.
$$
Across each of its $L\ge2$ successive interfaces use $A_j$ edges from preceding left to next right and $B_j$ in reverse orientation. Their sum is $w$ or $w+1$ and both are positive for large $d$, as $|t_j|\le|E(H)|$. At main block $j$ the left demand minus right demand equals
$$
 o_j+B_{j-1}+A_j-i_j-A_{j-1}-B_j=o_j-i_j+t_j-t_{j-1}=0.
$$
Intermediate blocks use $A_j+B_j$ slots per side. Hence deleting exactly the common demand on each block frees the correct number of slots. Assign all strip slots to noncentral ports. Each such port has one slot, so strip edges collectively form a matching. For $m=2$ the two strips use disjoint intermediate blocks. Parallel edges of $H$ have distinct endpoint pairs in the host.

## Counting neighbors after deletion

Take disjoint simple blocks of $2N$ vertices each with $N=d^{20h}$, girth $h\ge8$ or larger, internal degrees between $d-D_0$ and $d$ for fixed $D_0$, and internal boundary at least $ds/40$ on every $s$-set with $s\le N$. Delete at most $d-1$ vertices globally. If a residual internal component has size $s\le N$, all its original external neighbors $U$ in that block were deleted. Its boundary $t$ therefore satisfies $ds/40\le t\le d(d-1)$, so $s\le40d$. If $n_u$ counts neighbors in the component, $\sum_{u\in U}\binom{n_u}2\le\binom s2$ because a pair of vertices has at most one common neighbor. Hence
$$
 d-1\ge |U|\ge t^2/(t+s(s-1))\ge ds/(40^2\cdot41)
$$
using $\sum n_u=t$, Cauchy-Schwarz, $t\le ds$ and $s\le40d$. Thus $s$ is bounded absolutely. Now $|U|\ge s(d-D_0-s+1)-\binom s2$ by subtracting repeated neighbors. This exceeds $d-1$ for bounded $s\ge2$ and sufficiently large $d$. Two isolated vertices would need at least $2(d-D_0)-1>d-1$ deletions, even if in different blocks. Every block therefore has a unique component larger than $N$, and at most one singleton occurs globally.

## Joining the large components

Suppose those blocks form a cyclic ring with at least $\lceil d/2\rceil$ edges on each interface. Assume all interface edges together are a matching, each noncentral port has one external edge, centers use only designated tree edges, ports are mutually nonadjacent within a block, and the completed host is simple and $d$-regular. Without an internal singleton, deleting fewer than $d$ vertices destroys at most $d-1$ matching edges, so at most one entire interface can be lost. A cycle minus one link is connected.

An internal singleton cannot be a nonport because that would require deleting all $d$ neighbors. For a singleton center the matching edges are unaffected by its isolation, and the same interface count applies. A singleton noncentral port requires deletion of all $d-1$ internal neighbors, none a port. Thus no deletion touches an interface edge and discarding the singleton temporarily costs at most one such edge. The large components remain joined. The singleton has $d$ distinct original neighbors, so at least one survives. It must be an external neighbor and belongs to a large component since no second singleton exists. This proves connectivity after every allowed deletion. The degree bound gives vertex connectivity exactly $d$ in this graph of order greater than $d+1$.

## Local port reliability

On a finite connected host use weights $q^{k-1}v^{|A|}$ for an edge set $A$ with $k$ components, with $0^0=1$. Assume $a\le v\le b$, $a>0$, $0\le q\le Q$. Conditional opening odds for a single edge are $v$ if its endpoints already communicate and $v/q$ otherwise. At zero a necessary connection is forced. The same lower bound $\rho=a/(a+\max(1,Q))$ on opening probability holds under an additional increasing constraint such as terminal connection, since it can only exclude a closed alternative at fixed other edges. Averaging gives the bound under partial exposure.

Suppose a block on $2N$ vertices has maximum degree $d$, at most $Cd$ designated ports, and internal boundary at least $ds/40$ on every $s$-set for $s\le N$. If the ports fail to communicate internally, some port has internal open component of size $s\le N$. For a fixed port there are at most $d^{2s-2}$ connected sets of size $s$ containing it, by encoding a depth-first traversal of a spanning tree. For each, sequential exposure bounds the probability all internal boundary edges are closed by $(1-\rho)^{ds/40}$. Therefore the probability of failure is at most
$$
 \varepsilon_d=Cd\,\frac{(1-\rho)^{d/40}}{1-d^2(1-\rho)^{d/40}}=e^{-\Omega(d)}
$$
for large $d$, without a factor for the total size of the block.

## Exact reduction at two terminals

Suppose a connected network shares precisely two distinct terminals with an ambient graph. Write $S$ for its sum over separated terminal states with internal weight $q^{k-2}\prod v_e$, and $T$ for its sum over connected terminal states with weight $q^{k-1}\prod v_e$. Here $k$ includes all components of the network, including those containing terminals. Both sums are polynomials positive at zero, witnessed by a spanning tree and its deletion of one edge on the terminal path.

Fix an ambient configuration with $l$ components. A separated state gives $l+k-2$ components after identification. A connected state gives $l+k-1$ when ambient terminals already communicate and $l+k-2$ otherwise. Thus the full weight with component exponent reduced by one is exactly the contribution of the ambient configuration with one extra edge of activity $T/S$, times $S$. Indeed a present extra edge changes $l$ to $l$ or $l-1$ in the two cases. This identity has no negative exponent when written with the actual component counts. It extends to $q=0$ by continuity since $S(0)>0$. Any prescribed ambient indicator event is preserved after normalization.

## Charging an erasure to a unique interface

Consider a chain with its end blocks contracted separately to terminals and $L$ interfaces, each of $b_0$ edges, and no edges bypassing an interface. Under the measure defining $T$ each interface carries at least one open edge. For a specified interface the two adjacent blocks have communicating ports with probability at least $1-2\varepsilon_d$ by the local reliability estimate. Erase every open edge of that interface in such a state. The two terminal sides separate. All erased endpoints on each side already communicated internally, so exactly one component has been split into two. In particular the exponent $k-1$ before erasure equals the separated exponent $(k+1)-2$ after it.

The erased interface is the unique empty one in the image. At most all nonempty subsets of its edges can be restored, with total weight multiplier at most $(1+v)^{b_0}-1$. Summing over pairs of a state and an eligible interface gives
$$
 L(1-2\varepsilon_d)T\le ((1+v)^{b_0}-1)S .
$$
The argument counts good incidences in expectation and uses no requirement that every intermediate block succeed simultaneously.

## Uniform approximation of an entire edge law

Assume a fixed connected graph $H$ on $m$ vertices has been represented with one main block per vertex. Its original edge indicators are retained between the ports. Between successive blocks around a ring use $m$ strips of length $L$ and width at most $w+1$, $w=\lceil d/2\rceil$. Condition only on internal communication of the main ports in each main block. The total variation cost is at most $m\varepsilon_d$ by coupling with the original law on this event. In each main block the internal components missing the ports produce the same factors for every external configuration. Contract the port component and sum over the other internal components. Applying the two-terminal law separately to every strip gives $H$ with $m$ additional edges of activities at most
$$
 \eta=\frac{(1+b)^{w+1}}{L(1-2\varepsilon_d)} .
$$

Take $\eta\le1$. An original spanning tree with no added edges contributes at least $a^{m-1}$ to the reduced normalization, also at $q=0$. All terms with an added edge contribute in total at most $2^{m+|E(H)|}\max(1,b)^{|E(H)|}\max(1,Q)^{m-1}\eta$. Conditioning these edges closed therefore costs $O_H(\eta)$ with dependence on the compact parameter bounds. Their closure recovers exactly the joint law on $H$. Taking $L=\lceil d^A(1+b)^{w+1}\rceil$ gives total variation error $O(d^{-A})$ for any fixed $A>0$.

## Order and distances

Use one prepared block per main vertex and $L-1$ intermediate blocks on each strip. The preceding balancing rule gives exactly the degree and slot requirements used in the deletion proof. External edges form a tree on the designated centers and otherwise isolated edges. Any cycle leaving a block must therefore have an internal segment between distinct ports, of length at least $h-2$. Purely internal cycles have length at least $h$. A shortcut between two centers leaving the tree would require the same internal segment and hence would be longer than the tree distance, at most $m-1$. Thus the represented tree distances are exact. The order is $2NmL$, giving logarithm at most $(d/2)\log(1+b)+O(g\log d)$ with constants depending on the fixed graph and parameter bounds. The non-tree edges are represented as indicators at distinct host edges without requiring shared tree endpoints.
