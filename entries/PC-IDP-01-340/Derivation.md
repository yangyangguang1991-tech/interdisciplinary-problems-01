# A total variation tolerance for finitely many main blocks

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-340](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-340)

## Exact reduction at two terminals

Suppose a connected network shares precisely two distinct terminals with an ambient graph. Write $S$ for its sum over separated terminal states with internal weight $q^{k-2}\prod v_e$, and $T$ for its sum over connected terminal states with weight $q^{k-1}\prod v_e$. Here $k$ includes all components of the network, including those containing terminals. Both sums are polynomials positive at zero, witnessed by a spanning tree and its deletion of one edge on the terminal path.

Fix an ambient configuration with $l$ components. A separated state gives $l+k-2$ components after identification. A connected state gives $l+k-1$ when ambient terminals already communicate and $l+k-2$ otherwise. Thus the full weight with component exponent reduced by one is exactly the contribution of the ambient configuration with one extra edge of activity $T/S$, times $S$. Indeed a present extra edge changes $l$ to $l$ or $l-1$ in the two cases. This identity has no negative exponent when written with the actual component counts. It extends to $q=0$ by continuity since $S(0)>0$. Any prescribed ambient indicator event is preserved after normalization.

## Local port reliability

On a finite connected host use weights $q^{k-1}v^{|A|}$ for an edge set $A$ with $k$ components, with $0^0=1$. Assume $a\le v\le b$, $a>0$, $0\le q\le Q$. Conditional opening odds for a single edge are $v$ if its endpoints already communicate and $v/q$ otherwise. At zero a necessary connection is forced. The same lower bound $\rho=a/(a+\max(1,Q))$ on opening probability holds under an additional increasing constraint such as terminal connection, since it can only exclude a closed alternative at fixed other edges. Averaging gives the bound under partial exposure.

Suppose a block on $2N$ vertices has maximum degree $d$, at most $Cd$ designated ports, and internal boundary at least $ds/40$ on every $s$-set for $s\le N$. If the ports fail to communicate internally, some port has internal open component of size $s\le N$. For a fixed port there are at most $d^{2s-2}$ connected sets of size $s$ containing it, by encoding a depth-first traversal of a spanning tree. For each, sequential exposure bounds the probability all internal boundary edges are closed by $(1-\rho)^{ds/40}$. Therefore the probability of failure is at most
$$
 \varepsilon_d=Cd\,\frac{(1-\rho)^{d/40}}{1-d^2(1-\rho)^{d/40}}=e^{-\Omega(d)}
$$
for large $d$, without a factor for the total size of the block.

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

For a prescribed tolerance $\epsilon>0$ first choose $d$ with $m\varepsilon_d<\epsilon/2$ and $2\varepsilon_d<1$. If $C$ is the displayed numerator coefficient divided by $a^{m-1}$, take $L$ strictly larger than $(1+b)^{w+1}\max(1,2C/\epsilon)/(1-2\varepsilon_d)$. Then the closing error is below $\epsilon/2$ uniformly over the indicated parameters.

[Sources and related work](references.md)
