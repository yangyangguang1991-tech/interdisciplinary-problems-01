# Global vertex connectivity and distances

The proposed sparse realization retains $d$-regularity, $d$-vertex connectivity and the specified tree distances.

Check that every isolated survivor inside a damaged block has a surviving external neighbor. A ring argument about main components alone is insufficient.

## Setting

Can a finite edge law be realized with large girth, degree and vertex connectivity? We separate exact network identities from large-degree realization requirements.

## Edge observables under graph replacement

For a connected graph the weight $q^{k(A)-1}v^{\#A}$ has a well-defined limit at $q=0$ supported on connected spanning sets. With two attachment vertices let $S,T$ be the ordinary total masses for their separation and connection using weight $q^{k(A)}$. The reduced quantities $S/q^2$ and $T/q$ are polynomials. Their ratio $(T/q)/(S/q^2)$ is the effective activity. Indeed if the attachment vertices are already joined, an internal connecting state reduces the joint component count by one, otherwise by two. This proves the replacement at positive $q$ and extends by polynomial continuity wherever the reduced denominator stays positive.

For a path of length $L$ at common activity $v$, reduction gives $q/((1+q/v)^L-1)$ at positive $q$ and $v/L$ at zero. Bernoulli's inequality yields the uniform bound $v/L$. This path calculation illustrates the relevant scale. A wide strip with internal clusters requires a separate cut argument.

For a graph of minimum cut $d$ the quotient by any $k\ge2$ current components has at least $kd/2$ crossing edges by summing degrees. If independent exponential clocks of rate one merge adjacent components, the conditional waiting time is bounded stochastically by an exponential of rate $kd/2$. Iterating by conditional quantiles bounds the total merger time by a sum of independent exponentials with these rates. To tilt this comparison by $q^{k-1}$ above one requires the tail estimate proved in this study. If a joint-law approximation has total variation error $\epsilon$, any two indicator covariances differ by at most $3\epsilon$, since the product of the means changes by at most $2\epsilon$. Thus a margin $\delta>0$ persists under error less than $\delta/3$.

The complement of a connected spanning set is independent in the cographic matroid since the original set contains a basis of the graphic matroid. The weight at $v=1/x$ becomes a constant times $x^{\#I}$ and $\operatorname{Cov}(1-X,1-Y)=\operatorname{Cov}(X,Y)$. The construction below supplies the required connected examples.

## A quantitative obstruction at a shrinking margin

Suppose the minimum edge cut of the host is at least $d$, its order is $n$, every edge has activity $v>0$, and $0\le q\le Q$ for fixed $Q\ge1$. At $q=0$ a connected spanning edge set $A$ has weight proportional to $v^{|A|}$. This is the law with independent odds $v$ conditioned on connectivity. Set $z=n(1+v)^{-d/2}$. In particular this argument applies to graphs of vertex connectivity $d$. We give the tail argument needed to handle the change of measure.

Let independent rate-one clocks open the edges by time $t=\log(1+v)$. Denote the number of components by $J$. Whenever there are $k\ge2$ components, at least $kd/2$ unopened edges join different components. By memorylessness the holding time until the next merger is conditionally exponential with rate at least $kd/2$, regardless of internal openings. Couple successive holding times by independent uniforms and the inverse exponential distribution. This dominates the component count from above by a pure death process starting at $n$ with rates $kd/2$ stopped at one. The unstopped process counts surviving independent rate-$d/2$ lifetimes, hence

$$
\Pr(J\ge k)\le \Pr(\operatorname{Bin}(n,e^{-td/2})\ge k)
                 \le z^k/k!\qquad(k\ge2).
$$

The last inequality counts $k$-subsets of survivors.

The random-cluster law tilts the independent law by $q^{J-1}$, with $0^0=1$. Conditional on connectivity the two laws coincide. Thus their total variation distance is at most the larger of their two disconnection probabilities by coupling the common conditional part. For $z\le1$, the normalizer is at least $1-z^2/2$, and the tilted disconnection probability is at most

$$
\frac{\sum_{k\ge2}Q^{k-1}z^k/k!}{1-z^2/2}
 \le Qe^Q z^2 .
$$

Two different independent edge indicators have covariance zero. Consequently, if the absolute covariance in the tilted law is at least $\delta_d>0$, then

$$
n\ \ge\ (1+v)^{d/2}\sqrt{\delta_d/(3Qe^Q)}.
$$

For $z>1$ this is immediate from $\delta_d\le1$. For a subexponentially vanishing margin, $-\log\delta_d=o(d)$, the lower size exponent is therefore still $\log(1+v)/2$. Any fixed-margin construction achieving that exponent automatically supplies the matching upper bound for every eventually smaller margin under the same graph restrictions. For $\delta_d=\exp(-\alpha d+o(d))$ the lower exponent becomes $\max(0,(\log(1+v)-\alpha)/2)$. A two-probe construction below supplies an upper bound with the same exponential rate for absolute covariance. The use of the merger comparison follows the reliability approach of Lomonosov and Polesskii as presented by Karger.

## Regular bipartite realization

Let $H$ be a fixed connected loopless multigraph on $m\ge2$ vertices, and choose a spanning tree $F$. Uniformly over $0<a\le v\le b<\infty$ and $0\le q\le Q<\infty$, the joint law of the edge indicators of $H$ at common activity $v$ can be approximated in total variation with error $O(d^{-A})$ for any fixed $A>0$. The host can be simple, bipartite, $d$-regular, $d$-vertex-connected and of girth at least $g$, for any integer $g\ge4$ and every sufficiently large $d$, with

$$
\log |V(G)|\le (d/2)\log(1+b)+O_{H,a,b,Q,A}(g\log d).
$$

The injection on tree edges is induced by vertices and preserves the tree distances. The other edge indicators are read at distinct edges, whose endpoints can differ from the tree representatives. This is important when $H$ has short cycles. Tang and Zhang's degree completion at cut vertices is a different construction.

**Base blocks.** 
Let $h=\max(8,g+3,2m+4)$ and $N=d^{20h}$. Start with $d$ independent uniform perfect matchings between two sets of $N$ vertices. For a fixed set of size $s\le N$ with side sizes $x\le y$, a boundary below $ds/20$ requires at least $k=\lceil19ds/40\rceil$ internal edges and hence $x\ge19s/40$, $y\le21s/40$. Choosing the $k$ slots on the smaller side and using sampling without replacement gives probability at most

$$
\binom{dx}{k}(y/N)^k\le(20\mathrm e)^{ds/40}
 (21s/(40N))^{19ds/40}\le e^{-ds/5}(s/N)^{19ds/40}.
$$

Here $dx-k\le ds/40$ and $(\mathrm e dx/t)^t$ increases up to $dx$. Multiplying by $(2\mathrm e N/s)^s$ and summing over $s$ gives $o(1)$ uniformly in $h$.

Include parallel pairs as cycles of length two. Any prescribed $t\le2h$ edges with multiplicities occur with probability at most $(2d/N)^t$, by assigning matching labels and exposing one slot at a time. Thus the expected number of cycles shorter than $h$ is at most $\sum_{2\le t<h}(4d)^t$. With probability tending to one there are at most $(4d)^{2h}$. Two distinct short cycles meeting at a vertex contain two cycles sharing just one vertex or three internally disjoint paths between two vertices. In the second case take a segment of one cycle leaving and returning to the other. Both patterns have $t\le2h$ edges and $t-1$ vertices, with $O(h^3)$ length choices. Their total probability is $O(h^3(4d)^{2h}/N)=o(1)$.

Fix a realization with all three properties. For one edge $xy$ of each short cycle choose an auxiliary edge $uv$ at distance at least $h$ from all short cycles and the other auxiliary edges, with $x,u$ on the same side. A greedy choice works since the forbidden neighborhoods through radius $h+1$ have size $O(h(4d)^{2h}d^{h+1})=o(N)$. Replace $xy,uv$ simultaneously by $xv,uy$. From an auxiliary endpoint a segment of unchanged edges leading to another switch position must have length at least $h$, except for a return to its own auxiliary partner, which takes at least $h-1$ by the old girth there. All switch endpoints are distinct. Thus no short cycle is created and all the old ones are removed. The resulting simple graph has boundary at least $ds/25$ for $s\le N$ since at most one old incidence per vertex was lost.

In a copy remove $O_H(d)$ edges to free one slot on each side per edge. First remove up to $\Delta(H)$ edges at one center on the designated side. All further removals are disjoint and at distance at least $h$ from earlier ones, using the same neighborhood bound. Call each vertex with a free slot a port. Two different ports in the remaining block are at distance at least $h-2$, including endpoints of a deleted edge or neighbors of the same center, by restoring the omitted paths of length one or two and using the girth. With $D_0=\max(1,\Delta(H))$, minimum degree is at least $d-D_0$, and every $s$-set with $s\le N$ has boundary at least $ds/40$.

**Balancing the cycle.** 
Take a main block for every vertex, in cyclic order. Between consecutive main blocks insert $L-1$ intermediate blocks, making a strip of $L\ge2$ interfaces. For $m=2$ use separate strips in the two directions. Orient the tree from one color class to the other, orient remaining edges arbitrarily, and write $i_j,o_j$ for in- and outdegrees. Read each original edge from a left port to a right port. Tree edges in a block all use the same center. Use distinct noncentral ports for all other incidences. Set

$$
t_0=0,\quad t_j=t_{j-1}+i_j-o_j,\quad w=\lceil d/2\rceil,\quad
 A_j=\lceil(w+t_j)/2\rceil,\quad B_j=A_j-t_j .
$$

Then $t_m=0$. On every interface of strip $j$, use $A_j$ edges from the preceding left side to the subsequent right, and $B_j$ in the other orientation. Both counts are positive and $b_j=A_j+B_j$ is $w$ or $w+1$. Main block $j$ needs the same number of slots on each side since $o_j+B_{j-1}+A_j=i_j+A_{j-1}+B_j$ with cyclic indices. Intermediate blocks need $b_j$ on each side. Make precisely these deletions and join the slots, reserving noncentral ports for strips. All strip edges together are a matching. Even parallel original edges use distinct host edges. The result is simple, bipartite and regular.

The external edges form the tree and isolated edges. A cycle crossing blocks therefore contains a positive internal segment between distinct ports, of length at least $h-2$. An internal cycle has length at least $h$. A shortcut between centers would also require such a segment, impossible since tree distances are at most $m-1$.

**Deleting fewer than $d$ vertices.** 
In one block, a remaining component of size $s\le N$ has at most $d(d-1)$ boundary edges in the original block, giving $s\le40d$. Write $t$ for that boundary and $U$ for its external neighbors. Two vertices have at most one common neighbor by the girth. Cauchy--Schwarz on the numbers of incidences into the component gives

$$
d-1\ge |U|\ge\frac{t^2}{t+s(s-1)}\ge\frac{ds}{40^2\cdot41}.
$$

Hence $s$ is bounded absolutely. For $s\ge2$ we now get $|U|\ge s(d-D_0-s+1)-\binom s2>d-1$ by counting repeated neighbors. Two isolated vertices would need at least $2(d-D_0)-1>d-1$ deletions. There is thus one component larger than $N$ in each block, with at most one additional isolated vertex in the entire host.

Without an isolated vertex at most one interface can be cut, since its matching has at least $w$ edges and $2w\ge d$. This leaves the cycle connected. An isolated center has no strip edges. An isolated noncentral port requires all $d-1$ internal neighbors deleted, none of which is a port by separation. Thus it costs at most one strip edge. A nonport cannot be isolated. Any isolated vertex still has an external neighbor surviving in a large component, by its $d$ distinct neighbors in the host. This proves vertex connectivity $d$.

**A uniform strip bound.** 
A block is good if its ports communicate via open internal edges. Conditional opening probability of each edge is at least $\rho=a/(a+\max(1,Q))$ by the two possible odds $v,v/q$, with forced openings at $q=0$ when needed for connectedness. Conditioning also on connection of two specified vertices preserves this lower bound, since for fixed other edges the constraint is increasing. A bad block has a port in an open internal component with size $s\le N$. At a specified vertex at most $d^{2s-2}$ connected sets have this size, by a traversal of a spanning tree. Revealing the boundary edges gives the uniform failure estimate

$$
\epsilon_d=C_H d\sum_{s\ge1}d^{2s-2}(1-\rho)^{ds/40}
 =\exp(-\Omega(d)).
$$

Contract the ends of a strip separately. Write $A_*,B_*$ for its separated and connected masses in the reduced convention of the opening calculation. They are positive even at zero by using a spanning tree and cutting its terminal path. Under the law counted by $B_*$, both blocks at any specified interface are good with probability at least $1-2\epsilon_d$, treating contracted ends as good. For each such interface erase every open edge of that interface. This splits the terminal component into exactly two components containing the two terminals, because each side's ports communicate internally and traversal between sides requires the selected interface. The adjusted power of $q$ is unchanged. Every interface had an open edge before erasing. The image identifies the erased position uniquely as the only empty interface. Restoring an arbitrary nonempty subset there has total weight multiplier at most $(1+v)^{b_j}-1$. Counting all choices gives

$$
L(1-2\epsilon_d)B_*\le ((1+v)^{b_j}-1)A_*.
$$

This uses no union bound over the length. Condition on goodness of all main blocks at total variation cost at most $m\epsilon_d$. Their internal components disjoint from ports contribute common factors. Summing the strips out leaves $H$ with $m$ extra edges of activities at most $(1+b)^{w+1}/(L(1-2\epsilon_d))$. Closing them all recovers the desired law. The probability of any open extra edge is of the order of at most the displayed bound when it is small, by expanding the finite sum and using the contribution of a spanning tree of $H$ as uniform denominator. This also works for $q=0$. Take $L=\lceil d^A(1+b)^{w+1}\rceil$. The host has exactly $2NmL$ vertices, proving the stated estimate.

**Fixed margins and distances.** 
For two disjoint edges in $H$ take a shortest path between their endpoint sets. Its interior avoids both edges' endpoints, so the path and the two edges extend to a spanning tree. All four endpoint distances in this tree are preserved by the construction. Their minimum is the original edge distance. A fixed strict covariance margin persists for large $d$ since its change is at most three times the total variation error. The same holds for a uniform strict margin on a compact parameter interval by continuity. Combined with the reliability bound this yields the size exponent $(\log(1+v))/2$ for fixed $v$ and girth demand $o(d/\log d)$ whenever the stated witness has the requisite strict margin.

## Shrinking absolute covariance margins

Fix a common activity $v>0$, an integer edge distance $r\ge1$ and $q\ge0$ with $q\ne1$. Let $\delta_d>0$ tend to zero and $g_d\ge4$ be integral. Among simple bipartite $d$-regular, $d$-vertex-connected graphs of girth at least $g_d$, let $n_d$ be the least size admitting two edges at distance $r$ with absolute inclusion covariance at least $\delta_d$. Then

$$
\log n_d=\max\{0,\tfrac12 d\log(1+v)+\tfrac12\log\delta_d\}
            +O_{q,v,r}(g_d\log d).
$$

In particular, if $g_d=o(d/\log d)$ and $d^{-1}\log(1/\delta_d)\to\lambda\ge0$, the exponential rate is $(\log(1+v)-\lambda)_+/2$. The lower bound uses the component tail estimate of this study, since the minimum edge cut is at least $d$. The upper bound below has the sign of $q-1$. The constants can be uniform on compact sets of $q$ separated from one.

**Keeping all blocks good.** 
For this estimate we exploit the actual closure cost of a boundary. In one of the constructed blocks, the chance that there is no open internal component larger than $N$ is at most

$$
2^{2N}(1-\rho)^{dN/80}.
$$

Indeed either a component has size between $N/2$ and $N$, or combining smaller ones first passes $N/2$ without passing $N$. All edges across the resulting internal cut are closed.

Otherwise there is a unique component of size greater than $N$. If a port lies outside it, take the connected component $S$ of that port in the underlying block after deleting the large open component. Its size $s$ is at most $N$. All boundary edges of $S$ are closed and all their outside endpoints communicate in the block off $S$. For fixed $S$ expose all edges except this boundary. The latter connectivity condition is measurable under that exposure. When the all-closed boundary has positive conditional weight, opening any subset of the $t$ boundary edges can merge at most $s$ components, since all their outside ends are already together. Relative to the closed configuration the subset has weight at least $v^{\#\text{opened}}/\max(1,q)^s$. For the connected law the same bound follows from upward closure. Thus the all-closed probability is at most $\max(1,q)^s(1+v)^{-t}$ on the relevant exposures. No conditioning on which component is largest is used in this comparison.

For $s=1$ use $t\ge d-D_0$. For $2\le s<100$ use $t\ge s(d-D_0-s+1)$, and for $s\ge100$ use $t\ge ds/40$. Multiplying by $O_H(d)d^{2s-2}$ and summing gives a block failure probability of order at most $d(1+v)^{-d}$. In the last range the geometric ratio is $d^2\max(1,q)(1+v)^{-d/40}$ and its first power at $s=100$ provides exponential slack. The no-large-component term is smaller. This sharper estimate allows a union bound over the entire cycle in the range needed here.

**Two missing links.** 
Use as $H$ the path $0,1,\ldots,r+2$, with its first and last edges as probes and with main blocks in the same cyclic order. Take $F=H$. Their distance in the host is $r$. Write $B=(1+v)^{d/2}$, $u=L/B$, and suppose $L\ge d^2$ with $u\to0$. Condition on all blocks being good at total variation cost $O(Ld/B^2)=O((d/L)u^2)=o(u^2)$. The resulting joint distribution for the original edges is exactly that on the path with one additional cycle through all its vertices. Its additional edge at position $j$ has reciprocal activity

$$
X_j=\frac{\{1+q/((1+v)^{b_j}-1)\}^{L}-1}{q},
$$

with the continuous value at zero. This follows by collapsing the ports, summing each parallel bundle, then each series chain. Since $b_j=\lceil d/2\rceil$ or $\lceil d/2\rceil+1$, the quantities $X_j$ are between positive constants times $u$, by the linear term and the exponential upper bound.

For each probe state $a,b\in\{0,1\}$ form the partition function $Z_{ab}$ without the two probe activities, with weight $q^{k-1}$, divided by the product of the additional edge activities. A set $J$ of omitted cycle links has monomial $\prod_{j\in J}X_j$. For zero or one omission the remaining cycle edges connect every vertex, so all four rows up to degree one are identical, equal to

$$
C_*(1+\textstyle\sum_j X_j),\qquad C_*=(1+v)^r .
$$

For two omissions, the cycle splits into two arcs. Fix the subset of internal path edges present. If any one connects the arcs, all four component weights are one. Otherwise a row has weight $q$ if no present probe crosses the split, and one if a present probe crosses. The signed sum of the four weights in order $11,00,10,01$, with signs $+,+,-,-$, is $q-1$ if both probes cross the split and zero otherwise. The common lower-order terms cancel in the determinant, leaving

$$
Z_{11}Z_{00}-Z_{10}Z_{01}
  =C_*(q-1)\sum_{i<j} a_{ij}X_iX_j+O(u^3).
$$

Here $a_{ij}$ sums the positive weights of the internal edge subsets with no crossing for a split crossed by both probes, and is zero for other splits. The omissions on the links $0,1$ and $r+1,r+2$ give $a_{ij}=C_*$. Thus the quadratic coefficient cannot cancel. The remainder is uniform by finiteness of the path. Restoring the probes multiplies the determinant by $v^2$ and divides it by the square of a total mass tending to $C_*(1+v)^2$. The resulting absolute covariance is bounded below by $c_0 u^2$ with $c_0>0$ for large $d$. Removing the conditioning changes it by $o(u^2)$ by the three-event bound.

Finally choose

$$
L=\left\lceil C\max\{d^2,B\sqrt{\delta_d}\}\right\rceil
$$

with a sufficiently large fixed $C$. Then $u\to0$ and the covariance magnitude is at least $\delta_d$. Counting the $2NmL$ vertices gives the asserted upper bound. At $q=1$ distinct edges are independent, so no positive absolute margin is possible there. Below one this construction leaves the corresponding prescribed positive sign question open.

**Exact determinant, including the connected law.** 
There is also a factorization with no remainder. Call the two cycle links parallel to the probes $e,f$. Let $I$ index the $r$ internal path links. Write

$$
A=(1+qX_{r+2})\prod_{i\in I}(1+v+(v+q)X_i),\qquad B_*=\prod_{i\in I}(1+v+v X_i).
$$

Index the return link from $r+2$ to zero by $r+2$. It has no parallel path edge, so its two weights are $1$ and $X_{r+2}$, giving the first factor of $A$. After division by the cycle activities, a link in $I$ has total connected weight $1+v+v X_i$ and absent weight $X_i$. At a probe position with the probe closed the two weights are $1,X_i$. With that probe open they are $1+X_i,0$ after suppressing the probe activity. For position $i=e,f$, let $a_i$ be the column of connected weights plus $q$ times absent weights, and $b_i$ the column of connected weights alone, in closed, open order.

$$
a_i=(1+qX_i,1+X_i)^{\mathsf T},\qquad b_i=(1,1+X_i)^{\mathsf T}.
$$

When exactly $k\ge1$ cycle links are absent the graph has $k$ components. If none are absent it has one. Hence for $q>0$ the two-by-two probe table satisfies

$$
qZ=A a_e a_f^{\mathsf T}+(q-1)B_* b_e b_f^{\mathsf T}.
$$

The extra term corrects the weight when no link is absent. Since $\det[a_i,b_i]=qX_i(1+X_i)$, taking determinants gives

$$
\det Z=(q-1)A B_* X_e X_f(1+X_e)(1+X_f).
$$

This is a polynomial identity and extends to $q=0$ without a division by zero. In particular the only nonzero quadratic contribution in the preceding expansion comes from the pair $e,f$. The accompanying finite check forms the four rows by an independent component enumeration with unequal rational edge activities on the additional cycle.

## A reduction to neighbors of a single vertex

For fixed $0<q<1$ one can instead read the full connectivity partition of an arbitrary fixed finite positive-weight graph in the regular hosts. Here use common activity $v_d=200\log(d)/d$. Add a star with a new center and all original vertices as its leaves. Use the star as the spanning tree, with each star edge of activity $v_d$. Replace each original edge of activity $z$ by $\lceil\log(1+z)/\log(1+v_d)\rceil$ parallel copies, all of activity $v_d$. Their aggregate activity is $z+O_z(v_d)$. The star activities go to zero, and the finite partition sum at their zero values stays positive since $q>0$. Thus the induced partition on the original vertices converges in total variation to the prescribed law.

The star has fixed degree, all other port allocations are disjoint, and the total number of original copies is $O(d/\log d)$. Consequently $|t_j|=o(d)$ and the balancing and vertex deletion arguments are unchanged. With $\rho=v_d/(1+v_d)$ we have $(1-\rho)^{d/40}=d^{-5+o(1)}$, giving $\epsilon_d\le d^{-4+o(1)}$ in the initial block estimate. Choose $L=\lceil d^2(1+v_d)^{w+1}\rceil\le d^{102+o(1)}$. Each reduced extra cycle edge has activity $O(d^{-2})$ and conditional opening probability at most its activity divided by $q$. Thus closing the finitely many extra edges has vanishing cost without a growing-graph partition estimate. The port contraction preserves connectivity of all designated centers on the good main-block event. The size is $d^{O_H(g)}$.

In particular a negative witness for the two-pair connectivity inequality of the cited random-cluster problem would give witnesses with four neighbors of the star center, for all sufficiently large $d$ and arbitrary prescribed girth. The six graph distances between those neighbors are two by bipartiteness. Conversely these hosts are already among the graphs in the unrestricted question. Connectivity is tested in the entire graph. This is an equivalence for the sign question and gives no determination of the sign.

## The graph and the two observables

Use Guo's graph on vertices zero through seven. The base groups in order are all edges from $\{0,1\}$ to $\{3,4,5\}$, those from $2$ to $\{3,4,5\}$, those from $6$ to $\{0,1\}$, the edge $62$, and those from $7$ to $\{3,4,5\}$. One choice of base activities, multiplied by $10^8$, is

$$
(3361440,7829674,53583,1531163,119260).
$$

The probes $01$ and $67$ have arbitrary positive activities. The base law assigns mass $q^{k(A)}\prod_{e\in A}v_e$ with isolated vertices included. Let $X,Y$ indicate the two probe connections in the base graph and $I$ the event that both probes join the same two distinct components. Write $h=1-q$, $p=\mathbb E I$, $c=\operatorname{Cov}(X,Y)$. A single insertion multiplies the mass apart from its activity by $(1-hX)/q$ or $(1-hY)/q$. The joint factor is

$$
((1-hX)(1-hY)-hI)/q^2.
$$

On the crossing event one merge rather than two occurs. Thus the sign of the joint-minus-product determinant is the sign of $h(hc-p)/q^2$ after positive factors are removed. This directly explains how edge and connectivity covariance can both be positive.

## An integer witness

In the uniform connected spanning subgraph law, replace each base edge by a path of the indicated length and leave the two probes intact. Two missing edges on a path would isolate internal vertices. With exactly one missing edge there are as many choices as its length and no connection through the path. Hence for each prescribed probe state sum over all base subsets joining the original vertices after adding the prescribed probes, with weight the product of the lengths of the absent base edges. For lengths $(26,10,909,39,265)$ this gives the target counts

$$
\begin{array}{c|r}
00&2745995003438988821\\
10&48532505376895461077\\
01&350363554127435316515\\
11&6192298626368348601635
\end{array}
$$

The determinant of the two-by-two table divided by the square of the total is the covariance. The number of base edges after subdivision is $6\cdot26+3\cdot10+2\cdot909+39+3\cdot265=2838$. There are $2838-15$ additional vertices.

At positive $q$, a series path with fixed segment activities $v_i>0$ has reciprocal effective activity

$$
X=(\prod_i(1+q/v_i)-1)/q=\sum_{j\ge1}e_j q^{j-1}
$$

by separating the connected and disconnected boundary states. Here $e_j$ denotes the elementary symmetric polynomial in the reciprocals. Then $0\le 2X'\le X^2$. Indeed the coefficient at degree $j-2$ in the square includes the products on disjoint nonempty subsets splitting a $j$-set in $2^j-2\ge 2(j-1)$ ordered ways. This convention matters since the effective activity itself is decreasing. For parallel copies of a long path with small effective activity $x=1/X$, the effective bundle activity is $(1+x)^l-1$. Taking $l$ closest to $\log(1+v)/\log(1+x)$ approximates $v$ as $x\to0$.

## Five weights and fifteen independently variable weights

The underlying graph and the original sign counterexample are Guo's. The cited public discussion includes searches with five activity groups. We distinguish optimization along a line, a strict improvement over that line, and uniformity on a box. The following arithmetic uses the ordered groups of $6,3,2,1,3$ edges specified above.

For probe states $00,10,01,11$ form

$$
Z_{ij}(q)=\sum_{S\subseteq E_{\rm base}}q^{k(S+\text{specified probes})-1}
             \prod_{e\in S}z_e,\quad
 P(q)=\frac{Z_{10}Z_{01}-Z_{00}Z_{11}}{1-q}.
$$

The $Z$'s omit the two probe activities. At one they agree, so $P$ is polynomial. For positive probe activities $x,y$ the edge covariance has sign opposite to $P$ for $0\le q<1$, since its numerator is $-xy(1-q)P$. At zero this convention retains precisely the connected spanning edge sets. The value at one is obtained by continuity for the residual polynomial, while the actual edge covariance is zero there.

**One free parameter.** 
For activities $10^{-8}(3361440,7829674,53583,y_0,119260)$ the scaled polynomial $10^{240}P$ is $A(q)y_0^2+B(q)y_0+C(q)$ because the fourth group consists of just one edge. Compute $C$ at zero, $2A$ by the second difference at $0,1,2$, and $B$ by subtracting $A+C$ at one. The finite rule for obtaining these polynomials is to start from eight singleton labels, merge both ends of every selected edge and every prescribed probe, and add the product of the selected numerators times $10^{8(15-|S|)}$ to the coefficient with exponent one less than the number of remaining labels. In the determinant convolve the rows, subtract, then take cumulative sums of the coefficients in ascending degree to divide by $1-q$.

The resulting signs, from degrees zero to nine, are

$$
\begin{array}{c|l}
 C&++++++++++\\ B&-++++++++0\\ A&++++++++00\\
 1531163^2 A+1531163 B+C&-+++++++++
\end{array}
$$

where the last row means evaluation in $y_0$, not composition in $q$. All higher coefficients vanish. In particular every fixed positive $y_0$ gives a strictly increasing function of $q$. While $B<0$ the minimum over positive $y_0$ is $C-B^2/(4A)$, strictly increasing because $C,A$ increase and $-B$ decreases. For $B\ge0$ the infimum is $C>0$. At the two consecutive numerators $11207554721208725,11207554721208726$ over $10^{21}$ the signs of $4AC-B^2$ are respectively negative and positive, with $B<0$ at both. This proves uniqueness and isolation of the best threshold on this line. Below it the quadratic has two distinct positive roots and is negative between them. For the fixed value $1531163$ the corresponding isolating numerator pair is $11207554721195722,11207554721195723$. These integer tests use the first numbered program.

**A strictly higher threshold.** 
Use instead the center $z^0$ with five numerators

$$
\begin{gathered}
 33614465914836266,\quad78296897532411714,\quad535832704078626,\\
 15311663888535275,\quad1192598373591152
\end{gathered}
$$

over $10^{18}$. Even if each of the fifteen edge activities is allowed to vary independently within relative error $10^{-25}$ about its assigned center, the transition satisfies

$$
11207554721383137<10^{21}q_c<11207554721383138 .
$$

The lower endpoint is above the upper endpoint of the optimized line. Thus that line cannot contain a global optimizer. In the larger box of relative radius $10^{-10}$ there is still exactly one interior transition, without asserting the same narrow bracket there. In each assertion the weights are arbitrary fixed points of the box as $q$ varies.

Here are the certificate and the verification of its sufficiency. At the center let $A_j,B_j$ be cumulative sums through degree $j$ of the products $Z_{10}Z_{01},Z_{00}Z_{11}$ respectively after multiplying by $10^{540}$. For $R=10^{10},10^{25}$ put

$$
L_j=(R-1)^{30}A_j-(R+1)^{30}B_j,\qquad
 U_j=(R+1)^{30}A_j-(R-1)^{30}B_j .
$$

Each summand has degree at most thirty in the individual activities and a nonnegative coefficient before subtraction. These integers therefore enclose every coefficient of $10^{540}R^{30} P$ throughout the box. The degree is at most 13 since each row has degree at most seven and the numerator vanishes at one.

The companion integer calculation checks $U_0<0$, $\sum_{j=0}^{13}L_j>0$ and $S_i=\sum_{j=1}^i j L_j>0$ for each $1\le i\le13$. The derivative is bounded below, in the same scaling, by

$$
(1-q)\sum_{i=1}^{12}S_i q^{i-1}+S_{13}q^{12}>0
        \quad(0\le q\le1).
$$

Thus the zero exists and is unique. For the smaller box evaluate the polynomial with coefficients $U_j$ at the lower endpoint and that with coefficients $L_j$ at the upper. Their signs are negative and positive. All endpoint evaluations clear the denominator by multiplying by $10^{21\cdot13}$. The calculation enumerates all $32768$ subsets and uses no numerical root solver for certification. Grouping equal powers at the center is valid because the independent perturbations are bounded term by term before collecting. This does not settle monotonicity on the entire fifteen-dimensional orthant or the largest possible transition.

**How the global grouped certificate differs.** 
For the grouped reciprocal coordinates $X_i=1/z_i$, multiply $P$ by $\prod_i X_i^{2n_i}$, with $(n_i)=(6,3,2,1,3)$, and denote the resulting polynomial by $\widehat P$. This scaling matters for a derivative along a moving activity path. It preserves signs and zeros. For each subset $S$ of the five indices the relevant derivative polynomial is

$$
2\partial_q\widehat P+\sum_{i\in S}X_i^2\partial_i\widehat P.
$$

If these polynomials are strictly positive, independently selecting $i$ with probability $2X_i'/X_i^2$ proves strict increase along every admissible path. To verify positivity, the grouped computation first forms the 11417 nonzero coefficients by the same convolution, now recording absent edge counts. The only negative terms are 22 in degree zero and two in degree one in $q$. Derivative degrees two and above are then termwise nonnegative. For degrees zero and one the certificate pairs positive monomials of exponents $u,v$ around a negative exponent $e$ with $u+v=2e$. Spending $a,b$ units of coefficient gives at least $\lfloor\sqrt{4ab}\rfloor X^e$ by the arithmetic-geometric mean inequality. Deduct the spent amounts, checking nonnegative balances at every step. The 64 rows, the common integer scaling and the remaining strictly positive terms are checked by the grouped program. Finally $\widehat P(1)>0$ by the positive probability of the exact crossing with just $06,13,37$ open in the base and the insertion identity. This accounts for the endpoint in the grouped sign argument. It does not authorize independent differentiation in fifteen coordinates.

## A single equal-activity witness throughout an interval

Fix $\tau=0.0000112075$. The grouped programs check at the fixed five activities

$$
10^{-8}(3361440,7829674,53583,1531163,119260)
$$

that the residual determinant $P$ at $\tau$ is strictly negative. The same sign holds at any upper endpoint $\tau$ below the transition of a selected strictly feasible five-group point. Here we use the displayed point only for the indicated endpoint. To see why a single finite graph works for a whole interval, let $v>0$ be the desired common activity and write $X_i^*$ for the five reciprocal activities at the chosen point. First form a bundle of $k$ parallel edges of activity $v$, giving $B_k=(1+v)^k-1$. Next replace every base edge of group $i$ by a chain of

$$
\ell_i(k)=\left\lceil
       \frac{\log(1+\tau X_i^*)}{\log(1+\tau/B_k)}
       \right\rceil
$$

such bundles with private internal vertices. Leave each probe as one edge of activity $v$. At the upper endpoint the reciprocal effective activity satisfies

$$
1+\tau X_i^*\le 1+\tau X_i(\tau)
  =(1+\tau/B_k)^{\ell_i(k)}<(1+\tau X_i^*)(1+\tau/B_k).
$$

Hence one sufficiently large finite $k$ makes the scaled determinant $\widehat P$ strictly negative at $\tau$. Along this fixed graph each reciprocal lies on a series path with $0\le2X_i'\le X_i^2$. The grouped derivative argument proves $\widehat P(q,X(q))$ is increasing, so it stays negative on $[0,\tau]$. Eliminating the bundles and paths gives common positive factors in all four probe states even at zero, by the connected spanning convention. The two probe indicators therefore have strictly positive covariance throughout the compact interval and the minimum is positive by continuity. This argument puts bundles in series. Merely putting many long paths in parallel would require a separate derivative check.

**Positive margins and dual independent sets.** 
Use the multigraph just constructed as the fixed input in the regular realization theorem. Choose the spanning tree to contain the probes and a shortest path between them. The uniform positive minimum loses at most three times the uniform approximation error. For all sufficiently large degrees this leaves at least half the original margin on the same interval. In the connected law set $v=1/x$ and complement the edge set as in the opening argument. The resulting independent sets of the dual matroid have weight proportional to $x^{\#I}$ and retain the two inclusion covariances under complementation of both indicators. The girth of the cographic matroid is the size of a smallest bond, which is $d$ by vertex connectivity and regularity. This last use of girth is distinct from the length of a shortest cycle in the host graph.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

The graph-theoretic checks require regularity after all port changes, survival of a path between every pair of surviving blocks after fewer than $d$ deletions, and absence of shorter routes through added sections. Local expansion covers only part of this list.

## Sparse regular blocks and weak interblock edges
Fix $0<q<1$ and $c>q$. Write $w=c/d$, and let $\theta$ solve

$$
 c=\int_{1-q}^1(1-s\theta)^{-1}\,ds .
$$

The following construction assumes the weak-activity giant theorem for a balanced bipartite benchmark: for activity matrices of maximum entry $o(1)$ and cut discrepancy $o(N)$ from the constant bipartite benchmark of row sum $c$, on two sides of size $N$, the largest component occupies fraction $\theta+o_{\Pr}(1)$ of each side and every other component has size $o_{\Pr}(N)$. The average absolute error of membership probabilities from $\theta$ tends to zero on either side. We state these inputs explicitly because the earlier fixed-activity proof cannot be applied with a lower endpoint decreasing to zero.

### Internal graph and port choices.

Use the regular blocks above with $N=d^{20h}$ and $h$ at least eight, at least three above the requested girth and at least four above the order of the specified forest. Impose in addition

$$
 \max_{U\subset L,V\subset R}|e(U,V)-d\lvert U\rvert\lvert V\rvert/N|=o(dN).
$$

Here the vertical bars around $U,V$ in the product denote cardinalities. In the independent perfect matchings, exchanging two images changes the count by at most two. The bounded difference estimate for $dN$ exposures at deviation $d^{3/4}N$ is at most $2\exp(-\sqrt d\,N/8)$. The union over $4^N$ cuts is negligible. The short-cycle repairs change only $o(dN)$ edges. Multiplication by $w$ gives the required cut estimate, including both orientations in the symmetric matrix.

Initially take finitely many blocks. Between each specified pair prescribe even $r_{ij}$ with $r_{ij}/d\to b_{ij}>0$. Pair $r_{ij}/2$ internal edges of each block with as many of the other, replacing the two old edges of each group by two edges from left to opposite right. Require different selected edges in a block to be at distance at least $h$. Let $Q_i$ be the giant of block $i$, let $m_{ij}$ count new edges joining two giants and write $n_i(C)$ for the number of selected endpoints in component $C$. We can fix the locations deterministically so that under the independent laws after the deletions

$$
 m_{ij}/d\longrightarrow b_{ij}\theta^2,\qquad
          d^{-2}\sum_{C\ne Q_i}n_i(C)^2\longrightarrow0
$$

in probability.

Indeed sample edges independently with replacement in the original regular blocks. Failure of separation costs $O(d^2 d^{h+1}/N)$. Conditional on the original open graphs each endpoint is uniform on its side and different groups are independent. The first count has the required conditional mean up to $o_{\Pr}(d)$ and variance $O(d)$, allowing dependence within each group. In the square sum only $O(d)$ terms concern a single group. For two different groups the probability of sharing a nongiant component is bounded by $\max_{C\ne Q_i}|C|/N$. Boundedness gives convergence in mean of the normalized errors. Choose separated locations with combined expected error at most their conditional average. For those fixed locations, all selected internal edges are closed with probability at least $(1+c/(dq))^{-O(d)}$, bounded away from zero. Conditioning on closure gives precisely the laws after deletion, so the estimates survive.

Choose one measured vertex on the prescribed side of each required block outside the $h+2$ neighborhoods of the ports. The excluded region is $o(N)$, so the membership estimate allows error $o(1)$ there. Bipartition the desired forest. For each forest edge delete a different incident internal edge at both measured vertices, join the measured vertices and join the two freed neighbors. There are boundedly many such changes. The probability any of the additional deleted or inserted edges is open is $O(1/d)$ by conditional exposure. The independent internal laws before adding cross edges give independent measured memberships with limiting probability $\theta$.

### Marginalizing the ordinary external edges.

Let $R=O(d)$ count all ordinary external edges and $\ell$ the fixed number of blocks. Given the internal states the relative mass of an external subset $D$ is $w^{|D|}q^{-r(D)}$, where $r(D)$ counts component mergers. Its sum is between one and $(1+w/q)^R=O(1)$. Call a choice exceptional if it uses a nongiant component twice or touches a nongiant component containing a mark. Its total mass is at most

$$
 (1+w/q)^R\left((w/q)^2\sum_i\sum_{C\ne Q_i}n_i(C)^2
                   +(w/q)\sum_i\max_{C\ne Q_i} n_i(C)\right)
$$

with empty maximum zero. The estimate tends to zero in mean by the two port bounds and boundedness. Outside this event each chosen edge other than a giant-to-giant edge has a fresh leaf and causes one merger. A nongiant mark remains isolated from other marks. Extending this rule even to exceptional choices costs another error bounded by the same expression. For the simple graph $P$ of block pairs using at least one giant-to-giant edge, the resulting weight is

$$
 (1+w/q)^{R-\sum m_{ij}} q^{k(P)-\ell}
             \prod_{ij\in P}\big((1+w)^{m_{ij}}-1\big).
$$

The prefactor converges to a deterministic positive number and each effective activity tends to $\exp(c b_{ij}\theta^2)-1$. All weights are bounded for the fixed block system, so these replacements hold in expectation even against membership indicators. Normalizing yields the prescribed block law if $b_{ij}=\log(1+z_{ij})/(c\theta^2)$ for target activity $z_{ij}$. Each measured vertex is independently retained with probability $\theta$ in the limit, and a mark not retained is isolated in the measured partition.

### Restoring the ring.

Between consecutive original blocks add paths of $J\ge3$ sections with new internal blocks, using $2\lceil d/2\rceil$ ordinary edges per section. Use two such paths if there are only two original blocks. The limiting section activity is $u=e^{c\theta^2}-1$ and the reduced path activity is $q/((1+q/u)^J-1)$. Take $d$ large at fixed $J$, then $J$ large. Continuity of finite partition probabilities and a diagonal choice of successive degree thresholds remove the auxiliary effect. No estimate uniform in the growing number of blocks is used.

Different external endpoints inside a block after deletions are at distance at least $h-2$: for endpoints of the same deleted edge or star, close any shorter internal path by one or two old edges, and otherwise use separation. External edges alone consist of the prescribed forest and isolated edges. Consequently girth and forest distances are preserved. For a surviving internal component of size $s\le N$ after at most $d-1$ deletions, write $t$ for its internal boundary in the prepared block. Then $ds/40\le t\le d(d-1)$ and $s\le40d$. Its deleted neighbor set has size at least $t^2/(t+s(s-1))$ by Cauchy--Schwarz and absence of four-cycles. Since $t\le ds$, this is at least $ds/(40^2\cdot41)$, bounding $s$ by an absolute constant. With internal degree at least $d-D_0$, $D_0=\max(1,\Delta(F))$, the sharper bound $s(d-D_0-s+1)-\binom{s}{2}$ excludes $s\ge2$ for large $d$. At most one internal singleton survives in the whole graph, since two would require at least $2(d-D_0)-1$ deletions. Each ring section is a matching of width at least $d$. If the singleton is an ordinary port, all its $d-1$ internal neighbors were deleted and none was a port, leaving other edges of the section between the large pieces. Otherwise the singleton does not obstruct the ring. Every singleton has a surviving neighbor in a large piece by full degree $d$. This proves the claimed vertex connectivity.

## Deterministic properties after the sparse switches
In a paired switch every freed endpoint receives exactly one new edge to the opposite side. The star switches at a mark use different neighbors, so they also restore every lost incidence. The external edges outside the prescribed forest are isolated edges in the external graph. A shortcut between two measured vertices would therefore need a nontrivial internal segment between external endpoints. Its length is at least $h-2$, larger than the forest distance in question. For connectivity, the small-component estimate permits at most one detached singleton globally. A surviving neighbor of that singleton consequently belongs to a large piece. Together with the ring sections this proves connectivity after every deletion of fewer than $d$ vertices.

## Application

To conclude connectivity after deletions, join the large surviving pieces through the unbroken ring sections. Each other surviving vertex must have a route to one of these pieces avoiding the deleted set. A surviving external edge by itself is insufficient if it only joins two detached vertices with no further exit.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)
