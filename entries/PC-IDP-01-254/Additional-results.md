# Prescribing every adjacency among representatives

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-254](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-254)

The limiting thinning law also holds with an arbitrary fixed simple graph $F$ induced on the marks. Keep all inter-clique links away from the marks in the original construction. Each mark initially has degree $d-D-1$ and no marked neighbor. Choose the fixed reserve $D$ large enough also to satisfy $D+1\ge\Delta(F)$. Add exactly the marked edges of $F$, each with activity $c/d$. This leaves a simple graph of maximum degree at most $d$.

For any new edge, conditioning on all others gives opening odds at most $c/(qd)$, by the two possible changes in component count. The union bound shows that the probability some new edge is open is at most $|E(F)|c/(qd+c)$. On conditioning them all closed, every old configuration retains precisely its old unnormalized mass. The total variation difference for the entire induced connectivity partition is therefore at most the same bound, tending to zero. No independence of added edges is assumed. This prescribes adjacency in the underlying graph, while connectivity is sampled on the entire random open graph.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
