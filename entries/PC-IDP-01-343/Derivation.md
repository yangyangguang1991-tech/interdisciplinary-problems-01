# An exhaustive vertex-separator test for two finite orders

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-343](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-343)

## Counting flow instances

For a simple $d$-regular graph on $n$ vertices there are $n(n-1-d)/2$ unordered nonadjacent pairs. At $(96,6)$ the number is $4272$, and at $(112,7)$ it is $5824$. For each pair split every internal vertex into an input and output joined by a unit-capacity directed arc. Replace each original edge by both directed arcs of capacity $d$ from outputs to inputs. Leave the two endpoints unsplit. Integral flow of value $d$ can be decomposed by removing cycles and extracting one unit path at a time, giving $d$ internally vertex-disjoint paths. Conversely such paths give a feasible flow of that value. Avoid adjacent endpoints because duplicating their direct edge would not certify distinct internal paths.

If fewer than $d$ deleted vertices disconnect the graph, two surviving vertices in different components are necessarily nonadjacent in the original graph. Every path joining them would hit the deletions, contradicting the flow certificate for their pair. This proves sufficiency of the complete list of successes. The number of instances does not certify the flow values. The additional $36$ strip and nine star instances concern network identities, independent of vertex connectivity.

## Exact reduction at two terminals

Suppose a connected network shares precisely two distinct terminals with an ambient graph. Write $S$ for its sum over separated terminal states with internal weight $q^{k-2}\prod v_e$, and $T$ for its sum over connected terminal states with weight $q^{k-1}\prod v_e$. Here $k$ includes all components of the network, including those containing terminals. Both sums are polynomials positive at zero, witnessed by a spanning tree and its deletion of one edge on the terminal path.

Fix an ambient configuration with $l$ components. A separated state gives $l+k-2$ components after identification. A connected state gives $l+k-1$ when ambient terminals already communicate and $l+k-2$ otherwise. Thus the full weight with component exponent reduced by one is exactly the contribution of the ambient configuration with one extra edge of activity $T/S$, times $S$. Indeed a present extra edge changes $l$ to $l$ or $l-1$ in the two cases. This identity has no negative exponent when written with the actual component counts. It extends to $q=0$ by continuity since $S(0)>0$. Any prescribed ambient indicator event is preserved after normalization.

[Sources and related work](references.md)
