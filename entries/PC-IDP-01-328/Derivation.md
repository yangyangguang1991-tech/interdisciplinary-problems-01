# Uniform positive covariance on a compact interval

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-328](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-328)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## Polynomial orientation

Put $P=(Z_{10}Z_{01}-Z_{00}Z_{11})/(1-q)$. At $q=1$ all four $Z$ equal $\prod_e(1+v_e)$, so $P$ is a polynomial in all variables. Each single row has degree at most seven in $q$ and is multiaffine in the activities. Thus $P$ has degree at most thirteen in $q$ and at most two in each activity. The covariance is $-ab(1-q)P/T^2$. For $0\le q<1$ its sign is the opposite of that of $P$.

## Computing the four rows

For each subset of the fifteen base edges merge the corresponding vertex labels. Let $k$ be the number of distinct final labels minus one. Let $a_0,b_0$ be the indicators that the two endpoints of the respective probes have different labels. Let $i_0$ indicate that both indicators are one and the two unordered sets of endpoint labels agree. The exponents in rows $00,10,01,11$ are
$$
 k,\quad k-a_0,\quad k-b_0,\quad k-a_0-b_0+i_0.
$$
Indeed in the last case exactly one merge is redundant when $i_0=1$. Store these exponents together with the five counts of absent edges. There are respectively $900,860,956,895$ distinct keys after collecting identical terms. A record of multiplicity $m$, absence vector $u$ and exponent $k'$ contributes
$$
 m q^{k'}\prod_{j=1}^5 z_j^{n_j-u_j},\qquad n=(6,3,2,1,3)
$$
for group activities $z_j$. Equivalently multiply the row by $\prod_j X_j^{n_j}$ with $X_j=1/z_j$ to obtain the monomial $m q^{k'}X^u$.

## A reproducible positive-coefficient allocation

Set $F=(\prod X_i^{2n_i})P$. For $S\subseteq\{1,\ldots,5\}$ form $H_S=2F_q+\sum_{i\in S}X_i^2F_{X_i}$. Each term $c q^j X^e$ contributes $2jc$ at $(j-1,e)$ if $j>0$ and $e_i c$ at $(j,e+\mathbf e_i)$ for $i\in S$. Construct $F$ by the reciprocal row products and cumulative summation in $q$ to divide by $1-q$. Among its $11417$ nonzero coefficients there are $22$ negatives at degree zero and two at degree one, none higher. Thus all coefficients of $H_S$ in degrees two and above are nonnegative.

The following finite integer algorithm specifies the certificate for both remaining degrees of each $H_S$, with no external payment table. Collect like terms first. Scale coefficients by $10^8$, write positive balances $a_u$ and absolute negative demands $b_e$. For every demand fix the list of pairs of initial positive keys $u,v$ with $u+v=2e$ and $u<e$ in lexicographic order. For each unprocessed demand compute
$$
 V_e=2\sum_{u,v}\lfloor\sqrt{a_u a_v}\rfloor .
$$
Choose the least pair $(V_e/b_e,e)$ in lexicographic order by rational comparison. Check $V_e>b_e>0$. For each listed pair deduct $x=\lceil a_u b_e/V_e\rceil$ and $y=\lceil a_v b_e/V_e\rceil$ from the respective balances, checking nonnegativity. Require the sum of $2\lfloor\sqrt{xy}\rfloor$ over this list to be at least $b_e$. Remove this demand, recompute the capacities, and repeat. Check a positive remaining balance sum in each row. Each list has disjoint pairs since $u$ determines its unique partner. The finite totals are $64$ rows, $576$ demands and $4664$ pairs counted with use. All square roots here mean integer square roots rounded down.

Indeed $xX^u+yX^v\ge2\lfloor\sqrt{xy}\rfloor X^e$ at positive reciprocal activities by the arithmetic-geometric mean inequality. The balance check prevents reuse. Each row is strictly positive by its leftover positive term. Therefore $H_S>0$ for all $q\ge0$ and positive $X$.

## Admissible motion

Let $0\le2X_i'\le X_i^2$ along a differentiable path with all $X_i>0$. Assign independent inclusion probabilities $p_i=2X_i'/X_i^2$ to the indices of a random subset $S$. Its expected $H_S$ equals $2F_q+\sum_i p_i X_i^2F_{X_i}=2\,dF/dq$. Positivity at all thirty-two corners therefore implies strict increase, including when some probabilities are zero or one. This computation uses the scaled polynomial $F$. Its positive scaling factor preserves signs but generally changes derivatives.

## Bundle and path identities

For a network on two terminals with private internal vertices, divide separated weights $q^k$ by $q^2$ and connected weights by $q$, retaining all edge factors. The ratio of the reduced connected sum to the reduced separated sum is its effective activity. This follows by gluing to an arbitrary configuration at the terminals and counting the components removed by identification. The connected case removes one component if both external terminals already communicate, and two otherwise. The separated case removes two. The reduced sums are polynomials with positive constant terms for a connected network, so replacement extends to zero.

A bundle of $m$ parallel edges of activity $v>0$ has effective activity $(1+v)^m-1$, by summing all nonempty subsets. For a chain of effective edges of reciprocal activities $x_i$, all edges present give connection. Omitting $j\ge1$ edges gives $j+1$ components and reduced exponent $j-1$, so the reciprocal effective activity is
$$
 X(q)=\frac{\prod_i(1+q x_i)-1}{q}=\sum_{j\ge1}e_j(x)q^{j-1}.
$$
Here $e_j$ is the elementary symmetric polynomial and $X(0)=\sum_i x_i$.

## The derivative of a series chain

For fixed positive $x_i$ all coefficients of $X$ are nonnegative, so $X'\ge0$. In $X^2$ the coefficient of $q^{j-2}$ includes a contribution $(2^j-2)e_j$ from all ways of splitting a $j$-element subset into two ordered nonempty disjoint parts. The remaining products have nonnegative coefficients. Since $2^j-2\ge2(j-1)$ for $j\ge2$, this proves $2X'\le X^2$ coefficientwise. Equivalently for joining subchains $X,Y$, the reciprocal is $Z=X+Y+qXY$. The inequalities on $X,Y$ imply $Z'\ge0$ and
$$
 Z^2-2Z'\ge qXY(X+Y)+q^2X^2Y^2\ge0.
$$
The argument covers constant parallel bundles as the individual segments.

## A single graph throughout the interval

Put $\tau=112075/10^{10}$ and $z^*=10^{-8}(3361440,7829674,53583,1531163,119260)$. Substitution in the reciprocal polynomial at $X_i^*=1/z_i^*$ gives $F(\tau,X^*)<0$. An exact sign check sums the terms $c\tau^j\prod_i(X_i^*)^{e_i}$ after multiplying by $10^{90}\prod_i(10^8 z_i^*)^{2n_i}$. All exponents $j$ are at most nine.

For common activity $v>0$ choose an integer $k$ and bundle activity $B=(1+v)^k-1$. Replace each base edge of group $i$ by a chain of $\ell_i=\lceil\log(1+\tau X_i^*)/\log(1+\tau/B)\rceil$ such bundles with private interior vertices. Give the probes activity $v$. At the endpoint the reciprocal activity satisfies
$$
 1+\tau X_i^*\le1+\tau X_i(\tau)<(1+\tau X_i^*)(1+\tau/B).
$$
As $k\to\infty$ the endpoint activities converge to the target, so a fixed finite $k$ makes the endpoint value strictly negative. Keep this graph unchanged. The series derivative bounds and admissible motion prove $F(q,X(q))\le F(\tau,X(\tau))<0$ on $[0,\tau]$. All reduction factors stay positive at zero. Thus the probe covariance is positive on the entire interval and its minimum is positive by continuity.

## Nonzero margin in a finite graph

Fix $v>0$ and a compact interval of cluster parameters. Assume a fixed connected loopless multigraph $H$ of common activity $v$ has covariance of two disjoint edge indicators at least $\gamma>0$ uniformly there. Choose a shortest path joining the endpoint sets. This path and both probes are acyclic since the interior of a shortest path avoids both endpoint sets. Extend them to a spanning tree. Use tree centers as the endpoints in the regular realization with $h=\max(8,g+3,2|V(H)|+4)$ and $N=d^{20h}$. Any path leaving the tree between centers uses an internal segment between distinct ports of length at least $h-2$, exceeding the tree diameter. Hence the probe distance is preserved.

A total variation error $\epsilon$ changes the joint indicator probability by at most $\epsilon$ and the product of the two marginal probabilities by at most $2\epsilon$. Thus the realization has covariance at least $\gamma-3\epsilon$ uniformly. In particular it exceeds any fixed smaller margin for all sufficiently large degrees.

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

## Fixing one host

Apply the construction to the single multigraph selected above. The minimum covariance on $[0,112075/10^{10}]$ is a suitable $\gamma$. With $a=b=v$, choose the large degree threshold so the total variation error is below $\gamma/6$. For every larger degree the same host for all points of that interval has covariance at least $\gamma/2$. The parameter interval is fixed prior to choosing the host.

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
