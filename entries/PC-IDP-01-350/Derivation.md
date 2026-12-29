# Distances and connectivity after adding a sparse ring

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-350](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-350)

## Geometry of the completed sparse graph

Use bipartite blocks of girth at least $h$ and order $2N$, $N=d^{20h}$. Replace distant pairs of deleted edges in distinct blocks by the two opposite cross edges to keep every degree unchanged. At each measured center use a private deleted neighbor per incident forest edge, joining the centers and joining the freed neighbors. Choose center sides from the forest bipartition. The ordinary edges and the paired freed neighbors have distinct endpoints away from the centers. Hence external edges alone form the prescribed forest and isolated edges. Distinct ordinary ports in one block come from deletions at mutual distance at least $h$ or from one deleted edge. Center deletions are separated from the ordinary ports by at least $h$. Endpoints of one removed edge and neighbors of one center are now at distance at least $h-2$, since restoring one or two edges would otherwise produce a cycle shorter than $h$. Therefore every cycle leaving a block has an internal segment of length at least $h-2$, and any path between forest vertices leaving the forest must also pay that cost. Take $h\ge\max(8,g+3,|V(F)|+4)$ to obtain the requested girth and preserve distances within each tree of $F$.

For a cyclic auxiliary section system choose $2\lceil d/2\rceil$ matching edges per interface, each direction receiving half of them. Their endpoints are ordinary ports and all interfaces use disjoint endpoint sets. A prepared block of original boundary $ds/25$ loses at most $D_0s$ incidences on an $s$-set with $D_0=\max(1,\Delta(F))$. Thus boundary at least $ds/40$ and internal minimum degree $d-D_0$ hold for sufficiently large $d$.

## Counting neighbors after deletion

Take disjoint simple blocks of $2N$ vertices each with $N=d^{20h}$, girth $h\ge8$ or larger, internal degrees between $d-D_0$ and $d$ for fixed $D_0$, and internal boundary at least $ds/40$ on every $s$-set with $s\le N$. Delete at most $d-1$ vertices globally. If a residual internal component has size $s\le N$, all its original external neighbors $U$ in that block were deleted. Its boundary $t$ therefore satisfies $ds/40\le t\le d(d-1)$, so $s\le40d$. If $n_u$ counts neighbors in the component, $\sum_{u\in U}\binom{n_u}2\le\binom s2$ because a pair of vertices has at most one common neighbor. Hence
$$
 d-1\ge |U|\ge t^2/(t+s(s-1))\ge ds/(40^2\cdot41)
$$
using $\sum n_u=t$, Cauchy-Schwarz, $t\le ds$ and $s\le40d$. Thus $s$ is bounded absolutely. Now $|U|\ge s(d-D_0-s+1)-\binom s2$ by subtracting repeated neighbors. This exceeds $d-1$ for bounded $s\ge2$ and sufficiently large $d$. Two isolated vertices would need at least $2(d-D_0)-1>d-1$ deletions, even if in different blocks. Every block therefore has a unique component larger than $N$, and at most one singleton occurs globally.

## Joining the large components

Suppose those blocks form a cyclic ring with at least $\lceil d/2\rceil$ edges on each interface. Assume all interface edges together are a matching, each noncentral port has one external edge, centers use only designated tree edges, ports are mutually nonadjacent within a block, and the completed host is simple and $d$-regular. Without an internal singleton, deleting fewer than $d$ vertices destroys at most $d-1$ matching edges, so at most one entire interface can be lost. A cycle minus one link is connected.

An internal singleton cannot be a nonport because that would require deleting all $d$ neighbors. For a singleton center the matching edges are unaffected by its isolation, and the same interface count applies. A singleton noncentral port requires deletion of all $d-1$ internal neighbors, none a port. Thus no deletion touches an interface edge and discarding the singleton temporarily costs at most one such edge. The large components remain joined. The singleton has $d$ distinct original neighbors, so at least one survives. It must be an external neighbor and belongs to a large component since no second singleton exists. This proves connectivity after every allowed deletion. The degree bound gives vertex connectivity exactly $d$ in this graph of order greater than $d+1$.

[Sources and related work](references.md)
