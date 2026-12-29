# Separated ports and a common boundary constant

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-332](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-332)

## Preparing external slots

In a simple bipartite graph on $2N$ vertices of girth at least $h$, degree $d$ and boundary at least $ds/25$ on sets of size $s\le N$, delete a prescribed $O(d)$ edges. Allow up to a fixed $D_0\ge1$ of them at one center, with all other deletions disjoint and at distance at least $h$ from previous deletions. For $N=d^{20h}$ the forbidden vertices number $O(d^{h+2})=o(N)$, so each choice is possible. Every deleted edge gives one available slot in each bipartition class. Call vertices with slots ports.

Two distinct ports are at distance at least $h-2$ in the remaining graph. For endpoints of one deleted edge restore that edge to a hypothetical shorter path to obtain a short cycle. For two neighbors of the center restore the two removed edges. If the hypothesized path passes through the center, use its initial segment to the center and just one deleted edge. Ports of separated deletions already had distance at least $h$. Minimum degree stays at least $d-D_0$. A cut loses at most $D_0s$ incidences, leaving boundary at least $ds/40$ for $d\ge(200/3)D_0$.

A center with several slots counts as one port for distance estimates. Its deleted neighbors are separate ports on the opposite side. Simplicity of a completed host also requires distinct endpoints for its outgoing edges. Separating the slots within the original block alone would not guarantee that condition.

[Sources and related work](references.md)
