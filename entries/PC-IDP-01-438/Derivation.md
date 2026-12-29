# Why the boundary order matters

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-438](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-438)

The multi-terminal lattice inequality fails for an arbitrary prescribed order of the terminals.

## Why the terminal order is necessary

Take edges $13,24$ of unit undirected capacity and require the order $1,2,3,4$. A zero-capacity edge can connect the components. For height vectors $1100,0110$ the cyclic demand vectors are $(-1,0,1,0)$ and $(0,-1,0,1)$, each feasible on its own pair. The meet $0100$ and join $1110$ instead give $(0,-1,1,0)$ and $(-1,0,0,1)$. Neither is balanced on the component $\{1,3\}$. Hence the two probabilities on the left multiply to one while those on the right multiply to zero. The chosen interleaved order cannot be realized by disjoint spokes in the requisite face.

[Manuscript](proof.md) / [References](references.md)

## General flow theorem

[Xu Cao and Wenxuan Xiao](https://doi.org/10.5281/zenodo.25332540) prove maximum-flow tail log-concavity for independent nonnegative integer capacities with log-concave tails on general networks. Their [further paper](https://doi.org/10.5281/zenodo.25720964) covers edge-disjoint open paths on locally finite graphs. The planar argument here recovers the cofacial case. This log-concavity result alone does not give the fitted Poisson comparison.
