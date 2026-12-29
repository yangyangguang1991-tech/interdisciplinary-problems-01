# Tilting finite component counts

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-358](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-358)

## Controlling extra chords with a fixed spanning tree

Fix $K$ and a component weight function $f$ with $|f|\le L$, zero on components of size greater than $K$. For each fixed partition of a graph into connected components, select a canonical spanning tree of each small component by scanning present edges in a fixed order and accepting those that merge distinct sets. Conditional on a prescribed tree, the graph may contain some additional chords. The empty chord set always produces the prescribed tree. There are at most $\binom K2$ candidate chords in each small component. If every activity is at most $\epsilon_n$, the sum of their nonempty subset weights is at most $(1+\epsilon_n)^{\binom K2}-1$. A tilt $\exp(t\sum_C f(C))$ can multiply the contribution relative to the tree by at most $e^{2|t|L}$ per affected component. Thus allowing all admissible chords changes the tilted log sum by at most $O_{K,t,L}(n\epsilon_n)$ when $\epsilon_n\to0$. The bound is uniform over the fixed partition and trees, so summation preserves it. This verifies that internal changes of type cannot create a linear error under the bounded tilt.

[Complete argument](proof.md) / [Sources and related work](references.md) / [Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)
