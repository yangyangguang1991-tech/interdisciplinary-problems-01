# Two-terminal reduction at zero cluster weight

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-338](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-338)

## Exact reduction at two terminals

Suppose a connected network shares precisely two distinct terminals with an ambient graph. Write $S$ for its sum over separated terminal states with internal weight $q^{k-2}\prod v_e$, and $T$ for its sum over connected terminal states with weight $q^{k-1}\prod v_e$. Here $k$ includes all components of the network, including those containing terminals. Both sums are polynomials positive at zero, witnessed by a spanning tree and its deletion of one edge on the terminal path.

Fix an ambient configuration with $l$ components. A separated state gives $l+k-2$ components after identification. A connected state gives $l+k-1$ when ambient terminals already communicate and $l+k-2$ otherwise. Thus the full weight with component exponent reduced by one is exactly the contribution of the ambient configuration with one extra edge of activity $T/S$, times $S$. Indeed a present extra edge changes $l$ to $l$ or $l-1$ in the two cases. This identity has no negative exponent when written with the actual component counts. It extends to $q=0$ by continuity since $S(0)>0$. Any prescribed ambient indicator event is preserved after normalization.

At zero, $T$ counts connected spanning states and $S$ counts precisely two-component spanning states separating the terminals. On a path of length $l$ with uniform activity $v$, these sums are $v^l$ and $lv^{l-1}$, giving activity $v/l$. For a parallel bundle of $b$ edges the sums are $(1+v)^b-1$ and one. These checks use all internal vertices, including isolated ones.

[Sources and related work](references.md)
