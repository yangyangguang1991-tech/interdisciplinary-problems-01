# A gap in the support of one edge

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-431](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-431)

The tail comparison fails for an edge equally likely to have length zero or two.

## A two-point counterexample

On one directed edge take $L=0$ and $L=2$ with probabilities $1/2,1/2$. Its distance tail has $f(0)=1$, $f(1)=f(2)=1/2$. Thus $f(1)^2=1/4<1/2=f(0)f(2)$. The failure occurs exactly where the hazard drops from $1/2$ to zero. This example already refutes preservation for arbitrary nonnegative integer lengths.

[Manuscript](proof.md) / [References](references.md)

## General flow theorem

[Xu Cao and Wenxuan Xiao](https://doi.org/10.5281/zenodo.25332540) prove maximum-flow tail log-concavity for independent nonnegative integer capacities with log-concave tails on general networks. Their [further paper](https://doi.org/10.5281/zenodo.25720964) covers edge-disjoint open paths on locally finite graphs. The planar argument here recovers the cofacial case. This log-concavity result alone does not give the fitted Poisson comparison.
